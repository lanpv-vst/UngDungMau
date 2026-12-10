/**
 * Quản lý bán hàng (bản demo) – cửa hàng yến, rượu và quán cà phê có quản lý theo bàn.
 *
 * Chạy lần đầu: chủ script mở link web app (hoặc chạy hàm caiDat() trong trình soạn thảo) và cấp quyền.
 * Nếu Script Property SHEET_ID chưa có, ứng dụng tự tạo file Google Sheet "Dữ liệu bán hàng - Demo"
 * trong Drive của chủ script, kèm dữ liệu mẫu 30 ngày. Muốn dùng file khác: đặt SHEET_ID trong
 * Project Settings > Script Properties.
 *
 * Tồn kho (chỉ với mặt hàng có QuanLyTon = TRUE):
 *   Tồn = SanPham.TonDau + NhapHang − ChiTietDon của các đơn chưa hủy.
 * Đồ uống pha chế không quản lý tồn.
 */

const APP_TITLE = 'Quản lý bán hàng';
const TAB = { SP: 'SanPham', BAN: 'Ban', DH: 'DonHang', CT: 'ChiTietDon', NH: 'NhapHang', CD: 'CaiDat' };
// Cột mới luôn thêm vào cuối tab, không đổi vị trí cột cũ.
const HEAD = {
  SanPham: ['MaSP', 'TenHang', 'NhomHang', 'DVT', 'GiaVon', 'GiaBan', 'TonDau', 'TonToiThieu', 'QuanLyTon', 'DangBan', 'GhiChu'],
  Ban: ['MaBan', 'TenBan', 'KhuVuc'],
  DonHang: ['MaDon', 'NgayGio', 'LoaiDon', 'MaBan', 'KhachHang', 'SDT', 'TrangThai', 'TamTinh', 'GiamGia', 'TongTien',
    'KhachDua', 'HinhThucTT', 'GhiChu', 'NguoiBan', 'GioThanhToan'],
  ChiTietDon: ['MaDong', 'MaDon', 'MaSP', 'TenHang', 'SoLuong', 'DonGia', 'GiaVon', 'ThanhTien', 'GhiChu'],
  NhapHang: ['MaNhap', 'NgayGio', 'MaSP', 'SoLuong', 'DonGia', 'NhaCungCap', 'GhiChu'],
  CaiDat: ['Khoa', 'GiaTri', 'MoTa']
};
const ST = { MO: 'Đang phục vụ', XONG: 'Đã thanh toán', HUY: 'Đã hủy' };
const LOAI = { BAN: 'Tại bàn', LE: 'Bán lẻ' };
const HTTT = ['Tiền mặt', 'Chuyển khoản'];
const NHOM = ['Yến khô', 'Yến hủ', 'Rượu', 'Đồ uống', 'Đồ ăn vặt'];
const CFG_KEYS = {
  TenCuaHang: 'Tên in trên hóa đơn',
  DiaChi: 'Địa chỉ',
  DienThoai: 'Số điện thoại',
  LoiCamOn: 'Dòng cuối hóa đơn',
  NganHang: 'Mã ngân hàng cho mã QR (VD: VCB, BIDV, MB) – để trống thì không hiện QR',
  SoTaiKhoan: 'Số tài khoản nhận chuyển khoản',
  ChuTaiKhoan: 'Tên chủ tài khoản'
};
const MAX_LINES = 100;

function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle(APP_TITLE)
    .addMetaTag('viewport', 'width=device-width, initial-scale=1, maximum-scale=1, viewport-fit=cover')
    .addMetaTag('mobile-web-app-capable', 'yes')
    .addMetaTag('apple-mobile-web-app-capable', 'yes');
}

/** Chạy một lần trong trình soạn thảo để cấp quyền và tạo file dữ liệu mẫu. */
function caiDat() {
  const ss = ss_();
  console.log('File dữ liệu: ' + ss.getUrl());
  return ss.getUrl();
}

// ======================= API cho giao diện =======================

function apiBootstrap() {
  return withLog_('apiBootstrap', () => snapshot_(ss_()));
}

/**
 * Lưu đơn (tạo mới / sửa đơn đang phục vụ), có thể kèm thanh toán.
 * input = { maDon?, loai:'Tại bàn'|'Bán lẻ', maBan?, khach?, sdt?, ghiChu?,
 *           lines:[{ ma, sl, dg?, gc? }], pay?: { giam, httt, khachDua? } }
 */
