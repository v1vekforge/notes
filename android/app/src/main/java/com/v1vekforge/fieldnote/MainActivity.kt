package com.v1vekforge.fieldnote

import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.text.Editable
import android.text.TextUtils
import android.text.TextWatcher
import android.view.Gravity
import android.view.ViewGroup.LayoutParams.MATCH_PARENT
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import java.text.DateFormat
import java.util.Date

class MainActivity : Activity() {
    private lateinit var store: NoteStore
    private lateinit var items: LinearLayout
    private lateinit var search: EditText

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        store = NoteStore(this)
        val root = screen().apply { isFocusableInTouchMode = true }
        root.addView(label("FIELDNOTE  /  PRIVATE ON THIS DEVICE", 11f, Palette.accent).apply { letterSpacing = .12f })
        root.gap(6)
        val header = LinearLayout(this).apply { gravity = Gravity.CENTER_VERTICAL }
        header.addView(label("Your notes", 32f, serif = true), LinearLayout.LayoutParams(0, -2, 1f))
        header.addView(action("+ New note", true) { openEditor(null) })
        root.addView(header)
        root.gap(12)
        search = EditText(this).apply {
            id = 1001
            hint = "Search notes"
            isSingleLine = true
            setTextColor(Palette.ink)
            setHintTextColor(Palette.subtle)
            setPadding(dp(16), dp(10), dp(16), dp(10))
            minHeight = dp(50)
            background = panel(Palette.card, Palette.line)
        }
        root.addView(search)
        root.gap(10)
        items = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        val scroll = ScrollView(this).apply {
            id = 1002
            clipToPadding = false
            addView(items)
        }
        root.addView(scroll, LinearLayout.LayoutParams(MATCH_PARENT, 0, 1f))
        setContentView(root)
        root.requestFocus()
        search.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) { showNotes() }
            override fun afterTextChanged(s: Editable?) {}
        })
    }

    override fun onResume() { super.onResume(); showNotes() }

    private fun showNotes() {
        items.removeAllViews()
        val query = search.text.toString()
        val notes = store.search(query)
        if (notes.isEmpty()) {
            items.gap(20)
            items.addView(label(if (query.isBlank()) "Nothing written yet" else "No matching notes", 24f, serif = true))
            items.gap(6)
            items.addView(label(if (query.isBlank()) "Tap New note to write your first one." else "Try a different search.", 16f, Palette.subtle))
            return
        }
        val df = DateFormat.getDateTimeInstance(DateFormat.MEDIUM, DateFormat.SHORT)
        for (note in notes) {
            val card = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                setPadding(dp(16), dp(14), dp(16), dp(14))
                background = pressable(Palette.card, Palette.line)
                isFocusable = true
                setOnClickListener { openEditor(note.id) }
            }
            card.addView(label(note.label, 22f, serif = true).apply { maxLines = 2; ellipsize = TextUtils.TruncateAt.END })
            if (note.body.isNotBlank()) {
                card.gap(4)
                card.addView(label(note.body.trim().take(240), 15f, Palette.subtle).apply {
                    maxLines = 2
                    ellipsize = TextUtils.TruncateAt.END
                })
            }
            card.gap(10)
            card.addView(label(df.format(Date(note.updated)), 12f, Palette.subtle))
            items.addView(card)
            items.gap(10)
        }
    }

    private fun openEditor(id: Long?) {
        startActivity(Intent(this, EditorActivity::class.java).apply { if (id != null) putExtra("note", id) })
    }
    override fun onDestroy() { store.close(); super.onDestroy() }
}
