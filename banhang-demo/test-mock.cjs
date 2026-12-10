// Test server bằng Node + mock SpreadsheetApp. Chạy: TZ=Asia/Ho_Chi_Minh node test-mock.cjs
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path');
const DIR = process.argv[2] || __dirname;

function mkSheet(name) {
  const v = [];
  const width = () => Math.max(0, ...v.map(r => r.length));
  const sh = {
    v, name,
    getName: () => sh.name, setName(n) { sh.name = n; return sh; },
    getDataRange() { const w = width(); return { getValues: () => v.map(r => { const a = r.slice(); while (a.length < w) a.push(''); return a; }) }; },
    getLastRow() { return v.length; }, getLastColumn() { return width(); },
    getRange(r, c, nr = 1, nc = 1) {
      if (typeof r === 'string') return { setNumberFormat() { } };
      const rg = {
        getValues: () => { const o = []; for (let i = 0; i < nr; i++) { const row = []; for (let j = 0; j < nc; j++) row.push((v[r - 1 + i] || [])[c - 1 + j] ?? ''); o.push(row); } return o; },
        setValues: (a) => {
          assert.strictEqual(a.length, nr, 'setValues số dòng'); a.forEach(row => assert.strictEqual(row.length, nc, 'setValues số cột'));
          a.forEach((row, i) => { while (v.length < r - 1 + i) v.push([]); v[r - 1 + i] = v[r - 1 + i] || []; row.forEach((x, j) => v[r - 1 + i][c - 1 + j] = x); }); return rg;
        },
        setValue: (x) => { v[r - 1][c - 1] = x; return rg; },
        setFontWeight: () => rg, setNumberFormat: () => rg
      };
      return rg;
    },
    deleteRows(s, n) { v.splice(s - 1, n); },
    clearContents() { v.length = 0; return sh; },
    setFrozenRows() { }
  };
  return sh;
}
function mkSpreadsheet() {
  const list = [mkSheet('Sheet1')];
  return {
    list,
    getName: () => 'Dữ liệu bán hàng - Demo', getId: () => 'FAKEID', getUrl: () => 'https://docs.google.com/spreadsheets/d/FAKEID',
    getSheetByName: n => list.find(s => s.name === n) || null,
    getSheets: () => list.slice(),
    insertSheet(n) { const s = mkSheet(n); list.push(s); return s; }
  };
}

let SS = null, props = {}, created = 0;
const pad = n => String(n).padStart(2, '0');
const fmtDate = (d, z, f) => f.replace('yyyy', d.getFullYear()).replace('yy', String(d.getFullYear()).slice(2))
  .replace('MM', pad(d.getMonth() + 1)).replace('dd', pad(d.getDate())).replace('HH', pad(d.getHours()))
  .replace('mm', pad(d.getMinutes())).replace('ss', pad(d.getSeconds()));
const metaOk = ['viewport', 'mobile-web-app-capable', 'apple-mobile-web-app-capable', 'google-site-verification'];
const ctx = {
  console: { error(m) { if (process.env.DEBUG) console.log(m); }, log() { } }, Math, Date, JSON, Number, String, Object, Array, Set, isNaN, parseInt,
  PropertiesService: { getScriptProperties: () => ({ getProperty: k => props[k] || null, setProperty: (k, v) => { props[k] = v; } }) },
  SpreadsheetApp: {
    create: () => { created++; SS = mkSpreadsheet(); return SS; },
    openById: () => { if (!SS) throw new Error('not found'); return SS; },
    flush() { }
  },
  LockService: { getScriptLock: () => ({ waitLock() { }, releaseLock() { } }) },
  Session: { getScriptTimeZone: () => 'Asia/Ho_Chi_Minh', getActiveUser: () => ({ getEmail: () => '' }) },
  Utilities: { getUuid: () => 'abcdef12-zz', formatDate: fmtDate },
  HtmlService: {
    createHtmlOutput: h => ({ setTitle: t => ({ t, h }) }),
    createHtmlOutputFromFile: () => { const o = { setTitle: () => o, addMetaTag: (n) => { assert.ok(metaOk.includes(n), 'meta ' + n); return o; } }; return o; }
  }
};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(DIR, 'Code.gs'), 'utf8'), ctx);
const run = s => vm.runInContext(s, ctx);
const ok = s => console.log('✓', s);
const J = o => JSON.stringify(o);

