# Source Generated with Decompyle++
# File: edvc_gui.pyc (Python 3.9)

'''iDVC - GUI Tkinter: đăng nhập trực tiếp bằng RQ, chọn từ/đến ngày và ghi SQL.

Cách dùng:
  python edvc_gui.py
  1. Nhập tài khoản/mật khẩu và bấm [Đăng nhập].
  2. Nhập Từ ngày / Đến ngày (dd/mm/yyyy) — lọc theo "Ngày KBNN hoàn thành".
  3. Bấm [Bắt đầu đồng bộ] → requests gọi thẳng các API ADF:
     tìm kiếm → mở chi tiết từng hồ sơ → nút In từng chứng từ → lấy HTML
     iframe → parse → ghi DB.

Dữ liệu ghi vào DB (giống C#): HoSo, GiayRutDuToan(+ChiTiet), UyNhiemChi(+ChiTiet),
danh mục QHNS / Hợp đồng / Mã NH. Chỉ dùng HTML, không cần PDF.
'''
from __future__ import annotations
import os
import queue
import sys
import threading
import time
import tkinter as tk
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, simpledialog, ttk
from edvc_db import EDVCDb
from edvc_requests import DvcRequestsClient
from edvc_kiem_tra import ContractTracker, DocumentValidator, DuplicateDetector, parse_vnd

try:
    from tksheet import Sheet
finally:
    pass
except ImportError:
    Sheet = None
SOURCE_BASE_URLS = {
    'dvc.vst.gov.vn': 'https://dvc.vst.gov.vn',
    'tracuudvc.vst.gov.vn': 'https://tracuudvc.vst.gov.vn' }
DEFAULT_SOURCE = 'dvc.vst.gov.vn'
DEFAULT_URL = SOURCE_BASE_URLS[DEFAULT_SOURCE] + '/backend/faces/Home'

APP_DIR = Path(sys.executable).resolve().parent if getattr(sys, 'frozen', False) else Path(__file__).resolve().parent
RESOURCE_DIR = Path(getattr(sys, '_MEIPASS', APP_DIR))
ICON_PATH = RESOURCE_DIR / 'driver' / 'Logo.ico'
if not ICON_PATH.exists():
    ICON_PATH = APP_DIR / 'driver' / 'Logo.ico'
DEFAULT_DB = str(APP_DIR / 'edvc_local.db')
DATE_FMT = '%d/%m/%Y'
WINDOW_TITLE = 'iDVC - Đồng bộ chứng từ (RQ + SQL)'
_INSTANCE_MUTEX = None

def _activate_existing_window(wait_seconds = None):
    if os.name != 'nt':
        return False
    import ctypes
    deadline = time.monotonic() + wait_seconds
    hwnd = ctypes.windll.user32.FindWindowW(None, WINDOW_TITLE)
    if hwnd:
        ctypes.windll.user32.ShowWindow(hwnd, 9)
        ctypes.windll.user32.SetForegroundWindow(hwnd)
        return True
    if None.monotonic() >= deadline:
        return False
    None.sleep(0.1)
    continue


def _clear_topmost(window = None):
    
    try:
        if window.winfo_exists():
            window.attributes('-topmost', False)
    finally:
        pass
    except tk.TclError:
        pass
    return None



def export_rows_to_excel(path = None, sheet_name = None, columns = None, rows = {
    'path': 'str',
    'sheet_name': 'str',
    'columns': 'list[str]',
    'rows': 'list[dict]',
    'return': 'None' }):
pass  # DECOMPILE FAILED: export_rows_to_excel


