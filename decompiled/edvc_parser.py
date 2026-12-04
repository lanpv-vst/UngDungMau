# Source Generated with Decompyle++
# File: edvc_parser.pyc (Python 3.9)

'''Parser chứng từ Giấy rút dự toán (GRDT) và Ủy nhiệm chi (UNC).

Ưu tiên parse TRỰC TIẾP từ HTML popup ADF (frame.content() của Playwright)
-- KHÔNG cần tải PDF về để parse. PDF chỉ là fallback khi thiếu HTML.

Được port từ code C#:
  - GiayRutDutoanParser.cs / GiayRutDutoanPdfParser.cs
  - UyNhiemChiParser.cs / UyNhiemChiPdfParser.cs

Cách hoạt động:
  1. html -> text (giữ newline theo khối <br>/</div>) rồi áp regex "label: value" kiểu PDF.
  2. Checkbox + bảng chi tiết parse từ HTML THÔ (jrcel cell + grouping theo top:pt).
  3. Nếu không có HTML -> đọc PDF bằng pypdf rồi dùng cùng bộ regex.

Chạy tự kiểm tra:  python edvc_parser.py --selftest
'''
from __future__ import annotations
import html as _html
import re
from decimal import Decimal, InvalidOperation
from typing import Optional

def _tolerant(label = None):
    out = []
    for ch in label:
        if ord(ch) > 127:
            out.append('.')
            continue
        out.append(re.escape(ch))
    return ''.join(out)


def html_to_text(raw = None):
    '''Chuyển HTML popup JasperReports thành plain text giữ dòng.

    Các thẻ phân tách khối (<br>, </div>, </p>, </tr>, </td>) -> newline
    để regex "label: value" kiểu PDF ([^\\n]+) hoạt động tốt.
    '''
    if not raw:
        return ''
    s = None.sub('(?is)<(script|style)[^>]*>.*?</\\1>', '', raw)
    s = re.sub('(?i)<br\\s*/?>', ' ', s)
    s = re.sub('(?i)</(?:div|p|tr|td|li|table|h\\d)>', '\n', s)
    s = re.sub('<[^>]+>', '', s)
    s = _html.unescape(s)
    s = s.replace(' ', ' ')
    s = re.sub('[ \\t]+', ' ', s)
    s = re.sub('\\n\\s*\\n+', '\n', s)
    return s.strip()


def classify_report_html(raw = None):
    '''Phân loại bằng tiêu đề thật của report, không dựa vào nhãn danh sách.'''
    text = html_to_text(raw).upper()
    if re.search('GIẤY\\s*RÚT\\s*VỐN', text):
        return 'GRV'
    if None.search('GIẤY\\s*RÚT\\s*DỰ\\s*TOÁN', text):
        return 'GRDT'
    if None.search('ỦY\\s*NHIỆM\\s*CHI', text):
        return 'UNC'
    if None.search('GIẤY\\s*ĐỀ\\s*NGHỊ\\s*THANH\\s*TOÁN\\s*VỐN', text):
        return 'TTTU'


def is_excluded_document_name(value = None):
    '''Bảng kê chỉ là tài liệu kèm theo, không phải chứng từ cần lưu/kiểm tra.'''
    if not value:
        pass
    normalized = re.sub('\\s+', ' ', _html.unescape('')).casefold()
    if not 'bảng kê chứng từ' in normalized and 'thanh toán' in normalized:
        pass
    return 'tạm ứng' in normalized


def clean_value(value = None):
    '''Giống CleanCellValue C#: strip tag/space, bỏ placeholder rác.'''
    if value is None:
        return None
    value = None.sub('<[^>]+>', '', value)
    value = _html.unescape(value)
    value = re.sub('\\s+', ' ', value).strip()
    if value or value in ('-', '–', '—', '...', '.'):
        return None


def _to_int(value = None):
    """Bỏ '.'/',' rồi parse số tiền -> int VND (0 nếu rỗng trả None)."""
    if value is None:
        return None
    cleaned = None(value).replace('.', '').replace(',', '').strip()
    if not cleaned:
        return None
    :
        if value is None:
            return None
        cleaned = None(value).replace('.', '').replace(',', '').strip()
        if not cleaned:
            return None
        
        return int(Decimal(cleaned))
    return int(Decimal(cleaned))


def _extract(text = None, pattern = None):
    """Regex 1 nhóm bắt, strip, trả None nếu rỗng/'...'."""
    m = re.search(pattern, text, re.I | re.S)
    if not m:
        return None
    v = None.group(1).strip()
    if v or v == '...':
        return None


def _extract_clean(text = None, pattern = None):
    v = _extract(text, pattern)
    return clean_value(v)


def _split_dated(value = None):
pass  # DECOMPILE FAILED: _split_dated

_HD_BLOCK_RE = re.compile('Hợp\\s*đồng[/\\s]*Quyết\\s*định[^:]*số:\\s*(.*?)(?=Văn\\s*bản|Quy\\s*định\\s*về|$)', re.I | re.S)

def _parse_hop_dong_block(text = None, out = None):
    """Port khối 'Hợp đồng/Quyết định số: ... ngày ... tổng số tiền: ... ký với...'."""
    m = _HD_BLOCK_RE.search(text)
    if not m:
        alternate = re.search('Căn\\s*cứ\\s*hợp\\s*đồng\\s*số[: \\t]*([^\\n,;]+)', text, re.I)
        if alternate:
            out['hop_dong_quyet_dinh'] = clean_value(alternate.group(1))
        return None
    block = None.group(1)
    so = re.search('^(.*?)\\s*ngày', block, re.I | re.S)
    if so:
        v = re.sub('\\s+', ' ', so.group(1)).strip()
        if v and v not in ('...', 'ngày...'):
            out['hop_dong_quyet_dinh'] = v
    ngay = _split_dated(block)
    if ngay:
        out['ngay_hop_dong'] = ngay
    tien = re.search('tổng\\s*số\\s*tiền:\\s*(.*?)\\s*ký\\s*với', block, re.I | re.S)
    if tien:
        v = tien.group(1).strip()
        if v and v != '...' and len(v) > 1:
            out['tong_so_tien_hop_dong'] = v
    ky = re.search('ký\\s*với\\s*đơn\\s*vị[/\\s]*tổ\\s*chức[/\\s]*cá\\s*nhân:\\s*(.*?)(?=\\r|\\n|Đơn\\s*vị\\s*rút|Mã\\s*số\\s*hồ|Số:|$)', block, re.I)
    if ky:
        v = ky.group(1).strip().rstrip('.')
        if not len(v) >= 2 and re.match('^[\\.\\s,]+$', v):
            out['ky_voi_don_vi'] = v


def extract_contract_numbers(html = None):
pass  # DECOMPILE FAILED: extract_contract_numbers

_NT_SIGNATURE = re.compile('Thủ\\s*trưởng|Kế\\s*toán\\s*trưởng|Lãnh\\s*đạo|Kế\\s*toán|Ngày\\s*ký:|Người\\s*ký:|Chức\\s*danh:|Đơn\\s*vị:', re.I)