function apiLuuDon(input) {
  return withLog_('apiLuuDon', () => {
    const v = validateDon_(input);
    const ss = ss_();
    return withLock_(() => {
      const snap = snapshot_(ss);
      const pmap = mapBy_(snap.products, 'ma');
      const tmap = mapBy_(snap.tables, 'ma');
      let old = null, oldLines = [];
      if (v.maDon) {
        old = snap.orders.filter(o => o.ma === v.maDon)[0];
        if (!old) throw new Error('Không tìm thấy đơn ' + v.maDon);
        if (old.tt !== ST.MO) throw new Error('Đơn ' + v.maDon + ' ' + old.tt.toLowerCase() + ', không sửa được nữa');
        oldLines = snap.lines.filter(l => l.don === v.maDon);
      }
      if (v.loai === LOAI.BAN) {
        if (!tmap[v.maBan]) throw new Error('Không tìm thấy bàn ' + v.maBan);
        const busy = snap.orders.filter(o => o.tt === ST.MO && o.ban === v.maBan && o.ma !== v.maDon)[0];
        if (busy) throw new Error(tmap[v.maBan].ten + ' đang có đơn ' + busy.ma + '. Bấm đồng bộ để xem.');
      }
      v.lines.forEach((l, i) => {
        const p = pmap[l.ma];
        if (!p) throw new Error('Dòng ' + (i + 1) + ': không tìm thấy mã hàng ' + l.ma);
        l.ten = p.ten;
        l.gv = p.giaVon;
        if (l.dg == null) l.dg = p.giaBan;
      });
      checkTon_(pmap, v.lines, oldLines);

      const tamTinh = round0_(v.lines.reduce((s, l) => s + l.sl * l.dg, 0));
      const now = new Date();
      let giam = 0, tong = tamTinh, khachDua = '', httt = '', tt = ST.MO, gioTT = '';
      if (v.pay) {
        giam = round0_(v.pay.giam);
        if (giam > tamTinh) throw new Error('Giảm giá lớn hơn tiền hàng');
        tong = tamTinh - giam;
        httt = v.pay.httt;
        if (httt === 'Tiền mặt') {
          khachDua = v.pay.khachDua == null ? tong : round0_(v.pay.khachDua);
          if (khachDua < tong) throw new Error('Khách đưa ' + vnd_(khachDua) + ', chưa đủ ' + vnd_(tong));
        }
        tt = ST.XONG;
        gioTT = now;
      }
      const maDon = v.maDon || nextId_('DH-', snap.orders.map(o => o.ma), now, 3);
      const rec = {
        MaDon: maDon, NgayGio: old ? parseDT_(old.ngay) : now, LoaiDon: v.loai,
        MaBan: v.loai === LOAI.BAN ? v.maBan : '', KhachHang: v.khach, SDT: v.sdt, TrangThai: tt,
        TamTinh: tamTinh, GiamGia: giam, TongTien: tong, KhachDua: khachDua, HinhThucTT: httt,
        GhiChu: v.ghiChu, NguoiBan: old ? old.nguoiBan : user_(), GioThanhToan: gioTT
      };

      const shD = ss.getSheetByName(TAB.DH), hD = ensureHeader_(shD, HEAD.DonHang);
      const shC = ss.getSheetByName(TAB.CT), hC = ensureHeader_(shC, HEAD.ChiTietDon);
      // Số dòng chi tiết cũ phải lấy trước khi ghi thêm.
      const oldRows = oldLines.length ? rowsOf_(shC, hC, 'MaDong', oldLines.map(l => l.id)) : [];
      const tag = Utilities.formatDate(now, tz_(), 'HHmmss');
      const lineRows = v.lines.map((l, i) => toRow_(hC, {
        MaDong: maDon + '-' + tag + '-' + (i + 1), MaDon: maDon, MaSP: l.ma, TenHang: l.ten, SoLuong: l.sl,
        DonGia: l.dg, GiaVon: l.gv, ThanhTien: round0_(l.sl * l.dg), GhiChu: l.gc
      }));
      // Ghi dòng mới trước, xóa dòng cũ sau để không mất dữ liệu nếu ghi lỗi.
      appendRows_(shC, lineRows);
      deleteRows_(shC, oldRows);
      if (old) {
        const r = rowsOf_(shD, hD, 'MaDon', [maDon])[0];
        shD.getRange(r, 1, 1, hD.length).setValues([toRow_(hD, rec)]);
      } else {
        appendRows_(shD, [toRow_(hD, rec)]);
      }
      const out = snapshot_(ss);
      out.savedId = maDon;
      return out;
    });
  });
}

/** Hủy đơn (đang phục vụ hoặc đã thanh toán). Hàng hủy được cộng lại tồn. */
function apiHuyDon(maDon, lyDo) {
  return withLog_('apiHuyDon', () => {
    maDon = str_(maDon);
    lyDo = str_(lyDo);
    if (!maDon) throw new Error('Thiếu mã đơn');
    const ss = ss_();
    return withLock_(() => {
      const snap = snapshot_(ss);
      const o = snap.orders.filter(x => x.ma === maDon)[0];
      if (!o) throw new Error('Không tìm thấy đơn ' + maDon);
      if (o.tt === ST.HUY) throw new Error('Đơn đã hủy rồi');
      const sh = ss.getSheetByName(TAB.DH), hd = ensureHeader_(sh, HEAD.DonHang);
      const r = rowsOf_(sh, hd, 'MaDon', [maDon])[0];
      setCells_(sh, hd, r, {
        TrangThai: ST.HUY,
        GhiChu: (o.ghiChu ? o.ghiChu + ' | ' : '') + 'Hủy' + (lyDo ? ': ' + lyDo : '')
      });
      return snapshot_(ss);
    });
  });
}

/** Chuyển đơn đang phục vụ sang bàn trống khác. */
function apiChuyenBan(maDon, maBan) {
  return withLog_('apiChuyenBan', () => {
    maDon = str_(maDon);
    maBan = str_(maBan);
    const ss = ss_();
    return withLock_(() => {
      const snap = snapshot_(ss);
      const o = snap.orders.filter(x => x.ma === maDon)[0];
      if (!o || o.tt !== ST.MO) throw new Error('Đơn không còn đang phục vụ');
      const t = snap.tables.filter(x => x.ma === maBan)[0];
      if (!t) throw new Error('Không tìm thấy bàn');
      if (snap.orders.some(x => x.tt === ST.MO && x.ban === maBan)) throw new Error(t.ten + ' đang có khách');
      const sh = ss.getSheetByName(TAB.DH), hd = ensureHeader_(sh, HEAD.DonHang);
      setCells_(sh, hd, rowsOf_(sh, hd, 'MaDon', [maDon])[0], { MaBan: maBan, LoaiDon: LOAI.BAN });
      return snapshot_(ss);
    });
  });
}

