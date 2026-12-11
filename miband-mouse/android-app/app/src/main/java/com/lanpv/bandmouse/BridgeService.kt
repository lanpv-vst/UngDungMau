package com.lanpv.bandmouse

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.os.Build
import android.os.Handler
import android.os.IBinder
import android.os.Looper
import androidx.core.app.NotificationCompat
import androidx.core.app.ServiceCompat
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * Dịch vụ chạy nền: giữ kết nối Band (BandLink) và vai trò HID (HidPeripheral),
 * chuyển tiếp lệnh qua CommandRouter.
 */
class BridgeService : Service() {

    companion object {
        @Volatile var instance: BridgeService? = null
        var hidText = "HID: tắt"; private set
        var bandText = "Band: chưa nối"; private set
        val log = ArrayDeque<String>()
        private val listeners = mutableSetOf<() -> Unit>()
        private val main = Handler(Looper.getMainLooper())

        fun addListener(l: () -> Unit) { listeners += l }
        fun removeListener(l: () -> Unit) { listeners -= l }
        private fun notifyUi() = main.post { listeners.toList().forEach { it() } }

        fun addLog(s: String) {
            synchronized(log) {
                log.addFirst(SimpleDateFormat("HH:mm:ss", Locale.US).format(Date()) + "  " + s)
                while (log.size > 60) log.removeLast()
            }
            notifyUi()
        }

        fun start(ctx: Context) {
            val i = Intent(ctx, BridgeService::class.java)
            if (Build.VERSION.SDK_INT >= 26) ctx.startForegroundService(i) else ctx.startService(i)
        }
    }

    lateinit var hid: HidPeripheral
    private var band: BandLink? = null
    private lateinit var router: CommandRouter
    private var msgCount = 0
    private val media by lazy { MediaRemote(this) }

    /** Bật/tắt chế độ "nút nhạc trên Band" theo cài đặt đã lưu. */
    fun applyMedia() {
        val c = getSharedPreferences("cfg", MODE_PRIVATE)
        if (c.getBoolean("media_on", true)) {
            media.start(
                if (c.getString("media_profile", "video") == "read") MediaRemote.Profile.READ else MediaRemote.Profile.VIDEO,
                useVolume = c.getBoolean("media_vol", false),
                keepPriority = c.getBoolean("media_keep", true)
            )
        } else {
            media.stop()
            addLog("Điều khiển bằng nút nhạc: TẮT")
        }
    }

    /** Đích điều khiển: mặc định là CHÍNH điện thoại này. */
    var target: CommandRouter.Target
        get() = if (getSharedPreferences("cfg", MODE_PRIVATE).getString("target", "phone") == "pc")
            CommandRouter.Target.PC else CommandRouter.Target.PHONE
        set(v) {
            getSharedPreferences("cfg", MODE_PRIVATE).edit()
                .putString("target", if (v == CommandRouter.Target.PC) "pc" else "phone").apply()
            addLog(if (v == CommandRouter.Target.PC) "Đích: MÁY TÍNH (Bluetooth HID)" else "Đích: ĐIỆN THOẠI")
            if (v == CommandRouter.Target.PC) hid.start() else hid.pause()
            sendStatus()
        }

    override fun onCreate() {
        super.onCreate()
        instance = this
        startForegroundCompat()
        App.takeLastCrash(this)?.let { addLog("⚠ LẦN TRƯỚC APP BỊ ĐÓNG DO LỖI – chụp màn hình gửi anh:\n$it") }

        hid = HidPeripheral(this) { _, msg ->
            hidText = "HID: $msg"
            addLog(msg)
            sendStatus()
            updateNotification()
        }
        router = CommandRouter(hid, { target }, { target = it }) { sendStatus() }
        applyMedia()
        if (target == CommandRouter.Target.PC) hid.start()
        connectBand()
    }

    fun connectBand() {
        band?.close()
        band = try {
            BandLink(this,
                onMessage = { raw ->
                    if (++msgCount % 200 == 1) addLog("Nhận từ Band: $raw")
                    router.handle(raw)
                },
                onState = { s -> bandText = "Band: $s"; addLog(s) }
            ).also { it.connect() }
        } catch (e: Throwable) {
            // thiếu file SDK .aar hoặc chưa cài Mi Fitness
            bandText = "Band: lỗi SDK Xiaomi (${e.javaClass.simpleName})"
            addLog(bandText)
            null
        }
    }

    fun sendStatus() {
        val st = when (hid.state) {
            HidPeripheral.State.CONNECTED -> "connected"
            HidPeripheral.State.REGISTERED, HidPeripheral.State.CONNECTING -> "registered"
            else -> "off"
        }
        band?.send(
            JSONObject().put("t", "st").put("hid", st).put("host", hid.hostName)
                .put("tgt", if (target == CommandRouter.Target.PC) "pc" else "phone")
                .put("acc", PhoneController.enabled)
                .toString()
        )
    }

    /** Cho phép thử nghiệm không cần Band: gửi lệnh JSON trực tiếp. */
    fun inject(json: String) = router.handle(json)

    override fun onDestroy() {
        band?.close()
        media.stop()
        hid.stop()
        instance = null
        hidText = "HID: tắt"; bandText = "Band: chưa nối"
        notifyUi()
        super.onDestroy()
    }

    override fun onBind(intent: Intent?): IBinder? = null

    /* ---------------- thông báo foreground ---------------- */
    private fun buildNotification(): Notification {
        val pi = PendingIntent.getActivity(
            this, 0, Intent(this, MainActivity::class.java), PendingIntent.FLAG_IMMUTABLE
        )
        return NotificationCompat.Builder(this, "bridge")
            .setSmallIcon(R.drawable.ic_mouse)
            .setContentTitle("BandMouse đang chạy")
            .setContentText(hidText)
            .setOngoing(true)
            .setContentIntent(pi)
            .build()
    }

    private fun startForegroundCompat() {
        val nm = getSystemService(NotificationManager::class.java)
        if (Build.VERSION.SDK_INT >= 26) {
            nm.createNotificationChannel(NotificationChannel("bridge", "BandMouse", NotificationManager.IMPORTANCE_LOW))
        }
        val type = if (Build.VERSION.SDK_INT >= 29) ServiceInfo.FOREGROUND_SERVICE_TYPE_CONNECTED_DEVICE else 0
        ServiceCompat.startForeground(this, 1, buildNotification(), type)
    }

    private fun updateNotification() {
        getSystemService(NotificationManager::class.java).notify(1, buildNotification())
    }
}
