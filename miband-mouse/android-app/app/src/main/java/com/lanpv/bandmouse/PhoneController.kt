package com.lanpv.bandmouse

import android.accessibilityservice.AccessibilityService
import android.accessibilityservice.GestureDescription
import android.content.Context
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.Path
import android.graphics.PixelFormat
import android.graphics.Rect
import android.media.AudioManager
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.view.Gravity
import android.view.KeyEvent
import android.view.View
import android.view.WindowManager
import android.view.accessibility.AccessibilityEvent
import android.view.accessibility.AccessibilityNodeInfo
import android.view.accessibility.AccessibilityWindowInfo

/**
 * Điều khiển CHÍNH điện thoại bằng Band, thông qua dịch vụ Trợ năng:
 *  - vuốt lên/xuống/trái/phải (lướt TikTok, Facebook, đọc báo, vuốt ảnh ngang)
 *  - chạm, chạm đúp (thả tim), Back / Home / Đa nhiệm
 *  - con trỏ nổi: chuột bay / touchpad trên Band di chuyển con trỏ, click = chạm tại con trỏ
 *  - tự cuộn khi đọc báo
 *  - gõ chữ vào ô đang nhập
 *
 * Người dùng phải bật: Cài đặt → Trợ năng → Ứng dụng đã tải → BandMouse.
 */
class PhoneController : AccessibilityService() {

    companion object {
        @Volatile var instance: PhoneController? = null
        val enabled: Boolean get() = instance != null
    }

    private val main = Handler(Looper.getMainLooper())
    private var cursorView: View? = null
    private var cursorParams: WindowManager.LayoutParams? = null
    private var cx = 0f
    private var cy = 0f
    private var dragStart: Pair<Float, Float>? = null

    private var wheelAcc = 0
    private var autoLevel = 0

    private val w get() = resources.displayMetrics.widthPixels.toFloat()
    private val h get() = resources.displayMetrics.heightPixels.toFloat()

    override fun onServiceConnected() {
        instance = this
        cx = w / 2; cy = h / 2
        BridgeService.addLog("Trợ năng đã bật – điều khiển điện thoại sẵn sàng")
        applyFlick()
    }

