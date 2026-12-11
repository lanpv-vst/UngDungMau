package com.lanpv.bandmouse

/** Bảng chuyển ký tự / tên phím sang mã HID (bố cục bàn phím US). */
object KeyMap {
    const val MOD_CTRL = 0x01
    const val MOD_SHIFT = 0x02
    const val MOD_ALT = 0x04
    const val MOD_GUI = 0x08

    data class Stroke(val modifier: Int, val code: Int)

    private val plain = HashMap<Char, Int>()
    private val shifted = HashMap<Char, Int>()

    init {
        for (i in 0 until 26) {
            plain['a' + i] = 0x04 + i
            shifted['A' + i] = 0x04 + i
        }
        "1234567890".forEachIndexed { i, c -> plain[c] = 0x1E + i }
        "!@#$%^&*()".forEachIndexed { i, c -> shifted[c] = 0x1E + i }
        mapOf(
            ' ' to 0x2C, '\n' to 0x28, '\t' to 0x2B,
            '-' to 0x2D, '=' to 0x2E, '[' to 0x2F, ']' to 0x30, '\\' to 0x31,
            ';' to 0x33, '\'' to 0x34, '`' to 0x35, ',' to 0x36, '.' to 0x37, '/' to 0x38
        ).forEach { (c, k) -> plain[c] = k }
        mapOf(
            '_' to 0x2D, '+' to 0x2E, '{' to 0x2F, '}' to 0x30, '|' to 0x31,
            ':' to 0x33, '"' to 0x34, '~' to 0x35, '<' to 0x36, '>' to 0x37, '?' to 0x38
        ).forEach { (c, k) -> shifted[c] = k }
    }

    fun forChar(c: Char): Stroke? {
        plain[c]?.let { return Stroke(0, it) }
        shifted[c]?.let { return Stroke(MOD_SHIFT, it) }
        return null
    }

    private val named = mapOf(
        "ENTER" to 0x28, "ESC" to 0x29, "BACKSPACE" to 0x2A, "TAB" to 0x2B, "SPACE" to 0x2C,
        "INSERT" to 0x49, "HOME" to 0x4A, "PAGEUP" to 0x4B, "DELETE" to 0x4C, "END" to 0x4D,
        "PAGEDOWN" to 0x4E, "RIGHT" to 0x4F, "LEFT" to 0x50, "DOWN" to 0x51, "UP" to 0x52,
        "F1" to 0x3A, "F2" to 0x3B, "F3" to 0x3C, "F4" to 0x3D, "F5" to 0x3E, "F6" to 0x3F,
        "F7" to 0x40, "F8" to 0x41, "F9" to 0x42, "F10" to 0x43, "F11" to 0x44, "F12" to 0x45
    )

    /** Tên phím: ENTER, F5, LEFT... hoặc 1 chữ cái (dùng cho tổ hợp Ctrl+C). "GUI" = chỉ nhấn phím Windows. */
    fun forName(name: String): Stroke? {
        val n = name.uppercase()
        if (n == "GUI") return Stroke(MOD_GUI, 0)
        named[n]?.let { return Stroke(0, it) }
        if (n.length == 1) return forChar(n[0].lowercaseChar())
        return null
    }

    fun modifier(name: String): Int = when (name.uppercase()) {
        "CTRL" -> MOD_CTRL
        "SHIFT" -> MOD_SHIFT
        "ALT" -> MOD_ALT
        "GUI", "WIN", "CMD" -> MOD_GUI
        else -> 0
    }

    val consumer = mapOf(
        "PLAY" to 0xCD, "NEXT" to 0xB5, "PREV" to 0xB6, "STOP" to 0xB7,
        "VOLUP" to 0xE9, "VOLDOWN" to 0xEA, "MUTE" to 0xE2
    )
}
