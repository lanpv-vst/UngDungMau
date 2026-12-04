# Source Generated with Decompyle++
# File: edvc_kiem_tra.pyc (Python 3.9)

'''Bản Python độc lập của các nghiệp vụ kiểm tra trong eDVC C#.

Không phụ thuộc WinForms hay SQL Server. Ứng dụng gọi mô-đun này sau khi đọc
dữ liệu DB/API, biến mỗi chứng từ thành ``Document``, rồi hiển thị các
``ValidationIssue``, ``DuplicateHit`` và ``ContractSummary`` theo UI của mình.

Chạy thử:  python edvc_kiem_tra.py --demo
Tự kiểm thử: python edvc_kiem_tra.py --test
'''
from __future__ import annotations
import argparse
import re
import sys
import unittest
import unicodedata
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Iterable, Optional
REJECTED = 'TU_CHOI'
PaymentDetail = dataclass(True, **('frozen',))(<NODE:12>)
Document = dataclass(True, **('frozen',))(<NODE:12>)
ManualPayment = dataclass(True, **('frozen',))(<NODE:12>)
ValidationIssue = dataclass(True, **('frozen',))(<NODE:12>)
DuplicateHit = dataclass(True, **('frozen',))(<NODE:12>)
ContractSummary = dataclass(True, **('frozen',))(<NODE:12>)

def extract_ma_qhns(account = None):
    '''C# FraudCheckRepository.GetMaQHNS: segment thứ ba của tài khoản.'''
    parts = account.split('.') if account else []
    if len(parts) >= 3 and parts[2].strip():
        return parts[2].strip()


def normalize_invoice_number(value = None):
    if not value:
        pass
    value = ''.strip()
    if not value or value.lstrip('0'):
        return '0'
    return value.lstrip('0')


def parse_vnd(value = None):
    """Theo cách các màn hình HĐ C# xử lý: bỏ '.' và ',' rồi parse số tiền."""
    if value is None or value == '':
        return None
    if None(value, Decimal):
        return value
    :
        if value is None or value == '':
            return None
        if None(value, Decimal):
            return value
        
        return Decimal(str(value).strip().replace('.', '').replace(',', ''))
    return Decimal(str(value).strip().replace('.', '').replace(',', ''))


def document_from_parsed(data = None, profile_id = None, created_at = None):
    '''Dựng Document tạm từ kết quả parse, không ghi vào bảng GRDT/UNC.'''
    if not data.get('loai_chung_tu'):
        pass
    document_type = ''
    is_grdt = document_type == 'GRDT'
    details = []
    if not data.get('chi_tiet'):
        pass
    for item in []:
        if not item.get('hoa_don_so'):
            pass
        if not item.get('hoa_don_ngay'):
            pass
        if not item.get('noi_dung_thanh_toan'):
            pass
        if is_grdt:
            pass
        elif not item.get('ma_nguon_ns'):
            pass
        if is_grdt:
            pass
        elif not item.get('nien_do_ns'):
            pass
        if not item.get('chung_tu_so'):
            pass
        if not item.get('chung_tu_ngay'):
            pass
        ''(parse_vnd(item.get('tong_so_tien') if is_grdt else item.get('so_tien'))(item.get('ma_nguon_nsnn'), item.get('ma_nguon_ns'), '', '' if not is_grdt or item.get('ma_ndkt') else '', item.get('nam_khv'), item.get('nien_do_ns'), '', '' if not is_grdt or item.get('ma_chuong') else '', '', '', **('invoice_number', 'invoice_date', 'description', 'amount', 'budget_source', 'budget_item', 'fiscal_year', 'chapter', 'voucher_number', 'voucher_date')))
    if is_grdt:
        pass
    elif not data.get('so_uy_nhiem'):
        pass
    if not profile_id and data.get('ma_so_ho_so'):
        pass
    if is_grdt:
        pass
    elif not data.get('tai_khoan'):
        pass
    if not data.get('don_vi_nhan_tien'):
        pass
    if not data.get('ma_so_thue'):
        pass
    if not data.get('tong_cong'):
        pass
    if not created_at:
        pass
    if not data.get('hop_dong_quyet_dinh'):
        pass
    if not data.get('tong_so_tien_hop_dong'):
        pass
    if not data.get('ngay_hop_dong'):
        pass
    if not data.get('ky_voi_don_vi'):
        pass
    if not data.get('noi_dung_thanh_toan_chung'):
        pass
    if is_grdt:
        pass
    elif not data.get('tai_khoan_nhan'):
        pass
    if is_grdt:
        pass
    elif not data.get('tai_kbnn_nhan'):
        pass
    if not data.get('hoac_nguoi_nhan_tien_mat'):
        pass
    if not data.get('nns_ma_ndkt'):
        pass
    if not data.get('mau_so'):
        pass
    if not data.get('ky_hieu'):
        pass
    return ''('', '', '', datetime.now(), '', '', '', '', '' if not is_grdt or data.get('nam_ns') else '', tuple(details), bool(data.get('du_toan_tam_cap')) if is_grdt else False, bool(data.get('du_toan_chinh_thuc')) if is_grdt else False, bool(data.get('thuc_chi')) if is_grdt else False, bool(data.get('tam_ung')) if is_grdt else False, bool(data.get('chuyen_khoan')), bool(data.get('tien_mat')), '' if not is_grdt or data.get('ma_chuong') else '', '', data.get('tai_khoan_dich'), data.get('tai_khoan_nhan'), '', data.get('tai_kho_bac_dich'), data.get('tai_kbnn_nhan'), '', '', '', parse_vnd(data.get('so_tien_nop_thue')), parse_vnd(data.get('so_tien_tt_cho_dv')), '', '', **('number', 'document_type', 'profile_id', 'account', 'recipient', 'tax_id', 'total', 'created_at', 'contract_number', 'contract_total', 'contract_date', 'contract_counterparty', 'fiscal_year', 'details', 'temporary_budget', 'official_budget', 'actual_payment', 'advance_payment', 'bank_transfer', 'cash_payment', 'chapter', 'common_description', 'destination_account', 'destination_bank', 'cash_recipient', 'tax_budget_item', 'tax_amount', 'recipient_amount', 'form_code', 'form_symbol'))