/**
 * Thêm / sửa mặt hàng.
 * p = { ma?, isNew, ten, nhom, dvt, giaVon, giaBan, tonToiThieu, qlt, dangBan, ghiChu, tonThucTe? }
 * tonThucTe: số đếm thực tế; server chỉnh TonDau để tồn hiện tại bằng số này.
 */
function apiLuuSanPham(p) {
  return withLog_('apiLuuSanPham', () => {
    p = p || {};
    const ten = str_(p.ten);
    if (!ten) throw new Error('Thiếu tên hàng');
    const nhom = str_(p.nhom) || 'Khác';
    const giaVon = Number(p.giaVon || 0), giaBan = Number(p.giaBan || 0), toiThieu = Number(p.tonToiThieu || 0);
    if (!(giaVon >= 0) || !(giaBan >= 0)) throw new Error('Giá phải là số không âm');
    if (!(toiThieu >= 0)) throw new Error('Tồn tối thiểu không hợp lệ');
    const tonThucTe = p.tonThucTe === '' || p.tonThucTe == null ? null : Number(p.tonThucTe);
    if (tonThucTe != null && isNaN(tonThucTe)) throw new Error('Tồn thực tế không hợp lệ');
    const ss = ss_();
    return withLock_(() => {
      const snap = snapshot_(ss);
      const pmap = mapBy_(snap.products, 'ma');
      const sh = ss.getSheetByName(TAB.SP), hd = ensureHeader_(sh, HEAD.SanPham);
      let ma = str_(p.ma).toUpperCase();
      const rec = {
        TenHang: ten, NhomHang: nhom, DVT: str_(p.dvt), GiaVon: giaVon, GiaBan: giaBan,
        TonToiThieu: toiThieu, QuanLyTon: !!p.qlt, DangBan: p.dangBan !== false, GhiChu: str_(p.ghiChu)
      };
      if (p.isNew) {
        if (ma && pmap[ma]) throw new Error('Mã ' + ma + ' đã có');
        if (!ma) ma = nextMaSP_(snap.products);
        rec.MaSP = ma;
        rec.TonDau = tonThucTe || 0;
        appendRows_(sh, [toRow_(hd, rec)]);
      } else {
        const cur = pmap[ma];
        if (!cur) throw new Error('Không tìm thấy mã ' + ma);
        if (tonThucTe != null) rec.TonDau = round_(cur.tonDau + tonThucTe - cur.ton);
        setCells_(sh, hd, rowsOf_(sh, hd, 'MaSP', [ma])[0], rec);
      }
      const out = snapshot_(ss);
      out.savedId = ma;
      return out;
    });
  });
}

/** Phiếu nhập hàng. input = { ncc, ghiChu, capNhatGiaVon, lines:[{ ma, sl, dg }] } */
function apiNhapHang(input) {
  return withLog_('apiNhapHang', () => {
    input = input || {};
    const raw = Array.isArray(input.lines) ? input.lines : [];
    if (!raw.length) throw new Error('Phiếu nhập chưa có mặt hàng');
    if (raw.length > MAX_LINES) throw new Error('Tối đa ' + MAX_LINES + ' dòng');
    const lines = raw.map((l, i) => {
      const ma = str_(l && l.ma), sl = Number(l && l.sl), dg = Number(l && l.dg || 0);
      if (!ma) throw new Error('Dòng ' + (i + 1) + ': thiếu mặt hàng');
      if (!(sl > 0)) throw new Error('Dòng ' + (i + 1) + ': số lượng phải lớn hơn 0');
      if (!(dg >= 0)) throw new Error('Dòng ' + (i + 1) + ': đơn giá không hợp lệ');
      return { ma: ma, sl: round_(sl), dg: dg };
    });
    const ss = ss_();
    return withLock_(() => {
      const snap = snapshot_(ss);
      const pmap = mapBy_(snap.products, 'ma');
      lines.forEach(l => { if (!pmap[l.ma]) throw new Error('Không tìm thấy mã hàng ' + l.ma); });
      const now = new Date();
      const so = nextId_('PN-', snap.imports.map(x => x.id.replace(/-\d+$/, '')), now, 2);
      const sh = ss.getSheetByName(TAB.NH), hd = ensureHeader_(sh, HEAD.NhapHang);
      appendRows_(sh, lines.map((l, i) => toRow_(hd, {
        MaNhap: so + '-' + (i + 1), NgayGio: now, MaSP: l.ma, SoLuong: l.sl, DonGia: l.dg,
        NhaCungCap: str_(input.ncc), GhiChu: str_(input.ghiChu)
      })));
      if (input.capNhatGiaVon) {
        const shS = ss.getSheetByName(TAB.SP), hS = ensureHeader_(shS, HEAD.SanPham);
        lines.forEach(l => { if (l.dg > 0) setCells_(shS, hS, rowsOf_(shS, hS, 'MaSP', [l.ma])[0], { GiaVon: l.dg }); });
      }
      const out = snapshot_(ss);
      out.savedId = so;
      return out;
    });
  });
}

function apiLuuCaiDat(cfg) {
  return withLog_('apiLuuCaiDat', () => {
    cfg = cfg || {};
    const ss = ss_();
    return withLock_(() => {
      const sh = ss.getSheetByName(TAB.CD), hd = ensureHeader_(sh, HEAD.CaiDat);
      Object.keys(CFG_KEYS).forEach(k => {
        if (!(k in cfg)) return;
        const val = str_(cfg[k]).slice(0, 200);
        const r = rowsOf_(sh, hd, 'Khoa', [k])[0];
        if (r) setCells_(sh, hd, r, { GiaTri: val });
        else appendRows_(sh, [toRow_(hd, { Khoa: k, GiaTri: val, MoTa: CFG_KEYS[k] })]);
      });
      return snapshot_(ss);
    });
  });
}