run('doGet()'); ok('doGet + meta tag hợp lệ');

let t0 = Date.now();
let snap = run('apiBootstrap()');
assert.strictEqual(created, 1); assert.strictEqual(props.SHEET_ID, 'FAKEID');
ok('lần đầu tự tạo file dữ liệu mẫu (' + (Date.now() - t0) + 'ms): ' + snap.products.length + ' mặt hàng, ' + snap.tables.length + ' bàn, ' +
  snap.orders.length + ' đơn, ' + snap.lines.length + ' dòng, ' + snap.imports.length + ' dòng nhập');
assert.deepStrictEqual(SS.list.map(s => s.name), ['SanPham', 'Ban', 'DonHang', 'ChiTietDon', 'NhapHang', 'CaiDat']);
snap = run('apiBootstrap()'); assert.strictEqual(created, 1); ok('lần sau không tạo file mới');

// Dữ liệu mẫu nhất quán
const P = () => Object.fromEntries(snap.products.map(p => [p.ma, p]));
snap.products.filter(p => p.qlt).forEach(p => assert.ok(p.ton >= 0, 'tồn âm ' + p.ma + ' ' + p.ton));
const open = snap.orders.filter(o => o.tt === 'Đang phục vụ');
assert.deepStrictEqual(open.map(o => o.ban).sort(), ['B02', 'B05', 'SV1']);
const ids = new Set(snap.orders.map(o => o.ma)); assert.strictEqual(ids.size, snap.orders.length, 'trùng mã đơn');
const lids = new Set(snap.lines.map(l => l.id)); assert.strictEqual(lids.size, snap.lines.length, 'trùng mã dòng');
snap.orders.forEach(o => {
  const s = snap.lines.filter(l => l.don === o.ma).reduce((a, l) => a + l.tt, 0);
  assert.strictEqual(s, o.tamTinh, 'tạm tính ' + o.ma); assert.strictEqual(o.tong, o.tamTinh - o.giam);
  if (o.httt === 'Tiền mặt') assert.ok(o.khachDua >= o.tong);
});
const now = snap.now; assert.ok(snap.orders.every(o => o.ngay <= now), 'không có đơn ở tương lai');
ok('dữ liệu mẫu: tồn không âm, 3 bàn đang có khách, mã không trùng, tổng tiền khớp');
const low = snap.products.filter(p => p.qlt && p.ton <= p.tonToiThieu).map(p => p.ma);
console.log('  hàng sắp hết:', low.join(', ') || '(không)');

