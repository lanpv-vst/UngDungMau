/* Bảng điều khiển iDVC (giai đoạn 2) – hiện ngay trong trang DVC. Mở bằng nút "iDVC" góc trái dưới hoặc từ biểu tượng tiện ích. */
(function () {
  'use strict';
  if (window.__dvcIdvcUi) return; window.__dvcIdvcUi = true;
  const bg = (m) => new Promise((r) => chrome.runtime.sendMessage(m, (x) => r(x || {})));
  const KEY = 'idvc_hoso';
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let panel, client = null, running = false;

  const load = async () => (await chrome.storage.local.get(KEY))[KEY] || {};
  const store = async (db) => chrome.storage.local.set({ [KEY]: db });

  function logLine(t) {
    const el = panel.querySelector('#iv-log'); el.textContent += t + '\n'; el.scrollTop = el.scrollHeight;
  }

  function documentsOf(db) {
    const docs = [];
    for (const hs of Object.values(db)) for (const ct of hs.chungTu || []) {
      const d = DvcCheck.documentFromParsed(ct.data, hs.maHoSo, hs.luuLuc);
      if (!d.number) d.number = ct.soCT; docs.push(d);
    }
    return docs;
  }

  /** Chạy toàn bộ kiểm tra trên dữ liệu đã lưu, trả về các dòng kết quả. */
  function analyze(db) {
    const docs = documentsOf(db), today = new Date(), out = [];
    const contracts = {};
    for (const d of docs) if (d.contractNumber) contracts[d.contractNumber] = contracts[d.contractNumber] || d.contractTotal || '';
    for (const d of docs) {
      const issues = DvcCheck.validate(d, null, today, null);
      const dups = DvcCheck.checkDocument(d, docs, today);
      let hd = null;
      if (d.contractNumber) { const s = DvcCheck.summarizeContract(d.contractNumber, contracts[d.contractNumber], docs, []); if (s.state === 'EXCEEDED' || s.state === 'WARNING_90') hd = s; }
      out.push({ d, issues, dups, hd });
    }
    return out;
  }

  function render(db) {
    const res = analyze(db), box = panel.querySelector('#iv-res');
    const nHs = Object.keys(db).length;
    let bad = 0, rows = '';
    for (const r of res) {
      const errs = r.issues.filter((i) => i.severity === 'ERROR'), warns = r.issues.filter((i) => i.severity === 'WARN');
      if (errs.length || warns.length || r.dups.length || r.hd) bad++;
      const notes = []
        .concat(errs.map((i) => '<span class="e">❌ ' + esc(i.message) + '</span>'))
        .concat(warns.map((i) => '<span class="w">⚠ ' + esc(i.message) + '</span>'))
        .concat(r.dups.map((h) => '<span class="e">🔁 ' + esc(h.detail) + ' — trùng với ' + esc(h.documentType) + ' ' + esc(h.documentNumber) + ' (hồ sơ ' + esc(h.profileId) + ')</span>'))
        .concat(r.hd ? ['<span class="' + (r.hd.state === 'EXCEEDED' ? 'e' : 'w') + '">📄 HĐ ' + esc(r.hd.contractNumber) + ': ' + (r.hd.state === 'EXCEEDED' ? 'VƯỢT giá trị hợp đồng' : 'đã dùng trên 90%') + ' (lũy kế ' + Number(r.hd.cumulativePaid).toLocaleString('vi-VN') + ')</span>'] : []);
      rows += '<tr><td>' + esc(r.d.profileId) + '</td><td>' + esc(r.d.documentType) + '</td><td>' + esc(r.d.number) + '</td><td>' + esc(r.d.recipient) + '</td><td class="n">' + esc(r.d.total) + '</td><td>' + (notes.join('<br>') || '<span class="o">✅ Đạt</span>') + '</td></tr>';
    }
    box.innerHTML = '<div class="sum">Đã lưu <b>' + nHs + '</b> hồ sơ, <b>' + res.length + '</b> chứng từ; cần xem lại: <b>' + bad + '</b></div>' +
      (res.length ? '<table><tr><th>Hồ sơ</th><th>Loại</th><th>Số chứng từ</th><th>Đơn vị nhận tiền</th><th>Tổng</th><th>Kết quả kiểm tra</th></tr>' + rows + '</table>' : '');
  }

  function exportCsv() {
    load().then((db) => {
      const res = analyze(db);
      const q = (v) => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"';
      const lines = [['Mã hồ sơ', 'Loại', 'Số chứng từ', 'Đơn vị nhận tiền', 'MST', 'Tổng cộng', 'Hợp đồng', 'Kết quả kiểm tra'].map(q).join(',')];
      for (const r of res) {
        const notes = r.issues.filter((i) => i.severity !== 'OK').map((i) => i.message).concat(r.dups.map((h) => h.detail + ' (' + h.documentNumber + ')'));
        lines.push([r.d.profileId, r.d.documentType, r.d.number, r.d.recipient, r.d.taxId, r.d.total, r.d.contractNumber, notes.join(' | ') || 'Đạt'].map(q).join(','));
      }
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob(['\ufeff' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8' }));
      a.download = 'iDVC_ket_qua_' + new Date().toISOString().slice(0, 10) + '.csv'; a.click();
    });
  }

  async function run() {
    if (running) return;
    const from = panel.querySelector('#iv-from').value, to = panel.querySelector('#iv-to').value;
    if (!from || !to) { logLine('Hãy chọn Từ ngày và Đến ngày.'); return; }
    const lic = await bg({ type: 'LICENSE' });
    if (!lic.licensed) { logLine('❌ Chưa được cấp phép. Mã máy: ' + lic.machineId + ' — gửi cho tác giả để kích hoạt.'); return; }
    running = true; panel.querySelector('#iv-run').disabled = true; panel.querySelector('#iv-stop').disabled = false;
    const rescan = panel.querySelector('#iv-rescan').checked;
    const db = await load();
    client = new DvcIdvc.IdvcClient({ origin: location.origin, log: logLine });
    logLine('=== Bắt đầu ' + new Date().toLocaleTimeString('vi-VN') + ' ===');
    try {
      await DvcIdvc.sync(client, from, to, {
        exists: async (m) => !rescan && !!db[m],
        save: async (o) => { o.luuLuc = new Date().toISOString(); db[o.maHoSo] = o; await store(db); },
      });
    } catch (e) {
      logLine(e instanceof DvcIdvc.Stopped ? '⏹ ' + e.message : '❌ Lỗi: ' + e.message + (e instanceof DvcAdf.NotLoggedIn ? '\nHãy đăng nhập lại DVC rồi chạy lại.' : ''));
    }
    running = false; panel.querySelector('#iv-run').disabled = false; panel.querySelector('#iv-stop').disabled = true;
    render(await load());
  }

  function build() {
    panel = document.createElement('div'); panel.id = 'dvc-idvc-panel'; panel.style.display = 'none';
    const today = new Date().toISOString().slice(0, 10), first = today.slice(0, 8) + '01';
    panel.innerHTML = '<div class="h"><b>iDVC – Đọc & kiểm tra chứng từ</b><span class="x" id="iv-x">✕</span></div><div class="c">' +
      '<div class="r">Ngày KBNN hoàn thành từ <input type="date" id="iv-from" value="' + first + '"> đến <input type="date" id="iv-to" value="' + today + '"></div>' +
      '<div class="r"><label><input type="checkbox" id="iv-rescan"> Đọc lại cả hồ sơ đã lưu</label></div>' +
      '<div class="r"><button id="iv-run">▶ Chạy</button> <button id="iv-stop" disabled>⏹ Dừng</button> <button id="iv-csv" class="g">⬇ Xuất Excel (CSV)</button> <button id="iv-chk" class="g">🔍 Kiểm tra lại</button> <button id="iv-clr" class="g">🗑 Xóa dữ liệu đã lưu</button></div>' +
      '<pre id="iv-log"></pre><div id="iv-res"></div></div>';
    document.body.appendChild(panel);
    const fab = document.createElement('div'); fab.id = 'dvc-idvc-fab'; fab.textContent = 'iDVC'; document.body.appendChild(fab);
    const toggle = () => { panel.style.display = panel.style.display === 'none' ? 'block' : 'none'; if (panel.style.display === 'block') load().then(render); };
    fab.onclick = toggle; panel.querySelector('#iv-x').onclick = toggle;
    panel.querySelector('#iv-run').onclick = run;
    panel.querySelector('#iv-stop').onclick = () => { if (client) client.stop(); };
    panel.querySelector('#iv-csv').onclick = exportCsv;
    panel.querySelector('#iv-chk').onclick = () => load().then(render);
    panel.querySelector('#iv-clr').onclick = async () => { if (confirm('Xóa toàn bộ dữ liệu iDVC đã lưu trong trình duyệt?')) { await store({}); render({}); } };
    chrome.runtime.onMessage.addListener((msg, _s, send) => { if (msg && msg.type === 'OPEN_IDVC') { panel.style.display = 'block'; load().then(render); send({ ok: true }); } });
  }
  build();
})();
