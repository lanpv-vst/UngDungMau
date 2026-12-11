package com.lanpv.bandmouse

import android.annotation.SuppressLint
import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothClass
import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
import android.bluetooth.BluetoothHidDeviceAppQosSettings
import android.bluetooth.BluetoothHidDeviceAppSdpSettings
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import android.content.Context
import java.util.concurrent.Executors
import java.util.concurrent.ScheduledFuture
import java.util.concurrent.TimeUnit
import kotlin.math.abs
import kotlin.math.roundToInt

/**
 * Biến điện thoại thành thiết bị Bluetooth HID (chuột + bàn phím + media),
 * cùng nguyên lý với WearMouse (BluetoothHidDevice, Android 9+).
 *
 * Chuyển động chuột được làm mượt: gói từ Band (~25 Hz) được "trải" ra
 * thành nhiều report nhỏ ở nhịp 125 Hz để con trỏ không bị giật.
 */
@SuppressLint("MissingPermission")
class HidPeripheral(private val ctx: Context, private val onState: (State, String) -> Unit) {

    enum class State { OFF, REGISTERED, CONNECTING, CONNECTED }

    private val adapter: BluetoothAdapter? =
        (ctx.getSystemService(Context.BLUETOOTH_SERVICE) as BluetoothManager).adapter
    private var hid: BluetoothHidDevice? = null
    private var host: BluetoothDevice? = null
    private val exec = Executors.newSingleThreadScheduledExecutor()
    private var ticker: ScheduledFuture<*>? = null

    // trạng thái chuột (chỉ truy cập trên thread exec)
    private var pendX = 0.0
    private var pendY = 0.0
    private var buttons = 0

    var state = State.OFF
        private set
    val hostName: String get() = host?.name ?: host?.address ?: ""

    /* ---------------- đăng ký profile ---------------- */
    fun start() {
        if (hid != null) { register(); return }
        val a = adapter ?: run { onState(State.OFF, "Máy không có Bluetooth"); return }
        if (!a.isEnabled) { onState(State.OFF, "Bluetooth đang tắt"); return }
        a.getProfileProxy(ctx, object : BluetoothProfile.ServiceListener {
            override fun onServiceConnected(profile: Int, proxy: BluetoothProfile) {
                if (profile != BluetoothProfile.HID_DEVICE) return
                hid = proxy as BluetoothHidDevice
                register()
            }
            override fun onServiceDisconnected(profile: Int) {
                hid = null
                setState(State.OFF, "Mất dịch vụ HID")
            }
        }, BluetoothProfile.HID_DEVICE)
    }

    private fun register() {
        val sdp = BluetoothHidDeviceAppSdpSettings(
            "BandMouse", "Mi Band air mouse & keyboard", "BandMouse",
            BluetoothHidDevice.SUBCLASS1_COMBO, HidDescriptor.DESCRIPTOR
        )
        val qos = BluetoothHidDeviceAppQosSettings(
            BluetoothHidDeviceAppQosSettings.SERVICE_BEST_EFFORT, 800, 9, 0, 11250,
            BluetoothHidDeviceAppQosSettings.MAX
        )
        val ok = hid?.registerApp(sdp, null, qos, exec, callback) ?: false
        if (!ok) setState(State.OFF, "Không đăng ký được HID (máy có thể không hỗ trợ)")
    }

    private val callback = object : BluetoothHidDevice.Callback() {
        override fun onAppStatusChanged(pluggedDevice: BluetoothDevice?, registered: Boolean) {
            if (!registered) { setState(State.OFF, "HID đã huỷ đăng ký"); return }
            setState(State.REGISTERED, "Đã đăng ký HID – chờ máy tính kết nối")
            // tự nối lại máy tính lần trước nếu có (bỏ qua đồng hồ/vòng tay)
            pluggedDevice?.takeIf { !isWearable(it) }?.let { hid?.connect(it) }
        }

        override fun onConnectionStateChanged(device: BluetoothDevice, st: Int) {
            when (st) {
                BluetoothProfile.STATE_CONNECTED -> {
                    if (isWearable(device)) {
                        // Mi Band / đồng hồ không phải máy tính: không cho nối HID
                        hid?.disconnect(device)
                        setState(State.REGISTERED, "Bỏ qua ${device.name} (không phải máy tính)")
                        return
                    }
                    host = device
                    startTicker()
                    setState(State.CONNECTED, "Đã nối: ${device.name ?: device.address}")
                }
                BluetoothProfile.STATE_CONNECTING -> setState(State.CONNECTING, "Đang nối ${device.name}...")
                BluetoothProfile.STATE_DISCONNECTED -> {
                    if (host == device) host = null
                    stopTicker()
                    setState(State.REGISTERED, "Máy tính đã ngắt kết nối")
                }
            }
        }

        override fun onGetReport(device: BluetoothDevice, type: Byte, id: Byte, bufferSize: Int) {
            val data = when (id.toInt()) {
                HidDescriptor.ID_KEYBOARD -> ByteArray(8)
                HidDescriptor.ID_MOUSE -> ByteArray(4)
                HidDescriptor.ID_CONSUMER -> ByteArray(2)
                else -> null
            }
            if (data != null) hid?.replyReport(device, type, id, data)
            else hid?.reportError(device, BluetoothHidDevice.ERROR_RSP_INVALID_RPT_ID)
        }

        override fun onSetReport(device: BluetoothDevice, type: Byte, id: Byte, data: ByteArray) {
            hid?.reportError(device, BluetoothHidDevice.ERROR_RSP_SUCCESS)
        }
    }

