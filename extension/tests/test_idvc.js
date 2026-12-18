/* Chạy toàn bộ quy trình iDVC với máy chủ DVC giả (không cần mạng). */
const { JSDOM } = require('jsdom'); const fs = require('fs');
const dom = new JSDOM(''); global.DOMParser = dom.window.DOMParser; global.location = { origin: 'https://dvc.test' };
global.self = global; global.window = global;
global.DvcAdf = require('../lib/adf.js'); global.DvcParser = require('../lib/parser.js');
const I = require('../lib/idvc.js'); const K = require('../lib/kiemtra.js');
let fail = 0; const eq = (a, b, m) => { if (JSON.stringify(a) !== JSON.stringify(b)) { fail++; console.log('FAIL', m, JSON.stringify(a), '!=', JSON.stringify(b)); } else console.log('ok  ', m); };
const grdt = fs.readFileSync(__dirname + '/fixtures/sample_grdt.html', 'utf8'), unc = fs.readFileSync(__dirname + '/fixtures/sample_unc.html', 'utf8');
const cd = (h) => '<?xml version="1.0"?><partial-response><changes><update id="x"><![CDATA[' + h + ']]></update></changes></partial-response>';
const vs = '<input type="hidden" name="javax.faces.ViewState" value="VS1">';
const searchPage = '<html><form action="/backend/faces/YCTTTimKiemDonGian?_adf.ctrl-state=CS2">' + vs + '<input name="pt1:r1:0:smc2" value="1" _adfTrueVal="Đã được LĐ KBNN phê duyệt"></form></html>';
const results = (codes) => cd('<span>Tổng số bản ghi : ' + codes.length + '</span>' + codes.map((c, i) => '<td>0' + (i + 1) + '/02/2026 10:00</td><a id="pt1:r1:0:pc1:t1:' + i + ':ot1">' + c + '</a>').join(''));
const detail = (ok) => cd('<table id="pt1:r1:1:pc3:t1">' + [['11', 'Giấy rút dự toán', 'Đã thanh toán'], ['12', 'Ủy nhiệm chi', 'Đã thanh toán'], ['13', 'Bảng kê chứng từ thanh toán', 'Đã thanh toán'], ['14', 'Giấy rút dự toán', 'Chờ duyệt']].map((r, i) =>
  '<tr><td><a id="pt1:r1:1:pc3:t1:' + i + ':cl8">' + r[0] + '</a></td><td><span id="pt1:r1:1:pc3:t1:' + i + ':cl10">' + r[1] + '</span></td><td><span id="pt1:r1:1:pc3:t1:' + i + ':cl12">' + r[2] + '</span></td><td><button id="pt1:r1:1:pc3:t1:' + i + ':cb12">In</button></td></tr>').join('') + '</table>');
const log = []; let printed = [];
global.fetch = async (url, init) => {
  const u = new URL(url), body = init.body ? String(init.body) : ''; const p = new URLSearchParams(body);
  log.push(init.method + ' ' + u.pathname + (p.get('event') ? ' [' + p.get('event') + ']' : ''));
  const res = (text, h) => ({ url, status: 200, headers: { get: (k) => (h || {})[k] || null }, text: async () => text });
  if (u.pathname === '/backend/faces/Home') return res('<html>' + vs + ' _adf.ctrl-state=CS1</html>');
  if (u.pathname === '/backend/faces/YCTTTimKiemDonGian') {
    if (init.method === 'GET' && u.searchParams.get('oracle.adf.view.rich.STREAM')) return res(detail());
    if (init.method === 'GET') return res(searchPage);
    const ev = p.get('event');
    if (ev === 'pt1:r1:0:cb4') { eq(p.get('pt1:r1:0:id4'), '01/02/2026', 'từ ngày'); eq(p.get('pt1:r1:0:id3'), '28/02/2026', 'đến ngày'); eq(p.get('pt1:r1:0:smc2'), '1', 'trạng thái dò được'); return res(results(['H26_1163753_0128300114', 'H26_1163753_0128300115'])); }
    if (ev === 'pt1:r1:0:cb3') return res(cd('<div/>'));
    if (/:ot1$/.test(ev)) return res(cd('<div>' + ev + '</div>'), { 'Adf-Context-Id': 'ECID9' });
    if (/:cb12$/.test(ev)) { printed.push(ev); return res("<x>AdfRichPopup('pop1'</x><y>{'_dialogURL':'/backend/faces/Report?id=" + ev.split(':').slice(-2)[0] + "'}</y>"); }
    return res(cd('<div/>'));
  }
  if (u.pathname === '/backend/faces/Report') return res(u.searchParams.get('id') === '0' ? grdt : unc);
  return res('404');
};
(async () => {
  const saved = [];
  const c = new I.IdvcClient({ origin: 'https://dvc.test', log: (m) => console.log('   ' + m) });
  const stats = await I.sync(c, '2026-02-01', '2026-02-28', { save: async (o) => saved.push(o), exists: async (m) => m.endsWith('115') && false });
  eq(stats, { processed: 2, skipped: 0, errors: 0 }, 'thống kê');
  eq(saved.length, 2, 'đã lưu 2 hồ sơ'); eq(saved[0].chungTu.map((x) => x.loai), ['GRDT', 'UNC'], 'đọc GRDT + UNC, bỏ bảng kê & chưa thanh toán');
  eq(printed.length, 8, 'bấm In + sự kiện đóng popup (2 chứng từ × 2 hồ sơ)'); eq(saved[0].chungTu[0].data.tong_cong, '8.000.000', 'tổng GRDT');
  const doc = K.documentFromParsed(saved[0].chungTu[1].data, saved[0].maHoSo); eq(doc.documentType, 'UNC', 'chuyển sang Document');
  eq(log.filter((l) => /cb10/.test(l)).length, 2, 'đóng chi tiết từng hồ sơ');
  console.log(fail ? 'FAILED ' + fail : 'ALL OK'); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('LỖI', e); process.exit(1); });
