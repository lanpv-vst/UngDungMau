package com.lanpv.bandmouse

import android.accessibilityservice.AccessibilityService
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.view.accessibility.AccessibilityNodeInfo

/**
 * Đọc gia tốc live của Band từ màn hình "Kiểm tra cảm biến" của Notify for Xiaomi
 * (Notify → Sleep as Android → Kiểm tra cảm biến, activity com.mc.xiaomi1/.ui.sensors.SensorsActivity).
 *
 * Notify không phát luồng gia tốc cho app khác (broadcast nội bộ, pkg=com.mc.xiaomi1), nhưng 3 số trên đầu
 * biểu đồ là TextView thật: textViewLegendX/Y/Z, dạng "X 1.7717092". Dịch vụ Trợ năng đọc được, kể cả khi
 * Notify nằm ở cửa sổ nổi / chia đôi màn hình và app khác (TikTok) đang được dùng, nhờ cờ
 * flagRetrieveInteractiveWindows.
 *
 * Đọc ~12 lần/giây (Notify cập nhật ~10 lần/giây). Chỉ đưa mẫu mới (số khác lần trước) vào [onSample].
 */
class NotifySensorReader(
    private val service: AccessibilityService,
    private val onSample: (tMs: Long, x: Float, y: Float, z: Float) -> Unit,
    private val onStatus: (found: Boolean) -> Unit,
) {
    private val main = Handler(Looper.getMainLooper())
    private var running = false
    private var lastText = ""
    private var found: Boolean? = null

    fun start() {
        if (running) return
        running = true
        found = null
        main.post(tick)
    }

    fun stop() {
        running = false
        main.removeCallbacks(tick)
    }

    private val tick = object : Runnable {
        override fun run() {
            if (!running) return
            val ok = try { readOnce() } catch (_: Exception) { false }
            if (ok != found) { found = ok; onStatus(ok) }
            // Không thấy màn hình Notify thì đọc thưa lại cho đỡ tốn pin
            main.postDelayed(this, if (ok) PERIOD_MS else IDLE_MS)
        }
    }

    private fun readOnce(): Boolean {
        val root = notifyRoot() ?: return false
        val x = value(root, "X") ?: return false.also { log("Thấy Notify nhưng không đọc được X") }
        val y = value(root, "Y") ?: return false
        val z = value(root, "Z") ?: return false
        val key = "$x;$y;$z"
        if (key != lastText) {
            lastText = key
            log("Notify X=$x Y=$y Z=$z")
            onSample(SystemClock.uptimeMillis(), x, y, z)
        }
        return true
    }

    private fun notifyRoot(): AccessibilityNodeInfo? {
        for (w in service.windows) {
            val r = w.root ?: continue
            if (r.packageName == PKG) return r
        }
        return null
    }

    private fun value(root: AccessibilityNodeInfo, axis: String): Float? {
        val node = root.findAccessibilityNodeInfosByViewId("$PKG:id/textViewLegend$axis").firstOrNull()
            ?: findByPrefix(root, "$axis ")
            ?: return null
        return parse(node.text?.toString() ?: return null)
    }

    /** Dự phòng khi không tìm được theo mã: ô chữ bắt đầu bằng "X " / "Y " / "Z ". */
    private fun findByPrefix(n: AccessibilityNodeInfo, prefix: String, depth: Int = 0): AccessibilityNodeInfo? {
        if (n.text?.startsWith(prefix) == true && parse(n.text.toString()) != null) return n
        if (depth > 12) return null
        for (i in 0 until n.childCount) {
            val c = n.getChild(i) ?: continue
            findByPrefix(c, prefix, depth + 1)?.let { return it }
        }
        return null
    }

    private var lastLog = 0L
    private fun log(s: String) {
        val now = SystemClock.uptimeMillis()
        if (now - lastLog > 5000) { lastLog = now; android.util.Log.d("BandMouse", s) }
    }

    companion object {
        const val PKG = "com.mc.xiaomi1"
        private const val PERIOD_MS = 80L
        private const val IDLE_MS = 1000L

        /** "X 1.7717092" / "Y -6,37" → số. */
        fun parse(s: String): Float? =
            Regex("-?\\d+(?:[.,]\\d+)?").find(s)?.value?.replace(',', '.')?.toFloatOrNull()
    }
}
