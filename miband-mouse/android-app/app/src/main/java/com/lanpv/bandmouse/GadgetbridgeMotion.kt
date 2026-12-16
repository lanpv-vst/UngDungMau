package com.lanpv.bandmouse

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.util.Log

/**
 * Nhận luồng gia tốc thô ~90 mẫu/giây của Band 9 từ bản Gadgetbridge đã sửa cho BandMouse
 * (xem docs/gadgetbridge-bandmouse.patch).
 *
 * Gadgetbridge mở "bài tập ẩn 810" trên Band khi nhận [ACTION_START] và gửi mỗi gói 8/53
 * (10 mẫu, ~0,1 s) sang BandMouse bằng [ACTION_DATA]: long[] t, float[] ax, ay, az, gx, gy, gz.
 * Không cần màn hình Notify, không cần Sleep as Android.
 *
 * Gửi lại START mỗi 20 s phòng khi Gadgetbridge nối lại Band.
 */
class GadgetbridgeMotion(
    private val ctx: Context,
    private val onSample: (tMs: Long, x: Float, y: Float, z: Float) -> Unit,
    private val onStatus: (String) -> Unit,
) {
    private val main = Handler(Looper.getMainLooper())
    private var running = false
    private var lastData = 0L
    private var receiving = false

    private val receiver = object : BroadcastReceiver() {
        override fun onReceive(c: Context, i: Intent) {
            if (Build.VERSION.SDK_INT >= 34) {
                val from = sentFromPackage
                if (from != null && !from.startsWith(GB_PREFIX)) return
            }
            when (i.action) {
                ACTION_DATA -> onData(i)
                ACTION_STATE -> onStatus(
                    if (i.getBooleanExtra("active", false)) "Gadgetbridge: đã mở luồng gia tốc trên Band"
                    else "Gadgetbridge: đã đóng luồng gia tốc"
                )
            }
        }
    }

    fun start() {
        if (running) return
        running = true
        val f = IntentFilter().apply { addAction(ACTION_DATA); addAction(ACTION_STATE) }
        if (Build.VERSION.SDK_INT >= 33) ctx.registerReceiver(receiver, f, Context.RECEIVER_EXPORTED)
        else @Suppress("UnspecifiedRegisterReceiverFlag") ctx.registerReceiver(receiver, f)
        main.post(keepalive)
    }

    fun stop() {
        if (!running) return
        running = false
        main.removeCallbacks(keepalive)
        try { ctx.unregisterReceiver(receiver) } catch (_: Exception) {}
        send(ACTION_STOP)
        receiving = false
    }

    private val keepalive = object : Runnable {
        override fun run() {
            if (!running) return
            val now = SystemClock.uptimeMillis()
            if (now - lastData > 3000) {
                if (receiving) { receiving = false; onStatus("Gadgetbridge: mất luồng gia tốc, đang mở lại…") }
                send(ACTION_START)
            }
            main.postDelayed(this, if (receiving) 20_000 else 5_000)
        }
    }

    /** Gửi lệnh cho Gadgetbridge, kèm danh tính BandMouse (Android 14+) để Gadgetbridge biết đúng app gửi. */
    private fun send(action: String) {
        val i = Intent(action)
        if (Build.VERSION.SDK_INT >= 34) {
            val opts = android.app.BroadcastOptions.makeBasic().setShareIdentityEnabled(true)
            ctx.sendBroadcast(i, null, opts.toBundle())
        } else ctx.sendBroadcast(i)
    }

    private fun onData(i: Intent) {
        val ax = i.getFloatArrayExtra("ax") ?: return
        val ay = i.getFloatArrayExtra("ay") ?: return
        val az = i.getFloatArrayExtra("az") ?: return
        val n = minOf(ax.size, ay.size, az.size)
        if (n == 0) return
        val now = SystemClock.uptimeMillis()
        lastData = now
        if (!receiving) { receiving = true; onStatus("Gadgetbridge: đang nhận gia tốc ~90 mẫu/giây ✓") }
        // Gói đến cuối 0,1 s: rải 10 mẫu đều về phía trước (~10 ms/mẫu)
        for (k in 0 until n) {
            // Band chèn một mẫu toàn 0 làm ranh giới gói (thấy cả trong sensors.csv): bỏ qua
            if (ax[k] == 0f && ay[k] == 0f && az[k] == 0f) continue
            onSample(now - (n - 1 - k) * 10L, ax[k], ay[k], az[k])
        }
        if (Log.isLoggable("BandMouseRaw", Log.VERBOSE)) Log.v("BandMouseRaw", "batch $n")
    }

    companion object {
        const val GB_PREFIX = "nodomain.freeyourgadget.gadgetbridge"
        const val ACTION_START = "com.lanpv.bandmouse.motion.START"
        const val ACTION_STOP = "com.lanpv.bandmouse.motion.STOP"
        const val ACTION_DATA = "com.lanpv.bandmouse.motion.DATA"
        const val ACTION_STATE = "com.lanpv.bandmouse.motion.STATE"
    }
}