/** Xóa toàn bộ dữ liệu trong file và tạo lại dữ liệu mẫu. */
function apiTaoLaiDuLieuMau() {
  return withLog_('apiTaoLaiDuLieuMau', () => {
    const ss = ss_();
    return withLock_(() => { seed_(ss); return snapshot_(ss); });
  });
}

// ======================= Nghiệp vụ =======================

function validateDon_(input) {
  input = input || {};
  const loai = str_(input.loai);
  if (loai !== LOAI.BAN && loai !== LOAI.LE) throw new Error('Loại đơn không hợp lệ');
  const raw = Array.isArray(input.lines) ? input.lines : [];
  if (!raw.length) throw new Error('Đơn chưa có món / mặt hàng nào');
  if (raw.length > MAX_LINES) throw new Error('Một đơn tối đa ' + MAX_LINES + ' dòng');
  const lines = raw.map((l, i) => {
    const ma = str_(l && l.ma), sl = Number(l && l.sl);
    const dg = l && (l.dg === '' || l.dg == null) ? null : Number(l.dg);
    if (!ma) throw new Error('Dòng ' + (i + 1) + ': thiếu mặt hàng');
    if (!(sl > 0)) throw new Error('Dòng ' + (i + 1) + ' (' + ma + '): số lượng phải lớn hơn 0');
    if (dg != null && !(dg >= 0)) throw new Error('Dòng ' + (i + 1) + ' (' + ma + '): đơn giá không hợp lệ');
    return { ma: ma, sl: round_(sl), dg: dg, gc: str_(l.gc).slice(0, 100) };
  });
  let pay = null;
  if (input.pay) {
    const giam = Number(input.pay.giam || 0);
    if (!(giam >= 0)) throw new Error('Giảm giá không hợp lệ');
    const httt = str_(input.pay.httt);
    if (HTTT.indexOf(httt) < 0) throw new Error('Chọn hình thức thanh toán');
    const kd = input.pay.khachDua === '' || input.pay.khachDua == null ? null : Number(input.pay.khachDua);
    if (kd != null && !(kd >= 0)) throw new Error('Số tiền khách đưa không hợp lệ');
    pay = { giam: giam, httt: httt, khachDua: kd };
  }
  return {
    maDon: str_(input.maDon), loai: loai, maBan: str_(input.maBan), khach: str_(input.khach).slice(0, 80),
    sdt: str_(input.sdt).replace(/[^\d+ ]/g, '').slice(0, 15), ghiChu: str_(input.ghiChu).slice(0, 200),
    lines: lines, pay: pay
  };
}

/** Mặt hàng có quản lý tồn: tổng bán trong đơn ≤ tồn hiện tại + số đã có trong đơn cũ. */
function checkTon_(pmap, lines, oldLines) {
  const need = {}, had = {};
  lines.forEach(l => { need[l.ma] = (need[l.ma] || 0) + l.sl; });
  oldLines.forEach(l => { had[l.ma] = (had[l.ma] || 0) + l.sl; });
  const errs = [];
  Object.keys(need).forEach(ma => {
    const p = pmap[ma];
    if (!p || !p.qlt) return;
    const avail = round_(p.ton + (had[ma] || 0));
    if (need[ma] > avail + 1e-9) errs.push(p.ten + ': còn ' + avail + ' ' + p.dvt + ', cần ' + round_(need[ma]));
  });
  if (errs.length) throw new Error('Không đủ hàng – ' + errs.join('; '));
}

/** PREFIX + yyMMdd + '-' + số thứ tự (theo ngày). */
function nextId_(prefix, ids, date, width) {
  const p = prefix + Utilities.formatDate(date, tz_(), 'yyMMdd') + '-';
  let max = 0;
  ids.forEach(id => {
    if (id && id.indexOf(p) === 0) {
      const n = parseInt(id.slice(p.length), 10);
      if (n > max) max = n;
    }
  });
  return p + String(max + 1).padStart(width, '0');
}

function nextMaSP_(products) {
  let max = 0;
  products.forEach(p => { const m = /^SP(\d+)$/.exec(p.ma); if (m && +m[1] > max) max = +m[1]; });
  return 'SP' + String(max + 1).padStart(3, '0');
}