def _parse_nghiem_thu(text = None, out = None):
    so = re.search('Văn\\s*bản[/\\s]*Biên\\s*bản\\s*nghiệm\\s*thu\\s*số\\s*:?\\s*([^\\s,]+)', text, re.I)
    if so and so.group(1).strip() not in ('...', 'ngày...'):
        out['van_ban_nghiem_thu'] = so.group(1).strip()
    ngay = re.search('Văn\\s*bản[/\\s]*Biên\\s*bản\\s*nghiệm\\s*thu[^\\n]*ngày\\s+(\\d{1,2})\\s+tháng\\s+(\\d{1,2})\\s+năm\\s+(\\d{4})', text, re.I | re.S)
    if ngay:
        (d, mo, y) = ngay.groups()
        if int(d) > 0 and int(mo) > 0 and int(y) > 2000:
            out['ngay_nghiem_thu'] = f'''{int(d):02d}/{int(mo):02d}/{y}'''
    tien = re.search('Văn\\s*bản[/\\s]*Biên\\s*bản\\s*nghiệm\\s*thu[^\\n]*tổng\\s*số\\s*tiền[:\\s]*([\\d\\.,]+)', text, re.I | re.S)
    if tien and len(tien.group(1).strip()) > 1:
        out['tong_so_tien_nghiem_thu'] = tien.group(1).strip()
    ky = re.search('Văn\\s*bản[/\\s]*Biên\\s*bản\\s*nghiệm\\s*thu.*?ký\\s*với[^:\\n]*:[: \\t]*([^\\n]+(?:\\n(?![^\\n]*:)[^\\n]+)?)', text, re.I | re.S)
    if ky:
        v = re.sub('\\s+', ' ', ky.group(1)).strip().rstrip('.')
        if not len(v) >= 2 and re.match('^[\\.\\s,]+$', v):
            out['ky_voi_don_vi_nghiem_thu'] = v


def _parse_qd_phê_duyet(text = None, out = None):
    m = re.search('Quyết\\s*định\\s*phê\\s*duyệt\\s*kết\\s*quả\\s*lựa\\s*chọn\\s*nhà\\s*thầu\\s+số\\s*:?\\s*([^\\s,]+)\\s+ngày\\s+(\\d{1,2})\\s+tháng\\s+(\\d{1,2})\\s+năm\\s+(\\d{4})', text, re.I)
    if m:
        out['quyet_dinh_pd'] = m.group(1).strip()
        out['ngay_quyet_dinh_pd'] = f'''{int(m.group(2)):02d}/{int(m.group(3)):02d}/{m.group(4)}'''


def _parse_quy_dinh_tam_ung(text = None, out = None):
    m = re.search('Quy\\s*định\\s*về\\s*mức\\s*tạm\\s*ứng\\s*tại\\s*Hợp\\s*đồng[/\\s]*Quyết\\s*định[^:]*:[ \\t]*([^\\n]+)', text, re.I)
    if not m:
        return None
    v = None.group(1).strip().rstrip('.')
    if v and len(v) < 2 or re.match('^(Hóa\\s*đơn|Chứng\\s*từ|Nội\\s*dung|Mã\\s*số|={3})', v, re.I):
        return None
    out['quy_dinh_muc_tam_ung'] = None

_ABS_DIV_RE = re.compile('<div\\s+style="position:absolute;left:(\\d+)pt;top:(\\d+)pt;width:(\\d+)pt;height:(\\d+)pt;([^"]*)"[^>]*>(.*?)</div>', re.S | re.I)

def _checkbox_grdt(html = None, labels = None):
    '''Port ParseCheckboxesFromHtmlContent: checkbox gần nhất bên phải cùng hàng (±4pt).'''
    checkboxes = []
    labels_found = []
    for left, top, width, height in _ABS_DIV_RE.finditer(html):
        m = None
        rest = m.group(5)
        inner = m.group(6)
        text = re.sub('<[^>]+>', '', inner).strip()
        has_border = 'border' in rest
        if has_border and width <= 15 and height <= 15:
            checkboxes.append((top, left, text.lower() == 'x'))
            continue
        if has_border and text:
            labels_found.append((top, left, text))
            continue
            if not checkboxes:
                return (lambda .0: pass# WARNING: Decompyle incomplete
)(labels)
            result = None
            for key, label in labels.items():
                found = None
                for lb in labels_found:
                    if not label.lower() in lb[2].lower():
                        if re.search(_tolerant(label), lb[2], re.I):
                            found = lb
                        
                        if not found:
                            result[key] = False
                            continue
                (best, best_dist) = (None, 1000000000)
                for cb in checkboxes:
                    if abs(cb[0] - found[0]) > 4 or cb[1] <= found[1]:
                        continue
                    dist = cb[1] - found[1]
                    if dist < best_dist:
                        best_dist = dist
                        best = cb
                        continue
                        if best:
                            pass
                result[key] = bool(best[2])
            return result

_UN_CB_RE = re.compile('<div[^>]*width:9pt[^>]*border[^>]*>(.*?)</div>', re.I | re.S)

def _html_checkbox_near_label(html = None, label_hint = None):
    pos = html.lower().find(label_hint)
    if pos == -1:
        return False
    region = None[max(0, pos - 200):pos]
    boxes = _UN_CB_RE.findall(region)
    if not boxes:
        return False
    return None(re.search('<span[^>]*>\\s*X\\s*</span>', boxes[-1], re.I))


def _checkbox_unc(html = None):
    return _checkbox_grdt(html, {
        'chuyen_khoan': 'Chuyển khoản',
        'tien_mat': 'Tiền mặt' })

_JR_DIV_RE = re.compile('<div\\b([^>]*)>(.*?)</div>', re.I | re.S)

def _iter_jasper_cells(raw_html = None):
pass  # DECOMPILE FAILED: _iter_jasper_cells


def _split_jasper_pages(raw_html = None):
    '''Tách các trang in; tọa độ `top` của Jasper lặp lại từ đầu mỗi trang.'''
    if not raw_html:
        pass
    anchors = list(re.finditer('<a\\b[^>]*\\bname=["\\\']JR_PAGE_ANCHOR_[^"\\\']+["\\\'][^>]*>', '', re.I))
    if not anchors:
        return [
            raw_html]
    return (lambda .0 = None: for index, anchor in .0:
passcontinueraw_html[anchor.start()[anchors[index + 1].start():len(raw_html)]])(enumerate(anchors))


def _parse_detail_cells(html = None, doc_type = None):
pass  # DECOMPILE FAILED: _parse_detail_cells