def _same_recipient(left = None, right = None):
    '''Giữ đúng Dashboard: trùng MST HOẶC trùng tên đơn vị nhận tiền.'''
    if left.tax_id.strip():
        pass
    same_tax = bool(left.tax_id.strip() == right.tax_id.strip())
    if left.recipient.strip():
        pass
    same_name = bool(left.recipient.strip() == right.recipient.strip())
    if not same_tax:
        pass
    return same_name


def _period_start(today = None):
    return date(today.year - 1 if today.month == 1 else today.year, 1, 1)


class DocumentValidator:
    '''Kiểm tra nghiệp vụ chứng từ; riêng TAX_ID không còn cảnh báo.'''
    
    def validate(document = None, known_budget_items = None, today = staticmethod, known_chapters = (None, None, None)):
        if not today:
            pass
        today = date.today()
        issues = []
        account_parts = (lambda .0: [ part.strip() for part in .0 ])(document.account.split('.'))
        account_code = account_parts[0] if account_parts else ''
        budget_level = account_parts[1] if len(account_parts) >= 2 else ''
        if document.document_type == 'GRDT':
            if not document.account:
                issues.append(ValidationIssue('ACCOUNT_SOURCE', 'WARN', 'Không có TKTN'))
            sources = (lambda .0: pass# WARNING: Decompyle incomplete
)(document.details)
            for source in sorted(sources):
                if (account_code == '9523' or source not in frozenset({'13', '14'})) and account_code == '9527':
                    pass
                invalid = source == '13'
                reason = 'nguồn phải là 13 hoặc 14' if invalid or account_code == '9523' else 'không được đi với nguồn 13'
                if not source:
                    pass
                issues.append(ValidationIssue('ACCOUNT_SOURCE', 'ERROR', f'''Tài khoản {account_code} đi với mã nguồn {'(trống)'}: {reason}'''))
            if not document.account and any((lambda .0: for issue in .0:
if issue.code == 'ACCOUNT_SOURCE':
passissue.severity == 'ERROR')(issues)):
                issues.append(ValidationIssue('ACCOUNT_SOURCE', 'OK', f'''TKTN={account_code} hợp lệ'''))
            if budget_level == '3':
                issues.append(ValidationIssue('BUDGET_LEVEL_3', 'WARN', f'''Tài khoản {document.account} còn sử dụng cấp ngân sách 3'''))
            chapters = None - {
                ''}
            for chapter in sorted(chapters):
                expected_level = DocumentValidator._chapter_budget_level(chapter)
                if not expected_level and budget_level != expected_level or document.account:
                    pass
                if not budget_level:
                    pass
                issues.append(ValidationIssue('CHAPTER_BUDGET_LEVEL', 'WARN', f'''Mã chương {chapter} thuộc cấp {expected_level} nhưng tài khoản {'(trống)'} có cấp {'(trống)'}'''))
            if document.temporary_budget and account_code in frozenset({'9527', '9523'}):
                issues.append(ValidationIssue('TEMPORARY_BUDGET_ACCOUNT', 'ERROR', f'''Dự toán tạm cấp không được dùng tài khoản {account_code}, cần đối chiếu quyết định giao dự toán'''))
            elif document.temporary_budget:
                issues.append(ValidationIssue('TEMPORARY_BUDGET', 'WARN', 'Chứng từ dùng dự toán tạm cấp; cần đối chiếu quyết định giao dự toán'))
            issues.extend(DocumentValidator._validate_year(document.fiscal_year, today, 'Năm NS'))
            if known_budget_items is not None:
                items = (lambda .0: pass# WARNING: Decompyle incomplete
)(document.details)
                if document.tax_budget_item:
                    items.add(document.tax_budget_item)
                for item in sorted(items):
                    if item not in known_budget_items:
                        issues.append(ValidationIssue('BUDGET_ITEM', 'ERROR', f'''{item}: không có trong MLNS'''))
                        continue
                    elif document.document_type == 'UNC':
                        pass
                    else:
                        issues.append(ValidationIssue('DOCUMENT_TYPE', 'WARN', f'''Không rõ loại chứng từ: {document.document_type}'''))
        issues.extend(DocumentValidator._validate_flags_and_content(document))
        issues.extend(DocumentValidator._validate_amounts(document))
        issues.extend(DocumentValidator._validate_recipient(document))
        if known_chapters is not None:
            chapters = None - {
                ''}
            for chapter in sorted(chapters):
                if chapter not in known_chapters:
                    issues.append(ValidationIssue('CHAPTER', 'ERROR', f'''Mã chương {chapter}: không có trong danh mục'''))
                    continue
                    if document.chapter:
                        different = None((lambda .0 = None: pass# WARNING: Decompyle incomplete
)(document.details))
                        forms = (lambda .0: pass# WARNING: Decompyle incomplete
)((document.form_code, document.form_symbol))
                        if not '05a/tt' in forms:
                            pass
                        allows_split_chapter = any((lambda .0: for value in .0:
re.fullmatch('c2-02b(?:/(?:ns|kb))?', value))(forms))
                        if not different and allows_split_chapter:
                            issues.append(ValidationIssue('CHAPTER_MISMATCH', 'WARN', f'''Mã chương master {document.chapter} khác chi tiết: {', '.join(different)}'''))
        return issues

    validate = None(validate)
    
    def _chapter_budget_level(chapter = None):
        
        try:
            value = int(chapter.strip())
        finally:
            pass
        except (AttributeError, ValueError):
            return ''
        if value <= value or value <= 399:
            pass
        else:
            1

        return '1'
        if value <= value or value <= 599:
            pass
        else:
            400
        return '2'
        if value <= value or value <= 989:
            pass
        else:
            800
        return '4'
        return ''

    _chapter_budget_level = None(_chapter_budget_level)
    
    def _validate_flags_and_content(document = None):
        issues = []
    # WARNING: Decompyle incomplete

    _validate_flags_and_content = None(_validate_flags_and_content)
    
    def _validate_amounts(document = None):
        issues = []
        total = parse_vnd(document.total)
        detail_amounts = (lambda .0: [ detail.amount for detail in .0 ])(document.details)
        if total is not None and detail_amounts and all((lambda .0: for value in .0:
value is not None)(detail_amounts)):
            detail_total = sum((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(detail_amounts), Decimal(0))
            if detail_total != total:
                issues.append(ValidationIssue('DETAIL_TOTAL', 'ERROR', f'''Tổng chứng từ {total:,.0f} khác tổng chi tiết {detail_total:,.0f}'''))
        nns_amounts = (document.tax_amount, document.recipient_amount)
        if total is not None and any((lambda .0: for value in .0:
value is not None)(nns_amounts)):
            nns_total = sum((lambda .0: for value in .0:
if not value:
passDecimal(0))(nns_amounts), Decimal(0))
            if nns_total != total:
                issues.append(ValidationIssue('NNS_TOTAL', 'ERROR', f'''Tiền nộp thuế + trả đơn vị ({nns_total:,.0f}) khác tổng chứng từ ({total:,.0f})'''))
        return issues

    _validate_amounts = None(_validate_amounts)
    
    def _validate_recipient(document = None):
        issues = []
        form_code = document.form_code.strip().casefold().replace(' ', '')
        if not form_code in frozenset({'18', '14'}) and document.recipient_amount is None:
            pass
        tax_only_form = document.recipient_amount <= 0
        if not document.bank_transfer and document.destination_account and tax_only_form:
            issues.append(ValidationIssue('DESTINATION_ACCOUNT', 'WARN', 'Chuyển khoản nhưng không có tài khoản nhận'))
        if not document.bank_transfer and document.destination_account and document.destination_bank:
            issues.append(ValidationIssue('DESTINATION_BANK', 'WARN', 'Có tài khoản nhận nhưng thiếu mã ngân hàng/KBNN nhận'))
        if not document.cash_payment and document.cash_recipient:
            issues.append(ValidationIssue('CASH_RECIPIENT', 'WARN', 'Tiền mặt nhưng không có người nhận tiền'))
        if document.tax_amount is not None and document.tax_amount > 0:
            if not document.tax_budget_item:
                issues.append(ValidationIssue('NNS_BUDGET_ITEM', 'WARN', 'Có tiền nộp thuế nhưng thiếu mã NDKT nộp NSNN'))
            if not document.tax_id:
                issues.append(ValidationIssue('NNS_TAX_ID', 'WARN', 'Có tiền nộp thuế nhưng thiếu mã số thuế'))
        return issues

    _validate_recipient = None(_validate_recipient)
    
    def _validate_year(value = None, today = None, label = staticmethod):
pass  # DECOMPILE FAILED: _validate_year

    _validate_year = None(_validate_year)


class DuplicateDetector:
    """Bản in-memory của FraudCheckRepository và batch chi trùng.

    Cố ý không nuốt lỗi như C#; dữ liệu sai nên được phát hiện ở nơi gọi thay vì
    biến thành kết luận 'không trùng'.
    """
    '''DuplicateDetector'''
    
    def check_document(self = None, current = None, documents = None, today = (None,)):
pass  # DECOMPILE FAILED: check_document

    
    def _compare(current = None, other = None):
pass  # DECOMPILE FAILED: _compare

    _compare = None(_compare)
    
    def batch_scan(self = None, documents = None, from_date = None, to_date = (None, None)):
pass  # DECOMPILE FAILED: batch_scan

    
    def _batch_date_in_range(doc = None, from_date = None, to_date = staticmethod):
        
        try:
            parsed = datetime.strptime(doc.number.split('_', 1)[0], '%y%m%d').date()
        finally:
            pass
        except ValueError:
            return True
        if not (from_date is None or parsed >= from_date) and to_date is None:
            pass

        return parsed <= to_date

    _batch_date_in_range = None(_batch_date_in_range)


class ContractTracker:
    '''Bản nghiệp vụ của EmbeddedHopDongPanel.LoadLichSu và CheckLuyKe.'''
    _RETRY_TRANSFER = re.compile('\\b(?:chuyen\\s+lai|(?:chuyen|thanh\\s+toan)\\s+lan\\s*(?:[2-9]|\\d{2,})\\b|rut\\s+lan\\s*(?:[2-9]|\\d{2,})\\s+do\\s+sai\\s+thong\\s+tin\\s+cccd\\b|sai\\s+ten\\s+don\\s+vi\\s+huong\\b|sai\\s+tai\\s+khoan\\b)', re.I)
    
    def _document_order(document = None):
        '''Ngày trên số chứng từ đáng tin hơn NgayTao (thời điểm đồng bộ DB).'''
        
        try:
            voucher_date = datetime.strptime(document.number.split('_', 1)[0], '%y%m%d')
        finally:
            pass
        except ValueError:
            if not document.created_at:
                pass
            voucher_date = datetime.max
        return (voucher_date, document.number)


    _document_order = None(_document_order)
    
    def _is_retry_transfer(cls = None, document = None):
        pass
    # WARNING: Decompyle incomplete

    _is_retry_transfer = None(_is_retry_transfer)
    
    def summarize(cls = None, contract_number = None, contract_total = classmethod, documents = ((),), manual_payments = {
        'contract_number': 'str',
        'contract_total': 'str | Decimal | None',
        'documents': 'Iterable[Document]',
        'manual_payments': 'Iterable[ManualPayment]',
        'return': 'ContractSummary' }):
        payments = []
        total = Decimal(0)
        contract_documents = None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(documents), cls._document_order, **('key',))
        counted_document = False
        for document in contract_documents:
            amount = parse_vnd(document.total)
            if amount is None:
                continue
            if cls._is_retry_transfer(document):
                continue
            total += amount
            payments.append(document)
            counted_document = True
        for payment in manual_payments:
            if payment.contract_number == contract_number:
                amount = parse_vnd(payment.amount)
                if amount is not None:
                    total += amount
                    payments.append(payment)
                    continue
                    value = parse_vnd(contract_total)
                    if not contract_number:
                        (state, remaining) = ('NO_CONTRACT', None)
                    elif value or value <= 0:
                        (state, remaining) = ('NO_VALUE', None)
                    elif total > value:
                        state = 'EXCEEDED'
                        remaining = value - total
                    elif total < value and total > value * Decimal('0.9'):
                        state = 'WARNING_90'
                        remaining = value - total
                    else:
                        state = 'OK'
                        remaining = value - total
        return ContractSummary(contract_number, value, total, remaining, state, tuple(payments))

    summarize = None(summarize)


