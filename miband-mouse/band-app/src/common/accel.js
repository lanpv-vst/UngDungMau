/**
 * Gia tốc kế dùng chung cho cả app (Band 9 chỉ có gia tốc kế cho quick app – KHÔNG có con quay).
 *
 * Ngữ nghĩa @system.sensor đo thực tế (theo repo MiBandBox, AGENTS.md):
 *  - Chỉ có MỘT ô đăng ký toàn cục: khi ô đã bị chiếm, subscribe sau bị bỏ qua lặng lẽ
 *    (không fail, không ném lỗi).
 *  - unsubscribeAccelerometer() là huỷ toàn cục và xảy ra BẤT ĐỒNG BỘ: đăng ký mới ngay
 *    sau đó cũng bị huỷ theo.
 *  - Callback đã đăng ký vẫn nhận dữ liệu dù trang không hiển thị.
 * Bản cũ gọi unsubscribe ngay trước subscribe và đăng ký nhiều lần -> tự giết mình -> n=0.
 *
 * Cách làm: đăng ký đúng MỘT lần cho cả app (game -> fail thì ui), không bao giờ huỷ
 * ngay trước khi đăng ký; trang nào cần thì chỉ gắn/tháo "consumer".
 */
import sensor from '@system.sensor'

const G = (typeof globalThis !== 'undefined') ? globalThis : this
const hub = G.__bmAccel || (G.__bmAccel = {
  subbed: false, consumer: null, count: 0, interval: '', err: '', last: null, retried: false
})

function dispatch(r) {
  if (!r) return
  hub.count++
  hub.last = r
  const c = hub.consumer
  if (c) c(r)
}

function doSubscribe(interval, onFail) {
  try {
    sensor.subscribeAccelerometer({
      interval: interval,
      callback: dispatch,
      fail: (data, code) => {
        hub.err = interval + ' fail ' + code + ' ' + (typeof data === 'string' ? data : JSON.stringify(data))
        onFail && onFail()
      }
    })
    hub.interval = interval
  } catch (e) {
    hub.err = 'ngoại lệ: ' + (e && e.message)
    onFail && onFail()
  }
}

export function ensureSubscribed() {
  if (hub.subbed) return
  hub.subbed = true
  doSubscribe('game', () => doSubscribe('ui', null))
  // Cứu một lần: nếu 3 s không có khung nào, huỷ, ĐỢI 1,5 s cho huỷ xong rồi mới đăng ký lại
  setTimeout(() => {
    if (hub.count > 0 || hub.retried) return
    hub.retried = true
    try { sensor.unsubscribeAccelerometer() } catch (e) {}
    setTimeout(() => doSubscribe('normal', null), 1500)
  }, 3000)
}

export function hubStats() {
  return { count: hub.count, interval: hub.interval || '-', err: hub.err, last: hub.last, retried: hub.retried }
}

/** Giữ API cũ: start() gắn consumer, stop() chỉ tháo consumer (KHÔNG huỷ đăng ký). */
export function createAccel(onData, onInfo) {
  let scale = 0
  const consumer = (r) => {
    const x = Number(r.x), y = Number(r.y), z = Number(r.z)
    if (!scale) {
      const m = Math.sqrt(x * x + y * y + z * z)
      if (m > 0.3) scale = m > 200 ? 9.81 / 1000 : (m < 3 ? 9.81 : 1)
      else return
    }
    onData(x * scale, y * scale, z * scale, { x: x, y: y, z: z })
  }
  const st = () => ({ count: hub.count, interval: hub.interval || 'mặc định', err: hub.err, scale })
  return {
    start() {
      scale = 0
      hub.consumer = consumer
      ensureSubscribed()
      onInfo && onInfo(st())
    },
    stop() {
      if (hub.consumer === consumer) hub.consumer = null
    },
    stats: st
  }
}
