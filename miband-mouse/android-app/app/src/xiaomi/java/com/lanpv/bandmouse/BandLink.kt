package com.lanpv.bandmouse

import android.content.Context
import android.content.Intent
import android.os.Handler
import android.os.Looper
import com.xiaomi.xms.wearable.Wearable
import com.xiaomi.xms.wearable.auth.Permission
import com.xiaomi.xms.wearable.message.OnMessageReceivedListener
import com.xiaomi.xms.wearable.service.OnServiceConnectionListener

/**
 * Kênh liên lạc Điện thoại <-> Mi Band 9 qua Xiaomi Wear SDK (xms-wearable-lib 1.4),
 * đi qua dịch vụ "com.xiaomi.wearable.XMS_WEARABLE_SERVICE" của app đồng hành:
 *  - bản thư viện của Notify -> Notify for Xiaomi (com.mc.xiaomi1)
 *  - bản thư viện của Xiaomi -> Mi Fitness (com.mi.health / com.xiaomi.wearable)
 * Phía Band dùng @system.interconnect.
 *
 * Điều kiện:
 *  - Mi Fitness (com.mi.health) đã cài và đang nối Band.
 *  - applicationId của app Android == "package" của quick app trên Band.
 *  - APK và .rpk ký bằng CÙNG một chứng chỉ (tools/make-keys.sh).
 *
 * Có ghi log chẩn đoán từng bước để biết bị chặn ở đâu.
 */
