package com.lanpv.bandmouse

import org.json.JSONObject

/** Giải mã lệnh JSON từ Band và chuyển sang report HID. */
class CommandRouter(private val hid: HidPeripheral, private val reply: () -> Unit) {

    fun handle(raw: String) {
        val o = try { JSONObject(raw) } catch (_: Exception) { return }
        // một số bản SDK bọc dữ liệu trong {"data": {...}}
        val m = o.optJSONObject("data") ?: o
        when (m.optString("t")) {
            "m" -> hid.move(m.optInt("x"), m.optInt("y"))
            "b" -> {
                val mask = when (m.optString("b")) { "r" -> 2; "m" -> 4; else -> 1 }
                hid.button(mask, m.optString("a", "c").firstOrNull() ?: 'c')
            }
            "w" -> hid.wheel(m.optInt("v"))
            "k" -> key(m)
            "c" -> KeyMap.consumer[m.optString("u")]?.let { hid.consumer(it) }
            "hello" -> reply()
        }
    }

    private fun key(m: JSONObject) {
        var mods = 0
        m.optJSONArray("m")?.let { arr -> for (i in 0 until arr.length()) mods = mods or KeyMap.modifier(arr.optString(i)) }
        val c = m.optString("c")
        if (c.isNotEmpty()) {
            if (mods == 0) hid.typeText(c)
            else KeyMap.forChar(c[0])?.let { hid.key(it.modifier or mods, it.code) }
            return
        }
        KeyMap.forName(m.optString("k"))?.let { hid.key(it.modifier or mods, it.code) }
    }
}