// Bán lẻ có thanh toán tiền mặt
let ton = P().YK02.ton;
snap = run(`apiLuuDon(${J({ loai: 'Bán lẻ', khach: 'Chị Test', sdt: '0905 000 111', lines: [{ ma: 'YK02', sl: 1 }, { ma: 'YH03', sl: 2 }], pay: { giam: 100000, httt: 'Tiền mặt', khachDua: 3200000 } })})`);
let o = snap.orders.find(x => x.ma === snap.savedId);
assert.strictEqual(o.tt, 'Đã thanh toán'); assert.strictEqual(o.tamTinh, 2900000 + 2 * 50000); assert.strictEqual(o.tong, o.tamTinh - 100000);
assert.strictEqual(P().YK02.ton, ton - 1); assert.strictEqual(o.khachDua, 3200000);
ok('bán lẻ + thanh toán tiền mặt: ' + o.ma + ' ' + o.tong + 'đ, trừ tồn YK02');
assert.throws(() => run(`apiLuuDon(${J({ loai: 'Bán lẻ', lines: [{ ma: 'YK01', sl: 1 }], pay: { giam: 0, httt: 'Tiền mặt', khachDua: 1000 } })})`), /chưa đủ/);
assert.throws(() => run(`apiLuuDon(${J({ loai: 'Bán lẻ', lines: [{ ma: 'YK04', sl: 999 }], pay: { giam: 0, httt: 'Chuyển khoản' } })})`), /Không đủ hàng/);
assert.throws(() => run(`apiLuuDon(${J({ loai: 'Bán lẻ', lines: [{ ma: 'YK01', sl: 1 }], pay: { giam: 99999999, httt: 'Chuyển khoản' } })})`), /Giảm giá lớn hơn/);
assert.throws(() => run(`apiLuuDon(${J({ loai: 'Bán lẻ', lines: [] })})`), /chưa có món/);
assert.throws(() => run(`apiLuuDon(${J({ loai: 'Bán lẻ', lines: [{ ma: 'ZZZ', sl: 1 }] })})`), /không tìm thấy mã hàng/);
ok('chặn: khách đưa thiếu, quá tồn, giảm quá tiền, đơn rỗng, mã sai');

// Gọi món tại bàn: tạo, sửa, chuyển bàn, thanh toán
assert.throws(() => run(`apiLuuDon(${J({ loai: 'Tại bàn', maBan: 'B02', lines: [{ ma: 'CF01', sl: 1 }] })})`), /đang có đơn/);
snap = run(`apiLuuDon(${J({ loai: 'Tại bàn', maBan: 'B03', lines: [{ ma: 'CF02', sl: 2, gc: 'ít đá' }, { ma: 'YH02', sl: 2 }] })})`);
const dB = snap.savedId; o = snap.orders.find(x => x.ma === dB);
assert.strictEqual(o.tt, 'Đang phục vụ'); assert.strictEqual(o.tamTinh, 2 * 25000 + 2 * 50000);
const tonYH02 = P().YH02.ton;
const nLines = snap.lines.length;
snap = run(`apiLuuDon(${J({ maDon: dB, loai: 'Tại bàn', maBan: 'B03', lines: [{ ma: 'CF02', sl: 3 }, { ma: 'YH02', sl: 1 }, { ma: 'AV01', sl: 1 }] })})`);
o = snap.orders.find(x => x.ma === dB);
assert.strictEqual(o.tamTinh, 3 * 25000 + 50000 + 15000); assert.strictEqual(snap.lines.length, nLines + 1);
assert.strictEqual(P().YH02.ton, tonYH02 + 1); assert.strictEqual(snap.orders.find(x => x.ma === dB).ngay, snap.orders.find(x => x.ma === dB).ngay);
ok('bàn B03: tạo đơn ' + dB + ', sửa món (giữ mã đơn, dòng cũ được thay, tồn hoàn đúng)');
assert.throws(() => run(`apiChuyenBan('${dB}','B05')`), /đang có khách/);
snap = run(`apiChuyenBan('${dB}','B07')`); assert.strictEqual(snap.orders.find(x => x.ma === dB).ban, 'B07'); ok('chuyển bàn B03 → B07');
snap = run(`apiLuuDon(${J({ maDon: dB, loai: 'Tại bàn', maBan: 'B07', lines: [{ ma: 'CF02', sl: 3 }, { ma: 'YH02', sl: 1 }, { ma: 'AV01', sl: 1 }], pay: { giam: 0, httt: 'Chuyển khoản' } })})`);
o = snap.orders.find(x => x.ma === dB); assert.strictEqual(o.tt, 'Đã thanh toán'); assert.strictEqual(o.httt, 'Chuyển khoản'); assert.ok(o.gioTT);
assert.throws(() => run(`apiLuuDon(${J({ maDon: dB, loai: 'Tại bàn', maBan: 'B07', lines: [{ ma: 'CF01', sl: 1 }] })})`), /không sửa được/);
ok('thanh toán bàn bằng chuyển khoản, đơn đã thanh toán bị khóa sửa');

