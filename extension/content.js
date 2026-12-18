/* Chạy trong trang DVC. Kiểm tra định kỳ danh sách hồ sơ ở màn Tiếp nhận, cảnh báo quá hạn,
 * (tuỳ chọn) tự tiếp nhận hồ sơ gấp, và đẩy danh sách lên Google Sheet. */
(function () {
  'use strict';
  if (window.__dvcHoTroLoaded) return;
  window.__dvcHoTroLoaded = true;
  const Adf = self.DvcAdf;
  const origin = location.origin;

  const bg = (msg) => new Promise((res) => chrome.runtime.sendMessage(msg, (r) => res(r || {})));
  let timer = null;
  let running = false;
  const accepted = new Set();   // hồ sơ đã tự tiếp nhận trong phiên này, tránh bấm lặp

  /* ---------- toast ---------- */
  function esc(s) { return String(s).replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c])); }
  function decorate(html) {
    return html
      .replace(/(SẮP HẾT HẠN|CẢNH BÁO|❌)/g, '<span class="warn">$1</span>')
      .replace(/(✅)/g, '<span class="ok">$1</span>')
      .replace(/(📊)/g, '<span class="info">$1</span>')
      .replace(/(👉)/g, '<span class="proc">$1</span>');
  }
  let toastEl = null, toastTimer = null;
  function toast(title, text, keepOpen, minutes) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.id = 'dvc-ho-tro-toast';
      toastEl.innerHTML = '<div class="t"><span></span><span class="x">✕</span></div><div class="b"></div>';
      toastEl.querySelector('.x').onclick = () => { toastEl.classList.remove('show'); };
      document.body.appendChild(toastEl);
    }
    toastEl.querySelector('.t span').textContent = title;
    toastEl.querySelector('.b').innerHTML = decorate(esc(text));
    requestAnimationFrame(() => toastEl.classList.add('show'));
    clearTimeout(toastTimer);
    if (!keepOpen) toastTimer = setTimeout(() => toastEl && toastEl.classList.remove('show'), Math.max(1, minutes || 1) * 60000);
  }

  /* ---------- một lượt kiểm tra ---------- */
  async function runCheck(opts) {
    opts = opts || {};
    if (running) return { ok: false, error: 'Đang kiểm tra, vui lòng chờ' };
    if (/\/faces\/login/i.test(location.pathname)) return { ok: false, error: 'Đang ở trang đăng nhập' };
    running = true;
    try {
      const S = (await bg({ type: 'GET_SETTINGS' })).settings;
      const lic = await bg({ type: 'LICENSE' });
      if (!lic.licensed) {
        const msg = '❌ Chưa được cấp phép.\nGửi mã máy này cho tác giả để được kích hoạt:\n' + lic.machineId + (lic.error ? '\n(' + lic.error + ')' : '');
        toast('HỖ TRỢ DVC', msg, true);
        return { ok: false, error: 'Chưa cấp phép', machineId: lic.machineId };
      }
      const ctx = await Adf.listIntake(origin);
      const rows = ctx.rows;
      const A = Adf.analyze(rows, S, new Date());
      const when = new Date().toLocaleString('vi-VN');
      let msg = '📊 THỐNG KÊ CHUNG: ' + A.total + ' hồ sơ.\n🔔 Thời điểm: ' + when + '\n';
      for (const [k, v] of Object.entries(A.stats)) msg += '   + ' + k + ': ' + v + '\n';
      msg += '\n🔔 CẢNH BÁO (trừ T7, CN):\n';
      msg += A.sapHetHanTiepNhan.length
        ? '🔔 SẮP HẾT HẠN TIẾP NHẬN (>= ' + S.canhBaoTiepNhanH + 'h) -> ' + A.sapHetHanTiepNhan.length + ' hồ sơ\n'
        : '✅ Không có hồ sơ sắp hết hạn tiếp nhận.\n';
      for (const r of A.sapHetHanTiepNhan) msg += '   - ' + r.profile_id + ' (' + r.gio.toFixed(1) + 'h)\n';
      msg += A.sapHetHanXuLy.length
        ? '🔔 SẮP HẾT HẠN XỬ LÝ: ' + A.sapHetHanXuLy.length + '\n'
        : '✅ Không có hồ sơ sắp hết hạn xử lý.\n';

      let acceptedNow = 0;
      if (S.autoAccept && A.gap.length) {
        msg += '\n⚡ [Auto] ' + A.gap.length + ' hồ sơ gấp (>= ' + S.autoTiepNhanH + 'h):\n';
        for (const r of A.gap) {
          if (accepted.has(r.profile_id)) continue;
          msg += '👉 Tiếp nhận ' + r.profile_id + '... ';
          try {
            const ok = await Adf.acceptProfile(origin, ctx, r);
            accepted.add(r.profile_id);
            acceptedNow++;
            msg += ok ? '✅ thành công\n' : '✅ đã bấm tiếp nhận\n';
          } catch (e) { msg += '❌ ' + e.message + '\n'; }
        }
      } else if (A.gap.length) {
        msg += '\n⚠ ' + A.gap.length + ' hồ sơ đã quá ' + S.autoTiepNhanH + 'h (tự tiếp nhận đang TẮT trong Cài đặt).\n';
      }

      let pushed = null;
      if (S.pushToSheet) {
        const r = await bg({ type: 'PUSH_SHEET', rows: rows.map(({ profile_id, status, sent_at }) => ({ profile_id, status, sent_at })) });
        pushed = r.ok ? 'Đã ghi ' + r.total + ' dòng lên Google Sheet' : 'Lỗi ghi Sheet: ' + r.error;
        msg += '\n' + (r.ok ? '✅ ' : '❌ ') + pushed + '\n';
      }

      const result = { ok: true, at: when, total: A.total, stats: A.stats, warnTiepNhan: A.sapHetHanTiepNhan.length,
        warnXuLy: A.sapHetHanXuLy.length, gap: A.gap.length, accepted: acceptedNow, pushed, rows };
      await bg({ type: 'SAVE_RESULT', result });
      if (!opts.silent) toast('THÔNG BÁO DVC', msg, A.sapHetHanTiepNhan.length > 0, S.popupMinutes);
      return result;
    } catch (e) {
      const loggedOut = e instanceof Adf.NotLoggedIn;
      const m = loggedOut ? '❌ Chưa đăng nhập DVC (hoặc phiên đã hết hạn). Hãy đăng nhập rồi kiểm tra lại.' : '❌ Lỗi: ' + e.message;
      toast('THÔNG BÁO DVC', m, true);
      return { ok: false, error: e.message };
    } finally {
      running = false;
    }
  }

  async function schedule() {
    clearInterval(timer);
    const S = (await bg({ type: 'GET_SETTINGS' })).settings;
    timer = setInterval(() => runCheck({}), Math.max(1, S.intervalMin) * 60000);
  }

  chrome.runtime.onMessage.addListener((msg, _s, send) => {
    if (msg && msg.type === 'CHECK_NOW') { runCheck({}).then(send); return true; }
    if (msg && msg.type === 'RESCHEDULE') { schedule(); send({ ok: true }); }
    return false;
  });

  schedule();
  setTimeout(() => runCheck({}), 4000);   // kiểm tra lần đầu sau khi trang tải xong
})();