    override fun onDestroy() {
        instance = null
        flickReader?.stop()
        main.post { hideCursor() }
        super.onDestroy()
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {}
    override fun onInterrupt() {}

    /* ======================= hất cổ tay (gia tốc từ Gadgetbridge hoặc Notify) ======================= */

    private var flickReader: NotifySensorReader? = null
    private var gbMotion: GadgetbridgeMotion? = null
    private val flick = FlickDetector()
    private val flick90 = FlickDetector(peakWindowMs = 120, refractoryMs = 450)
    private var lastGbSample = 0L
    private var statN = 0; private var statMax = 0f; private var statT = 0L

    /** Bật/tắt theo cài đặt "flick_on". Gọi lại khi người dùng đổi công tắc. */
    fun applyFlick() = main.post {
        val c = getSharedPreferences("cfg", MODE_PRIVATE)
        val on = c.getBoolean("flick_on", false)
        val level = c.getInt("flick_level", 4)
        flick.threshold = FlickDetector.thresholdFor(level)
        flick90.threshold = FlickDetector.thresholdFor90Hz(level)
        if (!on) {
            flickReader?.stop(); flickReader = null
            gbMotion?.stop(); gbMotion = null
            return@post
        }
        if (gbMotion == null) {
            gbMotion = GadgetbridgeMotion(this, { t, x, y, z ->
                lastGbSample = t
                // Ghi mẫu thô để phân tích: adb shell setprop log.tag.BandMouseRaw VERBOSE
                if (rawLog) android.util.Log.v("BandMouseRaw", "$t;$x;$y;$z")
                stat(t, x, y, z, "GB")
                val jolt = flick90.lastJolt
                if (flick90.feed(t, x, y, z)) reportFlick(flick90, "GB")
                else if (flick90.lastJolt != jolt) android.util.Log.d("BandMouse", "Bỏ qua va chạm (không phải hất tay)")
            }, { msg -> BridgeService.addLog(msg) })
        }
        gbMotion?.start()
        if (flickReader == null) {
            flickReader = NotifySensorReader(this, { t, x, y, z ->
                if (t - lastGbSample < 2000) return@NotifySensorReader   // đã có luồng 90 Hz thì bỏ qua Notify
                stat(t, x, y, z, "Notify")
                if (flick.feed(t, x, y, z)) reportFlick(flick, "Notify")
            }, { found ->
                BridgeService.addLog(
                    if (found) "Hất cổ tay: đang nhận gia tốc từ Notify ✓"
                    else "Hất cổ tay: chưa thấy màn hình Kiểm tra cảm biến của Notify"
                )
            })
        }
        flickReader?.start()
    }

    private var rawLog = false

    private fun stat(t: Long, x: Float, y: Float, z: Float, src: String) {
        val dev = kotlin.math.abs(kotlin.math.sqrt(x * x + y * y + z * z) - FlickDetector.G)
        statN++; if (dev > statMax) statMax = dev
        if (t - statT >= 3000) {
            rawLog = android.util.Log.isLoggable("BandMouseRaw", android.util.Log.VERBOSE)
            android.util.Log.d("BandMouse", "flick stat $src: ${statN} mẫu/${t - statT}ms, lệch max %.1f".format(statMax))
            statN = 0; statMax = 0f; statT = t
        }
    }

    private fun reportFlick(det: FlickDetector, src: String) {
        val d = det.lastDyn; val g = det.gravity()
        val dirText = when (det.lastDir) { 1 -> "LÊN"; -1 -> "XUỐNG"; else -> "?" }
        val msg = "Hất $dirText ($src): lệch %.1f · chuyển động (%.1f, %.1f, %.1f) · trọng lực (%.1f, %.1f, %.1f)"
            .format(det.lastDev, d[0], d[1], d[2], g[0], g[1], g[2])
        android.util.Log.d("BandMouse", msg)
        if (getSharedPreferences("cfg", MODE_PRIVATE).getBoolean("flick_log", false)) BridgeService.addLog(msg)
        onFlick(det.lastDir)
    }

    /** dir: +1 hất lên = video tiếp / cuộn xuống; −1 hất xuống = video trước / cuộn lên; 0 = như hất lên. */
    private fun onFlick(dir: Int) {
        val back = dir < 0 && getSharedPreferences("cfg", MODE_PRIVATE).getBoolean("flick_dir", true)
        val read = getSharedPreferences("cfg", MODE_PRIVATE).getString("media_profile", "video") == "read"
        // Notify đang chiếm một phần màn hình: vuốt trong cửa sổ app kia (TikTok…), không vuốt giữa màn hình.
        val r = targetWindowBounds()
        val len = r.height() * 0.5f
        val sgn = if (back) -1 else 1   // ngón tay đi lên = nội dung tiếp; đi xuống = quay lại
        val p = Path().apply {
            moveTo(r.exactCenterX(), r.exactCenterY() + sgn * len / 2)
            lineTo(r.exactCenterX(), r.exactCenterY() - sgn * len / 2)
        }
        android.util.Log.d("BandMouse", "swipe in $r")
        val stroke = GestureDescription.StrokeDescription(p, 0, if (read) 450 else 180)
        val ok = dispatchGesture(GestureDescription.Builder().addStroke(stroke).build(), object : GestureResultCallback() {
            override fun onCompleted(g: GestureDescription?) { android.util.Log.d("BandMouse", "swipe done") }
            override fun onCancelled(g: GestureDescription?) { android.util.Log.d("BandMouse", "swipe CANCELLED") }
        }, null)
        if (!ok) android.util.Log.d("BandMouse", "dispatchGesture refused")
    }

    /** Khung của cửa sổ app lớn nhất không phải Notify / BandMouse / hệ thống. */
    private fun targetWindowBounds(): Rect {
        var best: Rect? = null
        for (win in windows) {
            if (win.type != AccessibilityWindowInfo.TYPE_APPLICATION) continue
            val pkg = win.root?.packageName?.toString() ?: continue
            if (pkg == NotifySensorReader.PKG || pkg == packageName) continue
            val b = Rect().also { win.getBoundsInScreen(it) }
            if (best == null || (win.isActive && !b.isEmpty) || b.width() * b.height() > best.width() * best.height()) {
                best = b
                if (win.isActive) break
            }
        }
        return best?.takeIf { !it.isEmpty } ?: Rect(0, 0, w.toInt(), h.toInt())
    }

    /* ======================= cử chỉ cơ bản ======================= */

    private fun dispatch(path: Path, durationMs: Long) {
        val stroke = GestureDescription.StrokeDescription(path, 0, durationMs)
        dispatchGesture(GestureDescription.Builder().addStroke(stroke).build(), null, null)
    }

    /**
     * Vuốt theo hướng NGÓN TAY. d = up|down|left|right.
     * frac = độ dài so với màn hình; fast = vuốt nhanh (có quán tính, dùng cho TikTok / lật trang).
     */
    fun swipe(d: String, frac: Float = 0.5f, fast: Boolean = true) = main.post {
        val len = frac.coerceIn(0.05f, 0.8f)
        val p = Path()
        val midX = w / 2; val midY = h / 2
        when (d) {
            "up" -> { p.moveTo(midX, midY + h * len / 2); p.lineTo(midX, midY - h * len / 2) }
            "down" -> { p.moveTo(midX, midY - h * len / 2); p.lineTo(midX, midY + h * len / 2) }
            "left" -> { p.moveTo(midX + w * len / 2 + w * 0.1f, midY); p.lineTo(midX - w * len / 2, midY) }
            "right" -> { p.moveTo(midX - w * len / 2 - w * 0.1f, midY); p.lineTo(midX + w * len / 2, midY) }
            else -> return@post
        }
        dispatch(p, if (fast) 180 else 450)
    }

    fun tap(x: Float = w / 2, y: Float = h / 2) = main.post {
        dispatch(Path().apply { moveTo(x, y) }, 40)
    }

    /** Chạm đúp (thả tim TikTok/Instagram). */
    fun doubleTap(x: Float = w / 2, y: Float = h / 2) = main.post {
        val b = GestureDescription.Builder()
        b.addStroke(GestureDescription.StrokeDescription(Path().apply { moveTo(x, y) }, 0, 40))
        b.addStroke(GestureDescription.StrokeDescription(Path().apply { moveTo(x + 1, y + 1) }, 120, 40))
        dispatchGesture(b.build(), null, null)
    }

    fun longPress(x: Float = cx, y: Float = cy) = main.post {
        dispatch(Path().apply { moveTo(x, y) }, 700)
    }

    fun nav(a: String) {
        when (a) {
            "back" -> performGlobalAction(GLOBAL_ACTION_BACK)
            "home" -> performGlobalAction(GLOBAL_ACTION_HOME)
            "recents" -> performGlobalAction(GLOBAL_ACTION_RECENTS)
            "notif" -> performGlobalAction(GLOBAL_ACTION_NOTIFICATIONS)
            "lock" -> if (Build.VERSION.SDK_INT >= 28) performGlobalAction(GLOBAL_ACTION_LOCK_SCREEN)
            "shot" -> if (Build.VERSION.SDK_INT >= 28) performGlobalAction(GLOBAL_ACTION_TAKE_SCREENSHOT)
        }
    }

    /* ======================= cuộn bánh xe ======================= */

    /** Gom các nấc cuộn trong 120 ms rồi vuốt một lần (vuốt chậm, không quán tính -> đọc báo dễ). */
    fun wheel(v: Int) = main.post {
        val first = wheelAcc == 0
        wheelAcc += v
        if (first) main.postDelayed({
            val n = wheelAcc; wheelAcc = 0
            if (n != 0) swipe(if (n < 0) "up" else "down", (0.12f * kotlin.math.abs(n)).coerceAtMost(0.7f), fast = false)
        }, 120)
    }

    /** Tự cuộn khi đọc: level 0 = tắt, 1..3 = chậm..nhanh. */
    fun autoScroll(level: Int) = main.post {
        autoLevel = level.coerceIn(0, 3)
        main.removeCallbacks(autoTick)
        if (autoLevel > 0) main.postDelayed(autoTick, 500)
        BridgeService.addLog(if (autoLevel == 0) "Tắt tự cuộn" else "Tự cuộn mức $autoLevel")
    }

    private val autoTick = object : Runnable {
        override fun run() {
            if (autoLevel == 0) return
            swipe("up", 0.18f, fast = false)
            main.postDelayed(this, longArrayOf(0, 4000, 2500, 1400)[autoLevel])
        }
    }

    /* ======================= con trỏ nổi ======================= */

    fun moveCursor(dx: Int, dy: Int) = main.post {
        showCursor()
        val k = resources.displayMetrics.density * 0.9f   // đổi đơn vị Band -> pixel điện thoại
        cx = (cx + dx * k).coerceIn(0f, w - 1)
        cy = (cy + dy * k).coerceIn(0f, h - 1)
        placeCursor()
    }

    fun button(mask: Int, action: Char) = main.post {
        when {
            mask == 2 -> { if (action != 'u') longPress() }          // phải = nhấn giữ
            action == 'd' -> dragStart = cx to cy
            action == 'u' -> {
                val s = dragStart ?: return@post
                dragStart = null
                dispatch(Path().apply { moveTo(s.first, s.second); lineTo(cx, cy) }, 500)
            }
            else -> {
                // ẩn con trỏ trong lúc chạm để không che điểm chạm
                tap(cx, cy)
            }
        }
    }

    private fun showCursor() {
        main.removeCallbacks(hideRunnable)
        main.postDelayed(hideRunnable, 6000)
        if (cursorView != null) return
        val size = (resources.displayMetrics.density * 22).toInt()
        val v = object : View(this) {
            val fill = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0xCC1E88E5.toInt() }
            val ring = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0xFFFFFFFF.toInt(); style = Paint.Style.STROKE; strokeWidth = 4f }
            override fun onDraw(c: Canvas) {
                val r = width / 2f - 3
                c.drawCircle(width / 2f, height / 2f, r, fill)
                c.drawCircle(width / 2f, height / 2f, r, ring)
            }
        }
        val lp = WindowManager.LayoutParams(
            size, size,
            WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or
                WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE or
                WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
            PixelFormat.TRANSLUCENT
        ).apply { gravity = Gravity.TOP or Gravity.START }
        (getSystemService(Context.WINDOW_SERVICE) as WindowManager).addView(v, lp)
        cursorView = v; cursorParams = lp
        placeCursor()
    }

    private fun placeCursor() {
        val v = cursorView ?: return
        val lp = cursorParams ?: return
        lp.x = (cx - lp.width / 2).toInt(); lp.y = (cy - lp.height / 2).toInt()
        (getSystemService(Context.WINDOW_SERVICE) as WindowManager).updateViewLayout(v, lp)
    }

    private val hideRunnable = Runnable { hideCursor() }

    private fun hideCursor() {
        cursorView?.let { (getSystemService(Context.WINDOW_SERVICE) as WindowManager).removeView(it) }
        cursorView = null
    }

    /* ======================= gõ chữ & phím ======================= */

    private fun focusedInput(): AccessibilityNodeInfo? =
        rootInActiveWindow?.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)?.takeIf { it.isEditable }

    fun typeChar(c: String) = main.post {
        val node = focusedInput() ?: return@post
        val cur = if (node.text != null && !node.isShowingHintTextCompat()) node.text.toString() else ""
        setText(node, cur + c)
    }

    private fun AccessibilityNodeInfo.isShowingHintTextCompat() =
        Build.VERSION.SDK_INT >= 26 && isShowingHintText

    private fun setText(node: AccessibilityNodeInfo, s: String) {
        val args = Bundle().apply { putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, s) }
        node.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, args)
    }

    /** Phím đặc biệt khi điều khiển điện thoại. */
    fun key(name: String, mods: Int) = main.post {
        val n = name.uppercase()
        when {
            n == "TAB" && mods and KeyMap.MOD_ALT != 0 -> nav("recents")
            n == "F4" && mods and KeyMap.MOD_ALT != 0 -> nav("home")
            n == "BACKSPACE" -> {
                val node = focusedInput()
                if (node == null) nav("back")
                else node.text?.toString()?.takeIf { it.isNotEmpty() && !node.isShowingHintTextCompat() }
                    ?.let { setText(node, it.dropLast(1)) }
            }
            n == "ENTER" -> {
                val node = focusedInput()
                if (node != null && Build.VERSION.SDK_INT >= 30) {
                    node.performAction(AccessibilityNodeInfo.AccessibilityAction.ACTION_IME_ENTER.id)
                } else tap()
            }
            n == "ESC" -> nav("back")
            n == "GUI" -> nav("home")
            n == "UP" || n == "PAGEUP" -> swipe("down", 0.5f, fast = false)     // nội dung đi xuống = xem phần trên
            n == "DOWN" || n == "PAGEDOWN" -> swipe("up", 0.5f, fast = false)
            n == "LEFT" -> swipe("right", 0.6f)   // ảnh/slide trước
            n == "RIGHT" -> swipe("left", 0.6f)   // ảnh/slide sau
            n == "F5" -> tap()
        }
    }

    fun media(u: String) {
        val am = getSystemService(Context.AUDIO_SERVICE) as AudioManager
        when (u) {
            "VOLUP" -> am.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_RAISE, AudioManager.FLAG_SHOW_UI)
            "VOLDOWN" -> am.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_LOWER, AudioManager.FLAG_SHOW_UI)
            "MUTE" -> am.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_TOGGLE_MUTE, AudioManager.FLAG_SHOW_UI)
            else -> {
                val code = when (u) {
                    "NEXT" -> KeyEvent.KEYCODE_MEDIA_NEXT
                    "PREV" -> KeyEvent.KEYCODE_MEDIA_PREVIOUS
                    "STOP" -> KeyEvent.KEYCODE_MEDIA_STOP
                    else -> KeyEvent.KEYCODE_MEDIA_PLAY_PAUSE
                }
                val t = SystemClock.uptimeMillis()
                am.dispatchMediaKeyEvent(KeyEvent(t, t, KeyEvent.ACTION_DOWN, code, 0))
                am.dispatchMediaKeyEvent(KeyEvent(t, t, KeyEvent.ACTION_UP, code, 0))
            }
        }
    }
}
