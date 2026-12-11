/**
 * Gom các bước di chuyển nhỏ rồi gửi theo nhịp cố định (mặc định 40 ms ≈ 25 gói/giây)
 * để không làm nghẽn kênh Bluetooth giữa Band và điện thoại.
 */
export function createMover(send, intervalMs) {
  let ax = 0
  let ay = 0
  let timer = null
  const period = intervalMs || 40

  function flush() {
    const x = Math.trunc(ax)
    const y = Math.trunc(ay)
    if (x !== 0 || y !== 0) {
      ax -= x
      ay -= y
      send({ t: 'm', x: x, y: y })
    }
  }

  return {
    add(dx, dy) {
      ax += dx
      ay += dy
    },
    start() {
      if (!timer) timer = setInterval(flush, period)
    },
    stop() {
      if (timer) {
        clearInterval(timer)
        timer = null
      }
      ax = 0
      ay = 0
    },
    flush: flush
  }
}

/** Đường cong gia tốc: chậm thì chính xác, nhanh thì đi xa. */
export function accel(v, dead, gain) {
  const a = Math.abs(v)
  if (a < dead) return 0
  const s = v > 0 ? 1 : -1
  const m = a - dead
  return s * (m * gain + m * m * gain * 0.6)
}

/** Lấy toạ độ điểm chạm, tương thích các phiên bản Vela khác nhau. */
export function touchPoint(evt) {
  const t = (evt && (evt.changedTouches && evt.changedTouches[0])) || (evt && evt.touches && evt.touches[0]) || {}
  const x = t.globalX !== undefined ? t.globalX : (t.clientX !== undefined ? t.clientX : (t.pageX || t.offsetX || 0))
  const y = t.globalY !== undefined ? t.globalY : (t.clientY !== undefined ? t.clientY : (t.pageY || t.offsetY || 0))
  return { x: x, y: y }
}

export function buzz(vibrator) {
  try { vibrator.vibrate({ mode: 'short' }) } catch (e) {}
}