    private fun setState(s: State, msg: String) {
        state = s
        onState(s, msg)
    }

    private fun isWearable(d: BluetoothDevice): Boolean {
        val major = d.bluetoothClass?.majorDeviceClass
        val name = (d.name ?: "").lowercase()
        return major == BluetoothClass.Device.Major.WEARABLE || major == BluetoothClass.Device.Major.HEALTH ||
            name.contains("band") || name.contains("watch")
    }

    /** Tắt vai trò HID (khi chỉ điều khiển điện thoại) nhưng giữ để bật lại được. */
    fun pause() {
        stopTicker()
        host?.let { hid?.disconnect(it) }
        host = null
        try { hid?.unregisterApp() } catch (_: Exception) {}
        setState(State.OFF, "tắt (đang điều khiển điện thoại)")
    }

    /** Chủ động nối tới một máy tính đã ghép đôi. */
    fun connect(device: BluetoothDevice) {
        if (state == State.OFF) start()
        hid?.connect(device)
    }

    fun disconnect() {
        host?.let { hid?.disconnect(it) }
    }

    fun bondedDevices(): List<BluetoothDevice> = adapter?.bondedDevices?.toList() ?: emptyList()

    fun stop() {
        stopTicker()
        try { hid?.unregisterApp() } catch (_: Exception) {}
        hid?.let { adapter?.closeProfileProxy(BluetoothProfile.HID_DEVICE, it) }
        hid = null
        exec.shutdown()
    }

    /* ---------------- chuột ---------------- */
    fun move(dx: Int, dy: Int) = exec.execute {
        pendX += dx
        pendY += dy
    }

    private fun startTicker() {
        if (ticker != null) return
        ticker = exec.scheduleWithFixedDelay({ tick() }, 0, 8, TimeUnit.MILLISECONDS)
    }

    private fun stopTicker() {
        ticker?.cancel(false)
        ticker = null
    }

    // mỗi 8 ms gửi ~35% phần còn lại -> chuyển động mượt, trễ thêm < 30 ms
    private fun tick() {
        if (abs(pendX) < 0.5 && abs(pendY) < 0.5) return
        var sx = step(pendX)
        var sy = step(pendY)
        sx = sx.coerceIn(-127, 127); sy = sy.coerceIn(-127, 127)
        pendX -= sx; pendY -= sy
        sendMouse(buttons, sx, sy, 0)
    }

    private fun step(p: Double): Int {
        if (abs(p) < 0.5) return 0
        val s = (p * 0.35).roundToInt()
        return if (s == 0) (if (p > 0) 1 else -1) else s
    }

    private fun flushMove() {
        while (abs(pendX) >= 1 || abs(pendY) >= 1) {
            val sx = pendX.toInt().coerceIn(-127, 127)
            val sy = pendY.toInt().coerceIn(-127, 127)
            pendX -= sx; pendY -= sy
            sendMouse(buttons, sx, sy, 0)
        }
        pendX = 0.0; pendY = 0.0
    }

    /** b: 1=trái 2=phải 4=giữa ; action: 'c' click, 'd' nhấn, 'u' nhả */
    fun button(mask: Int, action: Char) = exec.execute {
        flushMove()
        when (action) {
            'd' -> { buttons = buttons or mask; sendMouse(buttons, 0, 0, 0) }
            'u' -> { buttons = buttons and mask.inv(); sendMouse(buttons, 0, 0, 0) }
            else -> {
                sendMouse(buttons or mask, 0, 0, 0)
                sendMouse(buttons, 0, 0, 0)
            }
        }
    }

    fun wheel(v: Int) = exec.execute {
        sendMouse(buttons, 0, 0, v.coerceIn(-127, 127))
    }

    private fun sendMouse(b: Int, x: Int, y: Int, w: Int) {
        val h = host ?: return
        hid?.sendReport(h, HidDescriptor.ID_MOUSE, byteArrayOf(b.toByte(), x.toByte(), y.toByte(), w.toByte()))
    }

    /* ---------------- bàn phím ---------------- */
    fun key(modifier: Int, code: Int) = exec.execute {
        val h = host ?: return@execute
        val down = ByteArray(8).also { it[0] = modifier.toByte(); it[2] = code.toByte() }
        hid?.sendReport(h, HidDescriptor.ID_KEYBOARD, down)
        hid?.sendReport(h, HidDescriptor.ID_KEYBOARD, ByteArray(8))
    }

    fun typeText(text: String) {
        for (c in text) KeyMap.forChar(c)?.let { key(it.modifier, it.code) }
    }

    fun consumer(usage: Int) = exec.execute {
        val h = host ?: return@execute
        hid?.sendReport(h, HidDescriptor.ID_CONSUMER, byteArrayOf((usage and 0xFF).toByte(), (usage shr 8).toByte()))
        hid?.sendReport(h, HidDescriptor.ID_CONSUMER, byteArrayOf(0, 0))
    }
}
