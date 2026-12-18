/* Đọc nội dung Giấy rút dự toán (GRDT) và Ủy nhiệm chi (UNC) từ HTML popup In của iDVC.
 * Port từ edvc_parser.py của bản gốc (hotroDVC). Các hàm gốc bị lỗi giải mã đã được viết lại từ bản dịch mã máy. */
(function (root) {
  'use strict';

  const ENT = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ' };
  function unescapeHtml(s) {
    return String(s).replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) => {
      if (e[0] === '#') {
        const code = e[1].toLowerCase() === 'x' ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
        return code ? String.fromCodePoint(code) : m;
      }
      const v = ENT[e.toLowerCase()];
      return v === undefined ? m : v;
    });
  }

  function htmlToText(raw) {
    if (!raw) return '';
    let s = raw.replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/gi, '');
    s = s.replace(/<br\s*\/?>/gi, ' ');
    s = s.replace(/<\/(?:div|p|tr|td|li|table|h\d)>/gi, '\n');
    s = s.replace(/<[^>]+>/g, '');
    s = unescapeHtml(s);
    s = s.replace(/\u00a0/g, ' ').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n');
    return s.trim();
  }

  function classifyReportHtml(raw) {
    const text = htmlToText(raw).toUpperCase();
    if (/GIẤY\s*RÚT\s*VỐN/.test(text)) return 'GRV';
    if (/GIẤY\s*RÚT\s*DỰ\s*TOÁN/.test(text)) return 'GRDT';
    if (/ỦY\s*NHIỆM\s*CHI/.test(text)) return 'UNC';
    if (/GIẤY\s*ĐỀ\s*NGHỊ\s*THANH\s*TOÁN\s*VỐN/.test(text)) return 'TTTU';
    return null;
  }

  /** Bảng kê chỉ là tài liệu kèm theo, không phải chứng từ cần lưu/kiểm tra. */
  function isExcludedDocumentName(value) {
    const n = unescapeHtml(value || '').replace(/\s+/g, ' ').toLowerCase();
    return n.indexOf('bảng kê chứng từ') >= 0 && (n.indexOf('thanh toán') >= 0 || n.indexOf('tạm ứng') >= 0);
  }

  function cleanValue(value) {
    if (value == null) return null;
    let v = unescapeHtml(String(value).replace(/<[^>]+>/g, '')).replace(/\s+/g, ' ').trim();
    if (!v || ['-', '–', '—', '...', '.'].indexOf(v) >= 0) return null;
    return v;
  }

  /** Bỏ '.' và ',' rồi đọc số tiền VND (số nguyên); null nếu rỗng. */
  function toInt(value) {
    if (value == null) return null;
    const c = String(value).replace(/\./g, '').replace(/,/g, '').trim();
    if (!c || !/^-?\d+$/.test(c)) return null;
    return parseInt(c, 10);
  }

  function extract(text, re) {
    const m = re.exec(text);
    if (!m || m[1] == null) return null;
    const v = m[1].trim();
    return v && v !== '...' ? v : null;
  }
  const extractClean = (text, re) => cleanValue(extract(text, re));

  /** "... ngày 04 tháng 01 năm 2026 ..." -> "04/01/2026" */
  function splitDated(block) {
    const m = /ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})/i.exec(block);
    if (!m) return null;
    const d = +m[1], mo = +m[2], y = +m[3];
    if (!(d > 0 && mo > 0 && y > 2000)) return null;
    return String(d).padStart(2, '0') + '/' + String(mo).padStart(2, '0') + '/' + m[3];
  }

  const NT_SIGNATURE = /Thủ\s*trưởng|Kế\s*toán\s*trưởng|Lãnh\s*đạo|Kế\s*toán|Ngày\s*ký:|Người\s*ký:|Chức\s*danh:|Đơn\s*vị:/i;
  const HD_BLOCK = /Hợp\s*đồng[/\s]*Quyết\s*định[^:]*số:\s*([\s\S]*?)(?=Văn\s*bản|Quy\s*định\s*về|$)/i;

  function parseHopDongBlock(text, out) {
    const m = HD_BLOCK.exec(text);
    if (!m) {
      const alt = /Căn\s*cứ\s*hợp\s*đồng\s*số[: \t]*([^\n,;]+)/i.exec(text);
      if (alt) out.hop_dong_quyet_dinh = cleanValue(alt[1]);
      return;
    }
    const block = m[1];
    const so = /^([\s\S]*?)\s*ngày/i.exec(block);
    if (so) {
      const v = so[1].replace(/\s+/g, ' ').trim();
      if (v && v !== '...' && v !== 'ngày...') out.hop_dong_quyet_dinh = v;
    }
    const ngay = splitDated(block);
    if (ngay) out.ngay_hop_dong = ngay;
    const tien = /tổng\s*số\s*tiền:\s*([\s\S]*?)\s*ký\s*với/i.exec(block);
    if (tien) {
      const v = tien[1].trim();
      if (v && v !== '...' && v.length > 1) out.tong_so_tien_hop_dong = v;
    }
    const ky = /ký\s*với\s*đơn\s*vị[/\s]*tổ\s*chức[/\s]*cá\s*nhân:\s*(.*?)(?=\r|\n|Đơn\s*vị\s*rút|Mã\s*số\s*hồ|Số:|$)/i.exec(block);
    if (ky) {
      const v = ky[1].trim().replace(/\.+$/, '');
      if (v.length >= 2 && !/^[\.\s,]+$/.test(v)) out.ky_voi_don_vi = v;
    }
  }

  /** Các số hợp đồng xuất hiện trong chứng từ (dùng để gom lũy kế). */
  function extractContractNumbers(html) {
    const text = htmlToText(html);
    const out = {};
    parseHopDongBlock(text, out);
    return out.hop_dong_quyet_dinh ? [out.hop_dong_quyet_dinh] : [];
  }

  function parseNghiemThu(text, out) {
    const so = /Văn\s*bản[/\s]*Biên\s*bản\s*nghiệm\s*thu\s*số\s*:?\s*([^\s,]+)/i.exec(text);
    if (so && so[1].trim() !== '...' && so[1].trim() !== 'ngày...') out.van_ban_nghiem_thu = so[1].trim();
    const ngay = /Văn\s*bản[/\s]*Biên\s*bản\s*nghiệm\s*thu[^\n]*ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})/i.exec(text);
    if (ngay && +ngay[1] > 0 && +ngay[2] > 0 && +ngay[3] > 2000) {
      out.ngay_nghiem_thu = String(+ngay[1]).padStart(2, '0') + '/' + String(+ngay[2]).padStart(2, '0') + '/' + ngay[3];
    }
    const tien = /Văn\s*bản[/\s]*Biên\s*bản\s*nghiệm\s*thu[^\n]*tổng\s*số\s*tiền[:\s]*([\d\.,]+)/i.exec(text);
    if (tien && tien[1].trim().length > 1) out.tong_so_tien_nghiem_thu = tien[1].trim();
    const ky = /Văn\s*bản[/\s]*Biên\s*bản\s*nghiệm\s*thu[\s\S]*?ký\s*với[^:\n]*:[: \t]*([^\n]+)/i.exec(text);
    if (ky) {
      const v = ky[1].replace(/\s+/g, ' ').trim().replace(/\.+$/, '');
      if (v.length >= 2 && !/^[\.\s,]+$/.test(v)) out.ky_voi_don_vi_nghiem_thu = v;
    }
  }

  function parseQdPheDuyet(text, out) {
    const m = /Quyết\s*định\s*phê\s*duyệt\s*kết\s*quả\s*lựa\s*chọn\s*nhà\s*thầu\s+số\s*:?\s*([^\s,]+)\s+ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})/i.exec(text);
    if (m) {
      out.quyet_dinh_pd = m[1].trim();
      out.ngay_quyet_dinh_pd = String(+m[2]).padStart(2, '0') + '/' + String(+m[3]).padStart(2, '0') + '/' + m[4];
    }
  }

  function parseQuyDinhTamUng(text, out) {
    const m = /Quy\s*định\s*về\s*mức\s*tạm\s*ứng\s*tại\s*Hợp\s*đồng[/\s]*Quyết\s*định[^:]*:[ \t]*([^\n]+)/i.exec(text);
    if (!m) return;
    const v = m[1].trim().replace(/\.+$/, '');
    if ((v && v.length < 2) || /^(Hóa\s*đơn|Chứng\s*từ|Nội\s*dung|Mã\s*số|={3})/i.test(v)) return;
    out.quy_dinh_muc_tam_ung = v || null;
  }

  /* ---------- ô vuông chọn (checkbox) vẽ bằng div tuyệt đối ---------- */
  const ABS_DIV = /<div\s+style="position:absolute;left:(\d+)pt;top:(\d+)pt;width:(\d+)pt;height:(\d+)pt;([^"]*)"[^>]*>([\s\S]*?)<\/div>/gi;

  function tolerant(label) {
    return Array.from(label).map((ch) => (ch.charCodeAt(0) > 127 ? '.' : ch.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))).join('');
  }

  function checkboxes(html, labels) {
    const boxes = [], found = [];
    let m;
    ABS_DIV.lastIndex = 0;
    while ((m = ABS_DIV.exec(html))) {
      const left = +m[1], top = +m[2], width = +m[3], height = +m[4];
      const text = m[6].replace(/<[^>]+>/g, '').trim();
      const border = /border/.test(m[5]);
      if (border && width <= 15 && height <= 15) { boxes.push({ top, left, on: text.toLowerCase() === 'x' }); continue; }
      if (text) found.push({ top, left, text });
    }
    const result = {};
    for (const key of Object.keys(labels)) {
      const label = labels[key];
      let lb = found.find((f) => f.text.toLowerCase().indexOf(label.toLowerCase()) >= 0) ||
        found.find((f) => new RegExp(tolerant(label), 'i').test(f.text));
      if (!lb) { result[key] = false; continue; }
      let best = null, bestDist = 1e9;
      for (const cb of boxes) {
        if (Math.abs(cb.top - lb.top) > 4 || cb.left <= lb.left) continue;
        const d = cb.left - lb.left;
        if (d < bestDist) { bestDist = d; best = cb; }
      }
      result[key] = best ? !!best.on : false;
    }
    return result;
  }

  const checkboxGrdt = (html) => checkboxes(html, {
    du_toan_tam_cap: 'Dự toán tạm cấp', du_toan_chinh_thuc: 'Dự toán chính thức',
    thuc_chi: 'Thực chi', tam_ung: 'Tạm ứng', chuyen_khoan: 'Chuyển khoản', tien_mat: 'Tiền mặt',
  });
  const checkboxUnc = (html) => checkboxes(html, { chuyen_khoan: 'Chuyển khoản', tien_mat: 'Tiền mặt' });

  /* ---------- bảng chi tiết (các ô jrcel của JasperReports) ---------- */
  function* iterJasperCells(rawHtml) {
    const re = /<div\b([^>]*)>([\s\S]*?)<\/div>/gi;
    let m;
    while ((m = re.exec(rawHtml))) {
      const attrs = m[1];
      const cls = /\bclass\s*=\s*(['"])([\s\S]*?)\1/i.exec(attrs);
      const style = /\bstyle\s*=\s*(['"])([\s\S]*?)\1/i.exec(attrs);
      if (!cls || cls[2].split(/\s+/).indexOf('jrcel') < 0) continue;
      const col = /(?:^|\s)cel_(\d+|soTien|nopThue|ttChoDV)_/.exec(cls[2]);
      const top = style ? /\btop\s*:\s*([\d.]+)pt/i.exec(style[2]) : null;
      if (!col || !top) continue;
      yield { col: col[1], top: parseFloat(top[1]), raw: m[2] };
    }
  }

  /** Mỗi trang in của Jasper lặp lại toạ độ top từ đầu, nên phải tách theo neo trang. */
  function splitJasperPages(raw) {
    if (!raw) return [''];
    const anchors = [];
    const re = /<a\b[^>]*\bname=["']JR_PAGE_ANCHOR_[^"']+["'][^>]*>/gi;
    let m;
    while ((m = re.exec(raw))) anchors.push(m.index);
    if (!anchors.length) return [raw];
    return anchors.map((s, i) => raw.slice(s, i + 1 < anchors.length ? anchors[i + 1] : raw.length));
  }

  const cellText = (raw) => unescapeHtml(raw.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ')).replace(/\u00a0/g, ' ').trim();

  /** layout: GRV | GRDT | GRDT_NNS | UNC | UNC_NNS */
  function parseDetailCells(html, layout) {
    const hasCol10 = /\bcel_10(?:_|\b)/i.test(html || '');
    const moneyCol = layout === 'GRV' ? 6 : layout.indexOf('GRDT') === 0 ? 8 : 7;
    const nns = /NNS$/.test(layout);
    const taxCol = hasCol10 ? 9 : 8, benCol = hasCol10 ? 10 : 9;
    const rows = [];
    splitJasperPages(html).forEach((page, pi) => {
      for (const c of iterJasperCells(page)) {
        let row = rows.find((r) => r.page === pi && Math.abs(r.top - c.top) <= 2);
        if (!row) { row = { page: pi, top: c.top, cells: {} }; rows.push(row); }
        const col = c.col === 'soTien' ? moneyCol : /^\d+$/.test(c.col) ? parseInt(c.col, 10) : c.col;
        const txt = cellText(c.raw);
        if (!(col in row.cells) || txt.length > row.cells[col].length) row.cells[col] = txt;
      }
    });
    rows.sort((a, b) => a.page - b.page || a.top - b.top);
    const details = [];
    for (const row of rows) {
      const g = (k) => row.cells[k] || '';
      const nd = g(0).trim();
      if (/^\(\d\)/.test(nd) || /Nội dung|thanh toán$|Tổng cộng/i.test(nd) && !g(moneyCol)) continue;
      const item = { noi_dung_thanh_toan: nd ? nd.slice(0, 200) : null };
      if (layout === 'GRV') {
        Object.assign(item, {
          ma_ndkt: cleanValue(g(1)), ma_chuong: cleanValue(g(2)), ma_nganh_kt: cleanValue(g(3)),
          ma_nguon_nsnn: cleanValue(g(4)), nam_khv: cleanValue(g(5)), tong_so_tien: toInt(g(6)),
          so_tien_nop_thue: toInt(g(7)), so_tien_tt_cho_dv: toInt(g(8)),
        });
      } else {
        Object.assign(item, {
          hoa_don_so: cleanValue(g(1)), hoa_don_ngay: cleanValue(g(2)),
          chung_tu_so: cleanValue(g(3)), chung_tu_ngay: cleanValue(g(4)),
        });
        if (layout.indexOf('GRDT') === 0) {
          Object.assign(item, { ma_ndkt: cleanValue(g(5)), ma_nganh_kt: cleanValue(g(6)), ma_nguon_nsnn: cleanValue(g(7)), tong_so_tien: toInt(g(8)) });
        } else {
          Object.assign(item, { ma_nguon_ns: cleanValue(g(5)), nien_do_ns: cleanValue(g(6)), so_tien: toInt(g(7)) });
        }
        if (nns) {
          item.so_tien_nop_thue = toInt(g(taxCol));
          item.so_tien_tt_cho_dv = toInt(g(benCol));
        }
      }
      const amount = item.tong_so_tien != null ? item.tong_so_tien : item.so_tien;
      if (amount == null && !item.hoa_don_so && !item.ma_ndkt) continue;
      details.push(item);
    }
    return details;
  }

  /** Phương án dự phòng: đọc chi tiết từ văn bản thuần khi không có ô jrcel. */
  function parseDetailFromText(text, docType) {
    const start = text.indexOf('Nội dung thanh toán'), end = text.indexOf('Tổng cộng');
    if (start === -1 || end <= start) return [];
    const section = text.slice(start, end);
    const chung = extract(section, /Nội\s*dung\s*thanh\s*toán\s*chung\s*:?[^\S\n]*([^\n]+)/i);
    let data = section;
    const m = /Hóa\s*đơn\s+Chứng\s*từ/i.exec(section);
    if (m) {
      const rest = section.slice(m.index + m[0].length);
      const e = /\(\s*1\s*\)/i.exec(rest);
      data = e ? rest.slice(e.index + e[0].length) : rest;
    }
    const amounts = [];
    const re = /\d{1,3}(?:\.\d{3})+/g;
    let am;
    while ((am = re.exec(data))) {
      const after = data.slice(am.index + am[0].length, am.index + am[0].length + 8);
      if (/^\s*(?:đ\/|đồng|vnd|lít|ngày|km|tháng)/i.test(after)) amounts.push({ i: am.index, v: am[0] });
    }
    const details = [];
    amounts.forEach((a, ai) => {
      const segStart = ai === 0 ? 0 : amounts[ai - 1].i + amounts[ai - 1].v.length;
      const seg = data.slice(segStart, a.i);
      const item = docType === 'UNC' ? { so_tien: toInt(a.v) } : { tong_so_tien: toInt(a.v) };
      const pairs = [];
      const pr = /(?:^|\s)(\d{1,10})\s+(\d{2}\/\d{2}\/\d{4})/gm;
      let pm;
      while ((pm = pr.exec(seg))) pairs.push(pm);
      if (pairs.length >= 1) { item.hoa_don_so = pairs[0][1]; item.hoa_don_ngay = pairs[0][2]; }
      if (pairs.length >= 2) { item.chung_tu_so = pairs[1][1]; item.chung_tu_ngay = pairs[1][2]; }
      let tp = pairs.length ? seg.slice(0, pairs[0].index) : seg;
      tp = tp.replace(/\s+/g, ' ').replace(/^\s*(?:\(\d+\)\s*)+/, '').trim();
      item.noi_dung_thanh_toan = tp.length >= 5 ? tp.slice(0, 200) : chung;
      details.push(item);
    });
    return details;
  }

  const NNS_RE = /N[ộỘôÔoO]P\s*NG[ÂA]N\s*S[ÁA]CH/i;

  function parseNns(text, html) {
    const out = { nns_ma_ndkt: null, so_tien_nop_thue: null, so_tien_tt_cho_dv: null };
    const hay = text + '\n' + (html || '');
    if (!NNS_RE.test(hay)) return out;
    const m = /(?:Mã\s*)?(?:N[ộÔ]i\s*dung\s*kinh\s*t[ếE]|NDKT|Mã\s*NDKT)\s*[:\s]\s*(\d{4})/i.exec(hay);
    if (m) out.nns_ma_ndkt = m[1];
    const sec = /N[ộỘôÔoO]P\s*NG[ÂA]N\s*S[ÁA]CH[\s\S]*?(?=Ngày\s*\.\.\.?\s*tháng|Thủ\s*trưởng|$)/i.exec(text);
    if (sec) {
      const vals = (sec[0].match(/\b\d{1,3}(?:\.\d{3})+\b/g) || []).map(toInt).filter((v) => v);
      if (vals.length >= 2) { out.so_tien_nop_thue = vals[vals.length - 2]; out.so_tien_tt_cho_dv = vals[vals.length - 1]; }
      else if (vals.length === 1) out.so_tien_nop_thue = vals[0];
    }
    return out;
  }

  function extractTongCong(text) {
    let m = /Tổng\s*cộng[:\s]*([0-9\.]{5,})/i.exec(text);
    if (m) return m[1].trim();
    const pos = text.indexOf('Tổng cộng');
    if (pos >= 0) {
      const nums = text.slice(pos, pos + 300).match(/\d{1,3}(?:\.\d{3})+/g);
      if (nums && nums.length) return nums.reduce((a, b) => (b.length > a.length ? b : a));
    }
    return null;
  }

  const fmtVnd = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.');

  const GRDT_HEADER = {
    ma_so_ho_so: /Mã\s*số\s*hồ\s*sơ[:\s]*([^\n]+)/i,
    mau_so: /Mẫu\s*số[:\s]*([^\n]+)/i,
    ky_hieu: /Ký\s*hiệu[:\s]*([^\n]+)/i,
    nam_ns: /Năm\s*(?:NS)?[:\s]*(\d{4})/i,
    ma_chuong: /Mã\s*chương[:\s]*(\d{3})/i,
    tai_kbnn_nguon: /Tại\s*KBNN[:\s]*([^\n]+?)(?=\s*\nTài\s*khoản|$)/i,
    don_vi_rut_du_toan: /Đơn\s*vị\s*rút\s*dự\s*toán[:\s]*([^\n]+)/i,
  };
  const UNC_HEADER = {
    mau_so: /Mẫu\s*số[:\s]*([^\n]+)/i,
    ky_hieu: /Ký\s*hiệu[:\s]*([^\n]+)/i,
    ma_so_hs: /Mã\s*số\s*hồ\s*sơ[:\s]*([^\n]+)/i,
    lap_ngay: /Lập\s*ngày[:\s]*([^\n]+)/i,
    don_vi_tra_tien: /Đơn\s*vị\s*trả\s*tiền[:\s]*([^\n]+)/i,
    dia_chi: /Địa\s*chỉ[:\s]*([^\n]+)/i,
  };

  function parseGrdt(html) {
    const text = html ? htmlToText(html) : '';
    if (!text) return {};
    const reportType = /GIẤY\s*RÚT\s*VỐN/i.test(text) ? 'GRV' : /GIẤY\s*RÚT\s*DỰ\s*TOÁN/i.test(text) ? 'GRDT' : 'UNKNOWN';
    if (reportType === 'UNKNOWN') return {};
    const isGrv = reportType === 'GRV';
    const out = {
      loai_chung_tu: 'GRDT', loai_bieu_mau: reportType, so_chung_tu: null,
      du_toan_tam_cap: false, du_toan_chinh_thuc: false, thuc_chi: false, tam_ung: false, chuyen_khoan: false, tien_mat: false,
      chi_tiet: [],
    };
    for (const k of Object.keys(GRDT_HEADER)) out[k] = extractClean(text, GRDT_HEADER[k]);
    if (isGrv) {
      out.tai_kbnn_nguon = extractClean(text, /Tại\s*cơ\s*quan\s*thanh\s*toán[: \t]*([^\n]+)/i) || out.tai_kbnn_nguon;
      out.don_vi_rut_du_toan = extractClean(text, /Chủ\s*đầu\s*tư[: \t]*([^\n]+)/i) || out.don_vi_rut_du_toan;
      out.ten_chuong_trinh = extractClean(text, /Tên\s*dự\s*án[: \t]*([^\n]+)/i);
    }
    if (!out.tai_kbnn_nguon) out.tai_kbnn_nguon = extractClean(text, /Tại\s*KBNN[: \t]*([^\n]+)/i);
    let m = /(\d{6}_\d+_\d+)/.exec(text) || /Số[:\s]*([A-Z0-9\-/_\s]*\d{6}_\d+_\d+)/i.exec(text) || /Số[:\s]*([^\n]+)/i.exec(text);
    if (m) out.so_chung_tu = m[1].replace(/\s+/g, ' ').trim();
    m = /Tài\s*khoản[:\s]*(\d{4}\.\d\.\d{7}(?:\.\d{4,5})?)/i.exec(text) || /Tài\s*khoản[:\s]*([\d\.]+)/i.exec(text);
    out.tai_khoan_nguon = m ? m[1].trim() : null;
    m = /Địa\s*chỉ:\s*([^\n]+?)(?=\s*(?:Tài\s*khoản|Tên\s*chương|Mã\s*chương|Quy\s*định|Hóa\s*đơn))/i.exec(text);
    out.dia_chi = m ? cleanValue(m[1]) : null;
    m = /Tên\s*chương\s*trình\s*mục\s*tiêu[,\s]*dự\s*án[:\s]*([\s\S]*?)(?=Mã\s*chương\s*trình|$)/i.exec(text);
    if (m && m[1].trim()) out.ten_chuong_trinh = cleanValue(m[1]);
    out.ma_chuong_trinh = extractClean(text, /Mã\s*chương\s*trình\s*mục\s*tiêu[,\s]*dự\s*án[:\s]*(\d+)/i);
    parseHopDongBlock(text, out); parseNghiemThu(text, out); parseQdPheDuyet(text, out); parseQuyDinhTamUng(text, out);
    let nd = extract(text, /Nội\s*dung\s*thanh\s*toán\s*chung\s*:[^\S\n]*([^\n]+)/i) || extract(text, /Nội\s*dung\s*thanh\s*toán\s*:[^\S\n]*([^\n]+)/i);
    if (nd && !(nd.length < 5 || nd.indexOf('Số Ngày') >= 0) && !/^[\(\d\)\s\.Số NgàyHĐ]*$/i.test(nd)) out.noi_dung_thanh_toan_chung = nd;
    out.tong_cong = extractTongCong(text);
    out.tong_so_tien_bang_chu = extract(text, /Tổng\s*số\s*tiền\s*thanh\s*toán\s*\(ghi\s*bằng\s*chữ\)[:\s]*([^\n]+)/i) ||
      extract(text, /Tổng\s*số\s*tiền\s*bằng\s*chữ[:\s]*([^\n]+)/i) || extract(text, /Tổng\s*số\s*tiền\s*ghi\s*bằng\s*chữ[: \t]*([^\n]+)/i);
    m = /Đơn\s*vị\s*[,/]\s*cá\s*nhân\s*nhận\s*tiền[ \t]*:[ \t]*([^\r\n]*)/i.exec(text) || /Đơn\s*vị\s*nhận\s*tiền[ \t]*:[ \t]*([^\r\n]*)/i.exec(text);
    out.don_vi_nhan_tien = m ? (m[1].replace(/\s+/g, ' ').trim() || null) : null;
    if (isGrv) {
      const r = extractClean(text, /Đơn\s*vị\s*nhận\s*tiền[: \t]*(.*?)(?=\s*Tổng\s*số\s*tiền\s*thanh\s*toán|\n|$)/i);
      if (r) out.don_vi_nhan_tien = r;
    }
    const mst = extract(text, /Mã\s*số\s*thuế[:\s]*([^\n]+)/i);
    out.ma_so_thue = mst && /\d/.test(mst) ? mst : null;
    let pos = text.indexOf('cá nhân nhận tiền');
    if (pos < 0) pos = text.indexOf('Đơn vị');
    out.tai_khoan_dich = null;
    if (pos > 0) {
      m = /Tài\s*khoản[:\s]*([A-Z0-9][A-Z0-9\.\-]{3,30})/i.exec(text.slice(pos));
      if (m) out.tai_khoan_dich = m[1].trim().replace(/\./g, '');
    }
    m = /Tại\s*Kho\s*bạc\s*Nhà\s*nước[/\s]*ngân\s*hàng[:\s]*([^\n]+)/i.exec(text) || /Tại\s*KBNN\s*\(NH\)[:\s]*([^\n]+)/i.exec(text) ||
      /Tại\s*cơ\s*quan\s*thanh\s*toán\s*\(NH\)[: \t]*([^\n]+)/i.exec(text);
    out.tai_kho_bac_dich = null;
    if (m) {
      let v = m[1].replace(/\s+/g, ' ').trim();
      const kw = NT_SIGNATURE.exec(v);
      if (kw) v = v.slice(0, kw.index).trim();
      out.tai_kho_bac_dich = v || null;
    }
    const cs = /Hoặc\s+người\s+nhận\s+tiền(?:\s+mặt)?[ \t]*:/i.exec(text);
    let cash = cs ? text.slice(cs.index) : text;
    const mk = /^[ \t]*Ngày\s*\.\.\.\s*tháng\s*\.\.\.\s*năm/im.exec(cash);
    if (mk) cash = cash.slice(0, mk.index);
    out.hoac_nguoi_nhan_tien_mat = extractClean(cash, /Hoặc\s+người\s+nhận\s+tiền(?:\s+mặt)?[ \t]*:[ \t]*([^\r\n]*)/i);
    out.so_cccd = extractClean(cash, /Số\s*Căn\s*cước\s*công\s*dân(?:\s*\/\s*căn\s*cước)?[ \t]*:[ \t]*([^\r\n]*)/i) ||
      extractClean(cash, /Số\s*CCCD[ \t]*:[ \t]*([^\r\n]*)/i) || extractClean(cash, /Số\s*CMND[ \t]*:[ \t]*([^\r\n]*)/i);
    out.cap_ngay = extractClean(cash, /Cấp\s*ngày[ \t]*:[ \t]*([^\r\n]*)/i);
    out.noi_cap = extractClean(cash, /Nơi\s*cấp[ \t]*:[ \t]*([^\r\n]*)/i);
    out.no_tai_khoan = extract(text, /Nợ\s*tài\s*khoản[:\s]*([0-9\.]{9,15})/i);
    out.co_tai_khoan = extract(text, /Có\s*tài\s*khoản[:\s]*([0-9\.]{9,15})/i);
    out.ma_dia_ban_hanh_chinh = extract(text, /Mã\s*địa\s*bàn\s*hành\s*chính[:\s]*(\d+)/i);
    const bank = extract(text, /Tên\s*ngân\s*hàng[/\s]*Kho\s*bạc\s*Nhà\s*nước[\s\S]*?nơi\s*nhận\s*tiền\s*mặt[: \t]*([^\n]+)/i);
    out.ten_ngan_hang_kbnn = bank && !/^(?:Mã\s*số\s*thuế|Nợ\s*tài|Có\s*tài)/i.test(bank) ? bank : null;
    if (html) Object.assign(out, checkboxGrdt(html));
    const hasNns = NNS_RE.test(text);
    if (html) out.chi_tiet = parseDetailCells(html, isGrv ? 'GRV' : hasNns ? 'GRDT_NNS' : 'GRDT');
    if (!out.chi_tiet.length && isGrv) out.chi_tiet = parseDetailFromText(text, 'GRDT');
    if (isGrv) {
      out.nns_ma_ndkt = extractClean(text, /Mã\s*NDKT[ \t]*:[ \t]*(\d{4})\b/i);
      if (out.chi_tiet.length) {
        out.ma_chuong = out.ma_chuong || out.chi_tiet[0].ma_chuong || null;
        out.nam_ns = out.nam_ns || out.chi_tiet[0].nam_khv || null;
        const amts = out.chi_tiet.map((i) => i.tong_so_tien);
        if (amts.every((a) => a != null)) out.tong_cong = fmtVnd(amts.reduce((a, b) => a + b, 0));
        const tax = out.chi_tiet.reduce((a, i) => a + (i.so_tien_nop_thue || 0), 0);
        const ben = out.chi_tiet.reduce((a, i) => a + (i.so_tien_tt_cho_dv || 0), 0);
        out.so_tien_nop_thue = tax || null; out.so_tien_tt_cho_dv = ben || null;
        if (!out.noi_dung_thanh_toan_chung) out.noi_dung_thanh_toan_chung = out.chi_tiet[0].noi_dung_thanh_toan;
      }
    }
    const nns = parseNns(text, html || '');
    for (const k of Object.keys(nns)) if (nns[k] != null || out[k] === undefined) out[k] = nns[k] != null ? nns[k] : out[k] == null ? null : out[k];
    if (['13', '14'].indexOf(String(out.mau_so || '').trim()) >= 0 && out.chi_tiet.length) {
      const a = out.chi_tiet.map((i) => i.tong_so_tien);
      if (a.every((x) => x != null)) out.tong_cong = fmtVnd(a.reduce((x, y) => x + y, 0));
    }
    return out;
  }

  function extractUncAccounts(text) {
    const re = /^\s*(?!Nợ\s+|Có\s+)(?:Số\s+)?Tài\s*khoản\s*[:\-]?\s*([A-Z0-9][A-Z0-9.\-]{3,60})(?=\s|$)/gim;
    const arr = [];
    let m;
    while ((m = re.exec(text))) arr.push(m[1].trim());
    return [arr[0] || null, arr[1] || null];
  }

  function parseUnc(html) {
    const text = html ? htmlToText(html) : '';
    if (!text || !/ỦY\s*NHIỆM\s*CHI/i.test(text)) return {};
    const out = { loai_chung_tu: 'UNC', chuyen_khoan: false, tien_mat: false, chi_tiet: [] };
    for (const k of Object.keys(UNC_HEADER)) out[k === 'ma_so_hs' ? 'ma_so_ho_so' : k] = extractClean(text, UNC_HEADER[k]);
    let m = /(\d{6}_\d+_\d+)/.exec(text);
    out.so_uy_nhiem = m ? m[1] : null;
    const acc = extractUncAccounts(text);
    out.tai_khoan = acc[0]; out.tai_khoan_nhan = acc[1];
    const bounds = [text.indexOf('Nội dung thanh toán'), text.indexOf('Hợp đồng')].filter((i) => i > 0);
    const source = bounds.length ? text.slice(0, Math.min.apply(null, bounds)) : text;
    out.tai_kbnn = extract(source, /Tại\s*(?:Kho\s*bạc\s*Nhà\s*nước|KBNN)[:\s]*([^\n]+)/i);
    const nt = extract(text, /Mã\s*nhà\s*tài\s*trợ[:\s]*([^\n]+)/i);
    out.ma_nha_tai_tro = nt && nt.trim() !== 'X' ? nt : null;
    out.noi_dung_thanh_toan_chung = extract(text, /Nội\s*dung\s*thanh\s*toán\s*chung[:\s]*([^\n]+)/i);
    parseHopDongBlock(text, out); parseNghiemThu(text, out); parseQdPheDuyet(text, out); parseQuyDinhTamUng(text, out);
    out.tong_cong = extractTongCong(text);
    out.tong_so_tien_bang_chu = extract(text, /ghi\s*bằng\s*chữ[:\s]*([^\n]+)/i) || extract(text, /Tổng\s*số\s*tiền\s*bằng\s*chữ[:\s]*([^\n]+)/i);
    out.don_vi_nhan_tien = extract(text, /Đơn\s*vị[,\s]*cá\s*nhân\s*nhận\s*tiền[:\s]*([^\n]+)/i) || extract(text, /Đơn\s*vị[/\s]+cá\s*nhân\s*nhận\s*tiền[:\s]*([^\n]+)/i);
    const mst = extract(text, /Mã\s*số\s*thuế[:\s]*([^\n]+)/i);
    out.ma_so_thue = mst && /\d/.test(mst) ? mst : null;
    let rs = out.don_vi_nhan_tien ? text.indexOf(out.don_vi_nhan_tien) : -1;
    if (rs < 0) rs = text.lastIndexOf('Đơn vị');
    const dest = rs >= 0 ? text.slice(rs) : text;
    let tkn = extract(text, /Tại\s*Kho\s*bạc\s*Nhà\s*nước\/ngân\s*hàng[:\s]*([^\n]+)/i) || extract(dest, /Ngân\s*hàng[^:\n]*[:\s]*([^\n]+)/i);
    out.tai_kbnn_nhan = null;
    if (tkn) {
      const kw = NT_SIGNATURE.exec(tkn);
      if (kw) tkn = tkn.slice(0, kw.index).trim();
      out.tai_kbnn_nhan = tkn || null;
    }
    m = /Hoặc\s*người\s*nhận\s*tiền\s*mặt[:\s]*([^\n]+)/i.exec(text);
    out.hoac_nguoi_nhan_tien_mat = m && !/^Số\s*Căn\s*cước|^Mã\s*số\s*thuế|^Nơi\s*cấp|^Cấp\s*ngày/i.test(m[1].trim()) && m[1].trim().length >= 3 ? m[1].trim() : null;
    m = /Số\s*Căn\s*cước\s*công\s*dân\/căn\s*cước[:\s]*([^\n]+)/i.exec(text);
    out.so_cccd = m && /^\d{9,12}$/.test(m[1].trim()) ? m[1].trim() : null;
    const no = text.match(/Nợ\s*tài\s*khoản[:\s]*([0-9\.]{8,})/gi) || [], co = text.match(/Có\s*tài\s*khoản[:\s]*([0-9\.]{8,})/gi) || [];
    const num = (s) => (/([0-9\.]{8,})\s*$/.exec(s) || [])[1] || null;
    out.no_tai_khoan_1 = no[0] ? num(no[0]) : null; out.no_tai_khoan_2 = no[1] ? num(no[1]) : null;
    out.co_tai_khoan_1 = co[0] ? num(co[0]) : null; out.co_tai_khoan_2 = co[1] ? num(co[1]) : null;
    m = /Mã\s*địa\s*bàn\s*hành\s*chính[:\s]*(\d{2,6})/i.exec(text);
    out.ma_dia_ban_hanh_chinh = m ? m[1] : null;
    out.ngan_hang_kbnn = extract(text, /Ngân\s*hàng[/\s]*Kho\s*bạc\s*Nhà\s*nước[\s\S]*?nơi\s*nhận\s*tiền\s*mặt[:\s]*([^\n]+)/i);
    if (html) Object.assign(out, checkboxUnc(html));
    const hasNns = NNS_RE.test(text);
    if (html) out.chi_tiet = parseDetailCells(html, hasNns ? 'UNC_NNS' : 'UNC');
    if (!out.chi_tiet.length) out.chi_tiet = parseDetailFromText(text, 'UNC');
    const nns = parseNns(text, '');
    for (const k of Object.keys(nns)) out[k] = nns[k];
    if (['17', '18'].indexOf(String(out.mau_so || '').trim()) >= 0 && out.chi_tiet.length) {
      const a = out.chi_tiet.map((i) => i.so_tien);
      if (a.every((x) => x != null)) out.tong_cong = fmtVnd(a.reduce((x, y) => x + y, 0));
    }
    return out;
  }

  const api = { htmlToText, classifyReportHtml, isExcludedDocumentName, cleanValue, toInt, parseGrdt, parseUnc, extractContractNumbers, unescapeHtml };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DvcParser = api;
})(typeof self !== 'undefined' ? self : this);
