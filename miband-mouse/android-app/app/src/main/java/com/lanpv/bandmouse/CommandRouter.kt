package com.lanpv.bandmouse

import org.json.JSONObject

/**
 * Giải mã lệnh JSON từ Band và chuyển tới đích đang chọn:
 *  - PHONE: chính điện thoại này (PhoneController – dịch vụ Trợ năng)
 *  - PC:    máy tính qua Bluetooth HID (HidPeripheral)
 */
class CommandRouter(
    private val hid: HidPeripheral,
    private val target: () -> Target,
    private val setTarget: (Target) -> Unit,
    private val reply: () -> Unit
) {
    enum class Target { PHONE, PC }

    fun handle(raw: String) {
        val o = try { JSONObject(raw) } catch (_: Exception) { return }
        val m = o.optJSONObject("data") ?: o   // một số bản SDK bọc trong {"data":{...}}
        val t = m.optString("t")

        // lệnh chung
        when (t) {
            "hello" -> { reply(); return }
            "tgt" -> { setTarget(if (m.optString("v") == "pc") Target.PC else Target.PHONE); reply(); return }
        }

        if (target() == Target.PHONE) phone(t, m) else pc(t, m)
    }

    /* ---------------- điều khiển điện thoại ---------------- */
    private fun phone(t: String, m: JSONObject) {
        val p = PhoneController.instance ?: run {
            BridgeService.addLog("Chưa bật Trợ năng cho BandMouse – không điều khiển được điện thoại")
            return
        }
        when (t) {
            "g" -> p.swipe(m.optString("d"), m.optDouble("f", 0.5).toFloat(), m.optInt("s", 1) == 1)
            "tap" -> p.tap()
            "dtap" -> p.doubleTap()
            "nav" -> p.nav(m.optString("a"))
            "auto" -> p.autoScroll(m.optInt("v"))
            "m" -> p.moveCursor(m.optInt("x"), m.optInt("y"))
            "b" -> p.button(buttonMask(m), m.optString("a", "c").firstOrNull() ?: 'c')
            "w" -> p.wheel(m.optInt("v"))
            "c" -> p.media(m.optString("u"))
            "k" -> {
                val c = m.optString("c")
                if (c.isNotEmpty()) p.typeChar(c) else p.key(m.optString("k"), mods(m))
            }
        }
    }

    /* ---------------- điều khiển máy tính (HID) ---------------- */
    private fun pc(t: String, m: JSONObject) {
        when (t) {
            "m" -> hid.move(m.optInt("x"), m.optInt("y"))
            "b" -> hid.button(buttonMask(m), m.optString("a", "c").firstOrNull() ?: 'c')
            "w" -> hid.wheel(m.optInt("v"))
            "c" -> KeyMap.consumer[m.optString("u")]?.let { hid.consumer(it) }
            "k" -> {
                val c = m.optString("c")
                val mods = mods(m)
                if (c.isNotEmpty()) {
                    if (mods == 0) hid.typeText(c)
                    else KeyMap.forChar(c[0])?.let { hid.key(it.modifier or mods, it.code) }
                } else KeyMap.forName(m.optString("k"))?.let { hid.key(it.modifier or mods, it.code) }
            }
            // cử chỉ của trang "Điện thoại" khi đang ở chế độ máy tính -> quy về phím/cuộn
            "g" -> when (m.optString("d")) {
                "up" -> hid.wheel(-5)
                "down" -> hid.wheel(5)
                "left" -> key("RIGHT")
                "right" -> key("LEFT")
            }
            "tap" -> hid.button(1, 'c')
            "dtap" -> { hid.button(1, 'c'); hid.button(1, 'c') }
            "nav" -> when (m.optString("a")) {
                "back" -> hid.key(KeyMap.MOD_ALT, 0x50)        // Alt+Left = Back trên trình duyệt
                "home" -> hid.key(KeyMap.MOD_GUI, 0)
                "recents" -> hid.key(KeyMap.MOD_ALT, 0x2B)     // Alt+Tab
            }
        }
    }

    private fun key(name: String) = KeyMap.forName(name)?.let { hid.key(it.modifier, it.code) }

    private fun buttonMask(m: JSONObject) = when (m.optString("b")) { "r" -> 2; "m" -> 4; else -> 1 }

    private fun mods(m: JSONObject): Int {
        var mods = 0
        m.optJSONArray("m")?.let { arr -> for (i in 0 until arr.length()) mods = mods or KeyMap.modifier(arr.optString(i)) }
        return mods
    }
}
