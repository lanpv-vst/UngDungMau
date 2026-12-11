package com.lanpv.bandmouse

import android.content.Context
import com.xiaomi.xms.wearable.Wearable
import com.xiaomi.xms.wearable.auth.Permission
import com.xiaomi.xms.wearable.message.OnMessageReceivedListener

/**
 * Kênh liên lạc Điện thoại <-> Mi Band 9 qua Xiaomi Wear third-party SDK
 * (đi qua app Mi Fitness). Phía Band dùng @system.interconnect.
 *
 * Lưu ý: tên lớp/hàm dưới đây theo tài liệu SDK "xms-wearable-lib".
 * Nếu bạn dùng phiên bản SDK khác, chỉ cần sửa trong file này.
 *
 * Điều kiện để kênh mở được:
 *  - Điện thoại đã cài Mi Fitness và đang nối với Band.
 *  - applicationId của app Android == "package" của quick app trên Band.
 *  - APK và .rpk ký bằng CÙNG một chứng chỉ (tools/make-keys.sh). Sai chứng chỉ -> SDK im lặng từ chối.
 */
class BandLink(
    ctx: Context,
    private val onMessage: (String) -> Unit,
    private val onState: (String) -> Unit
) {
    private val nodeApi = Wearable.getNodeApi(ctx.applicationContext)
    private val msgApi = Wearable.getMessageApi(ctx.applicationContext)
    private val authApi = Wearable.getAuthApi(ctx.applicationContext)

    private var nodeId: String? = null

    private val listener = OnMessageReceivedListener { _, bytes ->
        if (firstMsg) { firstMsg = false; onState("Đã nhận tin đầu tiên từ app BandMouse trên Band ✓") }
        onMessage(String(bytes, Charsets.UTF_8))
    }

    val isConnected: Boolean get() = nodeId != null

    fun connect() {
        onState("Đang tìm Mi Band...")
        nodeApi.connectedNodes
            .addOnSuccessListener { nodes ->
                val node = nodes.firstOrNull()
                if (node == null) { onState("Không thấy Band – mở Mi Fitness và nối Band"); return@addOnSuccessListener }
                ensurePermission(node.id, node.name ?: "Mi Band")
            }
            .addOnFailureListener { e -> onState("Lỗi tìm Band: ${e.message}") }
    }

    private fun ensurePermission(id: String, name: String) {
        authApi.checkPermission(id, Permission.DEVICE_MANAGER)
            .addOnSuccessListener { granted ->
                if (granted) attach(id, name)
                else authApi.requestPermission(id, Permission.DEVICE_MANAGER, Permission.NOTIFY)
                    .addOnSuccessListener { attach(id, name) }
                    .addOnFailureListener { e -> onState("Chưa cấp quyền: ${e.message}") }
            }
            .addOnFailureListener { e -> onState("Lỗi kiểm tra quyền: ${e.message}") }
    }

    private fun attach(id: String, name: String) {
        msgApi.addListener(id, listener)
            .addOnSuccessListener {
                nodeId = id
                onState("Đã nối Band: $name")
                // mở sẵn ứng dụng BandMouse trên Band
                nodeApi.isWearAppInstalled(id).addOnSuccessListener { installed ->
                    if (installed) nodeApi.launchWearApp(id, "/pages/index")
                    else onState("Band chưa cài quick app BandMouse")
                }
            }
            .addOnFailureListener { e -> onState("Không mở được kênh tin nhắn (sai chữ ký APK/.rpk?): ${e.message}") }
    }

    private var firstMsg = true

    fun send(json: String) {
        val id = nodeId ?: return
        msgApi.sendMessage(id, json.toByteArray(Charsets.UTF_8))
    }

    fun close() {
        nodeId?.let { msgApi.removeListener(it) }
        nodeId = null
    }
}
