package com.v1vekforge.fieldnote

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import java.util.Locale

internal data class Note(val id: Long, val title: String, val body: String, val updated: Long) {
    val label: String get() = title.ifBlank { "Untitled note" }
}

internal class NoteStore(context: Context, dbName: String = "fieldnote.db") :
    SQLiteOpenHelper(context.applicationContext, dbName, null, 1) {

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE notes (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, body TEXT NOT NULL, updated INTEGER NOT NULL)")
        db.execSQL("CREATE INDEX notes_recent ON notes (updated DESC, id DESC)")
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        error("No migration from version $oldVersion to $newVersion")
    }

    fun search(text: String): List<Note> {
        val query = text.trim().lowercase(Locale.ROOT)
        return readableDatabase.query("notes", null, null, null, null, null, "updated DESC, id DESC")
            .use { cursor ->
                buildList {
                    while (cursor.moveToNext()) {
                        val note = Note(cursor.getLong(0), cursor.getString(1), cursor.getString(2), cursor.getLong(3))
                        if (query.isEmpty() || note.label.lowercase(Locale.ROOT).contains(query) ||
                            note.body.lowercase(Locale.ROOT).contains(query)) add(note)
                    }
                }
            }
    }

    fun get(id: Long): Note? = readableDatabase.query("notes", null, "id = ?", arrayOf(id.toString()), null, null, null)
        .use { if (it.moveToFirst()) Note(it.getLong(0), it.getString(1), it.getString(2), it.getLong(3)) else null }

    fun save(id: Long?, title: String, body: String): Long {
        require(title.isNotBlank() || body.isNotBlank())
        val values = ContentValues().apply {
            put("title", title.trim())
            put("body", body)
            put("updated", System.currentTimeMillis())
        }
        if (id == null) return writableDatabase.insertOrThrow("notes", null, values)
        check(writableDatabase.update("notes", values, "id = ?", arrayOf(id.toString())) == 1)
        return id
    }

    fun delete(id: Long): Boolean =
        writableDatabase.delete("notes", "id = ?", arrayOf(id.toString())) == 1
}