def _demo_documents():
    stamp = datetime(2026, 8, 1)
    return [
        Document('260801_1035430_001', 'GRDT', 'HS-01', '9523.4.1035430.0128', 'Công ty A', '0101234567', '600,000', stamp, 'HD-01', '1,000,000', '2026', (PaymentDetail('00223', '01/08/2026', 'Thanh toán thiết bị văn phòng', Decimal('600000'), '13', '6000'),), **('contract_number', 'contract_total', 'fiscal_year', 'details')),
        Document('260802_1035430_002', 'UNC', 'HS-02', '9523.4.1035430.0128', 'Công ty A', '0101234567', '600,000', stamp, 'HD-01', (PaymentDetail('223', '01/08/2026', 'Thanh toán thiết bị văn phòng', Decimal('600000'), '2026', **('fiscal_year',)),), **('contract_number', 'details')),
        Document('260803_1035430_003', 'GRDT', 'HS-03', '9527.4.1035430.0128', 'Công ty B', '', '100,000', stamp, '2025', (PaymentDetail('Khoản chi không hợp lệ', Decimal('100000'), '13', **('description', 'amount', 'budget_source')),), **('fiscal_year', 'details'))]


class _BusinessTests(unittest.TestCase):
    
    def test_duplicate_and_contract(self = None):
        docs = _demo_documents()
        hits = DuplicateDetector().check_document(docs[0], docs, date(2026, 8, 8))
        self.assertEqual((lambda .0: pass# WARNING: Decompyle incomplete
)(hits), {
            'invoice',
            'description'})
        summary = ContractTracker.summarize('HD-01', '1,000,000', docs)
        self.assertEqual(summary.state, 'EXCEEDED')
        self.assertEqual(summary.cumulative_paid, Decimal('1200000'))

    
    def test_validation(self = None):
        issues = DocumentValidator.validate(_demo_documents()[2], {
            '6000'}, date(2026, 8, 8))
        self.assertEqual((lambda .0: pass# WARNING: Decompyle incomplete
)(issues), {
            'ERROR',
            'WARN'})



def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure('utf-8', 'replace', **('encoding', 'errors'))
    parser = argparse.ArgumentParser('Kiểm tra chứng từ và lũy kế hợp đồng eDVC', **('description',))
    parser.add_argument('--demo', 'store_true', 'chạy dữ liệu minh họa', **('action', 'help'))
    parser.add_argument('--test', 'store_true', 'chạy unit test', **('action', 'help'))
    args = parser.parse_args()
    if args.test:
        unittest.main([
            'edvc_kiem_tra.py'], **('argv',))
    elif args.demo:
        docs = _demo_documents()
        for hit in DuplicateDetector().check_document(docs[0], docs, date(2026, 8, 8)):
            print(f'''[TRÙNG {hit.criterion}] {hit.document_type} {hit.document_number}: {hit.detail}''')
        for issue in DocumentValidator.validate(docs[2], {
            '6000'}, date(2026, 8, 8)):
            print(f'''[{issue.severity}] {issue.message}''')
        result = ContractTracker.summarize('HD-01', '1,000,000', docs)
        print(f'''[HĐ {result.state}] lũy kế={result.cumulative_paid:,.0f}, còn lại={result.remaining:,.0f}''')
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