class BandLink(
    ctx: Context,
    private val onMessage: (String) -> Unit,
    private val onState: (String) -> Unit
) {
    private val app = ctx.applicationContext
    private val main = Handler(Looper.getMainLooper())
    private val serviceApi = Wearable.getServiceApi(app)
    private val nodeApi = Wearable.getNodeApi(app)
    private val msgApi = Wearable.getMessageApi(app)
    private val authApi = Wearable.getAuthApi(app)

    private var nodeId: String? = null
    private var retries = 0
    private var serviceUp = false
    private var closed = false
    private var firstMsg = true

    private val listener = OnMessageReceivedListener { _, bytes ->
        if (firstMsg) { firstMsg = false; onState("Đã nhận tin đầu tiên từ app BandMouse trên Band ✓") }
        onMessage(String(bytes, Charsets.UTF_8))
    }

    private val serviceListener = object : OnServiceConnectionListener {
        override fun onServiceConnected() {
            serviceUp = true
            BridgeService.addLog("[chẩn đoán] Đã kết nối dịch vụ XMS của app đồng hành (bản ${BuildConfig.VERSION_NAME}) ✓")
            serviceApi.serviceApiLevel
                .addOnSuccessListener { lv -> BridgeService.addLog("[chẩn đoán] Mức API dịch vụ: $lv") }
                .addOnFailureListener { e -> BridgeService.addLog("[chẩn đoán] Không đọc được mức API: ${e.javaClass.simpleName} ${e.message}") }
            if (nodeId == null) queryNodes()
        }

        override fun onServiceDisconnected() {
            serviceUp = false
            BridgeService.addLog("[chẩn đoán] Mất kết nối dịch vụ Mi Fitness")
        }
    }

    val isConnected: Boolean get() = nodeId != null

    fun connect() {
        closed = false
        retries = 0
        diagnoseCompanion()
        try { serviceApi.registerServiceConnectionListener(serviceListener) } catch (e: Throwable) {
            BridgeService.addLog("[chẩn đoán] registerServiceConnectionListener lỗi: ${e.javaClass.simpleName} ${e.message}")
        }
        queryNodes()
    }

    /** Ghi lại phiên bản Mi Fitness và việc nó có cung cấp dịch vụ XMS hay không. */
    private fun diagnoseCompanion() {
        val pm = app.packageManager
        for (pkg in listOf("com.mc.xiaomi1", "com.mi.health", "com.xiaomi.wearable")) {
            val ver = try {
                @Suppress("DEPRECATION")
                pm.getPackageInfo(pkg, 0).versionName
            } catch (_: Exception) { null }
            if (ver == null) { BridgeService.addLog("[chẩn đoán] $pkg: chưa cài"); continue }
            val svc = pm.resolveService(Intent("com.xiaomi.wearable.XMS_WEARABLE_SERVICE").setPackage(pkg), 0)
            BridgeService.addLog("[chẩn đoán] $pkg v$ver – dịch vụ XMS: " + if (svc != null) "CÓ ✓" else "KHÔNG ✗")
        }
    }

    private fun queryNodes() {
        if (closed || nodeId != null) return
        onState("Đang tìm Mi Band... (lần ${retries + 1})")
        nodeApi.connectedNodes
            .addOnSuccessListener { nodes ->
                BridgeService.addLog("[chẩn đoán] getConnectedNodes: ${nodes.size} thiết bị " +
                    nodes.joinToString { "${it.name}(${it.id})" } + if (serviceUp) "" else " – dịch vụ chưa báo kết nối")
                val node = nodes.firstOrNull()
                if (node == null) retryLater("App đồng hành không trả về Band nào")
                else ensurePermission(node.id, node.name ?: "Mi Band")
            }
            .addOnFailureListener { e ->
                retryLater("Lỗi tìm Band: ${e.javaClass.simpleName} ${e.message}")
            }
    }

    private fun retryLater(why: String) {
        retries++
        if (retries >= 12) {
            onState("$why – đã thử 12 lần, bấm \"Nối lại Band\" để thử tiếp")
            return
        }
        onState("$why – thử lại sau 5 giây")
        main.postDelayed({ queryNodes() }, 5000)
    }

    private fun ensurePermission(id: String, name: String) {
        authApi.checkPermission(id, Permission.DEVICE_MANAGER)
            .addOnSuccessListener { granted ->
                BridgeService.addLog("[chẩn đoán] Quyền DEVICE_MANAGER: " + if (granted) "đã có" else "chưa có → xin quyền")
                if (granted) attach(id, name)
                else authApi.requestPermission(id, Permission.DEVICE_MANAGER, Permission.NOTIFY)
                    .addOnSuccessListener { attach(id, name) }
                    .addOnFailureListener { e -> onState("Chưa cấp quyền: ${e.javaClass.simpleName} ${e.message}") }
            }
            .addOnFailureListener { e -> onState("Lỗi kiểm tra quyền: ${e.javaClass.simpleName} ${e.message}") }
    }

    private fun attach(id: String, name: String) {
        msgApi.addListener(id, listener)
            .addOnSuccessListener {
                nodeId = id
                onState("Đã nối Band: $name – mở BandMouse trên Band")
                nodeApi.isWearAppInstalled(id)
                    .addOnSuccessListener { installed ->
                        BridgeService.addLog("[chẩn đoán] App BandMouse trên Band: " + if (installed) "ĐÃ CÀI ✓" else "CHƯA CÀI ✗")
                        if (installed) nodeApi.launchWearApp(id, "/pages/index")
                    }
                    .addOnFailureListener { e -> BridgeService.addLog("[chẩn đoán] isWearAppInstalled lỗi: ${e.javaClass.simpleName} ${e.message}") }
            }
            .addOnFailureListener { e ->
                onState("Không mở được kênh tin nhắn (sai chữ ký APK/.rpk?): ${e.javaClass.simpleName} ${e.message}")
            }
    }

    fun send(json: String) {
        val id = nodeId ?: return
        msgApi.sendMessage(id, json.toByteArray(Charsets.UTF_8))
    }

    fun close() {
        closed = true
        main.removeCallbacksAndMessages(null)
        try { serviceApi.unregisterServiceConnectionListener(serviceListener) } catch (_: Throwable) {}
        nodeId?.let { msgApi.removeListener(it) }
        nodeId = null
    }
}