function snapshot_(ss) {
  const z = tz_();
  const dt = d => d instanceof Date ? Utilities.formatDate(d, z, 'yyyy-MM-dd HH:mm') : '';

  const cfg = {};
  readTable_(ss, TAB.CD).rows.forEach(r => { if (str_(r.Khoa)) cfg[str_(r.Khoa)] = str_(r.GiaTri); });

  const tables = readTable_(ss, TAB.BAN).rows.filter(r => str_(r.MaBan)).map(r => ({
    ma: str_(r.MaBan), ten: str_(r.TenBan) || str_(r.MaBan), khu: str_(r.KhuVuc)
  }));

  const orders = readTable_(ss, TAB.DH).rows.filter(r => str_(r.MaDon)).map(r => ({
    ma: str_(r.MaDon), ngay: dt(r.NgayGio), loai: str_(r.LoaiDon), ban: str_(r.MaBan),
    khach: str_(r.KhachHang), sdt: str_(r.SDT), tt: str_(r.TrangThai), tamTinh: num_(r.TamTinh),
    giam: num_(r.GiamGia), tong: num_(r.TongTien), khachDua: num_(r.KhachDua), httt: str_(r.HinhThucTT),
    ghiChu: str_(r.GhiChu), nguoiBan: str_(r.NguoiBan), gioTT: dt(r.GioThanhToan)
  }));
  const huy = {};
  orders.forEach(o => { if (o.tt === ST.HUY) huy[o.ma] = true; });

  const lines = readTable_(ss, TAB.CT).rows.filter(r => str_(r.MaDon) && str_(r.MaSP)).map(r => ({
    id: str_(r.MaDong), don: str_(r.MaDon), ma: str_(r.MaSP), ten: str_(r.TenHang), sl: num_(r.SoLuong),
    dg: num_(r.DonGia), gv: num_(r.GiaVon), tt: num_(r.ThanhTien), gc: str_(r.GhiChu)
  }));

  const imports = readTable_(ss, TAB.NH).rows.filter(r => str_(r.MaSP)).map(r => ({
    id: str_(r.MaNhap), ngay: dt(r.NgayGio), ma: str_(r.MaSP), sl: num_(r.SoLuong), dg: num_(r.DonGia),
    ncc: str_(r.NhaCungCap), gc: str_(r.GhiChu)
  }));

  const ton = {};
  imports.forEach(x => { ton[x.ma] = (ton[x.ma] || 0) + x.sl; });
  lines.forEach(l => { if (!huy[l.don]) ton[l.ma] = (ton[l.ma] || 0) - l.sl; });

  const products = readTable_(ss, TAB.SP).rows.filter(r => str_(r.MaSP)).map(r => {
    const ma = str_(r.MaSP), tonDau = num_(r.TonDau);
    return {
      ma: ma, ten: str_(r.TenHang), nhom: str_(r.NhomHang), dvt: str_(r.DVT), giaVon: num_(r.GiaVon),
      giaBan: num_(r.GiaBan), tonDau: tonDau, tonToiThieu: num_(r.TonToiThieu), qlt: bool_(r.QuanLyTon),
      dangBan: r.DangBan === '' || r.DangBan == null ? true : bool_(r.DangBan), ghiChu: str_(r.GhiChu),
      ton: round_(tonDau + (ton[ma] || 0))
    };
  });

  const now = new Date();
  return {
    products: products, tables: tables, orders: orders, lines: lines, imports: imports, cfg: cfg,
    nhom: NHOM, httt: HTTT, st: ST, loai: LOAI,
    file: ss.getName(), fileUrl: ss.getUrl(),
    now: Utilities.formatDate(now, z, 'yyyy-MM-dd HH:mm'),
    syncedAt: Utilities.formatDate(now, z, 'HH:mm')
  };
}

// ======================= Dữ liệu mẫu =======================

const SAMPLE_PRODUCTS = [
  // MaSP, TenHang, NhomHang, DVT, GiaVon, GiaBan, TonDau, TonToiThieu, QuanLyTon
  ['YK01', 'Yến thô nguyên tổ 50g', 'Yến khô', 'Hộp', 1150000, 1500000, 14, 3, true],
  ['YK02', 'Yến thô nguyên tổ 100g', 'Yến khô', 'Hộp', 2250000, 2900000, 10, 3, true],
  ['YK03', 'Yến tinh chế 50g', 'Yến khô', 'Hộp', 1550000, 2000000, 14, 3, true],
  ['YK04', 'Yến tinh chế 100g', 'Yến khô', 'Hộp', 3000000, 3800000, 9, 2, true],
  ['YK05', 'Yến rút lông sợi 100g', 'Yến khô', 'Hộp', 2600000, 3300000, 6, 2, true],
  ['YK06', 'Chân yến 100g', 'Yến khô', 'Hộp', 900000, 1200000, 10, 3, true],
  ['YH01', 'Yến chưng đường phèn (hũ 70ml)', 'Yến hủ', 'Hũ', 28000, 45000, 120, 30, true],
  ['YH02', 'Yến chưng hạt sen (hũ 70ml)', 'Yến hủ', 'Hũ', 30000, 50000, 100, 30, true],
  ['YH03', 'Yến chưng không đường (hũ 70ml)', 'Yến hủ', 'Hũ', 30000, 50000, 80, 20, true],
  ['YH04', 'Hộp quà 6 hũ yến chưng', 'Yến hủ', 'Hộp', 170000, 270000, 25, 5, true],
  ['R01', 'Rượu vang đỏ Đà Lạt 750ml', 'Rượu', 'Chai', 85000, 120000, 24, 6, true],
  ['R02', 'Rượu vang Chile 750ml', 'Rượu', 'Chai', 250000, 350000, 12, 4, true],
  ['R03', 'Rượu ngâm đinh lăng 500ml', 'Rượu', 'Chai', 90000, 150000, 18, 5, true],
  ['R04', 'Rượu nếp cái hoa vàng 1L', 'Rượu', 'Chai', 45000, 80000, 30, 6, true],
  ['R05', 'Hộp quà rượu vang 2 chai', 'Rượu', 'Hộp', 470000, 650000, 8, 2, true],
  ['CF01', 'Cà phê đen đá', 'Đồ uống', 'Ly', 7000, 20000, 0, 0, false],
  ['CF02', 'Cà phê sữa đá', 'Đồ uống', 'Ly', 9000, 25000, 0, 0, false],
  ['CF03', 'Bạc xỉu', 'Đồ uống', 'Ly', 10000, 28000, 0, 0, false],
  ['CF04', 'Cà phê muối', 'Đồ uống', 'Ly', 11000, 30000, 0, 0, false],
  ['CF05', 'Trà đào cam sả', 'Đồ uống', 'Ly', 12000, 35000, 0, 0, false],
  ['CF06', 'Trà tắc', 'Đồ uống', 'Ly', 4000, 15000, 0, 0, false],
  ['CF07', 'Nước ép cam', 'Đồ uống', 'Ly', 12000, 30000, 0, 0, false],
  ['CF08', 'Sinh tố bơ', 'Đồ uống', 'Ly', 14000, 35000, 0, 0, false],
  ['CF09', 'Yến chưng tại quán (chén)', 'Đồ uống', 'Chén', 22000, 45000, 0, 0, false],
  ['AV01', 'Hướng dương', 'Đồ ăn vặt', 'Đĩa', 6000, 15000, 0, 0, false],
  ['AV02', 'Bánh flan', 'Đồ ăn vặt', 'Cái', 5000, 15000, 0, 0, false]
];
const SAMPLE_CUSTOMERS = [
  ['Chị Lan', '0905 123 456'], ['Anh Tuấn', '0914 222 333'], ['Cô Hạnh', '0935 777 888'], ['Anh Minh', '0988 456 789'],
  ['Chị Thảo', '0977 321 654'], ['Chú Bảy', '0903 999 111'], ['Chị Hoa', '0916 868 686'], ['Anh Dũng', '0362 555 444'],
  ['Khách lẻ', ''], ['Khách lẻ', '']
];

