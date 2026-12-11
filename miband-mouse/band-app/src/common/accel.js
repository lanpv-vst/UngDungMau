/**
 * Gia tốc kế trên Xiaomi Vela (Band 9 chỉ có gia tốc kế cho quick app – KHÔNG có con quay).
 * - Nạp bằng require(): trên một số firmware, import trả về bản bọc không hoạt động.
 * - Tự thử interval game -> ui -> normal -> mặc định cho tới khi có dữ liệu.
 * - Tự nhận đơn vị (m/s², g hoặc mg) và quy về m/s².
 */
const sensor = require('@system.sensor')

const INTERVALS = ['game', 'ui', 'normal', null]

export function createAccel(onData, onInfo) {
  let idx = 0
  let count = 0
  let scale = 0      // 0 = chưa biết đơn vị
  let timer = null
  let lastErr = ''
  let running = false

  function info() {
    onInfo && onInfo({ count, interval: INTERVALS[idx] || 'mặc định', err: lastErr, scale })
  }

  function subscribe() {
    try { sensor.unsubscribeAccelerometer() } catch (e) {}
    const opt = {
      callback: (r) => {
        if (!r) return
        count++
        const x = Number(r.x), y = Number(r.y), z = Number(r.z)
        if (!scale) {
          const m = Math.sqrt(x * x + y * y + z * z)
          if (m > 0.3) scale = m > 200 ? 9.81 / 1000 : (m < 3 ? 9.81 : 1)
          else return
        }
        onData(x * scale, y * scale, z * scale, { x: x, y: y, z: z })
      },
      fail: (data, code) => {
        lastErr = 'lỗi ' + (code !== undefined ? code : '') + ' ' + (typeof data === 'string' ? data : JSON.stringify(data))
        info()
      }
    }
    if (INTERVALS[idx]) opt.interval = INTERVALS[idx]
    try {
      sensor.subscribeAccelerometer(opt)
    } catch (e) {
      lastErr = 'ngoại lệ: ' + (e && e.message)
    }
    info()
    // không có dữ liệu sau 1,5 s -> thử interval khác
    const before = count
    timer = setTimeout(() => {
      if (!running) return
      if (count === before && idx < INTERVALS.length - 1) { idx++; subscribe() }
    }, 1500)
  }

  return {
    start() {
      running = true
      idx = 0
      count = 0
      lastErr = ''
      subscribe()
    },
    stop() {
      running = false
      if (timer) { clearTimeout(timer); timer = null }
      try { sensor.unsubscribeAccelerometer() } catch (e) {}
    },
    stats() { return { count, interval: INTERVALS[idx] || 'mặc định', err: lastErr, scale } }
  }
}
