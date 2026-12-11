package com.lanpv.bandmouse

import android.content.Context

/**
 * Bản thay thế khi CHƯA có file SDK Xiaomi Wear (.aar) trong app/libs/.
 * App vẫn chạy được để thử Trợ năng / Bluetooth HID, nhưng không nối được Band.
 * Chép file .aar vào app/libs/ rồi build lại -> Gradle tự dùng bản thật (src/xiaomi).
 */
class BandLink(
    ctx: Context,
    private val onMessage: (String) -> Unit,
    private val onState: (String) -> Unit
) {
    val isConnected: Boolean get() = false

    fun connect() {
        onState("Bản build này CHƯA có SDK Xiaomi Wear – không nối được Band (xem README)")
    }

    fun send(json: String) {}

    fun close() {}
}