function seed_(ss) {
  const z = tz_();
  const names = Object.keys(TAB).map(k => TAB[k]);
  const sheets = {};
  names.forEach((n, i) => {
    let sh = ss.getSheetByName(n);
    if (!sh) {
      const all = ss.getSheets();
      // File mới có sẵn một tab trống: dùng lại cho tab đầu tiên.
      if (i === 0 && all.length === 1 && all[0].getLastRow() === 0) { sh = all[0]; sh.setName(n); }
      else sh = ss.insertSheet(n);
    }
    sh.clearContents();
    sheets[n] = sh;
  });

  const rnd = prng_(20261210);
  const pick = a => a[Math.floor(rnd() * a.length)];
  const between = (a, b) => a + Math.floor(rnd() * (b - a + 1));

  const cfg = [
    ['TenCuaHang', 'YẾN SÀO & CÀ PHÊ PHỐ NÚI'], ['DiaChi', '123 Hùng Vương, Pleiku, Gia Lai'],
    ['DienThoai', '0269 3 888 999'], ['LoiCamOn', 'Cảm ơn quý khách – hẹn gặp lại!'],
    ['NganHang', ''], ['SoTaiKhoan', ''], ['ChuTaiKhoan', '']
  ].map(r => [r[0], r[1], CFG_KEYS[r[0]]]);
  const tables = [];
  for (let i = 1; i <= 8; i++) tables.push(['B' + String(i).padStart(2, '0'), 'Bàn ' + i, 'Trong nhà']);
  for (let i = 1; i <= 4; i++) tables.push(['SV' + i, 'Sân vườn ' + i, 'Sân vườn']);

  const prods = SAMPLE_PRODUCTS.map(p => ({
    ma: p[0], ten: p[1], nhom: p[2], dvt: p[3], gv: p[4], gb: p[5], tonDau: p[6], min: p[7], qlt: p[8]
  }));
  const by = {};
  prods.forEach(p => { by[p.ma] = p; });
  const stock = {};
  prods.forEach(p => { stock[p.ma] = p.tonDau; });
  const drinks = prods.filter(p => p.nhom === 'Đồ uống');
  const drinkW = ['CF01', 'CF02', 'CF02', 'CF02', 'CF03', 'CF03', 'CF04', 'CF04', 'CF05', 'CF05', 'CF06', 'CF07', 'CF08', 'CF09'];
  const retailW = ['YK01', 'YK02', 'YK03', 'YK03', 'YK04', 'YK05', 'YK06', 'YH01', 'YH01', 'YH02', 'YH02', 'YH03',
    'YH04', 'YH04', 'R01', 'R01', 'R02', 'R03', 'R04', 'R05'];

  const orders = [], lines = [], imports = [];
  const now = new Date();
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const DAYS = 30;
  const nowMin = now.getHours() * 60 + now.getMinutes();

  function addOrder(t, loai, ban, items, paid, opt) {
    const key = Utilities.formatDate(t, z, 'yyMMdd');
    const n = orders.filter(o => o.key === key).length + 1;
    const ma = 'DH-' + key + '-' + String(n).padStart(3, '0');
    let tam = 0;
    items.forEach((it, i) => {
      const p = by[it.ma];
      tam += it.sl * p.gb;
      lines.push(['', ma, p.ma, p.ten, it.sl, p.gb, p.gv, it.sl * p.gb, it.gc || '', i]);
    });
    const giam = opt.giam || 0, tong = tam - giam;
    const httt = paid ? opt.httt : '';
    const khachDua = paid && httt === 'Tiền mặt' ? Math.ceil(tong / 10000) * 10000 + (rnd() < 0.3 ? 50000 : 0) : '';
    orders.push({
      key: key, ma: ma, row: [ma, t, loai, ban, opt.khach || '', opt.sdt || '', opt.tt || (paid ? ST.XONG : ST.MO),
        tam, giam, tong, khachDua, httt, opt.ghiChu || '', '', paid ? new Date(t.getTime() + between(15, 70) * 60000) : '']
    });
  }
  function take(ma, sl) {
    const p = by[ma];
    if (!p.qlt) return true;
    if (stock[ma] < sl) return false;
    stock[ma] -= sl;
    return true;
  }
  function restock(t, list, ncc) {
    const key = Utilities.formatDate(t, z, 'yyMMdd');
    const n = new Set(imports.filter(x => x[0].indexOf('PN-' + key) === 0).map(x => x[0].slice(0, 12))).size + 1;
    const so = 'PN-' + key + '-' + String(n).padStart(2, '0');
    list.forEach((x, i) => {
      imports.push([so + '-' + (i + 1), t, x[0], x[1], by[x[0]].gv, ncc, 'Nhập bổ sung']);
      stock[x[0]] += x[1];
    });
  }

  for (let d = DAYS - 1; d >= 0; d--) {
    const day = new Date(today.getFullYear(), today.getMonth(), today.getDate() - d);
    const wd = day.getDay(), weekend = wd === 0 || wd === 6;
    const at = m => new Date(day.getFullYear(), day.getMonth(), day.getDate(), Math.floor(m / 60), m % 60);
    const limit = d === 0 ? nowMin - 75 : 24 * 60;

    if (d === 21 || d === 9 || d === 3) {
      const yen = prods.filter(p => p.qlt && p.nhom === 'Yến khô').map(p => [p.ma, Math.max(0, p.tonDau - stock[p.ma])]);
      const hu = prods.filter(p => p.qlt && p.nhom === 'Yến hủ').map(p => [p.ma, Math.max(0, p.tonDau - stock[p.ma])]);
      const ruou = prods.filter(p => p.qlt && p.nhom === 'Rượu').map(p => [p.ma, Math.max(0, p.tonDau - stock[p.ma])]);
      if (at(7 * 60 + 30) < now) {
        restock(at(7 * 60 + 30), yen.filter(x => x[1] > 0), 'Nhà yến Khánh Hòa');
        if (d !== 3) restock(at(7 * 60 + 45), hu.filter(x => x[1] > 0), 'Xưởng yến chưng Đắk Lắk');
        if (d === 9) restock(at(8 * 60), ruou.filter(x => x[1] > 0), 'Đại lý rượu Pleiku');
      }
    }

    const ev = [];
    const nCafe = between(12, 22) + (weekend ? 8 : 0);
    const nLe = between(2, 6) + (weekend ? 2 : 0);
    for (let i = 0; i < nCafe; i++) ev.push([between(6 * 60 + 30, 21 * 60 + 30), 'cafe']);
    for (let i = 0; i < nLe; i++) ev.push([between(8 * 60, 20 * 60 + 30), 'le']);
    ev.sort((a, b) => a[0] - b[0]);

    ev.forEach(e => {
      if (e[0] > limit) return;
      const t = at(e[0]);
      if (e[1] === 'cafe') {
        const people = between(1, 4), items = {};
        for (let k = 0; k < people; k++) { const m = pick(drinkW); items[m] = (items[m] || 0) + 1; }
        if (rnd() < 0.35) items.AV01 = 1;
        if (rnd() < 0.15) items.AV02 = between(1, 2);
        if (rnd() < 0.1 && take('YH01', 2)) items.YH01 = 2;
        const list = Object.keys(items).map(ma => ({ ma: ma, sl: items[ma], gc: by[ma].nhom === 'Đồ uống' && rnd() < 0.1 ? 'Ít đá' : '' }));
        const huy = rnd() < 0.02;
        addOrder(t, LOAI.BAN, pick(tables)[0], list, !huy, {
          httt: rnd() < 0.6 ? 'Tiền mặt' : 'Chuyển khoản', tt: huy ? ST.HUY : '', ghiChu: huy ? 'Hủy: khách đổi ý' : ''
        });
      } else {
        const want = between(1, 3), list = [];
        for (let k = 0; k < want; k++) {
          const ma = pick(retailW);
          if (list.some(x => x.ma === ma)) continue;
          const p = by[ma];
          const sl = p.nhom === 'Yến hủ' && p.dvt === 'Hũ' ? between(2, 12) : p.nhom === 'Rượu' ? between(1, 3) : between(1, 2);
          if (take(ma, sl)) list.push({ ma: ma, sl: sl });
        }
        if (!list.length) return;
        const total = list.reduce((s, x) => s + x.sl * by[x.ma].gb, 0);
        const giam = total >= 2000000 && rnd() < 0.5 ? Math.round(total * 0.05 / 10000) * 10000 : 0;
        const c = pick(SAMPLE_CUSTOMERS);
        addOrder(t, LOAI.LE, '', list, true, {
          httt: rnd() < 0.7 ? 'Chuyển khoản' : 'Tiền mặt', giam: giam, khach: c[0], sdt: c[1],
          ghiChu: giam ? 'Khách quen, giảm 5%' : (rnd() < 0.2 ? 'Làm quà biếu' : '')
        });
      }
    });
  }

  // Vài bàn đang có khách ngay lúc tạo dữ liệu.
  const open = [['B02', [['CF02', 2], ['CF04', 1], ['AV01', 1]], 25], ['B05', [['CF05', 2], ['CF08', 1]], 12],
    ['SV1', [['CF01', 3], ['CF03', 1], ['CF09', 1], ['AV02', 2]], 40]];
  open.forEach(o => {
    const t = new Date(now.getTime() - o[2] * 60000);
    addOrder(t, LOAI.BAN, o[0], o[1].map(x => ({ ma: x[0], sl: x[1] })), false, {});
  });

  lines.forEach(l => { l[0] = l[1] + '-' + (l[9] + 1); l.length = 9; });

  const write = (name, head, rows) => {
    const sh = sheets[name];
    sh.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold');
    if (rows.length) sh.getRange(2, 1, rows.length, head.length).setValues(rows);
    sh.setFrozenRows(1);
  };
  write(TAB.CD, HEAD.CaiDat, cfg);
  write(TAB.SP, HEAD.SanPham, prods.map(p => [p.ma, p.ten, p.nhom, p.dvt, p.gv, p.gb, p.tonDau, p.min, p.qlt, true, '']));
  write(TAB.BAN, HEAD.Ban, tables);
  write(TAB.DH, HEAD.DonHang, orders.map(o => o.row));
  write(TAB.CT, HEAD.ChiTietDon, lines);
  write(TAB.NH, HEAD.NhapHang, imports);
  const fmtDT = 'dd/MM/yyyy HH:mm';
  sheets[TAB.DH].getRange('B:B').setNumberFormat(fmtDT);
  sheets[TAB.DH].getRange('O:O').setNumberFormat(fmtDT);
  sheets[TAB.NH].getRange('B:B').setNumberFormat(fmtDT);
  SpreadsheetApp.flush();
}