class EDVCApp(tk.Tk):
    '''Giao diện chính: đăng nhập → nhập khoảng ngày → đồng bộ.'''
    '''EDVCApp'''
    
    def __init__(self = None):
        super().__init__()
        self.title(WINDOW_TITLE)
        
        try:
            self.iconbitmap(str(ICON_PATH))
        finally:
            pass
        except (OSError, tk.TclError):
            pass
        (width, height) = (860, 600)
        x = max(0, (self.winfo_screenwidth() - width) // 2)
        y = max(0, (self.winfo_screenheight() - height) // 2)
        self.minsize(700, 480)
        self.after_idle(self._activate)
        self.log_queue = queue.Queue()
        self.client = None
        self.clients = []
        self.db = None
        self.db_viewer = None
        self.session_ready = False
        self.intake_username = ''
        self.intake_password = ''
        self.source_var = tk.StringVar(DEFAULT_SOURCE, **('value',))
        self.url_var = tk.StringVar(DEFAULT_URL, **('value',))
        self.db_var = tk.StringVar(DEFAULT_DB, **('value',))
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.from_var = tk.StringVar('01/01/2026', **('value',))
        self.to_var = tk.StringVar(date.today().strftime(DATE_FMT), **('value',))
        self.force_var = tk.BooleanVar(False, **('value',))
        self.worker_var = tk.IntVar(2, **('value',))
        self._build()
        self._load_saved_credentials()
        self.after(200, self._drain_log)
        return None


    
    def _build(self = None):
        frame = ttk.Frame(self, 10, **('padding',))
        frame.pack('both', True, **('fill', 'expand'))
        ttk.Label(frame, 'Nguồn đồng bộ:', **('text',)).grid(0, 0, 'w', 4, 3, **('row', 'column', 'sticky', 'padx', 'pady'))
        self.source_combo = ttk.Combobox(frame, self.source_var, list(SOURCE_BASE_URLS), 'readonly', 35, **('textvariable', 'values', 'state', 'width'))
        self.source_combo.grid(0, 1, 3, 'w', 4, **('row', 'column', 'columnspan', 'sticky', 'padx'))
        self.source_combo.bind('<<ComboboxSelected>>', self._on_source_changed)
        ttk.Label(frame, 'Tài khoản:', **('text',)).grid(1, 0, 'w', 4, 3, **('row', 'column', 'sticky', 'padx', 'pady'))
        ttk.Entry(frame, self.username_var, 28, **('textvariable', 'width')).grid(1, 1, 'ew', 4, **('row', 'column', 'sticky', 'padx'))
        ttk.Label(frame, 'Mật khẩu:', **('text',)).grid(1, 2, 'w', 4, 3, **('row', 'column', 'sticky', 'padx', 'pady'))
        ttk.Entry(frame, self.password_var, '*', 22, **('textvariable', 'show', 'width')).grid(1, 3, 'ew', 4, **('row', 'column', 'sticky', 'padx'))
        ttk.Label(frame, 'File DB (SQL):', **('text',)).grid(2, 0, 'w', 4, 3, **('row', 'column', 'sticky', 'padx', 'pady'))
        ttk.Entry(frame, self.db_var, 55, **('textvariable', 'width')).grid(2, 1, 'ew', 4, **('row', 'column', 'sticky', 'padx'))
        ttk.Button(frame, 'Chọn...', self._browse_db, **('text', 'command')).grid(2, 2, 2, **('row', 'column', 'padx'))
        ttk.Button(frame, 'Lưu TK DVC', self._save_credentials_from_form, **('text', 'command')).grid(2, 3, 2, **('row', 'column', 'padx'))
        ttk.Label(frame, 'Từ ngày:', **('text',)).grid(3, 0, 'w', 4, 3, **('row', 'column', 'sticky', 'padx', 'pady'))
        ttk.Entry(frame, self.from_var, 14, **('textvariable', 'width')).grid(3, 1, 'w', 4, **('row', 'column', 'sticky', 'padx'))
        ttk.Label(frame, 'Đến ngày:', **('text',)).grid(3, 2, 'w', 4, 3, **('row', 'column', 'sticky', 'padx', 'pady'))
        ttk.Entry(frame, self.to_var, 14, **('textvariable', 'width')).grid(3, 3, 'w', 4, **('row', 'column', 'sticky', 'padx'))
        ttk.Label(frame, '(dd/mm/yyyy)', **('text',)).grid(4, 1, 3, 'w', 4, **('row', 'column', 'columnspan', 'sticky', 'padx'))
        opts = ttk.Frame(frame)
        opts.grid(5, 0, 4, 'w', 4, 4, **('row', 'column', 'columnspan', 'sticky', 'padx', 'pady'))
        ttk.Checkbutton(opts, 'Force resync (tải lại cả hồ sơ đã có)', self.force_var, **('text', 'variable')).pack('left', 6, **('side', 'padx'))
        ttk.Label(opts, 'Số luồng:', **('text',)).pack('left', (18, 3), **('side', 'padx'))
        ttk.Spinbox(opts, 1, 5, self.worker_var, 4, 'readonly', **('from_', 'to', 'textvariable', 'width', 'state')).pack('left', **('side',))
        btns = ttk.Frame(frame)
        btns.grid(6, 0, 4, 'w', 4, 6, **('row', 'column', 'columnspan', 'sticky', 'padx', 'pady'))
        self.btn_login = ttk.Button(btns, '1) Đăng nhập', self._on_login, **('text', 'command'))
        self.btn_login.pack('left', 6, **('side', 'padx'))
        self.btn_sync = ttk.Button(btns, '2) Bắt đầu đồng bộ', self._on_sync, 'disabled', **('text', 'command', 'state'))
        self.btn_sync.pack('left', 6, **('side', 'padx'))
        self.btn_stop = ttk.Button(btns, 'Dừng', self._on_stop, 'disabled', **('text', 'command', 'state'))
        self.btn_stop.pack('left', 6, **('side', 'padx'))
        ttk.Button(btns, 'Xem dữ liệu DB', self._on_view_db, **('text', 'command')).pack('left', 6, **('side', 'padx'))
        self.btn_intake = ttk.Button(btns, 'Check HS chờ/đã tiếp nhận', self._on_check_intake, 'disabled', **('text', 'command', 'state'))
        self.btn_intake.pack('left', 6, **('side', 'padx'))
        ttk.Label(frame, 'Nhật ký:', **('text',)).grid(7, 0, 2, 'w', 4, **('row', 'column', 'columnspan', 'sticky', 'padx'))
        tk.Label(frame, 'Nguyễn Hữu Hải - Nguyễn Lê Trung Phương', 'darkblue', ('Arial', 9, 'bold'), **('text', 'fg', 'font')).grid(7, 2, 2, 'e', 4, **('row', 'column', 'columnspan', 'sticky', 'padx'))
        self.log_text = scrolledtext.ScrolledText(frame, 22, ('Consolas', 9), 'disabled', 'char', **('height', 'font', 'state', 'wrap'))
        self.log_text.grid(8, 0, 4, 'nsew', 4, 4, **('row', 'column', 'columnspan', 'sticky', 'padx', 'pady'))
        frame.columnconfigure(1, 1, **('weight',))
        frame.rowconfigure(8, 1, **('weight',))

    
    def log(self = None, msg = None):
        self.log_queue.put(str(msg))

    
    def _drain_log(self = None):
        
        try:
            msg = self.log_queue.get_nowait()
            self.log_text.configure('normal', **('state',))
            self.log_text.insert('end', msg + '\n')
            self.log_text.see('end')
            self.log_text.configure('disabled', **('state',))
        finally:
            pass
        except queue.Empty:
            pass
        return None


    
    def _browse_db(self = None):
        path = filedialog.asksaveasfilename('.db', 'edvc_local.db', [
            ('SQLite', '*.db'),
            ('All files', '*.*')], **('defaultextension', 'initialfile', 'filetypes'))
        if path:
            self.db_var.set(path)
            self._load_saved_credentials()

    
    def _load_saved_credentials(self = None):
        database = None
        
        try:
            
            try:
                database = EDVCDb(DEFAULT_DB)
                (username, password) = database.get_login_credentials(self.source_var.get())
                self.username_var.set(username)
                self.password_var.set(password)
                self.intake_username = username
                self.intake_password = password
            finally:
                pass
            except Exception:
                exc = None
                
                try:
                    self.log(f'''[!] Không đọc được tài khoản DVC đã lưu: {exc}''')
                finally:
                    exc = None
                    del exc
                exc = None
                del exc
                if database is not None:
                    database.close()
                elif database is not None:
                    database.close()


            return None


    
    def _save_credentials_from_form(self = None):
        username = self.username_var.get().strip()
        password = self.password_var.get()
        database = None
        
        try:
            
            try:
                database = EDVCDb(DEFAULT_DB)
                database.save_login_credentials(username, password, self.source_var.get())
                self.intake_username = username
                self.intake_password = password
                self.log(f'''[✓] Đã lưu tài khoản {self.source_var.get()} vào DB.''')
            finally:
                pass
            except Exception:
                exc = None
                
                try:
                    self.log(f'''[!] Không lưu được tài khoản DVC: {exc}''')
                finally:
                    exc = None
                    del exc
                exc = None
                del exc
                if database is not None:
                    database.close()
                elif database is not None:
                    database.close()


            return None


    
    def _set_busy(self = None, busy = None):
        state = 'disabled' if busy else 'normal'
        self.btn_login.configure(state, **('state',))
        self.btn_sync.configure('disabled' if not busy or self.session_ready else 'normal', **('state',))
        self.btn_intake.configure('disabled' if busy else 'normal', **('state',))
        self.btn_stop.configure('normal' if busy else 'disabled', **('state',))
        self.source_combo.configure('disabled' if busy else 'readonly', **('state',))

    
    def _selected_base_url(self = None):
        return SOURCE_BASE_URLS[self.source_var.get()]

    
    def _on_source_changed(self = None, _event = None):
        base_url = self._selected_base_url()
        self.url_var.set(base_url + '/backend/faces/Home')
        for client in self.clients:
            client.s.close()
        self.clients = []
        self.client = None
        self.session_ready = False
        self._load_saved_credentials()
        self._set_busy(False)
        self.log(f'''[*] Đã chọn nguồn {self.source_var.get()}; cần đăng nhập lại.''')

    
    def _on_login(self = None):
        username = self.username_var.get().strip()
        password = self.password_var.get()
        worker_count = max(1, min(5, self.worker_var.get()))
        db_path = self.db_var.get()
        base_url = self._selected_base_url()
        if not username or password:
            self.log('[!] Nhập đầy đủ tài khoản và mật khẩu.')
            return None
        self.intake_username = None
        self.intake_password = password
        self.session_ready = False
        self._set_busy(True)
        self.log(f'''[*] Đăng nhập {self.source_var.get()} bằng RQ...''')
        threading.Thread(self._login_worker, (username, password, worker_count, db_path, base_url), True, **('target', 'args', 'daemon')).start()

    
    def _login_worker(self, username, password = None, worker_count = None, db_path = None, base_url = {
        'username': 'str',
        'password': 'str',
        'worker_count': 'int',
        'db_path': 'str',
        'base_url': 'str',
        'return': 'None' }):
        '''Đăng nhập ADF bằng requests và lưu cookie phiên để đồng bộ.'''
        
        try:
            
            try:
                if self.db is not None:
                    self.db.close()
                self.db = EDVCDb(db_path)
                clients = []
                for index in range(worker_count):
                    prefix = f'''[W{index + 1}] ''' if worker_count > 1 else ''
                    client = None(None, (lambda msg = None, p = None: self.log(p + str(msg))), base_url, **('log_fn', 'base_url'))
                    if not client.login(username, password):
                        self.session_ready = False
                else:
                    password = ''
                    return None
                None.append(client)
                continue
                self.clients = clients
                self.client = clients[0]
                credential_db = EDVCDb(DEFAULT_DB)
                
                try:
                    None(None, None, None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(SOURCE_BASE_URLS.items()), DEFAULT_SOURCE))
                finally:
                    credential_db.close()
                self.session_ready = True
                self.log('[✓] Đăng nhập thành công.')
                self.log('[✓] Sẵn sàng! Nhập Từ/Đến ngày rồi bấm [Bắt đầu đồng bộ].')
                except Exception:
                    e = None
                    
                    try:
                        self.session_ready = False
                        self.log(f'''[!] Lỗi: {str(e).splitlines()[0]}''')
                    finally:
                        e = None
                        del e
                    e = None
                    del e
                    password = ''
                    password = ''
                    None(None, (lambda : self._set_busy(False)))
                    return None





    
    def _on_sync(self = None):
        
        try:
            from_dt = datetime.strptime(self.from_var.get().strip(), DATE_FMT)
            to_dt = datetime.strptime(self.to_var.get().strip(), DATE_FMT)
        finally:
            pass
        except ValueError:
            self.log('[!] Ngày sai định dạng, cần dd/mm/yyyy.')
            return None
        if from_dt > to_dt:
            self.log("[!] 'Từ ngày' phải <= 'Đến ngày'.")
            return None
        if not None.session_ready and self.client is None or self.client.has_session():
            self.log('[!] Chưa có phiên hợp lệ. Bấm [Đăng nhập] trước.')
            return None
        if None.client.base_url != self._selected_base_url():
            self.log('[!] Nguồn đồng bộ đã thay đổi. Bấm [Đăng nhập] lại.')
            return None
        if None.db is None or self.db.path != self.db_var.get():
            if self.db is not None:
                self.db.close()
            self.db = EDVCDb(self.db_var.get())
            self.client.db = self.db
            for client in self.clients:
                client.db = self.db

        for client in self.clients:
            client._stop = False
        self._set_busy(True)
        self.log(f'''[*] Bắt đầu đồng bộ từ {self.source_var.get()} {from_dt:%d/%m/%Y} -> {to_dt:%d/%m/%Y} (force={self.force_var.get()}) - chế độ RQ thuần''')
        force = self.force_var.get()
        threading.Thread(self._sync_worker, (from_dt, to_dt, force), True, **('target', 'args', 'daemon')).start()

    
    def _sync_worker(self = None, from_dt = None, to_dt = None, force = {
        'from_dt': 'datetime',
        'to_dt': 'datetime',
        'force': 'bool',
        'return': 'None' }):
        
        try:
            
            try:
                (total, pages) = self.client.count_pages(from_dt, to_dt)
                if not pages:
                    self.log('[!] Không tìm thấy trang dữ liệu để đồng bộ.')
            finally:
                None(None, (lambda : self._set_busy(False)))
                return None
                worker_count = min(len(self.clients), pages)
                ranges = []
                (base, extra) = divmod(pages, worker_count)
                start = 1
                for index in range(worker_count):
                    size = base + 1 if index < extra else 0
                    ranges.append((start, start + size - 1))
                    start += size
                self.log(f'''[*] {total} hồ sơ / {pages} trang; chia {worker_count} luồng: {ranges}''')
                stats = {
                    'processed': 0,
                    'skipped': 0,
                    'errors': 0 }
                with (lambda .0 = None: pass# WARNING: Decompyle incomplete
)(enumerate(ranges)) as futures:
                    executor = ThreadPoolExecutor(worker_count, **('max_workers',))
                    for future in as_completed(futures):
                        (i, lo, hi) = futures[future]
                        
                        try:
                            result = future.result()
                            for key in stats:
                                stats[key] += result.get(key, 0)
                            self.log(f'''[W{i + 1}] Hoàn thành trang {lo}-{hi}: {result}''')
                        finally:
                            pass
                        except Exception:
                            e = None
                            
                            try:
                                stats['errors'] += 1
                                self.log(f'''[W{i + 1}] Lỗi phạm vi trang {lo}-{hi}: {e}''')
                            finally:
                                e = None
                                del e
                            e = None
                            del e
                            continue
                            with None:
                                if not None:
                                    pass


                self.log(f'''=== XONG: {stats['processed']} mới | {stats['skipped']} bỏ qua | {stats['errors']} lỗi ===''')
                if self.db:
                    self.log(f'''[DB] {self.db.stats()}''')
            except Exception:
                e = None
                
                try:
                    self.log(f'''[!] Lỗi đồng bộ: {str(e).splitlines()[0]}''')
                finally:
                    e = None
                    del e
                e = None
                del e
                None(None, (lambda : self._set_busy(False)))
                return None




    
    def _on_stop(self = None):
        if self.client is not None:
            if not self.clients:
                pass
            for client in [
                self.client]:
                client._stop = True
        self.log('[*] Đã yêu cầu dừng (sẽ dừng sau hồ sơ hiện tại).')

    
    def _on_view_db(self = None):
        '''Mở cửa sổ xem dữ liệu đã lưu trong SQLite.'''
        if self.db_viewer is not None:
            
            try:
                if self.db_viewer.winfo_exists():
                    self.db_viewer._activate()
            finally:
                return None
            except tk.TclError:
                pass
            if self.db is None:
                self.log(f'''[*] Mở xem dữ liệu: {self.db_var.get()}''')

        self.db_viewer = DBViewerWindow(self, self.db_var.get(), self.log)

    
    def _activate(self = None):
        self.deiconify()
        self.lift()
        self.attributes('-topmost', True)
        self.focus_force()
        None(None, (lambda : _clear_topmost(self)))

    
    def _on_check_intake(self = None):
        if not self.intake_username:
            pass
        username = self.username_var.get().strip()
        if not self.intake_password:
            pass
        password = self.password_var.get()
        if not username or password:
            self.log('[!] Nhập tài khoản/mật khẩu rồi bấm [Đăng nhập] trước khi Check HS.')
            return None
        base_url = None._selected_base_url()
        self._set_busy(True)
        self.log('[*] Bắt đầu Check HS chờ/đã tiếp nhận (phiên độc lập)...')
        
        def worker():
            
            try:
                
                try:
                    IntakeChecker = IntakeChecker
                    import edvc_intake
                    checker = IntakeChecker(self.db, self.log, base_url, **('base_url',))
                    result = checker.run(username, password)
                    self.log(f'''[✓] Check HS tiếp nhận hoàn tất: {result}''')
                finally:
                    pass
                except Exception:
                    exc = None
                    
                    try:
                        self.log(f'''[!] Lỗi Check HS tiếp nhận: {str(exc).splitlines()[0]}''')
                    finally:
                        exc = None
                        del exc
                    exc = None
                    del exc
                    None(None, (lambda : self._set_busy(False)))
                    return None




        threading.Thread(worker, True, **('target', 'daemon')).start()

    
    def _on_close(self = None):
        if self.db_viewer is not None:
            
            try:
                if self.db_viewer.winfo_exists():
                    self.db_viewer._close()
            finally:
                pass
            except tk.TclError:
                pass
            
            try:
                if self.client is not None:
                    if not self.clients:
                        pass
                    for client in [
                        self.client]:
                        client._stop = True
            finally:
                pass
            except Exception:
                pass
            
            try:
                if self.db is not None:
                    self.db.close()
            finally:
                pass
            except Exception:
                pass
            return None




    __classcell__ = None


class DBViewerWindow(tk.Toplevel):
    '''Cửa sổ xem dữ liệu đã lưu trong SQLite (dùng tksheet).

    Chọn bảng ở dropdown → xem danh sách; chọn 1 chứng từ (GRDT/UNC) → xem
    bảng chi tiết bên dưới. Số tiền hiển thị phân cách hàng nghìn.
    '''
    TABLES = {
        'HoSo': ('SELECT * FROM ho_so ORDER BY NgayGui DESC, NgayXuLy DESC', [
            'MaHoSo',
            'NgayGui',
            'NgayXuLy',
            'TrangThai',
            'NguoiXuLy'], 'MaHoSo', None),
        'Giấy rút dự toán': ('SELECT * FROM giay_rut_du_toan ORDER BY Id DESC', None, 'Id', 'giay_rut_du_toan_chi_tiet'),
        'Ủy nhiệm chi': ('SELECT * FROM uy_nhiem_chi ORDER BY Id DESC', None, 'Id', 'uy_nhiem_chi_chi_tiet'),
        'Cảnh báo': ("SELECT * FROM canh_bao_chung_tu ORDER BY CASE MucDo WHEN 'ERROR' THEN 0 ELSE 1 END, NgayKiemTra DESC", [
            'MucDo',
            'NhomCanhBao',
            'LoaiChungTu',
            'SoChungTu',
            'MaHoSo',
            'MaCanhBao',
            'NoiDung',
            'ChungTuLienQuan',
            'NgayKiemTra'], 'Id', None),
        'Cảnh báo tiếp nhận HS': ("SELECT * FROM canh_bao_tiep_nhan_ho_so ORDER BY CASE MucDo WHEN 'ERROR' THEN 0 ELSE 1 END, NgayKiemTra DESC", [
            'MucDo',
            'NhomCanhBao',
            'TrangThaiHoSo',
            'TrangThaiChungTu',
            'LoaiChungTu',
            'SoChungTu',
            'MaHoSo',
            'MaCanhBao',
            'NoiDung',
            'ChungTuLienQuan',
            'NgayGuiHoSo',
            'NgayKiemTra'], 'Id', None),
        'Hợp đồng': ('SELECT * FROM danh_muc_hop_dong ORDER BY NgayTao DESC', None, 'Id', 'contract_history'),
        'Đơn vị QHNS': ('SELECT * FROM danh_muc_dv_qhns ORDER BY MaQHNS', [
            'MaQHNS',
            'TenQHNS',
            'MaDBHC',
            'GDV'], 'MaQHNS', None) }
    TABLE_NAMES = {
        'HoSo': 'ho_so',
        'Giấy rút dự toán': 'giay_rut_du_toan',
        'Ủy nhiệm chi': 'uy_nhiem_chi',
        'Cảnh báo': 'canh_bao_chung_tu',
        'Cảnh báo tiếp nhận HS': 'canh_bao_tiep_nhan_ho_so',
        'Hợp đồng': 'danh_muc_hop_dong',
        'Đơn vị QHNS': 'danh_muc_dv_qhns' }
    PAGE_SIZE = 500
    DETAIL_COLS = {
        'giay_rut_du_toan_chi_tiet': [
            'NoiDungThanhToan',
            'HoaDon_So',
            'HoaDon_Ngay',
            'ChungTu_So',
            'ChungTu_Ngay',
            'MaNDKT',
            'MaChuong',
            'MaNganhKT',
            'MaNguonNSNN',
            'NamKHV',
            'SoTienNopThue',
            'SoTienTTChoDV',
            'TongSoTien'],
        'uy_nhiem_chi_chi_tiet': [
            'NoiDungThanhToan',
            'HoaDon_So',
            'HoaDon_Ngay',
            'ChungTu_So',
            'ChungTu_Ngay',
            'MaNguonNS',
            'NienDoNS',
            'SoTien'],
        'contract_history': [
            'LoaiCT',
            'MaSoHoSo',
            'SoChungTu',
            'NamNS',
            'SoTien',
            'NgayTao',
            'KetQua',
            'ManualID'] }
    MONEY_COLS = {
        'TongSoTien',
        'TongSoTienHopDong',
        'TongCong',
        'TongSoTienBangChu',
        'SoTienTTChoDV',
        'TongSoTienNghiemThu',
        'SoTien',
        'SoTienNopThue'}
    BOOL_COLS = {
        'DuToanChinhThuc',
        'TamUng',
        'ChuyenKhoan',
        'DuToanTamCap',
        'ThucChi',
        'TienMat'}
    SHORT_COLS = {
        'LoaiBieuMau',
        'DuToanChinhThuc',
        'ManualID',
        'MaChuong',
        'TamUng',
        'Id',
        'ChuyenKhoan',
        'KyHieu',
        'DuToanTamCap',
        'MauSo',
        'NamNS',
        'ThucChi',
        'TienMat'}
    ALERT_COLUMN_WIDTHS = {
        'MucDo': 50,
        'LoaiChungTu': 50,
        'NhomCanhBao': 110,
        'NoiDung': 360 }
    
    def __init__(self = None, parent = None, db_path = None, log_fn = None):
        super().__init__(parent)
        self.title('Dữ liệu đã lưu - iDVC DB')
        
        try:
            self.iconbitmap(str(ICON_PATH))
        finally:
            pass
        except (OSError, tk.TclError):
            pass
        self.minsize(1100, 560)
        if not log_fn:
            pass

        self.log = print
        
        try:
            self.db = EDVCDb(db_path)
        finally:
            pass
        except Exception:
            e = None
            
            try:
                messagebox.showerror('Lỗi mở DB', f'''Không mở được DB:\n{e}''', self, **('parent',))
                self.destroy()
            finally:
                e = None
                del e
                return None
                e = None
                del e
                if Sheet is None:
                    messagebox.showerror('Thiếu thư viện', 'Cài tksheet: pip install tksheet', self, **('parent',))
                    self.destroy()
                    return None
                None.protocol('WM_DELETE_WINDOW', self._close)
                self.current_detail = None
                self._pks = []
                self._rows = []
                self._columns = []
                self._detail_rows = []
                self._page_offset = 0
                self._page_total = 0
                self._build()
                self.table_var.set('HoSo')
                self._load_table()
                self.after_idle(self._activate)
                return None



    
    def _activate(self = None):
        self.deiconify()
        self.state('zoomed')
        self.attributes('-topmost', True)
        self.lift()
        self.focus_force()
        None(None, (lambda : _clear_topmost(self)))

    
    def _build(self = None):
        top = ttk.Frame(self, 6, **('padding',))
        top.pack('x', **('fill',))
        ttk.Label(top, 'Bảng:', **('text',)).pack('left', (0, 4), **('side', 'padx'))
        self.table_var = tk.StringVar()
        combo = ttk.Combobox(top, self.table_var, list(self.TABLES), 'readonly', 22, **('textvariable', 'values', 'state', 'width'))
        combo.pack('left', **('side',))
        None(None, (lambda _e = None: self._reset_page_and_load()))
        self.count_label = ttk.Label(top, '', **('text',))
        self.count_label.pack('left', 12, **('side', 'padx'))
        self.btn_previous_page = ttk.Button(top, 'Trang trước', self._previous_page, **('text', 'command'))
        self.btn_previous_page.pack('left', 2, **('side', 'padx'))
        self.btn_next_page = ttk.Button(top, 'Trang sau', self._next_page, **('text', 'command'))
        self.btn_next_page.pack('left', 2, **('side', 'padx'))
        self.search_type_var = tk.StringVar('Toàn bộ', **('value',))
        ttk.Combobox(top, self.search_type_var, 'readonly', 14, ('Toàn bộ', 'Mã hồ sơ', 'Mã QHNS', 'Số chứng từ', 'Số tiền', 'Hợp đồng', 'Đơn vị/MST'), **('textvariable', 'state', 'width', 'values')).pack('left', (8, 3), **('side', 'padx'))
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(top, self.search_var, 22, **('textvariable', 'width'))
        search_entry.pack('left', 3, **('side', 'padx'))
        None(None, (lambda _e = None: self._reset_page_and_load()))
        ttk.Button(top, 'Tìm', self._reset_page_and_load, **('text', 'command')).pack('left', 2, **('side', 'padx'))
        ttk.Button(top, 'Xuất Excel', self._export_excel, **('text', 'command')).pack('left', 5, **('side', 'padx'))
        self.btn_recheck_alerts = ttk.Button(top, 'Check cảnh báo', self._recheck_all_alerts, **('text', 'command'))
        self.btn_recheck_alerts.pack('left', 2, **('side', 'padx'))
        self.btn_contract_add = ttk.Button(top, 'Thêm HĐ', self._add_contract, **('text', 'command'))
        self.btn_contract_add.pack('left', 2, **('side', 'padx'))
        self.btn_contract_edit = ttk.Button(top, 'Sửa HĐ', self._edit_contract, **('text', 'command'))
        self.btn_contract_edit.pack('left', 2, **('side', 'padx'))
        self.btn_contract_delete = ttk.Button(top, 'Xóa HĐ', self._delete_contract, **('text', 'command'))
        self.btn_contract_delete.pack('left', 2, **('side', 'padx'))
        ttk.Button(top, 'Làm mới', self._load_table, **('text', 'command')).pack('right', **('side',))
        ttk.Button(top, 'Xoá toàn bộ dữ liệu', self._on_clear_db, **('text', 'command')).pack('right', 4, **('side', 'padx'))
        ttk.Button(top, 'Đóng', self._close, **('text', 'command')).pack('right', 4, **('side', 'padx'))
        main = ttk.LabelFrame(self, 'Danh sách', 4, **('text', 'padding'))
        main.pack('both', True, 6, (0, 6), **('fill', 'expand', 'padx', 'pady'))
        self.sheet = self._create_sheet(main, [
            '...'], True, **('bind_select',))
        self.detail_frame = ttk.LabelFrame(self, 'Chi tiết chứng từ', 4, **('text', 'padding'))
        detail_buttons = ttk.Frame(self.detail_frame)
        detail_buttons.pack('x', (0, 3), **('fill', 'pady'))
        self.contract_summary = ttk.Label(detail_buttons, '', **('text',))
        self.contract_summary.pack('left', 4, **('side', 'padx'))
        self.btn_payment_add = ttk.Button(detail_buttons, 'Thêm thanh toán', self._add_payment, **('text', 'command'))
        self.btn_payment_add.pack('right', 2, **('side', 'padx'))
        self.btn_payment_edit = ttk.Button(detail_buttons, 'Sửa thanh toán', self._edit_payment, **('text', 'command'))
        self.btn_payment_edit.pack('right', 2, **('side', 'padx'))
        self.btn_payment_delete = ttk.Button(detail_buttons, 'Xóa thanh toán', self._delete_payment, **('text', 'command'))
        self.btn_payment_delete.pack('right', 2, **('side', 'padx'))
        self.detail_sheet = self._create_sheet(self.detail_frame, [
            '...'])

    
    def _create_sheet(self, parent, headers, bind_select = (False,)):
        sheet = Sheet(parent, headers, 'light blue', True, True, **('headers', 'theme', 'show_x_scrollbar', 'show_y_scrollbar'))
        sheet.enable_bindings('single_select', 'row_select', 'column_width_resize', 'arrowkeys', 'copy', 'select_all')
        sheet.pack('both', True, **('fill', 'expand'))
        if bind_select:
            sheet.bind('<<SheetSelect>>', self._on_select)
        return sheet

    
    def _fmt(v = None, col = None):
pass  # DECOMPILE FAILED: _fmt

    _fmt = None(_fmt)
    
    def _apply_column_widths(cls = None, sheet = None, columns = classmethod):
pass  # DECOMPILE FAILED: _apply_column_widths

    _apply_column_widths = None(_apply_column_widths)
    
    def _load_table(self = None):
        key = self.table_var.get()
        (sql, cols, pk, detail_table) = self.TABLES[key]
        self.current_detail = detail_table
        keyword = self.search_var.get().strip()
        
        try:
            if keyword:
                all_rows = (lambda .0: [ dict(row) for row in .0 ])(self.db.conn.execute(sql).fetchall())
                filtered = (lambda .0 = None: [ row for row in .0 if self._matches_search(row, keyword) ])(all_rows)
                self._page_total = len(filtered)
                row_dicts = filtered[self._page_offset:self._page_offset + self.PAGE_SIZE]
                rows = []
            else:
                self._page_total = self.db.conn.execute(f'''SELECT COUNT(*) FROM {self.TABLE_NAMES[key]}''').fetchone()[0]
                rows = self.db.conn.execute(f'''{sql} LIMIT ? OFFSET ?''', (self.PAGE_SIZE, self._page_offset)).fetchall()
                row_dicts = (lambda .0: [ dict(row) for row in .0 ])(rows)
        finally:
            pass
        except Exception:
            e = None
            
            try:
                rows = []
                row_dicts = []
                self._page_total = 0
                self.log(f'''[!] Lỗi đọc bảng {key}: {e}''')
            finally:
                e = None
                del e
            e = None
            del e
            if self._page_total and self._page_offset >= self._page_total:
                self._page_offset = max(0, ((self._page_total - 1) // self.PAGE_SIZE) * self.PAGE_SIZE)
                return self._load_table()
            if None is None:
                cols = list(row_dicts[0].keys()) if row_dicts else []


        self._columns = list(cols)
        self._rows = row_dicts
        self._pks = (lambda .0 = None: [ str(r.get(pk, '')) for r in .0 ])(row_dicts)
        data = (lambda .0 = None: [ (lambda .0 = None: [ self._fmt(r.get(c), c) for c in .0 ])(cols) for None in .0 ]
)(row_dicts)
        self.sheet.headers(cols)
        self.sheet.set_sheet_data(data, True, True, **('reset_col_positions', 'reset_row_positions'))
        self._apply_column_widths(self.sheet, self._columns)
        first = self._page_offset + 1 if self._page_total else 0
        last = min(self._page_offset + len(row_dicts), self._page_total)
        self.count_label.config(f'''{first}-{last} / {self._page_total} dòng''', **('text',))
        self.btn_previous_page.configure('normal' if self._page_offset > 0 else 'disabled', **('state',))
        self.btn_next_page.configure('normal' if self._page_offset + self.PAGE_SIZE < self._page_total else 'disabled', **('state',))
        is_contract = key == 'Hợp đồng'
        for button in (self.btn_contract_add, self.btn_contract_edit, self.btn_contract_delete):
            button.configure('normal' if is_contract else 'disabled', **('state',))
        if detail_table:
            self.detail_frame.pack('both', True, 6, (0, 6), **('fill', 'expand', 'padx', 'pady'))
            self._load_detail()
        else:
            self.detail_frame.pack_forget()

    
    def _reset_page_and_load(self = None):
        self._page_offset = 0
        self._load_table()

    
    def _previous_page(self = None):
        self._page_offset = max(0, self._page_offset - self.PAGE_SIZE)
        self._load_table()

    
    def _next_page(self = None):
        if self._page_offset + self.PAGE_SIZE < self._page_total:
            self._page_offset += self.PAGE_SIZE
            self._load_table()

    
    def _matches_search(self = None, row = None, keyword = None):
        needle = keyword.casefold()
        criterion = self.search_type_var.get()
        fields = {
            'Mã hồ sơ': ('MaHoSo', 'MaSoHoSo'),
            'Mã QHNS': ('MaQHNS', 'TaiKhoanNguon', 'TaiKhoan'),
            'Số chứng từ': ('SoChungTu', 'SoUyNhiem', 'ChungTuLienQuan'),
            'Số tiền': ('TongCong', 'TongSoTienHopDong', 'SoTien'),
            'Hợp đồng': ('HopDongQuyetDinh',),
            'Đơn vị/MST': ('DonViRutDuToan', 'DonViTraTien', 'DonViNhanTien', 'MaSoThue', 'KyVoiDonVi') }
        keys = fields.get(criterion, tuple(row.keys()))
        normalized_needle = ''.join((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(keyword))
        for key in keys:
            if not row.get(key):
                pass
            value = str('')
            if (criterion == 'Số tiền' or normalized_needle) and normalized_needle in ''.join((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(value)):
                return True
            if needle in value.casefold():
                return True
            return False

    
    def _export_excel(self = None):
pass  # DECOMPILE FAILED: _export_excel

    
    def _recheck_all_alerts(self = None):
        self.btn_recheck_alerts.configure('disabled', **('state',))
        self.log('[*] Bắt đầu kiểm tra lại cảnh báo từ dữ liệu GRDT/UNC trong DB...')
        
        def progress(current = None, total = None):
            if current == total or current % 20 == 0:
                self.log(f'''[*] Check cảnh báo: {current}/{total} chứng từ''')

        
        def worker():
            
            try:
                result = self.db.refresh_all_document_alerts(progress)
                error = None
            finally:
                pass
            except Exception:
                exc = None
                
                try:
                    result = None
                    error = exc
                finally:
                    exc = None
                    del exc
                exc = None
                del exc
                
                def finish():
                    if not self.winfo_exists():
                        return None
                    None.btn_recheck_alerts.configure('normal', **('state',))
                    if error:
                        messagebox.showerror('Lỗi check cảnh báo', str(error), self, **('parent',))
                        return None
                    if None.table_var.get() == 'Cảnh báo':
                        self._load_table()
                    messagebox.showinfo('Check cảnh báo hoàn tất', f'''Đã kiểm tra: {result['checked']}/{result['documents']} chứng từ\nCảnh báo lỗi: {result['errors']}\nCần kiểm tra: {result['warnings']}\nKhông kiểm tra được: {result['failed']}''', self, **('parent',))

                return None



        threading.Thread(worker, True, **('target', 'daemon')).start()

    
    def _on_select(self = None, _event = None):
        self._load_detail()

    
    def _selected_pk(self = None):
        sel = self.sheet.get_currently_selected()
        if sel is None:
            return None
        idx = None(sel, 'row', None)
        if not idx is None:
            if not idx <= idx or idx < len(self._pks):
                pass
            else:
                0
        return None
        return self._pks[idx]

    
    def _load_detail(self = None):
pass  # DECOMPILE FAILED: _load_detail

    
    def _selected_master_row(self = None):
        selected = self.sheet.get_currently_selected()
        index = getattr(selected, 'row', None) if selected else None
        if index is not None:
            if index <= index or index < len(self._rows):
                pass
            else:
                0
        else:
            return self._rows[index]

    
    def _selected_detail_row(self = None):
        selected = self.detail_sheet.get_currently_selected()
        index = getattr(selected, 'row', None) if selected else None
        if index is not None:
            if index <= index or index < len(self._detail_rows):
                pass
            else:
                0
        else:
            return self._detail_rows[index]

    
    def _update_contract_summary(self = None):
        contract = self._selected_master_row()
        if not contract:
            self.contract_summary.config('', **('text',))
            return None
        if not None.get('HopDongQuyetDinh'):
            pass
        number = ''
        docs = self.db.contract_documents(contract)
        same_number_count = self.db.conn.execute('SELECT COUNT(*) FROM danh_muc_hop_dong WHERE HopDongQuyetDinh=?', (number,)).fetchone()[0]
        manual = list(self.db.iter_manual_payments()) if same_number_count == 1 else []
        summary = ContractTracker.summarize(number, contract.get('TongSoTienHopDong'), docs, manual)
        remaining = '--' if summary.remaining is None else f'''{summary.remaining:,.0f} đ'''
        self.contract_summary.config(f'''Lũy kế: {summary.cumulative_paid:,.0f} đ | Còn/Vượt: {remaining} | {summary.state}''', **('text',))

    
    def _contract_values(self = None, existing = None):
        if not existing:
            pass
        existing = { }
        fields = (('MaQHNS', 'Mã QHNS'), ('HopDongQuyetDinh', 'Số HĐ/QĐ (*)'), ('NgayHopDong', 'Ngày HĐ'), ('TongSoTienHopDong', 'Tổng tiền HĐ'), ('QuyetDinhPD', 'Số QĐ phê duyệt'), ('NgayQuyetDinhPD', 'Ngày QĐ phê duyệt'), ('KyVoiDonVi', 'Đơn vị ký'), ('QuyDinhMucTamUng', 'Mức tạm ứng'))
        result = { }
        for key, label in fields:
            if not existing.get(key):
                pass
            value = simpledialog.askstring('Hợp đồng', label, str(''), self, **('initialvalue', 'parent'))
            if value is None:
                return None
            result[key] = None.strip()
        return result

    
    def _add_contract(self = None):
pass  # DECOMPILE FAILED: _add_contract

    
    def _edit_contract(self = None):
pass  # DECOMPILE FAILED: _edit_contract

    
    def _delete_contract(self = None):
        row = self._selected_master_row()
        if row or self.table_var.get() != 'Hợp đồng':
            return None
        if not None.askyesno('Xóa hợp đồng', f'''Xóa \'{row.get('HopDongQuyetDinh')}\'?''', self, **('parent',)):
            return None
        None.db.delete_contract(int(row['Id']))
        self._load_table()

    
    def _payment_values(self = None, existing = None):
        if not existing:
            pass
        existing = { }
        if not existing.get('SoChungTu'):
            pass
        voucher = simpledialog.askstring('Thanh toán', 'Số chứng từ:', str(''), self, **('initialvalue', 'parent'))
        if voucher is None:
            return None
        if not existing.get('NgayThanhToan'):
            pass
        paid_at = None.askstring('Thanh toán', 'Ngày thanh toán (dd/mm/yyyy):', str(''), self, **('initialvalue', 'parent'))
        if paid_at is None:
            return None
        if not existing.get('SoTien'):
            pass
        amount_raw = None.askstring('Thanh toán', 'Số tiền:', str(''), self, **('initialvalue', 'parent'))
        if amount_raw is None:
            return None
        amount = None(amount_raw)
        if amount is None or amount <= 0:
            messagebox.showwarning('Sai số tiền', 'Số tiền phải lớn hơn 0.', self, **('parent',))
            return None
        if not existing.get('GhiChu') and existing.get('MaSoHoSo'):
            pass
        note = None.askstring('Thanh toán', 'Ghi chú:', str(''), self, **('initialvalue', 'parent'))
        if note is None:
            return None
        return (None.strip(), paid_at.strip(), int(amount), note.strip())

    
    def _add_payment(self = None):
        contract = self._selected_master_row()
        if contract or self.current_detail != 'contract_history':
            return None
        values = None._payment_values()
        if values is None:
            return None
        None.db.save_manual_payment(contract['HopDongQuyetDinh'], values[2], values[0], values[1], values[3])
        self._load_detail()

    
    def _edit_payment(self = None):
        contract = self._selected_master_row()
        payment = self._selected_detail_row()
        if contract and payment:
            if not payment.get('ManualID'):
                pass
            if int(0) <= 0:
                messagebox.showinfo('Thanh toán', 'Chỉ sửa được dòng THỦ CÔNG.', self, **('parent',))
                return None
            full = None.db.conn.execute('SELECT * FROM lich_su_thanh_toan_hd WHERE Id=?', (int(payment['ManualID']),)).fetchone()
        values = self._payment_values(dict(full) if full else payment)
        if values is None:
            return None
        None.db.save_manual_payment(contract['HopDongQuyetDinh'], values[2], values[0], values[1], values[3], int(payment['ManualID']), **('payment_id',))
        self._load_detail()

    
    def _delete_payment(self = None):
        payment = self._selected_detail_row()
        payment_id = int(0) if payment else 0
        if payment_id <= 0:
            messagebox.showinfo('Thanh toán', 'Chỉ xóa được dòng THỦ CÔNG.', self, **('parent',))
            return None
        if None.askyesno('Xóa thanh toán', 'Xóa lần thanh toán thủ công đã chọn?', self, **('parent',)):
            self.db.delete_manual_payment(payment_id)
            self._load_detail()

    
    def _check_selected_document(self = None):
        row = self._selected_master_row()
        table = self.table_var.get()
        if row or table not in ('Giấy rút dự toán', 'Ủy nhiệm chi'):
            messagebox.showinfo('Kiểm tra', 'Chọn một chứng từ GRDT hoặc UNC trước.', self, **('parent',))
            return None
        number = row.get('SoChungTu') if None == 'Giấy rút dự toán' else row.get('SoUyNhiem')
        doc_type = 'GRDT' if table == 'Giấy rút dự toán' else 'UNC'
        documents = list(self.db.iter_documents())
        current = None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(documents), None)
        if current is None:
            messagebox.showwarning('Kiểm tra', 'Không dựng được dữ liệu chứng từ đã chọn.', self, **('parent',))
            return None
        None.db.refresh_document_alerts(doc_type, number)
        hits = DuplicateDetector().check_document(current, documents)
        known_items = (lambda .0: pass# WARNING: Decompyle incomplete
)(self.db.conn.execute('SELECT MaTieuMuc FROM danh_muc_ndkt'))
        known_chapters = (lambda .0: pass# WARNING: Decompyle incomplete
)(self.db.conn.execute('SELECT MaChuong FROM danh_muc_chuong'))
        if not known_items:
            pass
        if not known_chapters:
            pass
        issues = DocumentValidator.validate(current, None, None, **('known_chapters',))
        contract_documents = self.db.matching_contract_documents(current)
        same_number_count = self.db.conn.execute('SELECT COUNT(*) FROM danh_muc_hop_dong WHERE HopDongQuyetDinh=?', (current.contract_number,)).fetchone()[0]
        manual = list(self.db.iter_manual_payments()) if same_number_count == 1 else []
        summary = ContractTracker.summarize(current.contract_number, current.contract_total, contract_documents, manual)
        lines = [
            f'''{doc_type} {number}''',
            '',
            'KIỂM TRA NGHIỆP VỤ:']
        lines.extend((lambda .0: for item in .0:
f'''[{item.severity}] {item.message}''')(issues))
        lines.append('\nTRÙNG/NGHI TRÙNG:')
        lines.extend((lambda .0: for hit in .0:
f'''- {hit.criterion}: {hit.document_type} {hit.document_number} | {hit.detail}''')(hits))
        if not hits:
            lines.append('- Không phát hiện')
        lines.append('\nHỢP ĐỒNG:')
        if not summary.contract_number:
            pass
        lines.append(f'''- Số HĐ: {'--'}''')
        if not summary.contract_total:
            pass
        lines.append(f'''- Tổng HĐ: {'--'}''')
        lines.append(f'''- Lũy kế: {summary.cumulative_paid:,.0f}''')
        lines.append(f'''- Còn/Vượt: {summary.remaining if summary.remaining is not None else '--'}''')
        lines.append(f'''- Trạng thái: {summary.state}''')
        win = tk.Toplevel(self)
        win.title('Kết quả kiểm tra chứng từ')
        win.geometry('850x600')
        text = scrolledtext.ScrolledText(win, ('Consolas', 10), 'word', **('font', 'wrap'))
        text.pack('both', True, 8, 8, **('fill', 'expand', 'padx', 'pady'))
        text.insert('1.0', '\n'.join(lines))
        text.configure('disabled', **('state',))

    
    def _on_clear_db(self = None):
pass  # DECOMPILE FAILED: _on_clear_db

    
    def _close(self = None):
        
        try:
            self.db.close()
        finally:
            pass
        except Exception:
            pass
        if getattr(self.master, 'db_viewer', None) is self:
            self.master.db_viewer = None

        self.destroy()

    __classcell__ = None


def main():
    global _INSTANCE_MUTEX
    if os.name == 'nt':
        import ctypes
        wintypes = wintypes
        import ctypes
        kernel32 = ctypes.WinDLL('kernel32', True, **('use_last_error',))
        kernel32.CreateMutexW.argtypes = (wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR)
        kernel32.CreateMutexW.restype = wintypes.HANDLE
        mutex = kernel32.CreateMutexW(None, False, 'Local\\iDVC_GUI_SINGLE_INSTANCE')
        if ctypes.get_last_error() == 183:
            _activate_existing_window(3, **('wait_seconds',))
            kernel32.CloseHandle(mutex)
            return None
        _INSTANCE_MUTEX = None
    app = EDVCApp()
    app.protocol('WM_DELETE_WINDOW', app._on_close)
    app.mainloop()

if __name__ == '__main__':
    main()
