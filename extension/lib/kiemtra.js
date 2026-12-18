/* Nghiệp vụ kiểm tra chứng từ: hợp lệ, trùng lặp, lũy kế hợp đồng.
 * Port từ edvc_kiem_tra.py. Các hàm gốc bị lỗi giải mã (_validate_year, _validate_flags_and_content,
 * check_document/_compare/batch_scan) được dựng lại theo mô tả/bài test trong bản gốc – xem ghi chú "dựng lại". */
(function (root) {
  'use strict';

  function parseVnd(v) {
    if (v == null || v === '') return null;
    if (typeof v === 'number') return v;
    const c = String(v).trim().replace(/\./g, '').replace(/,/g, '');
    return /^-?\d+$/.test(c) ? parseInt(c, 10) : null;
  }
  const normInvoice = (v) => { const s = (v || '').trim(); return s.replace(/^0+/, '') || '0'; };
  const extractMaQhns = (acc) => { const p = acc ? acc.split('.') : []; return p.length >= 3 && p[2].trim() ? p[2].trim() : null; };
  const nz = (v) => (v == null ? '' : String(v));

  /** Dựng Document từ kết quả parse. */
  function documentFromParsed(data, profileId, createdAt) {
    const type = data.loai_chung_tu || '';
    const isG = type === 'GRDT';
    const details = (data.chi_tiet || []).map((it) => ({
      invoiceNumber: nz(it.hoa_don_so), invoiceDate: nz(it.hoa_don_ngay), description: nz(it.noi_dung_thanh_toan),
      amount: parseVnd(isG ? it.tong_so_tien : it.so_tien),
      budgetSource: nz(it.ma_nguon_nsnn || it.ma_nguon_ns), budgetItem: isG ? nz(it.ma_ndkt) : '',
      fiscalYear: nz(it.nam_khv || it.nien_do_ns), chapter: isG ? nz(it.ma_chuong) : '',
      voucherNumber: nz(it.chung_tu_so), voucherDate: nz(it.chung_tu_ngay),
    }));
    return {
      number: nz(isG ? data.so_chung_tu : data.so_uy_nhiem), documentType: type,
      profileId: nz(profileId || data.ma_so_ho_so), account: nz(isG ? data.tai_khoan_nguon : data.tai_khoan),
      recipient: nz(data.don_vi_nhan_tien), taxId: nz(data.ma_so_thue), total: nz(data.tong_cong),
      createdAt: createdAt || new Date().toISOString(),
      contractNumber: nz(data.hop_dong_quyet_dinh), contractTotal: nz(data.tong_so_tien_hop_dong),
      contractDate: nz(data.ngay_hop_dong), contractCounterparty: nz(data.ky_voi_don_vi),
      fiscalYear: nz(isG ? data.nam_ns : ''), details,
      temporaryBudget: isG && !!data.du_toan_tam_cap, officialBudget: isG && !!data.du_toan_chinh_thuc,
      actualPayment: isG && !!data.thuc_chi, advancePayment: isG && !!data.tam_ung,
      bankTransfer: !!data.chuyen_khoan, cashPayment: !!data.tien_mat,
      chapter: isG ? nz(data.ma_chuong) : '', commonDescription: nz(data.noi_dung_thanh_toan_chung),
      destinationAccount: nz(isG ? data.tai_khoan_dich : data.tai_khoan_nhan), destinationBank: nz(isG ? data.tai_kho_bac_dich : data.tai_kbnn_nhan),
      cashRecipient: nz(data.hoac_nguoi_nhan_tien_mat), taxBudgetItem: nz(data.nns_ma_ndkt),
      taxAmount: parseVnd(data.so_tien_nop_thue), recipientAmount: parseVnd(data.so_tien_tt_cho_dv),
      formCode: nz(data.mau_so), formSymbol: nz(data.ky_hieu),
    };
  }

  const issue = (code, severity, message) => ({ code, severity, message });
  const fmt = (n) => Number(n).toLocaleString('en-US').replace(/,/g, '.');

  function chapterBudgetLevel(ch) {
    const v = parseInt(String(ch || '').trim(), 10);
    if (isNaN(v)) return '';
    if (v >= 1 && v <= 399) return '1';
    if (v >= 400 && v <= 599) return '2';
    if (v >= 800 && v <= 989) return '4';
    return '';
  }

  /** Dựng lại: năm NS phải hợp lý so với năm hiện tại. */
  function validateYear(value, today, label) {
    const v = String(value || '').trim();
    if (!v) return [issue('YEAR', 'WARN', label + ' trống')];
    if (!/^\d{4}$/.test(v)) return [issue('YEAR', 'WARN', label + ' không hợp lệ: ' + v)];
    const y = +v, cur = today.getFullYear();
    if (y > cur) return [issue('YEAR', 'ERROR', label + ' ' + y + ' lớn hơn năm hiện tại ' + cur)];
    if (y < cur - 1) return [issue('YEAR', 'WARN', label + ' ' + y + ' đã cũ so với năm hiện tại ' + cur)];
    return [];
  }

  /** Dựng lại: kiểm tra các cờ và nội dung. */
  function validateFlagsAndContent(d) {
    const out = [];
    if (d.documentType === 'GRDT' && !(d.temporaryBudget || d.officialBudget)) out.push(issue('BUDGET_KIND', 'WARN', 'Chưa chọn loại dự toán (tạm cấp / chính thức)'));
    if (d.documentType === 'GRDT' && !(d.actualPayment || d.advancePayment)) out.push(issue('PAYMENT_KIND', 'WARN', 'Chưa chọn thực chi / tạm ứng'));
    if (d.bankTransfer && d.cashPayment) out.push(issue('PAYMENT_METHOD', 'ERROR', 'Chọn đồng thời chuyển khoản và tiền mặt'));
    if (!d.bankTransfer && !d.cashPayment) out.push(issue('PAYMENT_METHOD', 'WARN', 'Chưa chọn hình thức chuyển khoản / tiền mặt'));
    if (!d.recipient) out.push(issue('RECIPIENT', 'WARN', 'Thiếu đơn vị/cá nhân nhận tiền'));
    if (!d.commonDescription && !d.details.some((x) => x.description)) out.push(issue('CONTENT', 'WARN', 'Thiếu nội dung thanh toán'));
    return out;
  }

  function validateAmounts(d) {
    const out = [];
    const total = parseVnd(d.total);
    const amts = d.details.map((x) => x.amount);
    if (total != null && amts.length && amts.every((a) => a != null)) {
      const sum = amts.reduce((a, b) => a + b, 0);
      if (sum !== total) out.push(issue('DETAIL_TOTAL', 'ERROR', 'Tổng chứng từ ' + fmt(total) + ' khác tổng chi tiết ' + fmt(sum)));
    }
    if (total != null && (d.taxAmount != null || d.recipientAmount != null)) {
      const nns = (d.taxAmount || 0) + (d.recipientAmount || 0);
      if (nns !== total) out.push(issue('NNS_TOTAL', 'ERROR', 'Tiền nộp thuế + trả đơn vị (' + fmt(nns) + ') khác tổng chứng từ (' + fmt(total) + ')'));
    }
    return out;
  }

  function validateRecipient(d) {
    const out = [];
    const form = (d.formCode || '').trim().toLowerCase().replace(/ /g, '');
    const taxOnly = ['18', '14'].indexOf(form) >= 0 && d.recipientAmount != null && d.recipientAmount <= 0;
    if (d.bankTransfer && !d.destinationAccount && !taxOnly) out.push(issue('DESTINATION_ACCOUNT', 'WARN', 'Chuyển khoản nhưng không có tài khoản nhận'));
    if (d.bankTransfer && d.destinationAccount && !d.destinationBank) out.push(issue('DESTINATION_BANK', 'WARN', 'Có tài khoản nhận nhưng thiếu mã ngân hàng/KBNN nhận'));
    if (d.cashPayment && !d.cashRecipient) out.push(issue('CASH_RECIPIENT', 'WARN', 'Tiền mặt nhưng không có người nhận tiền'));
    if (d.taxAmount != null && d.taxAmount > 0) {
      if (!d.taxBudgetItem) out.push(issue('NNS_BUDGET_ITEM', 'WARN', 'Có tiền nộp thuế nhưng thiếu mã NDKT nộp NSNN'));
      if (!d.taxId) out.push(issue('NNS_TAX_ID', 'WARN', 'Có tiền nộp thuế nhưng thiếu mã số thuế'));
    }
    return out;
  }

  /** knownBudgetItems / knownChapters: Set hoặc null (null = bỏ qua kiểm tra danh mục). */
  function validate(d, knownBudgetItems, today, knownChapters) {
    today = today || new Date();
    const issues = [];
    const parts = (d.account || '').split('.').map((s) => s.trim());
    const accountCode = parts[0] || '', level = parts[1] || '';
    if (d.documentType === 'GRDT') {
      if (!d.account) issues.push(issue('ACCOUNT_SOURCE', 'WARN', 'Không có TKTN'));
      const sources = Array.from(new Set(d.details.map((x) => x.budgetSource))).sort();
      for (const s of sources) {
        const bad = (accountCode === '9523' && ['13', '14'].indexOf(s) < 0) || (accountCode === '9527' && s === '13');
        if (bad) {
          const reason = accountCode === '9523' ? 'nguồn phải là 13 hoặc 14' : 'không được đi với nguồn 13';
          issues.push(issue('ACCOUNT_SOURCE', 'ERROR', 'Tài khoản ' + accountCode + ' đi với mã nguồn ' + (s || '(trống)') + ': ' + reason));
        }
      }
      if (level === '3') issues.push(issue('BUDGET_LEVEL_3', 'WARN', 'Tài khoản ' + d.account + ' còn sử dụng cấp ngân sách 3'));
      const chapters = new Set(d.details.map((x) => x.chapter)); if (d.chapter) chapters.add(d.chapter); chapters.delete('');
      for (const ch of Array.from(chapters).sort()) {
        const exp = chapterBudgetLevel(ch);
        if (exp && d.account && level !== exp) issues.push(issue('CHAPTER_BUDGET_LEVEL', 'WARN', 'Mã chương ' + ch + ' thuộc cấp ' + exp + ' nhưng tài khoản ' + (d.account || '(trống)') + ' có cấp ' + (level || '(trống)')));
      }
      if (d.temporaryBudget && ['9527', '9523'].indexOf(accountCode) >= 0) issues.push(issue('TEMPORARY_BUDGET_ACCOUNT', 'ERROR', 'Dự toán tạm cấp không được dùng tài khoản ' + accountCode + ', cần đối chiếu quyết định giao dự toán'));
      else if (d.temporaryBudget) issues.push(issue('TEMPORARY_BUDGET', 'WARN', 'Chứng từ dùng dự toán tạm cấp; cần đối chiếu quyết định giao dự toán'));
      issues.push.apply(issues, validateYear(d.fiscalYear, today, 'Năm NS'));
      if (knownBudgetItems) {
        const items = new Set(d.details.map((x) => x.budgetItem).filter(Boolean)); if (d.taxBudgetItem) items.add(d.taxBudgetItem);
        for (const it of Array.from(items).sort()) if (!knownBudgetItems.has(it)) issues.push(issue('BUDGET_ITEM', 'ERROR', it + ': không có trong MLNS'));
      }
    } else if (d.documentType !== 'UNC') {
      issues.push(issue('DOCUMENT_TYPE', 'WARN', 'Không rõ loại chứng từ: ' + d.documentType));
    }
    issues.push.apply(issues, validateFlagsAndContent(d));
    issues.push.apply(issues, validateAmounts(d));
    issues.push.apply(issues, validateRecipient(d));
    if (knownChapters) {
      const chapters = new Set(d.details.map((x) => x.chapter)); if (d.chapter) chapters.add(d.chapter); chapters.delete('');
      for (const ch of Array.from(chapters).sort()) if (!knownChapters.has(ch)) issues.push(issue('CHAPTER', 'ERROR', 'Mã chương ' + ch + ': không có trong danh mục'));
      if (d.chapter) {
        const diff = Array.from(new Set(d.details.map((x) => x.chapter).filter((c) => c && c !== d.chapter))).sort();
        const forms = [d.formCode, d.formSymbol].map((v) => (v || '').trim().toLowerCase().replace(/ /g, ''));
        const split = forms.some((v) => v === '05a/tt' || /^c2-02b(?:\/(?:ns|kb))?$/.test(v));
        if (diff.length && !split) issues.push(issue('CHAPTER_MISMATCH', 'WARN', 'Mã chương master ' + d.chapter + ' khác chi tiết: ' + diff.join(', ')));
      }
    }
    return issues;
  }

  /* ---------- trùng lặp ---------- */
  const sameRecipient = (a, b) => (!!a.taxId.trim() && a.taxId.trim() === b.taxId.trim()) || (!!a.recipient.trim() && a.recipient.trim() === b.recipient.trim());
  const periodStart = (today) => new Date(today.getMonth() === 0 ? today.getFullYear() - 1 : today.getFullYear(), 0, 1);

  function voucherDate(d) {
    const m = /^(\d{2})(\d{2})(\d{2})_/.exec(d.number || '');
    return m ? new Date(2000 + +m[1], +m[2] - 1, +m[3]) : null;
  }

  /** Dựng lại: hai tiêu chí – cùng hóa đơn (số + ngày) hoặc cùng nội dung + số tiền, và cùng bên nhận tiền. */
  function compare(cur, other) {
    const hits = [];
    if (!sameRecipient(cur, other)) return hits;
    const seen = new Set();
    for (const a of cur.details) {
      for (const b of other.details) {
        if (a.invoiceNumber && a.invoiceDate && normInvoice(a.invoiceNumber) === normInvoice(b.invoiceNumber) && a.invoiceDate === b.invoiceDate && !seen.has('i' + a.invoiceNumber)) {
          seen.add('i' + a.invoiceNumber);
          hits.push({ criterion: 'invoice', documentNumber: other.number, documentType: other.documentType, profileId: other.profileId, detail: 'Trùng Hoá đơn ' + a.invoiceNumber + ' ngày ' + a.invoiceDate });
        }
        const text = (a.description || '').trim();
        if (text.length > 10 && text.indexOf('Số Ngày') < 0 && text === (b.description || '').trim() && a.amount != null && a.amount === b.amount && !seen.has('d' + text + a.amount)) {
          seen.add('d' + text + a.amount);
          hits.push({ criterion: 'description', documentNumber: other.number, documentType: other.documentType, profileId: other.profileId, detail: 'Trùng ND + Tiền (' + fmt(a.amount) + 'đ)' });
        }
      }
    }
    return hits;
  }

  function checkDocument(cur, documents, today) {
    today = today || new Date();
    const start = periodStart(today), hits = [];
    for (const o of documents) {
      if (o.number === cur.number && o.documentType === cur.documentType) continue;
      const vd = voucherDate(o);
      if (vd && vd < start) continue;
      hits.push.apply(hits, compare(cur, o));
    }
    return hits;
  }

  function batchScan(documents, fromDate, toDate) {
    const all = [];
    for (const d of documents) {
      const vd = voucherDate(d);
      if (vd && ((fromDate && vd < fromDate) || (toDate && vd > toDate))) continue;
      const hits = checkDocument(d, documents, toDate || new Date());
      if (hits.length) all.push({ document: d, hits });
    }
    return all;
  }

  /* ---------- lũy kế hợp đồng ---------- */
  const RETRY = /\b(?:chuyen\s+lai|(?:chuyen|thanh\s+toan)\s+lan\s*(?:[2-9]|\d{2,})\b|rut\s+lan\s*(?:[2-9]|\d{2,})\s+do\s+sai\s+thong\s+tin\s+cccd\b|sai\s+ten\s+don\s+vi\s+huong\b|sai\s+tai\s+khoan\b)/i;
  const stripVn = (s) => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D');
  function isRetryTransfer(d) {
    const hay = stripVn([d.commonDescription].concat(d.details.map((x) => x.description)).join(' '));
    return RETRY.test(hay);
  }

  function summarizeContract(contractNumber, contractTotal, documents, manualPayments) {
    const docs = documents.filter((d) => d.contractNumber === contractNumber).sort((a, b) => {
      const va = voucherDate(a) || new Date(8.64e15), vb = voucherDate(b) || new Date(8.64e15);
      return va - vb || (a.number < b.number ? -1 : 1);
    });
    let total = 0; const payments = [];
    for (const d of docs) {
      const amt = parseVnd(d.total);
      if (amt == null || isRetryTransfer(d)) continue;
      total += amt; payments.push(d);
    }
    for (const p of manualPayments || []) {
      if (p.contractNumber !== contractNumber) continue;
      const amt = parseVnd(p.amount);
      if (amt != null) { total += amt; payments.push(p); }
    }
    const value = parseVnd(contractTotal);
    let state, remaining = null;
    if (!contractNumber) state = 'NO_CONTRACT';
    else if (value == null || value <= 0) state = 'NO_VALUE';
    else if (total > value) { state = 'EXCEEDED'; remaining = value - total; }
    else if (total > value * 0.9) { state = 'WARNING_90'; remaining = value - total; }
    else { state = 'OK'; remaining = value - total; }
    return { contractNumber, contractTotal: value, cumulativePaid: total, remaining, state, payments };
  }

  const api = { parseVnd, normInvoice, extractMaQhns, documentFromParsed, validate, checkDocument, batchScan, summarizeContract, voucherDate };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DvcCheck = api;
})(typeof self !== 'undefined' ? self : this);