def _parse_detail_from_text(text = None, doc_type = None):
    '''Fallback heuristic từ plain text (port ParseDetailTableFromText/ParseChiTietFromText).'''
    start = text.find('Nội dung thanh toán')
    end = text.find('Tổng cộng')
    if start == -1 and end == -1 or end <= start:
        return []
    section = None[start:end]
    noi_dung_chung = _extract(section, 'Nội\\s*dung\\s*thanh\\s*toán\\s*chung\\s*:?[^\\S\\n]*([^\\n]+)')
    if not re.search('Số\\s+Ngày\\s+Số\\s+Ngày', section, re.I):
        pass
    m = re.search('Hóa\\s*đơn\\s+Chứng\\s*từ', section, re.I)
    data = section
    if m:
        after = m.end()
        end_h = re.search('\\(\\s*1\\s*\\)', section[after:], re.I)
        data = section[after + end_h.end() if end_h else 0:]
    amounts = (lambda .0: [ (mm.start(), mm.group(0)) for mm in .0 ])(re.finditer('\\d{1,3}(?:\\.\\d{3})+', data))
    amounts = (lambda .0 = None: [ (i, v) for i, v in .0 if re.match('^\\s*(?:đ/|đồng|vnd|lít|ngày|km|tháng)', data[i + len(v):i + len(v) + 8], re.I) ])(amounts)
    if not amounts:
        return []
    details = None
    for idx, val in enumerate(amounts):
        seg_start = 0 if ai == 0 else amounts[ai - 1][0] + len(amounts[ai - 1][1])
        seg = data[seg_start:idx]
        item = {
            'so_tien': _to_int(val) } if doc_type == 'UNC' else {
            'tong_so_tien': _to_int(val) }
        ns = (lambda .0 = None: [ mm for mm in .0 if re.search('/\\d{2}/?$', seg[max(0, mm.start() - 5):mm.start()]) ])(re.finditer('\\b(\\d{2})\\s+(20\\d{2})\\b', seg))
        if ns:
            last = ns[-1]
            item['ma_nguon_ns'] = last.group(1)
            item['nien_do_ns'] = last.group(2)
        seg_before_ns = seg[:ns[-1].start()] if ns else seg
        pairs = list(re.finditer('(?:^|\\s)(\\d{1,10})\\s+(\\d{2}/\\d{2}/\\d{4})', seg_before_ns, re.M))
        if len(pairs) >= 2:
            item['hoa_don_so'] = pairs[0].group(1)
            item['hoa_don_ngay'] = pairs[0].group(2)
            item['chung_tu_so'] = pairs[1].group(1)
            item['chung_tu_ngay'] = pairs[1].group(2)
        elif len(pairs) == 1:
            item['hoa_don_so'] = pairs[0].group(1)
            item['hoa_don_ngay'] = pairs[0].group(2)
        text_part = seg_before_ns[:pairs[0].start()] if pairs else seg_before_ns
        text_part = re.sub('^\\s*(?:\\(\\d+\\)\\s*)+', '', re.sub('\\s+', ' ', text_part)).strip()
        if len(text_part) >= 5:
            item['noi_dung_thanh_toan'] = text_part[:200]
        elif noi_dung_chung:
            item['noi_dung_thanh_toan'] = noi_dung_chung
        if doc_type == 'UNC':
            if not item.get('hoa_don_ngay') and item.get('hoa_don_so'):
                item['hoa_don_ngay'] = None
            if not item.get('chung_tu_ngay') and item.get('chung_tu_so'):
                item['chung_tu_ngay'] = None
        details.append(item)
    return details

_NNS_RE = re.compile('N[ộỘôÔoO]P\\s*NG[ÂA]N\\s*S[ÁA]CH', re.I)

def _parse_nns(text = None, html = None, doc_type = None):
    out = {
        'nns_ma_ndkt': None,
        'so_tien_nop_thue': None,
        'so_tien_tt_cho_dv': None }
    hay = text + '\n' + html if html else ''
    if not _NNS_RE.search(hay):
        return out
    m = None.search('(?:Mã\\s*)?(?:N[ộÔ]i\\s*dung\\s*kinh\\s*t[ếE]|NDKT|Mã\\s*NDKT)\\s*[:\\s]\\s*(\\d{4})', hay, re.I)
    if m:
        out['nns_ma_ndkt'] = m.group(1)
    sec = re.search('N[ộỘôÔoO]P\\s*NG[ÂA]N\\s*S[ÁA]CH.*?(?=Ngày\\s*\\.\\.\\.?\\s*tháng|Thủ\\s*trưởng|$)', text, re.I | re.S)
    if sec:
        vals = (lambda .0: [ _to_int(mm.group(1)) for mm in .0 if _to_int(mm.group(1)) ])(re.finditer('\\b(\\d{1,3}(?:\\.\\d{3})+)\\b', sec.group(0)))
        if len(vals) >= 2:
            out['so_tien_nop_thue'] = vals[-2]
            out['so_tien_tt_cho_dv'] = vals[-1]
        elif len(vals) == 1:
            out['so_tien_nop_thue'] = vals[0]
    if html:
        has_col10 = bool(re.search('\\bcel_10(?:_|\\b)', html, re.I))
        tax_numeric = '9' if has_col10 else '8'
        beneficiary_numeric = '10' if has_col10 else '9'
        rows_by_top = { }
        for page_index, page in enumerate(_split_jasper_pages(html)):
            for col, top, raw in _iter_jasper_cells(page):
                known_top = None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(rows_by_top), top)
                row_key = (page_index, known_top)
                text_value = _html.unescape(re.sub('\\s+', ' ', re.sub('<[^>]+>', '', raw))).strip().replace(' ', ' ')
                row = rows_by_top.setdefault(row_key, { })
                if col in ('nopThue', tax_numeric):
                    pass
                elif col in ('ttChoDV', beneficiary_numeric):
                    pass
                
                semantic_col = col
                if not semantic_col not in row:
                    if len(text_value) > len(row[semantic_col]):
                        row[semantic_col] = text_value
                        continue
                        continue
                        total_tax = None
                        total_beneficiary = None
                        found_html_amount = False
                        for row in rows_by_top.values():
                            tax = _to_int(row.get('tax'))
                            beneficiary = _to_int(row.get('beneficiary'))
                            is_total = 'tổng cộng' in row.get('0', '').casefold()
                            if tax is not None or beneficiary is not None:
                                found_html_amount = True
                            if is_total:
                                total_tax = tax
                                total_beneficiary = beneficiary
                            elif not tax:
                                pass
                            tax += 0
                            if not beneficiary:
                                pass
                            detail_beneficiary += 0
                        if found_html_amount:
                            if total_tax is not None:
                                pass
                            elif not detail_tax:
                                pass
                            out['so_tien_nop_thue'] = None
                            if total_beneficiary is not None:
                                pass
                            elif not detail_beneficiary:
                                pass
                            out['so_tien_tt_cho_dv'] = None
    return out

_GRDT_HEADER = {
    'ma_so_ho_so': 'Mã\\s*số\\s*hồ\\s*sơ[:\\s]*([^\\n]+)',
    'mau_so': 'Mẫu\\s*số[:\\s]*([^\\n]+)',
    'ky_hieu': 'Ký\\s*hiệu[:\\s]*([^\\n]+)',
    'nam_ns': 'Năm\\s*(?:NS)?[:\\s]*(\\d{4})',
    'ma_chuong': 'Mã\\s*chương[:\\s]*(\\d{3})',
    'tai_kbnn_nguon': 'Tại\\s*KBNN[:\\s]*([^\\n]+?)(?=\\s*\\nTài\\s*khoản|$)',
    'don_vi_rut_du_toan': 'Đơn\\s*vị\\s*rút\\s*dự\\s*toán[:\\s]*([^\\n]+)' }

