package com.v1vekforge.fieldnote

import android.app.Activity
import android.content.Context
import android.content.res.ColorStateList
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.RippleDrawable
import android.os.Build
import android.view.View
import android.view.WindowInsets
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView

internal object Palette {
    val paper = Color.rgb(246, 243, 234)
    val card = Color.rgb(255, 253, 247)
    val ink = Color.rgb(23, 42, 36)
    val subtle = Color.rgb(80, 99, 89)
    val accent = Color.rgb(25, 75, 60)
    val line = Color.rgb(208, 216, 204)
}

internal fun Context.dp(n: Int) = (n * resources.displayMetrics.density + .5f).toInt()

internal fun Context.panel(color: Int, border: Int = color) = GradientDrawable().apply {
    setColor(color)
    cornerRadius = dp(16).toFloat()
    setStroke(dp(1), border)
}

internal fun Context.pressable(color: Int, border: Int = color) =
    RippleDrawable(ColorStateList.valueOf(0x290d7755), panel(color, border), null)

internal fun Context.label(value: String, size: Float, color: Int = Palette.ink, serif: Boolean = false) =
    TextView(this).apply {
        text = value
        textSize = size
        setTextColor(color)
        if (serif) typeface = Typeface.create("serif", Typeface.NORMAL)
    }

internal fun Context.action(value: String, primary: Boolean, clicked: () -> Unit) = Button(this).apply {
    text = value
    isAllCaps = false
    textSize = 14f
    minHeight = dp(48)
    minimumHeight = dp(48)
    setPadding(dp(16), dp(8), dp(16), dp(8))
    setTextColor(if (primary) Color.WHITE else Palette.accent)
    background = if (primary) pressable(Palette.accent) else pressable(Palette.card, Palette.line)
    setOnClickListener { clicked() }
}

internal fun Activity.screen(): LinearLayout = LinearLayout(this).apply {
    orientation = LinearLayout.VERTICAL
    setBackgroundColor(Palette.paper)
    val side = dp(20)
    setPadding(side, dp(16), side, dp(12))
    if (Build.VERSION.SDK_INT >= 35) {
        setOnApplyWindowInsetsListener { v, insets ->
            val bars = insets.getInsets(WindowInsets.Type.systemBars() or WindowInsets.Type.displayCutout() or WindowInsets.Type.ime())
            v.setPadding(side + bars.left, dp(16) + bars.top, side + bars.right, dp(12) + bars.bottom)
            insets
        }
    }
}

internal fun LinearLayout.gap(height: Int) = addView(View(context), LinearLayout.LayoutParams(1, context.dp(height)))
