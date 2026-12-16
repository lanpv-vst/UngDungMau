package com.lanpv.bandmouse

import java.io.BufferedReader
import java.io.InputStream
import java.io.InputStreamReader
import java.util.zip.ZipInputStream

/**
 * Tìm mã khoá (auth key) của Band trong file log Mi Fitness (file .zip xuất từ Mi Fitness, hoặc file .log).
 *
 * Mi Fitness ghi thông tin thiết bị dạng JSON vào log, trong đó có
 * `"encryptKey": "<32 ký tự hex>"`, `"name": "Xiaomi Smart Band 9"`, `"model": "miwear.watch.n66gl"`.
 * Gadgetbridge cần đúng chuỗi 32 ký tự đó (thêm "0x" ở đầu cũng được).
 * Notify for Xiaomi, G Navigation… lấy mã cùng cách này.
 */
object AuthKeyFinder {

    data class Found(val key: String, val name: String?, val model: String?)

    private val KEY = Regex("\"encryptKey\"\\s*:\\s*\"([0-9a-fA-F]{32})\"")
    private val NAME = Regex("\"name\"\\s*:\\s*\"([^\"]{2,60})\"")
    private val MODEL = Regex("\"model\"\\s*:\\s*\"(miwear\\.[^\"]{2,40})\"")

    /** Đọc hết file (zip hoặc văn bản). Mỗi mã chỉ trả một lần, kèm tên Band thấy gần nó nhất. */
    fun scan(input: InputStream, isZip: Boolean): List<Found> {
        val out = LinkedHashMap<String, Found>()
        if (isZip) {
            ZipInputStream(input).use { zip ->
                while (true) {
                    val e = zip.nextEntry ?: break
                    if (!e.isDirectory) scanText(zip, out)   // không đóng zip giữa chừng
                }
            }
        } else input.use { scanText(it, out) }
        return out.values.toList()
    }

    private fun scanText(input: InputStream, out: MutableMap<String, Found>) {
        val r = BufferedReader(InputStreamReader(input, Charsets.UTF_8))
        // JSON thiết bị nằm trên nhiều dòng: giữ vài dòng gần nhất để tìm tên/model quanh mã
        val recent = ArrayDeque<String>()
        var pending: String? = null   // mã vừa thấy, chờ thêm vài dòng phía sau để tìm tên
        var after = 0
        while (true) {
            val line = r.readLine() ?: break
            recent.addLast(line); if (recent.size > 40) recent.removeFirst()
            KEY.find(line)?.let { m ->
                val k = m.groupValues[1].lowercase()
                if (k !in out) { pending = k; after = 0 }
            }
            val p = pending
            if (p != null && ++after >= 20) {
                val ctx = recent.joinToString("\n")
                out[p] = Found(p, NAME.findAll(ctx).lastOrNull()?.groupValues?.get(1)?.trim(),
                    MODEL.findAll(ctx).lastOrNull()?.groupValues?.get(1))
                pending = null
            }
        }
        pending?.let { p ->
            val ctx = recent.joinToString("\n")
            out[p] = Found(p, NAME.findAll(ctx).lastOrNull()?.groupValues?.get(1)?.trim(),
                MODEL.findAll(ctx).lastOrNull()?.groupValues?.get(1))
        }
    }

    /** "39fb…5cd1": hiện cho người dùng nhận ra mà không lộ cả mã. */
    fun mask(k: String) = k.take(4) + "…" + k.takeLast(4)
}