/** Bộ sinh số giả ngẫu nhiên có hạt giống: dữ liệu mẫu ra giống nhau mỗi lần tạo lại. */
function prng_(seed) {
  let s = seed >>> 0;
  return function () {
    s = (s + 0x6D2B79F5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ======================= Sheets =======================

/** Mở file dữ liệu; chưa có thì tạo file mới kèm dữ liệu mẫu trong Drive của chủ script. */
function ss_() {
  const props = PropertiesService.getScriptProperties();
  let id = props.getProperty('SHEET_ID');
  if (id) return openSs_(id);
  return withLock_(() => {
    id = props.getProperty('SHEET_ID');
    if (id) return openSs_(id);
    const ss = SpreadsheetApp.create('Dữ liệu bán hàng - Demo');
    seed_(ss);
    props.setProperty('SHEET_ID', ss.getId());
    return ss;
  });
}

function openSs_(id) {
  try {
    return SpreadsheetApp.openById(id);
  } catch (e) {
    throw new Error('Không mở được file dữ liệu. Kiểm tra SHEET_ID trong Script Properties.');
  }
}

function readTable_(ss, name) {
  const sh = ss.getSheetByName(name);
  if (!sh) throw new Error('File dữ liệu thiếu tab ' + name);
  if (sh.getLastRow() === 0) return { header: [], rows: [] };
  const values = sh.getDataRange().getValues();
  const header = (values.shift() || []).map(h => String(h).trim());
  return {
    header: header,
    rows: values.map(row => {
      const o = {};
      header.forEach((h, i) => { if (h) o[h] = row[i]; });
      return o;
    })
  };
}

function headerOf_(sh) {
  const lastCol = Math.max(sh.getLastColumn(), 1);
  return sh.getRange(1, 1, 1, lastCol).getValues()[0].map(h => String(h).trim());
}

function ensureHeader_(sh, wanted) {
  let header = headerOf_(sh);
  while (header.length && !header[header.length - 1]) header.pop();
  const missing = wanted.filter(w => header.indexOf(w) < 0);
  if (missing.length) {
    sh.getRange(1, header.length + 1, 1, missing.length).setValues([missing]);
    header = header.concat(missing);
  }
  return header;
}

function toRow_(header, rec) {
  return header.map(h => (h in rec && rec[h] != null ? rec[h] : ''));
}

function appendRows_(sh, rows) {
  if (!rows.length) return;
  sh.getRange(sh.getLastRow() + 1, 1, rows.length, rows[0].length).setValues(rows);
}

/** Ghi từng ô theo tên cột (không đụng các cột khác, kể cả cột công thức). */
function setCells_(sh, header, row, rec) {
  if (!row) throw new Error('Không tìm thấy dòng cần sửa');
  Object.keys(rec).forEach(k => {
    const c = header.indexOf(k) + 1;
    if (c) sh.getRange(row, c).setValue(rec[k]);
  });
}

function rowsOf_(sh, header, keyName, ids) {
  const col = header.indexOf(keyName) + 1;
  if (!col) throw new Error('Thiếu cột ' + keyName);
  const last = sh.getLastRow();
  if (last < 2) return [];
  const want = {};
  ids.forEach(id => { want[String(id)] = true; });
  const vals = sh.getRange(2, col, last - 1, 1).getValues();
  const out = [];
  for (let i = 0; i < vals.length; i++) if (want[String(vals[i][0]).trim()]) out.push(i + 2);
  return out;
}

function deleteRows_(sh, rows) {
  const list = rows.slice().sort((a, b) => b - a);
  let i = 0;
  while (i < list.length) {
    let end = list[i], start = end;
    while (i + 1 < list.length && list[i + 1] === start - 1) { i++; start = list[i]; }
    sh.deleteRows(start, end - start + 1);
    i++;
  }
}

// ======================= Tiện ích =======================

function withLock_(fn) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try { return fn(); } finally { lock.releaseLock(); }
}

function withLog_(name, fn) {
  const cid = Utilities.getUuid();
  try {
    return fn();
  } catch (e) {
    console.error(JSON.stringify({ fn: name, cid: cid, message: e.message, stack: e.stack }));
    throw new Error(e.message + ' (mã lỗi ' + cid.slice(0, 8) + ')');
  }
}

function user_() {
  try { return Session.getActiveUser().getEmail() || ''; } catch (e) { return ''; }
}

function mapBy_(arr, k) {
  const o = {};
  arr.forEach(x => { o[x[k]] = x; });
  return o;
}

function tz_() {
  return Session.getScriptTimeZone() || 'Asia/Ho_Chi_Minh';
}

function parseDT_(s) {
  const m = /^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2})$/.exec(String(s || ''));
  return m ? new Date(+m[1], +m[2] - 1, +m[3], +m[4], +m[5]) : new Date();
}

function num_(v) {
  if (typeof v === 'number') return v;
  const n = Number(String(v == null ? '' : v).replace(/\s/g, '').replace(',', '.'));
  return isNaN(n) ? 0 : n;
}

function bool_(v) {
  return v === true || /^(true|có|co|x|1|yes)$/i.test(String(v == null ? '' : v).trim());
}

function round_(n) {
  return Math.round(n * 1000) / 1000;
}

function round0_(n) {
  return Math.round(Number(n) || 0);
}

function str_(v) {
  return v == null ? '' : String(v).trim();
}

function vnd_(n) {
  return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + 'đ';
}
