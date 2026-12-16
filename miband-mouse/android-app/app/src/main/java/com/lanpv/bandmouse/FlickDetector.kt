package com.lanpv.bandmouse

import kotlin.math.abs
import kotlin.math.sqrt

/**
 * Nhận "hất cổ tay" từ mẫu gia tốc (m/s²).
 *
 * Cách làm: lấy độ lớn |a| = √(x²+y²+z²). Khi tay để yên |a| ≈ 9,8 (trọng lực) dù Band xoay hướng nào,
 * nên chỉ cần xem |a| lệch khỏi 9,8 bao nhiêu. Lệch quá [threshold] là một cú hất. Sau mỗi cú hất
 * nghỉ [refractoryMs] để không đếm nhịp tay bật về thành cú thứ hai.
 *
 * Thông số mặc định chỉnh trên file sensors_1.csv (Band 9, 90 mẫu/giây). Màn hình Notify thực tế chỉ cập nhật
 * ~5,5 lần/giây; lấy lại ở tốc độ đó, ngưỡng 3,5 m/s² bắt được ~79 % cú hất, ~10 % nhận nhầm.
 */
class FlickDetector(
    var threshold: Float = 3.5f,
    var refractoryMs: Long = 600,
    /** 0 = báo ngay mẫu đầu vượt ngưỡng (luồng thưa từ Notify). >0 = gom mẫu trong khoảng này để lấy đỉnh (luồng 90 Hz). */
    private val peakWindowMs: Long = 0,
) {
    private var lastFlick = Long.MIN_VALUE / 2

    /** Trọng lực ước lượng lúc tay yên (cập nhật khi |a| gần 9,8). Dùng để tách phần chuyển động. */
    private val grav = FloatArray(3)
    private var hasGrav = false

    /** Phần chuyển động (a − trọng lực) tại đỉnh cú hất gần nhất, m/s². Để log và nhận hướng. */
    val lastDyn = FloatArray(3)
    /** Độ lệch |a| − 9,8 tại đỉnh cú hất gần nhất. */
    var lastDev = 0f; private set

    private var windowStart = -1L
    private var peakDev = 0f
    private val peakDyn = FloatArray(3)
    private val gravAtStart = FloatArray(3)

    /** Trả true khi xác định xong một cú hất. [tMs] tăng dần. */
    fun feed(tMs: Long, x: Float, y: Float, z: Float): Boolean {
        val dev = abs(sqrt(x * x + y * y + z * z) - G)

        if (windowStart >= 0) {
            // đang gom mẫu của một cú hất: giữ mẫu lệch nhiều nhất
            if (dev > peakDev) {
                peakDev = dev
                peakDyn[0] = x - gravAtStart[0]; peakDyn[1] = y - gravAtStart[1]; peakDyn[2] = z - gravAtStart[2]
            }
            if (tMs - windowStart < peakWindowMs) return false
            windowStart = -1
            peakDyn.copyInto(lastDyn); lastDev = peakDev
            return true
        }

        if (dev < CALM) {
            if (!hasGrav) { grav[0] = x; grav[1] = y; grav[2] = z; hasGrav = true }
            else {
                val a = if (peakWindowMs > 0) 0.05f else 0.3f   // 90 Hz: lọc chậm hơn
                grav[0] += a * (x - grav[0]); grav[1] += a * (y - grav[1]); grav[2] += a * (z - grav[2])
            }
        }
        if (dev <= threshold || tMs - lastFlick < refractoryMs) return false
        lastFlick = tMs
        if (peakWindowMs <= 0) {
            lastDyn[0] = x - grav[0]; lastDyn[1] = y - grav[1]; lastDyn[2] = z - grav[2]; lastDev = dev
            return true
        }
        windowStart = tMs
        grav.copyInto(gravAtStart)
        peakDev = dev
        peakDyn[0] = x - grav[0]; peakDyn[1] = y - grav[1]; peakDyn[2] = z - grav[2]
        return false
    }

    /** Trọng lực hiện tại (để log). */
    fun gravity(): FloatArray = grav.copyOf()

    companion object {
        const val G = 9.81f
        private const val CALM = 1.5f

        /** Độ nhạy 1..5 → ngưỡng m/s². 4 = mặc định 3,5. */
        fun thresholdFor(level: Int): Float = floatArrayOf(6f, 5f, 4.2f, 3.5f, 2.8f)[level.coerceIn(1, 5) - 1]

        /** Như trên cho luồng 90 Hz từ Gadgetbridge: thấy được đỉnh thật nên ngưỡng cao hơn. */
        fun thresholdFor90Hz(level: Int): Float = floatArrayOf(10f, 8f, 6.5f, 5.5f, 4.5f)[level.coerceIn(1, 5) - 1]
    }
}
