// Chạy: NODE_PATH=<thư mục chứa node_modules có jsdom> node tests/test_adf.js
const assert = require('assert');
const { JSDOM } = require('jsdom');
global.DOMParser = new JSDOM('').window.DOMParser;
const A = require('../lib/adf.js');
const fs = require('fs');

// 1) loopback đúng như trình duyệt (file debug_login.html thật)
const loginFixture = process.env.LOGIN_FIXTURE;
if (loginFixture && fs.existsSync(loginFixture)) {
  const u = A.loopbackUrl('https://dvc.vst.gov.vn/backend/faces/login?message=timeout', fs.readFileSync(loginFixture, 'utf8'));
  assert.strictEqual(u, 'https://dvc.vst.gov.vn/backend/faces/login?message=timeout&_afrLoop=18840560172075197&_afrWindowMode=0&_afrWindowId=null&_adf.ctrl-state=mz6bs5tpj_1');
  console.log('ok loopback (file thật)');
}

// 2) toHtml / viewstate / form action từ phản hồi XML một phần
const xml = '<?xml version="1.0" ?>\n<?Adf-Rich-Response-Type ?>\n<content action="/backend/faces/GNHSTiepNhanHoSo?_adf.ctrl-state=abc_1"> <fragment><![CDATA[<div id="a">xin chào</div>]]></fragment><fragment><![CDATA[<input type="hidden" name="javax.faces.ViewState" value="!vs9">]]></fragment></content>';
assert.strictEqual(A.toHtml(xml), '<div id="a">xin chào</div><input type="hidden" name="javax.faces.ViewState" value="!vs9">');
assert.strictEqual(A.viewStateIn(A.toHtml(xml)), '!vs9');
assert.strictEqual(A.ctrlStateIn('https://x/y?_adf.ctrl-state=11swu0kc6n_4&a=1'), '11swu0kc6n_4');
console.log('ok xml/viewstate');

// 3) bảng hồ sơ: mã hồ sơ lấy đủ từ ô, trạng thái từ title của nút/ảnh
const tbl = (rows) => '<div id="j_id__ctru4:r1:0:pc1:t7::db"><table>' + rows.join('') + '</table></div>';
const row = (i, stt, t, ma, st, tag) => `<tr><td><span>${stt}</span></td><td>${t}</td><td id="j_id__ctru4:r1:0:pc1:t7:${i}:c2">${ma}</td><td>${tag === 'img' ? `<img title="${st}">` : `<button title="${st}"></button>`}</td></tr>`;
const html = tbl([
  '<tr><td colspan="4">tiêu đề</td></tr>',
  row(0, '1', '08/12/2026 10:46', 'H26_1135084_05111203321', 'Chờ cán bộ kế toán tiếp nhận hồ sơ', 'btn'),
  row(1, '2', '07/12/2026 16:38', 'H26_1135084_05111203322', 'Cán bộ kế toán đã tiếp nhận hồ sơ', 'img'),
]);
const rows = A.parseTable(html);
assert.strictEqual(rows.length, 2);
assert.strictEqual(rows[0].profile_id, 'H26_1135084_05111203321');
assert.strictEqual(rows[1].status, 'Cán bộ kế toán đã tiếp nhận hồ sơ');
assert.strictEqual(rows[1].index, 1);
assert.strictEqual(A.parseTable('<div>không có bảng</div>'), null);
console.log('ok bảng hồ sơ');

// 4) giờ làm việc: trừ thứ 7, chủ nhật
const d = (s) => new Date(s);
assert.strictEqual(A.workHours(d('2026-12-04T17:00:00'), d('2026-12-07T09:00:00')), 7 + 9);  // T6 17h -> T2 9h = 7h + 9h
assert.strictEqual(A.workHours(d('2026-12-05T10:00:00'), d('2026-12-06T10:00:00')), 0);       // T7 -> CN
assert.strictEqual(A.workHours(d('2026-12-05T10:00:00'), d('2026-12-08T11:00:00')), 24 + 11); // gửi T7: tính từ thứ 2 (24h) + 11h thứ 3
assert.strictEqual(A.workHours(d('2026-12-08T08:00:00'), d('2026-12-08T10:30:00')), 2.5);
console.log('ok giờ làm việc');

// 5) phân tích cảnh báo
const now = d('2026-12-08T11:00:00');
const A1 = A.analyze([
  { status: 'Chờ cán bộ kế toán tiếp nhận hồ sơ', sent_at: '08/12/2026 08:00', profile_id: 'H1' },   // mới 3h (<20)
  { status: 'Chờ cán bộ kế toán tiếp nhận hồ sơ', sent_at: '03/12/2026 10:00', profile_id: 'H2' },   // quá hạn
  { status: 'Cán bộ kế toán đã tiếp nhận hồ sơ', sent_at: '02/12/2026 10:00', profile_id: 'H3' },
], { canhBaoTiepNhanH: 20, autoTiepNhanH: 22 }, now);
assert.strictEqual(A1.total, 3);
assert.strictEqual(A1.stats['Chờ CBKT/KSC tiếp nhận hồ sơ'], 2);
assert.strictEqual(A1.stats['CBKT/KSC đã tiếp nhận hồ sơ'], 1);
assert.deepStrictEqual(A1.sapHetHanTiepNhan.map((r) => r.profile_id), ['H2']);
assert.deepStrictEqual(A1.gap.map((r) => r.profile_id), ['H2']);
console.log('ok phân tích');
console.log('TẤT CẢ ĐẠT');