def _extract_tai_khoan_nguon(text = None):
    m = re.search('Tài\\s*khoản[:\\s]*(\\d{4}\\.\\d\\.\\d{7}(?:\\.\\d{4,5})?)', text, re.I)
    if not m:
        m = re.search('Tài\\s*khoản[:\\s]*([\\d\\.]+)', text, re.I)
    if m:
        return m.group(1).strip()


def _extract_tong_cong(text = None):
pass  # DECOMPILE FAILED: _extract_tong_cong


def parse_grdt(html = None, pdf_path = None):
    '''Parse GRDT. Ưu tiên HTML; nếu rỗng thì fallback PDF (cần pypdf).'''
    text = html_to_text(html) if html else ''
    if text and pdf_path:
        text = _extract_pdf_text(pdf_path)
    if not text:
        return { }
    if None:
        pass
    elif re.search('GIẤY\\s*RÚT\\s*VỐN', text, re.I):
        pass
    elif re.search('GIẤY\\s*RÚT\\s*DỰ\\s*TOÁN', text, re.I):
        pass
    
    report_type = 'UNKNOWN'
    if report_type not in ('GRDT', 'GRV'):
        return { }
    is_grv = 'GRDT' == 'GRV'
    out = {
        'loai_chung_tu': 'GRDT',
        'loai_bieu_mau': report_type,
        'ma_so_ho_so': None,
        'mau_so': None,
        'ky_hieu': None,
        'so_chung_tu': None,
        'nam_ns': None,
        'du_toan_tam_cap': False,
        'du_toan_chinh_thuc': False,
        'thuc_chi': False,
        'tam_ung': False,
        'chuyen_khoan': False,
        'tien_mat': False,
        'tai_khoan_nguon': None,
        'tai_kbnn_nguon': None,
        'ma_chuong': None,
        'don_vi_rut_du_toan': None,
        'dia_chi': None,
        'ten_chuong_trinh': None,
        'ma_chuong_trinh': None,
        'hop_dong_quyet_dinh': None,
        'ngay_hop_dong': None,
        'tong_so_tien_hop_dong': None,
        'ky_voi_don_vi': None,
        'van_ban_nghiem_thu': None,
        'ngay_nghiem_thu': None,
        'tong_so_tien_nghiem_thu': None,
        'ky_voi_don_vi_nghiem_thu': None,
        'quyet_dinh_pd': None,
        'ngay_quyet_dinh_pd': None,
        'quy_dinh_muc_tam_ung': None,
        'noi_dung_thanh_toan_chung': None,
        'tong_cong': None,
        'tong_so_tien_bang_chu': None,
        'don_vi_nhan_tien': None,
        'ma_so_thue': None,
        'tai_khoan_dich': None,
        'tai_kho_bac_dich': None,
        'hoac_nguoi_nhan_tien_mat': None,
        'so_cccd': None,
        'noi_cap': None,
        'cap_ngay': None,
        'no_tai_khoan': None,
        'co_tai_khoan': None,
        'ma_dia_ban_hanh_chinh': None,
        'ten_ngan_hang_kbnn': None,
        'nns_ma_ndkt': None,
        'so_tien_nop_thue': None,
        'so_tien_tt_cho_dv': None,
        'chi_tiet': [] }
    for key, pat in _GRDT_HEADER.items():
        out[key] = _extract_clean(text, pat)
    if is_grv:
        if not _extract_clean(text, 'Tại\\s*cơ\\s*quan\\s*thanh\\s*toán[: \\t]*([^\\n]+)'):
            pass
        out['tai_kbnn_nguon'] = out['tai_kbnn_nguon']
        if not _extract_clean(text, 'Chủ\\s*đầu\\s*tư[: \\t]*([^\\n]+)'):
            pass
        out['don_vi_rut_du_toan'] = out['don_vi_rut_du_toan']
        if not _extract_clean(text, 'Tên\\s*dự\\s*án[: \\t]*([^\\n]+)'):
            pass
        out['ten_chuong_trinh'] = out['ten_chuong_trinh']
    if not out['tai_kbnn_nguon']:
        out['tai_kbnn_nguon'] = _extract_clean(text, 'Tại\\s*KBNN[: \\t]*([^\\n]+)')
    m = re.search('(\\d{6}_\\d+_\\d+)', text)
    if not m:
        m = re.search('Số[:\\s]*([A-Z0-9\\-/_]+\\s*\\n\\s*\\d{6}_\\d+_\\d+|[A-Z0-9\\-/_\\s]*\\d{6}_\\d+_\\d+)', text, re.I | re.S)
    if not m:
        m = re.search('Số[:\\s]*([^\\n]+(?:\\n(?![^\\n]*:)[^\\n]+)?)', text, re.I | re.S)
    if m:
        out['so_chung_tu'] = re.sub('\\s+', ' ', m.group(1)).strip()
    out['tai_khoan_nguon'] = _extract_tai_khoan_nguon(text)
    m = re.search('Địa\\s*chỉ:\\s*([^\\n]+?)(?=\\s*(?:Tài\\s*khoản|Tên\\s*chương|Mã\\s*chương|Quy\\s*định|Hóa\\s*đơn))', text, re.I)
    if m:
        out['dia_chi'] = clean_value(m.group(1).strip())
    m = re.search('Tên\\s*chương\\s*trình\\s*mục\\s*tiêu[,\\s]*dự\\s*án[:\\s]*(.*?)(?=Mã\\s*chương\\s*trình|$)', text, re.I | re.S)
    if m and m.group(1).strip():
        out['ten_chuong_trinh'] = clean_value(m.group(1))
    out['ma_chuong_trinh'] = _extract_clean(text, 'Mã\\s*chương\\s*trình\\s*mục\\s*tiêu[,\\s]*dự\\s*án[:\\s]*(\\d+)')
    _parse_hop_dong_block(text, out)
    _parse_nghiem_thu(text, out)
    _parse_qd_phê_duyet(text, out)
    _parse_quy_dinh_tam_ung(text, out)
    nd = _extract(text, 'Nội\\s*dung\\s*thanh\\s*toán\\s*chung\\s*:[^\\S\\n]*([^\\n]+)')
    if not nd:
        nd = _extract(text, 'Nội\\s*dung\\s*thanh\\s*toán\\s*:[^\\S\\n]*([^\\n]+)')
    if nd:
        if not len(nd) < 5 and 'Số Ngày' in nd:
            pass
        bad = re.match('^[\\(\\d\\)\\s\\.Số NgàyHĐ]*$', nd, re.I)
        if not bad:
            out['noi_dung_thanh_toan_chung'] = nd
    out['tong_cong'] = _extract_tong_cong(text)
    if not _extract(text, 'Tổng\\s*số\\s*tiền\\s*thanh\\s*toán\\s*\\(ghi\\s*bằng\\s*chữ\\)[:\\s]*([^\\n]+)') and _extract(text, 'Tổng\\s*số\\s*tiền\\s*bằng\\s*chữ[:\\s]*([^\\n]+)'):
        pass
    out['tong_so_tien_bang_chu'] = _extract(text, 'Tổng\\s*số\\s*tiền\\s*ghi\\s*bằng\\s*chữ[: \\t]*([^\\n]+)')
    if not re.search('Đơn\\s*vị\\s*[,/]\\s*cá\\s*nhân\\s*nhận\\s*tiền[ \\t]*:[ \\t]*([^\\r\\n]*)', text, re.I):
        pass
    m = re.search('Đơn\\s*vị\\s*nhận\\s*tiền[ \\t]*:[ \\t]*([^\\r\\n]*)', text, re.I)
    if m:
        if not re.sub('\\s+', ' ', m.group(1)).strip():
            pass
        out['don_vi_nhan_tien'] = None
    if is_grv:
        recipient = _extract_clean(text, 'Đơn\\s*vị\\s*nhận\\s*tiền[: \\t]*(.*?)(?=\\s*Tổng\\s*số\\s*tiền\\s*thanh\\s*toán|\\n|$)')
        if recipient:
            out['don_vi_nhan_tien'] = recipient
    mst = _extract(text, 'Mã\\s*số\\s*thuế[:\\s]*([^\\n]+)')
    if mst and re.search('\\d', mst):
        out['ma_so_thue'] = mst
    pos = text.find('cá nhân nhận tiền')
    if pos < 0:
        pos = text.find('Đơn vị')
    if pos > 0:
        m = re.search('Tài\\s*khoản[:\\s]*([A-Z0-9][A-Z0-9\\.\\-]{3,30})', text[pos:], re.I)
        if m:
            out['tai_khoan_dich'] = m.group(1).strip().replace('.', '')
    if not re.search('Tại\\s*Kho\\s*bạc\\s*Nhà\\s*nước[/\\s]*ngân\\s*hàng[:\\s]*([^\\n]+(?:\\n(?![^\\n]*:)[^\\n]+)?)', text, re.I | re.S) and re.search('Tại\\s*KBNN\\s*\\(NH\\)[:\\s]*([^\\n]+(?:\\n(?![^\\n]*:)[^\\n]+)?)', text, re.I | re.S):
        pass
    m = re.search('Tại\\s*cơ\\s*quan\\s*thanh\\s*toán\\s*\\(NH\\)[: \\t]*([^\\n]+)', text, re.I)
    if m:
        v = re.sub('\\s+', ' ', m.group(1)).strip()
        kw = _NT_SIGNATURE.search(v)
        if kw:
            v = v[:kw.start()].strip()
        if not v:
            pass
        out['tai_kho_bac_dich'] = None
    cash_start = re.search('Hoặc\\s+người\\s+nhận\\s+tiền(?:\\s+mặt)?[ \\t]*:', text, re.I)
    cash = text[cash_start.start():] if cash_start else text
    marker = re.search('(?mi)^[ \\t]*Ngày\\s*\\.\\.\\.\\s*tháng\\s*\\.\\.\\.\\s*năm', cash)
    if marker:
        cash = cash[:marker.start()]
    out['hoac_nguoi_nhan_tien_mat'] = _extract_clean(cash, 'Hoặc\\s+người\\s+nhận\\s+tiền(?:\\s+mặt)?[ \\t]*:[ \\t]*([^\\r\\n]*)')
    if not _extract_clean(cash, 'Số\\s*Căn\\s*cước\\s*công\\s*dân(?:\\s*/\\s*căn\\s*cước)?[ \\t]*:[ \\t]*([^\\r\\n]*)') and _extract_clean(cash, 'Số\\s*CCCD[ \\t]*:[ \\t]*([^\\r\\n]*)'):
        pass
    out['so_cccd'] = _extract_clean(cash, 'Số\\s*CMND[ \\t]*:[ \\t]*([^\\r\\n]*)')
    out['cap_ngay'] = _extract_clean(cash, 'Cấp\\s*ngày[ \\t]*:[ \\t]*([^\\r\\n]*)')
    out['noi_cap'] = _extract_clean(cash, 'Nơi\\s*cấp[ \\t]*:[ \\t]*([^\\r\\n]*)')
    out['no_tai_khoan'] = _extract(text, 'Nợ\\s*tài\\s*khoản[:\\s]*([0-9\\.]{9,15})')
    out['co_tai_khoan'] = _extract(text, 'Có\\s*tài\\s*khoản[:\\s]*([0-9\\.]{9,15})')
    out['ma_dia_ban_hanh_chinh'] = _extract(text, 'Mã\\s*địa\\s*bàn\\s*hành\\s*chính[:\\s]*(\\d+)')
    bank_cash = _extract(text, 'Tên\\s*ngân\\s*hàng[/\\s]*Kho\\s*bạc\\s*Nhà\\s*nước.*?nơi\\s*nhận\\s*tiền\\s*mặt[: \\t]*([^\\n]+)')
    if not bank_cash and re.match('^(?:Mã\\s*số\\s*thuế|Nợ\\s*tài|Có\\s*tài)', bank_cash, re.I):
        out['ten_ngan_hang_kbnn'] = bank_cash
    if html:
        out.update(_checkbox_grdt(html, {
            'du_toan_tam_cap': 'Dự toán tạm cấp',
            'du_toan_chinh_thuc': 'Dự toán chính thức',
            'thuc_chi': 'Thực chi',
            'tam_ung': 'Tạm ứng',
            'chuyen_khoan': 'Chuyển khoản',
            'tien_mat': 'Tiền mặt' }))
    if not html:
        pass
    has_nns = bool(_NNS_RE.search(text + '\n' + ''))
    if html:
        if is_grv:
            pass
        elif has_nns:
            pass
        
        layout = 'GRDT'
        out['chi_tiet'] = _parse_detail_cells(html, layout)
    if not out['chi_tiet'] and is_grv:
        out['chi_tiet'] = _parse_detail_from_text(text, 'GRDT')
    if is_grv:
        out['nns_ma_ndkt'] = _extract_clean(text, 'Mã\\s*NDKT[ \\t]*:[ \\t]*(\\d{4})\\b')
        if out['chi_tiet']:
            if not out['ma_chuong']:
                pass
            out['ma_chuong'] = out['chi_tiet'][0].get('ma_chuong')
            if not out['nam_ns']:
                pass
            out['nam_ns'] = out['chi_tiet'][0].get('nam_khv')
            detail_amounts = (lambda .0: [ item.get('tong_so_tien') for item in .0 ])(out['chi_tiet'])
            total = sum((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(detail_amounts), 0)
            tax = sum((lambda .0: for item in .0:
if not item.get('so_tien_nop_thue'):
pass0)(out['chi_tiet']))
            beneficiary = sum((lambda .0: for item in .0:
if not item.get('so_tien_tt_cho_dv'):
pass0)(out['chi_tiet']))
            if detail_amounts and all((lambda .0: for amount in .0:
amount is not None)(detail_amounts)):
                out['tong_cong'] = f'''{total:,}'''.replace(',', '.')
            if not tax:
                pass
            out['so_tien_nop_thue'] = None
            if not beneficiary:
                pass
            out['so_tien_tt_cho_dv'] = None
            if not out['noi_dung_thanh_toan_chung']:
                pass
            out['noi_dung_thanh_toan_chung'] = out['chi_tiet'][0].get('noi_dung_thanh_toan')
        elif not html:
            pass
    _parse_nns(text(html, '', 'GRDT'))
    if not out.get('mau_so'):
        pass
    if str('').strip() in frozenset({'13', '14'}) and out['chi_tiet']:
        amounts = (lambda .0: [ item.get('tong_so_tien') for item in .0 ])(out['chi_tiet'])
        if all((lambda .0: for amount in .0:
amount is not None)(amounts)):
            out['tong_cong'] = f'''{sum(amounts):,}'''.replace(',', '.')
    return out

_UNC_HEADER = {
    'mau_so': 'Mẫu\\s*số[:\\s]*([^\\n]+)',
    'ky_hieu': 'Ký\\s*hiệu[:\\s]*([^\\n]+)',
    'ma_so_ho_so': 'Mã\\s*số\\s*hồ\\s*sơ[:\\s]*([^\\n]+)',
    'lap_ngay': 'Lập\\s*ngày[:\\s]*([^\\n]+)',
    'don_vi_tra_tien': 'Đơn\\s*vị\\s*trả\\s*tiền[:\\s]*([^\\n]+)',
    'dia_chi': 'Địa\\s*chỉ[:\\s]*([^\\n]+)' }

def _extract_unc_accounts(text = None):
    pattern = re.compile('(?im)^\\s*(?!Nợ\\s+|Có\\s+)(?:Số\\s+)?Tài\\s*khoản\\s*[:\\-]?\\s*([A-Z0-9][A-Z0-9.\\-]{3,60})(?=\\s|$)')
    matches = (lambda .0: [ value.strip() for value in .0 ])(pattern.findall(text))
    src = matches[0] if matches else None
    dst = matches[1] if len(matches) >= 2 else None
    return (src, dst)


def parse_unc(html = None, pdf_path = None):
    '''Parse UNC. Ưu tiên HTML; nếu rỗng thì fallback PDF (cần pypdf).'''
    text = html_to_text(html) if html else ''
    if text and pdf_path:
        text = _extract_pdf_text(pdf_path)
    if not text:
        return { }
    if not None.search('ỦY\\s*NHIỆM\\s*CHI', text, re.I):
        return { }
    out = {
        'loai_chung_tu': None,
        'mau_so': None,
        'ky_hieu': None,
        'so_uy_nhiem': None,
        'lap_ngay': None,
        'ma_so_ho_so': None,
        'chuyen_khoan': False,
        'tien_mat': False,
        'don_vi_tra_tien': None,
        'dia_chi': None,
        'tai_khoan': None,
        'tai_kbnn': None,
        'ma_nha_tai_tro': None,
        'noi_dung_thanh_toan_chung': None,
        'hop_dong_quyet_dinh': None,
        'ngay_hop_dong': None,
        'tong_so_tien_hop_dong': None,
        'ky_voi_don_vi': None,
        'van_ban_nghiem_thu': None,
        'ngay_nghiem_thu': None,
        'tong_so_tien_nghiem_thu': None,
        'ky_voi_don_vi_nghiem_thu': None,
        'quyet_dinh_pd': None,
        'ngay_quyet_dinh_pd': None,
        'quy_dinh_muc_tam_ung': None,
        'tong_cong': None,
        'tong_so_tien_bang_chu': None,
        'don_vi_nhan_tien': None,
        'ma_so_thue': None,
        'tai_khoan_nhan': None,
        'tai_kbnn_nhan': None,
        'hoac_nguoi_nhan_tien_mat': None,
        'so_cccd': None,
        'noi_cap': None,
        'cap_ngay': None,
        'no_tai_khoan_1': None,
        'co_tai_khoan_1': None,
        'no_tai_khoan_2': None,
        'co_tai_khoan_2': None,
        'ma_dia_ban_hanh_chinh': None,
        'ngan_hang_kbnn': None,
        'nns_ma_ndkt': None,
        'so_tien_nop_thue': None,
        'so_tien_tt_cho_dv': None,
        'chi_tiet': [] }
    for key, pat in _UNC_HEADER.items():
        out[key] = _extract_clean(text, pat)
    m = re.search('(\\d{6}_\\d+_\\d+)', text)
    if m:
        out['so_uy_nhiem'] = m.group(1)
    (out['tai_khoan'], out['tai_khoan_nhan']) = _extract_unc_accounts(text)
    bounds = (lambda .0: [ idx for idx in .0 if idx > 0 ])((text.find('Nội dung thanh toán'), text.find('Hợp đồng')))
    source = text[:min(bounds)] if bounds else text
    out['tai_kbnn'] = _extract(source, 'Tại\\s*(?:Kho\\s*bạc\\s*Nhà\\s*nước|KBNN)[:\\s]*([^\\n]+)')
    mntt = _extract(text, 'Mã\\s*nhà\\s*tài\\s*trợ[:\\s]*([^\\n]+)')
    if mntt and mntt.strip() != 'X':
        out['ma_nha_tai_tro'] = mntt
    out['noi_dung_thanh_toan_chung'] = _extract(text, 'Nội\\s*dung\\s*thanh\\s*toán\\s*chung[:\\s]*([^\\n]+)')
    _parse_hop_dong_block(text, out)
    _parse_nghiem_thu(text, out)
    _parse_qd_phê_duyet(text, out)
    _parse_quy_dinh_tam_ung(text, out)
    m = re.search('Tổng\\s*cộng[:\\s]*([0-9\\.]{5,})', text, re.I)
    if m and len(m.group(1).strip()) >= 5:
        out['tong_cong'] = m.group(1).strip()
    else:
        pos = text.find('Tổng cộng')
        if pos >= 0:
            nums = re.findall('\\d{1,3}(?:\\.\\d{3})+', text[pos:pos + 300])
            if nums and len(max(nums, len, **('key',))) >= 5:
                out['tong_cong'] = max(nums, len, **('key',))
    if not _extract(text, 'ghi\\s*bằng\\s*chữ[:\\s]*([^\\n]+)'):
        pass
    out['tong_so_tien_bang_chu'] = _extract(text, 'Tổng\\s*số\\s*tiền\\s*bằng\\s*chữ[:\\s]*([^\\n]+)')
    if not _extract(text, 'Đơn\\s*vị[,\\s]*cá\\s*nhân\\s*nhận\\s*tiền[:\\s]*([^\\n]+)'):
        pass
    out['don_vi_nhan_tien'] = _extract(text, 'Đơn\\s*vị[/\\s]+cá\\s*nhân\\s*nhận\\s*tiền[:\\s]*([^\\n]+)')
    mst = _extract(text, 'Mã\\s*số\\s*thuế[:\\s]*([^\\n]+)')
    if mst and re.search('\\d', mst):
        out['ma_so_thue'] = mst
    if not out['don_vi_nhan_tien']:
        pass
    recv_start = text.lower().find(''.lower())
    if recv_start < 0:
        recv_start = text.rfind('Đơn vị')
    dest = text[recv_start:] if recv_start >= 0 else text
    if not _extract(text, 'Tại\\s*Kho\\s*bạc\\s*Nhà\\s*nước/ngân\\s*hàng[:\\s]*([^\\n]+)'):
        pass
    tkn = _extract(dest, 'Ngân\\s*hàng[^:\\n]*[:\\s]*([^\\n]+)')
    if tkn:
        kw = _NT_SIGNATURE.search(tkn)
        if kw:
            tkn = tkn[:kw.start()].strip()
        if not tkn:
            pass
        out['tai_kbnn_nhan'] = None
    m = re.search('Hoặc\\s*người\\s*nhận\\s*tiền\\s*mặt[:\\s]*([^\\n]+)', text, re.I)
    if m:
        v = m.group(1).strip()
        if not re.match('^Số\\s*Căn\\s*cước|^Mã\\s*số\\s*thuế|^Nơi\\s*cấp|^Cấp\\s*ngày', v, re.I) and len(v) >= 3 and re.match('^[\\d\\s\\.,:;]+$', v):
            out['hoac_nguoi_nhan_tien_mat'] = v
    m = re.search('Số\\s*Căn\\s*cước\\s*công\\s*dân/căn\\s*cước[:\\s]*([^\\n]+)', text, re.I)
    if m and re.match('^\\d{9,12}$', m.group(1).strip()):
        out['so_cccd'] = m.group(1).strip()
    m = re.search('Nơi\\s*cấp[:\\s]*([^\\n]+)', text, re.I)
    if m and re.search('Nợ\\s*tài|Có\\s*tài|Mã\\s*địa|Ngân\\s*hàng', m.group(1), re.I) and len(m.group(1).strip()) >= 3:
        out['noi_cap'] = m.group(1).strip()
    m = re.search('Cấp\\s*ngày[:\\s]*([^\\n]+)', text, re.I)
    if m and re.search('Nơi\\s*cấp|Nợ\\s*tài|Ngân\\s*hàng', m.group(1), re.I) and len(m.group(1).strip()) >= 3:
        out['cap_ngay'] = m.group(1).strip()
    no = re.findall('Nợ\\s*tài\\s*khoản[:\\s]*([0-9\\.]{8,})', text, re.I)
    co = re.findall('Có\\s*tài\\s*khoản[:\\s]*([0-9\\.]{8,})', text, re.I)
    if no:
        out['no_tai_khoan_1'] = no[0]
    if len(no) > 1:
        out['no_tai_khoan_2'] = no[1]
    if co:
        out['co_tai_khoan_1'] = co[0]
    if len(co) > 1:
        out['co_tai_khoan_2'] = co[1]
    m = re.search('Mã\\s*địa\\s*bàn\\s*hành\\s*chính[:\\s]*(\\d{2,6})', text, re.I)
    if m:
        out['ma_dia_ban_hanh_chinh'] = m.group(1)
    out['ngan_hang_kbnn'] = _extract(text, 'Ngân\\s*hàng[/\\s]*Kho\\s*bạc\\s*Nhà\\s*nước.*?nơi\\s*nhận\\s*tiền\\s*mặt[:\\s]*([^\\n]+)')
    if html:
        out.update(_checkbox_unc(html))
    if not html:
        pass
    has_nns = bool(_NNS_RE.search(text + '\n' + ''))
    if html:
        out['chi_tiet'] = _parse_detail_cells(html, 'UNC_NNS' if has_nns else 'UNC')
    if not out['chi_tiet']:
        out['chi_tiet'] = _parse_detail_from_text(text, 'UNC')
    if not html:
        pass
    out.update(_parse_nns(text, '', 'UNC'))
    if not out.get('mau_so'):
        pass
    if str('').strip() in frozenset({'17', '18'}) and out['chi_tiet']:
        amounts = (lambda .0: [ item.get('so_tien') for item in .0 ])(out['chi_tiet'])
        if all((lambda .0: for amount in .0:
amount is not None)(amounts)):
            out['tong_cong'] = f'''{sum(amounts):,}'''.replace(',', '.')
    return out

_pdf_imported = None

def _extract_pdf_text(pdf_path = None):
    global _pdf_imported, _pdf_imported
    if _pdf_imported is None:
        
        try:
            PdfReader = PdfReader
            import pypdf
            _pdf_imported = PdfReader
        finally:
            pass
        except ImportError:
            _pdf_imported = False
        if _pdf_imported is False:
            raise RuntimeError('Thiếu thư viện pypdf (pip install pypdf) để parse PDF.')
        reader = _pdf_imported(pdf_path)
        return '\n'.join((lambda .0: for page in .0:
if not page.extract_text():
pass'')(reader.pages))


_SAMPLE_GRDT_HTML = '<!DOCTYPE html><html><body>\n<div>GIẤY RÚT DỰ TOÁN</div>\n<div style="position:absolute;left:10pt;top:10pt;width:120pt;height:10pt;">Mã số hồ sơ: H26_1163753_0128300114</div>\n<div style="position:absolute;left:10pt;top:20pt;width:120pt;height:10pt;">Mẫu số: 01/2017/TT-BTC</div>\n<div style="position:absolute;left:10pt;top:30pt;width:120pt;height:10pt;">Ký hiệu: GT1</div>\n<div style="position:absolute;left:10pt;top:40pt;width:200pt;height:10pt;">Số: 260210_1163753_0128004</div>\n<div style="position:absolute;left:10pt;top:50pt;width:120pt;height:10pt;">Năm NS: 2026</div>\n<div style="position:absolute;left:10pt;top:60pt;width:200pt;height:10pt;">Đơn vị rút dự toán: TRƯỜNG THPT NGUYỄN TRÃI</div>\n<div style="position:absolute;left:10pt;top:70pt;width:200pt;height:10pt;">Địa chỉ: 12 Nguyễn Trãi</div>\n<div style="position:absolute;left:10pt;top:80pt;width:200pt;height:10pt;">Tên chương trình mục tiêu, dự án: Chương trình MTQG</div>\n<div style="position:absolute;left:10pt;top:90pt;width:120pt;height:10pt;">Mã chương trình mục tiêu, dự án: 875</div>\n<div style="position:absolute;left:10pt;top:100pt;width:200pt;height:10pt;">Hợp đồng/Quyết định số: 01/HĐ-X ngày 04 tháng 01 năm 2026, tổng số tiền: 24000000 ký với đơn vị/tổ chức/cá nhân: CÔNG TY ABC</div>\n<div style="position:absolute;left:10pt;top:110pt;width:200pt;height:10pt;">Văn bản/Biên bản nghiệm thu số: NT-2026 ngày 02 tháng 02 năm 2026, tổng số tiền: 24000000 ký với đơn vị/tổ chức/cá nhân: CÔNG TY ABC</div>\n<div style="position:absolute;left:10pt;top:120pt;width:200pt;height:10pt;">Quy định về mức tạm ứng tại Hợp đồng/Quyết định: 30%</div>\n<div style="position:absolute;left:10pt;top:130pt;width:200pt;height:10pt;">Nội dung thanh toán chung: Thanh toán hợp đồng số 01/HĐ-X</div>\n<div style="position:absolute;left:10pt;top:140pt;width:200pt;height:10pt;">Tài khoản: 9523.4.1163753.0128</div>\n<div style="position:absolute;left:10pt;top:150pt;width:200pt;height:10pt;">Mã chương: 072</div>\n<div style="position:absolute;left:10pt;top:160pt;width:9pt;height:9pt;border:1px solid #000;"></div>\n<div style="position:absolute;left:30pt;top:160pt;width:150pt;height:10pt;">Dự toán chính thức</div>\n<div style="position:absolute;left:190pt;top:160pt;width:9pt;height:9pt;border:1px solid #000;">X</div>\n<div style="position:absolute;left:210pt;top:160pt;width:150pt;height:10pt;">Dự toán tạm cấp</div>\n<div style="position:absolute;left:370pt;top:160pt;width:9pt;height:9pt;border:1px solid #000;"></div>\n<div style="position:absolute;left:10pt;top:170pt;width:9pt;height:9pt;border:1px solid #000;"></div>\n<div style="position:absolute;left:30pt;top:170pt;width:150pt;height:10pt;">Chuyển khoản</div>\n<div style="position:absolute;left:190pt;top:170pt;width:9pt;height:9pt;border:1px solid #000;">X</div>\n<div style="position:absolute;left:210pt;top:170pt;width:150pt;height:10pt;">Tiền mặt</div>\n<div style="position:absolute;left:370pt;top:170pt;width:9pt;height:9pt;border:1px solid #000;"></div>\n<div class="jrcel cel_0_1" style="top:200pt;">Thanh toán tiền nước sạch T1</div>\n<div class="jrcel cel_1_1" style="top:200pt;">HD-123</div>\n<div class="jrcel cel_2_1" style="top:200pt;">01/02/2026</div>\n<div class="jrcel cel_3_1" style="top:200pt;">CT-456</div>\n<div class="jrcel cel_4_1" style="top:200pt;">02/02/2026</div>\n<div class="jrcel cel_5_1" style="top:200pt;">6000</div>\n<div class="jrcel cel_6_1" style="top:200pt;">061</div>\n<div class="jrcel cel_7_1" style="top:200pt;">13</div>\n<div class="jrcel cel_8_1" style="top:200pt;">5.000.000</div>\n<div class="jrcel cel_0_2" style="top:210pt;">Thanh toán điện lưới T1</div>\n<div class="jrcel cel_1_2" style="top:210pt;">HD-124</div>\n<div class="jrcel cel_2_2" style="top:210pt;">03/02/2026</div>\n<div class="jrcel cel_3_2" style="top:210pt;"></div>\n<div class="jrcel cel_4_2" style="top:210pt;"></div>\n<div class="jrcel cel_5_2" style="top:210pt;">6000</div>\n<div class="jrcel cel_6_2" style="top:210pt;">061</div>\n<div class="jrcel cel_7_2" style="top:210pt;">13</div>\n<div class="jrcel cel_8_2" style="top:210pt;">3.000.000</div>\n<div style="position:absolute;left:10pt;top:220pt;width:200pt;height:10pt;">Tổng cộng: 8.000.000</div>\n<div style="position:absolute;left:10pt;top:230pt;width:200pt;height:10pt;">Tổng số tiền thanh toán (ghi bằng chữ): Tám triệu đồng</div>\n<div style="position:absolute;left:10pt;top:240pt;width:200pt;height:10pt;">Đơn vị, cá nhân nhận tiền: CÔNG TY ABC</div>\n<div style="position:absolute;left:10pt;top:250pt;width:200pt;height:10pt;">Mã số thuế: 0101234567</div>\n<div style="position:absolute;left:10pt;top:260pt;width:200pt;height:10pt;">Tài khoản: 1100222333445</div>\n<div style="position:absolute;left:10pt;top:270pt;width:200pt;height:10pt;">Tại Kho bạc Nhà nước/ngân hàng: Sacombank - CN Cần Giờ</div>\n</body></html>'
_SAMPLE_UNC_HTML = '<!DOCTYPE html><html><body>\n<div>ỦY NHIỆM CHI</div>\n<div>Mẫu số: 18/2017/TT-BTC</div>\n<div>Ký hiệu: UC1</div>\n<div>Số: 260224_1104035_0128002</div>\n<div>Lập ngày: 24/02/2026</div>\n<div>Mã số hồ sơ: H26_1104035_0128002</div>\n<div>Đơn vị trả tiền: PHÒNG TÀI CHÍNH KẾ HOẠCH</div>\n<div>Địa chỉ: 10 Lê Lợi</div>\n<div>Tài khoản: 9523.4.1104035.0128</div>\n<div>Tại Kho bạc Nhà nước: KBNN QUẬN 1</div>\n<div>Nội dung thanh toán chung: Chi trả hợp đồng số 05/HĐ-X</div>\n<div>Hợp đồng/Quyết định số: 05/HĐ-X ngày 10 tháng 01 năm 2026, tổng số tiền: 12000000 ký với đơn vị/tổ chức/cá nhân: CÔNG TY XYZ</div>\n<div>Quy định về mức tạm ứng tại Hợp đồng/Quyết định: 20%</div>\n<div class="jrcel cel_0_1" style="top:200pt;">Thanh toán dịch vụ vệ sinh T2</div>\n<div class="jrcel cel_1_1" style="top:200pt;">HD-789</div>\n<div class="jrcel cel_2_1" style="top:200pt;">05/02/2026</div>\n<div class="jrcel cel_3_1" style="top:200pt;"></div>\n<div class="jrcel cel_4_1" style="top:200pt;"></div>\n<div class="jrcel cel_5_1" style="top:200pt;">13</div>\n<div class="jrcel cel_6_1" style="top:200pt;">2026</div>\n<div class="jrcel cel_7_1" style="top:200pt;">2.500.000</div>\n<div>Tổng cộng: 2.500.000</div>\n<div>Tổng số tiền (ghi bằng chữ): Hai triệu năm trăm nghìn đồng</div>\n<div>Đơn vị, cá nhân nhận tiền: CÔNG TY XYZ</div>\n<div>Mã số thuế: 0109999999</div>\n<div>Tài khoản: 1111222333444</div>\n<div>Tại Kho bạc Nhà nước/ngân hàng: Vietcombank - CN Quận 1</div>\n</body></html>'

def _selftest():
    import sys
    sys.stdout.reconfigure('utf-8', 'replace', **('encoding', 'errors'))
    grdt = parse_grdt(_SAMPLE_GRDT_HTML, **('html',))
# WARNING: Decompyle incomplete

if __name__ == '__main__':
    _selftest()
