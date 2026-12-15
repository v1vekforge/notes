package com.v1vekforge.fieldnote

import android.app.Activity
import android.app.AlertDialog
import android.os.Build
import android.os.Bundle
import android.text.InputFilter
import android.text.InputType
import android.view.Gravity
import android.view.ViewGroup.LayoutParams.MATCH_PARENT
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.Toast
import android.window.OnBackInvokedDispatcher

class EditorActivity : Activity() {
    private lateinit var store: NoteStore
    private lateinit var titleField: EditText
    private lateinit var bodyField: EditText
    private var original: Note? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        store = NoteStore(this)
        val id = intent.getLongExtra("note", -1)
        original = if (id != -1L) store.get(id) else null
        if (id != -1L && original == null) { finish(); return }
        val root = screen().apply { isFocusableInTouchMode = true }
        val bar = LinearLayout(this).apply { gravity = Gravity.CENTER_VERTICAL }
        bar.addView(action("Back", false) { leave() })
        bar.addView(label("", 14f), LinearLayout.LayoutParams(0, 1, 1f))
        bar.addView(action("Save note", true) { save() })
        root.addView(bar)
        root.gap(14)
        val fields = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        fields.addView(label(if (original == null) "New note" else "Edit note", 28f, serif = true))
        fields.gap(10)
        titleField = input("Title", 1003, 160, true).apply { setText(original?.title.orEmpty()) }
        val titleLabel = label("Title", 14f, Palette.subtle).apply { labelFor = titleField.id }
        fields.addView(titleLabel)
        fields.gap(4)
        fields.addView(titleField)
        fields.gap(12)
        bodyField = input("Write something…", 1004, 50000, false).apply { setText(original?.body.orEmpty()) }
        fields.addView(label("Note", 14f, Palette.subtle).apply { labelFor = bodyField.id })
        fields.gap(4)
        fields.addView(bodyField)
        fields.gap(12)
        if (original != null) fields.addView(action("Delete note", false) { confirmDelete() })
        val scroll = ScrollView(this).apply { this.id = 1005; addView(fields) }
        root.addView(scroll, LinearLayout.LayoutParams(MATCH_PARENT, 0, 1f))
        setContentView(root)
        root.requestFocus()
        if (Build.VERSION.SDK_INT >= 33) onBackInvokedDispatcher.registerOnBackInvokedCallback(
            OnBackInvokedDispatcher.PRIORITY_DEFAULT
        ) { leave() }
    }

    private fun input(prompt: String, viewId: Int, max: Int, single: Boolean) = EditText(this).apply {
        id = viewId
        hint = prompt
        setTextColor(Palette.ink)
        setHintTextColor(Palette.subtle)
        textSize = if (single) 22f else 17f
        filters = arrayOf(InputFilter.LengthFilter(max))
        if (single) {
            isSingleLine = true
            inputType = InputType.TYPE_CLASS_TEXT or InputType.TYPE_TEXT_FLAG_CAP_SENTENCES
        } else {
            inputType = InputType.TYPE_CLASS_TEXT or InputType.TYPE_TEXT_FLAG_MULTI_LINE or InputType.TYPE_TEXT_FLAG_CAP_SENTENCES
            gravity = Gravity.TOP or Gravity.START
            minLines = 7
        }
        setPadding(dp(14), dp(12), dp(14), dp(12))
        background = panel(Palette.card, Palette.line)
    }

    private fun save() {
        val title = titleField.text.toString()
        val body = bodyField.text.toString()
        if (title.isBlank() && body.isBlank()) {
            titleField.error = "Add a title or some text first"
            return
        }
        runCatching { store.save(original?.id, title, body) }
            .onSuccess { finish() }
            .onFailure { Toast.makeText(this, "Couldn’t save. Try again.", Toast.LENGTH_LONG).show() }
    }

    private fun confirmDelete() {
        val id = original?.id ?: return
        AlertDialog.Builder(this).setTitle("Delete this note?")
            .setMessage("This can’t be undone.")
            .setNegativeButton("Cancel", null)
            .setPositiveButton("Delete") { _, _ ->
                runCatching { store.delete(id) }
                    .onSuccess { finish() }
                    .onFailure { Toast.makeText(this, "Couldn’t delete. Try again.", Toast.LENGTH_LONG).show() }
            }.show()
    }

    private fun leave() {
        val changed = titleField.text.toString() != original?.title.orEmpty() ||
            bodyField.text.toString() != original?.body.orEmpty()
        if (!changed) { finish(); return }
        AlertDialog.Builder(this).setTitle("Unsaved changes")
            .setPositiveButton("Save") { _, _ -> save() }
            .setNeutralButton("Keep editing", null)
            .setNegativeButton("Discard") { _, _ -> finish() }.show()
    }

    @Deprecated("Used on Android 12 and earlier")
    override fun onBackPressed() { leave() }

    override fun onDestroy() { store.close(); super.onDestroy() }
}