// Hủy đơn hoàn tồn
const tYH02 = P().YH02.ton;
snap = run(`apiHuyDon('${dB}','khách trả lại')`);
o = snap.orders.find(x => x.ma === dB); assert.strictEqual(o.tt, 'Đã hủy'); assert.ok(/khách trả lại/.test(o.ghiChu));
assert.strictEqual(P().YH02.ton, tYH02 + 1); assert.throws(() => run(`apiHuyDon('${dB}')`), /đã hủy/);
ok('hủy đơn: hoàn tồn, ghi lý do');

// Hàng hóa, nhập hàng, kiểm kê
snap = run(`apiLuuSanPham(${J({ isNew: true, ten: 'Yến sào hộp quà Tết', nhom: 'Yến khô', dvt: 'Hộp', giaVon: 1000000, giaBan: 1500000, tonToiThieu: 2, qlt: true, dangBan: true, tonThucTe: 5 })})`);
const ma = snap.savedId; assert.strictEqual(ma, 'SP001'); assert.strictEqual(P()[ma].ton, 5);
snap = run(`apiNhapHang(${J({ ncc: 'NCC A', capNhatGiaVon: true, lines: [{ ma: ma, sl: 10, dg: 950000 }, { ma: 'R02', sl: 6, dg: 260000 }] })})`);
assert.ok(/^PN-\d{6}-\d\d$/.test(snap.savedId), snap.savedId); assert.strictEqual(P()[ma].ton, 15); assert.strictEqual(P()[ma].giaVon, 950000); assert.strictEqual(P().R02.giaVon, 260000);
const so1 = snap.savedId; snap = run(`apiNhapHang(${J({ lines: [{ ma: ma, sl: 1, dg: 0 }] })})`); assert.notStrictEqual(snap.savedId, so1);
snap = run(`apiLuuSanPham(${J({ ma: ma, ten: 'Yến sào hộp quà Tết', nhom: 'Yến khô', dvt: 'Hộp', giaVon: 950000, giaBan: 1600000, tonToiThieu: 2, qlt: true, dangBan: true, tonThucTe: 12 })})`);
assert.strictEqual(P()[ma].ton, 12); assert.strictEqual(P()[ma].giaBan, 1600000);
assert.throws(() => run(`apiLuuSanPham(${J({ isNew: true, ma: 'YK01', ten: 'x' })})`), /đã có/);
assert.throws(() => run(`apiNhapHang(${J({ lines: [{ ma: 'YK01', sl: 0 }] })})`), /lớn hơn 0/);
ok('thêm mặt hàng ' + ma + ', nhập hàng ' + so1 + ' (cập nhật giá vốn), kiểm kê tồn 12');

snap = run(`apiLuuCaiDat(${J({ TenCuaHang: 'Yến Sào Test', NganHang: 'VCB', SoTaiKhoan: '0123456789', Khac: 'x' })})`);
assert.strictEqual(snap.cfg.TenCuaHang, 'Yến Sào Test'); assert.strictEqual(snap.cfg.SoTaiKhoan, '0123456789'); assert.ok(!('Khac' in snap.cfg));
ok('lưu thông tin cửa hàng (chỉ nhận khóa cho phép)');

snap = run('apiTaoLaiDuLieuMau()');
assert.ok(!snap.products.some(p => p.ma === ma)); assert.strictEqual(snap.cfg.TenCuaHang, 'YẾN SÀO & CÀ PHÊ PHỐ NÚI');
ok('tạo lại dữ liệu mẫu');
fs.writeFileSync(path.join(process.env.OUT || '/tmp', 'snapshot.json'), JSON.stringify(snap));
console.log('TẤT CẢ ĐẠT');
