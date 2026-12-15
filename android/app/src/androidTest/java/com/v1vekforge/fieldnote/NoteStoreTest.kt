package com.v1vekforge.fieldnote

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import java.util.UUID

@RunWith(AndroidJUnit4::class)
class NoteStoreTest {
    @Test fun createEditSearchReopenAndDelete() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val testDb = "test-${UUID.randomUUID()}.db"
        try {
            val id = NoteStore(context, testDb).use { db ->
                assertTrue(db.search("").isEmpty())
                val id = db.save(null, " Field notes ", "Café and 100%")
                assertEquals("Field notes", db.get(id)?.title)
                assertEquals(id, db.search("CAFÉ").single().id)
                assertEquals(id, db.search("%").single().id)
                assertTrue(db.search("missing").isEmpty())
                assertEquals(id, db.save(id, "", "new text"))
                id
            }
            NoteStore(context, testDb).use { db ->
                assertEquals(id, db.search("UNTITLED").single().id)
                assertEquals("new text", db.get(id)?.body)
                assertTrue(db.search("Café").isEmpty())
                assertTrue(db.delete(id))
                assertNull(db.get(id))
                assertFalse(db.delete(id))
            }
        } finally {
            context.deleteDatabase(testDb)
        }
    }

    @Test fun rejectsBlankNotes() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val testDb = "test-${UUID.randomUUID()}.db"
        try {
            NoteStore(context, testDb).use { db ->
                try {
                    db.save(null, " ", "\n")
                    fail("Blank note was accepted")
                } catch (_: IllegalArgumentException) {
                    assertTrue(db.search("").isEmpty())
                }
            }
        } finally {
            context.deleteDatabase(testDb)
        }
    }
}
