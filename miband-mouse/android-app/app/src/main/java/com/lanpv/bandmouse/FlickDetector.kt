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
) {
    private var lastFlick = Long.MIN_VALUE / 2

    /** Trọng lực ước lượng lúc tay yên (cập nhật khi |a| gần 9,8). Dùng để tách phần chuyển động. */
    private val grav = FloatArray(3)
    private var hasGrav = false

    /** Phần chuyển động (a − trọng lực) của cú hất gần nhất, m/s². Để log và nhận hướng. */
    val lastDyn = FloatArray(3)

    /** Trả true nếu mẫu này là một cú hất. [tMs] tăng dần. */
    fun feed(tMs: Long, x: Float, y: Float, z: Float): Boolean {
        val dev = abs(sqrt(x * x + y * y + z * z) - G)
        if (dev < CALM) {
            if (!hasGrav) { grav[0] = x; grav[1] = y; grav[2] = z; hasGrav = true }
            else { grav[0] += 0.3f * (x - grav[0]); grav[1] += 0.3f * (y - grav[1]); grav[2] += 0.3f * (z - grav[2]) }
        }
        if (dev <= threshold || tMs - lastFlick < refractoryMs) return false
        lastFlick = tMs
        lastDyn[0] = x - grav[0]; lastDyn[1] = y - grav[1]; lastDyn[2] = z - grav[2]
        return true
    }

    /** Trọng lực hiện tại (để log). */
    fun gravity(): FloatArray = grav.copyOf()

    companion object {
        const val G = 9.81f
        private const val CALM = 1.5f

        /** Độ nhạy 1..5 → ngưỡng m/s². 4 = mặc định 3,5. */
        fun thresholdFor(level: Int): Float = floatArrayOf(6f, 5f, 4.2f, 3.5f, 2.8f)[level.coerceIn(1, 5) - 1]
    }
}
