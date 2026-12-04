# Source Generated with Decompyle++
# File: main.pyc (Python 3.9)

import os
import sys
from pathlib import Path
IS_FROZEN = getattr(sys, 'frozen', False)
APP_DIR = Path(sys.executable).resolve().parent if IS_FROZEN else Path(__file__).resolve().parent
RESOURCE_DIR = Path(getattr(sys, '_MEIPASS', APP_DIR))
APP_ICON_PATH = RESOURCE_DIR / 'driver' / 'Logo.ico'
if not APP_ICON_PATH.exists():
    APP_ICON_PATH = APP_DIR / 'driver' / 'Logo.ico'
if IS_FROZEN:
    os.chdir(APP_DIR)
    if '--idvc' in sys.argv:
        from edvc_gui import main as run_idvc
        run_idvc()
        raise SystemExit
import threading
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, ttk
from tkinter import messagebox, simpledialog
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.common.exceptions import JavascriptException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.action_chains import ActionChains
import shutil
from openpyxl import load_workbook
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.styles import Alignment
from openpyxl.styles import PatternFill
import time
import datetime
from datetime import date, timedelta
from random import randint
import io
import webbrowser
import msoffcrypto
from io import BytesIO
import convertapi
import requests
import subprocess
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import json
import zipfile
import re
import unicodedata
import winreg
from bs4 import BeautifulSoup
import urllib3
from edvc_db import EDVCDb
from edvc_intake import IntakeChecker
EDVC_DB_PATH = APP_DIR / 'edvc_local.db'
EDVC_SOURCE = 'dvc.vst.gov.vn'

def get_shared_dvc_credentials():
    with EDVCDb(EDVC_DB_PATH) as database:
        None(None, None, None)
        return database.get_login_credentials(EDVC_SOURCE)
        with None:
            if not None:
                pass


def save_shared_dvc_credentials(username, password):
    with EDVCDb(EDVC_DB_PATH) as database:
        database.save_login_credentials(username, password, EDVC_SOURCE)
        None(None, None, None)
    with None:
        if not None:
            pass

user1 = os.getlogin()
path = 'C:\\Users\\{}\\AppData\\Local\\Google\\Chrome\\User Data'.format(user1)
print(path)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
_toast_refs = []

class ToastNotification(tk.Toplevel):
    
    def __init__(self = None, master = None, title = None, initial_message = None, duration = None):
        super().__init__(master)
        self.master = master
        _toast_refs.append(self)
        self.current_alpha = 0
        self.duration = duration
        self.close_timer = None
        self.overrideredirect(True)
        self.attributes('-topmost', True)
        self.attributes('-alpha', self.current_alpha)
        self.config('#2d2d2d', 1, '#555', **('bg', 'highlightthickness', 'highlightbackground'))
        (width, height) = (400, 290)
        x_pos = self.winfo_screenwidth() - width - 20
        y_pos = self.winfo_screenheight() - height - 60
        self.geometry(f'''{width}x{height}+{x_pos}+{y_pos}''')
        lbl_title = tk.Label(self, title, '#3c5999', 'white', ('Tahoma', 10, 'bold'), 'w', 10, **('text', 'bg', 'fg', 'font', 'anchor', 'padx'))
        lbl_title.pack('x', 5, **('fill', 'ipady'))
        btn_close = tk.Label(lbl_title, '✕', '#3c5999', 'white', ('Arial', 10, 'bold'), 'hand2', **('text', 'bg', 'fg', 'font', 'cursor'))
        btn_close.pack('right', 10, **('side', 'padx'))
        None(None, (lambda e = None: self.close_toast()))
        self.txt_content = tk.Text(self, '#2d2d2d', 'white', ('Consolas', 9), 'flat', 'word', 'normal', **('bg', 'fg', 'font', 'relief', 'wrap', 'state'))
        self.txt_content.pack('both', True, 10, 5, **('fill', 'expand', 'padx', 'pady'))
        self.txt_content.tag_config('warn', '#ff4d4d', ('Consolas', 9, 'bold'), **('foreground', 'font'))
        self.txt_content.tag_config('ok', '#00e600', ('Consolas', 9, 'bold'), **('foreground', 'font'))
        self.txt_content.tag_config('info', '#4da6ff', ('Consolas', 9, 'bold'), **('foreground', 'font'))
        self.txt_content.tag_config('process', '#ffff00', ('Consolas', 9), **('foreground', 'font'))
        self.append_text(initial_message)
        self.fade_in()

    
    def append_text(self, text):
        '''Hàm cập nhật nội dung thêm vào popup đang mở'''
        self.txt_content.config('normal', **('state',))
        content = self.txt_content.get('1.0', tk.END).strip()
        if content:
            self.txt_content.insert(tk.END, '\n' + text)
        else:
            self.txt_content.insert(tk.END, text)
        self.highlight_text('SẮP HẾT HẠN', 'warn')
        self.highlight_text('CẢNH BÁO', 'warn')
        self.highlight_text('✅', 'ok')
        self.highlight_text('📊', 'info')
        self.highlight_text('👉', 'process')
        self.txt_content.see(tk.END)
        self.txt_content.config('disabled', **('state',))
        if self.close_timer:
            self.after_cancel(self.close_timer)
        self.close_timer = self.after(self.duration, self.fade_out)

    
    def highlight_text(self, keyword, tag):
        pos = '1.0'
        idx = self.txt_content.search(keyword, pos, tk.END, **('stopindex',))
        if not idx:
            pass
        else:
            end_idx = f'''{idx}+{len(keyword)}c'''
            self.txt_content.tag_add(tag, idx, end_idx)
            pos = end_idx

    
    def reset_timer(self):
        if self.close_timer:
            self.after_cancel(self.close_timer)
        self.close_timer = self.after(self.duration, self.fade_out)

    
    def fade_in(self):
        if self.current_alpha < 0.9:
            self.current_alpha += 0.05
            self.attributes('-alpha', self.current_alpha)
            self.after(30, self.fade_in)

    
    def hold(self):
        '''Giữ popup không cho tự đóng (dùng khi có Auto hoặc Lỗi)'''
        self.is_holding = True
        if self.close_timer:
            self.after_cancel(self.close_timer)
            self.close_timer = None

    
    def fade_out(self):
        pass

    
    def close_toast(self):
        if self in _toast_refs:
            _toast_refs.remove(self)
        self.destroy()

    __classcell__ = None

import datetime

class DVCBackgroundWorker:
    
    def __init__(self, update_callback):
        self.session = None
        self.ctrl_state = None
        self.home_ref = None
        self.callback = update_callback
        self.is_running = True
        self.current_username = None
        self.current_password = None
        self.load_settings()
        (self.current_username, self.current_password) = self.get_credentials()

    
    def load_settings(self):
        '''Đọc các cài đặt từ file Ma-KB.xlsx và Google Sheet'''
        
        try:
            workbook = load_workbook('Ma-KB.xlsx')
            sheet = workbook.active
            if not sheet['J2'].value:
                pass
            self.popup_duration_min = int(1)
            if not sheet['J4'].value:
                pass
            self.canh_bao_tiep_nhan_h = int(20)
            if not sheet['J5'].value:
                pass
            self.auto_tiep_nhan_h = int(22)
        finally:
            pass
        self.popup_duration_min = 1
        self.canh_bao_tiep_nhan_h = 20
        self.auto_tiep_nhan_h = 22
        
        try:
            gs_data = get_google_sheet_data()
            if gs_data and len(gs_data) > 1 and len(gs_data[1]) > 8:
                self.check_interval_min = int(gs_data[1][8]) if gs_data[1][8] else 5
            else:
                self.check_interval_min = 60
            print(f'''[BG] Chu kỳ kiểm tra từ Google Sheet: {self.check_interval_min}p''')
        finally:
            pass
        except Exception:
            e = None
            
            try:
                print(f'''[BG] Lỗi đọc Google Sheet khi khởi tạo: {e}. Mặc định 60p''')
                self.check_interval_min = 60
            finally:
                e = None
                del e
            e = None
            del e
            return None




    
    def get_credentials(self):
        return get_shared_dvc_credentials()

    
    def login(self):
        (username, password) = self.get_credentials()
        if not username:
            return False
        self.session = None.Session()
        
        try:
            resp = self.session.get('https://dvc.vst.gov.vn/backend/faces/login', False, 15, **('verify', 'timeout'))
            if 'location.replace' in resp.text:
                match = re.search('location\\.replace\\("([^"]+)"\\)', resp.text)
                if match:
                    resp = self.session.get(match.group(1), False, **('verify',))
            ctrl_match = re.search('_adf.ctrl-state=([\\w-]+)', resp.url)
            if not ctrl_match:
                pass
        finally:
            return False
            ctrl_state = ctrl_match.group(1)
            soup = BeautifulSoup(resp.text, 'html.parser')
            view_state = soup.find('input', {
                'name': 'javax.faces.ViewState' })['value']
            payload = {
                'r1:0:pt1:sf1:it1': username,
                'r1:0:pt1:sf1:it2': password,
                'javax.faces.ViewState': view_state,
                'event': 'r1:0:pt1:sf1:cbLogin',
                'event.r1:0:pt1:sf1:cbLogin': '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>',
                'oracle.adf.view.rich.PROCESS': 'r1' }
            headers = {
                'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
                'User-Agent': 'Mozilla/5.0' }
            resp = self.session.post(f'''https://dvc.vst.gov.vn/backend/faces/Home?_adf.ctrl-state={ctrl_state}''', headers, payload, False, **('headers', 'data', 'verify'))
            if 'login' in resp.url and 'faces/Home' not in resp.url:
                pass
            return False
            self.home_ref = resp.url
            match_state = re.search('_adf\\.ctrl-state=([\\w-]+)', self.home_ref)
            if match_state:
                self.ctrl_state = match_state.group(1)
            else:
                self.ctrl_state = ctrl_state
            return True
            return False
            return None


    
    def get_loop(self, base_url_no_loop):
        headers = {
            'User-Agent': 'Mozilla/5.0',
            'Referer': self.home_ref }
        
        try:
            resp = self.session.get(base_url_no_loop, headers, False, 15, **('headers', 'verify', 'timeout'))
            pattern = '"_afrLoop"\\s*,\\s*"(\\d+)"'
            match = re.search(pattern, resp.text)
            if match:
                pass
        finally:
            return None
            return None
            return None
            return None


    
    def tinh_gio_lam_viec(self, start_time, end_time):
        total_seconds = 0
        current = start_time
        if current.date() < end_time.date():
            if current.weekday() < 5:
                end_of_day = (current + datetime.timedelta(1, **('days',))).replace(0, 0, 0, 0, **('hour', 'minute', 'second', 'microsecond'))
                total_seconds += (end_of_day - current).total_seconds()
            current = (current + datetime.timedelta(1, **('days',))).replace(0, 0, 0, 0, **('hour', 'minute', 'second', 'microsecond'))
            continue
        if current.weekday() < 5:
            total_seconds += (end_time - current).total_seconds()
        return total_seconds / 3600

    
    def notify(self, message, init, keep_open = (False, False)):
        if self.callback:
            self.callback(f'''THÔNG BÁO DVC (Auto {self.check_interval_min}p)''', message, init, keep_open, **('is_init', 'keep_open'))

    
    def check_data(self):
        (username, password) = self.get_credentials()
        if not self.session and self.login():
            self.notify('❌ Đăng nhập thất bại.\nKiểm tra lại mật khẩu DVC trong cấu hình.', True, True, **('init', 'keep_open'))
            return (False, 'Login Failed')
        url_gnhs_base = f'''{self.ctrl_state}'''
        loop_1 = self.get_loop(url_gnhs_base)
        if not loop_1:
            return (False, 'Mất kết nối Loop (Session Timeout)')
        url_get_1 = f'''{None}&_afrLoop={loop_1}'''
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0',
                'Referer': self.home_ref }
            resp_get_1 = self.session.get(url_get_1, headers, False, **('headers', 'verify'))
            if 'faces/login' in resp_get_1.url:
                pass
        finally:
            return (False, 'Bị redirect về Login')
            soup = BeautifulSoup(resp_get_1.text, 'html.parser')
            vs_input = soup.find('input', {
                'name': 'javax.faces.ViewState' })
            if not vs_input:
                pass
            return (False, 'Mất ViewState')
            view_state = vs_input['value']
            prefix_id = 'j_id__ctru4:r1:0'
            soc5_node = soup.find('select', re.compile(':soc5$'), **('id',))
            if soc5_node:
                prefix_id = soc5_node['id'].rsplit(':', 1)[0]
            soc5_id = f'''{prefix_id}:soc5'''
            payload = {
                'oracle.adf.view.rich.DELTAS': f'''{{{prefix_id}:pc1:t7={{viewportSize=26}}}}''',
                f'''{prefix_id}:j_id__ctru618pc2''': '1',
                'event': soc5_id,
                'oracle.adf.view.rich.PROCESS': soc5_id,
                soc5_id: '8',
                'javax.faces.ViewState': view_state,
                'org.apache.myfaces.trinidad.faces.FORM': 'f1' }
            payload[f'''event.{soc5_id}'''] = '<m xmlns="http://oracle.com/richClient/comm"><k v="autoSubmit"><b>1</b></k><k v="suppressMessageShow"><s>true</s></k><k v="type"><s>valueChange</s></k></m>'
            headers_post = headers.copy()
            headers_post['Adf-Rich-Message'] = 'true'
            headers_post['Content-Type'] = 'application/x-www-form-urlencoded; charset=UTF-8'
            self.session.post(resp_get_1.url, headers_post, payload, False, **('headers', 'data', 'verify'))
            time.sleep(0.3)
            loop_2 = self.get_loop(url_gnhs_base)
            if not loop_2:
                pass
            return (False, 'Mất Loop 2')
            final_url = f'''{url_gnhs_base}&_afrLoop={loop_2}'''
            resp_final = self.session.get(final_url, headers, False, **('headers', 'verify'))
            soup_final = BeautifulSoup(resp_final.text, 'html.parser')
            table_id = 'j_id__ctru4:r1:0:pc1:t7::db'
            table_div = soup_final.find('div', table_id, **('id',))
            if not table_div:
                pass
            return (False, 'Không tìm thấy bảng (Nghi ngờ hết phiên)')
            if table_div:
                table = table_div.find('table')
                if not table:
                    pass
                return (True, None)
            if None:
                rows = table.find_all('tr')
                print(f'''\n✅ ĐÃ TẢI XONG! Quét được {len(rows)} dòng HTML.''')
                print('============================================================================================================================================')
                print(f'''{'STT':<5} | {'THỜI GIAN':<18} | {'MÃ HỒ SƠ':<25} | {'TRẠNG THÁI'}''')
                print('--------------------------------------------------------------------------------------------------------------------------------------------')
                count_real = 0
                thong_ke = {
                    'Chờ CBKT/KSC tiếp nhận hồ sơ': 0,
                    'CBKT/KSC đã tiếp nhận hồ sơ': 0,
                    'Chờ TPKT/TPKSC kiểm soát hồ sơ': 0 }
                ds_canh_bao_vang = []
                ds_auto_tiep_nhan_gap = []
                ds_xu_ly = []
                now = datetime.datetime.now()
                adf_idx = 0
                for row in rows:
                    cells = row.find_all('td', False, **('recursive',))
                    if len(cells) < 4:
                        continue
                    btn = cells[3].find('button')
                    img = cells[3].find('img')
                    trang_thai = ''
                    has_status = False
                    if btn and btn.get('title'):
                        trang_thai = btn['title'].strip()
                        has_status = True
                    elif img:
                        if not img.get('title') and img.get('alt'):
                            pass
                        trang_thai = ''.strip()
                        if trang_thai:
                            has_status = True
                    if not has_status:
                        continue
                    stt_span = cells[0].find('span')
                    stt = stt_span.get_text(True, **('strip',)) if stt_span else cells[0].get_text(True, **('strip',))
                    thoi_gian_str = cells[1].get_text(True, **('strip',))
                    ma_ho_so = cells[2].get_text(True, **('strip',))
                    if len(ma_ho_so) > 3:
                        print(f'''{stt:<5} | {thoi_gian_str:<18} | {ma_ho_so:<25} | {trang_thai}''')
                        count_real += 1
                        if 'Chờ' in trang_thai and 'tiếp nhận hồ sơ' in trang_thai:
                            thong_ke['Chờ CBKT/KSC tiếp nhận hồ sơ'] += 1
                            
                            try:
                                tg_hs = datetime.datetime.strptime(thoi_gian_str, '%d/%m/%Y %H:%M')
                                delta = self.tinh_gio_lam_viec(tg_hs, now)
                                if delta >= self.canh_bao_tiep_nhan_h:
                                    note = f'''Đã qua {delta:.1f}h (trừ T7/CN)'''
                                    ds_canh_bao_vang.append((stt, thoi_gian_str, ma_ho_so, trang_thai, note))
                                if delta >= self.auto_tiep_nhan_h:
                                    ds_auto_tiep_nhan_gap.append({
                                        'index': adf_idx,
                                        'ma_hs': ma_ho_so })
                            finally:
                                pass
                            if 'đã tiếp nhận hồ sơ' in trang_thai:
                                thong_ke['CBKT/KSC đã tiếp nhận hồ sơ'] += 1
                                
                                try:
                                    tg_hs = datetime.datetime.strptime(thoi_gian_str, '%d/%m/%Y %H:%M')
                                    delta = self.tinh_gio_lam_viec(tg_hs, now)
                                    if delta >= 43:
                                        note = f'''Đã qua {delta:.1f}h (trừ T7/CN)'''
                                        ds_xu_ly.append((stt, thoi_gian_str, ma_ho_so, trang_thai, note))
                                finally:
                                    pass
                                if 'kiểm soát hồ sơ' in trang_thai:
                                    thong_ke['Chờ TPKT/TPKSC kiểm soát hồ sơ'] += 1


                    adf_idx += 1
                time_now = datetime.datetime.now().strftime('%d/%m/%y - %H.%M.%S')
                msg = f'''📊 THỐNG KÊ CHUNG: {count_real} hồ sơ. <{username}>\n'''
                print(f'''📊 THỐNG KÊ CHUNG: {count_real} hồ sơ. <{username}>''')
                msg += f'''🔔 Trong đó: - Thời điểm TK: {time_now}\n'''
                print(f'''🔔 Trong đó: - Thời điểm TK: {time_now}''')
                for k, v in thong_ke.items():
                    print(f'''   + {k}: {v}''')
                    msg += f'''   + {k}: {v}\n'''
                msg += '\n🔔 CẢNH BÁO (Trừ T7, CN):\n'
                print('\n🔔 CẢNH BÁO (Trừ T7, CN):')
                if ds_canh_bao_vang:
                    print(f'''🔔 SẮP HẾT HẠN TIẾP NHẬN (>= 20h) -> {len(ds_canh_bao_vang)} hồ sơ''')
                    msg += f'''🔔 SẮP HẾT HẠN TIẾP NHẬN (>= 20h) -> {len(ds_canh_bao_vang)} hồ sơ\n'''
                else:
                    print('✅ Không có hồ sơ sắp hết hạn tiếp nhận.')
                    msg += '✅ Không có hồ sơ sắp hết hạn tiếp nhận.\n'
                if ds_xu_ly:
                    print(f'''🔔 SẮP HẾT HẠN XỬ LÝ: {len(ds_xu_ly)}''')
                    msg += f'''🔔 SẮP HẾT HẠN XỬ LÝ: {len(ds_xu_ly)}\n'''
                else:
                    print('✅ Không có hồ sơ sắp hết hạn xử lý.')
                    msg += '✅ Không có hồ sơ sắp hết hạn xử lý.\n'
                if ds_auto_tiep_nhan_gap:
                    print(f'''\n⚡ [Auto] Phát hiện {len(ds_auto_tiep_nhan_gap)} hồ sơ gấp (còn <1h). Chuẩn bị tiếp nhận...''')
                    self.notify(f'''\n⚡ [Auto] Bắt đầu xử lý {len(ds_auto_tiep_nhan_gap)} hồ sơ gấp...''', False, True, **('init', 'keep_open'))
                    headers_action = {
                        'User-Agent': 'Mozilla/5.0',
                        'Referer': final_url,
                        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
                        'Adf-Rich-Message': 'true' }
                    for hs in ds_auto_tiep_nhan_gap:
                        idx = hs['index']
                        ma_hs = hs['ma_hs']
                        print(f'''   👉 Đang xử lý tiếp nhận hồ sơ: {ma_hs} (Index: {idx})''')
                        
                        try:
                            click_id = f'''j_id__ctru4:r1:0:pc1:t7:{idx}:j_id__ctru574pc2'''
                            payload_click = {
                                'oracle.adf.view.rich.PROCESS': 'j_id__ctru4:r1:0:pc1',
                                f'''event.{click_id}''': '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>',
                                'event': click_id,
                                'javax.faces.ViewState': view_state,
                                'org.apache.myfaces.trinidad.faces.FORM': 'f1' }
                            resp_click = self.session.post(final_url, headers_action, payload_click, False, **('headers', 'data', 'verify'))
                            soup_click = BeautifulSoup(resp_click.text, 'html.parser')
                            update_vs = soup_click.find('update', 'javax.faces.ViewState', **('id',))
                            if update_vs:
                                view_state = update_vs.get_text(True, **('strip',))
                            else:
                                vi = soup_click.find('input', {
                                    'name': 'javax.faces.ViewState' })
                                if vi:
                                    view_state = vi['value']
                            time.sleep(0.2)
                            btn_tiepnhan_id = 'j_id__ctru4:r1:0:cbTiepNhanUp'
                            payload_tn = {
                                'oracle.adf.view.rich.PROCESS': 'j_id__ctru4:r1',
                                f'''event.{btn_tiepnhan_id}''': '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>',
                                'event': btn_tiepnhan_id,
                                'javax.faces.ViewState': view_state,
                                'org.apache.myfaces.trinidad.faces.FORM': 'f1' }
                            resp_tn = self.session.post(final_url, headers_action, payload_tn, False, **('headers', 'data', 'verify'))
                            if 'thành công' in resp_tn.text or 'Thành công' in resp_tn.text:
                                self.notify(f'''   ✅ TIẾP NHẬN THÀNH CÔNG: {ma_hs}''', False, True, **('init', 'keep_open'))
                                print(f'''      ✅ TIẾP NHẬN THÀNH CÔNG: {ma_hs}''')
                            else:
                                self.notify(f'''   ✅ Đã click tiếp nhận HS: {ma_hs}''', False, True, **('init', 'keep_open'))
                                print(f'''   ✅ Đã click tiếp nhận HS: {ma_hs}''')
                            soup_tn = BeautifulSoup(resp_tn.text, 'html.parser')
                            uvs = soup_tn.find('update', 'javax.faces.ViewState', **('id',))
                            if uvs:
                                view_state = uvs.get_text(True, **('strip',))
                            time.sleep(0.2)
                        finally:
                            pass
                        except Exception:
                            e = None
                            
                            try:
                                self.notify(f'''   ❌ Lỗi: {e}''', False, True, **('init', 'keep_open'))
                                print(f'''      ❌ Lỗi xử lý hồ sơ {ma_hs}: {e}''')
                            finally:
                                e = None
                                del e
                                continue
                                e = None
                                del e
                            e = None
                            del e
                            continue
                            print('🏁 Đã xử lý xong.')
                            return (True, None)
                            except Exception:
                                e = None
                                
                                try:
                                    pass
                                finally:
                                    e = None
                                    del e
                                    return None
                                    e = None
                                    del e
                                    return None





    
    def check_intake_alerts(self):
        (username, password) = self.get_credentials()
        if not username or password:
            self.callback('THÔNG BÁO DVC (Auto 30p)', 'Không thể Check HS: chưa lưu tài khoản DVC.', True, True, **('is_init', 'keep_open'))
            return None
        database = None
        checker = None
        
        try:
            
            try:
                database = EDVCDb(EDVC_DB_PATH)
                checker = IntakeChecker(database, (lambda message: print(f'''[INTAKE] {message}''')), **('log_fn',))
                stats = checker.run(username, password)
                overview = f'''🔔 Phát hiện {stats.get('waiting_profiles', 0)} hồ sơ đang chờ tiếp nhận/ {stats.get('received_profiles', 0)} hồ sơ đã tiếp nhận'''
                rows = database.conn.execute("\n                SELECT MaHoSo,LoaiChungTu,SoChungTu,MucDo,NoiDung,ChungTuLienQuan\n                FROM canh_bao_tiep_nhan_ho_so\n                ORDER BY CASE MucDo WHEN 'ERROR' THEN 0 ELSE 1 END,MaHoSo,SoChungTu\n            ").fetchall()
                if rows:
                    lines = [
                        overview,
                        '',
                        f'''⚠️ Phát hiện {len(rows)} cảnh báo chứng từ:''']
                    for row in rows:
                        related = f''' | Liên quan: {row['ChungTuLienQuan']}''' if row['ChungTuLienQuan'] else ''
                        lines.append(f'''- {row['MaHoSo']} | {row['LoaiChungTu']} {row['SoChungTu']} | {row['NoiDung']}{related}''')
                    message = '\n'.join(lines)
                else:
                    message = f'''{overview}\n\n✅ Không phát hiện chứng từ cảnh báo lỗi.'''
                self.callback('THÔNG BÁO DVC (Auto 30p)', message, True, **('is_init',))
            finally:
                pass
            except Exception:
                exc = None
                
                try:
                    self.callback('THÔNG BÁO DVC (Auto 30p)', f'''Không thể hoàn tất Check HS: {str(exc).splitlines()[0]}''', True, True, **('is_init', 'keep_open'))
                finally:
                    exc = None
                    del exc
                exc = None
                del exc
                if checker is not None:
                    checker.s.close()


            if database is not None:
                database.close()
            elif checker is not None:
                checker.s.close()
            if database is not None:
                database.close()
            return None


    
    def run_intake_loop(self):
        if self.is_running:
            self.check_intake_alerts()
            for _ in range(1800):
                if not self.is_running:
                    return None
                None.sleep(1)
            continue

    
    def run_loop(self):
        print('[BG] Start first check...')
        (success, message) = self.check_data()
        if not success:
            print(f'''[BG] Lỗi khởi động: {message}. Đang thử login lại...''')
            if message == 'Không tìm thấy bảng (Nghi ngờ hết phiên)':
                self.notify('❌ Đăng nhập thất bại.\nKiểm tra lại mật khẩu DVC trong cấu hình.', True, True, **('init', 'keep_open'))
            if self.login():
                self.check_data()
            elif message == 'Login Failed':
                self.notify('❌ Đăng nhập thất bại.\nKiểm tra lại mật khẩu DVC trong cấu hình.', True, True, **('init', 'keep_open'))
        if self.is_running:
            
            try:
                gs_data = get_google_sheet_data()
                if gs_data and len(gs_data) > 1 and len(gs_data[1]) > 8:
                    new_interval = int(gs_data[1][8]) if gs_data[1][8] else 5
                    if new_interval != self.check_interval_min:
                        print(f'''[BG] Cập nhật chu kỳ từ Google Sheet: {self.check_interval_min}p -> {new_interval}p''')
                        self.check_interval_min = new_interval
                else:
                    except Exception:
                        e = None
                        
                        try:
                            print(f'''[BG] Lỗi đọc Google Sheet: {e}. Giữ nguyên chu kỳ {self.check_interval_min}p''')
                        finally:
                            e = None
                            del e
                        e = None
                        del e
                        
                        try:
                            workbook = load_workbook('Ma-KB.xlsx')
                            sheet = workbook.active
                            if not sheet['J4'].value:
                                pass
                            new_canh_bao = int(20)
                            if not sheet['J5'].value:
                                pass
                            new_auto = int(22)
                            if not sheet['J2'].value:
                                pass
                            new_popup_dur = int(1)
                            if new_canh_bao != self.canh_bao_tiep_nhan_h:
                                print(f'''[BG] Cập nhật giờ cảnh báo: {self.canh_bao_tiep_nhan_h}h -> {new_canh_bao}h''')
                                self.canh_bao_tiep_nhan_h = new_canh_bao
                            if new_auto != self.auto_tiep_nhan_h:
                                print(f'''[BG] Cập nhật giờ auto tiếp nhận: {self.auto_tiep_nhan_h}h -> {new_auto}h''')
                                self.auto_tiep_nhan_h = new_auto
                            if new_popup_dur != self.popup_duration_min:
                                print(f'''[BG] Cập nhật thời gian popup: {self.popup_duration_min}p -> {new_popup_dur}p''')
                                self.popup_duration_min = new_popup_dur
                            (new_username, new_password) = get_shared_dvc_credentials()
                            if new_username != self.current_username or new_password != self.current_password:
                                print('[BG] Phát hiện thay đổi thông tin đăng nhập DVC. Reset session để login lại...')
                                self.current_username = new_username
                                self.current_password = new_password
                                self.session = None
                            workbook.close()
                        finally:
                            pass
                        except Exception:
                            e = None
                            
                            try:
                                print(f'''[BG] Lỗi đọc file Excel: {e}. Giữ nguyên cài đặt cũ''')
                            finally:
                                e = None
                                del e
                            e = None
                            del e
                            interval_seconds = self.check_interval_min * 60
                            for _ in range(interval_seconds):
                                if not self.is_running:
                                    pass
                                else:
                                    time.sleep(1)
                                if not self.is_running:
                                    pass
                                else:
                                    print(f'''[BG] Kiểm tra định kỳ {self.check_interval_min}p...''')
                                    (success, message) = self.check_data()
                                    if not success:
                                        print(f'''[BG] Hết phiên/Lỗi ({message}). Re-login...''')
                                        if self.login():
                                            print('[BG] Login lại thành công. Quét lại ngay...')
                                            self.check_data()
                                            continue



                self.notify('❌ Không thể đăng nhập lại tự động.\nVui lòng kiểm tra đường truyền.', True, True, **('init', 'keep_open'))
                continue
                return None




def lay_phien_ban_chrome():
    
    try:
        if os.name == 'nt':
            
            try:
                stream = os.popen('reg query "HKEY_CURRENT_USER\\Software\\Google\\Chrome\\BLBeacon" /v version')
                output = stream.read()
                version = output.split()[-1]
            finally:
                return None
                except Exception:
                    
                    try:
                        process = subprocess.Popen([
                            'reg',
                            'query',
                            'HKEY_CURRENT_USER\\Software\\Google\\Chrome\\BLBeacon',
                            '/v',
                            'version'], subprocess.PIPE, subprocess.PIPE, **('stdout', 'stderr'))
                        (stdout, _) = process.communicate()
                        match = re.search('version\\s+REG_SZ\\s+([^\\s]+)', stdout.decode('utf-8'))
                        if match:
                            pass
                    finally:
                        return None
                        return None
                    except Exception:
                        pass
                    return None
                    except Exception:
                        e = None
                        
                        try:
                            print(f'''Lỗi khi lấy phiên bản Chrome: {e}''')
                        finally:
                            e = None
                            del e
                            return None
                            e = None
                            del e
                            return None






def kiem_tra_proxy():
    
    try:
        reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Software\\Microsoft\\Windows\\CurrentVersion\\Internet Settings')
        (proxy_enabled, _) = winreg.QueryValueEx(reg_key, 'ProxyEnable')
        if proxy_enabled == 1:
            (proxy_server, _) = winreg.QueryValueEx(reg_key, 'ProxyServer')
    finally:
        return None
        return (False, None)
    except Exception:
        e = None
        
        try:
            print(f'''Lỗi khi kiểm tra proxy: {e}''')
        finally:
            e = None
            del e
            return (False, None)
            e = None
            del e
            return None




def tai_va_giai_nen_chromedriver(chrome_version, use_proxy, proxy_server, base_path = (False, '', None)):
    
    try:
        base_path = str(APP_DIR if base_path is None else Path(base_path).resolve())
        base_url = 'https://storage.googleapis.com/chrome-for-testing-public'
        (major, minor, build, patch) = chrome_version.split('.')
        proxies = { }
        if use_proxy:
            if not proxy_server:
                raise ValueError("Bạn phải cung cấp 'proxy_server' nếu 'use_proxy' là True.")
            print(f'''Sử dụng proxy: {proxy_server}''')
            proxies = {
                'http': proxy_server,
                'https': proxy_server }
        versions = [
            chrome_version]
        for release_key in (f'''{major}.{minor}.{build}''', major):
            
            try:
                release = requests.get(f'''https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_{release_key}''', proxies, 30, **('proxies', 'timeout'))
                release.raise_for_status()
                latest_version = release.text.strip()
                if latest_version and latest_version not in versions:
                    versions.append(latest_version)
            finally:
                continue
                except requests.exceptions.RequestException:
                    continue
                continue
                response = None
                for driver_version in versions:
                    download_url = f'''{base_url}/{driver_version}/win64/chromedriver-win64.zip'''
                    print(f'''Đang tải ChromeDriver từ: {download_url}''')
                    
                    try:
                        candidate = requests.get(download_url, proxies, True, 120, **('proxies', 'stream', 'timeout'))
                        candidate.raise_for_status()
                        response = candidate
                    finally:
                        pass
                    continue
                    except requests.exceptions.RequestException:
                        e = None
                        
                        try:
                            print(f'''Không tải được ChromeDriver {driver_version}: {e}''')
                        finally:
                            e = None
                            del e
                            continue
                            e = None
                            del e
                            continue
                            if response is None:
                                pass
                            return None
                            
                            try:
                                with zipfile.ZipFile(BytesIO(response.content)) as z:
                                    for filename in z.namelist():
                                        if 'chromedriver.exe' in filename:
                                            z.extract(filename, base_path, **('path',))
                                            extracted_path = os.path.join(base_path, filename)
                                            print(f'''ChromeDriver đã được tải về tại: {extracted_path}''')
                                        
                                        print('Không tìm thấy chromedriver.exe trong file ZIP.')
                                    None(None, None, None)
                                    return None
                                    None(None, None, None)
                                with None:
                                    if not None:
                                        pass
                            finally:
                                pass
                            except zipfile.BadZipFile:
                                e = None
                                
                                try:
                                    print(f'''Lỗi: File ZIP không hợp lệ: {e}''')
                                finally:
                                    e = None
                                    del e
                                    return None
                                    e = None
                                    del e
                                    driver_dir = os.path.join(base_path, 'driver')
                                    if not os.path.exists(driver_dir):
                                        os.makedirs(driver_dir)
                                    destination_path = os.path.join(driver_dir, 'chromedriver.exe')
                                    
                                    try:
                                        shutil.move(extracted_path, destination_path)
                                        print(f'''ChromeDriver đã được di chuyển đến: {destination_path}''')
                                    finally:
                                        return None
                                        except Exception:
                                            e = None
                                            
                                            try:
                                                print(f'''Lỗi khi di chuyển ChromeDriver: {e}''')
                                                
                                                try:
                                                    os.remove(extracted_path)
                                                    extracted_folder = os.path.dirname(extracted_path)
                                                    if extracted_folder != base_path:
                                                        shutil.rmtree(extracted_folder)
                                                finally:
                                                    pass
                                                except Exception:
                                                    pass
                                                e = None
                                                del e
                                                return None
                                                e = None
                                                del e
                                                except Exception:
                                                    e = None
                                                    
                                                    try:
                                                        print(f'''Lỗi tổng quát: {e}''')
                                                    finally:
                                                        e = None
                                                        del e
                                                        return None
                                                        e = None
                                                        del e
                                                        return None











chrome_version = lay_phien_ban_chrome()
if not chrome_version:
    print('Không thể xác định phiên bản Chrome. Thoát.')
    exit()
print(f'''Phiên bản Chrome đã phát hiện: {chrome_version}''')
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument('user-data-dir=C:\\chrome-profile')
chrome_options.add_argument('--start-maximized')
chrome_options.add_argument('kiosk-printing')
chrome_options.add_argument('--kiosk-idle-timeout=0')
chrome_options.add_argument("--kiosk-print-settings='paperWidth: 210mm; paperHeight: 297mm; marginWidth: 0mm; marginHeight: 0mm'")
chrome_options.add_argument('--remote-debugging-port=9222')
chrome_options.add_experimental_option('excludeSwitches', [
    'enable-automation'])
chrome_options.add_experimental_option('useAutomationExtension', False)

try:
    local_chromedriver = APP_DIR / 'driver' / 'chromedriver.exe'
    service = webdriver.chrome.service.Service(str(local_chromedriver), **('executable_path',))
    driver = webdriver.Chrome(service, chrome_options, **('service', 'chrome_options'))
    print('Đã có sẵn chromedriver.exe phù hợp với phiên bản chrome hiện tại.')
finally:
    pass
except Exception:
    e = None
    
    try:
        (use_proxy, proxy_server_to_use) = kiem_tra_proxy()
        if use_proxy:
            print(f'''Proxy đang được sử dụng: {proxy_server_to_use}''')
        else:
            print('Không có proxy được cấu hình trên hệ thống.')
        chromedriver_path = tai_va_giai_nen_chromedriver(chrome_version, use_proxy, proxy_server_to_use, APP_DIR)
        if not chromedriver_path:
            messagebox.showerror('Lỗi ChromeDriver', f'''Không tải được ChromeDriver cho Chrome {chrome_version}.\nHãy kiểm tra Internet/proxy hoặc đặt chromedriver.exe vào:\n{APP_DIR / 'driver'}''')
            raise SystemExit(1)
        print(f'''ChromeDriver đã sẵn sàng tại: {chromedriver_path}''')
        service = webdriver.chrome.service.Service(chromedriver_path, **('executable_path',))
        driver = webdriver.Chrome(service, chrome_options, **('service', 'chrome_options'))
    finally:
        e = None
        del e
    e = None
    del e
    
    def todaynow():
        now = datetime.datetime.now()
        formatted_date = now.strftime('%d/%m/%Y')
        return formatted_date

    
    def ngaythangnam(xpath_day):
        now = datetime.datetime.now()
        element = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, xpath_day)))
        if add_day_var.get() == 1:
            if now.weekday() in (0, 1, 2, 3):
                now = now + timedelta(1, **('days',))
            elif now.weekday() == 4:
                now = now + timedelta(3, **('days',))
            elif now.weekday() == 5:
                now = now + timedelta(2, **('days',))
            elif now.weekday() == 6:
                now = now + timedelta(1, **('days',))
            else:
                now = now
        day = now.strftime('%d')
        month = now.strftime('%m')
        year = now.strftime('%Y')
        driver.execute_script(f'''arguments[0].textContent = \'Ngày {day} tháng {month} năm {year}\'''', element)

    
    def open_url(url):
        if url.startswith('http://') or url.startswith('https://'):
            subprocess.run(f'''start microsoft-edge:{url}''', True, **('shell',))
        elif url.startswith('\\'):
            os.startfile(url)
        else:
            print('Địa chỉ URL không hợp lệ.')

    
    def open_update_DTKB():
        os.startfile(str(APP_DIR / 'driver' / 'AUTO-UPDATE-DTKB-GD.exe'))

    
    def doichieu():
        mahs_sai_doichieu = []
        for i in range(int(tuhs.get()), int(denhs.get()) + 1):
            time.sleep(1)
            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, f'''//*[@id="one"]/table/tbody/tr[{i}]/td[2]/a''')))
            button_hs = driver.find_element(By.XPATH, f'''//*[@id="one"]/table/tbody/tr[{i}]/td[2]/a''')
            driver.execute_script('arguments[0].click();', button_hs)
            mahs = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, f'''//*[@id="one"]/table/tbody/tr[{i}]/td[2]/a'''))).text
            print('Mã HS:', mahs)
            time.sleep(2)
            
            try:
                driver.find_element(By.XPATH, "//button[contains(text(), 'Tiếp nhận')][1]").is_enabled()
                click_tiepnhan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Tiếp nhận')][1]"))).click()
            finally:
                pass
            driver.find_element(By.XPATH, "//button[contains(text(), 'Gửi phê duyệt')]").is_enabled()
            time.sleep(1)
            sodong = len(driver.find_elements(By.XPATH, '//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr'))
            print(sodong)
            time.sleep(1)
            for j in range(1, int(sodong) + 1):
                if '06' in WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, f'''//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr[{j}]/td[1]/a'''))).text:
                    click_bangdoichieu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, f'''//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr[{j}]/td[1]/a'''))).click()
                    time.sleep(1)
                    click_doichieu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Đối chiếu')]"))).click()
                    time.sleep(4)
                    solan = 0
                    tongsolan = 10
                    if solan < tongsolan:
                        
                        try:
                            click_luu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '/html/body/ngb-modal-window/div/div/app-dcsd-mau-06/form/div[2]/span/button[2]'))).click()
                        finally:
                            pass
                        except NoSuchElementException:
                            solan = 1
                        except TimeoutException:
                            solan = 1
                        except ElementClickInterceptedException:
                            solan = 1
                        continue
                        WebDriverWait(driver, 20).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                        input_kbnn = driver.find_elements(By.XPATH, "//input[@formcontrolname='soDuDauKyKbnn' or @formcontrolname='phatSinhTangTrongKyKbnn' or @formcontrolname='phatSinhGiamTrongKyKbnn' or @formcontrolname='soDuCuoiKyKbnn']")
                        is_valid = True
                        for input_element in input_kbnn:
                            bg_color = input_element.value_of_css_property('background-color')
                            if bg_color == 'rgba(255, 185, 172, 1)':
                                is_valid = False
                            
                            time.sleep(4)
                            click_quaylai = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Quay lại')]"))).click()
                            time.sleep(2)
                            if is_valid:
                                print('Đối chiếu chính xác')
                                print('Mã HS:', mahs)
                            else:
                                print('Đối chiếu sai lệch')
                                mahs_sai_doichieu.append(mahs)

                    time.sleep(2)
                    continue
                if '01a' in WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, f'''//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr[{j}]/td[1]/a'''))).text:
                    click_bangdoichieu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, f'''//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr[{j}]/td[1]/a'''))).click()
                    time.sleep(1)
                    click_doichieu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Đối chiếu')]"))).click()
                    time.sleep(6)
                    solan = 0
                    tongsolan = 10
                    if solan < tongsolan:
                        
                        try:
                            click_luu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '/html/body/ngb-modal-window/div/div/app-dcsd-mau-01a/div[2]/span/button[2]'))).click()
                        finally:
                            pass
                        except NoSuchElementException:
                            solan = 1
                        except TimeoutException:
                            solan = 1
                        except ElementClickInterceptedException:
                            solan = 1
                        continue
                        WebDriverWait(driver, 20).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                        tr_elements = driver.find_elements(By.XPATH, '//tr')
                        is_valid = True
                        for tr_element in tr_elements:
                            if 'hang-khong-khop' in tr_element.get_attribute('class'):
                                is_valid = False
                            
                            click_quaylai = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Quay lại')]"))).click()
                            time.sleep(2)
                            if is_valid:
                                print('Đối chiếu chính xác')
                                print('Mã HS:', mahs)
                            else:
                                print('Đối chiếu sai lệch')
                                mahs_sai_doichieu.append(mahs)

                    time.sleep(2)
                    continue
                if '02a' in WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, f'''//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr[{j}]/td[1]/a'''))).text:
                    click_bangdoichieu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, f'''//*[@id="two"]/div[5]/div/div[2]/table/tbody/tr[{j}]/td[1]/a'''))).click()
                    time.sleep(1)
                    click_doichieu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Đối chiếu')]"))).click()
                    time.sleep(6)
                    solan = 0
                    tongsolan = 10
                    if solan < tongsolan:
                        
                        try:
                            click_luu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '/html/body/ngb-modal-window/div/div/app-dcsd-mau-02a/div[2]/span/button[2]'))).click()
                        finally:
                            pass
                        except NoSuchElementException:
                            solan = 1
                        except TimeoutException:
                            solan = 1
                        except ElementClickInterceptedException:
                            solan = 1
                        continue
                        WebDriverWait(driver, 20).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                        tr_elements = driver.find_elements(By.XPATH, '//tr')
                        is_valid = True
                        for tr_element in tr_elements:
                            if 'hang-khong-khop' in tr_element.get_attribute('class'):
                                is_valid = False
                            
                            click_quaylai = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Quay lại')]"))).click()
                            time.sleep(2)
                            if is_valid:
                                print('Đối chiếu chính xác')
                                print('Mã HS:', mahs)
                            else:
                                print('Đối chiếu sai lệch')
                                mahs_sai_doichieu.append(mahs)

                time.sleep(2)
            continue
            if len(mahs_sai_doichieu) > 0:
                print('Các mã hồ sơ đối chiếu sai lệch là:')
                print(mahs_sai_doichieu)
                mahs_sai_doichieu_str = '\\n'.join((lambda .0: for mahs in .0:
str(mahs))(mahs_sai_doichieu))
                driver.execute_script(f'''alert(\'Có {len(mahs_sai_doichieu)} hồ sơ đối chiếu sai lệch:\\n{mahs_sai_doichieu_str}\');''')


    
    def delete_cache():
        driver.execute_script('sessionStorage.clear();')
        driver.execute_script('localStorage.clear();')
        driver.execute_script("var cookies = document.cookie.split('; '); for (var i = 0; i < cookies.length; i++) { var cookie = cookies[i]; var eqPos = cookie.indexOf('='); var name = eqPos > -1 ? cookie.substr(0, eqPos) : cookie; document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/;'; }")
        driver.delete_all_cookies()
        print('Đã xoá cache')
        thongbaomaNH('Đã xoá cache thành công, bạn cần đăng nhập lại nhé :D !')

    
    def login():
        driver.maximize_window()
        driver.get('https://dvc.vst.gov.vn/backend/faces/login')
        (dvc_username, dvc_password) = get_shared_dvc_credentials()
        wait = WebDriverWait(driver, 30)
        
        try:
            driver.find_element(By.ID, 'details-button').is_enabled()
            click_advance = wait.until(EC.element_to_be_clickable((By.ID, 'details-button'))).click()
            click_tieptuc = wait.until(EC.element_to_be_clickable((By.ID, 'proceed-link'))).click()
            time.sleep(2)
        finally:
            pass
        driver.find_element(By.ID, 'r1:0:pt1:sf1:it1::content').is_enabled()
        time.sleep(1)
        user_input = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="r1:0:pt1:sf1:it1::content"]'))).click()
        user_input = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="r1:0:pt1:sf1:it1::content"]'))).clear()
        user_input = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="r1:0:pt1:sf1:it1::content"]'))).send_keys(dvc_username)
        pass_input = wait.until(EC.element_to_be_clickable((By.ID, 'r1:0:pt1:sf1:it2::content'))).click()
        pass_input = wait.until(EC.element_to_be_clickable((By.ID, 'r1:0:pt1:sf1:it2::content'))).clear()
        pass_input = wait.until(EC.element_to_be_clickable((By.ID, 'r1:0:pt1:sf1:it2::content'))).send_keys(dvc_password)
        click_login = driver.find_element(By.ID, 'r1:0:pt1:sf1:cbLogin', **('value',))
        click_login.click()
        
        try:
            time.sleep(8)
            inject_sla_canh_bao(driver)
        finally:
            pass
        except Exception:
            pass
        return None



    
    def thongbaomaNH(noidung):
        width = 200
        height = 120
        script = f'''\n        var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n        var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n        var alertWidth = {width};\n        var alertHeight = {height};\n        var leftPosition = (screenWidth - alertWidth) / 2;\n        var topPosition = (screenHeight - alertHeight) / 5;\n        var alert = document.createElement(\'div\');\n        alert.style.position = \'fixed\';\n        alert.style.left = leftPosition + \'px\';\n        alert.style.top = topPosition + \'px\';\n        alert.style.width = alertWidth + \'px\';\n        alert.style.height = alertHeight + \'px\';\n        alert.style.backgroundColor = \'#FAFAD2\';\n        alert.style.textAlign = \'center\';\n        alert.style.paddingTop = \'16px\';\n        alert.style.fontSize = \'18px\';\n        alert.style.border = \'2px dashed red\';\n        alert.style.zIndex = \'9999\';\n        alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">{noidung}</span>\';\n        document.body.appendChild(alert);\n        \n    '''
        driver.execute_script(script)
        driver.implicitly_wait(2)

    
    def get_google_sheet_data():
        scope = [
            'https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive']
        json_content = '\n    {\n    "type": "service_account",\n    "project_id": "loyal-conduit-429606-k1",\n    "private_key_id": "REDACTED",\n    "private_key": "REDACTED",\n    "client_email": "gsheet@loyal-conduit-429606-k1.iam.gserviceaccount.com",\n    "client_id": "104869315668163868801",\n    "auth_uri": "https://accounts.google.com/o/oauth2/auth",\n    "token_uri": "https://oauth2.googleapis.com/token",\n    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",\n    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/gsheet%40loyal-conduit-429606-k1.iam.gserviceaccount.com",\n    "universe_domain": "googleapis.com"\n    }\n    '
        credentials_dict = json.loads(json_content)
        creds = ServiceAccountCredentials.from_json_keyfile_dict(credentials_dict, scope)
        client = gspread.authorize(creds)
        spreadsheet_id = '19AM_AEJEluUprFU8FNGfxpHBLXaG6xOs0OF0I2xw6kk'
        sheet_name = 'Sheet1'
        
        try:
            sheet = client.open_by_key(spreadsheet_id).worksheet(sheet_name)
            data = sheet.get_all_values()
        finally:
            return None
            except Exception:
                e = None
                
                try:
                    print('Unexpected error:', e)
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def get_google_sheet_data2():
        scope = [
            'https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive']
        json_content = '\n    {\n    "type": "service_account",\n    "project_id": "loyal-conduit-429606-k1",\n    "private_key_id": "REDACTED",\n    "private_key": "REDACTED",\n    "client_email": "gsheet@loyal-conduit-429606-k1.iam.gserviceaccount.com",\n    "client_id": "104869315668163868801",\n    "auth_uri": "https://accounts.google.com/o/oauth2/auth",\n    "token_uri": "https://oauth2.googleapis.com/token",\n    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",\n    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/gsheet%40loyal-conduit-429606-k1.iam.gserviceaccount.com",\n    "universe_domain": "googleapis.com"\n    }\n    '
        credentials_dict = json.loads(json_content)
        creds = ServiceAccountCredentials.from_json_keyfile_dict(credentials_dict, scope)
        client = gspread.authorize(creds)
        spreadsheet_id = '19AM_AEJEluUprFU8FNGfxpHBLXaG6xOs0OF0I2xw6kk'
        sheet_name = 'Sheet2'
        
        try:
            sheet = client.open_by_key(spreadsheet_id).worksheet(sheet_name)
            data2 = sheet.get_all_values()
        finally:
            return None
            except Exception:
                e = None
                
                try:
                    print('Unexpected error:', e)
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def quangcao_sp():
        data2 = get_google_sheet_data2()
        if data2:
            image_url1 = data2[1][2]
            image_url2 = data2[2][2]
            image_url3 = data2[3][2]
            name_url1 = data2[1][0]
            name_url2 = data2[2][0]
            name_url3 = data2[3][0]
            product_url1 = data2[1][1]
            product_url2 = data2[2][1]
            product_url3 = data2[3][1]
            price_url1 = data2[1][3]
            price_url2 = data2[2][3]
            price_url3 = data2[3][3]
            time_cho = data2[2][6]
            time_tb = data2[2][5]
            script_template = data2[20][0]
            print('thời gian chờ:', time_cho, '; thời gian thông báo', time_tb)
            script = script_template.format(product_url1, product_url2, product_url3, image_url1, image_url2, image_url3, name_url1, name_url2, name_url3, price_url1, price_url2, price_url3, time_tb, **('product_url1', 'product_url2', 'product_url3', 'image_url1', 'image_url2', 'image_url3', 'name_url1', 'name_url2', 'name_url3', 'price_url1', 'price_url2', 'price_url3', 'time_tb'))
            driver.execute_script(script)
            driver.implicitly_wait(0.1)
            return time_cho
        None('Không lấy được dữ liệu quảng cáo từ Google Sheet - dùng giá trị mặc định')
        return 0

    
    def quangcao_sp_excel():
        
        try:
            pass
        finally:
            return None
            except Exception:
                _qc_err = None
                
                try:
                    print('Không lấy được quảng cáo từ Excel nội bộ:', _qc_err, '- dùng giá trị mặc định')
                finally:
                    _qc_err = None
                    del _qc_err
                    return 0
                    _qc_err = None
                    del _qc_err
                    return None



    
    def _quangcao_sp_excel_impl():
        decrypted = BytesIO()
        with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
            office_file = msoffcrypto.OfficeFile(file)
            office_file.load_key('kbcm@1234', **('password',))
            office_file.decrypt(decrypted)
            None(None, None, None)
        with None:
            if not None:
                pass
        decrypted.seek(0)
        wb_ds = load_workbook(decrypted, True, **('data_only',))
        ws_ds = wb_ds['Sheet2']
        image_url1 = ws_ds['C2'].value
        image_url2 = ws_ds['C3'].value
        image_url3 = ws_ds['C4'].value
        name_url1 = ws_ds['A2'].value
        name_url2 = ws_ds['A3'].value
        name_url3 = ws_ds['A4'].value
        product_url1 = ws_ds['B2'].value
        product_url2 = ws_ds['B3'].value
        product_url3 = ws_ds['B4'].value
        price_url1 = ws_ds['D2'].value
        price_url2 = ws_ds['D3'].value
        price_url3 = ws_ds['D4'].value
        time_cho = ws_ds['G3'].value
        time_tb = ws_ds['F3'].value
        script_template = ws_ds['A21'].value
        print('thời gian chờ:', time_cho, '; thời gian thông báo', time_tb)
        script = script_template.format(product_url1, product_url2, product_url3, image_url1, image_url2, image_url3, name_url1, name_url2, name_url3, price_url1, price_url2, price_url3, time_tb, **('product_url1', 'product_url2', 'product_url3', 'image_url1', 'image_url2', 'image_url3', 'name_url1', 'name_url2', 'name_url3', 'price_url1', 'price_url2', 'price_url3', 'time_tb'))
        driver.execute_script(script)
        driver.implicitly_wait(0.1)
        return time_cho

    
    def read_excel_ds1():
        
        try:
            wb_ds1 = load_workbook('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS1.xlsx')
            sh_ds1 = wb_ds1.active
        finally:
            return None
            except FileNotFoundError:
                print('Không tìm thấy file DS1.xlsx.')
                return None
            except Exception:
                e = None
                
                try:
                    print(f'''Lỗi khi tải file DS1.xlsx: {e}''')
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def is_file_excel_available(path, timeout = ('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS1.xlsx', 3)):
        '''Kiểm tra sự tồn tại của file với đường dẫn mặc định và giới hạn thời gian.'''
        start_time = time.time()
        if os.path.exists(path):
            return True
        if None.time() - start_time > timeout:
            return False
        None.sleep(0.1)
        continue

    
    def thongbaomaNH1():
        driver.execute_script("alert('Chưa có STK và mã NH trong dữ liệu, bạn hãy cập nhật vào file STK-maNH.xlsx nhé');")

    
    def type_slowly(element, text):
        for char in text:
            element.send_keys(char)
            time.sleep(0.002)

    
    def pheduyet():
        
        try:
            inject_sla_canh_bao(driver)
        finally:
            pass
        except Exception:
            pass
        for _ in range(int(denhs.get())):
            time.sleep(0.5)
            solan = 0
            tongsolan = 5
            if solan < tongsolan:
                
                try:
                    click_pheduyet = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pt1:r1:0:cb22"]'))).click()
                    time.sleep(0.5)
                    WebDriverWait(driver, 40).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="pt1:r1:0:cb22"]')))
                finally:
                    continue
                    continue
                    except NoSuchElementException:
                        solan = solan + 1
                        print('Lần lặp tiếp nhận:', solan)
                        continue
                    except TimeoutException:
                        solan = solan + 1
                        print('Lần lặp tiếp nhận:', solan)
                        continue
                    continue
                    continue
                    return None



    
    def nhanhoso():
        
        try:
            inject_sla_canh_bao(driver)
        finally:
            pass
        except Exception:
            pass
        for i in range(int(tuhs.get()) - 1, int(denhs.get())):
            time.sleep(0.5)
            click_hs = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:pc1:t7:{i}:j_id__ctru578pc2'''))).click()
            time.sleep(1)
            WebDriverWait(driver, 60).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
            solan = 0
            tongsolan = 10
            if solan < tongsolan:
                
                try:
                    click_tiepnhan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="j_id__ctru4:r1:0:cbTiepNhanUp"]'))).click()
                    time.sleep(2)
                    WebDriverWait(driver, 20).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="j_id__ctru4:r1:0:cbTiepNhanUp"]')))
                finally:
                    continue
                    continue
                    except NoSuchElementException:
                        solan = solan + 1
                        print('Lần lặp tiếp nhận:', solan)
                        continue
                    except TimeoutException:
                        solan = solan + 1
                        print('Lần lặp tiếp nhận:', solan)
                        continue
                    continue
                    continue
                    return None



    
    def normalize_string(s):
        return ' '.join(s.split())

    
    def clean_string(text):
        if not text:
            return ''
        text = None.normalize('NFC', text)
        text = text.replace(' ', ' ').replace('​', '').replace('‌', '').replace(' ', ' ')
        text = text.replace('\n', ' ').replace('\t', ' ')
        text = ''.join((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(text))
        text = re.sub('\\s+', ' ', text.strip())
        text = text.lower()
        text = ' '.join(text.split())
        text = text.replace('-', ' - ')
        text = ' '.join(text.split())
        return text

    
    def inhoso():
        wb = load_workbook('STK-maNH.xlsx')
        sh = wb.active
        wb1 = load_workbook('Ma-KB.xlsx')
        sh1 = wb1.active
        maDBH = sh.cell(2, 3, **('row', 'column')).value
        maDBthanhpho = sh.cell(2, 8, **('row', 'column')).value
        maDBtinh = sh.cell(2, 9, **('row', 'column')).value
        tkNH = sh.cell(2, 6, **('row', 'column')).value
        tkNH1 = sh.cell(3, 6, **('row', 'column')).value
        tmNH = sh.cell(2, 7, **('row', 'column')).value
        magdv = sh.cell(2, 10, **('row', 'column')).value
        parts = []
        if denhs.get() and '/' in denhs.get():
            parts = denhs.get().split('/')
            starting_row = int(parts[0]) if parts[0].isdigit() else 0
            second_part = parts[1] if len(parts) > 1 else ''
        else:
            starting_row = 0
            second_part = denhs.get()
        print('trước /:', starting_row, 'sau /:', second_part)
        wait = WebDriverWait(driver, 50)
        for j in range(int(tuhs.get()) - 1, int(second_part)):
            time.sleep(0.5)
            WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:pc1:t7:{j}:j_id__ctru578pc2''')))
            element_js_path = f'''document.querySelector("#j_id__ctru4\\\\:r1\\\\:0\\\\:pc1\\\\:t7\\\\:{j}\\\\:j_id__ctru578pc2")'''
            driver.execute_script(f'''{element_js_path}.click();''')
            time.sleep(1.5)
            solan = 0
            tongsolan = 5
            if solan < tongsolan:
                
                try:
                    time.sleep(2 + solan)
                    WebDriverWait(driver, 60).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                    sochungtu = driver.find_element(By.ID, 'j_id__ctru4:r1:0:t1:0:cl8').text
                    print('Số chứng từ:', sochungtu)
                    tenKBA = driver.find_element(By.ID, 'j_id__ctru4:r1:0:it35::content').text
                    print(tenKBA)
                    tenUser = driver.find_element(By.ID, 'j_id__ctru4:pt_gl1').text
                    print(tenUser)
                    mahs = driver.find_element(By.ID, f'''j_id__ctru4:r1:0:pc1:t7:{j}:j_id__ctru578pc2''').text
                    print('Mã HS: ', mahs)
                    time.sleep(2 + solan)
                    mahs_new = driver.find_element(By.ID, 'j_id__ctru4:r1:0:it18::content').text
                    print('Mã HS new: ', mahs_new)
                    WebDriverWait(driver, 30).until(EC.presence_of_all_elements_located((By.XPATH, '//*[@id="j_id__ctru4:r1:0:t1::db"]/table/tbody/tr')))
                    sodong = len(driver.find_elements(By.XPATH, '//*[@id="j_id__ctru4:r1:0:t1::db"]/table/tbody/tr'))
                    print('Số dòng: ', sodong)
                    tenchungtu = driver.find_element(By.ID, 'j_id__ctru4:r1:0:t1:0:cl5').text
                    print('Tên chứng từ dòng đầu tiên: ', tenchungtu)
                    if sodong >= 1 and mahs == mahs_new:
                        pass
                finally:
                    pass
                solan = solan + 1
                continue
                except NoSuchElementException:
                    solan = solan + 1
                    print('Số lần lặp:', solan)
                    continue
                except TimeoutException:
                    solan = solan + 1
                    print('Số lần lặp:', solan)
                    continue
                continue
                for i in range(int(starting_row), int(sodong)):
                    print('in dong', i)
                    if 'Ủy nhiệm chi' in WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                        time.sleep(1)
                        sotien = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:j_id__ctru480pc2'''))).text
                        sotien = int(sotien.replace('.', ''))
                        print('Số tiền:', sotien, type(sotien))
                        so_ct = driver.find_element(By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl8''').text
                        print('số chứng từ:', so_ct)
                        scroller = driver.find_element(By.ID, 'j_id__ctru4:r1:0:t1::scroller')
                        driver.execute_script('arguments[0].scrollLeft = arguments[0].scrollWidth;', scroller)
                        click_in = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                        time.sleep(2)
                        solan = 0
                        tongsolan = 3
                        if solan < tongsolan:
                            
                            try:
                                
                                try:
                                    WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    print('>> Đã switch vào iframe thành công.')
                                finally:
                                    pass
                                except Exception:
                                    e = None
                                    
                                    try:
                                        print('!! Lỗi: Không tìm thấy hoặc không thể switch vào iframe.')
                                        raise e
                                    finally:
                                        e = None
                                        del e
                                    e = None
                                    del e
                                    xpath_muc_tieu = "//*[contains(text(), 'Tại Kho bạc Nhà nước:')]"
                                    
                                    try:
                                        print(">> Đang chờ dữ liệu 'Tại Kho bạc...' xuất hiện...")
                                        element_chuan = WebDriverWait(driver, 30).until(EC.visibility_of_element_located((By.XPATH, xpath_muc_tieu)))
                                        text_lay_duoc = element_chuan.text
                                        print(f'''>> Dữ liệu đã load xong. Text tìm thấy: {text_lay_duoc}''')
                                        if 'Tại Kho bạc Nhà nước:' in text_lay_duoc:
                                            tenkbnn = text_lay_duoc.split('Tại Kho bạc Nhà nước:')[-1].strip()
                                            print(f'''Kết quả cuối cùng: {tenkbnn} (Độ dài: {len(tenkbnn)})''')
                                        else:
                                            tenkbnn = text_lay_duoc.strip()
                                            print(f'''Cảnh báo: Text không đúng định dạng chuẩn: {tenkbnn}''')
                                    finally:
                                        pass
                                    except Exception:
                                        e = None
                                        
                                        try:
                                            print('!! Lỗi: Đã vào iframe nhưng KHÔNG thấy dữ liệu sau 20s chờ.')
                                        finally:
                                            e = None
                                            del e
                                        e = None
                                        del e
                                        taikhoantg = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[1]").text
                                        sotaikhoantg = taikhoantg[11:15]
                                        print(sotaikhoantg, len(sotaikhoantg))
                                        phuongthucTMNH = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[24]/span/span/span')
                                        print(phuongthucTMNH.text)
                                        except TimeoutException:
                                            solan = solan + 1
                                            print('Số lần lặp:', solan)
                                        except NoSuchElementException:
                                            solan = solan + 1
                                            print('Số lần lặp:', solan)
                                        continue
                                        unc_co_thue = False
                                        if phuongthucTMNH.text != '1. Nộp ngân sách nhà nước:':
                                            print('Ủy nhiệm chi không có thuế')
                                            if sh1['G3'].value != 1:
                                                solan = 0
                                                tongsolan = 6
                                                if solan < tongsolan:
                                                    
                                                    try:
                                                        WebDriverWait(driver, 50).until(EC.text_to_be_present_in_element((By.XPATH, "//*[contains(text(), 'Tại Kho bạc Nhà nước:')]"), 'Tại Kho bạc Nhà nước:'))
                                                        script = '\n                                var element = document.evaluate("//*[contains(text(), \'Tại Kho bạc Nhà nước:\')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                                if (element) {\n                                    return element.textContent;\n                                } else {\n                                    return null;\n                                }\n                                '
                                                        tenkbnn = driver.execute_script(script)
                                                        tenkbnn = tenkbnn[22:]
                                                        print(tenkbnn, len(tenkbnn))
                                                        phuongthucTM = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[16]/span/span')
                                                        child_spans_tm = phuongthucTM.find_elements(By.XPATH, './/span')
                                                        no_tk = driver.find_element(By.XPATH, "(//*[contains(text(), '1. Nợ tài khoản: ')])[1]")
                                                        co_tk = driver.find_element(By.XPATH, "(//*[contains(text(), 'Có tài khoản ')])[1]")
                                                        taikhoantg = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[1]").text
                                                        sotaikhoantg = taikhoantg[11:15]
                                                        print(sotaikhoantg, len(sotaikhoantg))
                                                        taikhoanco = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[2]").text
                                                        taikhoanco_full = taikhoanco[11:31]
                                                        sotaikhoanco = taikhoanco[11:15]
                                                        print(sotaikhoanco, len(sotaikhoanco))
                                                        WebDriverWait(driver, 50).until(EC.text_to_be_present_in_element((By.XPATH, "//*[contains(text(), 'Tại Kho bạc Nhà nước/ngân hàng:')]"), 'Tại Kho bạc Nhà nước/ngân hàng:'))
                                                        tenkbnh = driver.find_element(By.XPATH, "//*[contains(text(), 'Tại Kho bạc Nhà nước/ngân hàng:')]").text
                                                        print(len(tenkbnh))
                                                        tenkbnhunc = tenkbnh[32:].replace('\n', ' ')
                                                        print(tenkbnhunc, len(tenkbnhunc))
                                                        time.sleep(1)
                                                        for c1, c2 in enumerate(zip(tenkbnhunc, tenkbnn)):
                                                            if c1 != c2:
                                                                print(f'''Khác biệt tại vị trí {l}: \'{c1}\' != \'{c2}\'''')
                                                    finally:
                                                        pass
                                                    except TimeoutException:
                                                        solan = solan + 1
                                                        print('Số lần lặp:', solan)
                                                    except NoSuchElementException:
                                                        solan = solan + 1
                                                        print('Số lần lặp:', solan)
                                                    continue
                                                    if ('pgd số' in clean_string(tenkbnhunc) or 'kbnn khu vực' in clean_string(tenkbnhunc)) and len(tenkbnh) > 32:
                                                        if clean_string(tenkbnhunc) == clean_string(tenkbnn):
                                                            driver.execute_script(f'''arguments[0].textContent = \'  Có tài khoản: {sotaikhoanco}\'''', co_tk)
                                                        elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhunc))(sh1['C'])):
                                                            driver.execute_script("arguments[0].textContent = '  Có tài khoản: 3853'", co_tk)
                                                        else:
                                                            driver.execute_script("arguments[0].textContent = '  Có tài khoản: 3863'", co_tk)
                                                    elif ('pgd số' not in clean_string(tenkbnhunc) or 'kbnn khu vực' not in clean_string(tenkbnhunc)) and len(tenkbnh) > 32:
                                                        if '-PGD số' not in tenkbnn:
                                                            if sotien <= 500000000:
                                                                driver.execute_script(f'''arguments[0].textContent = \'  Có tài khoản: {tkNH}\'''', co_tk)
                                                            else:
                                                                driver.execute_script(f'''arguments[0].textContent = \'  Có tài khoản: {tkNH1}\'''', co_tk)
                                                        else:
                                                            driver.execute_script(f'''arguments[0].textContent = \'  Có tài khoản: {tkNH}\'''', co_tk)
                                                    elif len(tenkbnh) == 31:
                                                        driver.execute_script(f'''arguments[0].textContent = \'  Có tài khoản: {tmNH}\'''', co_tk)
                                                        driver.implicitly_wait(1)

                                                if not off_gdv_var.get():
                                                    div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                    span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:5pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                    script = '\n                            var div = arguments[0];\n                            div.innerHTML = arguments[1] + div.innerHTML;\n                            '
                                                    driver.execute_script(script, div, span)
                                                if not off_day_var.get():
                                                    ngaythangnam("//*[contains(text(), 'Ngày ..... tháng ..... năm .....')]")
                                                for cell in sh['K']:
                                                    if cell.value is not None and str(cell.value) == taikhoanco_full:
                                                        click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                        continue
                                                        time.sleep(1.5)
                                                    else:
                                                        taikhoanco = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[2]").text
                                                        taikhoanco_full = taikhoanco[11:31]
                                                        if not off_gdv_var.get():
                                                            div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                            span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:5pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                            script = '\n                            var div = arguments[0];\n                            div.innerHTML = arguments[1] + div.innerHTML;\n                            '
                                                            driver.execute_script(script, div, span)
                                                        if not off_day_var.get():
                                                            ngaythangnam("//*[contains(text(), 'Ngày ..... tháng ..... năm .....')]")
                                                        for cell in sh['K']:
                                                            if cell.value is not None and str(cell.value) == taikhoanco_full:
                                                                click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                                continue
                                                                time.sleep(1.5)
                                                            else:
                                                                print('Ủy nhiệm chi có thuế')
                                                                if sh1['G3'].value != 1:
                                                                    unc_co_thue = True
                                                                    WebDriverWait(driver, 50).until(EC.text_to_be_present_in_element((By.XPATH, "//*[contains(text(), 'Tại Kho bạc Nhà nước:')]"), 'Tại Kho bạc Nhà nước:'))
                                                                    script = '\n                        var element = document.evaluate("//*[contains(text(), \'Tại Kho bạc Nhà nước:\')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                        if (element) {\n                            return element.textContent;\n                        } else {\n                            return null;\n                        }\n                        '
                                                                    tenkbnn = driver.execute_script(script)
                                                                    tenkbnn = tenkbnn[22:]
                                                                    print(tenkbnn, len(tenkbnn))
                                                                    no_tk1 = driver.find_element(By.XPATH, "(//*[contains(text(), 'Nợ tài khoản: ')])[2]")
                                                                    co_tk1 = driver.find_element(By.XPATH, "(//*[contains(text(), 'Có tài khoản: ')])[3]")
                                                                    no_thue1 = driver.find_element(By.XPATH, "(//*[contains(text(), 'Nợ tài khoản:')])[3]")
                                                                    co_thue1 = driver.find_element(By.XPATH, "(//*[contains(text(), 'Có tài khoản: ')])[2]")
                                                                    no_thue2 = driver.find_element(By.XPATH, "(//*[contains(text(), 'Nợ tài khoản:')])[1]")
                                                                    co_thue2 = driver.find_element(By.XPATH, "(//*[contains(text(), 'Có tài khoản: ')])[1]")
                                                                    taikhoantg = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[1]").text
                                                                    sotaikhoantg = taikhoantg[11:15]
                                                                    print(sotaikhoantg, len(sotaikhoantg))
                                                                    taikhoanco = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[2]").text
                                                                    taikhoanco_full = taikhoanco[11:31]
                                                                    sotaikhoanco = taikhoanco[11:15]
                                                                    print(sotaikhoanco, len(sotaikhoanco))
                                                                    WebDriverWait(driver, 50).until(EC.text_to_be_present_in_element((By.XPATH, "//*[contains(text(), 'Tại Kho bạc Nhà nước/ngân hàng:')]"), 'Tại Kho bạc Nhà nước/ngân hàng:'))
                                                                    tenkbnh = driver.find_element(By.XPATH, "//*[contains(text(), 'Tại Kho bạc Nhà nước/ngân hàng:')]").text
                                                                    print(len(tenkbnh))
                                                                    tenkbnhunc = tenkbnh[32:].replace('\n', ' ')
                                                                    print(tenkbnhunc, len(tenkbnhunc))
                                                                    tenkbhtthu = driver.find_element(By.XPATH, "//*[contains(text(), 'KBNN hạch toán khoản thu:')]").text
                                                                    tenkbhtthu = tenkbhtthu[26:].replace('\n', ' ')
                                                                    print(tenkbhtthu)
                                                                    time.sleep(1)
                                                                    driver.execute_script(f'''arguments[0].textContent = \'Nợ tài khoản: {sotaikhoantg}\'''', no_thue1)
                                                                    if clean_string(tenkbhtthu) == clean_string(tenkbnn):
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3391'", co_thue1)
                                                                    elif None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(sh1['C'])):
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_thue1)
                                                                    else:
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_thue1)
                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 3391'", no_thue2)
                                                                    driver.execute_script("arguments[0].textContent = 'Có tài khoản: 7111'", co_thue2)
                                                                    if ('pgd số' in clean_string(tenkbnhunc) or 'kbnn khu vực' in clean_string(tenkbnhunc)) and len(tenkbnh) > 32:
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Nợ tài khoản: {sotaikhoantg}\'''', no_tk1)
                                                                        if clean_string(tenkbnhunc) == clean_string(tenkbnn):
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {sotaikhoanco}\'''', co_tk1)
                                                                        elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhunc))(sh1['C'])):
                                                                            driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_tk1)
                                                                        else:
                                                                            driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_tk1)
                                                                    elif ('pgd số' not in clean_string(tenkbnhunc) or 'kbnn khu vực' not in clean_string(tenkbnhunc)) and len(tenkbnh) > 32:
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Nợ tài khoản: {sotaikhoantg}\'''', no_tk1)
                                                                        if '-PGD số' not in tenkbnn:
                                                                            if sotien <= 500000000:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk1)
                                                                            else:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH1}\'''', co_tk1)
                                                                        else:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk1)
                                                                        driver.implicitly_wait(1)
                                                                    if not off_gdv_var.get():
                                                                        div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                                        span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:5pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                                        script = '\n                            var div = arguments[0];\n                            div.innerHTML = arguments[1] + div.innerHTML;\n                            '
                                                                        driver.execute_script(script, div, span)
                                                                    if not off_day_var.get():
                                                                        ngaythangnam("//*[contains(text(), 'Ngày ..... tháng ..... năm .....')]")
                                                                    time.sleep(1.5)
                                                                    if sh1['G2'].value == 1:
                                                                        click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                                    time.sleep(1)
                                                                else:
                                                                    taikhoanco = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[2]").text
                                                                    taikhoanco_full = taikhoanco[11:31]
                                                                    if not off_gdv_var.get():
                                                                        div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                                        span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:5pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                                        script = '\n                            var div = arguments[0];\n                            div.innerHTML = arguments[1] + div.innerHTML;\n                            '
                                                                        driver.execute_script(script, div, span)
                                                                        if not off_day_var.get():
                                                                            ngaythangnam("//*[contains(text(), 'Ngày ..... tháng ..... năm .....')]")
                                                                        time.sleep(1.5)
                                                                        if sh1['G2'].value == 1:
                                                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                                        time.sleep(1)




                                click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                time.sleep(0.5)
                                click_dong = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                time.sleep(0.3)
                                WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                time.sleep(2)
                                driver.switch_to.parent_frame()
                                continue
                                if 'Giấy rút dự toán Ngân sách Nhà nước' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                    time.sleep(1)
                                    sotien = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:j_id__ctru480pc2'''))).text
                                    sotien = int(sotien.replace('.', ''))
                                    print('Số tiền:', sotien, type(sotien))
                                    so_ct = driver.find_element(By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl8''').text
                                    print('số chứng từ:', so_ct)
                                    scroller = driver.find_element(By.ID, 'j_id__ctru4:r1:0:t1::scroller')
                                    driver.execute_script('arguments[0].scrollLeft = arguments[0].scrollWidth;', scroller)
                                    click_in = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                    time.sleep(2)
                                    solan = 0
                                    tongsolan = 5
                                    if solan < tongsolan:
                                        
                                        try:
                                            WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                            print('Đã lên iframe chứng từ in')
                                            time.sleep(3 + solan * 2)
                                            WebDriverWait(driver, 50).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                            phuongthucThucChi = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[15]/span/span')
                                            child_spans_thucchi = phuongthucThucChi.find_elements(By.XPATH, './/span')
                                            phuongthucCK = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[11]/span/span')
                                            child_spans_CK = phuongthucCK.find_elements(By.XPATH, './/span')
                                            phuongthucTM = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[12]/span/span')
                                            child_spans_tm = phuongthucTM.find_elements(By.XPATH, './/span')
                                            script = '\n                        var element = document.evaluate("//*[contains(text(), \'Tại KBNN: \')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                        if (element) {\n                            return element.textContent;\n                        } else {\n                            return null;\n                        }\n                        '
                                            tenkbnn = driver.execute_script(script)
                                            tenkbnn = tenkbnn[10:]
                                            print(tenkbnn)
                                            taikhoandt = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[1]").text
                                            sotaikhoandt = taikhoandt[11:15]
                                            print(sotaikhoandt)
                                            capns = taikhoandt[16:17]
                                            print(capns)
                                            qhns = taikhoandt[18:25]
                                            print(qhns)
                                            no_tk = driver.find_element(By.XPATH, "(//*[text()='Nợ tài khoản: '])[1]")
                                            co_tk = driver.find_element(By.XPATH, "(//*[text()='Có tài khoản: '])[1]")
                                            print(co_tk.text)
                                            ma_DBHC = driver.find_element(By.XPATH, "(//*[text()='Mã địa bàn hành chính: '])")
                                            taikhoanco = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[2]").text
                                            taikhoanco_full = taikhoanco[11:31]
                                            sotaikhoanco = taikhoanco[11:15]
                                            print(sotaikhoanco, taikhoanco_full)
                                            tenkbnh = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tại Kho bạc Nhà nước/ngân hàng: ')])").text
                                            tenkbnhdt = tenkbnh[32:].replace('\n', ' ')
                                            print(len(tenkbnh))
                                            print(tenkbnhdt)
                                        finally:
                                            pass
                                        except TimeoutException:
                                            solan = solan + 1
                                            print('Số lần lặp:', solan)
                                        except NoSuchElementException:
                                            solan = solan + 1
                                            print('Số lần lặp:', solan)
                                        continue
                                        if sh1['G3'].value != 1:
                                            maDBHC = None
                                            for n in range(1, sh.max_row + 1):
                                                if str(sh.cell(n, 4, **('row', 'column')).value) == str(qhns):
                                                    maDBHC = sh.cell(n, 5, **('row', 'column')).value
                                                    continue
                                                    if sotaikhoandt in ('9523', '9513'):
                                                        if ('pgd số' in clean_string(tenkbnhdt) or 'kbnn khu vực' in clean_string(tenkbnhdt)) and len(tenkbnh) > 32:
                                                            if '-PGD số' in tenkbnn:
                                                                if int(capns) < 4:
                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                elif maDBHC is None:
                                                                    print('Kiểm tra lại mã địa bàn trong file excel')
                                                                    thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                    return None
                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                            elif int(capns) < 3:
                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                            elif int(capns) == 3:
                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                            elif int(capns) == 4:
                                                                if maDBHC is None:
                                                                    print('Kiểm tra lại mã địa bàn trong file excel')
                                                                    thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                    return None
                                                                None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                            if len(child_spans_thucchi) > 0:
                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                            else:
                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                            print(f'''tenkbnhdt: {clean_string(tenkbnhdt)}''')
                                                            print(f'''tenkbnn: {clean_string(tenkbnn)}''')
                                                            if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                                print('tenkbnhdt khớp với giá trị trong Excel, gán Có tài khoản: sotaikhoanco')
                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {sotaikhoanco}\'''', co_tk)
                                                            elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                                print('tenkbnhdt khớp với cột C, gán Có tài khoản: 3853')
                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_tk)
                                                            else:
                                                                print('tenkbnhdt không khớp, gán Có tài khoản: 3863')
                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_tk)
                                                        elif sotaikhoandt in ('9517', '9527'):
                                                            if ('pgd số' in clean_string(tenkbnhdt) or 'kbnn khu vực' in clean_string(tenkbnhdt)) and len(tenkbnh) > 32:
                                                                if '-PGD số' in tenkbnn:
                                                                    if int(capns) < 4:
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                    elif maDBHC is None:
                                                                        print('Kiểm tra lại mã địa bàn trong file excel')
                                                                        thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                        return None
                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                elif int(capns) < 3:
                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                elif int(capns) == 3:
                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                elif int(capns) == 4:
                                                                    if maDBHC is None:
                                                                        print('Kiểm tra lại mã địa bàn trong file excel')
                                                                        thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                        return None
                                                                    None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                if len(child_spans_thucchi) > 0:
                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                else:
                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                                    driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {sotaikhoanco}\'''', co_tk)
                                                                elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                                    driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_tk)
                                                                else:
                                                                    driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_tk)
                                                            elif sotaikhoandt == '9587':
                                                                if ('pgd số' in clean_string(tenkbnhdt) or 'kbnn khu vực' in clean_string(tenkbnhdt)) and len(tenkbnh) > 32:
                                                                    if '-PGD số' in tenkbnn:
                                                                        if int(capns) < 4:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                        elif maDBHC is None:
                                                                            print('Kiểm tra lại mã địa bàn trong file excel')
                                                                            thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                            return None
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                    elif int(capns) < 3:
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                    elif int(capns) == 3:
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                    elif int(capns) == 4:
                                                                        if maDBHC is None:
                                                                            print('Kiểm tra lại mã địa bàn trong file excel')
                                                                            thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                            return None
                                                                        None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                    if len(child_spans_thucchi) > 0:
                                                                        driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8933'", no_tk)
                                                                    else:
                                                                        driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1952'", no_tk)
                                                                    if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                                        driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {sotaikhoanco}\'''', co_tk)
                                                                    elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_tk)
                                                                    else:
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_tk)
                                                                elif sotaikhoandt in ('9523', '9513'):
                                                                    if ('pgd số' not in clean_string(tenkbnhdt) or 'kbnn khu vực' not in clean_string(tenkbnhdt)) and len(tenkbnh) > 32:
                                                                        if '-PGD số' in tenkbnn:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                            if int(capns) < 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                            elif maDBHC is None:
                                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                return None
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                        elif sotien <= 500000000:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                        else:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH1}\'''', co_tk)
                                                                        if int(capns) < 3:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                        elif int(capns) == 3:
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                        elif int(capns) == 4:
                                                                            if maDBHC is None:
                                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                return None
                                                                            None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                        if len(child_spans_thucchi) > 0:
                                                                            driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                                        else:
                                                                            driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                                    elif sotaikhoandt in ('9517', '9527'):
                                                                        if ('pgd số' not in clean_string(tenkbnhdt) or 'kbnn khu vực' not in clean_string(tenkbnhdt)) and len(tenkbnh) > 32:
                                                                            print('in tên KBNN tiêu chuân:', clean_string(tenkbnhdt))
                                                                            if '-PGD số' in tenkbnn:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                elif maDBHC is None:
                                                                                    print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                    thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                    return None
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            elif sotien <= 500000000:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                            else:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH1}\'''', co_tk)
                                                                            if int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            elif int(capns) == 4:
                                                                                if maDBHC is None:
                                                                                    print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                    thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                    return None
                                                                                None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                        elif sotaikhoandt == '9587':
                                                                            if ('pgd số' not in clean_string(tenkbnhdt) or 'kbnn khu vực' not in clean_string(tenkbnhdt)) and len(tenkbnh) > 32:
                                                                                if '-PGD số' in tenkbnn:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                                    if int(capns) < 4:
                                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                    elif maDBHC is None:
                                                                                        print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                        thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                        return None
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                elif sotien <= 500000000:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                                else:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH1}\'''', co_tk)
                                                                                if int(capns) < 3:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                                elif int(capns) == 3:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                                elif int(capns) == 4:
                                                                                    if maDBHC is None:
                                                                                        print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                        thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                        return None
                                                                                    None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                if len(child_spans_thucchi) > 0:
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8933'", no_tk)
                                                                                else:
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1952'", no_tk)
                                                                            elif sotaikhoandt in ('9523', '9513'):
                                                                                if len(tenkbnh) == 32 or len(child_spans_tm) > 0:
                                                                                    if '-PGD số' in tenkbnn or int(capns) < 4:
                                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                    elif int(capns) == 3:
                                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                                    elif int(capns) < 3:
                                                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                                    if int(capns) == 4:
                                                                                        if maDBHC is None:
                                                                                            print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                            thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                            return None
                                                                                        None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                                    if len(child_spans_thucchi) > 0:
                                                                                        driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                                                    else:
                                                                                        driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                                                elif sotaikhoandt in ('9517', '9527'):
                                                                                    if len(tenkbnh) == 32 or len(child_spans_tm) > 0:
                                                                                        if '-PGD số' in tenkbnn or int(capns) < 4:
                                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                        elif int(capns) == 3:
                                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                                        elif int(capns) < 3:
                                                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                                        if int(capns) == 4:
                                                                                            if maDBHC is None:
                                                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                                return None
                                                                                            None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                        driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                                        if len(child_spans_thucchi) > 0:
                                                                                            driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                                        else:
                                                                                            driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                                    elif sotaikhoandt == '9587':
                                                                                        if len(tenkbnh) == 32 or len(child_spans_tm) > 0:
                                                                                            if '-PGD số' in tenkbnn or int(capns) < 4:
                                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                            elif int(capns) == 3:
                                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                                            elif int(capns) < 3:
                                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                                            if int(capns) == 4:
                                                                                                if maDBHC is None:
                                                                                                    print('Kiểm tra lại mã địa bàn trong file excel')
                                                                                                    thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                                                    return None
                                                                                                None.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                                            if len(child_spans_thucchi) > 0:
                                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8933'", no_tk)
                                                                                            else:
                                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1952'", no_tk)
                                            if not off_gdv_var.get():
                                                div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:4pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                script = '\n                        var div = arguments[0];\n                        div.innerHTML = arguments[1] + div.innerHTML;\n                        '
                                                driver.execute_script(script, div, span)
                                            if not off_day_var.get():
                                                ngaythangnam("//*[text()='Ngày... tháng ... năm ...']")
                                            for cell in sh['K']:
                                                if cell.value is not None and str(cell.value) == taikhoanco_full:
                                                    click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                    continue
                                                    time.sleep(1.5)
                                                    click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                elif not off_gdv_var.get():
                                                    div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                    span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:4pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                    script = '\n                        var div = arguments[0];\n                        div.innerHTML = arguments[1] + div.innerHTML;\n                        '
                                                    driver.execute_script(script, div, span)

                                    if not off_day_var.get():
                                        ngaythangnam("//*[text()='Ngày... tháng ... năm ...']")
                                    for cell in sh['K']:
                                        if cell.value is not None and str(cell.value) == taikhoanco_full:
                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                            continue
                                            time.sleep(1.5)
                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                            time.sleep(0.5)
                                            click_dong = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                            time.sleep(0.5)
                                            WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                            time.sleep(2)
                                            driver.switch_to.parent_frame()
                                            continue
                                            if 'Giấy rút dự toán Ngân sách Nhà nước(Nộp thuế)' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                                time.sleep(1)
                                                sotien = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:j_id__ctru480pc2'''))).text
                                                sotien = int(sotien.replace('.', ''))
                                                print('Số tiền:', sotien, type(sotien))
                                                so_ct = driver.find_element(By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl8''').text
                                                print('số chứng từ:', so_ct)
                                                scroller = driver.find_element(By.ID, 'j_id__ctru4:r1:0:t1::scroller')
                                                driver.execute_script('arguments[0].scrollLeft = arguments[0].scrollWidth;', scroller)
                                                click_in = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                                time.sleep(1)
                                                solan = 0
                                                tongsolan = 5
                                                if solan < tongsolan:
                                                    
                                                    try:
                                                        WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                        print('Đã lên iframe chứng từ in')
                                                        time.sleep(1)
                                                        WebDriverWait(driver, 50).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                        phuongthucThucChi = driver.find_element(By.XPATH, '//*[@id="div_print"]/div[1]/div[14]/span/span')
                                                        child_spans_thucchi = phuongthucThucChi.find_elements(By.XPATH, './/span')
                                                        phuongthucCK = driver.find_element(By.XPATH, '//*[@id="div_print"]/div[1]/div[17]/span/span')
                                                        child_spans_CK = phuongthucCK.find_elements(By.XPATH, './/span')
                                                        phuongthucTM = driver.find_element(By.XPATH, '//*[@id="div_print"]/div[1]/div[13]/span')
                                                        child_spans_tm = phuongthucTM.find_elements(By.XPATH, './/span')
                                                        sotientt_bangchu = '\n                        var element = document.evaluate("//*[contains(text(), \'Tổng số tiền thanh toán (ghi bằng chữ): \')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                        if (element) {\n                            return element.textContent;\n                        } else {\n                            return null;\n                        }\n                        '
                                                        sotientt_bangchu_full = driver.execute_script(sotientt_bangchu)
                                                        print(sotientt_bangchu_full)
                                                        script = '\n                        var element = document.evaluate("//*[contains(text(), \'Tại KBNN: \')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                        if (element) {\n                            return element.textContent;\n                        } else {\n                            return null;\n                        }\n                        '
                                                        tenkbnn = driver.execute_script(script)
                                                        tenkbnn = tenkbnn[10:]
                                                        print(tenkbnn)
                                                        taikhoandt = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[1]").text
                                                        sotaikhoandt = taikhoandt[11:15]
                                                        print(sotaikhoandt)
                                                        capns = taikhoandt[16:17]
                                                        print(capns)
                                                        qhns = taikhoandt[18:25]
                                                        print(qhns)
                                                        no_tk = driver.find_element(By.XPATH, "(//*[text()='Nợ tài khoản: '])[4]")
                                                        co_tk = driver.find_element(By.XPATH, "(//*[text()='Có tài khoản: '])[3]")
                                                        print(co_tk.text)
                                                        no_thue1 = driver.find_element(By.XPATH, "(//*[text()='Nợ tài khoản: '])[1]")
                                                        co_thue1 = driver.find_element(By.XPATH, "(//*[text()='Có tài khoản: '])[1]")
                                                        no_thue2 = driver.find_element(By.XPATH, "(//*[text()='Nợ tài khoản: '])[2]")
                                                        co_thue2 = driver.find_element(By.XPATH, "(//*[text()='Có tài khoản: '])[2]")
                                                        ma_DBHC = driver.find_element(By.XPATH, "(//*[text()='Mã địa bàn hành chính: '])[2]")
                                                        taikhoanco = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tài khoản:')])[2]").text
                                                        taikhoanco_full = taikhoanco[11:31]
                                                        sotaikhoanco = taikhoanco[11:15]
                                                        print(sotaikhoanco, taikhoanco_full)
                                                        tenkbnh = driver.find_element(By.XPATH, "(//*[contains(text(), 'Tại Kho bạc Nhà nước/ngân hàng:')])").text
                                                        tenkbnhdt = tenkbnh[32:].replace('\n', ' ')
                                                        print(len(tenkbnh))
                                                        print(tenkbnhdt)
                                                        tenkbhtthu = driver.find_element(By.XPATH, "//*[contains(text(), 'KBNN hạch toán khoản thu:')]").text
                                                        tenkbhtthu = tenkbhtthu[26:].replace('\n', ' ')
                                                        print(tenkbhtthu)
                                                    finally:
                                                        pass
                                                    except TimeoutException:
                                                        solan = solan + 1
                                                        print('Số lần lặp:', solan)
                                                    except NoSuchElementException:
                                                        solan = solan + 1
                                                        print('Số lần lặp:', solan)
                                                    continue
                                                    if sh1['G3'].value != 1:
                                                        maDBHC = None
                                                        for n in range(1, sh.max_row + 1):
                                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(qhns):
                                                                maDBHC = sh.cell(n, 5, **('row', 'column')).value
                                                                continue
                                                                if len(sotientt_bangchu_full) > 42:
                                                                    if tenkbhtthu == tenkbnn:
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3391'", co_thue1)
                                                                    elif None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(sh1['C'])):
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_thue1)
                                                                    else:
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_thue1)
                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 3391'", no_thue2)
                                                                    driver.execute_script("arguments[0].textContent = 'Có tài khoản: 7111'", co_thue2)
                                                                    if sotaikhoandt == '9523':
                                                                        if ('PGD số' in tenkbnhdt or 'KBNN Khu vực' in tenkbnhdt) and len(tenkbnh) > 32:
                                                                            if '-PGD số' in tenkbnn:
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                else:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            elif int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            elif int(capns) == 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_thue1)
                                                                            if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {sotaikhoanco}\'''', co_tk)
                                                                            elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_tk)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_tk)
                                                                        
                                                                    if sotaikhoandt == '9527':
                                                                        if ('PGD số' in tenkbnhdt or 'KBNN Khu vực' in tenkbnhdt) and len(tenkbnh) > 32:
                                                                            if '-PGD số' in tenkbnn:
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                else:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            elif int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            elif int(capns) == 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_thue1)
                                                                            if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {sotaikhoanco}\'''', co_tk)
                                                                            elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_tk)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_tk)
                                                                        
                                                                    if sotaikhoandt == '9523':
                                                                        if ('PGD số' not in tenkbnhdt or 'KBNN Khu vực' not in tenkbnhdt) and len(tenkbnh) > 32:
                                                                            if '-PGD số' in tenkbnn:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                else:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            elif sotien <= 500000000:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                            else:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH1}\'''', co_tk)
                                                                            if int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            elif int(capns) == 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_thue1)
                                                                        
                                                                    if sotaikhoandt == '9527':
                                                                        if ('PGD số' not in tenkbnhdt or 'KBNN Khu vực' not in tenkbnhdt) and len(tenkbnh) > 32:
                                                                            if '-PGD số' in tenkbnn:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                else:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            elif sotien <= 500000000:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH}\'''', co_tk)
                                                                            else:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tkNH1}\'''', co_tk)
                                                                            if int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            elif int(capns) == 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_thue1)
                                                                        
                                                                    if sotaikhoandt == '9523':
                                                                        if len(tenkbnh) == 32 or len(child_spans_tm) > 0:
                                                                            if '-PGD số' in tenkbnn:
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                elif int(capns) == 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                                if len(child_spans_thucchi) > 0:
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_thue1)
                                                                                else:
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_thue1)
                                                                            elif int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            if int(capns) == 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8113'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1513'", no_thue1)
                                                                        
                                                                    if sotaikhoandt == '9527':
                                                                        if len(tenkbnh) == 32 or len(child_spans_tm) > 0:
                                                                            if '-PGD số' in tenkbnn:
                                                                                if int(capns) < 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_DBHC)
                                                                                elif int(capns) == 4:
                                                                                    driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                                if len(child_spans_thucchi) > 0:
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_thue1)
                                                                                else:
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                                    driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_thue1)
                                                                            elif int(capns) < 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_DBHC)
                                                                            elif int(capns) == 3:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_DBHC)
                                                                            if int(capns) == 4:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_DBHC)
                                                                            if len(child_spans_tmnh) > 0:
                                                                                driver.execute_script(f'''arguments[0].textContent = \'Có tài khoản: {tmNH}\'''', co_tk)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 1112'", co_tk)
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 8123'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_tk)
                                                                                driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 1523'", no_thue1)
                                                                        elif tenkbhtthu == tenkbnn:
                                                                            driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3391'", co_thue1)
                                                                        elif None((lambda .0 = None: pass  # DECOMPILE FAILED: <genexpr>
)(sh1['C'])):
                                                                            driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3853'", co_thue1)
                                                                        else:
                                                                            driver.execute_script("arguments[0].textContent = 'Có tài khoản: 3863'", co_thue1)
                                                                        driver.execute_script("arguments[0].textContent = 'Nợ tài khoản: 3391'", no_thue2)
                                                                        driver.execute_script("arguments[0].textContent = 'Có tài khoản: 7111'", co_thue2)
                                                                        if sotaikhoandt == '9523':
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 8113'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 1513'", no_thue1)
                                                                        elif sotaikhoandt == '9527':
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 8123'", no_thue1)
                                                                            else:
                                                                                driver.execute_script("arguments[0].textContent = 'Có tài khoản: 1523'", no_thue1)
                                                        if not off_gdv_var.get():
                                                            div = driver.find_element(By.XPATH, '//*[@class="jrPage"][1]')
                                                            span = f'''<span style="position:absolute;text-align: right; font-family: Arial; color: #000000; font-size:9pt; font-weight: bold; left:20pt;top:4pt;width:555pt;height:13pt;">Số C.từ: {so_ct} __AP(GL):{magdv}</span>'''
                                                            script = '\n                        var div = arguments[0];\n                        div.innerHTML = arguments[1] + div.innerHTML;\n                        '
                                                            driver.execute_script(script, div, span)
                                                        if not off_day_var.get():
                                                            ngaythangnam("//*[text()='Ngày... tháng ... năm ...']")
                                                        time.sleep(2)
                                                        if sh1['G2'].value == 1:
                                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                        time.sleep(1)
                                                        click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                    elif not off_day_var.get():
                                                        ngaythangnam("//*[text()='Ngày... tháng ... năm ...']")

                                                time.sleep(2)
                                                if sh1['G2'].value == 1:
                                                    click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                time.sleep(1)
                                                click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                time.sleep(0.5)
                                                click_dong = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                                time.sleep(0.5)
                                                WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                                time.sleep(2)
                                                driver.switch_to.parent_frame()
                                                continue
                                if 'Giấy nộp trả kinh phí' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                    click_in = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                    time.sleep(2)
                                    solan = 0
                                    tongsolan = 5
                                    if solan < tongsolan:
                                        
                                        try:
                                            WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                            print('Đã lên iframe chứng từ in')
                                            time.sleep(3 + solan * 2)
                                            WebDriverWait(driver, 50).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                            phuongthucTM = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[1]/span/span')
                                            child_spans_tm = phuongthucTM.find_elements(By.XPATH, './/span')
                                            phuongthucThucChi = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[25]/span/span')
                                            child_spans_thucchi = phuongthucThucChi.find_elements(By.XPATH, './/span')
                                            script = '\n                        var element = document.evaluate("//*[contains(text(), \'Tại KBNN: \')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                        if (element) {\n                            return element.textContent;\n                        } else {\n                            return null;\n                        }\n                        '
                                            tenkbnn = driver.execute_script(script)
                                            tenkbnn = tenkbnn[10:]
                                            print(tenkbnn)
                                            namns_full = driver.find_element(By.XPATH, "//*[contains(text(), 'Năm NS: ')]").text
                                            namns = namns_full[8:12]
                                            print(namns)
                                            namkhv = driver.find_element(By.XPATH, '//*[@id="div_print"]/div/div[39]/div[13]/div/span/span/span').text
                                            print(namkhv)
                                            taikhoandt = driver.find_element(By.XPATH, "//*[contains(text(), 'Tài khoản: ')]").text
                                            sotaikhoandt = taikhoandt[11:15]
                                            print(sotaikhoandt)
                                            capns = taikhoandt[16:17]
                                            print(capns)
                                            qhns = taikhoandt[18:25]
                                            print(qhns)
                                            trichtaikhoan = driver.find_element(By.XPATH, "//*[contains(text(), 'trích tài khoản: ')]").text
                                            trichsotaikhoan = trichtaikhoan[17:21]
                                            print(trichsotaikhoan)
                                            no_tk = driver.find_element(By.XPATH, "(//*[text()='1. Nợ TK: '])")
                                            co_tk = driver.find_element(By.XPATH, "(//*[contains(text(),' Có TK: ')])[1]")
                                            print(co_tk.text)
                                            no_tk1 = driver.find_element(By.XPATH, "(//*[text()='2. Nợ TK: '])")
                                            co_tk1 = driver.find_element(By.XPATH, "(//*[contains(text(),' Có TK: ')])[2]")
                                            ma_DBHC = driver.find_element(By.XPATH, "(//*[text()='Mã ĐBHC: '])")
                                        finally:
                                            pass
                                        except TimeoutException:
                                            solan = solan + 1
                                            print('Số lần lặp:', solan)
                                        except NoSuchElementException:
                                            solan = solan + 1
                                            print('Số lần lặp:', solan)
                                        continue
                                        if sh1['G3'].value != 1:
                                            maDBHC = None
                                            for n in range(1, sh.max_row + 1):
                                                if str(sh.cell(n, 4, **('row', 'column')).value) == str(qhns):
                                                    maDBHC = sh.cell(n, 5, **('row', 'column')).value
                                                    continue
                                                    if sotaikhoandt == '9523':
                                                        if namns == namkhv:
                                                            if len(child_spans_thucchi) > 0:
                                                                driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 8113';", co_tk)
                                                            else:
                                                                driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 1513';", co_tk)
                                                        else:
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 3391';", co_tk)
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 3391';", no_tk1)
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 7111';", co_tk1)
                                                        if '-PGD số' in tenkbnn:
                                                            if int(capns) < 4:
                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBH}\';''', ma_DBHC)
                                                            elif maDBHC is None:
                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                return None
                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBHC}\';''', ma_DBHC)
                                                        elif int(capns) < 3:
                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBtinh}\';''', ma_DBHC)
                                                        elif int(capns) == 3:
                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBthanhpho}\';''', ma_DBHC)
                                                        elif int(capns) == 4:
                                                            if maDBHC is None:
                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                return None
                                                            None.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBHC}\';''', ma_DBHC)
                                                        if len(child_spans_tm) > 0:
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 1112';", no_tk)
                                                        elif trichsotaikhoan == '9523':
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 8113';", no_tk)
                                                        elif trichsotaikhoan == '9527':
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 8123';", no_tk)
                                                        else:
                                                            driver.execute_script(f'''arguments[0].textContent = \'1. Nợ TK: {trichsotaikhoan}\';''', no_tk)
                                                    elif sotaikhoandt == '9527':
                                                        if namns == namkhv:
                                                            if len(child_spans_thucchi) > 0:
                                                                driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 8123';", co_tk)
                                                            else:
                                                                driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 1523';", co_tk)
                                                        else:
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 3391';", co_tk)
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 3391';", no_tk1)
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 7111';", co_tk1)
                                                        if '-PGD số' in tenkbnn:
                                                            if int(capns) < 4:
                                                                driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBH}\';''', ma_DBHC)
                                                            elif maDBHC is None:
                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                return None
                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBHC}\';''', ma_DBHC)
                                                        elif int(capns) < 3:
                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBtinh}\';''', ma_DBHC)
                                                        elif int(capns) == 3:
                                                            driver.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBthanhpho}\';''', ma_DBHC)
                                                        elif int(capns) == 4:
                                                            if maDBHC is None:
                                                                print('Kiểm tra lại mã địa bàn trong file excel')
                                                                thongbaomaNH('Kiểm tra lại mã địa bàn xã trong file excel STK-MaNH.xlsx, mã địa bàn xã không ứng với mã QHNS xã này')
                                                                return None
                                                            None.execute_script(f'''arguments[0].textContent = \'Mã ĐBHC: {maDBHC}\';''', ma_DBHC)
                                                        if len(child_spans_tm) > 0:
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 1112';", no_tk)
                                                        elif trichsotaikhoan == '9523':
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 8113';", no_tk)
                                                        elif trichsotaikhoan == '9527':
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 8123';", no_tk)
                                                        else:
                                                            driver.execute_script(f'''arguments[0].textContent = \'1. Nợ TK: {trichsotaikhoan}\';''', no_tk)
                                                    elif sotaikhoandt[0] == '3':
                                                        if namns == namkhv:
                                                            driver.execute_script(f'''arguments[0].style.whiteSpace = \'pre-wrap\'; arguments[0].innerHTML = \'    Có TK: {sotaikhoandt}\';''', co_tk)
                                                        else:
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 3391';", co_tk)
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 3391';", no_tk1)
                                                            driver.execute_script("arguments[0].style.whiteSpace = 'pre-wrap'; arguments[0].innerHTML = '    Có TK: 7111';", co_tk1)
                                                        if len(child_spans_tm) > 0:
                                                            driver.execute_script("arguments[0].textContent = '1. Nợ TK: 1112';", no_tk)
                                                        else:
                                                            driver.execute_script(f'''arguments[0].textContent = \'1. Nợ TK: {trichsotaikhoan}\'''', no_tk)
                                            if not off_day_var.get():
                                                ngaythangnam('//*[@id="div_print"]/div/div[64]/span/span/span')
                                            time.sleep(3)
                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                        elif not off_day_var.get():
                                            ngaythangnam('//*[@id="div_print"]/div/div[64]/span/span/span')

                                    time.sleep(3)
                                    click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                    time.sleep(0.5)
                                    click_dong = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                    WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                    time.sleep(2)
                                    driver.switch_to.parent_frame()
                                    continue
                                if 'Giấy rút vốn đầu tư' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                    time.sleep(1)
                                    sotien = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:j_id__ctru480pc2'''))).text
                                    sotien = int(sotien.replace('.', ''))
                                    print('Số tiền:', sotien, type(sotien))
                                    so_ct = driver.find_element(By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl8''').text
                                    print('số chứng từ:', so_ct)
                                    click_in = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                    time.sleep(2)
                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    time.sleep(3)
                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                    if sh1['G3'].value != 1:
                                        tenkbnn = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '//*[@id="div_print"]/div/div[3]/span/span/span'))).text
                                        tenkbnn = tenkbnn[35:]
                                        print(tenkbnn)
                                        phuongthucThucChi = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '//*[@id="div_print"]/div/div[8]/span/span')))
                                        child_spans_thucchi = phuongthucThucChi.find_elements(By.XPATH, './/span')
                                        phuongthucTMNH = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '//*[@id="div_print"]/div/div[15]/span/span')))
                                        child_spans_tmnh = phuongthucTMNH.find_elements(By.XPATH, './/span')
                                        taikhoandt = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="div_print"]/div/div[20]/span/span/span'))).text
                                        sotaikhoandt_full = taikhoandt[11:]
                                        sotaikhoandt = taikhoandt[11:15]
                                        print(sotaikhoandt)
                                        capns = taikhoandt[16:17]
                                        print(capns)
                                        qhns = taikhoandt[18:25]
                                        print(qhns)
                                        for n in range(1, sh.max_row + 1):
                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(qhns):
                                                maDBHC = sh.cell(n, 5, **('row', 'column')).value
                                                continue
                                                taikhoanco = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '//*[@id="div_print"]/div/div[63]/span/span/span'))).text
                                                sotaikhoanco = taikhoanco[11:15]
                                                print(sotaikhoanco)
                                                tenkbnh = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '//*[@id="div_print"]/div/div[60]/span/span/span'))).text
                                                tenkbnhdt = tenkbnh[40:].replace('\n', ' ')
                                                print(len(tenkbnh))
                                                print(tenkbnhdt)
                                                if not off_gdv_var.get():
                                                    div = driver.find_element(By.CSS_SELECTOR, '#div_print > div')
                                                    driver.execute_script("arguments[0].style.height = '12px';arguments[0].style.textAlign = 'right'", div)
                                                    sohs_ct = f'''<div><span style="font-size: 12px; font-family: Arial;font-weight: bold; textAlign = right">  Số C.từ: {so_ct} ____AP(GL):{magdv}</span></div>'''
                                                    driver.execute_script("arguments[0].insertAdjacentHTML('beforeend', arguments[1])", div, sohs_ct)
                                        if sotaikhoandt != '9552' and sotaikhoandt != '9527' and sotaikhoandt != '9523' and len(tenkbnh) == 14:
                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(41) > span > span > span\').innerHTML = \'Nợ TK: {sotaikhoandt}\'''')
                                            if len(child_spans_tmnh) > 0:
                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                driver.implicitly_wait(1)
                                            else:
                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                driver.implicitly_wait(1)
                                        elif sotaikhoandt != '9552' and sotaikhoandt != '9527' and sotaikhoandt != '9523' and 'PGD số' in tenkbnhdt and len(tenkbnh) > 14:
                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(41) > span > span > span\').innerHTML = \'Nợ TK: {sotaikhoandt}\'''')
                                            if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {sotaikhoanco}\'''')
                                                driver.implicitly_wait(1)
                                            elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3853'")
                                                driver.implicitly_wait(1)
                                            else:
                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3863'")
                                                driver.implicitly_wait(1)
                                        elif sotaikhoandt != '9552' and sotaikhoandt != '9527' and sotaikhoandt != '9523' and 'PGD số' not in tenkbnhdt and len(tenkbnh) > 14:
                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(41) > span > span > span\').innerHTML = \'Nợ TK: {sotaikhoandt}\'''')
                                            if '-PGD số' in tenkbnn:
                                                if sotien <= 500000000:
                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                else:
                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                            else:
                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                            driver.implicitly_wait(1)
                                        elif sotaikhoandt == '9527':
                                            if ('PGD số' in tenkbnhdt or 'KBNN Khu vực' in tenkbnhdt) and len(tenkbnh) > 14:
                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                if int(capns) < 4:
                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                    driver.implicitly_wait(1)
                                                else:
                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                    driver.implicitly_wait(1)
                                                if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {sotaikhoanco}\'''')
                                                elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3853'")
                                                    driver.implicitly_wait(1)
                                                else:
                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3863'")
                                                    driver.implicitly_wait(1)
                                            elif sotaikhoandt == '9527':
                                                if ('PGD số' not in tenkbnhdt or 'KBNN Khu vực' not in tenkbnhdt) and len(tenkbnh) > 14:
                                                    if int(capns) < 4:
                                                        if '-PGD số' in tenkbnn:
                                                            if sotien <= 500000000:
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                            else:
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                                        else:
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                        if len(child_spans_thucchi) > 0:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                            driver.implicitly_wait(1)
                                                        else:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1523'")
                                                            driver.implicitly_wait(1)
                                                    elif '-PGD số' in tenkbnn:
                                                        if sotien <= 500000000:
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                        else:
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                                    else:
                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                    if len(child_spans_thucchi) > 0:
                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                        driver.implicitly_wait(1)
                                                    else:
                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1523'")
                                                        driver.implicitly_wait(1)
                                                elif sotaikhoandt == '9527' and len(tenkbnh) == 14:
                                                    if int(capns) < 4:
                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                        if len(child_spans_tmnh) > 0:
                                                            if len(child_spans_thucchi) > 0:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                driver.implicitly_wait(1)
                                                            else:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1523'")
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                driver.implicitly_wait(1)
                                                        elif len(child_spans_thucchi) > 0:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                            driver.implicitly_wait(1)
                                                        else:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1523'")
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                            driver.implicitly_wait(1)
                                                    else:
                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                        if len(child_spans_tmnh) > 0:
                                                            if len(child_spans_thucchi) > 0:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                driver.implicitly_wait(1)
                                                            else:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1523'")
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                driver.implicitly_wait(1)
                                                        elif len(child_spans_thucchi) > 0:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8123'")
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                            driver.implicitly_wait(1)
                                                        else:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1523'")
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                            driver.implicitly_wait(1)
                                                elif sotaikhoandt == '9523':
                                                    if ('PGD số' in tenkbnhdt or 'KBNN Khu vực' in tenkbnhdt) and len(tenkbnh) > 14:
                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                        if int(capns) < 4:
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                            driver.implicitly_wait(1)
                                                        else:
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                            driver.implicitly_wait(1)
                                                        if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {sotaikhoanco}\'''')
                                                        elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3853'")
                                                            driver.implicitly_wait(1)
                                                        else:
                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3863'")
                                                            driver.implicitly_wait(1)
                                                    elif sotaikhoandt == '9523':
                                                        if ('PGD số' not in tenkbnhdt or 'KBNN Khu vực' not in tenkbnhdt) and len(tenkbnh) > 14:
                                                            if int(capns) < 4:
                                                                if '-PGD số' in tenkbnn:
                                                                    if sotien <= 500000000:
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                    else:
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                                                else:
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                                if len(child_spans_thucchi) > 0:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                                    driver.implicitly_wait(1)
                                                                else:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1513'")
                                                                    driver.implicitly_wait(1)
                                                            elif '-PGD số' in tenkbnn:
                                                                if sotien <= 500000000:
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                else:
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                                            else:
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                            if len(child_spans_thucchi) > 0:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                                driver.implicitly_wait(1)
                                                            else:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1513'")
                                                                driver.implicitly_wait(1)
                                                        elif sotaikhoandt == '9523' and len(tenkbnh) == 14:
                                                            if int(capns) < 4:
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                                if len(child_spans_tmnh) > 0:
                                                                    if len(child_spans_thucchi) > 0:
                                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                        driver.implicitly_wait(1)
                                                                    else:
                                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1513'")
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                        driver.implicitly_wait(1)
                                                                elif len(child_spans_thucchi) > 0:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                    driver.implicitly_wait(1)
                                                                else:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1513'")
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                    driver.implicitly_wait(1)
                                                            else:
                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                                if len(child_spans_tmnh) > 0:
                                                                    if len(child_spans_thucchi) > 0:
                                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                        driver.implicitly_wait(1)
                                                                    else:
                                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1513'")
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                        driver.implicitly_wait(1)
                                                                elif len(child_spans_thucchi) > 0:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8113'")
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                    driver.implicitly_wait(1)
                                                                else:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1513'")
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                    driver.implicitly_wait(1)
                                                        elif sotaikhoandt == '9552':
                                                            if ('PGD số' in tenkbnhdt or 'KBNN Khu vực' in tenkbnhdt) and len(tenkbnh) > 14:
                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                if int(capns) < 4:
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                                    driver.implicitly_wait(1)
                                                                else:
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                                    driver.implicitly_wait(1)
                                                                if clean_string(tenkbnhdt) == clean_string(tenkbnn):
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {sotaikhoanco}\'''')
                                                                elif None((lambda .0 = None: for cell in .0:
if cell.value is not None or cell.value:
passclean_string(cell.value) == clean_string(tenkbnhdt))(sh1['C'])):
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3853'")
                                                                    driver.implicitly_wait(1)
                                                                else:
                                                                    driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 3863'")
                                                                    driver.implicitly_wait(1)
                                                            elif sotaikhoandt == '9552':
                                                                if ('PGD số' not in tenkbnhdt or 'KBNN Khu vực' not in tenkbnhdt) and len(tenkbnh) > 14:
                                                                    if int(capns) < 4:
                                                                        if '-PGD số' in tenkbnn:
                                                                            if sotien <= 500000000:
                                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                            else:
                                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                                                        else:
                                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                                        if len(child_spans_thucchi) > 0:
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                            driver.implicitly_wait(1)
                                                                        else:
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1713'")
                                                                            driver.implicitly_wait(1)
                                                                    elif '-PGD số' in tenkbnn:
                                                                        if sotien <= 500000000:
                                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                        else:
                                                                            driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH1}\'''')
                                                                    else:
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tkNH}\'''')
                                                                    driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                                    if len(child_spans_thucchi) > 0:
                                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                        driver.implicitly_wait(1)
                                                                    else:
                                                                        driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1713'")
                                                                        driver.implicitly_wait(1)
                                                                elif sotaikhoandt == '9552' and len(tenkbnh) == 14:
                                                                    if int(capns) < 4:
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBH}\'''')
                                                                        if len(child_spans_tmnh) > 0:
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                                driver.implicitly_wait(1)
                                                                            else:
                                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1713'")
                                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                                driver.implicitly_wait(1)
                                                                        elif len(child_spans_thucchi) > 0:
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                            driver.implicitly_wait(1)
                                                                        else:
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1713'")
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                            driver.implicitly_wait(1)
                                                                    else:
                                                                        driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(84) > span > span > span\').innerHTML = \'Mã ĐBHC: {maDBHC}\'''')
                                                                        if len(child_spans_tmnh) > 0:
                                                                            if len(child_spans_thucchi) > 0:
                                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                                driver.implicitly_wait(1)
                                                                            else:
                                                                                driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1713'")
                                                                                driver.execute_script(f'''document.querySelector(\'#div_print > div > div:nth-child(45) > span > span > span\').innerHTML = \'Có TK: {tmNH}\'''')
                                                                                driver.implicitly_wait(1)
                                                                        elif len(child_spans_thucchi) > 0:
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 8211'")
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                            driver.implicitly_wait(1)
                                                                        else:
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(41) > span > span > span').innerHTML = 'Nợ TK: 1713'")
                                                                            driver.execute_script("document.querySelector('#div_print > div > div:nth-child(45) > span > span > span').innerHTML = 'Có TK: 1112'")
                                                                            driver.implicitly_wait(1)
                                        if not off_day_var.get():
                                            ngaythangnam("//*[text()='Ngày... tháng ... năm ...']")
                                        for cell in sh['K']:
                                            if cell.value is not None and str(cell.value) == sotaikhoandt_full:
                                                click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                                continue
                                                time.sleep(3)
                                                click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                            elif not off_day_var.get():
                                                ngaythangnam("//*[text()='Ngày... tháng ... năm ...']")
                                    for cell in sh['K']:
                                        if cell.value is not None and str(cell.value) == sotaikhoandt_full:
                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                            continue
                                            time.sleep(3)
                                            click_in = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                            click_dong = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                            WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                            time.sleep(2)
                                            driver.switch_to.parent_frame()
                                            continue
                                            if 'Bảng thanh toán lương cho đối tượng thụ hưởng' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                                if on_bk_var.get():
                                                    time.sleep(2)
                                                    click_in = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                                    time.sleep(2)
                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                    time.sleep(3)
                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                    click_pdf = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb4"]/a'))).click()
                                                    time.sleep(3)
                                                    click_dong = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                                    WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                                    time.sleep(2)
                                                    driver.switch_to.parent_frame()
                                                    downloads_folder = Path(os.environ['USERPROFILE']) / 'Downloads'
                                                    pdf_files = list(downloads_folder.glob('*.pdf'))
                                                    if pdf_files:
                                                        latest_pdf = max(pdf_files, (lambda f: f.stat().st_mtime), **('key',))
                                                        file_path = str(latest_pdf)
                                                        os.startfile(file_path, 'print')
                                                        print('Đã in xong:', file_path)
                                                    else:
                                                        print('Không tìm thấy file PDF trong thư mục Downloads.')
                                                
                                                continue
                                if 'Giấy đề nghị thanh toán tạm ứng' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                    click_in = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                    time.sleep(2)
                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    time.sleep(3)
                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                    if sh1['G3'].value != 1:
                                        tenkbnn = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Tại KBNN:')]"))).text
                                        tenkbnn = tenkbnn[10:]
                                        print(tenkbnn)
                                        taikhoandt = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Tài khoản:')]"))).text
                                        sotaikhoandt = taikhoandt[11:15]
                                        print(sotaikhoandt)
                                        capns = taikhoandt[16:17]
                                        print(capns)
                                        qhns = taikhoandt[18:25]
                                        print(qhns)
                                        no_tk = driver.find_element(By.XPATH, "(//*[text()='Nợ TK: '])")
                                        co_tk = driver.find_element(By.XPATH, "(//*[text()='Có TK: '])")
                                        ma_dbhc = driver.find_element(By.XPATH, "(//*[text()='Mã địa bàn hành chính: '])")
                                        for n in range(1, sh.max_row + 1):
                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(qhns):
                                                maDBHC = sh.cell(n, 5, **('row', 'column')).value
                                                continue
                                                if sotaikhoandt == '9523' and '-PGD số' in tenkbnn:
                                                    driver.execute_script("arguments[0].textContent = 'Nợ TK: 8113';", no_tk)
                                                    driver.execute_script("arguments[0].textContent = 'Có TK: 1513';", co_tk)
                                                    if int(capns) < 4:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_dbhc)
                                                    else:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_dbhc)
                                                elif sotaikhoandt == '9527' and '-PGD số' in tenkbnn:
                                                    if int(capns) < 4:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBH}\';''', ma_dbhc)
                                                    else:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_dbhc)
                                                    driver.execute_script("arguments[0].textContent = 'Nợ TK: 8123';", no_tk)
                                                    driver.execute_script("arguments[0].textContent = 'Có TK: 1523';", co_tk)
                                                elif sotaikhoandt == '9523' and '-PGD số' not in tenkbnn:
                                                    if int(capns) < 3:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_dbhc)
                                                    elif int(capns) == 3:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_dbhc)
                                                    elif int(capns) == 4:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_dbhc)
                                                    driver.execute_script("arguments[0].textContent = 'Nợ TK: 8113';", no_tk)
                                                    driver.execute_script("arguments[0].textContent = 'Có TK: 1513';", co_tk)
                                                elif sotaikhoandt == '9527' and '-PGD số' not in tenkbnn:
                                                    if int(capns) < 3:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBtinh}\';''', ma_dbhc)
                                                    elif int(capns) == 3:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBthanhpho}\';''', ma_dbhc)
                                                    elif int(capns) == 4:
                                                        driver.execute_script(f'''arguments[0].textContent = \'Mã địa bàn hành chính: {maDBHC}\';''', ma_dbhc)
                                                    driver.execute_script("arguments[0].textContent = 'Nợ TK: 8113';", no_tk)
                                                    driver.execute_script("arguments[0].textContent = 'Có TK: 1513';", co_tk)
                                        if not off_day_var.get():
                                            ngaythangnam("//span[contains(translate(text(), ' ', ' '), 'Ngày  tháng  năm')]")
                                        time.sleep(5)
                                        click_in = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                    elif not off_day_var.get():
                                        ngaythangnam("//span[contains(translate(text(), ' ', ' '), 'Ngày  tháng  năm')]")
                                    time.sleep(5)
                                    click_in = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                    clickdong = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                    WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                    time.sleep(1)
                                    driver.switch_to.parent_frame()
                                else:
                                    print('bang ke')
                                    script = f'''\n                    var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                    var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                    var alertWidth = 200;\n                    var alertHeight = 120;\n                    var leftPosition = (screenWidth - alertWidth) / 2;\n                    var topPosition = (screenHeight - alertHeight) / 5;\n                    var alert = document.createElement(\'div\');\n                    alert.style.position = \'fixed\';\n                    alert.style.left = leftPosition + \'px\';\n                    alert.style.top = topPosition + \'px\';\n                    alert.style.width = alertWidth + \'px\';\n                    alert.style.height = alertHeight + \'px\';\n                    alert.style.backgroundColor = \'#FAFAD2\';\n                    alert.style.textAlign = \'center\';\n                    alert.style.paddingTop = \'16px\';\n                    alert.style.fontSize = \'18px\';\n                    alert.style.border = \'2px dashed red\';\n                    alert.style.zIndex = \'9999\';\n                    alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Mẫu chứng từ của hồ sơ: {mahs} này chưa có trong danh mục mẫu biểu trên dvc hoặc tool dvc chưa hỗ trợ in mẫu chứng từ này.</span>\';\n                    document.body.appendChild(alert);\n                    \n                '''
                                    driver.execute_script(script)
                                    driver.implicitly_wait(2)
                                continue
                                continue
                                if is_file_excel_available():
                                    wb_ds1 = load_workbook('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS1.xlsx')
                                    sh_ds1 = wb_ds1.active
                                    print('File DS1.xlsx tồn tại!')
                                    if sh_ds1['C1'].value != 1:
                                        data2 = get_google_sheet_data2()
                                        if data2:
                                            value_qc = data2[1][6]
                                            print('value QC:', value_qc, type(value_qc))
                                            if value_qc == 1:
                                                time_cho = quangcao_sp()
                                                time.sleep(int(time_cho) / 3 if time_cho else 0)
                                        else:
                                            decrypted = BytesIO()
                                            with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
                                                office_file = msoffcrypto.OfficeFile(file)
                                                office_file.load_key('kbcm@1234', **('password',))
                                                office_file.decrypt(decrypted)
                                                None(None, None, None)
                                            with None:
                                                if not None:
                                                    pass
                                            decrypted.seek(0)
                                            wb_ds = load_workbook(decrypted, True, **('data_only',))
                                            ws_ds = wb_ds['Sheet2']
                                            value_qc = ws_ds['G2'].value
                                            print('value QC:', value_qc, type(value_qc))
                                            if value_qc == 1:
                                                time_cho = quangcao_sp_excel()
                                                time.sleep(int(time_cho) / 3 if time_cho else 0)
                                    else:
                                        decrypted = BytesIO()
                                        with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
                                            office_file = msoffcrypto.OfficeFile(file)
                                            office_file.load_key('kbcm@1234', **('password',))
                                            office_file.decrypt(decrypted)
                                            None(None, None, None)
                                        with None:
                                            if not None:
                                                pass
                                        decrypted.seek(0)
                                        wb_ds = load_workbook(decrypted, True, **('data_only',))
                                        ws_ds = wb_ds['Sheet2']
                                        value_qc = ws_ds['G2'].value
                                        print('value QC:', value_qc, type(value_qc))
                                        if value_qc == 1:
                                            time_cho = quangcao_sp_excel()
                                            time.sleep(int(time_cho) / 3 if time_cho else 0)
                                else:
                                    data2 = get_google_sheet_data2()
                                    if data2:
                                        value_qc = data2[1][6]
                                        print('value QC:', value_qc, type(value_qc))
                                        time_cho = quangcao_sp()
                                        time.sleep(int(time_cho) / 3 if time_cho else 0)
                                return None



    
    def chuyen_vao_iframe_hieuchinh_c203(driver, timeout = (60,)):
        '''Vào đúng iframe C2-03 đang hiển thị và giữ context tại iframe đó.'''
        deadline = time.monotonic() + timeout
        if time.monotonic() < deadline:
            driver.switch_to.default_content()
            for frame in driver.find_elements(By.XPATH, "//iframe[@title='Content']"):
                
                try:
                    if not frame.is_displayed():
                        pass
                finally:
                    continue
                    driver.switch_to.frame(frame)
                    if driver.find_elements(By.ID, 'pc1:tblHTCT'):
                        pass
                    return True
                except (NoSuchElementException, StaleElementReferenceException):
                    pass
                continue
                time.sleep(0.25)
                continue
                driver.switch_to.default_content()
                return False


    
    def chuyen_vao_iframe_hieuchinh_ap_gl(driver, timeout = (60,)):
        '''Vào đúng iframe C2-03 đang hiển thị và giữ context tại iframe đó.'''
        deadline = time.monotonic() + timeout
        if time.monotonic() < deadline:
            driver.switch_to.default_content()
            for frame in driver.find_elements(By.XPATH, "//iframe[@title='Content']"):
                
                try:
                    if not frame.is_displayed():
                        pass
                finally:
                    continue
                    driver.switch_to.frame(frame)
                    if driver.find_elements(By.ID, 'pc1:tblHTCT_DVH'):
                        pass
                    return True
                except (NoSuchElementException, StaleElementReferenceException):
                    pass
                continue
                time.sleep(0.25)
                continue
                driver.switch_to.default_content()
                return False


    
    def xulyhs():
        wb = load_workbook('STK-maNH.xlsx')
        sh = wb.active
        wb1 = load_workbook('Ma-KB.xlsx')
        sh1 = wb1.active
        parts = []
        if denhs.get() and '/' in denhs.get():
            parts = denhs.get().split('/')
            starting_row = int(parts[0]) if parts[0].isdigit() else 0
            second_part = parts[1] if len(parts) > 1 else ''
        else:
            starting_row = 0
            second_part = denhs.get()
        print('trước /:', starting_row, 'sau /:', second_part)
        wait = WebDriverWait(driver, 50)
        for _ in range(int(second_part)):
            time.sleep(3)
            
            try:
                j = int(tuhs.get())
                if j > 0:
                    WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:pc1:t7:{j - 1}:j_id__ctru574pc2''')))
                    element_js_path = f'''document.querySelector("#j_id__ctru4\\\\:r1\\\\:0\\\\:pc1\\\\:t7\\\\:{j - 1}\\\\:j_id__ctru574pc2")'''
                    driver.execute_script(f'''{element_js_path}.click();''')
            finally:
                pass
            except ValueError:
                pass
            solan = 0
            tongsolan = 3
            if solan < tongsolan:
                
                try:
                    WebDriverWait(driver, 50).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                    tenKBA = driver.find_element(By.ID, 'j_id__ctru4:r1:0:it35::content').text
                    print(tenKBA)
                    tenUser = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'j_id__ctru4:pt_gl1'))).text[10:]
                    print(tenUser, type(tenUser))
                    mahs = driver.find_element(By.ID, 'j_id__ctru4:r1:0:pc1:t7:0:j_id__ctru578pc2').text
                    print('Mã HS: ', mahs)
                    time.sleep(2 + solan)
                    mahs_new = driver.find_element(By.ID, 'j_id__ctru4:r1:0:it18::content').text
                    print('Mã HS new: ', mahs_new)
                    sodong = len(driver.find_elements(By.XPATH, '//*[@id="j_id__ctru4:r1:0:t1::db"]/table/tbody/tr'))
                    print('số dòng:', sodong)
                    tenchungtu = driver.find_element(By.ID, 'j_id__ctru4:r1:0:t1:0:cl5').text
                    print('Tên chứng từ dòng đầu tiên: ', tenchungtu)
                    if sodong >= 1 and mahs == mahs_new:
                        pass
                finally:
                    pass
                solan = solan + 1
                continue
                except TimeoutException:
                    solan = solan + 1
                    print('Số lần lặp:', solan)
                except NoSuchElementException:
                    solan = solan + 1
                    print('Số lần lặp:', solan)
                continue
                for i in range(int(starting_row), int(sodong)):
                    time.sleep(1)
                    print('in dong', i)
                    if 'Giấy rút dự toán Ngân sách Nhà nước' == WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                        print('Tên chứng từ: ', WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text)
                        time.sleep(1)
                        click_hieuchinh = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb27'''))).click()
                        solan = 0
                        tongsolan = 5
                        if solan < tongsolan:
                            
                            try:
                                time.sleep(1 + solan)
                                WebDriverWait(driver, 50).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                time.sleep(2)
                                WebDriverWait(driver, 60).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                text = (lambda .0: [ div.text for div in .0 ])(driver.find_elements(By.ID, 'd1'))
                                sotaikhoan = driver.find_element(By.XPATH, "//*[text()='Tài khoản:']").text
                                print(sotaikhoan)
                                COA12 = driver.find_element(By.ID, 'pc1:tblHTCT_DVH:0:it7::content').text
                                print('12 mã COA:', COA12)
                                sodong = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                print('Số dòng:', sodong)
                                ma_cap = COA12[13:14]
                                print('mã cấp:', ma_cap)
                                ma_QHNS = COA12[15:22]
                                print('mã QHNS:', ma_QHNS)
                            finally:
                                pass
                            except NoSuchElementException:
                                solan = solan + 1
                                print('Số lần lặp:', solan)
                            except TimeoutException:
                                solan = solan + 1
                                print('Số lần lặp:', solan)
                            continue
                            maDBhuyen = sh.cell(2, 3, **('row', 'column')).value
                            maDBthanhpho = sh.cell(2, 8, **('row', 'column')).value
                            maDBtinh = sh.cell(2, 9, **('row', 'column')).value
                            if 'Số CKC, HĐK:' in text:
                                print('Chứng từ có CKC')
                                click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                solan = 0
                                tongsolan = 4
                                if solan < tongsolan:
                                    
                                    try:
                                        WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                        time.sleep(2 + solan)
                                        inputs = driver.find_element(By.TAG_NAME, 'input')
                                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                        time.sleep(1)
                                        time.sleep(1)
                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).click()
                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                    finally:
                                        pass
                                    except NoSuchElementException:
                                        solan = solan + 1
                                        print('Số lần lặp:', solan)
                                    except TimeoutException:
                                        solan = solan + 1
                                        print('Số lần lặp:', solan)
                                    continue
                                    if int(ma_cap) < 4:
                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                        click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                        time.sleep(2)
                                        driver.switch_to.parent_frame()
                                        click_luuhoanthien = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                        WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                        WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                        time.sleep(2)
                                        driver.switch_to.parent_frame()
                                        time.sleep(1)
                                    elif ma_cap == '4':
                                        maDBHC1 = None
                                        for n in range(1, sh.max_row + 1):
                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                continue
                                                if maDBHC1 is not None:
                                                    print(maDBHC1)
                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                    time.sleep(2)
                                                    driver.switch_to.parent_frame()
                                                    click_luuhoanthien = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                    WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                    WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                    time.sleep(2)
                                                    driver.switch_to.parent_frame()
                                                    time.sleep(1)
                                                else:
                                                    thongbaomaNH('Không tìm thấy mã địa bàn xã ứng với mã QHNS xã này trong file excel STK-MaNH.xlsx')
                                                    return None
                                                print('Chứng từ không có CKC')
                                                solan = 0
                                                tongsolan = 3
                                                if solan < tongsolan:
                                                    
                                                    try:
                                                        time.sleep(1)
                                                        phanhe = WebDriverWait(driver, 30).until(EC.visibility_of_element_located((By.ID, 'j_id__ctru53::content'))).text
                                                        print(phanhe)
                                                        phuongthucTT = Select(driver.find_element(By.ID, 'j_id__ctru56::content')).first_selected_option.text
                                                        print(phuongthucTT)
                                                        stk = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'it13::content'))).text
                                                        stk = stk.replace(' ', '').replace('.', '')
                                                        print('Số tài khoản:', stk)
                                                        tenKB = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'it12::content'))).text
                                                    finally:
                                                        pass
                                                    except TimeoutException:
                                                        solan = solan + 1
                                                        print('Số lần lặp:', solan)
                                                    except NoSuchElementException:
                                                        solan = solan + 1
                                                        print('Số lần lặp:', solan)
                                                    continue
                                                    if phanhe == 'AP' and len(stk) == 0 and phuongthucTT == 'Tiền mặt':
                                                        click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                        time.sleep(3)
                                                        solan = 0
                                                        tongsolan = 3
                                                        if solan < tongsolan:
                                                            
                                                            try:
                                                                WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                                time.sleep(2)
                                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                time.sleep(1)
                                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).click()
                                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                print('Đã click ô Mã ĐBHC')
                                                                print('Đã xóa mã ĐBHC')
                                                                time.sleep(1)
                                                                if int(ma_cap) < 3:
                                                                    if '-PGD số' not in tenKBA:
                                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                                    else:
                                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                                elif ma_cap == '3':
                                                                    if '-PGD số' not in tenKBA:
                                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                                    else:
                                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                                elif ma_cap == '4':
                                                                    for n in range(1, sh.max_row + 1):
                                                                        if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                                            maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                            print('Mã ĐB xã:', maDBHC1)
                                                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                                            continue
                                                                            time.sleep(1)
                                                                            if sh1['G5'].value == 1:
                                                                                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).click()
                                                                                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).clear()
                                                                                time.sleep(0.5)
                                                                                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).send_keys(sh1['I2'].value)
                                                                                time.sleep(0.5)
                                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                            driver.switch_to.parent_frame()
                                                                            print('Đã chuyển về frame hoàn thiện')
                                                                            time.sleep(1)
                                                            finally:
                                                                pass
                                                            except NoSuchElementException:
                                                                solan = solan + 1
                                                                print('Lần lặp:', solan)
                                                            except TimeoutException:
                                                                solan = solan + 1
                                                                print('Lần lặp:', solan)
                                                            continue
                                                            table1 = WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/form/span[1]/div[2]/div[2]/div/div[3]/div[2]/div/span/div/div[2]/div/div[2]/table')))
                                                            sodong = int(table1.get_attribute('_rowcount')) - 1
                                                            print('số dòng:', sodong)
                                                            print('pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong)))
                                                            if sodong == '0':
                                                                pass
                                                            elif int(sodong) > 0 and int(sodong) < 24 or sh1['G5'].value == 1:
                                                                data = get_google_sheet_data()
                                                                if data:
                                                                    valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                                    if tenUser not in valid_tenUser:
                                                                        script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                                        driver.execute_script(script)
                                                                        driver.implicitly_wait(2)
                                                                        print('Không tìm thấy tên trong danh sách')
                                                                        return None
                                                                    time_cho = None()
                                                                time.sleep(int(time_cho) if time_cho else 0)
                                                                for k in range(1, int(sodong) + 1):
                                                                    click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                                    WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                    print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                    time.sleep(1)
                                                                    actions = ActionChains(driver)
                                                                    actions.send_keys(Keys.TAB).perform()
                                                                    actions.send_keys(Keys.TAB).perform()
                                                                    actions.send_keys(sh1['I2'].value).perform()
                                                                    actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                                    driver.switch_to.parent_frame()
                                                                    print('Đã chuyển về frame hoàn thiện')
                                                                    time.sleep(1)
                                                            if int(sodong) >= 24 and sh1['G5'].value == 1:
                                                                data = get_google_sheet_data()
                                                                if data:
                                                                    valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                                    if tenUser not in valid_tenUser:
                                                                        script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                                        driver.execute_script(script)
                                                                        driver.implicitly_wait(2)
                                                                        print('Không tìm thấy tên trong danh sách')
                                                                        return None
                                                                    time_cho = None()
                                                                time.sleep(int(time_cho) if time_cho else 0)
                                                                for k in range(1, int(sodong) + 1):
                                                                    button_coa = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4''')))
                                                                    actions = ActionChains(driver)
                                                                    driver.execute_script('arguments[0].scrollIntoView();', button_coa)
                                                                    click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                                    WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                    print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                    time.sleep(1)
                                                                    actions = ActionChains(driver)
                                                                    actions.send_keys(Keys.TAB).perform()
                                                                    actions.send_keys(Keys.TAB).perform()
                                                                    actions.send_keys(sh1['I2'].value).perform()
                                                                    time.sleep(0.5)
                                                                    actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                                    driver.switch_to.parent_frame()
                                                                    print('Đã chuyển về frame hoàn thiện')
                                                                    time.sleep(1.3)
                                                                    scroll_script = f'''\n                                    var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                    if (scroller) {{\n                                        scroller.scrollTop += {3};\n                                    }} else {{\n                                        console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                    }}\n                                    '''
                                                                    driver.execute_script(scroll_script)
                                                                    time.sleep(1)
                                                                    if k == 24:
                                                                        scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {300};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                                        driver.execute_script(scroll_script)
                                                                        time.sleep(1)
                                                                    elif k == 49:
                                                                        scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {500};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                                        driver.execute_script(scroll_script)
                                                                        time.sleep(1)
                                                                        continue
                                                                    click_luuhoanthien = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                                    print('Đã click Lưu hoàn thiện')
                                                                    WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                    WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                    time.sleep(2)
                                                                    driver.switch_to.parent_frame()
                                                                    time.sleep(1)
                                                                if phanhe == 'AP' and len(stk) == 0 and phuongthucTT == 'Điện tử':
                                                                    time.sleep(0.3)
                                                                    if '-PGD' not in tenKBA:
                                                                        pass
                                                                    else:
                                                                        sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru65::content"]'))
                                                                        if sh1['H3'].value is None:
                                                                            thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp tiền mặt đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                                            return None
                                                                        sel.select_by_visible_text(sh1['H3'].value)
                                                                else:
                                                                    except NoSuchElementException:
                                                                        thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp tiền mặt đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                                        return None


                                        sel.select_by_visible_text(sh1['H3'].value)
                                        click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                        time.sleep(3)
                                        solan = 0
                                        tongsolan = 3
                                        if solan < tongsolan:
                                            
                                            try:
                                                WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                time.sleep(2)
                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                time.sleep(1.5)
                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).click()
                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                print('Đã click ô Mã ĐBHC')
                                                print('Đã xóa mã ĐBHC')
                                                time.sleep(1)
                                                if int(ma_cap) < 3:
                                                    if '-PGD số' not in tenKBA:
                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                    else:
                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                elif ma_cap == '3':
                                                    if '-PGD số' not in tenKBA:
                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                    else:
                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                elif ma_cap == '4':
                                                    for n in range(1, sh.max_row + 1):
                                                        if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                            maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                            print('Mã ĐB xã:', maDBHC1)
                                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                            continue
                                                            time.sleep(1)
                                                            print('G5:', sh1['G5'].value)
                                                            if sh1['G5'].value == 1:
                                                                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).click()
                                                                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).clear()
                                                                time.sleep(0.5)
                                                                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).send_keys(sh1['I2'].value)
                                                                time.sleep(0.5)
                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                            driver.switch_to.parent_frame()
                                                            print('Đã chuyển về frame hoàn thiện')
                                                            time.sleep(1)
                                            finally:
                                                pass
                                            except NoSuchElementException:
                                                solan = solan + 1
                                                print('Lần lặp:', solan)
                                            except TimeoutException:
                                                solan = solan + 1
                                                print('Lần lặp:', solan)
                                            continue
                                            table1 = WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/form/span[1]/div[2]/div[2]/div/div[3]/div[2]/div/span/div/div[2]/div/div[2]/table')))
                                            sodong = int(table1.get_attribute('_rowcount')) - 1
                                            print('số dòng:', sodong)
                                            print('pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong)))
                                            if sodong == '0':
                                                pass
                                            elif int(sodong) > 0 and int(sodong) < 24 or sh1['G5'].value == 1:
                                                data = get_google_sheet_data()
                                                if data:
                                                    valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                    if tenUser not in valid_tenUser:
                                                        script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                        driver.execute_script(script)
                                                        driver.implicitly_wait(2)
                                                        print('Không tìm thấy tên trong danh sách')
                                                        return None
                                                    time_cho = None()
                                                time.sleep(int(time_cho) if time_cho else 0)
                                                for k in range(1, int(sodong) + 1):
                                                    click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                    WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                    print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                    time.sleep(1)
                                                    actions = ActionChains(driver)
                                                    actions.send_keys(Keys.TAB).perform()
                                                    actions.send_keys(Keys.TAB).perform()
                                                    actions.send_keys(sh1['I2'].value).perform()
                                                    actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                    driver.switch_to.parent_frame()
                                                    print('Đã chuyển về frame hoàn thiện')
                                                    time.sleep(1)
                                            if int(sodong) >= 24 and sh1['G5'].value == 1:
                                                data = get_google_sheet_data()
                                                if data:
                                                    valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                    if tenUser not in valid_tenUser:
                                                        script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                        driver.execute_script(script)
                                                        driver.implicitly_wait(2)
                                                        print('Không tìm thấy tên trong danh sách')
                                                        return None
                                                    time_cho = None()
                                                time.sleep(int(time_cho) if time_cho else 0)
                                                for k in range(1, int(sodong) + 1):
                                                    button_coa = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4''')))
                                                    actions = ActionChains(driver)
                                                    driver.execute_script('arguments[0].scrollIntoView();', button_coa)
                                                    click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                    WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                    print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                    time.sleep(1)
                                                    actions = ActionChains(driver)
                                                    actions.send_keys(Keys.TAB).perform()
                                                    actions.send_keys(Keys.TAB).perform()
                                                    actions.send_keys(sh1['I2'].value).perform()
                                                    time.sleep(0.5)
                                                    actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                    driver.switch_to.parent_frame()
                                                    print('Đã chuyển về frame hoàn thiện')
                                                    time.sleep(1.3)
                                                    scroll_script = f'''\n                                    var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                    if (scroller) {{\n                                        scroller.scrollTop += {3};\n                                    }} else {{\n                                        console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                    }}\n                                    '''
                                                    driver.execute_script(scroll_script)
                                                    time.sleep(1)
                                                    if k == 24:
                                                        scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {300};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                        driver.execute_script(scroll_script)
                                                        time.sleep(1)
                                                    elif k == 49:
                                                        scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {500};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                        driver.execute_script(scroll_script)
                                                        time.sleep(1)
                                                        continue
                                                    click_luuhoanthien = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                    print('Đã click Lưu hoàn thiện')
                                                    WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                    WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                    time.sleep(2)
                                                    driver.switch_to.parent_frame()
                                                    time.sleep(1)
                                                if phanhe == 'AP' and len(stk) > 0:
                                                    time.sleep(0.3)
                                                    if '-PGD số' not in tenKBA:
                                                        pass
                                                    else:
                                                        sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru65::content"]'))
                                                        if sh1['H2'].value is None:
                                                            thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp chuyển khoản đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                            return None
                                                        sel.select_by_visible_text(sh1['H2'].value)
                                                else:
                                                    except NoSuchElementException:
                                                        thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp chuyển khoản đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                        return None

                                        sel.select_by_visible_text(sh1['H2'].value)
                                        
                                        try:
                                            stk1 = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'it27::content'))).text
                                        finally:
                                            pass
                                        except StaleElementReferenceException:
                                            print('Gặp lỗi StaleElementReferenceException, đang thử lại...')
                                            stk1 = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'it27::content'))).text
                                        if len(stk1) > 0:
                                            pass
                                        elif len(stk1) == 0:
                                            tim_thay = False
                                            masoNH = (lambda .0: pass# WARNING: Decompyle incomplete
)(sh.iter_rows())
                                            if str(stk) in masoNH:
                                                print(masoNH[stk])
                                                ma_ngan_hang = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='it27::content']")))
                                                xoa_maNH = ma_ngan_hang.clear()
                                                type_slowly(ma_ngan_hang, masoNH[stk])
                                                time.sleep(1)
                                                tim_thay = True
                                            else:
                                                thongbaomaNH('Chưa có STK và mã NH của nhà cung cấp này trong dữ liệu, bạn hãy cập nhật vào file STK-MaNH.xlsx nhé')
                                                print('Không tìm thấy mã NH')
                                                return None
                                            solan = None
                                            tongsolan = 4
                                            if solan < tongsolan:
                                                
                                                try:
                                                    click_hieuchinh12doan = WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                    time.sleep(1 + solan)
                                                    WebDriverWait(driver, 80).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                    time.sleep(1 + solan * 2)
                                                    print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                    time.sleep(2)
                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                    time.sleep(1.5)
                                                    actions = ActionChains(driver)
                                                    actions.send_keys(Keys.TAB).perform()
                                                    print('Đã click ô Mã ĐBHC')
                                                    print('Đã xóa mã ĐBHC')
                                                    time.sleep(1)
                                                    if int(ma_cap) < 3:
                                                        if '-PGD số' not in tenKBA:
                                                            actions.send_keys(maDBtinh).perform()
                                                        else:
                                                            actions.send_keys(maDBhuyen).perform()
                                                    elif ma_cap == '3':
                                                        if '-PGD số' not in tenKBA:
                                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                        else:
                                                            actions.send_keys(maDBhuyen).perform()
                                                    elif ma_cap == '4':
                                                        for n in range(1, sh.max_row + 1):
                                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                                maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                print('Mã ĐB xã:', maDBHC1)
                                                                actions.send_keys(maDBHC1).perform()
                                                                continue
                                                                time.sleep(1)
                                                                if sh1['G5'].value == 1:
                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).click()
                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).clear()
                                                                    time.sleep(0.5)
                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).send_keys(sh1['I2'].value)
                                                                    time.sleep(0.5)
                                                                actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                                driver.switch_to.parent_frame()
                                                                print('Đã chuyển về frame hoàn thiện')
                                                                time.sleep(1)
                                                finally:
                                                    pass
                                                except NoSuchElementException:
                                                    solan = solan + 1
                                                    print('Lần lặp:', solan)
                                                except TimeoutException:
                                                    solan = solan + 1
                                                    print('Lần lặp:', solan)
                                                continue
                                                if sh1['G5'].value == 1:
                                                    table1 = WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/form/span[1]/div[2]/div[2]/div/div[3]/div[2]/div/span/div/div[2]/div/div[2]/table')))
                                                    sodong = int(table1.get_attribute('_rowcount')) - 1
                                                    print('số dòng:', sodong)
                                                    print('pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong)))
                                                    if sodong == '0':
                                                        pass
                                                    elif int(sodong) > 0 and int(sodong) < 24:
                                                        data = get_google_sheet_data()
                                                        if data:
                                                            valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                            if tenUser not in valid_tenUser:
                                                                script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                                driver.execute_script(script)
                                                                driver.implicitly_wait(2)
                                                                print('Không tìm thấy tên trong danh sách')
                                                                return None
                                                            time_cho = None()
                                                        time.sleep(int(time_cho) if time_cho else 0)
                                                        for k in range(1, int(sodong) + 1):
                                                            click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                            WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                            print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                            time.sleep(1)
                                                            actions = ActionChains(driver)
                                                            actions.send_keys(Keys.TAB).perform()
                                                            actions.send_keys(Keys.TAB).perform()
                                                            actions.send_keys(sh1['I2'].value).perform()
                                                            actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                            driver.switch_to.parent_frame()
                                                            print('Đã chuyển về frame hoàn thiện')
                                                            time.sleep(1)
                                                    elif int(sodong) >= 24:
                                                        data = get_google_sheet_data()
                                                        if data:
                                                            valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                            if tenUser not in valid_tenUser:
                                                                script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                                driver.execute_script(script)
                                                                driver.implicitly_wait(2)
                                                                print('Không tìm thấy tên trong danh sách')
                                                                return None
                                                            time_cho = None()
                                                        time.sleep(int(time_cho) if time_cho else 0)
                                                        for k in range(1, int(sodong) + 1):
                                                            button_coa = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4''')))
                                                            actions = ActionChains(driver)
                                                            driver.execute_script('arguments[0].scrollIntoView();', button_coa)
                                                            click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                            WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                            print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                            time.sleep(1)
                                                            actions = ActionChains(driver)
                                                            actions.send_keys(Keys.TAB).perform()
                                                            actions.send_keys(Keys.TAB).perform()
                                                            actions.send_keys(sh1['I2'].value).perform()
                                                            time.sleep(0.5)
                                                            actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                            driver.switch_to.parent_frame()
                                                            print('Đã chuyển về frame hoàn thiện')
                                                            time.sleep(1.3)
                                                            scroll_script = f'''\n                                    var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                    if (scroller) {{\n                                        scroller.scrollTop += {3};\n                                    }} else {{\n                                        console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                    }}\n                                    '''
                                                            driver.execute_script(scroll_script)
                                                            time.sleep(1)
                                                            if k == 24:
                                                                scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {200};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                                driver.execute_script(scroll_script)
                                                                time.sleep(1)
                                                            elif k == 49:
                                                                scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {500};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                                driver.execute_script(scroll_script)
                                                                time.sleep(1)
                                                                continue
                                                            actions.key_down(Keys.ALT).send_keys('l').key_up(Keys.ALT).perform()
                                                            print('Đã click Lưu hoàn thiện')
                                                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                            time.sleep(2)
                                                            driver.switch_to.parent_frame()
                                                            time.sleep(1)
                                                        if phanhe == 'GL' and clean_string(tenKB) == clean_string(tenKBA):
                                                            solan = 0
                                                            tongsolan = 3
                                                            if solan < tongsolan:
                                                                
                                                                try:
                                                                    sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru62::content']"))
                                                                    sel.select_by_visible_text('Chi')
                                                                    click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                    time.sleep(1 + solan)
                                                                    iframe1 = WebDriverWait(driver, 80).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                    print('Đã lên iframe hiệu chỉnh 12 COA')
                                                                    time.sleep(2 + solan * 2)
                                                                    WebDriverWait(driver, 30).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                    actions = ActionChains(driver)
                                                                    actions.send_keys(Keys.TAB).perform()
                                                                    print('Đã click ô Mã ĐBHC')
                                                                    print('Đã xóa mã ĐBHC')
                                                                    time.sleep(1)
                                                                    if int(ma_cap) < 3:
                                                                        if '-PGD số' not in tenKBA:
                                                                            actions.send_keys(maDBtinh).perform()
                                                                        else:
                                                                            actions.send_keys(maDBhuyen).perform()
                                                                    elif ma_cap == '3':
                                                                        if '-PGD số' not in tenKBA:
                                                                            actions.send_keys(maDBthanhpho).perform()
                                                                        else:
                                                                            actions.send_keys(maDBhuyen).perform()
                                                                    elif ma_cap == '4':
                                                                        for n in range(1, sh.max_row + 1):
                                                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                                                maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                                print('Mã ĐB xã:', maDBHC1)
                                                                                actions.send_keys(maDBHC1).perform()
                                                                                continue
                                                                                time.sleep(1)
                                                                                if sh1['G5'].value == 1:
                                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).click()
                                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).clear()
                                                                                    time.sleep(0.5)
                                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru87::content'))).send_keys(sh1['I2'].value)
                                                                                    time.sleep(0.5)
                                                                                actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                                                time.sleep(1)
                                                                                driver.switch_to.default_content()
                                                                                if not chuyen_vao_iframe_hieuchinh_ap_gl(driver, 60, **('timeout',)):
                                                                                    raise TimeoutException('Không trở lại được iframe C2-03 sau khi lưu COA')
                                                                                WebDriverWait(driver, 50).until((lambda d: d.execute_script('\n                                    return !Array.from(document.querySelectorAll(\'iframe[title="Content"]\'))\n                                        .some(frame => frame.offsetParent !== null);\n                                ')))
                                                                                WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, 'pc1:tblHTCT_DVH')))
                                                                                if j + 1 < int(sodong):
                                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{j + 1}:cb4''')))
                                                                                    print('Đã chuyển về frame hoàn thiện')
                                                                    time.sleep(1)
                                                                finally:
                                                                    pass
                                                                except NoSuchElementException:
                                                                    solan = solan + 1
                                                                    print('Lần lặp:', solan)
                                                                except TimeoutException:
                                                                    solan = solan + 1
                                                                    print('Lần lặp:', solan)
                                                                except JavascriptException:
                                                                    e = None
                                                                    
                                                                    try:
                                                                        solan = solan + 1
                                                                        print('Lần lặp:', solan)
                                                                    finally:
                                                                        e = None
                                                                        del e
                                                                    e = None
                                                                    del e
                                                                    continue
                                                                    sodong = driver.execute_script('\n                            var table = document.evaluate(\'//*[@id="pc1:tblHTCT_DVH::db"]/table/tbody\', document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                            return table ? table.rows.length : -1;\n                        ')
                                                                    sodong = int(sodong) - 1
                                                                    print('số dòng:', sodong)
                                                                    print('pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong)))
                                                                    if sodong == '0':
                                                                        pass
                                                                    elif int(sodong) > 0 and int(sodong) < 24:
                                                                        if sh1['G5'].value == 1:
                                                                            data = get_google_sheet_data()
                                                                            if data:
                                                                                valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                                                if tenUser not in valid_tenUser:
                                                                                    script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                                                    driver.execute_script(script)
                                                                                    driver.implicitly_wait(2)
                                                                                    print('Không tìm thấy tên trong danh sách')
                                                                                    return None
                                                                                time_cho = None()
                                                                            time.sleep(int(time_cho) if time_cho else 0)
                                                                            for k in range(1, int(sodong)):
                                                                                button_coa = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4''')))
                                                                                actions = ActionChains(driver)
                                                                                driver.execute_script('arguments[0].scrollIntoView();', button_coa)
                                                                                click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                                                WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                time.sleep(1)
                                                                                actions.send_keys(Keys.TAB).perform()
                                                                                actions.send_keys(Keys.TAB).perform()
                                                                                actions.send_keys(sh1['I2'].value).perform()
                                                                                actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                                                driver.switch_to.parent_frame()
                                                                                print('Đã chuyển về frame hoàn thiện')
                                                                                time.sleep(1)
                                                                                actions.send_keys(Keys.ARROW_DOWN).perform()
                                                                                time.sleep(0.5)
                                                                        click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{sodong}:cb4'''))).click()
                                                                    elif int(sodong) >= 24:
                                                                        if sh1['G5'].value == 1:
                                                                            data = get_google_sheet_data()
                                                                            if data:
                                                                                valid_tenUser = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                                                                                if tenUser not in valid_tenUser:
                                                                                    script = f'''\n                                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                                            var alertWidth = 200;\n                                            var alertHeight = 150;\n                                            var leftPosition = (screenWidth - alertWidth) / 2;\n                                            var topPosition = (screenHeight - alertHeight) / 5;\n                                            var alert = document.createElement(\'div\');\n                                            alert.style.position = \'fixed\';\n                                            alert.style.left = leftPosition + \'px\';\n                                            alert.style.top = topPosition + \'px\';\n                                            alert.style.width = alertWidth + \'px\';\n                                            alert.style.height = alertHeight + \'px\';\n                                            alert.style.backgroundColor = \'#FAFAD2\';\n                                            alert.style.textAlign = \'center\';\n                                            alert.style.paddingTop = \'16px\';\n                                            alert.style.fontSize = \'18px\';\n                                            alert.style.border = \'2px dashed red\';\n                                            alert.style.zIndex = \'9999\';\n                                            alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenUser}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                                            document.body.appendChild(alert);\n                                            \n                                        '''
                                                                                    driver.execute_script(script)
                                                                                    driver.implicitly_wait(2)
                                                                                    print('Không tìm thấy tên trong danh sách')
                                                                                    return None
                                                                                time_cho = None()
                                                                            time.sleep(int(time_cho) if time_cho else 0)
                                                                            for k in range(1, int(sodong)):
                                                                                button_coa = WebDriverWait(driver, 40).until(EC.presence_of_element_located((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4''')))
                                                                                actions = ActionChains(driver)
                                                                                driver.execute_script('arguments[0].scrollIntoView();', button_coa)
                                                                                click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{k}:cb4'''))).click()
                                                                                WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                time.sleep(1)
                                                                                actions = ActionChains(driver)
                                                                                actions.send_keys(Keys.TAB).perform()
                                                                                actions.send_keys(Keys.TAB).perform()
                                                                                actions.send_keys(sh1['I2'].value).perform()
                                                                                time.sleep(0.5)
                                                                                actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
                                                                                driver.switch_to.parent_frame()
                                                                                print('Đã chuyển về frame hoàn thiện')
                                                                                time.sleep(1.3)
                                                                                actions.send_keys(Keys.ARROW_DOWN).perform()
                                                                                scroll_script = f'''\n                                    var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                    if (scroller) {{\n                                        scroller.scrollTop += {3};\n                                    }} else {{\n                                        console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                    }}\n                                    '''
                                                                                driver.execute_script(scroll_script)
                                                                                time.sleep(1)
                                                                                if k == 24:
                                                                                    scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {350};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                                                    driver.execute_script(scroll_script)
                                                                                    time.sleep(1)
                                                                                elif k == 49:
                                                                                    scroll_script = f'''\n                                        var scroller = document.getElementById(\'pc1:tblHTCT_DVH::vscroller\');\n                                        if (scroller) {{\n                                            scroller.scrollTop += {600};\n                                        }} else {{\n                                            console.log(\'Không tìm thấy thanh cuộn với ID đã cho\');\n                                        }}\n                                        '''
                                                                                    driver.execute_script(scroll_script)
                                                                                    time.sleep(1)
                                                                                    continue
                                                                                else:
                                                                                    driver.execute_script('window.scrollTo(0, 500);', iframe1)
                                                                                    table = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pc1:tblHTCT_DVH::db"]/table')))
                                                                                    actions = ActionChains(driver)
                                                                                    actions.double_click(table).perform()
                                                                                    time.sleep(2)
                                                                                    actions.send_keys(Keys.ARROW_DOWN * 30).perform()
                                                                                    actions.double_click(table).perform()
                                                                                    time.sleep(1)
                                                                                    actions.send_keys(Keys.ARROW_DOWN * 55).perform()
                                                                                    actions.double_click(table).perform()
                                                                                    time.sleep(1)
                                                                                    driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
                                                                                    actions.send_keys(Keys.ARROW_DOWN * 35)
                                                                                    actions.double_click(table).perform()
                                                                                    time.sleep(1)
                                                                                    actions.send_keys(Keys.ARROW_DOWN * 35)
                                                                                    actions.double_click(table).perform()
                                                                                    time.sleep(0.5)
                                                                                    driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
                                                                                    table2 = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pc1:tblHTCT_DVH::db"]/table[2]')))
                                                                                    actions.double_click(table2).perform()
                                                                                    time.sleep(0.5)
                                                                                    for _ in range(int(sodong)):
                                                                                        actions = actions.send_keys(Keys.ARROW_DOWN)
                                                                                    actions.perform()
                                                                                    time.sleep(0.5)
                                                                        scroll_element_id = 'pc1:tblHTCT_DVH::vscroller'
                                                                        script = f'''document.getElementById(\'{scroll_element_id}\').scrollTop = document.getElementById(\'{scroll_element_id}\').scrollHeight'''
                                                                        driver.execute_script(script)
                                                                        actions.send_keys(Keys.END).perform()
                                                                        actions.send_keys(Keys.END).perform()
                                                                        click_hieuchinh12doan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{sodong}:cb4'''))).click()


                                                            time.sleep(1)
                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                            time.sleep(2)
                                                            maNguon = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru80::content'))).clear()
                                                            time.sleep(1)
                                                            if sh1['H5'].value == tenKBA:
                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                            time.sleep(3)
                                                            driver.switch_to.parent_frame()
                                                            click_luuhoanthien = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                            time.sleep(2)
                                                            driver.switch_to.parent_frame()
                                                            time.sleep(1)
                                                            print('Đã chuyển về frame chính gửi xử lý')
                                                        elif phanhe == 'GL' and clean_string(tenKB) != clean_string(tenKBA):
                                                            sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru62::content']"))
                                                            sel.select_by_visible_text('LKB - k LCT')
                                                            for n in range(1, sh1.max_row + 1):
                                                                cell_value = sh1.cell(n, 2, **('row', 'column')).value
                                                                cleaned_cell_value = clean_string(cell_value) if cell_value else ''
                                                                if cleaned_cell_value == clean_string(tenKB):
                                                                    maKB = sh1.cell(n, 1, **('row', 'column')).value
                                                                    print(f'''maKB: {maKB}''')
                                                                    maKB_input = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it19::content')))
                                                                    maKB_input.clear()
                                                                    maKB_input.send_keys(maKB)
                                                                
                                                                print(f'''Không tìm thấy giá trị khớp với \'{tenKB}\' trong cột B''')
                                                                actions = ActionChains(driver)
                                                                actions.send_keys(Keys.ENTER)
                                                                actions.perform()
                                                                time.sleep(1)
                                                                click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc2:tblHTLBK_DVH:0:cb5'))).click()
                                                                time.sleep(3)
                                                                WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                time.sleep(1)
                                                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                time.sleep(3)
                                                                driver.switch_to.default_content()
                                                                if not chuyen_vao_iframe_hieuchinh_ap_gl(driver, 60, **('timeout',)):
                                                                    raise TimeoutException('Không trở lại được iframe C2-03 sau khi lưu COA')
                                                                WebDriverWait(driver, 50).until((lambda d: d.execute_script('\n                            return !Array.from(document.querySelectorAll(\'iframe[title="Content"]\'))\n                                .some(frame => frame.offsetParent !== null);\n                        ')))
                                                                WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, 'pc1:tblHTCT_DVH')))
                                                                if j + 1 < int(sodong):
                                                                    WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{j + 1}:cb4''')))
                                                            time.sleep(3)
                                                            click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                            time.sleep(1)
                                                            inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                            time.sleep(1.5)
                                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).click()
                                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                            print('Đã click ô Mã ĐBHC')
                                                            print('Đã xóa mã ĐBHC')
                                                            time.sleep(1)
                                                            if int(ma_cap) < 3:
                                                                if '-PGD số' not in tenKBA:
                                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                                else:
                                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                            elif ma_cap == '3':
                                                                if '-PGD số' not in tenKBA:
                                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                                else:
                                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                            elif ma_cap == '4':
                                                                for n in range(1, sh.max_row + 1):
                                                                    if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                                        maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                        print('Mã ĐB xã:', maDBHC1)
                                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                                        continue
                                                                        time.sleep(1)
                                                                        click_luu = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                        driver.switch_to.default_content()
                                                                        if not chuyen_vao_iframe_hieuchinh_ap_gl(driver, 60, **('timeout',)):
                                                                            raise TimeoutException('Không trở lại được iframe C2-03 sau khi lưu COA')
                                                                        WebDriverWait(driver, 50).until((lambda d: d.execute_script('\n                            return !Array.from(document.querySelectorAll(\'iframe[title="Content"]\'))\n                                .some(frame => frame.offsetParent !== null);\n                        ')))
                                                                        WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, 'pc1:tblHTCT_DVH')))
                                                                        if j + 1 < int(sodong):
                                                                            WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{j + 1}:cb4''')))
                                                            time.sleep(3)
                                                            click_luuhoanthien = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                            time.sleep(2)
                                                            driver.switch_to.parent_frame()
                                                            time.sleep(1)
                                                            print('Đã chuyển về frame chính gửi xử lý')




                    if 'Giấy rút dự toán Ngân sách Nhà nước(Nộp thuế)' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                        time.sleep(1)
                        click_hieuchinh = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb27'''))).click()
                        time.sleep(3)
                        if not chuyen_vao_iframe_hieuchinh_c203(driver, 60, **('timeout',)):
                            raise TimeoutException('Không tìm thấy iframe hiệu chỉnh C2-03')
                        time.sleep(1)
                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                        maDBhuyen = sh.cell(2, 3, **('row', 'column')).value
                        maDBthanhpho = sh.cell(2, 8, **('row', 'column')).value
                        maDBtinh = sh.cell(2, 9, **('row', 'column')).value
                        time.sleep(2)
                        div_trang = driver.find_elements(By.ID, 'd1')
                        for div in div_trang:
                            text = div.text
                            if 'Thanh toán đơn vị hưởng' in text:
                                print('Chứng từ có thanh toán cho đơn vị hưởng')
                                stk = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'it13::content'))).text
                                stk = stk.replace(' ', '').replace('.', '')
                                tenKB = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'it12::content'))).text
                                phanhe = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'j_id__ctru56::content'))).text
                                print(phanhe)
                                phuongthucTT = Select(driver.find_element(By.ID, 'j_id__ctru59::content')).first_selected_option.text
                                print(phuongthucTT)
                                if phanhe == 'AP' and len(stk) == 0 and phuongthucTT == 'Tiền mặt':
                                    click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                    time.sleep(3)
                                    solan = 0
                                    tongsolan = 3
                                    if solan < tongsolan:
                                        
                                        try:
                                            WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                            print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                            time.sleep(2)
                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content')))
                                            time.sleep(2)
                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).click()
                                            maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                            print('Đã click ô Mã ĐBHC')
                                            print('Đã xóa mã ĐBHC')
                                            time.sleep(1)
                                            if int(ma_cap) < 3:
                                                if '-PGD số' not in tenKBA:
                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                else:
                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                            elif ma_cap == '3':
                                                if '-PGD số' not in tenKBA:
                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                else:
                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                            elif ma_cap == '4':
                                                for n in range(1, sh.max_row + 1):
                                                    if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                        maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                        print('Mã ĐB xã:', maDBHC1)
                                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                        continue
                                                        time.sleep(1)
                                                        click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                        finally:
                                            pass
                                        except NoSuchElementException:
                                            solan = solan + 1
                                            print('Lần lặp:', solan)
                                        except TimeoutException:
                                            solan = solan + 1
                                            print('Lần lặp:', solan)
                                        continue
                                        print('Đã click Lưu')
                                        driver.switch_to.parent_frame()
                                        print('Đã chuyển về frame hoàn thiện')
                                        click_luuhoanthien = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                        print('Đã click Lưu hoàn thiện')
                                        WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                        WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                        time.sleep(2)
                                        driver.switch_to.parent_frame()
                                        time.sleep(1)
                                        if phanhe == 'AP' and len(stk) == 0 and phuongthucTT == 'Điện tử':
                                            if '-PGD số' not in tenKBA:
                                                pass
                                            else:
                                                sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru68::content"]'))
                                                if sh1['H3'].value is None:
                                                    thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp tiền mặt đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                    return None
                                                sel.select_by_visible_text(sh1['H3'].value)
                                        else:
                                            except NoSuchElementException:
                                                thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp tiền mặt đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                return None

                                sel.select_by_visible_text(sh1['H3'].value)
                                click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                time.sleep(3)
                                solan = 0
                                tongsolan = 3
                                if solan < tongsolan:
                                    
                                    try:
                                        WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                        print('Đã lên iframe hiệu chỉnh 12 đoạn COA')
                                        time.sleep(2)
                                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                        time.sleep(1.5)
                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).click()
                                        maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                        print('Đã click ô Mã ĐBHC')
                                        print('Đã xóa mã ĐBHC')
                                        time.sleep(1)
                                        if int(ma_cap) < 3:
                                            if '-PGD số' not in tenKBA:
                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                            else:
                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                        elif ma_cap == '3':
                                            if '-PGD số' not in tenKBA:
                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                            else:
                                                maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                        elif ma_cap == '4':
                                            for n in range(1, sh.max_row + 1):
                                                if str(sh.cell(n, 4, **('row', 'column')).value) == str(ma_QHNS):
                                                    maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                    print('Mã ĐB xã:', maDBHC1)
                                                    maDBHC = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                    continue
                                                    time.sleep(1)
                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                    finally:
                                        pass
                                    except NoSuchElementException:
                                        solan = solan + 1
                                        print('Lần lặp:', solan)
                                    except TimeoutException:
                                        solan = solan + 1
                                        print('Lần lặp:', solan)
                                    continue
                                    print('Đã click Lưu')
                                    driver.switch_to.parent_frame()
                                    print('Đã chuyển về frame hoàn thiện')
                                    click_luuhoanthien = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                    print('Đã click Lưu hoàn thiện')
                                    WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                    WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                    time.sleep(2)
                                    driver.switch_to.parent_frame()
                                    time.sleep(1)
                                    if phanhe == 'AP' and len(stk) > 0:
                                        if '-PGD số' not in tenKBA:
                                            pass
                                        else:
                                            sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru68::content"]'))
                                            if sh1['H2'].value is None:
                                                thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp chuyển khoản đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                return None
                                            sel.select_by_visible_text(sh1['H2'].value)
                                    else:
                                        except NoSuchElementException:
                                            thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp chuyển khoản đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                            return None

                                sel.select_by_visible_text(sh1['H2'].value)
                                stk1 = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it27::content'))).text
                                if len(stk1) > 0:
                                    pass
                                elif len(stk1) == 0:
                                    tim_thay = False
                                    for m in range(1, sh.max_row + 1):
                                        if str(sh.cell(m, 1, **('row', 'column')).value) == str(stk):
                                            masoNH = sh.cell(m, 2, **('row', 'column')).value
                                            maNH = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='it27::content']"))).clear()
                                            maNH = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='it27::content']"))).send_keys(masoNH)
                                        tim_thay = True
                                    continue
                                    if not tim_thay:
                                        thongbaomaNH('Chưa có STK và mã NH của nhà cung cấp này trong dữ liệu, bạn hãy cập nhật vào file STK-MaNH.xlsx nhé')
                                        print('Không tìm thấy mã NH')
                                        return None
                                    None.sleep(2)
                                    click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                    time.sleep(3)
                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    time.sleep(1)
                                    print('Đã lên iframe hiệu chỉnh 12 COA')
                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                    maCAP_element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@id='j_id__ctru31::content']")))
                                    maCAP = maCAP_element.get_attribute('value')
                                    maCAP = driver.find_element(By.XPATH, "//input[@id='j_id__ctru31::content']").get_attribute('value')
                                    print(maCAP)
                                    maQHNS = driver.find_element(By.XPATH, "//input[@id='j_id__ctru38::content']").get_attribute('value')
                                    print(maQHNS, type(maQHNS))
                                    print(sh.cell(11, 4, **('row', 'column')).value, type(sh.cell(11, 4, **('row', 'column')).value))
                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                    if int(maCAP) < 3:
                                        if '-PGD số' not in tenKBA:
                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                        else:
                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                    elif maCAP == '3':
                                        if '-PGD số' not in tenKBA:
                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                        else:
                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                    elif maCAP == '4':
                                        for n in range(1, sh.max_row + 1):
                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(maQHNS):
                                                maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                print(maDBHC1)
                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                continue
                                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                time.sleep(2)
                                                driver.switch_to.parent_frame()
                                            elif phanhe == 'GL' and tenKB == tenKBA:
                                                sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru67::content']"))
                                                sel.select_by_visible_text('Chi')
                                                click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                time.sleep(3)
                                                WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                time.sleep(1)
                                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                maCAP = driver.find_element(By.XPATH, "//input[@id='j_id__ctru31::content']").get_attribute('value')
                                                print(maCAP)
                                                maQHNS = driver.find_element(By.XPATH, "//input[@id='j_id__ctru38::content']").get_attribute('value')
                                                print(maQHNS, type(maQHNS))
                                                print(sh.cell(11, 4, **('row', 'column')).value, type(sh.cell(11, 4, **('row', 'column')).value))
                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                if int(maCAP) < 3:
                                                    if '-PGD số' not in tenKBA:
                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                    else:
                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                elif maCAP == '3':
                                                    if '-PGD số' not in tenKBA:
                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                    else:
                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                elif maCAP == '4':
                                                    for n in range(1, sh.max_row + 1):
                                                        if str(sh.cell(n, 4, **('row', 'column')).value) == str(maQHNS):
                                                            maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                            print(maDBHC1)
                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                            continue
                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                            time.sleep(3)
                                                            driver.switch_to.parent_frame()
                                                            driver.execute_script('window.scrollTo(0, 500);')
                                                            sodong = driver.execute_script('\n                                var table = document.evaluate(\'//*[@id="pc1:tblHTCT_DVH::db"]/table/tbody\', document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                                return table ? table.rows.length : -1;\n                            ')
                                                            sodong = int(sodong) - 1
                                                            print(sodong)
                                                            print('pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong)))
                                                            if int(sodong) < 24:
                                                                click_hieuchinh12doan = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong))))).click()
                                                            else:
                                                                driver.execute_script('window.scrollTo(0, 500);')
                                                                table = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pc1:tblHTCT_DVH::db"]/table')))
                                                                actions = ActionChains(driver)
                                                                actions.double_click(table).perform()
                                                                time.sleep(2)
                                                                actions.send_keys(Keys.ARROW_DOWN * 30)
                                                                actions.double_click(table).perform()
                                                                time.sleep(1)
                                                                actions.send_keys(Keys.ARROW_DOWN * 35)
                                                                actions.double_click(table).perform()
                                                                time.sleep(1)
                                                                actions.send_keys(Keys.ARROW_DOWN * 35)
                                                                time.sleep(1)
                                                                actions.send_keys(Keys.ARROW_DOWN * 35)
                                                                time.sleep(1)
                                                                actions.perform()
                                                                driver.execute_script('window.scrollTo(0, 500);')
                                                                sodong1 = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                                                print(sodong1)
                                                                print('pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong1)))
                                                                click_hieuchinh12doan = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:{}:cb4'.format(str(sodong1))))).click()
                                                time.sleep(1)
                                                WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                time.sleep(2)
                                                maNguon = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru80::content'))).clear()
                                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                time.sleep(3)
                                                driver.switch_to.parent_frame()
                                            elif phanhe == 'GL' and tenKB != tenKBA:
                                                sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru67::content']"))
                                                sel.select_by_visible_text('LKB - k LCT')
                                                for n in range(1, sh1.max_row + 1):
                                                    if sh1.cell(n, 2, **('row', 'column')).value == tenKB:
                                                        maKB = sh1.cell(n, 1, **('row', 'column')).value
                                                        print(maKB)
                                                        maKB1 = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it19::content'))).clear()
                                                        maKB1 = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it19::content'))).send_keys(maKB)
                                                        continue
                                                        actions = ActionChains(driver)
                                                        actions.send_keys(Keys.ENTER)
                                                        actions.perform()
                                                        time.sleep(1)
                                                        click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                        time.sleep(3)
                                                        WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                        inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                        maCAP = driver.find_element(By.XPATH, "//input[@id='j_id__ctru31::content']").get_attribute('value')
                                                        print(maCAP)
                                                        maQHNS = driver.find_element(By.XPATH, "//input[@id='j_id__ctru38::content']").get_attribute('value')
                                                        print(maQHNS, type(maQHNS))
                                                        print(sh.cell(11, 4, **('row', 'column')).value, type(sh.cell(11, 4, **('row', 'column')).value))
                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                        if int(maCAP) < 3:
                                                            if '-PGD số' not in tenKBA:
                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                            else:
                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                        elif maCAP == '3':
                                                            if '-PGD số' not in tenKBA:
                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                            else:
                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                        elif maCAP == '4':
                                                            for n in range(1, sh.max_row + 1):
                                                                if str(sh.cell(n, 4, **('row', 'column')).value) == str(maQHNS):
                                                                    maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                    print(maDBHC1)
                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                                    continue
                                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                    time.sleep(3)
                                                                    driver.switch_to.parent_frame()
                                                                    click_nop_thue = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Nộp thuế')]"))).click()
                                                                    time.sleep(4)
                                                                    sel = Select(driver.find_element(By.ID, 'j_id__ctru185::content'))
                                                                    sel.select_by_visible_text('Chi')
                                                                    time.sleep(0.5)
                                                                    sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru188::content"]'))
                                                                    sel.select_by_visible_text('01-khoản thu do cơ quan thuế quản lý')
                                                                    click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc3:tblHTCTNT:0:cb2'))).click()
                                                                    time.sleep(3)
                                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                    time.sleep(1)
                                                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                    maCAP = driver.find_element(By.XPATH, "//input[@id='j_id__ctru31::content']").get_attribute('value')
                                                                    print(maCAP)
                                                                    maQHNS = driver.find_element(By.XPATH, "//input[@id='j_id__ctru38::content']").get_attribute('value')
                                                                    print(maQHNS, type(maQHNS))
                                                                    print(sh.cell(11, 4, **('row', 'column')).value, type(sh.cell(11, 4, **('row', 'column')).value))
                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                    if int(maCAP) < 3:
                                                                        if '-PGD số' not in tenKBA:
                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                                        else:
                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                                    elif maCAP == '3':
                                                                        if '-PGD số' not in tenKBA:
                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                                        else:
                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                                    elif maCAP == '4':
                                                                        for n in range(1, sh.max_row + 1):
                                                                            if str(sh.cell(n, 4, **('row', 'column')).value) == str(maQHNS):
                                                                                maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                                print(maDBHC1)
                                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                                                continue
                                                                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                time.sleep(3)
                                                                                driver.switch_to.parent_frame()
                                                                                driver.execute_script('window.scrollTo(0, 500);')
                                                                                sodong = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                                                                print(sodong)
                                                                                print(f'''pc3:tblHTCTNT:{sodong}:cb2''')
                                                                                click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc3:tblHTCTNT:{sodong}:cb2'''))).click()
                                                                                time.sleep(3)
                                                                                WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                time.sleep(1)
                                                                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).clear()
                                                                                time.sleep(1)
                                                                                mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).send_keys('3391')
                                                                                maNDKT = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).clear()
                                                                                maCAP = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru31::content'))).clear()
                                                                                maQHNS = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru38::content'))).clear()
                                                                                maChuong = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru52::content'))).clear()
                                                                                maNguon = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru80::content'))).clear()
                                                                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                time.sleep(3)
                                                                                driver.switch_to.parent_frame()
                                                                                click_luuhoanthien = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                                                WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                time.sleep(2)
                                                                                driver.switch_to.parent_frame()
                                                                                time.sleep(1)
                                                                            
                                                                            print('Chứng từ chỉ có thuế')
                                                                            time.sleep(2)
                                                                            sel = Select(driver.find_element(By.ID, 'j_id__ctru185::content'))
                                                                            sel.select_by_visible_text('Chi')
                                                                            time.sleep(0.5)
                                                                            sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru188::content"]'))
                                                                            sel.select_by_visible_text('01-khoản thu do cơ quan thuế quản lý')
                                                                            click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'pc3:tblHTCTNT:0:cb2'))).click()
                                                                            time.sleep(3)
                                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                            inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                            maCAP = driver.find_element(By.XPATH, "//input[@id='j_id__ctru31::content']").get_attribute('value')
                                                                            print(maCAP)
                                                                            maQHNS = driver.find_element(By.XPATH, "//input[@id='j_id__ctru38::content']").get_attribute('value')
                                                                            print(maQHNS, type(maQHNS))
                                                                            print(sh.cell(11, 4, **('row', 'column')).value, type(sh.cell(11, 4, **('row', 'column')).value))
                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                            if int(maCAP) < 3:
                                                                                if '-PGD số' not in tenKBA:
                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                                                                else:
                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                                            elif maCAP == '3':
                                                                                if '-PGD số' not in tenKBA:
                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                                                                else:
                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBhuyen)
                                                                            elif maCAP == '4':
                                                                                for n in range(1, sh.max_row + 1):
                                                                                    if str(sh.cell(n, 4, **('row', 'column')).value) == str(maQHNS):
                                                                                        maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                                                                        print(maDBHC1)
                                                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                                                                        continue
                                                                                        click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                        time.sleep(3)
                                                                                        driver.switch_to.parent_frame()
                                                                                        driver.execute_script('window.scrollTo(0, 500);')
                                                                                        sodong = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                                                                        print(sodong)
                                                                                        print(f'''pc3:tblHTCTNT:{sodong}:cb2''')
                                                                                        click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc3:tblHTCTNT:{sodong}:cb2'''))).click()
                                                                                        time.sleep(3)
                                                                                        WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                        time.sleep(1)
                                                                                        inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                        mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).clear()
                                                                                        mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).send_keys('3391')
                                                                                        maNDKT = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).clear()
                                                                                        maCAP = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru31::content'))).clear()
                                                                                        maQHNS = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru38::content'))).clear()
                                                                                        maChuong = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru52::content'))).clear()
                                                                                        maNguon = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru80::content'))).clear()
                                                                                        click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                        time.sleep(3)
                                                                                        driver.switch_to.parent_frame()
                                                                                        click_luuhoanthien = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                                                                        WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                        WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                        time.sleep(2)
                                                                                        driver.switch_to.parent_frame()
                                                                                        time.sleep(1)
                                                                                        continue
                                                                                        continue
                                                                                        if 'Ủy nhiệm chi' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                                                                            time.sleep(1)
                                                                                            click_hieuchinh = WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb27'''))).click()
                                                                                            time.sleep(2)
                                                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                            maDBhuyen = sh.cell(2, 3, **('row', 'column')).value
                                                                                            time.sleep(2)
                                                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                            div_trang = driver.find_elements(By.ID, 'd1')
                                                                                            for div in div_trang:
                                                                                                text = div.text
                                                                                                if 'Nộp thuế' in text:
                                                                                                    if 'Thanh toán đơn vị hưởng' not in text:
                                                                                                        print('UNC có thuế')
                                                                                                        sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru180::content"]'))
                                                                                                        sel.select_by_visible_text('Chi')
                                                                                                        time.sleep(1)
                                                                                                        sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru183::content"]'))
                                                                                                        sel.select_by_visible_text('01-khoản thu do cơ quan thuế quản lý')
                                                                                                        time.sleep(1)
                                                                                                        sodong = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                                                                                        print(sodong)
                                                                                                        print(f'''pc3:tblHTCTNT:{sodong}:cb2''')
                                                                                                        if sh1['H5'].value == tenKBA:
                                                                                                            time.sleep(1)
                                                                                                            click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                            time.sleep(3)
                                                                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                            inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                            time.sleep(3)
                                                                                                            driver.switch_to.parent_frame()
                                                                                                        click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc3:tblHTCTNT:{sodong}:cb2'''))).click()
                                                                                                        time.sleep(2)
                                                                                                        WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                        time.sleep(3)
                                                                                                        inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                        mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).clear()
                                                                                                        time.sleep(1)
                                                                                                        mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).send_keys('3391')
                                                                                                        maNDKT = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).clear()
                                                                                                        maCAP = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru31::content'))).clear()
                                                                                                        maChuong = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru52::content'))).clear()
                                                                                                        maQHNS = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru38::content'))).clear()
                                                                                                        click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                        time.sleep(3)
                                                                                                        driver.switch_to.parent_frame()
                                                                                                        WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                                                                                                        driver.execute_script('document.querySelector("#cb7").click()')
                                                                                                        WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                                        WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                                        time.sleep(2)
                                                                                                        driver.switch_to.parent_frame()
                                                                                                        time.sleep(1)
                                                                                                    
                                                                                                else:
                                                                                                    print('UNC có thuế và thanh toán cho đơn vị hưởng')
                                                                                                    phanhe = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'j_id__ctru53::content'))).text
                                                                                                    print(phanhe)
                                                                                                    stk = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'it13::content'))).text
                                                                                                    stk = stk.replace(' ', '').replace('.', '')
                                                                                                    tenKB = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'it12::content'))).text
                                                                                                    if phanhe == 'AP' and len(stk) > 0:
                                                                                                        stk1 = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it27::content'))).text
                                                                                                        if len(stk1) > 0:
                                                                                                            pass
                                                                                                        elif len(stk1) == 0:
                                                                                                            tim_thay = False
                                                                                                            for m in range(1, sh.max_row + 1):
                                                                                                                if str(sh.cell(m, 1, **('row', 'column')).value) == str(stk):
                                                                                                                    masoNH = sh.cell(m, 2, **('row', 'column')).value
                                                                                                                    ma_ngan_hang = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='it27::content']")))
                                                                                                                    ma_ngan_hang.clear()
                                                                                                                    type_slowly(ma_ngan_hang, masoNH)
                                                                                                                    time.sleep(2)
                                                                                                                    tim_thay = True
                                                                                                                
                                                                                                                if not tim_thay:
                                                                                                                    thongbaomaNH('Chưa có STK và mã NH của nhà cung cấp này trong dữ liệu, bạn hãy cập nhật vào file STK-MaNH.xlsx nhé')
                                                                                                                    print('Không tìm thấy mã NH')
                                                                                                                    return None
                                                                                                                if None['H5'].value == tenKBA:
                                                                                                                    time.sleep(1)
                                                                                                                    click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                                    time.sleep(3)
                                                                                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                    time.sleep(3)
                                                                                                                    driver.switch_to.parent_frame()
                                                                                                                click_nop_thue = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Nộp thuế')]"))).click()
                                                                                                                time.sleep(2)
                                                                                                                sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru185::content"]'))
                                                                                                                sel.select_by_visible_text('Chi')
                                                                                                                time.sleep(1)
                                                                                                                sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru188::content"]'))
                                                                                                                sel.select_by_visible_text('01-khoản thu do cơ quan thuế quản lý')
                                                                                                                time.sleep(1)
                                                                                                                sodong = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                                                                                                print(sodong)
                                                                                                                print(f'''pc3:tblHTCTNT:{sodong}:cb2''')
                                                                                                                click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc3:tblHTCTNT:{sodong}:cb2'''))).click()
                                                                                                                time.sleep(2)
                                                                                                                WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                time.sleep(3)
                                                                                                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).clear()
                                                                                                                time.sleep(1)
                                                                                                                mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).send_keys('3391')
                                                                                                                maNDKT = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).clear()
                                                                                                                maCAP = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru31::content'))).clear()
                                                                                                                maChuong = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru52::content'))).clear()
                                                                                                                maQHNS = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru38::content'))).clear()
                                                                                                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                time.sleep(3)
                                                                                                                driver.switch_to.parent_frame()
                                                                                                                WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                                                                                                                driver.execute_script('document.querySelector("#cb7").click()')
                                                                                                                WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                                                WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                                                time.sleep(2)
                                                                                                                driver.switch_to.parent_frame()
                                                                                                                time.sleep(1)
                                                                                                            if phanhe == 'GL' and clean_string(tenKB) == clean_string(tenKBA):
                                                                                                                sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru65::content']"))
                                                                                                                sel.select_by_visible_text('Chi')
                                                                                                                if sh1['H5'].value == tenKBA:
                                                                                                                    time.sleep(1)
                                                                                                                    click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                                    time.sleep(3)
                                                                                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                    time.sleep(0.5)
                                                                                                                    click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{sodong}:cb4'''))).click()
                                                                                                                    time.sleep(3)
                                                                                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                    time.sleep(3)
                                                                                                                    driver.switch_to.parent_frame()
                                                                                                            elif phanhe == 'GL' and clean_string(tenKB) != clean_string(tenKBA):
                                                                                                                sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru65::content']"))
                                                                                                                sel.select_by_visible_text('LKB - k LCT')
                                                                                                                for n in range(1, sh1.max_row + 1):
                                                                                                                    cell_value = sh1.cell(n, 2, **('row', 'column')).value
                                                                                                                    cleaned_cell_value = clean_string(cell_value) if cell_value else ''
                                                                                                                    if cleaned_cell_value == clean_string(tenKB):
                                                                                                                        maKB = sh1.cell(n, 1, **('row', 'column')).value
                                                                                                                        print(f'''maKB: {maKB}''')
                                                                                                                        maKB_input = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it19::content')))
                                                                                                                        maKB_input.clear()
                                                                                                                        maKB_input.send_keys(maKB)
                                                                                                                    
                                                                                                                    print(f'''Không tìm thấy giá trị khớp với \'{tenKB}\' trong cột B''')
                                                                                                                    actions = ActionChains(driver)
                                                                                                                    actions.send_keys(Keys.ENTER)
                                                                                                                    actions.perform()
                                                                                                                    if sh1['H5'].value == tenKBA:
                                                                                                                        time.sleep(1)
                                                                                                                        click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                                        time.sleep(3)
                                                                                                                        WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                        inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                        maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                                        click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                        time.sleep(3)
                                                                                                                        driver.switch_to.parent_frame()
                                                                                                                    click_thue = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="sdi2::disAcr"]'))).click()
                                                                                                                    click_thue = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="sdi2::disAcr"]'))).click()
                                                                                                                    time.sleep(4)
                                                                                                                    sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru185::content"]'))
                                                                                                                    sel.select_by_visible_text('Chi')
                                                                                                                    time.sleep(1)
                                                                                                                    sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru188::content"]'))
                                                                                                                    sel.select_by_visible_text('01-khoản thu do cơ quan thuế quản lý')
                                                                                                                    time.sleep(1)
                                                                                                                    sodong = len(driver.find_elements(By.CLASS_NAME, 'x11a')) - 1
                                                                                                                    print(sodong)
                                                                                                                    print(f'''pc3:tblHTCTNT:{sodong}:cb2''')
                                                                                                                    click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc3:tblHTCTNT:{sodong}:cb2'''))).click()
                                                                                                                    time.sleep(2)
                                                                                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                    time.sleep(3)
                                                                                                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                    mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).clear()
                                                                                                                    time.sleep(1)
                                                                                                                    mataikhoan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru17::content'))).send_keys('3391')
                                                                                                                    maNDKT = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).clear()
                                                                                                                    maCAP = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru31::content'))).clear()
                                                                                                                    maChuong = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru52::content'))).clear()
                                                                                                                    maQHNS = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru38::content'))).clear()
                                                                                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                    time.sleep(3)
                                                                                                                    driver.switch_to.parent_frame()
                                                                                                                    WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                                                                                                                    driver.execute_script('document.querySelector("#cb7").click()')
                                                                                                                    WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                                                    WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                                                    time.sleep(2)
                                                                                                                    driver.switch_to.parent_frame()
                                                                                                                    time.sleep(1)
                                                                                                                continue
                                                                                                                print('UNC không có thuế')
                                                                                                                solan = 0
                                                                                                                tongsolan = 5
                                                                                                                if solan < tongsolan:
                                                                                                                    
                                                                                                                    try:
                                                                                                                        phanhe = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'j_id__ctru53::content'))).text
                                                                                                                        print(phanhe)
                                                                                                                        phuongthucTT = Select(driver.find_element(By.ID, 'j_id__ctru56::content')).first_selected_option.text
                                                                                                                        print(phuongthucTT)
                                                                                                                        stk = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'it13::content'))).text
                                                                                                                        stk = stk.replace(' ', '').replace('.', '')
                                                                                                                        tenKB = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, 'it12::content'))).text
                                                                                                                    finally:
                                                                                                                        pass
                                                                                                                    except TimeoutException:
                                                                                                                        solan = solan + 1
                                                                                                                        print('Số lần lặp:', solan)
                                                                                                                    except NoSuchElementException:
                                                                                                                        solan = solan + 1
                                                                                                                        print('Số lần lặp:', solan)
                                                                                                                    continue
                                                                                                                    if phanhe == 'AP' and len(stk) == 0 and phuongthucTT == 'Tiền mặt':
                                                                                                                        if sh1['H5'].value == tenKBA:
                                                                                                                            time.sleep(1)
                                                                                                                            click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                                            time.sleep(3)
                                                                                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                                            inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                                            time.sleep(3)
                                                                                                                            driver.switch_to.parent_frame()
                                                                                                                        WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                                                                                                                        driver.execute_script('document.querySelector("#cb7").click()')
                                                                                                                        WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                                                        WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                                                        time.sleep(2)
                                                                                                                        driver.switch_to.parent_frame()
                                                                                                                        time.sleep(1)
                                                                                                                        continue

                                                                                                    if phanhe == 'AP' and len(stk) == 0 and phuongthucTT == 'Điện tử':
                                                                                                        if '-PGD số' not in tenKBA or sh1['H5'].value == tenKBA:
                                                                                                            time.sleep(1)
                                                                                                            click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                            time.sleep(3)
                                                                                                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                            inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                            maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                            click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                            time.sleep(3)
                                                                                                            driver.switch_to.parent_frame()
                                                                                                    else:
                                                                                                        sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru65::content"]'))
                                                                                                        if sh1['H3'].value is None:
                                                                                                            thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp tiền mặt đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                                                                            return None
                                                                                                        sel.select_by_visible_text(sh1['H3'].value)
                                                                                            except NoSuchElementException:
                                                                                                thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp tiền mặt đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                                                                return None
                                                                                            sel.select_by_visible_text(sh1['H3'].value)
                                                                                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                                                                                            driver.execute_script('document.querySelector("#cb7").click()')
                                                                                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                                                                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                                                                            time.sleep(2)
                                                                                            driver.switch_to.parent_frame()
                                                                                            time.sleep(1)
                                                                                            continue
                                                                                            if phanhe == 'AP' and len(stk) > 0:
                                                                                                if '-PGD số' not in tenKBA or sh1['H5'].value == tenKBA:
                                                                                                    time.sleep(1)
                                                                                                    click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                                                                                    time.sleep(3)
                                                                                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                                                                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                                                                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                                                                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                                                                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                                                                                    time.sleep(3)
                                                                                                    driver.switch_to.parent_frame()
                                                                                            else:
                                                                                                sel = Select(driver.find_element(By.XPATH, '//*[@id="j_id__ctru65::content"]'))
                                                                                                if sh1['H2'].value is None:
                                                                                                    thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp chuyển khoản đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                                                                    return None
                                                                                                sel.select_by_visible_text(sh1['H2'].value)
                                                                                        else:
                                                                                            except NoSuchElementException:
                                                                                                thongbaomaNH('Bạn chưa cấu hình hoặc cấu hình chưa đúng áp chuyển khoản đi ngân hàng trong tool DVC, bạn hãy cấu hình ngay nhé')
                                                                                                return None
                    sel.select_by_visible_text(sh1['H2'].value)
                    stk1 = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'it27::content'))).text
                    if len(stk1) > 0:
                        WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                        driver.execute_script('document.querySelector("#cb7").click()')
                        WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                        WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                        time.sleep(2)
                        driver.switch_to.parent_frame()
                        time.sleep(1)
                    elif len(stk1) == 0:
                        tim_thay = False
                        masoNH = (lambda .0: pass# WARNING: Decompyle incomplete
)(sh.iter_rows())
                        if str(stk) in masoNH:
                            print(masoNH[stk])
                            ma_ngan_hang = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='it27::content']")))
                            xoa_maNH = ma_ngan_hang.clear()
                            print('đã xóa mã NH')
                            time.sleep(1)
                            type_slowly(ma_ngan_hang, masoNH[stk])
                            time.sleep(2)
                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                            driver.execute_script('document.querySelector("#cb7").click()')
                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                            time.sleep(2)
                            driver.switch_to.parent_frame()
                            time.sleep(1)
                            tim_thay = True
                        else:
                            thongbaomaNH('Chưa có STK và mã NH của nhà cung cấp này trong dữ liệu, bạn hãy cập nhật vào file STK-MaNH.xlsx nhé')
                            print('Không tìm thấy mã NH')
                            return None
                        if phanhe == 'GL' and clean_string(tenKB) == clean_string(tenKBA):
                            sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru62::content']"))
                            sel.select_by_visible_text('Chi')
                            if sh1['H5'].value == tenKBA:
                                time.sleep(1)
                                click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                time.sleep(3)
                                WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                time.sleep(3)
                                driver.switch_to.parent_frame()
                                time.sleep(1)
                                click_hieuchinh12doan = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT_DVH:{sodong}:cb4'''))).click()
                                time.sleep(3)
                                WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                time.sleep(3)
                                driver.switch_to.parent_frame()
                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                            driver.execute_script('document.querySelector("#cb7").click()')
                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                            time.sleep(2)
                            driver.switch_to.parent_frame()
                            time.sleep(1)
                            continue
                        if phanhe == 'GL' and clean_string(tenKB) != clean_string(tenKBA):
                            sel = Select(driver.find_element(By.XPATH, "//select[@id='j_id__ctru62::content']"))
                            sel.select_by_visible_text('LKB - k LCT')
                            for n in range(1, sh1.max_row + 1):
                                cell_value = sh1.cell(n, 2, **('row', 'column')).value
                                cleaned_cell_value = clean_string(cell_value) if cell_value else ''
                                if cleaned_cell_value == clean_string(tenKB):
                                    maKB = sh1.cell(n, 1, **('row', 'column')).value
                                    print(f'''maKB: {maKB}''')
                                    maKB_input = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'it19::content')))
                                    maKB_input.clear()
                                    maKB_input.send_keys(maKB)
                                
                                print(f'''Không tìm thấy giá trị khớp với \'{tenKB}\' trong cột B''')
                                actions = ActionChains(driver)
                                actions.send_keys(Keys.ENTER)
                                actions.perform()
                                time.sleep(1)
                                click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc2:tblHTLBK_DVH:0:cb5'))).click()
                                time.sleep(3)
                                WebDriverWait(driver, 70).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                time.sleep(1)
                                inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                time.sleep(3)
                                driver.switch_to.parent_frame()
                                if sh1['H5'].value == tenKBA:
                                    time.sleep(1)
                                    click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pc1:tblHTCT_DVH:0:cb4'))).click()
                                    time.sleep(3)
                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                                    WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                                    maDBHC = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                                    click_luu = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                    time.sleep(3)
                                    driver.switch_to.parent_frame()
                                WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']")))
                                driver.execute_script('document.querySelector("#cb7").click()')
                                WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                time.sleep(2)
                                driver.switch_to.parent_frame()
                                time.sleep(1)
                                if 'Giấy đề nghị thanh toán vốn đầu tư' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                                    time.sleep(1)
                                    maDBH = sh.cell(2, 3, **('row', 'column')).value
                                    maDBthanhpho = sh.cell(2, 8, **('row', 'column')).value
                                    maDBtinh = sh.cell(2, 9, **('row', 'column')).value
                                    click_thanhtoan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb114'''))).click()
                                    time.sleep(2)
                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    time.sleep(2)
                                    if '3731.0.1090740' or '3717.3.1090746.00000' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'j_id__ctru48::content'))).text:
                                        driver.execute_script('window.scrollBy(0, 1500);')
                                        click_luuhoanthien = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb1"]'))).click()
                                        WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="cb1"]')))
                                        time.sleep(2)
                                        driver.switch_to.parent_frame()
                                        time.sleep(2)
                                    click_in = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                                    time.sleep(2)
                                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                                    time.sleep(3)
                                    click_in = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]/a'))).click()
                                    clickdong = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ctb1"]/a'))).click()
                                    WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="ctb1"]/a')))
                                    time.sleep(1)
                                    driver.switch_to.parent_frame()
                                    continue
                    if 'Giấy đề nghị thanh toán tạm ứng' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                        time.sleep(1)
                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                        maDBH = sh.cell(2, 3, **('row', 'column')).value
                        maDBthanhpho = sh.cell(2, 8, **('row', 'column')).value
                        maDBtinh = sh.cell(2, 9, **('row', 'column')).value
                        click_hieuchinh = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb27'''))).click()
                        time.sleep(2)
                        WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                        time.sleep(2)
                        inputs = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                        WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                        time.sleep(1)
                        ngayhachtoan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru18::content'))).clear()
                        ngayhachtoan = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru18::content'))).send_keys(todaynow())
                        dong_hach_toan = WebDriverWait(driver, 40).until(EC.presence_of_all_elements_located((By.XPATH, '//*[@id="pc1:tblHTCT::db"]/table/tbody/tr')))
                        sodong = len(dong_hach_toan)
                        print('Số dòng:', sodong)
                        time.sleep(1)
                        danh_sach_NDKT = []
                        print('--- BẮT ĐẦU TRÍCH XUẤT DỮ LIỆU ---')
                        for j in range(int(sodong)):
                            time.sleep(1)
                            COA_element = WebDriverWait(driver, 40).until(EC.visibility_of_element_located((By.ID, f'''pc1:tblHTCT:{j}:it7::content''')))
                            COA = driver.execute_script('return arguments[0].textContent || arguments[0].innerText;', COA_element).strip()
                            NDKT = COA[8:12]
                            danh_sach_NDKT.append(NDKT)
                            print(f'''Dòng {j} lấy được Mã NDKT: {NDKT}''')
                        for j in range(int(sodong)):
                            time.sleep(1)
                            NDKT_hientai = danh_sach_NDKT[j]
                            print(f'''Đang xử lý Dòng {j} - Điền NDKT: {NDKT_hientai}''')
                            click_hieuchinh12doan = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT:{j}:cb4'''))).click()
                            time.sleep(3)
                            WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                            time.sleep(2)
                            WebDriverWait(driver, 30).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))
                            WebDriverWait(driver, 40).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                            maCAP = driver.find_element(By.XPATH, "//input[@id='j_id__ctru31::content']").get_attribute('value')
                            print(maCAP)
                            maQHNS = driver.find_element(By.XPATH, "//input[@id='j_id__ctru38::content']").get_attribute('value')
                            print(maQHNS, type(maQHNS))
                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).clear()
                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru24::content'))).send_keys(NDKT_hientai)
                            WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).clear()
                            if int(maCAP) < 3:
                                if '-PGD số' not in tenKBA:
                                    maDBHC = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBtinh)
                                else:
                                    maDBHC = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBH)
                            elif maCAP == '3':
                                if '-PGD số' not in tenKBA:
                                    maDBHC = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBthanhpho)
                                else:
                                    maDBHC = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBH)
                            elif maCAP == '4':
                                for n in range(1, sh.max_row + 1):
                                    if str(sh.cell(n, 4, **('row', 'column')).value) == str(maQHNS):
                                        maDBHC1 = sh.cell(n, 5, **('row', 'column')).value
                                        print(maDBHC1)
                                        maDBHC = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru45::content'))).send_keys(maDBHC1)
                                        continue
                                        time.sleep(1)
                                        click_luu = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="cb2"]'))).click()
                                        time.sleep(1)
                                        driver.switch_to.default_content()
                                        if not chuyen_vao_iframe_hieuchinh_c203(driver, 60, **('timeout',)):
                                            raise TimeoutException('Không trở lại được iframe C2-03 sau khi lưu COA')
                                        WebDriverWait(driver, 50).until((lambda d: d.execute_script('\n                        return !Array.from(document.querySelectorAll(\'iframe[title="Content"]\'))\n                            .some(frame => frame.offsetParent !== null);\n                    ')))
                                        WebDriverWait(driver, 50).until(EC.presence_of_element_located((By.ID, 'pc1:tblHTCT')))
                                        if j + 1 < int(sodong):
                                            WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, f'''pc1:tblHTCT:{j + 1}:cb4''')))
                                            continue
                                            click_luuhoanthien = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='cb7']"))).click()
                                            WebDriverWait(driver, 65).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, '#j_id__ctru17 > td.xu.x4z > label')))
                                            WebDriverWait(driver, 50).until_not(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[id*='j_id'][id$='\\:\\:f'][title='Content']")))
                                            time.sleep(2)
                                            driver.switch_to.parent_frame()
                                            time.sleep(2)
                                        else:
                                            print('bang ke')
                WebDriverWait(driver, 50).until(EC.element_to_be_clickable((By.ID, 'j_id__ctru4:r1:0:cb26')))
                button = driver.find_element(By.ID, 'j_id__ctru4:r1:0:cb26')
                driver.execute_script('arguments[0].click();', button)
                continue
                return None



    
    def check_sodu():
        tenKBA = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'j_id__ctru4:r1:0:it35::content'))).text
        print(tenKBA, type(tenKBA))
        tenUser = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, 'j_id__ctru4:pt_gl1'))).text[10:]
        print(tenUser, type(tenUser))
        if is_file_excel_available():
            wb_ds1 = load_workbook('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS1.xlsx')
            sh_ds1 = wb_ds1.active
            print('File DS1.xlsx tồn tại!')
            if sh_ds1['C1'].value != 1:
                data = get_google_sheet_data()
                if data:
                    valid_tenKBA = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                    if tenKBA not in valid_tenKBA:
                        script = f'''\n                        var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                        var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                        var alertWidth = 200;\n                        var alertHeight = 150;\n                        var leftPosition = (screenWidth - alertWidth) / 2;\n                        var topPosition = (screenHeight - alertHeight) / 5;\n                        var alert = document.createElement(\'div\');\n                        alert.style.position = \'fixed\';\n                        alert.style.left = leftPosition + \'px\';\n                        alert.style.top = topPosition + \'px\';\n                        alert.style.width = alertWidth + \'px\';\n                        alert.style.height = alertHeight + \'px\';\n                        alert.style.backgroundColor = \'#FAFAD2\';\n                        alert.style.textAlign = \'center\';\n                        alert.style.paddingTop = \'16px\';\n                        alert.style.fontSize = \'18px\';\n                        alert.style.border = \'2px dashed red\';\n                        alert.style.zIndex = \'9999\';\n                        alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenKBA}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                        document.body.appendChild(alert);\n                        \n                    '''
                        driver.execute_script(script)
                        driver.implicitly_wait(2)
                        print('Không tìm thấy tên trong danh sách')
                        return None
                    time_cho = None()
                    time.sleep(int(time_cho) / 3 if time_cho else 0)
                else:
                    decrypted = BytesIO()
                    with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
                        office_file = msoffcrypto.OfficeFile(file)
                        office_file.load_key('kbcm@1234', **('password',))
                        office_file.decrypt(decrypted)
                        None(None, None, None)
                    with None:
                        if not None:
                            pass
                    decrypted.seek(0)
                    wb_ds = load_workbook(decrypted, True, **('data_only',))
                    ws_ds = wb_ds['Sheet1']
                    valid_tenKBA = (lambda .0: [ cell.value for cell in .0 if cell.value ])(ws_ds['A'])
                    if tenKBA not in valid_tenKBA:
                        script = f'''\n                        var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                        var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                        var alertWidth = 200;\n                        var alertHeight = 150;\n                        var leftPosition = (screenWidth - alertWidth) / 2;\n                        var topPosition = (screenHeight - alertHeight) / 5;\n                        var alert = document.createElement(\'div\');\n                        alert.style.position = \'fixed\';\n                        alert.style.left = leftPosition + \'px\';\n                        alert.style.top = topPosition + \'px\';\n                        alert.style.width = alertWidth + \'px\';\n                        alert.style.height = alertHeight + \'px\';\n                        alert.style.backgroundColor = \'#FAFAD2\';\n                        alert.style.textAlign = \'center\';\n                        alert.style.paddingTop = \'16px\';\n                        alert.style.fontSize = \'18px\';\n                        alert.style.border = \'2px dashed red\';\n                        alert.style.zIndex = \'9999\';\n                        alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenKBA}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                        document.body.appendChild(alert);\n                        \n                    '''
                        driver.execute_script(script)
                        driver.implicitly_wait(2)
                        print('Không tìm thấy tên trong danh sách')
                        return None
                    time_cho = None()
                    time.sleep(int(time_cho) / 3 if time_cho else 0)
            else:
                decrypted = BytesIO()
                with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
                    office_file = msoffcrypto.OfficeFile(file)
                    office_file.load_key('kbcm@1234', **('password',))
                    office_file.decrypt(decrypted)
                    None(None, None, None)
                with None:
                    if not None:
                        pass
                decrypted.seek(0)
                wb_ds = load_workbook(decrypted, True, **('data_only',))
                ws_ds = wb_ds['Sheet1']
                valid_tenKBA = (lambda .0: [ cell.value for cell in .0 if cell.value ])(ws_ds['A'])
                if tenKBA not in valid_tenKBA:
                    script = f'''\n                    var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                    var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                    var alertWidth = 200;\n                    var alertHeight = 150;\n                    var leftPosition = (screenWidth - alertWidth) / 2;\n                    var topPosition = (screenHeight - alertHeight) / 5;\n                    var alert = document.createElement(\'div\');\n                    alert.style.position = \'fixed\';\n                    alert.style.left = leftPosition + \'px\';\n                    alert.style.top = topPosition + \'px\';\n                    alert.style.width = alertWidth + \'px\';\n                    alert.style.height = alertHeight + \'px\';\n                    alert.style.backgroundColor = \'#FAFAD2\';\n                    alert.style.textAlign = \'center\';\n                    alert.style.paddingTop = \'16px\';\n                    alert.style.fontSize = \'18px\';\n                    alert.style.border = \'2px dashed red\';\n                    alert.style.zIndex = \'9999\';\n                    alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenKBA}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                    document.body.appendChild(alert);\n                    \n                '''
                    driver.execute_script(script)
                    driver.implicitly_wait(2)
                    print('Không tìm thấy tên trong danh sách')
                    return None
                time_cho = None()
                time.sleep(int(time_cho) / 3 if time_cho else 0)
        else:
            data = get_google_sheet_data()
            if data:
                valid_tenKBA = (lambda .0: [ row[0] for row in .0 if row[0] ])(data[1:])
                if tenKBA not in valid_tenKBA:
                    script = f'''\n                    var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                    var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                    var alertWidth = 200;\n                    var alertHeight = 150;\n                    var leftPosition = (screenWidth - alertWidth) / 2;\n                    var topPosition = (screenHeight - alertHeight) / 5;\n                    var alert = document.createElement(\'div\');\n                    alert.style.position = \'fixed\';\n                    alert.style.left = leftPosition + \'px\';\n                    alert.style.top = topPosition + \'px\';\n                    alert.style.width = alertWidth + \'px\';\n                    alert.style.height = alertHeight + \'px\';\n                    alert.style.backgroundColor = \'#FAFAD2\';\n                    alert.style.textAlign = \'center\';\n                    alert.style.paddingTop = \'16px\';\n                    alert.style.fontSize = \'18px\';\n                    alert.style.border = \'2px dashed red\';\n                    alert.style.zIndex = \'9999\';\n                    alert.innerHTML = \'<strong>Thông báo</strong><br><span style="font-size: 13px;">Tính năng này của Hỗ trợ DVC chưa kích hoạt đối với Kho Bạc/User của bạn, nhắn <strong>{tenKBA}</strong> cho tác giả Lync: <strong>hainh02</strong> - zalo <strong>0947043474</strong> để được kích hoạt</span>\';\n                    document.body.appendChild(alert);\n                    \n                '''
                    driver.execute_script(script)
                    driver.implicitly_wait(2)
                    print('Không tìm thấy tên trong danh sách')
                    return None
                time_cho = None()
                time.sleep(int(time_cho) / 3 if time_cho else 0)
        wb_kb = load_workbook('Ma-KB.xlsx')
        sh_kb = wb_kb.active
        current_year = datetime.datetime.now().year
        current_date = datetime.datetime.now()
        first_day_of_month = current_date.replace(1, **('day',))
        first_date = first_day_of_month.strftime('%Y-%m-%d')
        print(first_date)
        current_date = current_date.strftime('%Y-%m-%d')
        print('Ngày đầu tiên của tháng hiện tại là:', first_date)
        print('Ngày hiện tại theo định dạng yyyy-mm-dd:', current_date)
        for j in range(int(tuhs.get()) - 1, int(denhs.get())):
            time.sleep(1)
            WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:pc1:t7:{j}:j_id__ctru574pc2''')))
            element_js_path = f'''document.querySelector("#j_id__ctru4\\\\:r1\\\\:0\\\\:pc1\\\\:t7\\\\:{j}\\\\:j_id__ctru574pc2")'''
            driver.execute_script(f'''{element_js_path}.click();''')
            time.sleep(2)
            WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="j_id__ctru4:r1:0:t1::db"]/table/tbody/tr')))
            sodong = len(driver.find_elements(By.XPATH, '//*[@id="j_id__ctru4:r1:0:t1::db"]/table/tbody/tr'))
            print(sodong)
            for i in range(0, int(sodong)):
                print('in dong', i)
                time.sleep(1)
                if 'Ủy nhiệm chi' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                    print('Ủy nhiệm chi')
                    WebDriverWait(driver, 60).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                    sotien = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:j_id__ctru466pc2'''))).text
                    sotien = int(sotien.replace('.', ''))
                    print('Số tiền:', sotien, type(sotien))
                    time.sleep(1)
                    unc_js_path = f'''document.querySelector("#j_id__ctru4\\\\:r1\\\\:0\\\\:t1\\\\:{i}\\\\:cl5")'''
                    driver.execute_script(f'''{unc_js_path}.click();''')
                    time.sleep(2)
                    WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                    time.sleep(2)
                    taikhoantg = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, '//*[@id="j_id__ctru47::content"]'))).text
                    sotaikhoantg = taikhoantg[0:4]
                    cap = taikhoantg[5:6]
                    qhns = taikhoantg[7:14]
                    ctmt = taikhoantg[15:]
                    print(sotaikhoantg, cap, qhns, ctmt)
                    time.sleep(1)
                    click_dong = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'cb4'))).click()
                    WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="cb4"]')))
                    time.sleep(1)
                    driver.switch_to.parent_frame()
                    driver.execute_script("window.open('');")
                    time.sleep(1)
                    driver.switch_to.window(driver.window_handles[-1])
                    time.sleep(1)
                    driver.get(f'''https://tkptnv.vst.gov.vn/xmlpserver/BAOCAO_TABMIS/PUBLISHER/REPORT/P_BAOCAOSODU_12_COA_FINAL.xdo?&p_cap_ns={cap}&p_capngansach=4&p_capngansach1=4&p_capns={cap}&p_chitiet=2&p_ctmt_1={ctmt}&p_chitiet=2&p_dat={sh_kb['E3'].value}&p_denngayhieuluc={current_date}&p_donvilap={sh_kb['E3'].value}&p_dvqhns={qhns}&p_dvsdns={qhns}&p_dvt=1&p_dvt1=1&p_dvt_bcn10=1000&p_dvt_usd=1&p_h_dvt=1&p_h_dvt_b3=1&p_h_dvt_bando=UNKOWN&p_h_hienthi=1&p_h_khobac_MS02=3&p_h_khobac_final=3_{sh_kb['E3'].value}&p_h_khobac_publisher={sh_kb['E3'].value}&p_h_khobachuyen_chuoi={sh_kb['E3'].value}&p_h_khobactinh_chuoi={sh_kb['E2'].value}&p_h_loaibaocao_dau3=2&p_h_nhom_muc=6&p_h_trangthai=K&p_hdr_makb=1&p_kb_huyen={sh_kb['E3'].value}&p_kb_tinh={sh_kb['E2'].value}&p_kb_xephang=2&p_kbtw=0001&p_khobachuyen={sh_kb['E3'].value}&p_khobactinh={sh_kb['E2'].value}&p_khobactw=0001&p_loai_sodu_tk=A&p_ma_loai_tiente=VND&p_manguon5=1&p_nhom_muc=4&p_noidungbaocao=3&p_phanquyenbaocao=TVSD12COA&p_stt=MA_TAIKHOAN&p_taikhoan_1={sotaikhoantg}&p_tigia=1&p_tonghopchitiet=0&p_trangthai=2&p_tungayhieuluc={first_date}''')
                    
                    try:
                        WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'idUser'))).is_enabled()
                        time.sleep(1)
                        user_input = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'idUser')))
                        user_input.click()
                        actions = ActionChains(driver)
                        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).send_keys(Keys.DELETE)
                        actions.perform()
                        user_input.send_keys(sh_kb['D2'].value)
                        time.sleep(1)
                        pass_input = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'idPassword')))
                        pass_input.click()
                        actions = ActionChains(driver)
                        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).send_keys(Keys.DELETE)
                        actions.perform()
                        pass_input.send_keys(sh_kb['D3'].value)
                        time.sleep(2)
                        click_login = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'btn_login')))
                        click_login.click()
                    finally:
                        pass
                    time.sleep(1)
                    driver.get(f'''https://tkptnv.vst.gov.vn/xmlpserver/BAOCAO_TABMIS/PUBLISHER/REPORT/P_BAOCAOSODU_12_COA_FINAL.xdo?&p_cap_ns={cap}&p_capngansach=4&p_capngansach1=4&p_capns={cap}&p_chitiet=2&p_ctmt_1={ctmt}&p_chitiet=2&p_dat={sh_kb['E3'].value}&p_denngayhieuluc={current_date}&p_donvilap={sh_kb['E3'].value}&p_dvqhns={qhns}&p_dvsdns={qhns}&p_dvt=1&p_dvt1=1&p_dvt_bcn10=1000&p_dvt_usd=1&p_h_dvt=1&p_h_dvt_b3=1&p_h_dvt_bando=UNKOWN&p_h_hienthi=1&p_h_khobac_MS02=3&p_h_khobac_final=3_{sh_kb['E3'].value}&p_h_khobac_publisher={sh_kb['E3'].value}&p_h_khobachuyen_chuoi={sh_kb['E3'].value}&p_h_khobactinh_chuoi={sh_kb['E2'].value}&p_h_loaibaocao_dau3=2&p_h_nhom_muc=6&p_h_trangthai=K&p_hdr_makb=1&p_kb_huyen={sh_kb['E3'].value}&p_kb_tinh={sh_kb['E2'].value}&p_kb_xephang=2&p_kbtw=0001&p_khobachuyen={sh_kb['E3'].value}&p_khobactinh={sh_kb['E2'].value}&p_khobactw=0001&p_loai_sodu_tk=A&p_ma_loai_tiente=VND&p_manguon5=1&p_nhom_muc=4&p_noidungbaocao=3&p_phanquyenbaocao=TVSD12COA&p_stt=MA_TAIKHOAN&p_taikhoan_1={sotaikhoantg}&p_tigia=1&p_tonghopchitiet=0&p_trangthai=2&p_tungayhieuluc={first_date}''')
                    WebDriverWait(driver, 100).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, '//*[@id="xdo:docframe0"]')))
                    tiengui = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '/html/body/table[2]/tbody/tr[3]/td[20]/p/span'))).text
                    print('Số dư tiền gửi:', tiengui)
                    tiengui_hienthi = tiengui.replace('-', '')
                    print('tiền gửi hiển thị:', tiengui_hienthi)
                    tiengui_number = int(tiengui.replace(',', '')) * -1
                    print('Số dư tiền gửi mới:', tiengui_number, type(tiengui_number))
                    driver.switch_to.parent_frame()
                    time.sleep(2)
                    sign_out_link = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.LINK_TEXT, 'Sign Out'))).click()
                    print('Đã click nút Sign Out')
                    driver.close()
                    driver.switch_to.window(driver.window_handles[0])
                    time.sleep(2)
                    chrome_options.add_argument('--disable-cache')
                    if tiengui_number is not None:
                        if tiengui_number >= sotien:
                            script = f'''\n                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                            var alertWidth = 200;\n                            var alertHeight = 120;\n                            var leftPosition = (screenWidth - alertWidth) / 2;\n                            var topPosition = (screenHeight - alertHeight) / 5;\n                            var alert = document.createElement(\'div\');\n                            alert.id = \'customAlert\';\n                            alert.style.position = \'fixed\';\n                            alert.style.left = leftPosition + \'px\';\n                            alert.style.top = topPosition + \'px\';\n                            alert.style.width = alertWidth + \'px\';\n                            alert.style.height = alertHeight + \'px\';\n                            alert.style.backgroundColor = \'#FAFAD2\';\n                            alert.style.textAlign = \'center\';\n                            alert.style.paddingTop = \'16px\';\n                            alert.style.fontSize = \'18px\';\n                            alert.style.border = \'2px dashed red\';\n                            alert.style.zIndex = \'9999\';\n                            alert.innerHTML = \'<strong>Thông báo</strong><br><br><span style="font-size: 13px;">Số dư tài khoản {taikhoantg} là:</span><span style="font-size: 13px; font-weight: bold;"> {tiengui_hienthi} =></span><span style="font-size: 13px; font-weight: bold;color: blue"> đủ để chi.</span>\';\n                            document.body.appendChild(alert);\n                            \n                            // chờ 7 giây sau đó tự đóng thông báo\n                            setTimeout(function() {{\n                                var alertToRemove = document.getElementById(\'customAlert\');\n                                if (alertToRemove) {{\n                                    document.body.removeChild(alertToRemove);\n                                }}\n                            }}, 7000); \n                        '''
                            driver.execute_script(script)
                            time.sleep(7)
                        elif tiengui_number < sotien:
                            script = f'''\n                            var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n                            var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n                            var alertWidth = 200;\n                            var alertHeight = 120;\n                            var leftPosition = (screenWidth - alertWidth) / 2;\n                            var topPosition = (screenHeight - alertHeight) / 5;\n                            var alert = document.createElement(\'div\');\n                            alert.id = \'customAlert\';\n                            alert.style.position = \'fixed\';\n                            alert.style.left = leftPosition + \'px\';\n                            alert.style.top = topPosition + \'px\';\n                            alert.style.width = alertWidth + \'px\';\n                            alert.style.height = alertHeight + \'px\';\n                            alert.style.backgroundColor = \'#FAFAD2\';\n                            alert.style.textAlign = \'center\';\n                            alert.style.paddingTop = \'16px\';\n                            alert.style.fontSize = \'18px\';\n                            alert.style.border = \'2px dashed red\';\n                            alert.style.zIndex = \'9999\';\n                            alert.innerHTML = \'<strong>Thông báo</strong><br><br><span style="font-size: 13px;">Số dư tài khoản {taikhoantg} là:</span><span style="font-size: 13px; font-weight: bold;"> {tiengui_hienthi} =></span><span style="font-size: 13px; font-weight: bold;color: red"> Không đủ để chi.</span>\';\n                            document.body.appendChild(alert);\n\n                            setTimeout(function() {{\n                                var alertToRemove = document.getElementById(\'customAlert\');\n                                if (alertToRemove) {{\n                                    document.body.removeChild(alertToRemove);\n                                }}\n                            }}, 7000);\n                        '''
                            driver.execute_script(script)
                            time.sleep(7)
                        else:
                            print('Không lọc hoặc không tìm thấy số dư tài khoản này')
                            thongbaomaNH('Không check được số dư tài khoản này')
                            time.sleep(7)

                    continue
                if 'Giấy rút dự toán Ngân sách Nhà nước' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                    sotien = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:j_id__ctru480pc2'''))).text
                    sotien = int(sotien.replace('.', ''))
                    print('Số tiền:', sotien)
                    time.sleep(2)
                    urlbcdt = sh_kb['H4'].value.strip()
                    wb_bcdt = load_workbook(urlbcdt)
                    sh_bcdt = wb_bcdt.active
                    wb_grdt = Workbook()
                    click_in = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                    time.sleep(1)
                    solan = 0
                    tongsolan = 5
                    if solan < tongsolan:
                        
                        try:
                            WebDriverWait(driver, 30).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                            time.sleep(2)
                            WebDriverWait(driver, 60).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
                            script = '\n                        var element = document.evaluate("//*[contains(text(), \'Tài khoản:\')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;\n                        if (element) {\n                            return element.textContent;\n                        } else {\n                            return null;\n                        }\n                        '
                            taikhoandt = driver.execute_script(script)
                            if taikhoandt:
                                sotaikhoandt = taikhoandt[11:15]
                                cap = taikhoandt[16:17]
                                qhns = taikhoandt[18:25]
                                ctmt_full = driver.find_element(By.XPATH, "(//*[contains(text(), 'Mã CTMT, DA:')])").text
                                ctmt = ctmt_full[13:]
                                print(sotaikhoandt, cap, qhns, ctmt)
                        finally:
                            pass
                        solan += 1
                        print('Số lần lặp:', solan)
                        except TimeoutException:
                            solan = solan + 1
                            print('Số lần lặp:', solan)
                        except NoSuchElementException:
                            solan = solan + 1
                            print('Số lần lặp:', solan)
                        except JavascriptException:
                            e = None
                            
                            try:
                                solan = solan + 1
                                print('Lần lặp:', solan)
                            finally:
                                e = None
                                del e
                            e = None
                            del e
                            continue
                            ws = wb_grdt.active
                            jrtableframes = driver.find_elements(By.XPATH, '//*[@class="jrtableframe"]')
                            num_jrtableframes = len(jrtableframes)
                            for frame_index in range(1, num_jrtableframes + 1):
                                if num_jrtableframes == 1 or frame_index == 1:
                                    start_index = 12
                                else:
                                    start_index = 6
                                div_elements = driver.find_elements(By.XPATH, f'''(//*[@class="jrtableframe"])[{frame_index}]/div''')
                                div_elements = div_elements[start_index:-1]
                                for i in range(0, len(div_elements), 6):
                                    row_data = []
                                    for div in div_elements[i:i + 6]:
                                        span_elements = div.find_elements(By.XPATH, './/span/span/span')
                                        div_data = (lambda .0: [ span.text for span in .0 if span ])(span_elements)
                                        row_data.extend(div_data)
                                    if row_data:
                                        ws.append(row_data)
                                        continue
                                        continue
                                        for row in ws.iter_rows(1, ws.max_row, 6, 6, **('min_row', 'max_row', 'min_col', 'max_col')):
                                            for cell in row:
                                                if cell.value and isinstance(cell.value, str):
                                                    cell_value = cell.value.replace('.', '')
                                                    if cell_value.isdigit():
                                                        cell.value = int(cell_value)
                                                cell.number_format = '#,##0'
                                        totals = { }
                                        for row in range(1, ws.max_row + 1):
                                            code = ws[f'''B{row}'''].value
                                            amount = ws[f'''F{row}'''].value
                                            
                                            try:
                                                amount = float(amount) if amount is not None else 0
                                            finally:
                                                pass
                                            except ValueError:
                                                continue
                                            if code in totals:
                                                totals[code] += amount
                                            else:
                                                totals[code] = amount

                                        row_index = 1
                                        for code, total in totals.items():
                                            ws[f'''P{row_index}'''] = code
                                            ws[f'''Q{row_index}'''] = total
                                            ws[f'''Q{row_index}'''].number_format = '#,##0'
                                            row_index += 1
                                        wb_grdt.save('data-GRDT.xlsx')
                                        wb_grdt.close()
                                        wb = load_workbook('data-GRDT.xlsx')
                                        sh = wb.active
                                        data = { }
                                        for row in range(1, sh.max_row + 1):
                                            value_d = sh[f'''D{row}'''].value
                                            value_e = sh[f'''E{row}'''].value
                                            key = f'''{value_d},{value_e}'''
                                            value_f = sh[f'''F{row}'''].value
                                            if key in data:
                                                data[key] += value_f
                                            else:
                                                data[key] = value_f
                                        row = 1
                                        for key, value in data.items():
                                            key_list = key.split(',')
                                            sh[f'''G{row}'''] = qhns
                                            if ctmt:
                                                sh[f'''H{row}'''] = ctmt
                                            else:
                                                sh[f'''H{row}'''] = '00000'
                                            sh[f'''I{row}'''] = key_list[0]
                                            sh[f'''J{row}'''] = key_list[1]
                                            sh[f'''K{row}'''].number_format = '#,##0'
                                            sh[f'''K{row}'''] = value
                                            row += 1
                                        sh.insert_rows(1)
                                        sh['G1'] = 'QHNS'
                                        sh['G1'].font = Font(True, **('bold',))
                                        sh['G1'].alignment = Alignment('center', **('horizontal',))
                                        sh['H1'] = 'CTMT'
                                        sh['H1'].font = Font(True, **('bold',))
                                        sh['H1'].alignment = Alignment('center', **('horizontal',))
                                        sh['I1'] = 'Nhóm Ngành'
                                        sh['I1'].font = Font(True, **('bold',))
                                        sh['I1'].alignment = Alignment('center', **('horizontal',))
                                        sh['J1'] = 'Nguồn'
                                        sh['J1'].font = Font(True, **('bold',))
                                        sh['J1'].alignment = Alignment('center', **('horizontal',))
                                        sh['K1'] = 'Số tiền'
                                        sh['K1'].font = Font(True, **('bold',))
                                        sh['K1'].alignment = Alignment('center', **('horizontal',))
                                        sh['L1'] = 'Dự toán'
                                        sh['L1'].font = Font(True, **('bold',))
                                        sh['L1'].alignment = Alignment('center', **('horizontal',))
                                        sh['M1'] = 'Còn lại'
                                        sh['M1'].font = Font(True, **('bold',))
                                        sh['M1'].alignment = Alignment('center', **('horizontal',))
                                        sh['P1'] = 'Nhóm NDKT'
                                        sh['P1'].font = Font(True, **('bold',))
                                        sh['P1'].alignment = Alignment('center', **('horizontal',))
                                        sh['Q1'] = 'Tổng tiền'
                                        sh['Q1'].font = Font(True, **('bold',))
                                        sh['Q1'].alignment = Alignment('center', **('horizontal',))
                                        sh.column_dimensions['F'].width = 13
                                        sh.column_dimensions['I'].width = 13
                                        sh.column_dimensions['K'].width = 13
                                        sh.column_dimensions['L'].width = 13
                                        sh.column_dimensions['M'].width = 13
                                        sh.column_dimensions['P'].width = 13
                                        sh.column_dimensions['Q'].width = 13
                                        if cap == '4':
                                            sh['C2'] = '800'
                                        wb.save('data-GRDT.xlsx')
                                        print('Đã lấy xong dữ liệu')
                                        click_dong = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'ctb1'))).click()
                                        WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="cb4"]')))
                                        time.sleep(1)
                                        driver.switch_to.parent_frame()
                                        if sh_kb['G4'].value == 1:
                                            bcdt_data = { }
                                            for row in sh_bcdt.iter_rows(2, True, **('min_row', 'values_only')):
                                                (qhns, nganh, ctmt, nguon, sotien) = (row[2], row[4], row[5], row[7], row[11])
                                                bcdt_data[(qhns, nganh, ctmt, nguon)] = sotien
                                            for row in sh.iter_rows(2, **('min_row',)):
                                                (qhns, nganh, ctmt, nguon, _) = (row[6].value, row[7].value, row[8].value, row[9].value, row[10].value)
                                                key = (qhns, ctmt, nganh, nguon)
                                                if key in bcdt_data:
                                                    cot_12 = sh.cell(row[0].row, 12, bcdt_data[key], **('row', 'column', 'value'))
                                                    cot_12.number_format = '#,##0'
                                                    
                                                    try:
                                                        sotien_cot12 = cot_12.value
                                                        sotien_cot11 = row[10].value
                                                        if isinstance(sotien_cot12, (int, float)) and isinstance(sotien_cot11, (int, float)):
                                                            sotien_cot13 = int(sotien_cot12) - int(sotien_cot11)
                                                        else:
                                                            raise ValueError('Giá trị cột 12 hoặc 11 không phải là số hợp lệ')
                                                    finally:
                                                        pass
                                                    except ValueError:
                                                        e = None
                                                        
                                                        try:
                                                            print(f'''Lỗi khi chuyển đổi số: {e}''')
                                                            sotien_cot13 = 0
                                                        finally:
                                                            e = None
                                                            del e
                                                        e = None
                                                        del e
                                                        cot_13 = sh.cell(row[0].row, 13, sotien_cot13, **('row', 'column', 'value'))
                                                        cot_13.number_format = '#,##0'
                                                        if sotien_cot13 < 0:
                                                            sh.cell(row[0].row, 13, **('row', 'column')).font = Font('FF0000', **('color',))
                                                        else:
                                                            sh.cell(row[0].row, 13, **('row', 'column')).font = Font('0000FF', **('color',))


                                            wb.save('data-GRDT.xlsx')
                                            os.startfile('data-GRDT.xlsx')
                                            print('Đã mở file data-GRDT.xlsx')
                                            wb_bcdt.close()
                                            wb_grdt = load_workbook('data-GRDT.xlsx')
                                            sh_grdt = wb_grdt.active
                                            update_data = { }
                                            for row in sh_grdt.iter_rows(2, True, **('min_row', 'values_only')):
                                                (qhns, nganh, ctmt, nguon, value_m) = (row[6], row[8], row[7], row[9], row[12])
                                                key = (qhns, nganh, ctmt, nguon)
                                                update_data[key] = value_m
                                            wb_bcdt = load_workbook(urlbcdt)
                                            sh_bcdt = wb_bcdt.active
                                            for row in sh_bcdt.iter_rows(2, **('min_row',)):
                                                (qhns, nganh, ctmt, nguon) = (row[2].value, row[4].value, row[5].value, row[7].value)
                                                key = (qhns, nganh, ctmt, nguon)
                                                if key in update_data:
                                                    row[11].value = update_data[key]
                                                    row[11].number_format = '#,##0'
                                                    continue
                                                    wb_bcdt.save(urlbcdt)
                                                    wb_bcdt.close()
                                                    print('Cập nhật BCDT thành công!')
                                                else:
                                                    actions = ActionChains(driver)
                                                    actions.key_down(Keys.ALT).send_keys('n')
                                                    actions.perform()
                                                    WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.XPATH, '//*[@id="cb4"]')))
                                                    time.sleep(1)
                                                    driver.switch_to.parent_frame()
                                                    driver.execute_script("window.open('');")
                                                    time.sleep(1)
                                                    driver.switch_to.window(driver.window_handles[-1])
                                                    time.sleep(1)
                                                    driver.get(f'''https://tkptnv.vst.gov.vn/xmlpserver/BAOCAO_TABMIS/PUBLISHER/REPORT/P_R_B503_1.xdo?p_chuong={sh['C2'].value}&p_ctmt1=0-z&p_daTt2=\'\'&p_dat={sh_kb['E3'].value}&p_denngayhieuluc={current_date}&p_donvisudungngansach={qhns}&p_dvt=1&p_dvt_bcn10=1000&p_dvt_usd=1&p_h_count_kbhuyen=1&p_h_count_kbtinh=1&p_h_dsdonvilap=\'\'&p_h_dvt_b3=1&p_h_khobac_final=3_{sh_kb['E3'].value}&p_h_khobac_publisher={sh_kb['E3'].value}&p_h_khobachuyen_chuoi={sh_kb['E3'].value}&p_h_khobactinh_chuoi={sh_kb['E2'].value}&p_h_nguontonghop=0-z&p_h_taikhoan=0-z&p_hdr_makb=1&p_kb_xephang=2&p_machuong5={sh['C2'].value}&p_makhobachuyen={sh_kb['E3'].value}&p_makhobachuyen_final={sh_kb['E3'].value}&p_makhobactinh={sh_kb['E2'].value}&p_makhobactinh_final={sh_kb['E2'].value}&p_makhobactw=0001&p_manguon5=1&p_manguonchi={sh['J2'].value}&p_nganh_kt={sh['I2'].value}&p_ngaythangin={current_date}&p_niendo=2024&p_phanquyenbaocao=B503&p_taikhoan=0-z&p_tencapngansach={cap}&p_thoigianttsp=1&p_trangthai=2&p_tungayhieuluc={first_date}''')
                                                    
                                                    try:
                                                        WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'details-button'))).is_enabled()
                                                        click_advance = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'details-button'))).click()
                                                        click_tieptuc = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'proceed-link'))).click()
                                                        time.sleep(2)
                                                    finally:
                                                        pass
                                                    
                                                    try:
                                                        WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'idUser'))).is_enabled()
                                                        time.sleep(2)
                                                        user_input = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'idUser')))
                                                        user_input.click()
                                                        actions = ActionChains(driver)
                                                        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).send_keys(Keys.DELETE)
                                                        actions.perform()
                                                        user_input.send_keys(sh_kb['D2'].value)
                                                        time.sleep(1)
                                                        pass_input = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'idPassword')))
                                                        pass_input.click()
                                                        actions = ActionChains(driver)
                                                        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).send_keys(Keys.DELETE)
                                                        actions.perform()
                                                        pass_input.send_keys(sh_kb['D3'].value)
                                                        time.sleep(2)
                                                        click_login = WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, 'btn_login')))
                                                        click_login.click()
                                                    finally:
                                                        pass
                                                    time.sleep(1)
                                                    driver.get(f'''https://tkptnv.vst.gov.vn/xmlpserver/BAOCAO_TABMIS/PUBLISHER/REPORT/P_R_B503_1.xdo?p_chuong={sh['C2'].value}&p_ctmt1=0-z&p_daTt2=\'\'&p_dat={sh_kb['E3'].value}&p_denngayhieuluc={current_date}&p_donvisudungngansach={qhns}&p_dvt=1&p_dvt_bcn10=1000&p_dvt_usd=1&p_h_count_kbhuyen=1&p_h_count_kbtinh=1&p_h_dsdonvilap=\'\'&p_h_dvt_b3=1&p_h_khobac_final=3_{sh_kb['E3'].value}&p_h_khobac_publisher={sh_kb['E3'].value}&p_h_khobachuyen_chuoi={sh_kb['E3'].value}&p_h_khobactinh_chuoi={sh_kb['E2'].value}&p_h_nguontonghop=0-z&p_h_taikhoan=0-z&p_hdr_makb=1&p_kb_xephang=2&p_machuong5={sh['C2'].value}&p_makhobachuyen={sh_kb['E3'].value}&p_makhobachuyen_final={sh_kb['E3'].value}&p_makhobactinh={sh_kb['E2'].value}&p_makhobactinh_final={sh_kb['E2'].value}&p_makhobactw=0001&p_manguon5=1&p_manguonchi={sh['J2'].value}&p_nganh_kt={sh['I2'].value}&p_ngaythangin={current_date}&p_niendo=2024&p_phanquyenbaocao=B503&p_taikhoan=0-z&p_tencapngansach={cap}&p_thoigianttsp=1&p_trangthai=2&p_tungayhieuluc={first_date}''')
                                                    WebDriverWait(driver, 100).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, '//*[@id="xdo:docframe0"]')))
                                                    dutoan = WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, '/html/body/table[2]/tbody/tr[15]/td[24]/p/span'))).text
                                                    print('Số tiền dự toán:', dutoan)
                                                    dutoan_number = int(dutoan.replace(',', ''))
                                                    sh['L2'].value = dutoan_number
                                                    sh['L2'].number_format = '#,##0'
                                                    sh['M2'].value = sh['L2'].value - sh['K2'].value
                                                    sh['M2'].number_format = '#,##0'
                                                    driver.switch_to.parent_frame()
                                                    time.sleep(2)
                                                    driver.execute_script('document.querySelector(\'a[href*="/signout.jsp"]\').click();')
                                                    print('Đã click nút Sign Out')
                                                    driver.close()
                                                    driver.switch_to.window(driver.window_handles[0])
                                                    chrome_options.add_argument('--disable-cache')
                                                    wb.save('data-GRDT.xlsx')
                                                    os.startfile('data-GRDT.xlsx')
                                                    time.sleep(5)
                                                    print('bảng kê')
                                                    continue
                                                    continue
                                                    return None





    
    def kiem_tra_mau_so_20(driver):
        '''
    Kiểm tra trùng lặp đối tượng thụ hưởng trên Mẫu số 20.
    Trả về dict: {status, errors, total_rows}
    '''
        js_code = '\n    (function() {\n        const doc = document;\n        const text = doc.body ? (doc.body.innerText || "") : "";\n\n        // 1. Chỉ chạy nếu đúng là Mẫu số 20\n        if (!text.includes("Mẫu số 20")) {\n            return { status: "skipped", reason: "Không phải Mẫu số 20" };\n        }\n\n        // 2. Inject CSS\n        if (!doc.getElementById(\'mau20-styles\')) {\n            const style = doc.createElement(\'style\');\n            style.id = \'mau20-styles\';\n            style.innerHTML = `\n            @keyframes marching-ants-anim {\n                to { background-position: 8px 0, -8px 100%, 0 -8px, 100% 8px; }\n            }\n            @keyframes mau20-blink-anim {\n                0%, 100% { background-color: #FFCDD2; }\n                50%      { background-color: #FFF3E0; }\n            }\n            .mau20-dup-error {\n                background-color: #FFCDD2 !important;\n                animation: mau20-blink-anim 0.8s ease-in-out infinite !important;\n            }\n            .mau20-dup-error::before {\n                content: "";\n                position: absolute;\n                inset: 0;\n                border-radius: 2px;\n                background-image:\n                    linear-gradient(90deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(90deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(0deg,  #d32f2f 50%, transparent 50%),\n                    linear-gradient(0deg,  #d32f2f 50%, transparent 50%);\n                background-repeat: repeat-x, repeat-x, repeat-y, repeat-y;\n                background-size: 8px 2px, 8px 2px, 2px 8px, 2px 8px;\n                background-position: 0 0, 0 100%, 0 0, 100% 0;\n                animation: marching-ants-anim 0.6s linear infinite;\n                pointer-events: none;\n                z-index: 10;\n            }\n            .mau20-dup-error span {\n                color: #7a0000 !important;\n                background-color: transparent !important;\n            }\n            .mau20-label-blue {\n                background-color: #cfe2ff !important;\n                color: #084298 !important;\n                outline: 2px solid #0d6efd !important;\n                border-radius: 3px;\n                display: inline-block;\n                padding: 1px 4px;\n                font-weight: bold;\n            }\n            `;\n            doc.head.appendChild(style);\n        }\n\n        // 3. Tô xanh chữ "Mẫu số 20"\n        const spans = doc.querySelectorAll(\'span\');\n        spans.forEach(span => {\n            if (span.querySelector(\'span\') === null) {\n                const t = span.textContent.replace(/\\u00A0/g, \' \').trim();\n                if (t.includes(\'Mẫu số 20\')) {\n                    span.classList.add(\'mau20-label-blue\');\n                }\n            }\n        });\n\n        // 4. Hàm tiện ích\n        function extractInnerSpanText(el) {\n            if (!el) return "";\n            const innerSpans = el.querySelectorAll(\'span\');\n            for (let i = innerSpans.length - 1; i >= 0; i--) {\n                if (innerSpans[i].querySelector(\'span\') === null) {\n                    return innerSpans[i].textContent.replace(/\\u00A0/g, \' \').trim();\n                }\n            }\n            return el.textContent.replace(/\\u00A0/g, \' \').trim();\n        }\n        function normalizeSTK(stk) { return (stk || "").replace(/[\\s\\-\\.]/g, \'\'); }\n        function normalizeTen(ten) { return (ten || "").replace(/\\s+/g, \' \').trim(); }\n        function parseLeft(el) {\n            const m = el && el.style && el.style.left ? el.style.left.match(/([-0-9.]+)pt/) : null;\n            return m ? parseFloat(m[1]) : 0;\n        }\n\n        // 5. Quét bảng jrtableframe\n        const tables = doc.querySelectorAll(\'.jrtableframe\');\n        if (!tables || tables.length === 0) return { status: "no_table", errors: [], total_rows: 0 };\n\n        const allRows = [];\n        tables.forEach(table => {\n            const children = Array.from(table.children);\n            const markerIndices = [];\n            children.forEach((child, idx) => {\n                if (child.className && typeof child.className === \'string\' \n                    && child.className.indexOf(\'jrcel cel_REPORT_COUNT\') !== -1) {\n                    markerIndices.push(idx);\n                }\n            });\n\n            for (let m = 0; m < markerIndices.length; m++) {\n                const startIdx = markerIndices[m];\n                const endIdx = (m + 1 < markerIndices.length) ? markerIndices[m + 1] : children.length;\n                const groupDivs = children.slice(startIdx, endIdx);\n\n                if (groupDivs.length < 5) continue;\n\n                const rowDivs = groupDivs.slice(0, 5);\n                rowDivs.sort((a, b) => parseLeft(a) - parseLeft(b));\n\n                const stt      = extractInnerSpanText(rowDivs[0]);\n                const ten      = extractInnerSpanText(rowDivs[1]);\n                const stk      = extractInnerSpanText(rowDivs[2]);\n                const nganHang = extractInnerSpanText(rowDivs[3]);\n                const soTien   = extractInnerSpanText(rowDivs[4]);\n\n                if (!/^\\d+$/.test(stt)) continue;\n\n                allRows.push({ stt, ten, stk, nganHang, soTien, divs: rowDivs });\n            }\n        });\n\n        // 6. Kiểm tra trùng lặp (Tên + STK)\n        const groupMap = new Map();\n        allRows.forEach(row => {\n            const key = normalizeTen(row.ten) + \'|||\' + normalizeSTK(row.stk);\n            if (!groupMap.has(key)) groupMap.set(key, []);\n            groupMap.get(key).push(row);\n        });\n\n        let errors = [];\n        const highlightSet = new Set();\n\n        groupMap.forEach((rows) => {\n            if (rows.length > 1) {\n                const ten = rows[0].ten;\n                const stk = rows[0].stk;\n                const sttList = rows.map(r => r.stt).join(\', \');\n                errors.push(\'[Mẫu số 20] Trùng lặp đối tượng: "\' + ten \n                          + \'" (STK: \' + stk + \') xuất hiện \' + rows.length \n                          + \' lần tại STT: \' + sttList);\n                rows.forEach(r => r.divs.forEach(d => highlightSet.add(d)));\n            }\n        });\n\n        highlightSet.forEach(div => div.classList.add(\'mau20-dup-error\'));\n\n        // 7. Hiển thị Toast\n        const toastId = \'mau20-toast\';\n        let existing = doc.getElementById(toastId);\n        if (existing) existing.remove();\n\n        const toast = doc.createElement(\'div\');\n        toast.id = toastId;\n\n        if (errors.length > 0) {\n            toast.style.cssText = `\n                position: fixed; top: 15px; left: 15px; z-index: 99999;\n                background-color: #fff3e0; border-left: 5px solid #d32f2f;\n                color: #333; padding: 12px 20px 12px 15px; border-radius: 4px;\n                box-shadow: 0 4px 12px rgba(0,0,0,0.15); font-family: sans-serif;\n                font-size: 13px; max-width: 450px; line-height: 1.4; max-height: 80vh; overflow-y: auto;\n            `;\n            let msgHtml = errors.map(m => \n                \'<div style="margin-bottom:5px;border-bottom:1px dashed #f5c396;padding-bottom:4px;">• \' + m + \'</div>\'\n            ).join(\'\');\n            toast.innerHTML = `\n                <div style="font-weight:bold;color:#d32f2f;margin-bottom:8px;font-size:14px;">\n                    ⚠️ MẪU SỐ 20 — PHÁT HIỆN TRÙNG LẶP\n                </div>\n                ${msgHtml}\n            `;\n        } else {\n            toast.style.cssText = `\n                position: fixed; top: 15px; left: 15px; z-index: 99999;\n                background-color: #d4edda; border-left: 5px solid #28a745;\n                color: #155724; padding: 12px 20px; border-radius: 4px;\n                box-shadow: 0 4px 12px rgba(0,0,0,0.15); font-family: sans-serif;\n                font-size: 14px; font-weight: bold;\n            `;\n            toast.innerText = "✅ Mẫu số 20: Không có dữ liệu trùng lặp! (" + allRows.length + " dòng)";\n        }\n\n        const closeBtn = doc.createElement(\'div\');\n        closeBtn.innerHTML = \'×\';\n        closeBtn.style.cssText = \'position:absolute;top:5px;right:10px;cursor:pointer;font-size:18px;font-weight:bold;color:#999;\';\n        closeBtn.onclick = () => toast.remove();\n        toast.appendChild(closeBtn);\n        doc.body.appendChild(toast);\n\n        setTimeout(() => { if (toast.parentNode) toast.remove(); }, 20000);\n\n        return { status: "success", errors: errors, total_rows: allRows.length };\n    })();\n    '
        return driver.execute_script(js_code)

    
    def bangke():
        sodong = len(driver.find_elements(By.XPATH, '//*[@id="j_id__ctru4:r1:0:t1::db"]/table/tbody/tr'))
        print('Số dòng:', sodong)
        found_bk09 = False
        for i in range(int(sodong)):
            time.sleep(2)
            print('in dong:', i)
            if 'Bảng thanh toán lương cho đối tượng thụ hưởng' == WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cl5'''))).text:
                found_bk09 = True
                print(f'''--- Phát hiện Bảng thanh toán lương (Mẫu số 20) ở dòng {i} ---''')
                WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.ID, f'''j_id__ctru4:r1:0:t1:{i}:cb12'''))).click()
                time.sleep(2)
                WebDriverWait(driver, 30).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
                time.sleep(4)
                ket_qua = kiem_tra_mau_so_20(driver)
                if ket_qua and ket_qua.get('status') == 'success':
                    if ket_qua.get('errors'):
                        print(f'''⚠️  Phát hiện {len(ket_qua['errors'])} cảnh báo trùng lặp!''')
                        for err in ket_qua['errors']:
                            print('  -', err)
                    else:
                        print(f'''✅ Không có lỗi trùng lặp. Tổng cộng {ket_qua.get('total_rows', 0)} dòng.''')
                else:
                    print(f'''ℹ️  Bỏ qua: {ket_qua}''')
            input('>>> Nhấn Enter để đóng chứng từ và tiếp tục...')
            
            try:
                WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'cb1'))).click()
                WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.ID, 'cb1')))
            finally:
                pass
            
            try:
                WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'ctb1'))).click()
                WebDriverWait(driver, 35).until_not(EC.presence_of_element_located((By.ID, 'ctb1')))
            finally:
                pass
            time.sleep(2)
            driver.switch_to.parent_frame()
            print('Đã check xong Mẫu số 20')
            continue
            return None



    DM_TIEUMUC_RAW = '\n#1000=Thuế thu nhập cá nhân\n1001=Thuế thu nhập từ tiền lương, tiền công\n1003=Thuế thu nhập từ hoạt động sản xuất, kinh doanh của cá nhân\n1004=Thuế thu nhập từ đầu tư vốn của cá nhân\n1005=Thuế thu nhập từ chuyển nhượng vốn (không gồm chuyển nhượng chứng khoán)\n1006=Thuế thu nhập từ chuyển nhượng bất động sản, nhận thừa kế và nhận quà tặng là bất động sản\n1007=Thuế thu nhập từ trúng thưởng\n1008=Thuế thu nhập từ bản quyền, nhượng quyền thương mại\n1012=Thuế thu nhập từ thừa kế, quà biếu, quà tặng khác trừ bất động sản\n1014=Thuế thu nhập từ hoạt động cho thuê tài sản\n1015=Thuế thu nhập từ chuyển nhượng chứng khoán\n1049=Thuế thu nhập cá nhân khác\n#1050=Thuế thu nhập doanh nghiệp\n1052=Thuế thu nhập doanh nghiệp từ hoạt động sản xuất kinh doanh (gồm cả dịch vụ trong lĩnh vực dầu khí)\n1053=Thuế thu nhập doanh nghiệp từ chuyển nhượng bất động sản\n1055=Thuế thu nhập doanh nghiệp từ hoạt động chuyển nhượng vốn\n1056=Thuế thu nhập doanh nghiệp từ hoạt động thăm dò và khai thác dầu, khí (không kể thuế thu nhập doanh nghiệp thu theo hiệp định, hợp đồng thăm dò, khai thác dầu khí)\n1057=Thuế thu nhập doanh nghiệp từ hoạt động xổ số kiến thiết\n1058=Thuế thu nhập doanh nghiệp bổ sung theo quy định về thuế tối thiểu toàn cầu\n1099=Khác\n#1150=Thu nhập sau thuế thu nhập\n1151=Lợi nhuận sau thuế còn lại sau khi trích lập các quỹ\n1153=Lợi nhuận sau thuế còn lại sau khi trích lập các quỹ từ hoạt động xổ số kiến thiết\n1154=Thu nhập từ cổ tức được chia từ phần vốn nhà nước đầu tư tại doanh nghiệp\n1155=Thu từ lợi nhuận được chia từ phần vốn nhà nước đầu tư tại doanh nghiệp\n1199=Khác\n#1250=Thu tiền cấp quyền khai thác tài nguyên\n1251=Thu tiền cấp quyền khai thác khoáng sản đối với Giấy phép do cơ quan trung ương cấp phép\n1252=Thu tiền cấp quyền khai thác khoáng sản đối với Giấy phép do Ủy ban nhân dân tỉnh cấp phép\n1253=Thu tiền cấp quyền khai thác tài nguyên nước đối với giấy phép do cơ quan trung ương cấp phép\n1254=Thu tiền cấp quyền khai thác tài nguyên nước đối với giấy phép do cơ quan địa phương cấp phép\n1255=Thu tiền sử dụng khu vực biển do cơ quan trung ương cấp phép\n1256=Thu tiền cấp quyền hàng không\n1257=Thu tiền sử dụng rừng, tiền thuê rừng\n1258=Thu tiền sử dụng khu vực biển do cơ quan địa phương cấp phép\n1259=Thu tiền đấu giá biển số xe ô tô\n1261=Thu tiền cấp quyền sử dụng kho số viễn thông, tài nguyên Internet, phổ tần số vô tuyến điện, quỹ đạo vệ tinh\n1299=Thu từ các tài nguyên khác\n#1300=Thuế sử dụng đất nông nghiệp\n1301=Đất trồng cây hàng năm\n1302=Đất trồng cây lâu năm\n1303=Đất trong rừng\n1304=Đất nuôi trồng thủy sản\n1305=Đất làm muối\n1349=Đất dùng cho mục đích khác\n#1400=Thu tiền sử dụng đất\n1401=Đất được nhà nước giao\n1405=Đất xen kẹp (phần đất không đủ rộng để cấp đất theo dự án đầu tư)\n1406=Đất dôi dư (phần đất khi đo thực tế lớn hơn so với giấy chứng nhận quyền sử dụng đất hoặc so với diện tích đất được cấp có thẩm quyền giao)\n1407=Tiền chuyển mục đích sử dụng đất đối với đất do cơ quan, đơn vị, tổ chức thuộc Nhà nước quản lý\n1408=Đất thực hiện dự án đầu tư xây dựng nhà ở để bán hoặc để bán kết hợp cho thuê\n1411=Đất được nhà nước công nhận quyền sử dụng đất\n1412=Thu tiền sử dụng đất Dự án Cảng hàng không Quốc tế Long Thành, tỉnh Đồng Nai\n1413=Thu tiền sử dụng đất các dự án quan trọng quốc gia khác\n1449=Khác\n#1550=Thuế tài nguyên\n1551=Dầu, condensate (không kể thuế tài nguyên thu theo hiệp định, hợp đồng)\n1552=Nước thủy điện\n1553=Khoáng sản kim loại\n1555=Khoáng sản phi kim loại\n1556=Thủy, hải sản\n1557=Sản phẩm của rừng tự nhiên\n1558=Nước thiên nhiên khác\n1561=Yến sào thiên nhiên\n1562=Khí thiên nhiên (không kể thuế tài nguyên thu theo hiệp định, hợp đồng)\n1563=Khí than (không kể thuế tài nguyên thu theo hiệp định, hợp đồng)\n1599=Tài nguyên khoáng sản khác\n#1600=Thuế sử dụng đất phi nông nghiệp\n1601=Thu từ đất ở tại nông thôn\n1602=Thu từ đất ở tại đô thị\n1603=Thu từ đất sản xuất, kinh doanh phi nông nghiệp\n1649=Thu từ đất phi nông nghiệp khác\n#1700=Thuế giá trị gia tăng\n1701=Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)\n1702=Thuế giá trị gia tăng hàng nhập khẩu\n1704=Thuế giá trị gia tăng từ hoạt động thăm dò và khai thác dầu, khí (gồm cả thuế giá trị gia tăng thu đối với dầu, khí khai thác theo hiệp định, hợp đồng thăm dò, khai thác dầu, khí bán ra trong nước)\n1705=Thuế giá trị gia tăng từ hoạt động xổ số kiến thiết\n1749=Hàng hóa, dịch vụ khác\n#1750=Thuế tiêu thụ đặc biệt\n1751=Hàng nhập khẩu\n1753=Thuốc lá điếu, xì gà sản xuất trong nước\n1754=Rượu sản xuất trong nước\n1755=Ô tô dưới 24 chỗ ngồi sản xuất, lắp ráp trong nước\n1756=Xăng các loại sản xuất trong nước\n1757=Các dịch vụ, hàng hóa khác sản xuất trong nước\n1758=Bia sản xuất trong nước\n1761=Thuế tiêu thụ đặc biệt từ hoạt động xổ số kiến thiết\n1762=Thuốc lá, xì gà nhập khẩu bán ra trong nước\n1763=Rượu nhập khẩu bán ra trong nước\n1764=Xe ô tô dưới 24 chỗ ngồi các loại nhập khẩu bán ra trong nước\n1765=Xăng các loại nhập khẩu bán ra trong nước\n1766=Các dịch vụ, hàng hóa khác nhập khẩu bán ra trong nước\n1767=Bia nhập khẩu bán ra trong nước\n1799=Khác\n#1850=Thuế xuất khẩu\n1851=Thuế xuất khẩu\n1852=Thuế xuất khẩu qua biên giới đất liền\n#1900=Thuế nhập khẩu\n1901=Thuế nhập khẩu\n1902=Thuế nhập khẩu qua biên giới đất liền\n#1950=Thuế nhập khẩu bổ sung đối với hàng hóa nhập khẩu vào Việt Nam\n1951=Thuế chống bán phá giá\n1952=Thuế chống trợ cấp\n1953=Thuế chống phân biệt đối xử\n1954=Thuế tự vệ\n1999=Thuế phòng vệ khác\n#2000=Thuế bảo vệ môi trường\n2001=Xăng sản xuất trong nước (trừ etanol)\n2002=Dầu Diezel sản xuất trong nước\n2003=Dầu hỏa sản xuất trong nước\n2004=Dầu mazut, dầu mỡ nhờn sản xuất trong nước\n2005=Than đá sản xuất trong nước\n2006=Dung dịch hydro, chloro, fluoro, carbon sản xuất trong nước\n2007=Túi ni lông sản xuất trong nước\n2008=Thuốc diệt cỏ thuộc loại hạn chế sử dụng sản xuất trong nước\n2009=Nhiên liệu bay sản xuất trong nước\n2011=Thuốc trừ mối thuộc loại hạn chế sử dụng sản xuất trong nước\n2012=Thuốc bảo quản lâm sản thuộc loại hạn chế sử dụng sản xuất trong nước\n2013=Thuốc khử trùng kho thuộc loại hạn chế sử dụng sản xuất trong nước\n2019=Sản phẩm hàng hóa khác sản xuất trong nước\n2021=Sản phẩm, hàng hóa nhập khẩu\n2022=Thuế bảo vệ môi trường mặt hàng xăng (trừ etanol) bán ra trong nước\n2023=Thuế bảo vệ môi trường mặt hàng dầu diezel bán ra trong nước\n2024=Thuế bảo vệ môi trường mặt hàng dầu hỏa bán ra trong nước\n2025=Thuế bảo vệ môi trường mặt hàng dầu mazut, dầu mỡ nhờn bán ra trong nước\n2026=Thuế bảo vệ môi trường mặt hàng nhiên liệu bay bán ra trong nước\n2041=Xăng nhập khẩu bán ra trong nước\n2042=Nhiên liệu bay nhập khẩu bán ra trong nước\n2043=Diezel nhập khẩu bán ra trong nước\n2044=Dầu hỏa nhập khẩu bán ra trong nước\n2045=Dầu mazut, dầu nhờn, mỡ nhờn nhập khẩu bán ra trong nước\n2046=Than đá nhập khẩu bán ra trong nước\n2047=Các hàng hóa nhập khẩu khác bán ra trong nước\n2048=Sản phẩm, hàng hóa trong nước khác\n2049=Khác\n#2100=Phí trong lĩnh vực khác\n2106=Phí thẩm định tiêu chuẩn, điều kiện hành nghề theo quy định của pháp luật~Để phản ánh thu các khoản phí thẩm định tiêu chuẩn, điều kiện hành nghề khác quy định nhưng chưa có tên riêng trong Luật phí, lệ phí số 97/2015/QH13.\n2107=Phí tuyển dụng, dự thi nâng ngạch, thăng hạng công chức, viên chức\n2108=Phí thẩm định cấp giấy chứng nhận lưu hành sản phẩm, hàng hóa theo quy định của pháp luật\n2111=Phí xác minh giấy tờ, tài liệu\n2146=Thu nợ phí xăng dầu\n2147=Thu nợ phí thuộc lĩnh vực công nghiệp, xây dựng\n2148=Thu nợ phí thuộc lĩnh vực giáo dục và đào tạo.\n#2150=Phí thuộc lĩnh vực nông nghiệp, lâm nghiệp, thủy sản\n2151=Phí kiểm dịch (kiểm dịch động vật, thực vật, sản phẩm động vật)\n2152=Phí giám sát khử trùng vật thể thuộc diện kiểm dịch thực vật\n2153=Phí kiểm soát giết mổ động vật\n2157=Phí bảo vệ nguồn lợi thủy sản\n2162=Phí bình tuyển, công nhận cây mẹ, cây đầu dòng, vườn giống cây lâm nghiệp, rừng giống\n2163=Phí phòng, chống dịch bệnh cho động vật\n2164=Phí bảo hộ giống trong lĩnh vực nông nghiệp, lâm nghiệp, thủy sản\n2165=Phí kiểm nghiệm an toàn thực phẩm nông nghiệp, lâm nghiệp, thủy sản nhập khẩu\n2166=Phí thẩm định trong lĩnh vực nông nghiệp\n2167=Phí đăng kiểm an toàn kỹ thuật tàu cá, kiểm định trang thiết bị nghề cá\n#2200=Phí thuộc lĩnh vực ngoại giao\n2206=Phí xác nhận đăng ký công dân\n2207=Phí cấp thị thực và các giấy tờ có liên quan đến xuất nhập cảnh Việt Nam cho người nước ngoài\n2208=Phí tiếp nhận và vận chuyển đơn, chứng cứ của công dân và pháp nhân Việt Nam\n2211=Phí chứng nhận lãnh sự và hợp pháp hóa lãnh sự\n#2250=Phí thuộc lĩnh vực công nghiệp, thương mại, đầu tư, xây dựng\n2251=Phí chứng nhận xuất xứ hàng hóa (C/O)\n2254=Phí thẩm định hồ sơ mua bán, thuê, cho thuê tàu, thuyền, tàu bay\n2255=Phí thẩm định đầu tư, dự án đầu tư\n2262=Phí xử lý vụ việc cạnh tranh\n2263=Phí thẩm định cấp phép sử dụng vật liệu nổ công nghiệp\n2264=Phí trong lĩnh vực hóa chất\n2265=Phí thẩm định điều kiện, tiêu chuẩn ngành nghề thuộc lĩnh vực công nghiệp, thương mại, xây dựng\n2266=Phí cung cấp thông tin doanh nghiệp\n2267=Phí sử dụng công trình kết cấu hạ tầng, công trình dịch vụ, tiện ích công cộng trong khu vực cửa khẩu\n#2300=Phí thuộc lĩnh vực giao thông vận tải\n2301=Phí thuộc lĩnh vực đường bộ (không bao gồm phí sử dụng đường bộ thu qua đầu phương tiện ô tô)\n2302=Phí thuộc lĩnh vực đường thủy nội địa\n2303=Phí thuộc lĩnh vực đường biển (không bao gồm phí bảo đảm hàng hải)\n2316=Phí thuộc lĩnh vực hàng không\n2323=Phí sử dụng kết cấu hạ tầng đường sắt\n2324=Phí sử dụng đường bộ thu qua đầu phương tiện ô tô\n2325=Phí bảo đảm hàng hải\n#2350=Phí thuộc lĩnh vực thông tin và truyền thông\n2351=Phí sử dụng tần số vô tuyến điện\n2352=Phí duy trì sử dụng tài nguyên Internet\n2353=Phí sử dụng mã, số viễn thông\n2361=Phí quyền hoạt động viễn thông\n2362=Phí thẩm định điều kiện hoạt động viễn thông\n2363=Phí thẩm định điều kiện hoạt động bưu chính\n2364=Phí dịch vụ duy trì hệ thống kiểm tra trạng thái chứng thư số\n2365=Phí quyền cung cấp dịch vụ truyền hình trả tiền\n2366=Phí thẩm định nội dung, kịch bản trò chơi điện tử trên mạng\n2367=Phí thẩm định và chứng nhận hợp chuẩn, hợp quy về an toàn thông tin\n2368=Phí thẩm định cấp giấy phép kinh doanh sản phẩm, dịch vụ an toàn thông tin mạng\n#2400=Phí thuộc lĩnh vực an ninh, quốc phòng\n2404=Phí phòng cháy, chữa cháy\n2416=Phí sát hạch cấp chứng chỉ nghiệp vụ bảo vệ\n2418=Phí thẩm định điều kiện, tiêu chuẩn hành nghề thuộc lĩnh vực an ninh, quốc phòng\n2421=Phí khai thác và sử dụng thông tin trong cơ sở dữ liệu quốc gia về dân cư\n2422=Phí thẩm định cấp giấy phép sản xuất, kinh doanh sản phẩm mật mã dân sự; giấy chứng nhận hợp chuẩn sản phẩm mật mã dân sự; giấy chứng nhận hợp quy sản phẩm mật mã dân sự\n#2450=Phí thuộc lĩnh vực văn hóa, thể thao, du lịch\n2452=Phí tham quan\n2453=Phí thẩm định văn hóa phẩm\n2455=Phí thẩm định tiêu chuẩn, điều kiện hành nghề thuộc lĩnh vực văn hóa, thể thao, du lịch\n2456=Phí thư viện\n2457=Phí bảo quản ký gửi và sử dụng tài liệu lưu trữ\n2458=Phí đăng ký quyền tác giả, quyền liên quan đến quyền tác giả\n#2500=Phí thuộc lĩnh vực khoa học và công nghệ\n2504=Phí sở hữu trí tuệ\n2505=Phí cấp mã số, mã vạch\n2506=Phí sử dụng dịch vụ trong lĩnh vực năng lượng nguyên tử\n2507=Phí thẩm định an toàn phóng xạ, bức xạ, an ninh hạt nhân\n2508=Phí thẩm định kế hoạch ứng phó sự cố bức xạ, hạt nhân\n2511=Phí thẩm định điều kiện cấp giấy phép đăng ký dịch vụ hỗ trợ ứng dụng năng lượng nguyên tử\n2512=Phí thẩm định hợp đồng chuyển giao công nghệ\n2513=Phí thẩm định điều kiện hoạt động về khoa học, công nghệ\n#2550=Phí thuộc lĩnh vực y tế\n2561=Phí thẩm định hoạt động, tiêu chuẩn, điều kiện hành nghề thuộc lĩnh vực y tế\n2565=Phí thẩm định cấp giấy giám định y khoa\n2566=Phí thẩm định cấp giấy phép lưu hành, nhập khẩu, xuất khẩu, công bố trang thiết bị y tế\n2567=Phí thẩm định cấp phép lưu hành, nhập khẩu, xác nhận, công bố\n#2600=Phí thuộc lĩnh vực tài nguyên và môi trường\n2618=Phí bảo vệ môi trường đối với nước thải\n2622=Phí bảo vệ môi trường đối với khí thải\n2624=Phí bảo vệ môi trường đối với khai thác khoáng sản là dầu thô và khí thiên nhiên\n2625=Phí bảo vệ môi trường đối với khai thác khoáng sản còn lại\n2626=Phí thẩm định cấp giấy chứng nhận lưu hành tự do (CFS) sản phẩm, hàng hóa đo đạc và bản đồ khi xuất khẩu, nhập khẩu\n2627=Phí thẩm định hồ sơ cấp giấy chứng nhận quyền sử dụng đất\n2628=Phí thẩm định đánh giá trữ lượng khoáng sản\n2631=Phí khai thác, sử dụng nguồn nước\n2632=Phí thẩm định điều kiện hành nghề thuộc lĩnh vực tài nguyên môi trường\n2633=Phí khai thác, sử dụng tài liệu, dữ liệu tài nguyên và môi trường (không bao gồm Phí khai thác và sử dụng tài liệu dầu khí)\n2634=Phí thẩm định báo cáo đánh giá tác động môi trường; Phí thẩm định phương án cải tạo, phục hồi môi trường và phương án cải tạo, phục hồi môi trường bổ sung\n2635=Phí thẩm định kế hoạch bảo vệ môi trường trong hoạt động phá dỡ tàu biển\n2636=Phí xác nhận đủ điều kiện về bảo vệ môi trường trong nhập khẩu phế liệu làm nguyên liệu sản xuất\n2637=Phí khai thác, sử dụng thông tin dữ liệu đo đạc và bản đồ\n2638=Phí khai thác và sử dụng tài liệu dầu khí\n#2650=Phí thuộc lĩnh vực tài chính, ngân hàng, bảo hiểm\n2652=Phí dịch vụ thanh toán trong hoạt động của Kho bạc nhà nước\n2663=Phí hải quan\n2664=Phí quản lý, giám sát hoạt động chứng khoán, bảo hiểm, kế toán, kiểm toán\n2665=Phí thẩm định tiêu chuẩn, điều kiện hành nghề thuộc lĩnh vực tài chính\n2666=Phí hải quan đối với chuyến bay của nước ngoài đến các Cảng hàng không Việt Nam\n#2700=Phí thuộc lĩnh vực tư pháp\n2701=Án phí\n2703=Phí cung cấp thông tin về giao dịch bảo đảm\n2706=Phí thi hành án dân sự\n2707=Phí thực hiện ủy thác tư pháp về dân sự có yếu tố nước ngoài\n2715=Phí công chứng\n2716=Phí chứng thực\n2717=Phí thẩm định điều kiện hoạt động thuộc lĩnh vực tư pháp\n2718=Phí đăng ký giao dịch bảo đảm\n2721=Phí sử dụng thông tin\n2722=Phí cấp mã số sử dụng cơ sở dữ liệu về giao dịch bảo đảm\n#2750=Lệ phí quản lý nhà nước liên quan đến quyền và nghĩa vụ của công dân\n2751=Lệ phí quốc tịch\n2752=Lệ phí cấp hộ chiếu\n2763=Lệ phí cấp giấy phép lao động cho người nước ngoài làm việc tại Việt Nam\n2766=Lệ phí tòa án\n2767=Lệ phí đăng ký cư trú\n2768=Lệ phí cấp chứng minh nhân dân, căn cước công dân\n2771=Lệ phí hộ tịch\n2772=Lệ phí cấp phép hoạt động đưa người lao động đi làm việc có thời hạn ở nước ngoài\n2773=Lệ phí đăng ký nuôi con nuôi\n2774=Lệ phí cấp phép các tổ chức nuôi con nuôi\n#2800=Lệ phí quản lý nhà nước liên quan đến quyền sở hữu, quyền sử dụng tài sản\n2801=Lệ phí trước bạ nhà đất\n2802=Lệ phí trước bạ ô tô\n2803=Lệ phí trước bạ tàu thủy, thuyền\n2804=Lệ phí trước bạ tài sản khác\n2805=Lệ phí cấp giấy chứng nhận quyền sử dụng đất, quyền sở hữu nhà, tài sản gắn liền với đất\n2815=Lệ phí cấp giấy phép xây dựng\n2824=Lệ phí trước bạ xe máy\n2825=Lệ phí trước bạ tàu bay\n2826=Lệ phí cấp giấy phép quy hoạch\n2827=Lệ phí quản lý phương tiện giao thông\n2828=Lệ phí trong lĩnh vực hàng hải\n2831=Lệ phí sở hữu trí tuệ\n#2850=Lệ phí quản lý nhà nước liên quan đến sản xuất, kinh doanh\n2852=Lệ phí đăng ký kinh doanh\n2853=Lệ phí về cấp chứng nhận, cấp bằng, cấp chứng chỉ, cấp phép, cấp giấy phép, cấp giấy chứng nhận, điều chỉnh giấy chứng nhận đối với các hoạt động, các ngành nghề kinh doanh theo quy định của pháp luật\n2854=Lệ phí cấp phép đặt chi nhánh, văn phòng đại diện của các tổ chức nước ngoài tại Việt Nam\n2861=Lệ phí đăng ký doanh nghiệp\n2862=Lệ phí môn bài mức (bậc) 1~Mức (bậc) 1 là mức nộp lệ phí cao nhất\n2863=Lệ phí môn bài mức (bậc) 2~Mức (bậc) 2 là mức nộp lệ phí cao thứ hai\n2864=Lệ phí môn bài mức (bậc) 3~Mức (bậc) 3 là mức nộp lệ phí thấp nhất\n2865=Lệ phí phân bổ kho số viễn thông, phân bổ, cấp tài nguyên Internet\n2866=Lệ phí cấp và dán tem kiểm soát băng, đĩa có chương trình\n2867=Lệ phí chuyển nhượng chứng chỉ, tín chỉ giảm phát thải khí nhà kính\n2868=Lệ phí cấp tên định danh người gửi dùng trong hoạt động quảng cáo trên mạng\n2871=Lệ phí trong lĩnh vực tiêu chuẩn, đo lường chất lượng\n2872=Lệ phí đăng ký các quyền đối với tàu bay\n#3000=Lệ phí quản lý nhà nước đặc biệt về chủ quyền quốc gia\n3001=Lệ phí ra, vào cảng\n3002=Lệ phí đi qua vùng đất, vùng biển (không bao gồm lệ phí hàng hóa phương tiện quá cảnh)\n3003=Lệ phí hàng hóa, phương tiện quá cảnh\n3007=Lệ phí hoa hồng chữ ký trong lĩnh vực dầu khí\n#3050=Lệ phí quản lý nhà nước trong các lĩnh vực khác\n3064=Lệ phí cấp chứng chỉ hành nghề dịch vụ thú y; chế phẩm sinh học, vi sinh vật, hóa chất, chất xử lý cải tạo môi trường trong nuôi trồng thủy sản, chăn nuôi\n3065=Lệ phí cấp chứng nhận kiểm dịch động vật, sản phẩm động vật trên cạn; thủy sản nhập khẩu, quá cảnh, tạm nhập tái xuất, chuyển cửa khẩu\n3066=Lệ phí cấp chứng chỉ hành nghề luật sư\n3067=Lệ phí cấp thẻ công chứng viên\n3068=Lệ phí cấp chứng chỉ hành nghề quản tài viên\n3071=Lệ phí cấp giấy chứng nhận thuyết minh viên\n3072=Lệ phí công nhận chất lượng vật tư nông nghiệp được phép lưu hành tại Việt Nam\n3073=Lệ phí cấp giấy phép xuất khẩu, nhập khẩu giống, nguồn gen cây trồng nông nghiệp\n3074=Lệ phí cấp giấy phép khai thác, hoạt động thủy sản\n3075=Lệ phí khác\n#3200=Thu tiền bán hàng hóa, vật tư dự trữ Quốc gia\n3201=Lương thực\n3202=Nhiên liệu\n3203=Vật tư kỹ thuật\n3204=Trang thiết bị kỹ thuật\n3249=Khác\n#3300=Thu tiền bán và thanh lý nhà thuộc sở hữu nhà nước\n3301=Bán nhà thuộc sở hữu nhà nước không gắn với chuyển mục đích sử dụng đất\n3302=Thanh lý nhà thuộc sở hữu nhà nước\n3349=Khác\n#3350=Thu từ bán và thanh lý tài sản khác\n3351=Mô tô\n3352=Ô tô con, ô tô tải\n3353=Xe chuyên dùng\n3354=Tàu, thuyền\n3355=Đồ gỗ\n3356=Trang thiết bị kỹ thuật chuyên dụng\n3362=Thu bán cây đứng\n3363=Thu tiền bán tài sản, vật tư thu hồi thuộc kết cấu hạ tầng đường sắt\n3364=Thu từ bồi thường tài sản\n3365=Thu tiền bán tài sản nhà nước khác\n3399=Các tài sản khác\n#3400=Thu tiền bán tài sản vô hình\n3402=Quyền đánh bắt hải sản\n3403=Quyền hàng hải\n3404=Quyền hàng không\n3405=Bằng phát minh, sáng chế\n3406=Bản quyền, nhãn hiệu thương mại\n3449=Khác\n#3450=Thu từ bán tài sản được xác lập quyền sở hữu nhà nước\n3451=Tài sản không xác định được chủ sở hữu\n3452=Tài sản bị chôn giấu, chìm đắm\n3453=Tài sản không có người được nhận thừa kế\n3454=Tài sản tự nguyện chuyển giao cho Nhà nước\n3455=Tài sản chuyển giao cho Nhà nước theo cam kết\n3499=Khác\n#3600=Tiền cho thuê mặt đất, mặt nước\n3601=Tiền thuê mặt đất hàng năm\n3602=Tiền thuê mặt nước hàng năm\n3603=Thu tiền thuê mặt đất, mặt nước từ các hoạt động thăm dò, khai thác dầu khí\n3604=Thu tiền cho thuê mặt đất, mặt nước trong khu công nghiệp, khu chế xuất\n3605=Tiền thuê mặt đất thu một lần cho cả thời gian thuê\n3606=Tiền thuê mặt nước thu một lần cho cả thời gian thuê\n3607=Tiền thuê mặt biển thu hàng năm\n3608=Tiền thuê mặt biển thu một lần cho cả thời gian thuê\n3611=Tiền thuê đất Dự án Cảng hàng không Quốc tế Long Thành, tỉnh Đồng Nai\n3612=Tiền thuê đất các dự án quan trọng quốc gia khác\n3649=Khác\n#3650=Thu từ tài sản Nhà nước giao các tổ chức kinh tế\n3652=Khấu hao cơ bản nhà thuộc sở hữu nhà nước\n3653=Thu hồi vốn của Nhà nước từ cổ phần hóa\n3654=Thanh lý tài sản cố định của Nhà nước\n3655=Thu hồi vốn của Nhà nước từ chuyển nhượng vốn nhà nước\n3656=Thu hồi vốn của Nhà nước từ sắp xếp lại doanh nghiệp theo hình thức khác\n3699=Khác\n#3750=Thu từ dầu thô theo hiệp định, hợp đồng\n3751=Thuế tài nguyên\n3752=Thuế thu nhập doanh nghiệp\n3753=Lợi nhuận sau thuế được chia của Chính phủ Việt Nam\n3754=Dầu lãi được chia của Chính phủ Việt Nam\n3755=Thuế đặc biệt\n3756=Phụ thu về dầu\n3757=Thu chênh lệch giá dầu\n3799=Khác\n#3800=Thu từ khí thiên nhiên, khí than theo hiệp định, hợp đồng\n3801=Thuế tài nguyên\n3802=Thuế thu nhập doanh nghiệp\n3803=Khí lãi được chia của Chính phủ Việt Nam\n3804=Lợi nhuận sau thuế được chia của Chính phủ Việt Nam\n3805=Thuế đặc biệt\n3806=Phụ thu về khí\n3807=Thu chênh lệch giá khí\n3849=Khác\n#3850=Thu tiền khai thác, cho thuê tài sản công\n3851=Tiền thuê nhà ở thuộc sở hữu nhà nước\n3855=Tiền chuyển nhượng quyền thu phí sử dụng tài sản kết cấu hạ tầng\n3857=Tiền chuyển nhượng có thời hạn tài sản kết cấu hạ tầng\n3858=Tiền thu từ sử dụng tài sản công của tổ chức vào mục đích kinh doanh, cho thuê, liên doanh, liên kết\n3859=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng hàng không\n3861=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng hàng hải\n3862=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng đường sắt quốc gia\n3863=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng đường thủy nội địa\n3864=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng đường bộ\n3865=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng thủy lợi\n3899=Thu từ khai thác cho thuê tài sản kết cấu hạ tầng khác\n#3900=Thu khác từ quỹ đất\n3901=Thu hoa lợi công sản từ quỹ đất công ích\n3902=Thu hoa lợi công sản từ quỹ đất công\n3903=Thu hỗ trợ khi nhà nước thu hồi đất theo chế độ quy định\n3949=Khác\n#3950=Thu từ condensate theo hiệp định, hợp đồng\n3951=Thuế tài nguyên\n3952=Thuế thu nhập doanh nghiệp\n3953=Lãi được chia của Chính phủ Việt Nam\n3954=Lợi nhuận sau thuế được chia của Chính phủ Việt Nam\n3955=Thuế đặc biệt\n3956=Phụ thu về condensate\n3957=Thu chênh lệch giá condensate\n3999=Khác\n#4050=Lãi thu từ các khoản cho vay đầu tư phát triển và tham gia góp vốn của Chính phủ ở trong nước\n4051=Lãi cho vay trong nước\n4053=Chênh lệch thu, chi của Ngân hàng Nhà nước\n4099=Khác\n#4100=Lãi thu từ các khoản cho vay và tham gia góp vốn của Nhà nước ở nước ngoài\n4101=Lãi thu được từ các khoản cho các Chính phủ nước ngoài vay\n4103=Lãi thu được từ các khoản cho các tổ chức tài chính và phi tài chính vay\n4104=Lãi thu được từ các khoản tham gia góp vốn của Nhà nước\n4149=Khác\n#4250=Thu tiền phạt\n4251=Phạt vi phạm hành chính theo quyết định của Tòa án\n4252=Phạt vi phạm hành chính trong lĩnh vực giao thông\n4253=Phạt vi phạm hành chính trong lĩnh vực hải quan thuộc thẩm quyền ra quyết định của cơ quan hải quan\n4254=Phạt vi phạm hành chính trong lĩnh vực thuế thuộc thẩm quyền ra quyết định của cơ quan thuế (không bao gồm phạt vi phạm hành chính đối với Luật thuế thu nhập cá nhân)\n4261=Phạt vi phạm hành chính về bảo vệ môi trường\n4263=Phạt vi phạm hành chính trong lĩnh vực trật tự, an ninh, quốc phòng\n4264=Phạt vi phạm hành chính về kinh doanh trái pháp luật do ngành Thuế thực hiện\n4265=Phạt vi phạm hành chính về kinh doanh trái pháp luật do ngành Hải quan thực hiện\n4267=Phạt vi phạm hành chính về trật tự đô thị\n4268=Phạt vi phạm hành chính đối với Luật thuế thu nhập cá nhân\n4271=Tiền phạt do phạm tội theo quyết định của Tòa án\n4272=Tiền nộp do chậm thi hành quyết định xử phạt vi phạm hành chính do cơ quan thuế quản lý\n4273=Tiền nộp do chậm thi hành quyết định xử phạt vi phạm hành chính do cơ quan hải quan quản lý\n4274=Phạt vi phạm hành chính trong lĩnh vực thuế do Ủy ban nhân dân ban hành quyết định phạt\n4275=Phạt vi phạm hành chính trong lĩnh vực hải quan do Ủy ban nhân dân ban hành quyết định phạt\n4276=Phạt vi phạm hành chính về an toàn vệ sinh thực phẩm\n4277=Tiền nộp do chậm thi hành quyết định xử phạt vi phạm hành chính trong các lĩnh vực khác\n4278=Phạt vi phạm hành chính trong các lĩnh vực khác\n4279=Các khoản tiền khác từ xử phạt vi phạm hành chính\n4281=Thu tiền phạt vi phạm hành chính do lực lượng quản lý thị trường thực hiện\n4299=Phạt vi phạm khác\n#4300=Thu tịch thu\n4301=Tịch thu từ công tác chống lậu trong lĩnh vực thuế nội địa do cơ quan địa phương ra quyết định tịch thu\n4302=Tịch thu khác trong lĩnh vực thuế nội địa do cơ quan địa phương ra quyết định tịch thu\n4303=Tịch thu từ công tác chống lậu trong lĩnh vực Hải quan do cơ quan địa phương ra quyết định tịch thu\n4304=Tịch thu khác trong lĩnh vực Hải quan do cơ quan địa phương ra quyết định tịch thu\n4306=Tịch thu do vi phạm hành chính theo quyết định của Tòa án, cơ quan thi hành án\n4311=Tịch thu do phạm tội hoặc liên quan tội phạm các vụ án khác theo quyết định của Tòa án, cơ quan Thi hành án\n4312=Tịch thu từ công tác chống lậu trong lĩnh vực thuế nội địa do cơ quan Trung ương ra quyết định tịch thu\n4313=Tịch thu khác trong lĩnh vực thuế nội địa do cơ quan Trung ương ra quyết định tịch thu\n4314=Tịch thu từ vi phạm hành chính trong lĩnh vực thuế nội địa do cơ quan địa phương ra quyết định tịch thu\n4315=Tịch thu từ vi phạm hành chính trong lĩnh vực thuế nội địa do cơ quan Trung ương ra quyết định tịch thu\n4316=Tịch thu từ công tác chống lậu trong lĩnh vực hải quan do cơ quan Trung ương ra quyết định tịch thu\n4317=Tịch thu khác trong lĩnh vực hải quan do cơ quan Trung ương ra quyết định tịch thu\n4318=Tịch thu từ vi phạm hành chính trong lĩnh vực hải quan do cơ quan Trung ương ra quyết định tịch thu\n4321=Tịch thu từ vi phạm hành chính trong lĩnh vực hải quan do cơ quan địa phương ra quyết định tịch thu\n4323=Tịch thu từ các vụ án tham nhũng, kinh tế theo quyết định của Tòa án, cơ quan Thi hành án\n4349=Tịch thu khác\n#4450=Các khoản huy động theo quy định của pháp luật\n4451=Xây dựng kết cấu hạ tầng\n4499=Khác\n#4500=Các khoản đóng góp tự nguyện\n4501=Xây dựng kết cấu hạ tầng\n4549=Khác\n#4650=Thu bổ sung từ ngân sách cấp trên\n4651=Bổ sung cân đối ngân sách\n4652=Bổ sung có mục tiêu bằng vốn vay nợ nước ngoài\n4653=Bổ sung có mục tiêu bằng vốn viện trợ không hoàn lại\n4654=Bổ sung có mục tiêu bằng vốn trong nước\n#4700=Thu từ các khoản hoàn trả giữa các cấp ngân sách\n4701=Các khoản hoàn trả phát sinh trong niên độ ngân sách\n4702=Các khoản hoàn trả phát sinh ngoài niên độ ngân sách\n4703=Thu từ khoản ngân sách cấp khác chi hoàn trả các khoản điều tiết sai các năm trước\n4749=Khác\n#4750=Thu từ Quỹ dự trữ tài chính\n4751=Quỹ dự trữ tài chính\n#4760=Thu từ các khoản tăng thu của dự án mới đi vào hoạt động trong thời kỳ ổn định ngân sách\n4761=Thu từ các khoản tăng thu của dự án mới đi vào hoạt động trong thời kỳ ổn định ngân sách\n#4800=Thu kết dư ngân sách và nguồn kết dư ngân sách sử dụng để trả nợ gốc, lãi các khoản vay của NSNN theo quy định\n4801=Thu kết dư ngân sách\n4802=Nguồn kết dư ngân sách sử dụng để trả nợ gốc, lãi các khoản vay của NSNN\n#4850=Thu từ hỗ trợ của địa phương khác\n4851=Thu từ hỗ trợ của địa phương khác\n#4900=Các khoản thu khác\n4901=Thu chênh lệch tỷ giá ngoại tệ của ngân sách\n4902=Thu hồi các khoản chi năm trước\n4904=Các khoản thu khác của ngành Thuế\n4905=Các khoản thu khác của ngành Hải quan\n4906=Tiền lãi thu được từ các khoản vay nợ, viện trợ của các dự án\n4907=Thu chênh lệch giá bán trái phiếu so với mệnh giá\n4908=Thu điều tiết từ sản phẩm lọc hóa dầu\n4913=Thu từ các quỹ của doanh nghiệp xổ số kiến thiết theo quy định\n4914=Thu tiền bảo vệ, phát triển đất trồng lúa\n4917=Tiền chậm nộp thuế thu nhập cá nhân\n4918=Tiền chậm nộp thuế thu nhập doanh nghiệp (không bao gồm tiền chậm nộp thuế thu nhập doanh nghiệp từ hoạt động thăm dò, khai thác dầu khí)\n4919=Tiền chậm nộp thuế thu nhập doanh nghiệp từ hoạt động thăm dò, khai thác dầu khí\n4921=Tiền chậm nộp tiền cấp quyền khai thác khoáng sản đối với Giấy phép do cơ quan trung ương cấp phép\n4922=Tiền chậm nộp tiền cấp quyền khai thác khoáng sản đối với Giấy phép do Ủy ban nhân dân tỉnh cấp phép\n4923=Tiền chậm nộp tiền cấp quyền khai thác tài nguyên nước đối với giấy phép do cơ quan trung ương cấp phép\n4924=Tiền chậm nộp tiền cấp quyền khai thác tài nguyên nước đối với giấy phép do cơ quan địa phương cấp phép\n4925=Tiền chậm nộp thuế tài nguyên dầu, khí (không kể tiền chậm nộp thuế tài nguyên thu theo hiệp định, hợp đồng thăm dò khai thác dầu, khí)\n4926=Tiền chậm nộp thuế tài nguyên về dầu thô thu theo hiệp định, hợp đồng\n4927=Tiền chậm nộp thuế tài nguyên khác còn lại\n4928=Tiền chậm nộp thuế giá trị gia tăng từ hàng hóa nhập khẩu\n4929=Tiền chậm nộp thuế giá trị gia tăng từ hoạt động thăm dò, khai thác dầu, khí\n4931=Tiền chậm nộp thuế giá trị gia tăng từ hàng hóa sản xuất kinh doanh trong nước khác còn lại\n4932=Tiền chậm nộp thuế tiêu thụ đặc biệt hàng nhập khẩu\n4933=Tiền chậm nộp thuế tiêu thụ đặc biệt hàng nhập khẩu bán ra trong nước.\n4934=Tiền chậm nộp thuế tiêu thụ đặc biệt hàng hóa sản xuất kinh doanh trong nước khác còn lại\n4935=Tiền chậm nộp thuế xuất khẩu\n4936=Tiền chậm nộp thuế nhập khẩu\n4937=Tiền chậm nộp thuế bảo vệ môi trường thu từ hàng hóa nhập khẩu\n4938=Tiền chậm nộp thuế bảo vệ môi trường thu từ hàng hóa nhập khẩu bán ra trong nước\n4939=Tiền chậm nộp thuế bảo vệ môi trường thu từ hàng hóa sản xuất, kinh doanh trong nước khác còn lại\n4941=Tiền chậm nộp các khoản thu từ hoạt động xổ số kiến thiết\n4942=Tiền chậm nộp đối với các khoản thu khác còn lại về dầu khí\n4943=Tiền chậm nộp các khoản khác điều tiết 100% ngân sách trung ương theo quy định của pháp luật do ngành thuế quản lý\n4944=Tiền chậm nộp các khoản khác điều tiết 100% ngân sách địa phương theo quy định của pháp luật do ngành thuế quản lý\n4945=Tiền chậm nộp các khoản khác theo quy định của pháp luật do ngành hải quan quản lý\n4946=Tiền chậm nộp các khoản khác điều tiết 100% ngân sách trung ương theo quy định của pháp luật do ngành khác quản lý\n4947=Tiền chậm nộp các khoản khác điều tiết 100% ngân sách địa phương theo quy định của pháp luật do ngành khác quản lý\n4949=Các khoản thu khác (bao gồm các khoản thu nợ không được phản ảnh ở các tiểu mục thu nợ)\n#5050=Viện trợ cho đầu tư phát triển\n5051=Của các Chính phủ\n5052=Của các tổ chức quốc tế\n5053=Của các tổ chức phi Chính phủ\n5054=Của các cá nhân và kiều bào nước ngoài\n5099=Của các tổ chức khác\n#5100=Viện trợ cho chi thường xuyên\n5101=Của các Chính phủ\n5102=Của các tổ chức quốc tế\n5103=Của các tổ chức phi Chính phủ\n5104=Của các cá nhân và kiều bào nước ngoài\n5149=Của các tổ chức khác\n#5200=Viện trợ cho mục đích khác\n5201=Của các Chính phủ\n5202=Của các tổ chức quốc tế\n5203=Của các tổ chức phi Chính phủ\n5204=Của các cá nhân và kiều bào nước ngoài\n5249=Của các tổ chức khác\n#5350=Thu nợ gốc cho vay trong nước\n5351=Thu nợ gốc cho vay trong nước\n5399=Khác\n#5450=Thu nợ gốc cho nước ngoài vay\n5451=Thu từ các khoản cho vay đối với các Chính phủ nước ngoài\n5453=Thu từ các khoản cho các tổ chức tài chính và phi tài chính vay\n5499=Tổ chức nước ngoài khác vay\n#6000=Tiền lương\n6001=Lương theo ngạch, bậc\n6003=Lương hợp đồng theo chế độ\n6049=Lương khác\n#6050=Tiền công trả cho vị trí lao động thường xuyên theo hợp đồng\n6051=Tiền công trả cho vị trí lao động thường xuyên theo hợp đồng\n6099=Tiền công khác\n#6100=Phụ cấp lương\n6101=Phụ cấp chức vụ\n6102=Phụ cấp khu vực\n6103=Phụ cấp thu hút\n6105=Phụ cấp làm đêm; làm thêm giờ\n6107=Phụ cấp nặng nhọc, độc hại, nguy hiểm\n6111=Hoạt động phí đại biểu Quốc hội, đại biểu Hội đồng nhân dân\n6112=Phụ cấp ưu đãi nghề\n6113=Phụ cấp trách nhiệm theo nghề, theo công việc\n6114=Phụ cấp trực\n6115=Phụ cấp thâm niên vượt khung; phụ cấp thâm niên nghề\n6116=Phụ cấp đặc biệt khác của ngành\n6121=Phụ cấp công tác lâu năm ở vùng có điều kiện kinh tế - xã hội đặc biệt khó khăn\n6122=Phụ cấp theo loại xã\n6123=Phụ cấp công tác Đảng, Đoàn thể chính trị - xã hội\n6124=Phụ cấp công vụ\n6125=Phụ cấp kiêm nhiệm\n6126=Phụ cấp lưu động\n6149=Phụ cấp khác\n#6150=Học bổng và hỗ trợ khác cho học sinh, sinh viên, cán bộ đi học\n6151=Học bổng học sinh, sinh viên học trong nước (không bao gồm học sinh dân tộc nội trú)\n6152=Học sinh dân tộc nội trú\n6154=Học sinh, sinh viên đi học nước ngoài\n6155=Sinh hoạt phí cán bộ đi học\n6156=Hỗ trợ đối tượng chính sách đóng học phí\n6157=Hỗ trợ đối tượng chính sách chi phí học tập\n6199=Các khoản hỗ trợ khác\n#6200=Tiền thưởng\n6201=Thưởng thường xuyên\n6202=Thưởng đột xuất\n6249=Thưởng khác\n#6250=Phúc lợi tập thể\n6251=Trợ cấp khó khăn thường xuyên\n6252=Trợ cấp khó khăn đột xuất\n6253=Tiền tàu xe nghỉ phép năm\n6254=Tiền y tế trong các cơ quan, đơn vị\n6299=Chi khác\n#6300=Các khoản đóng góp\n6301=Bảo hiểm xã hội\n6302=Bảo hiểm y tế\n6303=Kinh phí công đoàn\n6304=Bảo hiểm thất nghiệp\n6349=Các khoản đóng góp khác\n#6350=Chi cho cán bộ không chuyên trách thôn, bản\n6353=Phụ cấp cán bộ không chuyên trách\n6399=Chi khác\n#6400=Các khoản thanh toán khác cho cá nhân\n6401=Tiền ăn\n6402=Chi khám chữa bệnh cho cán bộ, công chức Việt Nam làm việc ở nước ngoài\n6403=Sinh hoạt phí cho cán bộ, công chức Việt Nam làm việc ở nước ngoài\n6404=Chi thu nhập tăng thêm theo cơ chế khoán, tự chủ\n6405=Chi hỗ trợ cho người trực tiếp, thường xuyên làm công tác tham mưu nghiên cứu chiến lược, chính sách, xây dựng pháp luật\n6406=Chi hỗ trợ cho người làm công tác chuyên trách về chuyển đổi số, an toàn thông tin mạng, an ninh mạng\n6449=Chi khác\n#6500=Thanh toán dịch vụ công cộng\n6501=Tiền điện\n6502=Tiền nước\n6503=Tiền nhiên liệu\n6504=Tiền vệ sinh, môi trường\n6505=Tiền khoán phương tiện theo chế độ\n6549=Chi khác\n#6550=Vật tư văn phòng\n6551=Văn phòng phẩm\n6552=Mua sắm công cụ, dụng cụ văn phòng\n6553=Khoán văn phòng phẩm\n6599=Vật tư văn phòng khác\n#6600=Thông tin, tuyên truyền, liên lạc\n6601=Cước phí điện thoại (không bao gồm khoán điện thoại); thuê bao đường điện thoại; fax\n6603=Cước phí bưu chính\n6605=Thuê bao kênh vệ tinh; thuê bao cáp truyền hình; cước phí Internet; thuê đường truyền mạng\n6606=Tuyên truyền; quảng cáo\n6608=Phim ảnh; ấn phẩm truyền thông; sách, báo, tạp chí thư viện\n6609=Dịch vụ đường truyền phục vụ chuyển đổi số~Chi thuê dịch vụ đường truyền dữ liệu phục vụ hoạt động chuyển đổi số\n6618=Khoán điện thoại\n6649=Khác\n#6650=Hội nghị\n6651=In, mua tài liệu\n6652=Bồi dưỡng giảng viên, báo cáo viên\n6653=Tiền vé máy bay, tàu xe\n6654=Tiền thuê phòng ngủ\n6655=Thuê hội trường, phương tiện vận chuyển\n6656=Thuê phiên dịch, biên dịch\n6657=Các khoản thuê mướn khác\n6658=Chi bù tiền ăn\n6659=Chi hỗ trợ tiền ăn cho đại biểu là khách mời không trong danh sách trả lương của cơ quan nhà nước, đơn vị sự nghiệp công lập và doanh nghiệp theo mức khoán\n6699=Chi phí khác\n#6700=Công tác phí\n6701=Tiền vé máy bay, tàu, xe\n6702=Phụ cấp công tác phí\n6703=Tiền thuê phòng ngủ\n6704=Khoán công tác phí\n6705=Công tác phí của trưởng thôn, bản ở miền núi\n6749=Chi khác\n#6750=Chi phí thuê mướn\n6751=Thuê phương tiện vận chuyển\n6752=Thuê nhà; thuê đất\n6754=Thuê thiết bị các loại\n6755=Thuê chuyên gia và giảng viên nước ngoài\n6756=Thuê chuyên gia và giảng viên trong nước\n6757=Thuê lao động trong nước\n6758=Thuê đào tạo lại cán bộ\n6761=Thuê phiên dịch, biên dịch\n6762=Thuê dịch vụ thuê ngoài~Các khoản chi phí dịch vụ thuê ngoài thực hiện nhiệm vụ khoa học, công nghệ và đổi mới sáng tạo như: kiểm định, đánh giá, kiểm toán độc lập,...\n6799=Chi phí thuê mướn khác\n#6800=Chi đoàn ra\n6801=Tiền vé tàu bay, tàu, xe, thuê xe\n6802=Tiền ăn và tiền tiêu vặt\n6803=Tiền thuê phòng ngủ\n6805=Phí, lệ phí liên quan\n6806=Khoán chi đoàn ra theo chế độ\n6849=Chi khác\n#6850=Chi đoàn vào\n6851=Tiền vé tàu bay, tàu, xe, thuê xe\n6852=Tiền ăn và tiền tiêu vặt\n6853=Tiền thuê phòng ngủ\n6855=Phí, lệ phí liên quan\n6899=Chi khác\n#6900=Sửa chữa, duy tu, bảo trì, bảo dưỡng tài sản phục vụ công tác chuyên môn và các công trình cơ sở hạ tầng\n6901=Ô tô dùng chung\n6902=Ô tô phục vụ chức danh\n6903=Ô tô chuyên dùng\n6905=Tài sản và thiết bị chuyên dùng\n6907=Nhà cửa\n6912=Các thiết bị công nghệ thông tin\n6913=Tài sản và thiết bị văn phòng\n6918=Công trình văn hóa, công viên, thể thao\n6921=Đường điện, cấp thoát nước\n6922=Đường sá, cầu cống, bến cảng, sân bay\n6923=Đê điều, hồ đập, kênh mương\n6924=Tài sản đặc biệt tại đơn vị lực lượng vũ trang nhân dân\n6949=Các tài sản và công trình hạ tầng cơ sở khác\n#6950=Mua sắm tài sản phục vụ công tác chuyên môn\n6951=Ô tô dùng chung\n6952=Ô tô phục vụ chức danh\n6953=Ô tô chuyên dùng\n6954=Tài sản và thiết bị chuyên dùng\n6955=Tài sản và thiết bị văn phòng\n6956=Các thiết bị công nghệ thông tin\n6957=Tài sản đặc biệt tại đơn vị lực lượng vũ trang nhân dân\n6958=Cây lâu năm, súc vật làm việc và/hoặc cho sản phẩm\n6959=Trang thiết bị, máy móc phục vụ chuyển đổi số~Chi mua sắm, nâng cấp, duy trì, bảo trì, bảo dưỡng, tăng cường trang thiết bị, máy móc phục vụ hoạt động chuyển đổi số\n6999=Tài sản và thiết bị khác\n#7000=Chi phí nghiệp vụ chuyên môn của từng ngành\n7001=Chi mua hàng hóa, vật tư\n7004=Đồng phục, trang phục; bảo hộ lao động\n7008=Chi mật phí\n7011=Chi nuôi phạm nhân, can phạm\n7012=Chi phí hoạt động nghiệp vụ chuyên ngành\n7018=Hỗ trợ chi phí dịch vụ công chưa kết cấu vào giá\n7049=Chi khác\n#7050=Mua sắm tài sản vô hình\n7051=Mua bằng sáng chế; quyền sở hữu trí tuệ; quyền tác giả và quyền liên quan đến quyền tác giả\n7052=Mua bản quyền nhãn hiệu thương mại; Quyền sở hữu công nghiệp\n7053=Mua, bảo trì phần mềm công nghệ thông tin\n7054=Xây dựng, nâng cấp phần mềm công nghệ thông tin\n7055=Quyền đối với giống cây trồng\n7056=Phần mềm, công nghệ số, nền tảng số phục vụ chuyển đổi số~Chi mua sắm, nâng cấp, duy trì phần mềm, công nghệ số, nền tảng số phục vụ hoạt động chuyển đổi số\n7057=Cơ sở dữ liệu phục vụ chuyển đổi số~Chi xây dựng, duy trì nền tảng dữ liệu phục vụ hoạt động chuyển đổi số\n7059=Chi khác\n#7060=Chi phí nghiệp vụ chuyên môn cho khoa học, công nghệ, đổi mới sáng tạo\n7061=Khoán chi thực hiện nhiệm vụ~Các nội dung chi được khoán thực hiện nhiệm vụ khoa học, công nghệ và đổi mới sáng tạo theo quy định của pháp luật khoa học, công nghệ và đổi mới sáng tạo (bao gồm chi công lao động, thù lao thực hiện, chi nguyên vật liệu, quản lý chung, công bố kết quả, chi thuê ngoài đã có định mức kinh tế - kỹ thuật,...)\n7062=Hỗ trợ phát triển tài sản trí tuệ~Chi hỗ trợ đăng kí quyền sở hữu trí tuệ khi thực hiện nhiệm vụ khoa học và công nghệ, nhiệm vụ đổi mới sáng tạo\n7063=Hỗ trợ nhận chuyển giao quyền sử dụng hoặc sở hữu công nghệ~Chi hỗ trợ nhận chuyển giao quyền sử dụng hoặc sở hữu công nghệ khi thực hiện nhiệm vụ khoa học và công nghệ, nhiệm vụ đổi mới sáng tạo\n7064=Chi hỗ trợ đào tạo, bồi dưỡng trong và ngoài nước về chuyển giao bí quyết công nghệ~Chi hỗ trợ đào tạo, bồi dưỡng trong và ngoài nước về chuyển giao bí quyết công nghệ chi thực hiện nhiệm vụ khoa học và công nghệ, nhiệm vụ đổi mới sáng tạo\n7065=Chi hỗ trợ thử nghiệm với sản phẩm xuất khẩu chủ lực quốc gia~Chi hỗ trợ phí thử nghiệm với sản phẩm xuất khẩu chủ lực quốc gia chi thực hiện nhiệm vụ đổi mới sáng tạo\n7066=Chi hỗ trợ về tiêu chuẩn, quy chuẩn, chất lượng~Chi hỗ trợ phí chứng nhận hợp chuẩn, hợp quy; chi hướng dẫn xây dựng và áp dụng tiêu chuẩn quốc tế; chi thử nghiệm, giám định, chứng nhận chất lượng sản phẩm, hàng hóa theo tiêu chuẩn quốc tế; chi áp dụng các hệ thống quản lý, công cụ cải tiến năng suất chất lượng, truy xuất nguồn gốc khi thực hiện nhiệm vụ khoa học và công nghệ, nhiệm vụ đổi mới sáng tạo\n7067=Đánh giá an toàn nhà máy điện hạt nhân~Chi nghiên cứu, đánh giá an toàn nhà máy điện hạt nhân\n7068=Ứng phó sự cố~Chi xây dựng kế hoạch ứng phó sự cố bức xạ - hạt nhân; Chi bồi thường thiệt hại do sự cố bức xạ/hạt nhân từ ngân sách nhà nước; khắc phục hậu quả môi trường, giám sát sức khỏe, bảo vệ cộng đồng; đặt hàng tổ chức xử lý - chôn cất chất thải phóng xạ trong ứng phó/khắc phục dài hạn\n7069=Chi đào tạo, nâng cao năng lực cho hệ thống đổi mới sáng tạo, hệ sinh thái khởi nghiệp sáng tạo, tổ chức trung gian của thị trường khoa học, công nghệ và đổi mới sáng tạo~Chi đào tạo, nâng cao năng lực cho hệ thống đổi mới sáng tạo, hệ sinh thái khởi nghiệp sáng tạo, tổ chức trung gian của thị trường khoa học, công nghệ và đổi mới sáng tạo (bao gồm cả chi đào tạo, mua bản quyền chương trình đào tạo, tổ chức khóa đào tạo trong nước, nước ngoài, thuê chuyên gia để đào tạo)\n7071=Chi giải thưởng về đổi mới sáng tạo~Chi tôn vinh, trao giải cho các dự án, cá nhân, tổ chức đổi mới sáng tạo, khởi nghiệp sáng tạo đạt thành tích xuất sắc tại các cuộc thi, giải thưởng đổi mới sáng tạo do cấp có thẩm quyền tổ chức ở địa phương, cấp quốc gia hoặc được công nhận là giải thưởng quốc tế có uy tín\n7072=Hỗ trợ nghiên cứu sau tiến sĩ, nghiên cứu sinh~Chi hỗ trợ hoạt động nghiên cứu của nghiên cứu sau tiến sĩ, nghiên cứu sinh của chương trình đào tạo tiến sĩ, học viên của chương trình đào tạo thạc sĩ, nhà khoa học xuất sắc, nhà khoa học trẻ tài năng, kỹ sư trẻ tài năng\n7073=Chi hỗ trợ công bố kết quả nghiên cứu trong nước và quốc tế\n7074=Chi tặng thưởng~Chi tặng thưởng cho tập thể, cá nhân có kết quả xuất sắc trong nghiên cứu khoa học, phát triển công nghệ và đổi mới sáng tạo\n7075=Chi hỗ trợ hoạt động sáng kiến~Chi hỗ trợ đăng kí, công bố, phát triển sáng kiến\n7076=Chi hỗ trợ, tài trợ thu hút nhân tài, trọng dụng tổng công trình sư\n7077=Hỗ trợ bằng cấp Phiếu hỗ trợ tài chính~Chi hỗ trợ bằng các phiếu hỗ trợ tài chính (voucher) sử dụng sản phẩm mới, dịch vụ mới khi thực hiện nhiệm vụ đổi mới sáng tạo\n7078=Chi nghiệp vụ chuyên môn về tiêu chuẩn, quy chuẩn kỹ thuật~Bao gồm các hoạt động về:\n7079=Chi nghiệp vụ chuyên môn về chất lượng và đánh giá sự phù hợp~Bao gồm:\n7081=Chi nghiệp vụ chuyên môn về đo lường~Bao gồm:\n7099=Chi khác\n#7100=Chi hỗ trợ kinh tế tập thể và dân cư\n7101=Chi di dân\n7102=Chi hỗ trợ các loại hình hợp tác xã\n7103=Chi trợ cấp dân cư\n7104=Chi đón tiếp, thăm hỏi đồng bào dân tộc\n7149=Chi khác\n#7150=Chi về công tác người có công với cách mạng\n7151=Trợ cấp hàng tháng\n7152=Trợ cấp một lần\n7153=Ưu đãi khác cho thương binh, bệnh binh\n7154=Phương tiện trợ giúp, dụng cụ chỉnh hình\n7155=Bảo hiểm y tế\n7157=Chi công tác nghĩa trang và mộ liệt sĩ\n7158=Chi hỗ trợ hoạt động cơ sở nuôi dưỡng thương binh tập trung và điều dưỡng luân phiên người có công với Cách mạng\n7161=Hỗ trợ người có công cải thiện nhà ở\n7162=Chi quà lễ, tết\n7164=Chi cho công tác quản lý\n7165=Trợ cấp ưu đãi học tập\n7166=Điều trị, điều dưỡng\n7199=Chi khác\n#7200=Trợ giá theo chính sách của Nhà nước\n7201=Trợ giá\n7202=Trợ cước vận chuyển\n7203=Cấp không thu tiền một số mặt hàng\n7249=Chi khác\n#7250=Chi lương hưu và trợ cấp bảo hiểm xã hội\n7251=Bảo hiểm y tế\n7252=Lương hưu\n7254=Trợ cấp mất sức lao động hàng tháng\n7255=Trợ cấp tai nạn lao động, bệnh nghề nghiệp và trợ cấp phục vụ người bị tai nạn lao động\n7256=Trợ cấp tuất\n7257=Trợ cấp mai táng\n7258=Chi phí chi trả\n7261=Phương tiện trợ giúp, dụng cụ chỉnh hình và phục hồi chức năng\n7262=Trợ cấp hàng tháng cho cán bộ xã nghỉ việc theo chế độ\n7263=Trợ cấp hàng tháng khác\n7299=Khác\n#7300=Chi bổ sung cho ngân sách cấp dưới\n7301=Chi bổ sung cân đối ngân sách\n7302=Chi bổ sung có mục tiêu bằng vốn vay nợ nước ngoài\n7303=Chi bổ sung có mục tiêu bằng vốn viện trợ không hoàn lại\n7304=Chi bổ sung có mục tiêu bằng vốn trong nước\n#7350=Chi xúc tiến thương mại, du lịch và đầu tư\n7351=Chi xúc tiến thương mại\n7356=Chi xúc tiến du lịch\n7357=Chi xúc tiến đầu tư\n7399=Chi khác\n#7400=Chi viện trợ\n7401=Chi đào tạo học sinh Lào\n7402=Chi đào tạo học sinh Campuchia\n7403=Chi viện trợ khác cho Lào\n7404=Chi viện trợ khác cho Campuchia\n7405=Chi thực hiện dự án đầu tư viện trợ cho Lào\n7406=Chi thực hiện dự án đầu tư viện trợ cho Campuchia\n7449=Các khoản chi viện trợ khác\n#7450=Chi về công tác bảo đảm xã hội\n7451=Chi đóng, hỗ trợ tiền đóng tiền bảo hiểm y tế\n7452=Phương tiện trợ giúp, dụng cụ chỉnh hình\n7453=Trợ cấp cho các đối tượng xã hội trong cơ sở trợ giúp xã hội, cơ sở cai nghiện\n7454=Hỗ trợ cải thiện nhà ở\n7455=Chi trợ cấp hàng tháng cho các đối tượng bảo trợ xã hội tại cộng đồng\n7456=Chi trợ giúp đột xuất cho các đối tượng bảo trợ xã hội và các đối tượng khác\n7457=Chi hỗ trợ tiền đóng cho người tham gia bảo hiểm xã hội tự nguyện theo quy định\n7458=Chi hỗ trợ quỹ bảo hiểm thất nghiệp theo quy định\n7499=Chi khác\n#7500=Chi bổ sung Quỹ dự trữ tài chính\n7501=Chi bổ sung Quỹ dự trữ tài chính\n7549=Chi bổ sung khác\n#7550=Hoàn thuế giá trị gia tăng; thuế tiêu thụ đặc biệt; thuế nhập khẩu theo chương trình ưu đãi thuế công nghiệp hỗ trợ, theo chế độ quy định\n7551=Hoàn thuế giá trị gia tăng\n7552=Trả lãi do chậm hoàn trả thuế giá trị gia tăng; thuế tiêu thụ đặc biệt; thuế nhập khẩu theo chương trình ưu đãi thuế công nghiệp hỗ trợ\n7553=Hoàn thuế tiêu thụ đặc biệt mặt hàng xăng khoáng nguyên liệu dùng để sản xuất, pha chế xăng sinh học theo Luật thuế tiêu thụ đặc biệt\n7554=Hoàn thuế nhập khẩu đối với chương trình ưu đãi thuế sản xuất, lắp ráp ô tô\n7555=Hoàn thuế nhập khẩu đối với chương trình ưu đãi thuế công nghiệp hỗ trợ\n7599=Hoàn khác\n#7600=Chi xử lý tài sản được xác lập sở hữu Nhà nước\n7601=Tài sản không xác định được chủ sở hữu\n7602=Tài sản bị chôn giấu, chìm đắm\n7603=Tài sản không có người được nhận thừa kế\n7649=Chi khác\n#7650=Chi trả các khoản thu nhầm, thu thừa năm trước và chi trả lãi do trả chậm\n7651=Chi hoàn trả các khoản thu do cơ quan hải quan quyết định\n7652=Chi hoàn trả các khoản thu về thuế nội địa\n7653=Chi hoàn trả các khoản thu về phí và lệ phí\n7654=Chi trả lãi do trả chậm theo quyết định của cơ quan hải quan\n7655=Chi trả lãi do trả chậm thuế nội địa\n7699=Chi trả các khoản thu khác\n#7700=Chi hoàn trả giữa các cấp ngân sách\n7701=Chi hoàn trả các khoản phát sinh trong niên độ ngân sách\n7702=Chi hoàn trả các khoản phát sinh niên độ ngân sách năm trước\n7703=Chi hoàn trả các khoản thu đã điều tiết sai các năm trước\n7749=Chi khác\n#7750=Chi khác\n7751=Chênh lệch tỷ giá ngoại tệ ngân sách nhà nước\n7753=Chi khắc phục hậu quả thiên tai, thảm họa, dịch bệnh cho các đơn vị dự toán và cho các doanh nghiệp\n7754=Chi thưởng và chi phí xử lý các hành vi vi phạm pháp luật của các vụ xử lý không có thu hoặc thu không đủ chi\n7756=Chi các khoản phí và lệ phí\n7757=Chi bảo hiểm tài sản và phương tiện\n7761=Chi tiếp khách\n7762=Chi bồi thường thiệt hại cho các đối tượng bị oan do cơ quan tố tụng gây ra theo chế độ quy định\n7763=Chi bồi thường thiệt hại do công chức, viên chức nhà nước gây ra theo chế độ quy định\n7764=Chi lập quỹ khen thưởng theo chế độ quy định\n7765=Chi chênh lệch giá bán trái phiếu so với mệnh giá\n7766=Cấp bù học phí cho cơ sở giáo dục đào tạo theo chế độ\n7767=Đóng niên liễm cho các tổ chức quốc tế\n7769=Chi các khoản khác phục vụ chuyển đổi số\n7799=Chi các khoản khác\n#7850=Chi cho công tác Đảng ở tổ chức Đảng Cơ sở và các cấp trên cơ sở, các đơn vị hành chính, sự nghiệp\n7851=Chi mua báo, tạp chí của Đảng\n7852=Chi tổ chức đại hội Đảng\n7853=Chi khen thưởng hoạt động công tác Đảng\n7854=Chi thanh toán các dịch vụ công cộng, vật tư văn phòng, thông tin tuyên truyền, liên lạc; chi đào tạo, bồi dưỡng nghiệp vụ, công tác Đảng, các chi phí Đảng vụ khác và phụ cấp cấp ủy\n7899=Chi khác\n#7900=Chi cho các sự kiện lớn\n7901=Chi bầu cử Quốc hội, Hội đồng nhân dân các cấp theo nhiệm kỳ\n7903=Chi kỷ niệm các ngày lễ lớn\n7949=Chi khác\n#7950=Chi lập các quỹ của đơn vị thực hiện khoán chi và đơn vị sự nghiệp có thu theo chế độ quy định\n7951=Chi lập Quỹ bổ sung thu nhập, Quỹ dự phòng ổn định thu nhập\n7952=Chi lập Quỹ phúc lợi\n7953=Chi lập Quỹ khen thưởng\n7954=Chi lập Quỹ phát triển hoạt động sự nghiệp\n7999=Chi lập các quỹ khác\n#8000=Chi hỗ trợ và giải quyết việc làm\n8003=Hỗ trợ doanh nghiệp có nhiều lao động nữ, lao động người dân tộc thiểu số, lao động người khuyết tật và doanh nghiệp làm hàng xuất khẩu\n8004=Hỗ trợ đào tạo kỹ năng nghề\n8006=Chi tinh giản biên chế\n8008=Hỗ trợ đào tạo trình độ sơ cấp và đào tạo dưới 3 tháng\n8049=Chi hỗ trợ khác\n#8050=Chi hỗ trợ doanh nghiệp và Quỹ tài chính của Nhà nước\n8051=Hỗ trợ cho các doanh nghiệp\n8052=Hỗ trợ doanh nghiệp công ích\n8053=Hỗ trợ lãi suất tín dụng~Bao gồm cả hỗ trợ lãi suất vay thực hiện nhiệm vụ đổi mới sáng tạo\n8054=Hỗ trợ các doanh nghiệp thực hiện cổ phần hóa\n8055=Hỗ trợ, bổ sung Quỹ bảo trì đường bộ\n8056=Cấp bù kinh phí thực hiện chính sách về giá sản phẩm, dịch vụ công ích thủy lợi\n8099=Chi hỗ trợ khác\n#8300=Trả lãi tiền vay trong nước của ngân sách nhà nước\n8301=Vay trái phiếu Chính phủ phát hành ra thị trường trong nước\n8302=Vay từ các quỹ tài chính trong nước\n8303=Vay phát hành trái phiếu chính quyền địa phương\n8304=Vay của địa phương từ nguồn vốn cho vay lại của Chính phủ\n8305=Vay Ngân hàng Phát triển Việt Nam\n8306=Vay các tổ chức tín dụng khác\n8307=Vay các tổ chức khác\n8349=Vay khác\n#8350=Trả lãi tiền vay ngoài nước của ngân sách nhà nước\n8351=Vay trái phiếu Chính phủ phát hành ra thị trường quốc tế\n8352=Vay của các tổ chức quốc tế\n8353=Vay các tổ chức tài chính nước ngoài khác\n8354=Vay của Chính phủ các nước\n8399=Vay khác\n#8550=Trả các khoản phí và chi phí liên quan đến các khoản vay trong nước\n8553=Phí phát hành, hoán đổi, thanh toán tín phiếu, trái phiếu Chính phủ\n8555=Phí cam kết\n8556=Phí bảo hiểm\n8557=Phí quản lý\n8561=Phí thu xếp\n8562=Các khoản phí và chi phí khác liên quan đến khoản vay về cho vay lại\n8563=Các khoản phí và chi phí liên quan đến khoản vay phát hành trái phiếu chính quyền địa phương\n8564=Các khoản phí và chi phí liên quan đến khoản vay Ngân hàng phát triển Việt Nam\n8599=Trả các khoản phí và chi phí khác\n#8650=Trả các khoản phí và chi phí liên quan đến các khoản vay ngoài nước\n8651=Phí cam kết\n8652=Phí bảo hiểm\n8653=Phí quản lý\n8654=Phí thu xếp\n8655=Phí phát hành, hoán đổi, thanh toán tín phiếu, trái phiếu Chính phủ\n8699=Trả các khoản phí và chi phí khác\n#8750=Hàng hóa, vật tư dự trữ Quốc gia\n8751=Lương thực\n8752=Nhiên liệu\n8753=Vật tư kỹ thuật\n8754=Trang thiết bị kỹ thuật\n8799=Chi khác\n#8900=Hỗ trợ hoạt động tín dụng Nhà nước\n8901=Cấp bù chênh lệch lãi suất và phí quản lý\n8903=Hỗ trợ lãi suất sau đầu tư\n8904=Cấp hỗ trợ kinh phí hoạt động các quỹ\n8905=Chi bổ sung nguồn vốn cho vay người nghèo và các đối tượng chính sách khác\n8949=Chi hỗ trợ khác\n#8950=Đầu tư, hỗ trợ vốn cho các doanh nghiệp, các quỹ\n8952=Cấp vốn điều lệ cho các doanh nghiệp\n8953=Hỗ trợ vốn điều lệ cho các quỹ tài chính nhà nước ngoài ngân sách\n8954=Góp vốn liên doanh\n8955=Góp vốn cổ phần\n8956=Ngân sách địa phương ủy thác qua Ngân hàng Chính sách xã hội cho người nghèo và các đối tượng chính sách khác vay\n8957=Hỗ trợ phát triển doanh nghiệp nhỏ và vừa\n8958=Cấp vốn điều lệ cho quỹ đầu tư mạo hiểm quốc gia và quỹ đầu tư mạo hiểm của địa phương theo pháp luật về khoa học, công nghệ và đổi mới sáng tạo\n8999=Cấp vốn khác\n#9150=Chi hoạt động quy hoạch\n9151=Chi quy hoạch tổng thể quốc gia; quy hoạch sử dụng đất quốc gia; quy hoạch không gian biển quốc gia; quy hoạch vùng; quy hoạch tỉnh\n9152=Chi quy hoạch ngành; quy hoạch chi tiết ngành\n9153=Chi quy hoạch đô thị và nông thôn, đơn vị hành chính - kinh tế đặc biệt\n9154=Chi quy hoạch sử dụng đất\n9199=Chi quy hoạch khác\n#9200=Chi chuẩn bị đầu tư\n9201=Chi điều tra, khảo sát\n9202=Chi lập dự án đầu tư\n9203=Chi tổ chức thẩm định dự án\n9204=Chi đánh giá tác động của môi trường\n9249=Chi khác\n#9250=Chi bồi thường, hỗ trợ, tái định cư khi Nhà nước thu hồi đất\n9251=Chi bồi thường, hỗ trợ khi Nhà nước thu hồi đất\n9252=Chi thực hiện tái định cư\n9253=Chi tổ chức thực hiện bồi thường, hỗ trợ, tái định cư khi Nhà nước thu hồi đất\n9254=Chi phí sử dụng đất trong thời gian xây dựng\n9255=Chi đầu tư xây dựng hạ tầng kỹ thuật khu tái định cư\n9299=Chi khác\n#9300=Chi xây dựng\n9301=Chi xây dựng các công trình, hạng mục công trình\n9302=Chi phá và tháo dỡ các vật kiến trúc cũ\n9303=Chi san lấp mặt bằng xây dựng\n9349=Chi khác\n#9350=Chi thiết bị\n9351=Chi mua sắm thiết bị\n9352=Chi lắp đặt, thí nghiệm, hiệu chỉnh thiết bị\n9353=Chi đào tạo, chuyển giao công nghệ\n9354=Chi phí vận chuyển, bảo hiểm\n9355=Thuế và các loại phí, lệ phí liên quan\n9356=Các chi phí mua thiết bị, phần mềm, lắp đặt, hiệu chỉnh, đào tạo, chuyển giao, vận chuyển, bảo hành, thuế, phí liên quan công nghệ thông tin\n9357=Sửa chữa, cải tạo, nâng cấp tài sản, máy móc, trang thiết bị\n9399=Chi khác\n#9400=Chi phí khác\n9401=Chi phí quản lý dự án\n9402=Chi phí tư vấn đầu tư xây dựng\n9403=Lệ phí cấp đất xây dựng, cấp giấy phép xây dựng\n9405=Chi xây dựng công trình tạm, công trình phụ trợ phục vụ thi công\n9449=Chi khác\n#9500=Cho vay đầu tư phát triển trong nước\n9501=Cho đối tượng chính sách vay\n9549=Cho vay khác\n#9650=Cho vay ngoài nước\n9651=Cho các Chính phủ nước ngoài vay\n9653=Cho các tổ chức tài chính và phi tài chính vay\n9699=Cho vay khác\n#9700=Đóng góp vốn với các tổ chức quốc tế và tham gia góp vốn của Nhà nước\n9701=Đóng góp vốn với các tổ chức tài chính quốc tế\n9749=Đóng góp khác\n#9800=Chi hỗ trợ địa phương khác\n9801=Chi hỗ trợ địa phương khác\n#0820=Vay và trả nợ gốc vay trong nước của Ngân sách nhà nước\n0821=Vay trái phiếu Chính phủ phát hành ra thị trường trong nước\n0832=Vay từ các quỹ tài chính trong nước\n0836=Vay phát hành trái phiếu chính quyền địa phương\n0837=Vay của địa phương từ nguồn vốn cho vay lại của Chính phủ\n0838=Vay Ngân hàng Phát triển Việt Nam\n0839=Vay khác\n#0840=Vay và trả nợ gốc vay ngoài nước của Ngân sách nhà nước\n0845=Vay trái phiếu Chính phủ phát hành ra thị trường quốc tế\n0846=Vay của các tổ chức quốc tế\n0847=Vay các tổ chức tài chính nước ngoài khác\n0848=Vay của Chính phủ các nước\n0859=Vay khác\n0865=Gốc hóa lãi, phí tiền vay Trái phiếu Chính phủ phát hành ra thị trường quốc tế\n0866=Gốc hóa lãi, phí tiền vay của các tổ chức quốc tế\n0867=Gốc hóa lãi, phí tiền vay các tổ chức tài chính nước ngoài khác\n0868=Gốc hóa lãi, phí tiền vay của Chính phủ các nước\n0869=Gốc hóa lãi, phí tiền vay nước ngoài khác\n#0900=Nguồn năm trước chuyển sang năm nay (thu chuyển nguồn)\n0911=Vốn đầu tư phát triển thực hiện chuyển nguồn sang năm nay đối với kế hoạch vốn đầu tư công được kéo dài thời gian thực hiện và giải ngân theo quy định của Luật Đầu tư công\n0912=Kinh phí mua sắm hàng hóa, dịch vụ, sửa chữa, cải tạo, nâng cấp, mở rộng, xây dựng mới hạng mục công trình trong các dự án đã đầu tư xây dựng, đặt hàng, giao nhiệm vụ đã đầy đủ hồ sơ, đã ký hợp đồng hoặc đã hoàn thành đấu thầu theo quy định của pháp luật về đấu thầu trước ngày 31 tháng 12 năm thực hiện dự toán\n0913=Nguồn thực hiện chính sách tiền lương, phụ cấp, trợ cấp và các khoản tính theo tiền lương; nguồn thực hiện các chính sách an sinh xã hội\n0914=Kinh phí được giao tự chủ của các đơn vị sự nghiệp công lập và các cơ quan nhà nước\n0915=Các khoản dự toán được Thủ tướng Chính phủ, Ủy ban nhân dân các cấp bổ sung sau ngày 30 tháng 9 năm thực hiện dự toán, trừ trường hợp đã hết nhiệm vụ chi, không bao gồm các khoản bổ sung do các đơn vị dự toán cấp trên điều chỉnh dự toán đã giao cho các đơn vị dự toán trực thuộc\n0916=Kinh phí khoa học, công nghệ, đổi mới sáng tạo và chuyển đổi số\n0917=Các khoản tăng thu so với dự toán, dự toán chi còn lại của cấp ngân sách đã được đã được cấp có thẩm quyền quyết định phê duyệt phương án sử dụng vào năm nay\n0918=Các chương trình mục tiêu quốc gia đang trong thời gian thực hiện theo nghị quyết của Quốc hội~Không quá ngày 31 tháng 12 năm hiện hành\n0919=Kinh phí dự trữ quốc gia\n0921=Các khoản viện trợ cho các Chính phủ nước ngoài đã được cấp có thẩm quyền giao dự toán\n0922=Các khoản kinh phí từ nguồn viện trợ không hoàn lại cho Việt Nam, các khoản tài trợ, đóng góp tự nguyện đã được xác định nhiệm vụ chi cụ thể\n0923=Các khoản kinh phí phải hoàn trả ngân sách cấp trên theo kết luận, kiến nghị của cơ quan thanh tra, kiểm toán\n0929=Kinh phí khác theo quy định của pháp luật\n#0950=Chuyển nguồn năm nay sang năm sau (chi chuyển nguồn)\n0961=Chi đầu tư phát triển thực hiện chuyển nguồn sang năm sau đối với kế hoạch vốn đầu tư công được kéo dài thời gian thực hiện và giải ngân theo quy định của Luật Đầu tư công\n0962=Chi mua sắm hàng hóa, dịch vụ, sửa chữa, cải tạo, nâng cấp, mở rộng, xây dựng mới hạng mục công trình trong các dự án đã đầu tư xây dựng, đặt hàng, giao nhiệm vụ đã đầy đủ hồ sơ, đã ký hợp đồng hoặc đã hoàn thành đấu thầu theo quy định của pháp luật về đấu thầu trước ngày 31 tháng 12 năm thực hiện dự toán\n0963=Nguồn thực hiện chính sách tiền lương, phụ cấp, trợ cấp và các khoản tính theo tiền lương; nguồn thực hiện các chính sách an sinh xã hội\n0964=Kinh phí được giao tự chủ của các đơn vị sự nghiệp công lập và các cơ quan nhà nước\n0965=Các khoản dự toán được Thủ tướng Chính phủ, Ủy ban nhân dân các cấp bổ sung sau ngày 30 tháng 9 năm thực hiện dự toán, trừ trường hợp đã hết nhiệm vụ chi, không bao gồm các khoản bổ sung do các đơn vị dự toán cấp trên điều chỉnh dự toán đã giao cho các đơn vị dự toán trực thuộc\n0966=Chi khoa học, công nghệ, đổi mới sáng tạo và chuyển đổi số\n0967=Các khoản tăng thu so với dự toán, dự toán chi còn lại của cấp ngân sách đã được cấp có thẩm quyền quyết định phê duyệt phương án sử dụng vào năm sau\n0968=Các chương trình mục tiêu quốc gia đang trong thời gian thực hiện theo nghị quyết của Quốc hội nhưng không quá ngày 31 tháng 12 năm sau\n0969=Chi dự trữ quốc gia\n0971=Các khoản chi viện trợ cho các Chính phủ nước ngoài đã được cấp có thẩm quyền giao dự toán\n0972=Các khoản chi từ nguồn viện trợ không hoàn lại cho Việt Nam, các khoản tài trợ, đóng góp tự nguyện đã được xác định nhiệm vụ chi cụ thể\n0973=Các khoản kinh phí phải hoàn trả ngân sách cấp trên theo kết luận, kiến nghị của cơ quan thanh tra, kiểm toán\n0979=Kinh phí khác theo quy định của pháp luật`\n'
    
    def kiem_tra_chung_tu_c202a(driver):
        '''
    Kiểm tra chứng từ C2-02a/NS (Giấy rút dự toán Ngân sách Nhà nước).
    NÂNG CẤP theo userscript nhóm 1 (bản v8.1 - Offline CL):
      - Check MÃ NDKT offline theo danh mục 889 Tiểu mục MLNSNN nhúng sẵn (DM_TIEUMUC_RAW)
      - Cảnh báo CẤP NGÂN SÁCH sai (chỉ với TK dự toán đầu 9; cấp 3 không tồn tại)
      - Cảnh báo MÃ NGUỒN bị ghi trên TK tiền gửi 35xx/37xx
      - Đối chiếu NGÀY HÓA ĐƠN vs NGÀY CHỨNG TỪ, vs NĂM hiện tại và vs NGÀY LẬP CHỨNG TỪ
      - Tooltip tra cứu tên Tiểu mục khi rê chuột vào mã NDKT
    GIỮ NGUYÊN các kiểm tra cũ:
      - DỰ TOÁN TẠM CẠP: chứng từ có tích "Dự toán tạm cấp" mà đang dùng TK 9523/9527 -> cảnh báo
        (quy tắc: Dự toán tạm cấp KHÔNG dùng TK 9523/9527 — giống hệt bản cũ)
      - Nguồn 13/14 bắt buộc với TK 9523, TK 9527 không được dùng nguồn 13
      - Mã chương vs Cấp NS của TK, Năm ngân sách
    (Bảng kê 20 - Mẫu số 20 do hàm kiem_tra_mau_so_20 xử lý riêng, không đổi)
    Trả về dict: {status, errors, total_errors}
    '''
        js_code = '\n    return (function(danhMucRaw) {\n        const doc = document;\n        const bodyText = doc.body ? (doc.body.innerText || "") : "";\n\n        const MAU_HOP_LE = ["C2-02a/NS", "C202A", "C4-02a", "C402A"]; // CHỈ mẫu giấy rút/UNC - tránh quét nhầm trang danh sách\n        let hopLe = false;\n        for (let i = 0; i < MAU_HOP_LE.length; i++) {\n            if (bodyText.indexOf(MAU_HOP_LE[i]) !== -1) { hopLe = true; break; }\n        }\n        if (!hopLe) return { status: "skipped", reason: "Không phải chứng từ C2-02a/NS" };\n\n        // ================= DANH MỤC TIỂU MỤC NDKT (OFFLINE) =================\n        const DM_INFO = new Map();\n        let curMuc = \'\', curTenMuc = \'\';\n        const dmLines = String(danhMucRaw || \'\').split(\'\\n\');\n        for (let k = 0; k < dmLines.length; k++) {\n            const lineDm = dmLines[k].trim();\n            if (!lineDm) continue;\n            const iEq = lineDm.indexOf(\'=\');\n            if (iEq < 0) continue;\n            if (lineDm.charAt(0) === \'#\') {\n                curMuc = lineDm.substring(1, iEq);\n                curTenMuc = lineDm.substring(iEq + 1);\n                continue;\n            }\n            const codeDm = lineDm.substring(0, iEq).trim();\n            let restDm = lineDm.substring(iEq + 1), ghiChuDm = \'\';\n            const jDm = restDm.indexOf(\'~\');\n            if (jDm >= 0) { ghiChuDm = restDm.substring(jDm + 1).trim(); restDm = restDm.substring(0, jDm); }\n            DM_INFO.set(codeDm, { ten: restDm.trim(), ghiChu: ghiChuDm, muc: curMuc, tenMuc: curTenMuc });\n        }\n        const laMaNDKTHopLe = (code) => DM_INFO.has(code);\n\n        // ================= HẰNG SỐ / REGEX (biên dịch 1 lần) =================\n        const regNamNS = /Năm NS:\\s*(\\d{4})/i;\n        const reTK = /Tài khoản:\\s*((?:9\\d{3}|3[57]\\d{2}))\\s*\\.\\s*(\\d)\\s*\\./i;\n        const reNoCoTK = /(?:Nợ|Có)\\s+tài khoản/i;\n        const reChuong = /Mã chương:\\s*(\\d{3})/i;\n        const reNguonLine = /^(12|13|14)$/;\n        const reMaNganh = /^\\d{3,4}$/;\n        const reNguonGeneral = /^\\d{2}$/;\n        const re4So = /^\\d{4}$/;\n        const reNgayVN = /(\\d{1,2})[\\/\\-](\\d{1,2})[\\/\\-](\\d{4})/;\n        const reNgayLapDayDu = /Ngày\\s+(\\d{1,2})\\s+tháng\\s+(\\d{1,2})\\s+năm\\s+(\\d{4})/i;\n        const reCapNSTrongTK = /(\\d{4}\\s*\\.\\s*)(\\d)(\\s*\\.)/;\n        const reNDKTNoiDung = /^(Mã\\s*NDKT\\s*:\\s*)(\\d{4})$/i;\n\n        // Cấp NS hợp lệ: 1-TW, 2-Tỉnh, 4-Xã (cấp 3 huyện đã bỏ). CHỈ áp dụng TK dự toán đầu 9.\n        const CAP_NS_HOP_LE = [1, 2, 4];\n        const NEO_NGAY_LAP = ["Kế toán trưởng", "Thủ trưởng đơn vị", "Chủ tài khoản"];\n        const TIEU_DE_COT_NDKT = ["mãnộidungkinhtế", "mãndkt", "mãnộidungkinhtế(ndkt)", "nộidungkinhtế"];\n\n        function escHtml(s) {\n            return String(s == null ? \'\' : s)\n                .replace(/&/g, \'&amp;\').replace(/</g, \'&lt;\')\n                .replace(/>/g, \'&gt;\').replace(/"/g, \'&quot;\');\n        }\n\n        // ================= CSS: giữ hiệu ứng khung kiến của tool + thêm class mới =================\n        function injectStyles(d) {\n            if (d.getElementById(\'c2-error-styles\')) return;\n            const style = d.createElement(\'style\');\n            style.id = \'c2-error-styles\';\n            style.innerHTML = `\n            @keyframes marching-ants-anim {\n                to { background-position: 8px 0, -8px 100%, 0 -8px, 100% 8px; }\n            }\n            @keyframes blink-red-anim {\n                0%   { color: #cc0000; outline: 2px solid #cc0000; box-shadow: 0 0 6px rgba(204,0,0,.7); }\n                50%  { color: inherit; outline: 2px solid transparent; box-shadow: none; }\n                100% { color: #cc0000; outline: 2px solid #cc0000; box-shadow: 0 0 6px rgba(204,0,0,.7); }\n            }\n            .error-blink, .year-red {\n                position: relative;\n                border-radius: 3px;\n                display: inline-block;\n                padding: 1px 4px;\n                background-color: #FFB74D;\n                color: #7a0000;\n            }\n            .error-blink::before, .year-red::before {\n                content: "";\n                position: absolute;\n                inset: 0;\n                border-radius: 3px;\n                background-image:\n                    linear-gradient(90deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(90deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(0deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(0deg, #d32f2f 50%, transparent 50%);\n                background-repeat: repeat-x, repeat-x, repeat-y, repeat-y;\n                background-size: 8px 2px, 8px 2px, 2px 8px, 2px 8px;\n                background-position: 0 0, 0 100%, 0 0, 100% 0;\n                animation: marching-ants-anim 0.6s linear infinite;\n                pointer-events: none;\n            }\n            .error-blink span { background-color: transparent !important; }\n            .year-red { font-weight: bold; }\n            .date-error-blink { background-color: transparent !important; }\n            .date-error-blink span {\n                position: relative;\n                display: inline-block;\n                color: #7a0000;\n                background-color: transparent !important;\n            }\n            .date-error-blink span::before {\n                content: "";\n                position: absolute;\n                inset: -2px;\n                background-image:\n                    linear-gradient(90deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(90deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(0deg, #d32f2f 50%, transparent 50%),\n                    linear-gradient(0deg, #d32f2f 50%, transparent 50%);\n                background-repeat: repeat-x, repeat-x, repeat-y, repeat-y;\n                background-size: 6px 1px, 6px 1px, 1px 6px, 1px 6px;\n                background-position: 0 0, 0 100%, 0 0, 100% 0;\n                animation: marching-ants-anim 0.6s linear infinite;\n                pointer-events: none;\n            }\n            .year-blue {\n                background-color: #cfe2ff !important;\n                color: #084298 !important;\n                outline: 2px solid #0d6efd !important;\n                border-radius: 3px;\n                display: inline-block;\n                padding: 1px 4px;\n                font-weight: bold;\n            }\n            .year-yellow {\n                background-color: #fff3cd !important;\n                color: #856404 !important;\n                outline: 2px solid #ffc107 !important;\n                border-radius: 3px;\n                display: inline-block;\n                padding: 1px 4px;\n                font-weight: bold;\n            }\n            .ma-nguon-error { animation: blink-red-anim 1.2s infinite !important; border-radius: 4px; padding: 0 3px; font-weight: bold !important; }\n            .cap-ns-error { animation: blink-red-anim 1s infinite !important; display: inline-block; border-radius: 3px; padding: 0 2px; font-weight: bold !important; }\n            .ngay-lap-error { animation: blink-red-anim 1.2s infinite !important; border-radius: 4px; padding: 0 3px; font-weight: bold !important; }\n            .ndkt-hoverable { cursor: help !important; }\n            .ndkt-hoverable:hover { background-color: #e8f0fe !important; box-shadow: inset 0 0 0 1px #1a73e8; }\n            .ndkt-inline-label { color: #174ea6 !important; font-weight: bold !important; }\n            .ndkt-inline-code {\n                background-color: #e8f0fe !important; color: #174ea6 !important; font-weight: bold !important;\n                border-bottom: 1px dashed #1a73e8; border-radius: 3px; padding: 0 2px;\n            }\n            #ndkt-tooltip-box {\n                position: fixed; z-index: 2147483647; max-width: 420px;\n                background: #ffffff; border: 1px solid #c6c6c6; border-left: 4px solid #1a73e8;\n                border-radius: 5px; box-shadow: 0 6px 18px rgba(0,0,0,0.20);\n                padding: 8px 11px; font-family: Arial, sans-serif; font-size: 12.5px;\n                line-height: 1.45; color: #202124; pointer-events: none; display: none;\n            }\n            #ndkt-tooltip-box .ndkt-tt-code { font-weight: bold; color: #1a73e8; font-size: 13px; margin-bottom: 2px; }\n            #ndkt-tooltip-box .ndkt-tt-name { font-weight: bold; margin-bottom: 4px; }\n            #ndkt-tooltip-box .ndkt-tt-muc { color: #5f6368; font-size: 11.5px; border-top: 1px dashed #dadce0; padding-top: 4px; }\n            #ndkt-tooltip-box .ndkt-tt-note { color: #7a4b00; background: #fff8e1; font-size: 11.5px; margin-top: 5px; padding: 4px 6px; border-radius: 3px; }\n            #ndkt-tooltip-box.ndkt-tt-error { border-left-color: #d93025; }\n            #ndkt-tooltip-box .ndkt-tt-err { color: #d93025; font-weight: bold; }\n            `;\n            d.head.appendChild(style);\n        }\n\n        // ================= TOAST LỖI / THÀNH CÔNG =================\n        function showToast(d, messages) {\n            const toastId = \'c2-toast-notification\';\n            let existingToast = d.getElementById(toastId);\n            if (existingToast) existingToast.remove();\n            if (!messages || messages.length === 0) return;\n            const toast = d.createElement(\'div\');\n            toast.id = toastId;\n            toast.style.cssText = \'position: fixed; top: 15px; left: 15px; z-index: 99999; background-color: #fff3e0; border: 2px dashed #d32f2f; border-left: 5px solid #d32f2f; color: #333; padding: 12px 20px 12px 15px; border-radius: 4px; box-shadow: 0 4px 12px rgba(0,0,0,0.15); font-family: sans-serif; font-size: 13px; max-width: 450px; line-height: 1.4; max-height: 80vh; overflow-y: auto;\';\n            let msgHtml = messages.map(m => \'<div style="margin-bottom: 5px; border-bottom: 1px dashed #f5c396; padding-bottom: 4px;">• \' + escHtml(m) + \'</div>\').join(\'\');\n            toast.innerHTML = \'<div style="font-weight: bold; color: #d32f2f; margin-bottom: 8px; font-size: 14px;">⚠️ C2-02a/NS — PHÁT HIỆN LỖI CHỨNG TỪ</div>\' + msgHtml;\n            const closeBtn = d.createElement(\'div\');\n            closeBtn.innerHTML = \'×\';\n            closeBtn.style.cssText = \'position: absolute; top: 5px; right: 10px; cursor: pointer; font-size: 18px; font-weight: bold; color: #999;\';\n            closeBtn.onclick = () => toast.remove();\n            toast.appendChild(closeBtn);\n            d.body.appendChild(toast);\n            // Mốc tuyệt đối để Python kiểm tra ngay trước khi click đóng iframe.\n            window.__c2ToastHoldUntil = Date.now() + 8000;\n            setTimeout(() => { if (toast.parentNode) toast.remove(); }, 20000);\n        }\n\n        function showSuccessToast(d) {\n            const toastOkId = \'c2-toast-success\';\n            let existingOk = d.getElementById(toastOkId);\n            if (existingOk) existingOk.remove();\n            const toastOk = d.createElement(\'div\');\n            toastOk.id = toastOkId;\n            toastOk.style.cssText = \'position: fixed; top: 15px; left: 15px; z-index: 99999; background-color: #E8F5E9; border: 2px dashed #2E7D32; border-left: 5px solid #2E7D32; color: #155724; padding: 12px 20px 12px 15px; border-radius: 4px; box-shadow: 0 4px 12px rgba(0,0,0,0.15); font-family: sans-serif; font-size: 13px; font-weight: bold; max-width: 400px;\';\n            toastOk.innerText = "✅ C2-02a/NS: Kiểm tra thành công, không phát hiện nghi ngờ sai sót nào!";\n            const closeOk = d.createElement(\'div\');\n            closeOk.innerHTML = \'×\';\n            closeOk.style.cssText = \'position:absolute;top:5px;right:10px;cursor:pointer;font-size:18px;font-weight:bold;color:#999;\';\n            closeOk.onclick = () => toastOk.remove();\n            toastOk.appendChild(closeOk);\n            d.body.appendChild(toastOk);\n            // Mốc tuyệt đối để Python kiểm tra ngay trước khi click đóng iframe.\n            window.__c2ToastHoldUntil = Date.now() + 3000;\n            setTimeout(() => { if (toastOk.parentNode) toastOk.remove(); }, 5000);\n        }\n\n        // ================= TIỆN ÍCH =================\n        function xpathFirst(d, expr) {\n            try {\n                const result = d.evaluate(expr, d, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null);\n                return result.singleNodeValue;\n            } catch (e) { return null; }\n        }\n        function xpathAll(d, expr) {\n            const nodes = [];\n            try {\n                const result = d.evaluate(expr, d, null, XPathResult.ORDERED_NODE_SNAPSHOT_TYPE, null);\n                for (let i = 0; i < result.snapshotLength; i++) nodes.push(result.snapshotItem(i));\n            } catch (e) {}\n            return nodes;\n        }\n        function parseDateVN(dateStr) {\n            if (!dateStr || dateStr === \'-\') return null;\n            const mm = dateStr.replace(/[\\s\\u00A0\\n\\r]/g, \'\').match(reNgayVN);\n            return mm ? new Date(+mm[3], +mm[2] - 1, +mm[1]) : null;\n        }\n        // Quét node lá 1 LẦN duy nhất dùng chung cho mọi khâu (tránh reflow lặp)\n        function quetLeafNodes(d) {\n            const out = [];\n            const all = d.body.querySelectorAll(\'div,span,td\');\n            for (let i = 0; i < all.length; i++) {\n                const el = all[i];\n                if (el.children.length > 0 && el.tagName !== \'TD\') continue;\n                const t = el.textContent.trim();\n                if (!t) continue;\n                out.push({ el: el, text: t });\n            }\n            return out;\n        }\n        // Tìm NGÀY LẬP CHỨNG TỪ: dòng "Ngày X tháng Y năm Z" nằm ngay phía trên Kế toán trưởng\n        function timNgayLapChungTu(nodes) {\n            const ungVien = [];\n            let neoEl = null;\n            for (let i = 0; i < nodes.length; i++) {\n                const t = nodes[i].text;\n                if (t.length > 45) continue;\n                if (!neoEl && NEO_NGAY_LAP.indexOf(t) !== -1) { neoEl = nodes[i].el; continue; }\n                const mNgayLap = t.match(reNgayLapDayDu);\n                if (mNgayLap) ungVien.push({ el: nodes[i].el, text: mNgayLap[0], date: new Date(+mNgayLap[3], +mNgayLap[2] - 1, +mNgayLap[1]) });\n            }\n            if (!ungVien.length) return null;\n            const neoTop = neoEl ? neoEl.getBoundingClientRect().top : Infinity;\n            let best = null, bestTop = -Infinity, dauTien = null, dauTienTop = Infinity;\n            for (let i = 0; i < ungVien.length; i++) {\n                const top = ungVien[i].el.getBoundingClientRect().top;\n                if (top < dauTienTop) { dauTienTop = top; dauTien = ungVien[i]; }\n                if (top < neoTop && top > bestTop) { bestTop = top; best = ungVien[i]; }\n            }\n            return best || dauTien;\n        }\n\n        // ================= KIỂM TRA BẢNG KÊ =================\n        function kiemTraBangKe(d, errors, curTK, errorTKs, ngayLap) {\n            const cells = d.querySelectorAll(\'div.jrcel\');\n            if (cells.length === 0) return;\n            const now = new Date();\n            const currentYear = now.getFullYear(), currentMonth = now.getMonth() + 1;\n            const rowMap = new Map();\n            let nguonLeft = -1;\n            for (let i = 0; i < cells.length; i++) {\n                const cell = cells[i];\n                const top = parseFloat(cell.style.top);\n                const left = parseFloat(cell.style.left);\n                if (isNaN(top) || isNaN(left)) continue;\n                const txtRaw = cell.textContent;\n                if (nguonLeft === -1 && txtRaw.length < 40) {\n                    const txt = txtRaw.replace(/\\s+/g, \' \').trim().toLowerCase();\n                    if (txt.indexOf(\'mã nguồn\') !== -1 || txt.indexOf(\'nguồn ns\') !== -1) nguonLeft = Math.round(left);\n                }\n                const key = Math.round(top);\n                let row = rowMap.get(key);\n                if (!row) { row = []; rowMap.set(key, row); }\n                row.push({ dom: cell, left: left, text: txtRaw.trim() });\n            }\n            const ndktChecked = new Set();\n            const isTienGui = !!curTK && (curTK.indexOf(\'37\') === 0 || curTK.indexOf(\'35\') === 0);\n            rowMap.forEach((rowCells) => {\n                if (rowCells.length < 5) return;\n                rowCells.sort((a, b) => a.left - b.left);\n                const textNoiDung = rowCells[0].text;\n                if (textNoiDung.indexOf(\'Nội dung thanh toán\') !== -1 ||\n                    textNoiDung.indexOf(\'(1)\') !== -1 ||\n                    textNoiDung.indexOf(\'Tổng cộng\') !== -1) return;\n\n                // --- MÃ NGUỒN trên TK tiền gửi (35xx/37xx): không được ghi ---\n                if (isTienGui && nguonLeft !== -1) {\n                    const cellNguon = rowCells.find(c => Math.abs(Math.round(c.left) - nguonLeft) <= 5);\n                    if (cellNguon) {\n                        const maNguon = cellNguon.text;\n                        if (maNguon && maNguon !== \'00\' && maNguon !== \'-\') {\n                            errors.push(\'[Mã nguồn] Tài khoản Tiền gửi (\' + curTK + \') không được ghi Mã nguồn "\' + maNguon + \'"\');\n                            const htmlNK = cellNguon.dom.innerHTML;\n                            const regNK = new RegExp(\'>\\\\s*(\' + maNguon + \')\\\\s*<\');\n                            cellNguon.dom.innerHTML = regNK.test(htmlNK)\n                                ? htmlNK.replace(regNK, \'><span class="ma-nguon-error">$1</span><\')\n                                : \'<span class="ma-nguon-error">\' + htmlNK + \'</span>\';\n                            errorTKs.add(curTK);\n                        }\n                    }\n                }\n\n                const cellHD = rowCells[2];\n                const cellCT = rowCells[4];\n                const cellNDKT = rowCells.length >= 6 ? rowCells[5] : null;\n\n                // --- MÃ NDKT: đối chiếu OFFLINE với Danh mục Tiểu mục MLNSNN ---\n                if (cellNDKT) {\n                    const code = cellNDKT.text;\n                    if (re4So.test(code) && !laMaNDKTHopLe(code)) {\n                        cellNDKT.dom.classList.add(\'date-error-blink\');\n                        if (!ndktChecked.has(code)) {\n                            ndktChecked.add(code);\n                            errors.push(\'[Mã NDKT] Không tìm thấy mã "\' + code + \'" trong Danh mục Tiểu mục!\');\n                        }\n                    }\n                }\n\n                if (!cellCT) return;\n                const strHD = cellHD ? cellHD.text : \'\';\n                const strCT = cellCT.text;\n                const dateHD = parseDateVN(strHD);\n                const dateCT = parseDateVN(strCT);\n                if (!dateHD) return;\n\n                if (dateCT && dateHD > dateCT) {\n                    errors.push(\'[Bảng kê] Ngày Hóa đơn (\' + strHD + \') LỚN HƠN Ngày Chứng từ (\' + strCT + \')\');\n                    cellHD.dom.classList.add(\'date-error-blink\');\n                    cellCT.dom.classList.add(\'date-error-blink\');\n                }\n                if (ngayLap && ngayLap.date && dateHD > ngayLap.date) {\n                    errors.push(\'[Bảng kê] Ngày Hóa đơn (\' + strHD + \') LỚN HƠN Ngày lập chứng từ (\' + ngayLap.text + \')\');\n                    cellHD.dom.classList.add(\'date-error-blink\');\n                    ngayLap.el.classList.add(\'ngay-lap-error\');\n                }\n                if (currentMonth >= 2 && currentMonth <= 12 && dateHD.getFullYear() !== currentYear) {\n                    errors.push(\'[Bảng kê] Năm Hóa đơn (\' + strHD + \') KHÔNG KHỚP năm hiện tại (\' + currentYear + \')\');\n                    cellHD.dom.classList.add(\'date-error-blink\');\n                }\n            });\n        }\n\n        // ================= TÔ ĐỎ LỖI =================\n        function highlightErrors(nodes, errorTKs, errorNguons, errorChuongs, errorCapNS) {\n            const now = new Date();\n            const currentYear = now.getFullYear(), currentMonth = now.getMonth() + 1;\n            const tkArray = Array.from(errorTKs);\n            const chuongArray = Array.from(errorChuongs);\n            const coNguon = errorNguons.size > 0;\n            for (let i = 0; i < nodes.length; i++) {\n                const el = nodes[i].el, text = nodes[i].text;\n                if (coNguon && errorNguons.has(text)) { el.classList.add(\'error-blink\'); continue; }\n                if (text.indexOf(\'Tài khoản:\') !== -1) {\n                    for (let k = 0; k < tkArray.length; k++) {\n                        const tk = tkArray[k];\n                        if (text.indexOf(tk) === -1) continue;\n                        el.classList.add(\'error-blink\');\n                        if (errorCapNS.has(tk) && reCapNSTrongTK.test(el.innerHTML)) {\n                            el.innerHTML = el.innerHTML.replace(reCapNSTrongTK, \'$1<span class="cap-ns-error">$2</span>$3\');\n                        }\n                        break;\n                    }\n                } else if (text.indexOf(\'Mã chương:\') !== -1) {\n                    for (let k = 0; k < chuongArray.length; k++) {\n                        if (text.indexOf(chuongArray[k]) !== -1) { el.classList.add(\'error-blink\'); break; }\n                    }\n                } else if (text.indexOf(\'Năm NS:\') !== -1) {\n                    const mNam = text.match(regNamNS);\n                    if (mNam) {\n                        const docYear = parseInt(mNam[1], 10);\n                        if (currentMonth === 1) el.classList.add(\'year-yellow\');\n                        else if (docYear === currentYear) el.classList.add(\'year-blue\');\n                        else el.classList.add(\'year-red\');\n                    }\n                }\n            }\n        }\n\n        // ============ KIỂM TRA DỰ TOÁN TẠM CẠP (GIỮ TỪ BẢN CŨ) ============\n        // Quy tắc: Dự toán tạm cấp KHÔNG dùng tài khoản 9523 hoặc 9527.\n        // Chứng từ CÓ TÍCH "Dự toán tạm cấp" mà đang dùng TK 9523/9527 -> cảnh báo\n        function kiemTraDuToanTamCap(d, errors, errorTKs, curTK) {\n            if (curTK !== "9523" && curTK !== "9527") return;\n            const elTick = xpathFirst(d, \'//*[@id="div_print"]/div[1]/div[26]/span/span\');\n            const noiDungTick = elTick ? elTick.textContent.replace(/\\u00A0/g, \' \').trim() : "";\n            if (!noiDungTick) return;\n            errors.push(\'Dự toán tạm cấp không dùng tài khoản 9523 hoặc 9527 (đang dùng TK \' + curTK + \')\');\n            errorTKs.add(curTK);\n            const nhanDuToan = xpathAll(d, "//*[contains(text(), \'Dự toán tạm cấp\')]");\n            nhanDuToan.forEach(el => {\n                const target = el.parentElement || el;\n                target.classList.add(\'error-blink\');\n            });\n        }\n\n        // ================= HÀM CHÍNH =================\n        function kiemTraChungTu(d) {\n            let text = d.body.innerText;\n            let coMau = false;\n            for (let i = 0; i < MAU_HOP_LE.length; i++) if (text.indexOf(MAU_HOP_LE[i]) !== -1) { coMau = true; break; }\n            if (!coMau) return [];\n            let lines = text.split(/\\r?\\n/).map(line => line.replace(/\\u00A0/g, \' \').trim()).filter(line => line !== "");\n            let curTK = "", currentMaChuong = "", prevLine = "";\n            let inSection = false, sysCapNS = 0, daBaoCapNS = false, daBaoNamNS = false;\n            let errors = [];\n            let errorTKs = new Set(), errorNguons = new Set(), errorChuongs = new Set(), errorCapNS = new Set();\n            const now = new Date();\n            const currentYear = now.getFullYear();\n            const currentMonth = now.getMonth() + 1;\n\n            for (let i = 0; i < lines.length; i++) {\n                let line = lines[i];\n\n                // --- Năm ngân sách (báo 1 lần) ---\n                if (!daBaoNamNS && currentMonth >= 2 && currentMonth <= 12) {\n                    let matchNamNS = line.match(regNamNS);\n                    if (matchNamNS) {\n                        let docYear = parseInt(matchNamNS[1], 10);\n                        if (docYear !== currentYear) {\n                            errors.push(\'Năm NS (\' + docYear + \') không khớp với năm hiện tại (\' + currentYear + \')\');\n                            daBaoNamNS = true;\n                        }\n                    }\n                }\n\n                // --- Tài khoản + CẤP NGÂN SÁCH (bỏ qua dòng "Nợ/Có tài khoản") ---\n                if (line.indexOf(\'ài khoản:\') !== -1 && !reNoCoTK.test(line)) {\n                    let matchTK = line.match(reTK);\n                    if (matchTK) {\n                        curTK = matchTK[1];\n                        sysCapNS = parseInt(matchTK[2], 10);\n                        if (!daBaoCapNS && curTK.charAt(0) === \'9\' && CAP_NS_HOP_LE.indexOf(sysCapNS) === -1) {\n                            daBaoCapNS = true;\n                            errorTKs.add(curTK);\n                            errorCapNS.add(curTK);\n                            errors.push(sysCapNS === 3\n                                ? \'[Cấp NS] Tài khoản \' + curTK + \'.\' + sysCapNS + \' - CẤP NGÂN SÁCH 3 KHÔNG TỒN TẠI (không còn ngân sách cấp huyện)\'\n                                : \'[Cấp NS] Tài khoản \' + curTK + \'.\' + sysCapNS + \' - Cấp ngân sách không hợp lệ (chỉ có 1-TW, 2-Tỉnh, 4-Xã)\');\n                        }\n                    }\n                }\n                let matchChuong = line.match(reChuong);\n                if (matchChuong) currentMaChuong = matchChuong[1];\n                if (!inSection && line.includes("(5)")) { inSection = true; continue; }\n                if (!inSection) continue;\n                if (line.includes("Tổng cộng")) break;\n\n                // --- Nguồn 13/14 với TK 9523/9527 (GIỮ TỪ BẢN CŨ) ---\n                if (curTK !== "" && reNguonLine.test(line) && reMaNganh.test(prevLine)) {\n                    let nguon = line;\n                    if (curTK === "9523" && (nguon !== "13" && nguon !== "14")) {\n                        errors.push(\'TK 9523 nhưng nguồn là \' + nguon + \' (Bắt buộc 13/14)\');\n                        errorTKs.add(curTK); errorNguons.add(nguon);\n                    }\n                    if (curTK === "9527" && nguon === "13") {\n                        errors.push(\'TK 9527 nhưng nguồn là 13\');\n                        errorTKs.add(curTK); errorNguons.add(nguon);\n                    }\n                }\n\n                // --- Mã chương vs Cấp NS ---\n                if (reNguonGeneral.test(line) && currentMaChuong !== "") {\n                    let chuongNum = parseInt(currentMaChuong, 10);\n                    let capChuong = 0;\n                    if (chuongNum >= 1 && chuongNum <= 399) capChuong = 1;\n                    else if (chuongNum >= 400 && chuongNum <= 599) capChuong = 2;\n                    else if (chuongNum >= 800 && chuongNum <= 989) capChuong = 4;\n                    if (capChuong === 0) {\n                        errors.push(\'Mã chương \' + currentMaChuong + \' không hợp lệ (Không thuộc cấp 1, 2, 4)\');\n                        errorChuongs.add(currentMaChuong);\n                    } else if (sysCapNS > 0 && CAP_NS_HOP_LE.indexOf(sysCapNS) !== -1 && capChuong !== sysCapNS) {\n                        errors.push(\'Mã chương \' + currentMaChuong + \' (Cấp \' + capChuong + \') lệch với Cấp NS của TK (\' + sysCapNS + \')\');\n                        errorChuongs.add(currentMaChuong);\n                    }\n                }\n                prevLine = line;\n            }\n\n            const nodes = quetLeafNodes(d);\n            const ngayLap = timNgayLapChungTu(nodes);\n            kiemTraBangKe(d, errors, curTK, errorTKs, ngayLap);\n            kiemTraDuToanTamCap(d, errors, errorTKs, curTK);\n            injectStyles(d);\n            highlightErrors(nodes, errorTKs, errorNguons, errorChuongs, errorCapNS);\n            ganTatCaTooltip(d);\n\n            return Array.from(new Set(errors));\n        }\n\n        // ================= TOOLTIP TRA CỨU TÊN TIỂU MỤC (nhóm 1 v8.1) =================\n        function layHopTooltip(d) {\n            let box = d.getElementById(\'ndkt-tooltip-box\');\n            if (!box) {\n                box = d.createElement(\'div\');\n                box.id = \'ndkt-tooltip-box\';\n                d.body.appendChild(box);\n            }\n            return box;\n        }\n        function noiDungTooltip(code) {\n            const info = DM_INFO.get(code);\n            if (!info) {\n                return { loi: true,\n                    html: \'<div class="ndkt-tt-code">Mã NDKT \' + escHtml(code) + \'</div>\' +\n                          \'<div class="ndkt-tt-err">✗ Không có trong Danh mục Tiểu mục MLNSNN</div>\' +\n                          \'<div class="ndkt-tt-muc">Kiểm tra lại: có thể đang ghi nhầm mã <b>Mục</b> (mã tổng) hoặc mã đã hết hiệu lực.</div>\' };\n            }\n            let html = \'<div class="ndkt-tt-code">Tiểu mục \' + escHtml(code) + \'</div>\' +\n                       \'<div class="ndkt-tt-name">\' + escHtml(info.ten) + \'</div>\';\n            if (info.muc) html += \'<div class="ndkt-tt-muc">Thuộc Mục \' + escHtml(info.muc) + \' – \' + escHtml(info.tenMuc) + \'</div>\';\n            if (info.ghiChu) html += \'<div class="ndkt-tt-note"><b>Ghi chú:</b> \' + escHtml(info.ghiChu) + \'</div>\';\n            return { loi: false, html: html };\n        }\n        function datViTriTooltip(d, box, x, y) {\n            const w = box.offsetWidth, h = box.offsetHeight;\n            const vw = window.innerWidth || d.documentElement.clientWidth;\n            const vh = window.innerHeight || d.documentElement.clientHeight;\n            let left = x + 16, top = y + 18;\n            if (left + w > vw - 8) left = Math.max(8, x - w - 16);\n            if (top + h > vh - 8) top = Math.max(8, y - h - 14);\n            box.style.left = left + \'px\';\n            box.style.top = top + \'px\';\n        }\n        function hienTooltip(d, box, code, x, y) {\n            const nd = noiDungTooltip(code);\n            box.innerHTML = nd.html;\n            box.classList.toggle(\'ndkt-tt-error\', nd.loi);\n            box.style.display = \'block\';\n            datViTriTooltip(d, box, x, y);\n        }\n        // Uỷ quyền sự kiện: 1 bộ listener cho cả trang\n        function ganUyQuyenTooltip(d) {\n            if (d.__ndktDelegated) return;\n            d.__ndktDelegated = true;\n            const box = layHopTooltip(d);\n            let dangHover = null;\n            const onMove = (e) => datViTriTooltip(d, box, e.clientX, e.clientY);\n            const an = () => {\n                if (!dangHover) return;\n                dangHover = null;\n                box.style.display = \'none\';\n                d.removeEventListener(\'mousemove\', onMove);\n            };\n            d.addEventListener(\'mouseover\', (e) => {\n                const t = e.target && e.target.closest ? e.target.closest(\'.ndkt-hoverable\') : null;\n                if (!t) { an(); return; }\n                if (t === dangHover) return;\n                dangHover = t;\n                const code = t.getAttribute(\'data-ndkt-code\') || (t.textContent || \'\').replace(/\\s+/g, \'\');\n                hienTooltip(d, box, code, e.clientX, e.clientY);\n                d.addEventListener(\'mousemove\', onMove, { passive: true });\n            }, { passive: true });\n            d.addEventListener(\'mouseout\', (e) => {\n                if (!dangHover) return;\n                const to = e.relatedTarget;\n                if (to && dangHover.contains(to)) return;\n                an();\n            }, { passive: true });\n        }\n        function timVungCotNDKT(d) {\n            const vungs = [];\n            const els = d.body.querySelectorAll(\'div,td,span\');\n            for (let i = 0; i < els.length; i++) {\n                const el = els[i];\n                const raw = el.textContent;\n                if (!raw || raw.length > 40) continue;\n                if (TIEU_DE_COT_NDKT.indexOf(raw.replace(/\\s+/g, \'\').toLowerCase()) === -1) continue;\n                const r = el.getBoundingClientRect();\n                if (!r.width || !r.height) continue;\n                vungs.push({ left: r.left + window.pageXOffset, right: r.right + window.pageXOffset, bottom: r.bottom + window.pageYOffset });\n            }\n            return vungs;\n        }\n        // Gắn tooltip cho cột "Mã NDKT" trong bảng kê\n        function ganTooltipNDKT(d) {\n            let vungs;\n            try { vungs = timVungCotNDKT(d); } catch (e) { return 0; }\n            if (!vungs.length) return 0;\n            injectStyles(d);\n            const ungVien = [];\n            const divs = d.body.querySelectorAll(\'div:not([data-ndkt-bound])\');\n            for (let i = 0; i < divs.length; i++) {\n                const el = divs[i];\n                const raw = el.textContent;\n                if (!raw || raw.length > 12) continue;\n                const code = raw.replace(/\\s+/g, \'\');\n                if (!re4So.test(code)) continue;\n                const p = el.parentElement;\n                if (p && p.textContent.replace(/\\s+/g, \'\') === code) continue;\n                ungVien.push({ el: el, code: code });\n            }\n            if (!ungVien.length) return 0;\n            const chon = [];\n            for (let i = 0; i < ungVien.length; i++) {\n                const r = ungVien[i].el.getBoundingClientRect();\n                if (!r.width || !r.height) continue;\n                const cx = r.left + r.width / 2 + window.pageXOffset;\n                const cy = r.top + window.pageYOffset;\n                for (let k = 0; k < vungs.length; k++) {\n                    const v = vungs[k];\n                    if (cx >= v.left - 2 && cx <= v.right + 2 && cy >= v.bottom - 3) { chon.push(ungVien[i]); break; }\n                }\n            }\n            if (!chon.length) return 0;\n            for (let i = 0; i < chon.length; i++) {\n                const el = chon[i].el;\n                el.setAttribute(\'data-ndkt-bound\', \'1\');\n                el.setAttribute(\'data-ndkt-code\', chon[i].code);\n                el.classList.add(\'ndkt-hoverable\');\n                if (el.title) el.title = \'\';\n            }\n            ganUyQuyenTooltip(d);\n            return chon.length;\n        }\n        // (MỚI 8.1) Tooltip cho dòng "Mã NDKT: xxxx" ngoài bảng kê (khối Nộp NSNN)\n        function ganTooltipNDKTNoiDung(d) {\n            const els = d.body.querySelectorAll(\'span:not([data-ndkt-inline]),div:not([data-ndkt-inline]),td:not([data-ndkt-inline])\');\n            const chon = [];\n            for (let i = 0; i < els.length; i++) {\n                const el = els[i];\n                if (el.children.length) continue;\n                const raw = el.textContent;\n                if (!raw || raw.length > 30) continue;\n                if (raw.indexOf(\'NDKT\') === -1) continue;\n                const mInline = raw.replace(/\\u00A0/g, \' \').replace(/\\s+/g, \' \').trim().match(reNDKTNoiDung);\n                if (!mInline) continue;\n                chon.push({ el: el, nhan: mInline[1], code: mInline[2] });\n            }\n            if (!chon.length) return 0;\n            injectStyles(d);\n            for (let i = 0; i < chon.length; i++) {\n                const c = chon[i];\n                c.el.setAttribute(\'data-ndkt-inline\', \'1\');\n                c.el.innerHTML =\n                    \'<span class="ndkt-inline-label">\' + escHtml(c.nhan) + \'</span>\' +\n                    \'<span class="ndkt-hoverable ndkt-inline-code" data-ndkt-code="\' + c.code + \'">\' + c.code + \'</span>\';\n            }\n            ganUyQuyenTooltip(d);\n            return chon.length;\n        }\n        function ganTatCaTooltip(d) {\n            let n = 0;\n            try { n += ganTooltipNDKT(d); } catch (e) {}\n            try { n += ganTooltipNDKTNoiDung(d); } catch (e) {}\n            return n;\n        }\n\n        // ================= THỰC THI =================\n        let errors = [];\n        try { errors = kiemTraChungTu(doc); } catch (e) {\n            return { status: "error", reason: String(e), errors: [], total_errors: 0 };\n        }\n        if (errors.length === 0) {\n            try { showSuccessToast(doc); } catch (e) {}\n        } else {\n            // Hiện bảng lỗi trong chính iframe; bản cũ chỉ định nghĩa showToast nhưng quên gọi.\n            try { showToast(doc, errors); } catch (e) {}\n        }\n        return { status: "success", errors: errors, total_errors: errors.length };\n    })(arguments[0]);\n    '
        
        try:
            ket_qua = driver.execute_script(js_code, DM_TIEUMUC_RAW)
            if ket_qua and ket_qua.get('status') == 'success':
                co_loi = bool(ket_qua.get('errors'))
                toast_selector = '#c2-toast-notification' if co_loi else '#c2-toast-success'
                thoi_gian_giu = 8 if co_loi else 3
                bat_dau_giu = time.monotonic()
                
                try:
                    
                    try:
                        driver.set_script_timeout(20)
                        driver.execute_async_script("\n                    const selector = arguments[0];\n                    const holdMs = arguments[1];\n                    const done = arguments[arguments.length - 1];\n                    const deadline = Date.now() + 2000;\n                    let called = false;\n\n                    function finish(value) {\n                        if (called) return;\n                        called = true;\n                        done(value);\n                    }\n\n                    function holdAfterPaint() {\n                        const win = document.defaultView || window;\n                        const hold = () => setTimeout(() => finish('held'), holdMs);\n                        if (win.requestAnimationFrame) {\n                            win.requestAnimationFrame(() => win.requestAnimationFrame(hold));\n                        } else {\n                            setTimeout(hold, 50);\n                        }\n                    }\n\n                    function waitToast() {\n                        const toast = document.querySelector(selector);\n                        if (toast && toast.getClientRects().length > 0) {\n                            holdAfterPaint();\n                        } else if (Date.now() < deadline) {\n                            setTimeout(waitToast, 50);\n                        } else {\n                            finish('toast-missing');\n                        }\n                    }\n\n                    waitToast();\n                ", toast_selector, int(thoi_gian_giu * 1000))
                    finally:
                        pass
                    except Exception:
                        loi_giu = None
                        
                        try:
                            print(f'''[C2-02a] JS giữ toast gặp lỗi, chuyển sang bộ đếm dự phòng: {loi_giu}''')
                        finally:
                            loi_giu = None
                            del loi_giu
                        loi_giu = None
                        del loi_giu
                        da_giu = time.monotonic() - bat_dau_giu
                        con_lai = thoi_gian_giu - da_giu
                        if con_lai > 0:
                            time.sleep(con_lai)


                    tong_da_giu = time.monotonic() - bat_dau_giu
                    print(f'''[C2-02a] Đã khóa iframe {tong_da_giu:.1f}s ({'CÓ LỖI' if co_loi else 'KHÔNG LỖI'})''')
                da_giu = time.monotonic() - bat_dau_giu
                con_lai = thoi_gian_giu - da_giu
                if con_lai > 0:
                    time.sleep(con_lai)

                tong_da_giu = time.monotonic() - bat_dau_giu
                print(f'''[C2-02a] Đã khóa iframe {tong_da_giu:.1f}s ({'CÓ LỖI' if co_loi else 'KHÔNG LỖI'})''')
        finally:
            return ket_qua
            except Exception:
                e = None
                
                try:
                    print(f'''Lỗi thực thi JS kiểm tra C2-02a/NS: {e}''')
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def cho_du_thoi_gian_toast_c202a(driver, thoi_gian_du_phong):
        '''Khóa điểm đóng iframe đến khi hết mốc thời gian do toast JS thiết lập.'''
        bat_dau = time.monotonic()
        
        try:
            moc_js = driver.execute_script('return Number(window.__c2ToastHoldUntil || 0);')
            if moc_js and moc_js > 0:
                con_lai_ms = driver.execute_script('return Math.max(0, Number(window.__c2ToastHoldUntil || 0) - Date.now());')
                if con_lai_ms:
                    if con_lai_ms <= 0:
                        pass
                    else:
                        time.sleep(min(0.2, con_lai_ms / 1000))
                else:
                    time.sleep(thoi_gian_du_phong)
            else:
                except Exception:
                    e = None
                    
                    try:
                        da_cho = time.monotonic() - bat_dau
                        con_lai = thoi_gian_du_phong - da_cho
                        if con_lai > 0:
                            time.sleep(con_lai)
                        print(f'''[C2-02a] Không đọc được mốc toast, đã dùng bộ đếm dự phòng: {e}''')
                    finally:
                        e = None
                        del e
                    e = None
                    del e
                    return None



    SLA_TAM_DUNG = threading.Event()
    
    def inject_sla_canh_bao(driver):
        '''
    TỰ ĐỘNG tiêm cảnh báo SLA 24h (theo userscript "Cảnh báo hạn Xử lý Hồ sơ KBNN v8.6")
    vào trang danh sách hồ sơ DVC đang mở trong Chrome:
      - Badge đếm ngược "Còn: Xh Ym" ngay trong từng dòng hồ sơ (xanh/cam/đỏ)
      - "Quá hạn" nền đỏ + cả dòng chuyển hồng
      - Nhấp nháy đỏ phần GIỜ GỬI nếu gửi buổi sáng mà đến chiều chưa được tiếp nhận
      - Tự chạy nền bằng MutationObserver + refresh 60s => KHÔNG cần bấm nút nào
    Idempotent: gọi nhiều lần cũng chỉ tiêm 1 lần/trang.
    '''
        sla_js = '\n    (function() {\n        // Chỉ chạy trên hệ thống DVC/KBNN của Tài chính\n        if (!/(^|\\.)vst\\.gov\\.vn$/i.test(location.hostname)) return \'skip-host\';\n        // CHỈ tiêm ở cửa sổ GỐC - tuyệt đối không nhảy vào iframe bản in / popup dialog-request\n        // (observer characterData trên tài liệu in hàng nghìn div jrcel = lag kinh khủng khi Ktra Hồ Sơ)\n        if (window.top !== window) return \'skip-iframe\';\n        if (/adf\\.dialog-request/i.test(location.href)) return \'skip-print\';\n        if (window.__kbnnSlaInjected) return \'already\';\n        window.__kbnnSlaInjected = true;\n        const SLA_HOURS = 24;\n        console.log("🚀 [Tool ho tro DVC] Bat canh bao SLA 24h (v8.6) - tu dong chay nen");\n\n        if (!document.getElementById(\'kbnn-alert-styles\')) {\n            const style = document.createElement(\'style\');\n            style.id = \'kbnn-alert-styles\';\n            style.innerHTML = `\n                @keyframes slowPulseAlert {\n                    0% { opacity: 1; color: #dc3545; text-shadow: 0 0 2px rgba(220,53,69,0.4); }\n                    50% { opacity: 0.2; color: #ff0000; text-shadow: none; }\n                    100% { opacity: 1; color: #dc3545; text-shadow: 0 0 2px rgba(220,53,69,0.4); }\n                }\n                .red-time-blink {\n                    color: #dc3545;\n                    font-weight: bold;\n                    animation: slowPulseAlert 1.5s ease-in-out infinite;\n                    display: inline-block;\n                }\n            `;\n            document.head.appendChild(style);\n        }\n\n        function parseDateString(dateStr) {\n            if (!dateStr) return null;\n            const parts = dateStr.trim().split(\' \');\n            if (parts.length !== 2) return null;\n            const dateParts = parts[0].split(\'/\');\n            const timeParts = parts[1].split(\':\');\n            if (dateParts.length !== 3 || timeParts.length !== 2) return null;\n            return new Date(dateParts[2], parseInt(dateParts[1]) - 1, dateParts[0], timeParts[0], timeParts[1]);\n        }\n\n        function calculateDeadline(startDate, slaHours) {\n            let msToAdd = (slaHours * 60 * 60 * 1000) - 60000;\n            let currentDate = new Date(startDate.getTime());\n            while (msToAdd > 0) {\n                currentDate.setTime(currentDate.getTime() + 60000);\n                if (currentDate.getDay() !== 0 && currentDate.getDay() !== 6) msToAdd -= 60000;\n            }\n            return currentDate;\n        }\n\n        function getRemainingMs(now, deadline) {\n            let currentDate = new Date(now.getTime());\n            currentDate.setSeconds(0, 0);\n            if (currentDate >= deadline) return 0;\n            let timeLeftMs = 0;\n            while (currentDate < deadline) {\n                currentDate.setTime(currentDate.getTime() + 60000);\n                if (currentDate.getDay() !== 0 && currentDate.getDay() !== 6) timeLeftMs += 60000;\n            }\n            return timeLeftMs;\n        }\n\n        function getOverdueMs(deadline, now) {\n            let currentDate = new Date(now.getTime());\n            currentDate.setSeconds(0, 0);\n            if (currentDate <= deadline) return 0;\n            let overdueMs = 0;\n            let start = new Date(deadline.getTime());\n            while (start < currentDate) {\n                start.setTime(start.getTime() + 60000);\n                if (start.getDay() !== 0 && start.getDay() !== 6) overdueMs += 60000;\n            }\n            return overdueMs;\n        }\n\n        function formatTimeLeft(timeLeftMs) {\n            const hours = Math.floor(timeLeftMs / (1000 * 60 * 60));\n            const minutes = Math.floor((timeLeftMs % (1000 * 60 * 60)) / (1000 * 60));\n            return { hours, minutes };\n        }\n\n        function highlightTimeText(element, dateObj, now) {\n            if (!element || !dateObj || element.querySelector(\'.red-time-blink\')) return;\n            const sendHour = dateObj.getHours();\n            const sendMinute = dateObj.getMinutes();\n            const sendTimeInMinutes = (sendHour * 60) + sendMinute;\n            const isMorningSend = sendTimeInMinutes >= 300 && sendTimeInMinutes <= 510;\n            const isAfternoonNow = now.getHours() >= 15;\n            if (isMorningSend && isAfternoonNow) {\n                const originalText = element.textContent.trim().replace(/\\s+/g, \' \');\n                const parts = originalText.split(\' \');\n                if (parts.length === 2) {\n                    element.innerHTML = parts[0] + \' <span class="red-time-blink">\' + parts[1] + \'</span>\';\n                }\n            }\n        }\n\n        function getColumnIndices() {\n            let indices = { send: -1, receive: -1, status: -1, complete: -1 };\n            const ths = document.querySelectorAll(\'table.x11n tr:last-child th\');\n            for (let i = 0; i < ths.length; i++) {\n                const th = ths[i];\n                const text = th.textContent.trim().toLowerCase();\n                let realIdx = th.cellIndex !== undefined ? th.cellIndex : i;\n                if (indices.send === -1 && text.includes(\'ngày gửi\')) indices.send = realIdx;\n                if (indices.receive === -1 && text.includes(\'ngày tiếp nhận\')) indices.receive = realIdx;\n                if (indices.status === -1 && text === \'trạng thái\') indices.status = realIdx;\n                if (indices.complete === -1 && text.includes(\'ngày hoàn thành\')) indices.complete = realIdx;\n            }\n            return indices;\n        }\n\n        function addTimerToCell(cell, linkElement, now, rowElement, isSendDate) {\n            const dateStr = linkElement.textContent.trim().replace(/\\s+/g, \' \');\n            if (!linkElement.deadlineObj) {\n                const dateObj = parseDateString(dateStr);\n                if (!dateObj) return;\n                linkElement.originalDateObj = dateObj;\n                linkElement.deadlineObj = calculateDeadline(dateObj, SLA_HOURS);\n            }\n            if (isSendDate) highlightTimeText(linkElement, linkElement.originalDateObj, now);\n            const timeLeftMs = getRemainingMs(now, linkElement.deadlineObj);\n            let timerSpan = cell.querySelector(\'.timer-countdown-list\');\n            if (!timerSpan) {\n                timerSpan = document.createElement(\'div\');\n                timerSpan.className = \'timer-countdown-list\';\n                timerSpan.style.cssText = \'font-weight:bold; margin-top:4px; font-size:11px; display:block; width:fit-content; white-space:nowrap; padding:2px 6px; border-radius:4px;\';\n                cell.appendChild(timerSpan);\n            }\n            timerSpan.style.border = "none";\n            if (timeLeftMs <= 0) {\n                const overdueMs = getOverdueMs(linkElement.deadlineObj, now);\n                const ft = formatTimeLeft(overdueMs);\n                timerSpan.innerText = \'Quá hạn: \' + ft.hours + \'h \' + ft.minutes + \'m\';\n                timerSpan.style.color = "white";\n                timerSpan.style.backgroundColor = "#dc3545";\n                if (rowElement) rowElement.style.backgroundColor = "#f8d7da";\n            } else {\n                const ft = formatTimeLeft(timeLeftMs);\n                timerSpan.innerText = \'Còn: \' + ft.hours + \'h \' + ft.minutes + \'m\';\n                if (ft.hours < 2) {\n                    timerSpan.style.color = "#dc3545";\n                    timerSpan.style.backgroundColor = "#f8d7da";\n                    if (rowElement) rowElement.style.backgroundColor = "#fff3cd";\n                } else if (ft.hours < 6) {\n                    timerSpan.style.color = "#fd7e14";\n                    timerSpan.style.backgroundColor = "#fff3cd";\n                    if (rowElement) rowElement.style.backgroundColor = "";\n                } else {\n                    timerSpan.style.color = "#28a745";\n                    timerSpan.style.backgroundColor = "#d4edda";\n                    if (rowElement) rowElement.style.backgroundColor = "";\n                }\n            }\n        }\n\n        function updateListScreen() {\n            const indices = getColumnIndices();\n            if (indices.send === -1 && indices.status === -1) return;\n            const sendIdx = indices.send !== -1 ? indices.send : 1;\n            const statusIdx = indices.status !== -1 ? indices.status : 3;\n            const receiveIdx = indices.receive;\n            const completeIdx = indices.complete;\n            const rows = document.querySelectorAll(\'tr.x11a[_afrrk]\');\n            if (rows.length === 0) return;\n            const now = new Date();\n            rows.forEach(row => {\n                const completeCell = completeIdx !== -1 ? row.cells[completeIdx] : null;\n                if (completeCell && completeCell.textContent.includes(\'/\')) {\n                    row.querySelectorAll(\'.timer-countdown-list\').forEach(t => t.remove());\n                    row.style.backgroundColor = "";\n                    return;\n                }\n                const sendCell = row.cells[sendIdx];\n                const statusCell = row.cells[statusIdx];\n                const receiveCell = receiveIdx !== -1 ? row.cells[receiveIdx] : null;\n                if (!sendCell || !statusCell) return;\n                let statusText = (statusCell.textContent || \'\').toLowerCase();\n                const statusImg = statusCell.querySelector(\'img\');\n                const statusBtn = statusCell.querySelector(\'button\');\n                if (statusImg) statusText += (statusImg.getAttribute(\'title\') || \'\').toLowerCase();\n                if (statusBtn) statusText += (statusBtn.getAttribute(\'title\') || \'\').toLowerCase();\n                if (statusText.includes(\'từ chối\')) {\n                    row.querySelectorAll(\'.timer-countdown-list\').forEach(t => t.remove());\n                    row.style.backgroundColor = "";\n                    return;\n                }\n                let isReceived = false;\n                if (receiveCell) {\n                    const receiveLink = receiveCell.querySelector(\'a\');\n                    if (receiveLink && receiveLink.textContent.includes(\'/\')) isReceived = true;\n                }\n                if (!isReceived) {\n                    isReceived = statusText.includes(\'đã tiếp nhận\') ||\n                                 statusText.includes(\'phê duyệt\') ||\n                                 (statusImg && statusImg.src && statusImg.src.includes(\'tiepnhanxly.png\'));\n                }\n                if (isReceived) {\n                    const timerSpanSend = sendCell.querySelector(\'.timer-countdown-list\');\n                    if (timerSpanSend) timerSpanSend.remove();\n                    if (receiveCell) {\n                        const receiveLink = receiveCell.querySelector(\'a\');\n                        if (receiveLink && receiveLink.textContent.includes(\'/\')) {\n                            addTimerToCell(receiveCell, receiveLink, now, row, false);\n                        } else {\n                            row.style.backgroundColor = "";\n                        }\n                    } else {\n                        row.style.backgroundColor = "";\n                    }\n                } else {\n                    if (receiveCell) {\n                        const timerSpanReceive = receiveCell.querySelector(\'.timer-countdown-list\');\n                        if (timerSpanReceive) timerSpanReceive.remove();\n                    }\n                    const sendLink = sendCell.querySelector(\'a\');\n                    if (sendLink && sendLink.textContent.includes(\'/\')) {\n                        addTimerToCell(sendCell, sendLink, now, row, true);\n                    }\n                }\n            });\n        }\n\n        function checkDocumentReceived() {\n            const labels = document.querySelectorAll(\'label.af_inputText_label-text\');\n            for (let label of labels) {\n                if (label.textContent.includes(\'Ngày KBNN tiếp nhận:\')) {\n                    const valueCell = label.closest(\'tr\').querySelector(\'td.xso\');\n                    if (valueCell) {\n                        const dateSpan = valueCell.querySelector(\'span[id*="::content"]\');\n                        if (dateSpan && dateSpan.textContent.includes(\'/\')) return true;\n                    }\n                }\n            }\n            return false;\n        }\n\n        function fixADFOverlap() {\n            const rows = document.querySelectorAll(\'tr.x11a[_afrrk]\');\n            if (rows.length === 0) return;\n            const table = rows[0].closest(\'table\');\n            if (table) {\n                let wrapper = table.closest(\'div[id$="::db"]\') || table.parentElement;\n                let depth = 0;\n                while (wrapper && depth < 4 && wrapper.tagName === \'DIV\') {\n                    wrapper.style.setProperty(\'height\', \'auto\', \'important\');\n                    wrapper.style.setProperty(\'max-height\', \'none\', \'important\');\n                    wrapper.style.setProperty(\'overflow\', \'visible\', \'important\');\n                    wrapper = wrapper.parentElement;\n                    depth++;\n                }\n            }\n            const selects = document.querySelectorAll(\'select\');\n            let pagerEl = null;\n            for (let i = 0; i < selects.length; i++) {\n                let parent = selects[i].parentElement;\n                let depth = 0;\n                while (parent && depth < 4) {\n                    if (parent.textContent.includes(\'* Trang\')) { pagerEl = parent; break; }\n                    parent = parent.parentElement;\n                    depth++;\n                }\n                if (pagerEl) break;\n            }\n            if (pagerEl) {\n                let footerWrapper = pagerEl.closest(\'div[id$="::f"]\') || pagerEl.closest(\'table\');\n                let temp = pagerEl;\n                let count = 0;\n                while (temp && count < 6) {\n                    if (window.getComputedStyle(temp).position === \'absolute\') { footerWrapper = temp; break; }\n                    temp = temp.parentElement;\n                    count++;\n                }\n                if (footerWrapper) {\n                    footerWrapper.style.setProperty(\'position\', \'relative\', \'important\');\n                    footerWrapper.style.setProperty(\'top\', \'auto\', \'important\');\n                    footerWrapper.style.setProperty(\'bottom\', \'auto\', \'important\');\n                    footerWrapper.style.setProperty(\'margin-top\', \'25px\', \'important\');\n                    footerWrapper.style.setProperty(\'z-index\', \'100\', \'important\');\n                }\n            }\n        }\n\n        function addTimerToDetailField(labelText, overrideText) {\n            const labels = document.querySelectorAll(\'label.af_inputText_label-text\');\n            let targetLabel = null;\n            for (let label of labels) {\n                if (label.textContent.includes(labelText)) { targetLabel = label; break; }\n            }\n            if (!targetLabel) return;\n            const valueCell = targetLabel.closest(\'tr\').querySelector(\'td.xso\');\n            if (!valueCell) return;\n            const dateSpan = valueCell.querySelector(\'span[id*="::content"]\');\n            if (!dateSpan || !dateSpan.textContent.includes(\'/\')) return;\n            let timerSpan = valueCell.querySelector(\'.timer-countdown-detail\');\n            if (!timerSpan) {\n                timerSpan = document.createElement(\'span\');\n                timerSpan.className = \'timer-countdown-detail\';\n                timerSpan.style.cssText = \'margin-left:10px; display:inline-block; width:fit-content; padding:2px 8px; border-radius:4px; font-weight:bold; font-size:13px; vertical-align:middle;\';\n                valueCell.appendChild(timerSpan);\n            }\n            timerSpan.style.border = "none";\n            if (overrideText) {\n                timerSpan.innerText = overrideText;\n                timerSpan.style.color = "#004085";\n                timerSpan.style.backgroundColor = "#cce5ff";\n                return;\n            }\n            const dateStr = dateSpan.textContent.trim().replace(/\\s+/g, \' \');\n            if (!dateSpan.deadlineObj) {\n                const dateObj = parseDateString(dateStr);\n                if (!dateObj) return;\n                dateSpan.originalDateObj = dateObj;\n                dateSpan.deadlineObj = calculateDeadline(dateObj, SLA_HOURS);\n            }\n            const now = new Date();\n            if (labelText.includes(\'Ngày gửi KBNN\')) highlightTimeText(dateSpan, dateSpan.originalDateObj, now);\n            const timeLeftMs = getRemainingMs(now, dateSpan.deadlineObj);\n            if (timeLeftMs <= 0) {\n                const overdueMs = getOverdueMs(dateSpan.deadlineObj, now);\n                const ft = formatTimeLeft(overdueMs);\n                timerSpan.innerText = \'⏳ Quá hạn: \' + ft.hours + \'h \' + ft.minutes + \'m\';\n                timerSpan.style.color = "white";\n                timerSpan.style.backgroundColor = "#dc3545";\n            } else {\n                const ft = formatTimeLeft(timeLeftMs);\n                timerSpan.innerText = \'⏳ Còn lại: \' + ft.hours + \'h \' + ft.minutes + \'m\';\n                if (ft.hours < 2) {\n                    timerSpan.style.color = "#dc3545"; timerSpan.style.backgroundColor = "#f8d7da";\n                } else if (ft.hours < 6) {\n                    timerSpan.style.color = "#fd7e14"; timerSpan.style.backgroundColor = "#fff3cd";\n                } else {\n                    timerSpan.style.color = "#28a745"; timerSpan.style.backgroundColor = "#d4edda";\n                }\n            }\n        }\n\n        let isUpdating = false;\n        function run() {\n            if (isUpdating) return;\n            isUpdating = true;\n            observer.disconnect();\n            updateListScreen();\n            const isReceived = checkDocumentReceived();\n            if (isReceived) {\n                addTimerToDetailField(\'Ngày gửi KBNN:\', \'KBNN đang xử lý hồ sơ\');\n                addTimerToDetailField(\'Ngày KBNN tiếp nhận:\');\n            } else {\n                addTimerToDetailField(\'Ngày gửi KBNN:\');\n            }\n            setTimeout(() => {\n                fixADFOverlap();\n                observer.observe(document.body, { childList: true, subtree: true, characterData: true });\n                isUpdating = false;\n            }, 300);\n        }\n\n        setTimeout(run, 1500);\n        setInterval(run, 60000);\n\n        let debounceTimer = null;\n        const observer = new MutationObserver((mutations) => {\n            let hasChanges = false;\n            for (let i = 0; i < mutations.length; i++) {\n                if (mutations[i].target.className && typeof mutations[i].target.className === \'string\' &&\n                    mutations[i].target.className.includes(\'timer-countdown\')) continue;\n                if (mutations[i].addedNodes.length > 0 || mutations[i].type === \'characterData\') {\n                    hasChanges = true;\n                    break;\n                }\n            }\n            if (hasChanges) {\n                if (debounceTimer) clearTimeout(debounceTimer);\n                debounceTimer = setTimeout(run, 500);\n            }\n        });\n        observer.observe(document.body, { childList: true, subtree: true, characterData: true });\n\n        return \'injected\';\n    })();\n    '
        
        try:
            pass
        finally:
            return None
            except Exception:
                e = None
                
                try:
                    print(f'''[SLA] Khong tiem duoc canh bao SLA: {e}''')
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def start_sla_auto_loop():
        """
    LUỒNG NỀN SLA: mỗi 5 giây tự kiểm tra và tiêm lại cảnh báo SLA 24h nếu trang
    Chrome hiện tại chưa có (mỗi lần tải trang mới / tự gõ URL / refresh đều bị mất JS,
    luồng này bảo đảm vào trang danh sách hồ sơ là cảnh báo LUÔN hiện, không cần bấm gì).
    - Daemon thread: thoát cùng chương trình.
    - execute_script rất nhẹ khi đã tiêm (chỉ return 'already' nhờ cờ __kbnnSlaInjected).
    - Mọi exception (alert đang mở, session bận, iframe...) đều nuốt im lặng để không
      ảnh hưởng các luồng Nhận/In/Xử lý chính.
    """
        
        def _loop():
            
            try:
                if not SLA_TAM_DUNG.is_set():
                    inject_sla_canh_bao(driver)
            finally:
                pass
            except Exception:
                pass
            continue
            return None


        threading.Thread(_loop, True, 'SLA-Auto-Inject', **('target', 'daemon', 'name')).start()
        print('[SLA] Da khoi dong luong nen tu dong bat canh bao SLA (5s/lan)')

    
    def thong_bao_ket_qua_check_c202a(ket_qua):
        '''Hiện popup tổng kết Ktra Hồ Sơ trên trang danh sách; giữ đến khi bấm Đóng.'''
        script = '\n        const data = arguments[0] || {};\n        const old = document.getElementById(\'c2-check-summary\');\n        if (old) old.remove();\n\n        const esc = s => String(s == null ? \'\' : s)\n            .replace(/&/g, \'&amp;\').replace(/</g, \'&lt;\')\n            .replace(/>/g, \'&gt;\').replace(/"/g, \'&quot;\');\n        const dsLoi = Array.isArray(data.ds_hs_loi) ? data.ds_hs_loi : [];\n        const coLoi = dsLoi.length > 0;\n\n        const box = document.createElement(\'div\');\n        box.id = \'c2-check-summary\';\n        box.style.cssText = [\n            \'position:fixed\', \'left:50%\', \'top:12%\', \'transform:translateX(-50%)\',\n            \'width:560px\', \'max-width:calc(100vw - 30px)\', \'max-height:72vh\',\n            \'overflow:auto\', \'z-index:2147483647\', \'padding:0\', \'border-radius:10px\',\n            \'background:#fff\', \'font-family:Segoe UI,Arial,sans-serif\',\n            \'box-shadow:0 14px 40px rgba(0,0,0,.38)\',\n            \'border:2px solid \' + (coLoi ? \'#c62828\' : \'#2e7d32\')\n        ].join(\';\');\n\n        let chiTiet = \'\';\n        if (coLoi) {\n            chiTiet = dsLoi.map(hs => {\n                const errs = Array.isArray(hs.errors) ? hs.errors : [];\n                return \'<div style="margin:8px 0;padding:9px;background:#fff4f4;border-left:4px solid #d32f2f;border-radius:4px">\' +\n                    \'<b>Hồ sơ: \' + esc(hs.ma_hs) + \'</b>\' +\n                    errs.map(e => \'<div style="margin-top:4px">• \' + esc(e) + \'</div>\').join(\'\') +\n                    \'</div>\';\n            }).join(\'\');\n        } else {\n            chiTiet = \'<div style="margin:10px 0;padding:14px;background:#e8f5e9;color:#1b5e20;border-radius:6px;font-weight:600">\' +\n                \'Không phát hiện hồ sơ/chứng từ có lỗi.</div>\';\n        }\n\n        box.innerHTML =\n            \'<div style="padding:12px 16px;background:\' + (coLoi ? \'#c62828\' : \'#2e7d32\') + \';color:#fff;font-size:16px;font-weight:700">\' +\n                (coLoi ? \'⚠ KẾT QUẢ KIỂM TRA HỒ SƠ\' : \'✓ KIỂM TRA HỒ SƠ HOÀN TẤT\') +\n            \'</div>\' +\n            \'<div style="padding:14px 16px;color:#222;font-size:13px;line-height:1.5">\' +\n                \'<div><b>Đã kiểm tra từ hồ sơ:</b> \' + esc(data.tu_ho_so) + \' đến \' + esc(data.den_ho_so) + \'</div>\' +\n                \'<div><b>Hồ sơ có chứng từ:</b> \' + esc(data.tong_hs_co_chung_tu) +\n                \' &nbsp; | &nbsp; <b>Hồ sơ không có chứng từ/bỏ qua:</b> \' + esc(data.tong_hs_bo_qua) + \'</div>\' +\n                \'<div><b>Hồ sơ phát hiện lỗi:</b> <span style="color:\' + (coLoi ? \'#c62828\' : \'#2e7d32\') + \';font-weight:700">\' + dsLoi.length + \'</span></div>\' +\n                chiTiet +\n                \'<div style="text-align:center;margin-top:13px"><button id="c2-summary-close" style="padding:7px 24px;border:0;border-radius:5px;background:#3c5999;color:#fff;font-weight:600;cursor:pointer">Đóng</button></div>\' +\n            \'</div>\';\n        document.body.appendChild(box);\n        document.getElementById(\'c2-summary-close\').onclick = () => box.remove();\n    '
        driver.execute_script(script, ket_qua)

    
    def check_c202a():
        '''
    Hàm chính: duyệt danh sách hồ sơ, tìm chứng từ C2-02a/NS và gọi kiểm tra.
    '''
        
        try:
            inject_sla_canh_bao(driver)
        finally:
            pass
        except Exception:
            pass
        ket_qua_tong = None
        
        try:
            ket_qua_tong = _check_c202a_quytrinh()
        finally:
            SLA_TAM_DUNG.clear()
        if ket_qua_tong:
            
            try:
                driver.switch_to.default_content()
                thong_bao_ket_qua_check_c202a(ket_qua_tong)
            finally:
                pass
            except Exception:
                e = None
                
                try:
                    print(f'''Không hiện được thông báo tổng kết Ktra Hồ Sơ: {e}''')
                finally:
                    e = None
                    del e
                e = None
                del e
                return None





    
    def chuyen_vao_iframe_ban_in_c202a(driver, timeout = (25,)):
        '''Tìm đúng iframe con đang hiển thị và thực sự chứa bản in Jasper C2-02a.'''
        deadline = time.monotonic() + timeout
        
        def la_ban_in_c202a():
            
            try:
                pass
            finally:
                return None
                except Exception:
                    return False
                return None


        
        def tim_de_quy(depth = None):
pass  # DECOMPILE FAILED: tim_de_quy

        if time.monotonic() < deadline:
            
            try:
                driver.switch_to.default_content()
                if tim_de_quy():
                    pass
            finally:
                return True
            except Exception:
                pass
            continue
            driver.switch_to.default_content()
            return False


    
    def dong_iframe_ban_in_c202a(driver):
        '''Đóng popup từ iframe báo cáo hoặc một iframe cha, rồi luôn về top window.'''
        da_dong = False
        
        def click_nut_dong_de_quy(depth = None):
            
            try:
                if driver.execute_script("\n                const b = document.getElementById('ctb1') || document.getElementById('cb1');\n                if (!b) return false;\n                b.click();\n                return true;\n            "):
                    pass
            finally:
                return True
            except Exception:
                return False
            if depth >= 4:
                return False
            frames = driver.find_elements(By.TAG_NAME, 'iframe')
            except Exception:
                return False
            for frame in frames:
                da_switch = False
                
                try:
                    if not frame.is_displayed():
                        pass
                finally:
                    continue
                    driver.switch_to.frame(frame)
                    da_switch = True
                    if click_nut_dong_de_quy(depth + 1):
                        pass
                    return True
                except Exception:
                    pass
                if da_switch:
                    
                    try:
                        driver.switch_to.parent_frame()
                    finally:
                        continue
                        except Exception:
                            return False
                        continue
                        return False




        
        try:
            for _ in range(6):
                
                try:
                    da_dong = bool(driver.execute_script("\n                    const b = document.getElementById('ctb1') || document.getElementById('cb1');\n                    if (!b) return false;\n                    b.click();\n                    return true;\n                "))
                    if da_dong:
                        pass
                finally:
                    pass
                except Exception:
                    pass
                
                try:
                    driver.switch_to.parent_frame()
                finally:
                    continue
                    except Exception:
                        pass
                    except:
                        continue
                        continue
                        if not da_dong:
                            driver.switch_to.default_content()
                            da_dong = click_nut_dong_de_quy()
                        driver.switch_to.default_content()
                    except:
                        driver.switch_to.default_content()
                    if da_dong:
                        time.sleep(0.5)
                    return da_dong




    
    def _check_c202a_quytrinh():
pass  # DECOMPILE FAILED: _check_c202a_quytrinh

    
    def baono_dvc():
        print('Ký báo nợ DVC')
        time.sleep(2)
        WebDriverWait(driver, 50).until((lambda driver: driver.execute_script('return document.readyState') == 'complete'))
        table = driver.find_element(By.XPATH, '(//table[contains(@class, "x11e") and contains(@class, "x123")])[1]')
        sodong = int(table.get_attribute('_rowcount'))
        print('số dòng:', sodong)
        click_chon = 'document.querySelector("#pt1\\\\:r1\\\\:0\\\\:pc1\\\\:t2\\\\:sbc1\\\\:\\\\:content")'
        driver.execute_script(f'''{click_chon}.click();''')
        time.sleep(1)
        click_chon = 'document.querySelector("#pt1\\\\:r1\\\\:0\\\\:pc1\\\\:t2\\\\:sbc1\\\\:\\\\:content")'
        driver.execute_script(f'''{click_chon}.click();''')
        time.sleep(1)
        click_chon = 'document.querySelector("#pt1\\\\:r1\\\\:0\\\\:pc1\\\\:t2\\\\:sbc1\\\\:\\\\:content")'
        driver.execute_script(f'''{click_chon}.click();''')
        time.sleep(3)
        click_baono = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, 'pt1:r1:0:pc1:ctb3'))).click()
        WebDriverWait(driver, 60).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@title='Content']")))
        print('Đã lên iframe')
        time.sleep(3)
        actions = ActionChains(driver)
        actions.send_keys(Keys.TAB * 2).perform()
        time.sleep(0.5)
        actions.send_keys(Keys.TAB * 2 * int(sodong)).perform()
        time.sleep(1)
        actions.send_keys(Keys.ENTER).perform()
        print('Đã Phê duyệt')
        time.sleep(6)

    
    def tuyetroi():
        snowfall_script = "\n    var snowflakes = 100;\n    for (var i = 0; i < snowflakes; i++) {\n        var snowflake = document.createElement('div');\n        snowflake.style.position = 'fixed';\n        snowflake.style.top = Math.random() * window.innerHeight + 'px';\n        snowflake.style.left = Math.random() * window.innerWidth + 'px';\n        snowflake.style.fontSize = Math.random() * 20 + 10 + 'px'; // Kích thước ngẫu nhiên\n        snowflake.style.color = '#018fd3'; // Màu xanh nước biển, màu vàng nhạt đây #FF9800\n        snowflake.style.opacity = Math.random();\n        snowflake.style.zIndex = 100;\n        snowflake.innerHTML = '❄'; // Biểu tượng Unicode bông tuyết '❄' '🌸'\n        snowflake.style.animation = 'fall ' + (Math.random() * 3 + 2) + 's linear infinite'; // Thêm hiệu ứng rơi\n\n        document.body.appendChild(snowflake);\n    }\n\n    var style = document.createElement('style');\n    document.head.appendChild(style);\n    style.sheet.insertRule(`\n        @keyframes fall {\n            to {\n                transform: translateY(100vh);\n            }\n        }\n    `, style.sheet.cssRules.length);\n    "
        santa_script = "\n    var style = document.createElement('style');\n    style.type = 'text/css';\n    style.innerHTML = `\n        .santa {\n            position: fixed;\n            top: 50%;\n            left: -100px; /* Ẩn ông già Noel ra khỏi màn hình ở bên trái ban đầu */\n            width: 200px; /* Giả sử kích thước của hình ảnh */\n            height: auto;\n            z-index: 100; /* Đảm bảo rằng hình ảnh nằm trên cùng */\n            animation: moveSanta 25s linear infinite; /* Thời gian chạy có thể điều chỉnh */\n        }\n\n        @keyframes moveSanta {\n            0% {\n                transform: translateX(-100px);\n            }\n            100% {\n                transform: translateX(100vw); /* Di chuyển đến cuối màn hình bên phải */\n            }\n        }\n    `;\n    document.head.appendChild(style);\n\n    var santaImg = document.createElement('img');\n    santaImg.src = 'https://lh3.googleusercontent.com/pw/ABLVV85AiMJJ2mNiOIm58dYJLP0UMgZc-XvKcxXmSkMuy3p0X8PSMhl6I8bAhINUm06bv6nIG2zlFqYYO3RTVuMjZCGTaltA2O9n91_TutgD2tFDliD-LIBxqtE66Q6J9PrGQLF6RkgRuSQNXqUbVAXT3g=w200-h104-s-no-gm'; // Thay thế bằng đường dẫn hình ảnh của bạn\n    /* santaImg.src = 'https://tinhdaudathaolienvn.com/wp-content/uploads/2023/12/ong-gia-noel.png'; // Thay thế bằng đường dẫn hình ảnh của bạn */\n    santaImg.classList.add('santa');\n    document.body.appendChild(santaImg);\n    "
        driver.execute_script(santa_script)
        driver.execute_script(snowfall_script)

    
    def phaohoa():
        html_code = '\n    <!DOCTYPE html>\n    <html>\n    <head>\n        <meta charset="utf-8">\n        <title>DVC KBNN Chúc mừng năm mới</title>\n        <meta name="viewport" content="width=device-width, initial-scale=1, user-scalable=yes">\n        <meta name="mobile-web-app-capable" content="yes">\n        <meta name="apple-mobile-web-app-capable" content="yes">\n        <meta name="theme-color" content="#000000">\n        <link rel="shortcut icon" type="image/png" href="https://s3-us-west-2.amazonaws.com/s.cdpn.io/329180/firework-burst-icon-v2.png">\n        <link rel="icon" type="image/png" href="https://s3-us-west-2.amazonaws.com/s.cdpn.io/329180/firework-burst-icon-v2.png">\n        <link rel="apple-touch-icon-precomposed" href="https://s3-us-west-2.amazonaws.com/s.cdpn.io/329180/firework-burst-icon-v2.png">\n        <meta name="msapplication-TileColor" content="#000000">\n        <meta name="msapplication-TileImage" content="https://s3-us-west-2.amazonaws.com/s.cdpn.io/329180/firework-burst-icon-v2.png">\n        <link href="https://fonts.googleapis.com/css?family=Russo+One" rel="stylesheet">\n        \n        <!-- SEO -->\n        <meta http-equiv="content-language" content="vi" />\n        <link rel = "canonical" href = "https://devforum.info/phaohoa/" />\n        <link rel="alternate" href="https://devforum.info/phaohoa/" hreflang="vi-vn" />\n\n        <meta property="og:image" content="https://devforum.info/uploads/post/phaohoa.png" />\n        <meta property="og:title" content="DVC KBNN Chúc mừng năm mới" />\n        <meta property="og:type" content="article" />\n        <meta property="og:url" content="https://devforum.info/phaohoa/" />\n        <meta property="og:description" content="Code biểu diễn pháo hoa cực đẹp như thật bằng css và javascript - DevForum">\n\n        <link rel="stylesheet" href="https://devforum.info/DEMO/phaohoa/reset.min.css">\n        <link rel="stylesheet" href="https://devforum.info/DEMO/phaohoa/style.css">\n\n    </head>\n    <body>\n        <!-- SVG Spritesheet -->\n    <div style="height: 0; width: 0; position: absolute; visibility: hidden;">\n        <svg xmlns="http://www.w3.org/2000/svg">\n            <symbol id="icon-play" viewBox="0 0 24 24">\n                <path d="M8 5v14l11-7z"/>\n            </symbol>\n            <symbol id="icon-pause" viewBox="0 0 24 24">\n                <path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/>\n            </symbol>\n            <symbol id="icon-close" viewBox="0 0 24 24">\n                <path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/>\n            </symbol>\n            <symbol id="icon-settings" viewBox="0 0 24 24">\n                <path d="M19.43 12.98c.04-.32.07-.64.07-.98s-.03-.66-.07-.98l2.11-1.65c.19-.15.24-.42.12-.64l-2-3.46c-.12-.22-.39-.3-.61-.22l-2.49 1c-.52-.4-1.08-.73-1.69-.98l-.38-2.65C14.46 2.18 14.25 2 14 2h-4c-.25 0-.46.18-.49.42l-.38 2.65c-.61.25-1.17.59-1.69.98l-2.49-1c-.23-.09-.49 0-.61.22l-2 3.46c-.13.22-.07.49.12.64l2.11 1.65c-.04.32-.07.65-.07.98s.03.66.07.98l-2.11 1.65c-.19.15-.24.42-.12.64l2 3.46c.12.22.39.3.61.22l2.49-1c.52.4 1.08.73 1.69.98l.38 2.65c.03.24.24.42.49.42h4c.25 0 .46-.18.49-.42l.38-2.65c.61-.25 1.17-.59 1.69-.98l2.49 1c.23.09.49 0 .61-.22l2-3.46c.12-.22.07-.49-.12-.64l-2.11-1.65zM12 15.5c-1.93 0-3.5-1.57-3.5-3.5s1.57-3.5 3.5-3.5 3.5 1.57 3.5 3.5-1.57 3.5-3.5 3.5z"/>\n            </symbol>\n            <symbol id="icon-sound-on" viewBox="0 0 24 24">\n                <path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/>\n            </symbol>\n            <symbol id="icon-sound-off" viewBox="0 0 24 24">\n                <path d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3L3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4L9.91 6.09 12 8.18V4z"/>\n            </symbol>\n        </svg>\n    </div>\n\n    <!-- App -->\n    <div class="container">\n        <div class="loading-init">\n            <div class="loading-init__header"><h1>HAPPY NEW YEAR!</h1></div>\n            <h1><div class="loading-init__status">DVC KBNN Chúc mừng năm mới</div></h1>\n        </div>\n        <div class="stage-container remove">\n            <div class="canvas-container">\n                <canvas id="trails-canvas"></canvas>\n                <canvas id="main-canvas"></canvas>\n            </div>\n\n            <div class="controls">\n                <div class="btn pause-btn">\n                    <svg fill="white" width="24" height="24"><use href="#icon-pause" xlink:href="#icon-pause"></use></svg>\n                </div>\n                <div class="btn sound-btn">\n                    <svg fill="white" width="24" height="24"><use href="#icon-sound-off" xlink:href="#icon-sound-off"></use></svg>\n                </div>\n                <div class="btn settings-btn">\n                    <svg fill="white" width="24" height="24"><use href="#icon-settings" xlink:href="#icon-settings"></use></svg>\n                </div>\n\n            </div>\n            <div class="menu hide">\n                <div class="menu__inner-wrap">\n                    <div class="btn btn--bright close-menu-btn">\n                        <svg fill="white" width="24" height="24"><use href="#icon-close" xlink:href="#icon-close"></use></svg>\n                    </div>\n                    <div class="menu__header">Settings</div>\n                    <div class="menu__subheader"><h1>DVC KBNN Chúc mừng năm mới</h1></div>\n                    <form>\n                        <div class="form-option form-option--select">\n                            <label class="shell-type-label">Shell Type</label>\n                            <select class="shell-type"></select>\n                        </div>\n                        <div class="form-option form-option--select">\n                            <label class="shell-size-label">Shell Size</label>\n                            <select class="shell-size"></select>\n                        </div>\n                        <div class="form-option form-option--select">\n                            <label class="quality-ui-label">Quality</label>\n                            <select class="quality-ui"></select>\n                        </div>\n                        <div class="form-option form-option--select">\n                            <label class="sky-lighting-label">Sky Lighting</label>\n                            <select class="sky-lighting"></select>\n                        </div>\n                        <div class="form-option form-option--select">\n                            <label class="scaleFactor-label">Scale</label>\n                            <select class="scaleFactor"></select>\n                        </div>\n                        <div class="form-option form-option--checkbox">\n                            <label class="auto-launch-label">Auto Fire</label>\n                            <input class="auto-launch" type="checkbox" />\n                        </div>\n                        <div class="form-option form-option--checkbox form-option--finale-mode">\n                            <label class="finale-mode-label">Finale Mode</label>\n                            <input class="finale-mode" type="checkbox" />\n                        </div>\n                        <div class="form-option form-option--checkbox">\n                            <label class="hide-controls-label">Hide Controls</label>\n                            <input class="hide-controls" type="checkbox" />\n                        </div>\n                        <div class="form-option form-option--checkbox form-option--fullscreen">\n                            <label class="fullscreen-label">Fullscreen</label>\n                            <input class="fullscreen" type="checkbox" />\n                        </div>\n                        <div class="form-option form-option--checkbox">\n                            <label class="long-exposure-label">Open Shutter</label>\n                            <input class="long-exposure" type="checkbox" />\n                        </div>\n                    </form>\n                    \n                </div>\n            </div>\n        </div>\n        <div class="help-modal">\n            <div class="help-modal__overlay"></div>\n            <div class="help-modal__dialog">\n                <div class="help-modal__header"></div>\n                <div class="help-modal__body"></div>\n                <button type="button" class="help-modal__close-btn">Close</button>\n            </div>\n        </div>\n    </div>\n\n        <script src="https://devforum.info/DEMO/phaohoa/fscreen.1.0.1.js"></script>\n        <script src="https://devforum.info/DEMO/phaohoa/Stage.0.1.4.js"></script>\n        <script src="https://devforum.info/DEMO/phaohoa/MyMath.js"></script>\n        <script src="https://devforum.info/DEMO/phaohoa/script.js"></script>\n\n    </body>\n    </html>\n    '
        Happynewyear = '\n    // Tạo một div chứa chữ "Happy New Year" và thêm vào trang\n    var happyNewYearDiv = document.createElement(\'div\');\n    happyNewYearDiv.innerHTML = \'Happy New Year\';\n    happyNewYearDiv.style.position = \'fixed\';\n    happyNewYearDiv.style.top = \'50%\';\n    happyNewYearDiv.style.left = \'50%\';\n    happyNewYearDiv.style.transform = \'translate(-50%, -50%)\';\n    happyNewYearDiv.style.fontSize = \'1em\';\n    happyNewYearDiv.style.color = \'gold\';\n    happyNewYearDiv.style.transition = \'font-size 4s ease-in-out\';\n    document.body.appendChild(happyNewYearDiv);\n\n    // Tăng kích thước của chữ sau 500ms để bắt đầu hiệu ứng\n    setTimeout(function() {\n        happyNewYearDiv.style.fontSize = \'3em\';\n\n        // Hiển thị chữ "Happy New Year" trong 10 giây\n        setTimeout(function() {\n            happyNewYearDiv.style.fontSize = \'1em\';\n\n            // Biến mất chữ "Happy New Year" sau 500ms\n            setTimeout(function() {\n                happyNewYearDiv.style.display = \'none\';\n\n                // Tạo một div mới chứa chữ "Chúc mừng năm mới" và thêm vào trang\n                var chucMungDiv = document.createElement(\'div\');\n                chucMungDiv.innerHTML = \'Chúc mừng năm mới\';\n                chucMungDiv.style.position = \'fixed\';\n                chucMungDiv.style.top = \'50%\';\n                chucMungDiv.style.left = \'50%\';\n                chucMungDiv.style.transform = \'translate(-50%, -50%)\';\n                chucMungDiv.style.fontSize = \'1em\';\n                chucMungDiv.style.color = \'gold\';\n                chucMungDiv.style.transition = \'font-size 4s ease-in-out\';\n                document.body.appendChild(chucMungDiv);\n\n                // Tăng kích thước của chữ "Chúc mừng năm mới" sau 500ms để bắt đầu hiệu ứng\n                setTimeout(function() {\n                    chucMungDiv.style.fontSize = \'3em\';\n\n                    // Hiển thị chữ "Chúc mừng năm mới" trong 10 giây\n                    setTimeout(function() {\n                        chucMungDiv.style.fontSize = \'1em\';\n\n                        // Biến mất chữ "Chúc mừng năm mới" sau 500ms\n                        setTimeout(function() {\n                            chucMungDiv.style.display = \'none\';\n\n                            // Tạo một div mới chứa ảnh logo.png và thêm vào trang\n                            var logoDiv = document.createElement(\'div\');\n                            var logoImg = document.createElement(\'img\');\n                            logoImg.src = \'https://lh3.googleusercontent.com/pw/ABLVV844OZCycsgNH91b8w2X2A7NE8gABTStfS8Ty60mg9PuAH_sFFrr9-O-33wCcvS_Ep-TzH1mpQ2U0Akrl_CuUbhigoPRt5EvdMjE53C7obFtPws3FVOQzMGZBjnXYmHfou5v1T2ATgMgnGEyK0amcQ=w314-h309-s-no?authuser=0\'; // Thay đổi đường dẫn đến ảnh logo.png\n                            logoImg.style.width = \'5px\';  // Đặt kích thước ban đầu nhỏ\n                            logoImg.style.height = \'5px\';\n                            logoDiv.appendChild(logoImg);\n                            logoDiv.style.position = \'fixed\';\n                            logoDiv.style.top = \'50%\';\n                            logoDiv.style.left = \'50%\';\n                            logoDiv.style.transform = \'translate(-50%, -50%)\';\n                            logoDiv.style.opacity = \'0\'; // Ẩn logo ban đầu\n                            document.body.appendChild(logoDiv);\n\n                            // Tạo hiệu ứng thu nhỏ và hiển thị ảnh\n                            var width = 5;\n                            var height = 5;\n                            var interval = setInterval(function() {\n                                width += 5;  // Tăng kích thước theo ý muốn\n                                height += 5;\n                                logoImg.style.width = width + \'px\';\n                                logoImg.style.height = height + \'px\';\n                                logoDiv.style.opacity = \'1\';\n                                if (width >= 300) {\n                                    clearInterval(interval);\n                                }\n                            }, 50);\n                        }, 500);\n                    }, 10000);\n                }, 500);\n            }, 500);\n        }, 10000);\n    }, 500);\n    '
        driver.execute_script('document.write(arguments[0])', html_code)
        driver.execute_script(Happynewyear)

    
    def quaylixi():
        driver.execute_script('\n        var screenWidth = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;\n        var screenHeight = window.innerHeight || document.documentElement.clientHeight || document.body.clientHeight;\n        var alertWidth = 430;\n        var alertHeight = 460;\n        var leftPosition = (screenWidth - alertWidth) / 2;\n        var topPosition = (screenHeight - alertHeight) / 5;\n\n        var alert = document.createElement(\'div\');\n        alert.id = \'customAlert\';\n        alert.style.position = \'absolute\';\n        alert.style.left = leftPosition + \'px\';\n        alert.style.top = topPosition + \'px\';\n        alert.style.width = alertWidth + \'px\';\n        alert.style.height = alertHeight + \'px\';\n        alert.style.backgroundColor = \'#FAFAD2\';\n        alert.style.textAlign = \'center\';\n        alert.style.padding = \'16px\';\n        alert.style.fontSize = \'16px\';\n        alert.style.border = \'2px dashed red\';\n        alert.style.zIndex = \'10000\';\n        alert.style.overflowY = \'auto\';\n\n        alert.innerHTML = `\n            <span class="close-btn">×</span>\n            <div class="pointer"></div>\n            <div class="wheel-container">\n                <canvas id="wheelCanvas" width="350" height="350"></canvas>\n            </div>\n            <button class="spin-btn" id="spinBtn">Quay Lì Xì</button>\n            <div class="result" id="result" style="padding-top: 5px;">Chúc bạn may mắn!</div>\n        `;\n\n        document.body.appendChild(alert);\n                                  \n        // Thêm CSS cho nút "Quay Lì Xì"\n        var style = document.createElement(\'style\');\n        style.innerHTML = `\n            .spin-btn {\n                margin-top: 10px;\n                padding: 4px 40px;\n                background-color: #ffcc00;\n                color: #000;\n                border: none;\n                border-radius: 5px;\n                cursor: pointer;\n                font-size: 18px;\n            }\n            .spin-btn:hover {\n                background-color: #ff9900;\n            }\n            .close-btn {\n                position: absolute;\n                top: 5px;\n                right: 5px;\n                font-size: 24px;\n                cursor: pointer;\n                color: red;\n                z-index: 9999; /* Đảm bảo nút X luôn trên cùng */\n            }\n            .close-btn:hover {\n                color: #cc0000;\n            }\n        `;\n        document.head.appendChild(style);\n        // Gắn sự kiện click cho nút X SAU KHI alert đã tồn tại trong DOM\n        var closeBtn = alert.querySelector(\'.close-btn\');\n        closeBtn.style.cssText = \'position: absolute; top: 5px; right: 5px; font-size: 24px; cursor: pointer; color: red;\';\n        closeBtn.addEventListener(\'click\', function() {\n            alert.remove(); // Xóa hoàn toàn popup khỏi DOM\n        });\n                                            \n        const canvas = document.getElementById("wheelCanvas");\n        const ctx = canvas.getContext("2d");\n\n        const segments = [\n            "5K", "Chúc may mắn", "10K", "Chúc tài lộc", "20K", "Chúc sức khoẻ", "50K", "Chúc an khang",\n            "100K", "Chúc vui vẻ", "200K", "Chúc bình an", "500K", "Chúc như ý", "Ô mất lượt", "Chúc thành công"\n        ];\n\n        const colors = ["#f39c12", "#e74c3c", "#2ecc71", "#3498db", "#9b59b6", "#d35400", "#16a085", "#c0392b",\n                        "#ecf0f1", "#7f8c8d", "#f39c12", "#e74c3c", "#2ecc71", "#3498db", "#9b59b6", "#d35400"];\n\n        let spinCount = 0;\n        let currentAngle = 0;\n        let spinning = false;\n\n        function drawWheel() {\n            const centerX = canvas.width / 2;\n            const centerY = canvas.height / 2;\n            const radius = canvas.width / 2;\n            const sliceAngle = (2 * Math.PI) / segments.length;\n\n            for (let i = 0; i < segments.length; i++) {\n                ctx.beginPath();\n                ctx.moveTo(centerX, centerY);\n                ctx.arc(centerX, centerY, radius, i * sliceAngle, (i + 1) * sliceAngle);\n                ctx.closePath();\n                ctx.fillStyle = colors[i];\n                ctx.fill();\n                ctx.strokeStyle = "#fff";\n                ctx.stroke();\n\n                ctx.fillStyle = "#000";\n                ctx.font = "14px Arial";\n                ctx.textAlign = "center";\n                ctx.save();\n                ctx.translate(centerX, centerY);\n                ctx.rotate(i * sliceAngle + sliceAngle / 2);\n                ctx.fillText(segments[i], radius * 0.7, 10);\n                ctx.restore();\n            }\n        }\n\n        function spinWheel() {\n            if (spinning) return;\n            spinning = true;\n\n            let selectedIndex = Math.floor(Math.random() * segments.length);\n\n            const sliceAngle = (2 * Math.PI) / segments.length;\n            const finalAngle = (2 * Math.PI * 5) + (selectedIndex * sliceAngle) - (sliceAngle / 2);\n            currentAngle += finalAngle;\n\n            canvas.style.transition = "transform 4s ease-out";\n            canvas.style.transform = `rotate(${currentAngle}rad)`;\n\n            setTimeout(() => {\n                const angle = currentAngle % (2 * Math.PI); \n                const index = Math.floor((angle + sliceAngle / 2) / sliceAngle);\n                document.getElementById("result").textContent = `Kết quả: ${segments[index]}`;\n                spinning = false;\n            }, 4000);\n        }\n\n        // document.getElementById("spinBtn").addEventListener("click", spinWheel);\n        // Lắng nghe sự kiện click cho nút quay\n        document.getElementById("spinBtn").addEventListener("click", function(event) {\n            spinWheel();\n        });\n\n        drawWheel();\n                          \n\n    ')
        time.sleep(10)

    
    def ran_san_moi():
        driver.execute_script('\n        // Kiểm tra nếu popup đã tồn tại thì không chèn nữa\n        if (document.getElementById(\'snake-game-popup\')) {\n            document.getElementById(\'snake-game-popup\').classList.add(\'visible\');\n            return;\n        }\n\n        // Chèn HTML popup\n        var popup = document.createElement(\'div\');\n        popup.id = \'snake-game-popup\';\n        popup.className = \'visible\';\n        popup.innerHTML = `\n            <div class="popup-header">\n                <h3>Game Rắn Săn Mồi</h3>\n                <button id="close-popup-btn" title="Đóng">&times;</button>\n            </div>\n            <div class="score-container">\n                Điểm: <span id="score">0</span>\n            </div>\n            <div id="game-board"></div>\n            <div id="speed-options">\n                <strong>Tốc độ:</strong>\n                <label><input type="radio" name="speed" value="slow"> Chậm</label>\n                <label><input type="radio" name="speed" value="medium" checked> Vừa</label>\n                <label><input type="radio" name="speed" value="fast"> Nhanh</label>\n                <label><input type="radio" name="speed" value="veryfast"> Rất Nhanh</label>\n            </div>\n            <button id="startButton">Bắt đầu / Chơi lại</button>\n        `;\n        popup.style.cssText = `\n            width: 500px;\n            position: fixed;\n            top: 50%;\n            left: 50%;\n            transform: translate(-50%, -50%);\n            z-index: 10000;\n            background-color: #fff;\n            border: 1px solid #ccc;\n            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);\n            border-radius: 8px;\n            padding: 10px;\n            box-sizing: border-box;\n            display: flex;\n            flex-direction: column;\n            align-items: center;\n        `;\n        document.body.appendChild(popup);\n\n        // Thêm CSS tạm thời\n        var style = document.createElement(\'style\');\n        style.textContent = `\n            #game-board {\n                width: 400px;\n                height: 400px;\n                border: 3px solid #333;\n                position: relative;\n                background-color: #a3d3a7;\n                overflow: hidden;\n                margin-bottom: 10px;\n            }\n            .snake-segment {\n                width: 20px;\n                height: 20px;\n                background-color: #006400;\n                border: 1px solid #fff;\n                position: absolute;\n                box-sizing: border-box;\n            }\n            .food {\n                width: 20px;\n                height: 20px;\n                background-color: red;\n                border-radius: 50%;\n                border: 1px solid #fff;\n                position: absolute;\n                box-sizing: border-box;\n            }\n            .popup-header {\n                display: flex;\n                flex-direction: row;         /* Đảm bảo là hàng ngang */\n                justify-content: space-between;\n                align-items: center;\n                width: 100%;\n                margin-bottom: 10px;\n                flex-wrap: nowrap;           /* Ngăn các phần tử xuống dòng */\n            }\n            #close-popup-btn {\n                flex-shrink: 0;              /* Giữ nút X không bị co */\n            }\n\n        `;\n        document.head.appendChild(style);\n\n        // Gắn sự kiện đóng popup\n        document.getElementById(\'close-popup-btn\').onclick = function() {\n            popup.remove();\n        };\n\n        // --- GAME LOGIC ---\n        let boardSize = 20;\n        let tileSize = 20;\n        let snake = [{ x: 10, y: 10 }];\n        let dx = 0, dy = 0;\n        let food = null;\n        let score = 0;\n        let gameRunning = false;\n        let changingDirection = false;\n        let interval = null;\n        const speeds = { slow: 250, medium: 150, fast: 100, veryfast: 60 };\n\n        function drawSnake() {\n            const board = document.getElementById(\'game-board\');\n            board.querySelectorAll(\'.snake-segment\').forEach(e => e.remove());\n            snake.forEach((seg, index) => {\n                const div = document.createElement(\'div\');\n                div.className = \'snake-segment\';\n                div.style.left = seg.x * tileSize + \'px\';\n                div.style.top = seg.y * tileSize + \'px\';\n                if (index === 0) div.style.backgroundColor = \'#004d00\';\n                board.appendChild(div);\n            });\n        }\n\n        function drawFood() {\n            const board = document.getElementById(\'game-board\');\n            board.querySelectorAll(\'.food\').forEach(e => e.remove());\n            if (food) {\n                const div = document.createElement(\'div\');\n                div.className = \'food\';\n                div.style.left = food.x * tileSize + \'px\';\n                div.style.top = food.y * tileSize + \'px\';\n                board.appendChild(div);\n            }\n        }\n\n        function randomFood() {\n            let pos;\n            do {\n                pos = {\n                    x: Math.floor(Math.random() * boardSize),\n                    y: Math.floor(Math.random() * boardSize)\n                };\n            } while (snake.some(seg => seg.x === pos.x && seg.y === pos.y));\n            return pos;\n        }\n\n        function move() {\n            if (!gameRunning) return;\n            const head = { x: snake[0].x + dx, y: snake[0].y + dy };\n            if (\n                head.x < 0 || head.x >= boardSize || head.y < 0 || head.y >= boardSize ||\n                snake.some(seg => seg.x === head.x && seg.y === head.y)\n            ) {\n                clearInterval(interval);\n                gameRunning = false;\n                return;\n            }\n\n            snake.unshift(head);\n            if (food && head.x === food.x && head.y === food.y) {\n                score += 10;\n                document.getElementById(\'score\').textContent = score;\n                food = randomFood();\n            } else {\n                snake.pop();\n            }\n\n            drawSnake();\n            drawFood();\n        }\n\n        function startGame() {\n            snake = [{ x: 10, y: 10 }];\n            dx = 1; dy = 0;\n            food = randomFood();\n            score = 0;\n            changingDirection = false;\n            gameRunning = true;\n            document.getElementById(\'score\').textContent = score;\n            drawSnake();\n            drawFood();\n            clearInterval(interval);\n\n            const speedValue = document.querySelector(\'input[name="speed"]:checked\').value;\n            const speed = speeds[speedValue] || speeds.medium;\n            interval = setInterval(move, speed);\n        }\n\n        document.getElementById(\'startButton\').onclick = startGame;\n\n        document.addEventListener(\'keydown\', function(e) {\n            if (!gameRunning) return;\n            if (changingDirection) return;\n            changingDirection = true;\n\n            if ((e.key === \'ArrowUp\' || e.key === \'w\') && dy !== 1) {\n                dx = 0; dy = -1;\n            } else if ((e.key === \'ArrowDown\' || e.key === \'s\') && dy !== -1) {\n                dx = 0; dy = 1;\n            } else if ((e.key === \'ArrowLeft\' || e.key === \'a\') && dx !== 1) {\n                dx = -1; dy = 0;\n            } else if ((e.key === \'ArrowRight\' || e.key === \'d\') && dx !== -1) {\n                dx = 1; dy = 0;\n            }\n\n            setTimeout(() => changingDirection = false, 50);\n        });\n    ')
        time.sleep(10)

    
    def xep_hinh():
        driver.execute_script('\n        // Kiểm tra nếu popup đã tồn tại thì không chèn nữa\n        if (document.getElementById(\'tetris-game-popup\')) {\n            document.getElementById(\'tetris-game-popup\').classList.add(\'visible\');\n            return;\n        }\n\n        // Chèn HTML popup\n        var popup = document.createElement(\'div\');\n        popup.id = \'tetris-game-popup\';\n        popup.className = \'visible\';\n        popup.innerHTML = "<div class=\\"popup-header\\">" +\n            "<h1>Game Xếp Hình (Tetris)</h1>" +\n            "<button id=\\"close-tetris-popup-btn\\" title=\\"Đóng\\">&times;</button>" +\n            "</div>" +\n            "<div class=\\"game-container\\">" +\n                "<div class=\\"game-area\\">" +\n                    "<div id=\\"game-board\\"></div>" +\n                "</div>" +\n                "<div class=\\"info-area\\">" +\n                    "<div class=\\"score-container\\">" +\n                        "Điểm: <span id=\\"score\\">0</span> <br>" +\n                        "Lines: <span id=\\"lines\\">0</span>" +\n                    "</div>" +\n                    "<div id=\\"next-piece-area\\">" +\n                        "<strong>Tiếp theo:</strong>" +\n                        "<div id=\\"next-piece-preview\\"></div>" +\n                    "</div>" +\n                    "<div id=\\"speed-options\\">" +\n                        "<strong>Tốc độ:</strong>" +\n                        "<label><input type=\\"radio\\" name=\\"speed\\" value=\\"slow\\"> Chậm</label>" +\n                        "<label><input type=\\"radio\\" name=\\"speed\\" value=\\"medium\\" checked> Vừa</label>" +\n                        "<label><input type=\\"radio\\" name=\\"speed\\" value=\\"fast\\"> Nhanh</label>" +\n                        "<label><input type=\\"radio\\" name=\\"speed\\" value=\\"veryfast\\"> Rất Nhanh</label>" +\n                    "</div>" +\n                    "<button id=\\"startButton\\">Bắt đầu / Chơi lại</button>" +\n                "</div>" +\n            "</div>";\n        \n        popup.style.cssText = "width: 500px;" +\n            "position: fixed;" +\n            "top: 50%;" +\n            "left: 50%;" +\n            "transform: translate(-50%, -50%);" +\n            "z-index: 10000;" +\n            "background-color: #e0e0e0;" +\n            "border: 1px solid #ccc;" +\n            "box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);" +\n            "border-radius: 8px;" +\n            "padding: 15px;" +\n            "box-sizing: border-box;" +\n            "display: flex;" +\n            "flex-direction: column;" +\n            "align-items: center;";\n        document.body.appendChild(popup);\n\n        // Thêm CSS tạm thời\n        var style = document.createElement(\'style\');\n        style.textContent = "#tetris-game-popup .popup-header {" +\n            "display: flex;" +\n            "justify-content: space-between;" +\n            "align-items: center;" +\n            "width: 100%;" +\n            "margin-bottom: 10px;" +\n            "}" +\n            "#tetris-game-popup .popup-header h1 {" +\n            "margin: 0;" +\n            "font-size: 1.3em;" +\n            "color: #333;" +\n            "}" +\n            "#tetris-game-popup #close-tetris-popup-btn {" +\n            "background: none;" +\n            "border: none;" +\n            "font-size: 24px;" +\n            "cursor: pointer;" +\n            "padding: 0 5px;" +\n            "}" +\n            "#tetris-game-popup .game-container {" +\n            "display: flex;" +\n            "justify-content: center;" +\n            "width: 100%;" +\n            "}" +\n            "#tetris-game-popup .game-area {" +\n            "display: flex;" +\n            "flex-direction: column;" +\n            "align-items: center;" +\n            "margin: 10px;" +\n            "}" +\n            "#tetris-game-popup #game-board {" +\n            "width: 250px;" +\n            "height: 500px;" +\n            "border: 3px solid #333;" +\n            "background-color: #222;" +\n            "position: relative;" +\n            "overflow: hidden;" +\n            "margin-bottom: 15px;" +\n            "box-sizing: content-content;" +\n            "}" +\n            "#tetris-game-popup .block {" +\n            "width: 25px;" +\n            "height: 25px;" +\n            "position: absolute;" +\n            "box-sizing: border-box;" +\n            "border: 1px solid rgba(255, 255, 255, 0.1);" +\n            "}" +\n            "#tetris-game-popup .block-I { background-color: cyan; }" +\n            "#tetris-game-popup .block-O { background-color: yellow; }" +\n            "#tetris-game-popup .block-T { background-color: purple; }" +\n            "#tetris-game-popup .block-S { background-color: lime; }" +\n            "#tetris-game-popup .block-Z { background-color: red; }" +\n            "#tetris-game-popup .block-J { background-color: blue; }" +\n            "#tetris-game-popup .block-L { background-color: orange; }" +\n            "#tetris-game-popup .info-area {" +\n            "display: flex;" +\n            "flex-direction: column;" +\n            "align-items: center;" +\n            "margin: 10px;" +\n            "width: 180px;" +\n            "background-color: #f8f8f8;" +\n            "padding: 15px;" +\n            "border-radius: 5px;" +\n            "box-shadow: 0 2px 4px rgba(0,0,0,0.1);" +\n            "}" +\n            "#tetris-game-popup .info-area .score-container {" +\n            "font-size: 1.1em;" +\n            "margin-bottom: 15px;" +\n            "color: #555;" +\n            "text-align: center;" +\n            "width: 100%;" +\n            "}" +\n            "#tetris-game-popup .info-area .score-container span {" +\n            "font-weight: bold;" +\n            "}" +\n            "#tetris-game-popup .info-area #next-piece-area {" +\n            "margin-bottom: 15px;" +\n            "text-align: center;" +\n            "width: 100%;" +\n            "}" +\n            "#tetris-game-popup .info-area #next-piece-area strong {" +\n            "display: block;" +\n            "margin-bottom: 5px;" +\n            "font-size: 0.9em;" +\n            "color: #444;" +\n            "}" +\n            "#tetris-game-popup .info-area #next-piece-preview {" +\n            "width: 100px;" +\n            "height: 100px;" +\n            "border: 1px solid #ccc;" +\n            "background-color: #fff;" +\n            "position: relative;" +\n            "margin: 0 auto;" +\n            "}" +\n            "#tetris-game-popup .info-area #speed-options {" +\n            "margin-bottom: 15px;" +\n            "font-size: 0.9em;" +\n            "color: #444;" +\n            "text-align: center;" +\n            "width: 100%;" +\n            "flex-shrink: 0;" +\n            "}" +\n            "#tetris-game-popup .info-area #speed-options label {" +\n            "margin: 0 8px;" +\n            "cursor: pointer;" +\n            "display: block;" +\n            "margin-bottom: 5px;" +\n            "}" +\n            "#tetris-game-popup .info-area #speed-options input[type=\\"radio\\"] {" +\n            "margin-right: 5px;" +\n            "cursor: pointer;" +\n            "}" +\n            "#tetris-game-popup .info-area #startButton {" +\n            "padding: 8px 16px;" +\n            "font-size: 0.9em;" +\n            "cursor: pointer;" +\n            "background-color: #4CAF50;" +\n            "color: white;" +\n            "border: none;" +\n            "border-radius: 5px;" +\n            "transition: background-color 0.3s ease;" +\n            "width: 100%;" +\n            "flex-shrink: 0;" +\n            "}" +\n            "#tetris-game-popup .info-area #startButton:hover {" +\n            "background-color: #45a049;" +\n            "}" +\n            "#tetris-game-popup .falling-piece {" +\n            "/* Có thể thêm style nếu muốn */" +\n            "}";\n        document.head.appendChild(style);\n\n        // Gắn sự kiện đóng popup\n        document.getElementById(\'close-tetris-popup-btn\').onclick = function() {\n            popup.remove();\n        };\n\n        // --- Game Logic ---\n        (function() {\n            // --- Elements & Constants & Map ---\n            var gameBoardElement = document.getElementById(\'game-board\');\n            var scoreElement = document.getElementById(\'score\');\n            var linesElement = document.getElementById(\'lines\');\n            var startButton = document.getElementById(\'startButton\');\n            var speedRadios = document.querySelectorAll(\'input[name="speed"]\');\n            var nextPiecePreviewElement = document.getElementById(\'next-piece-preview\');\n            var BOARD_WIDTH = 10;\n            var BOARD_HEIGHT = 20;\n            var BLOCK_SIZE = 25;\n            var EMPTY_COLOR_INDEX = 0;\n            var speeds = { slow: 800, medium: 500, fast: 300, veryfast: 150 };\n            var TETROMINOES = {\n                \'I\': { \n                    shape: [\n                        [[0,0,0,0],[1,1,1,1],[0,0,0,0],[0,0,0,0]],\n                        [[0,1,0,0],[0,1,0,0],[0,1,0,0],[0,1,0,0]],\n                        [[0,0,0,0],[0,0,0,0],[1,1,1,1],[0,0,0,0]],\n                        [[0,0,1,0],[0,0,1,0],[0,0,1,0],[0,0,1,0]]\n                    ],\n                    colorIndex: 1,\n                    cssClass: \'block-I\'\n                },\n                \'O\': {\n                    shape: [[[1,1],[1,1]]],\n                    colorIndex: 2,\n                    cssClass: \'block-O\'\n                },\n                \'T\': {\n                    shape: [\n                        [[0,1,0],[1,1,1],[0,0,0]],\n                        [[0,1,0],[0,1,1],[0,1,0]],\n                        [[0,0,0],[1,1,1],[0,1,0]],\n                        [[0,1,0],[1,1,0],[0,1,0]]\n                    ],\n                    colorIndex: 3,\n                    cssClass: \'block-T\'\n                },\n                \'S\': {\n                    shape: [\n                        [[0,1,1],[1,1,0],[0,0,0]],\n                        [[0,1,0],[0,1,1],[0,0,1]]\n                    ],\n                    colorIndex: 4,\n                    cssClass: \'block-S\'\n                },\n                \'Z\': {\n                    shape: [\n                        [[1,1,0],[0,1,1],[0,0,0]],\n                        [[0,0,1],[0,1,1],[0,1,0]]\n                    ],\n                    colorIndex: 5,\n                    cssClass: \'block-Z\'\n                },\n                \'J\': {\n                    shape: [\n                        [[1,0,0],[1,1,1],[0,0,0]],\n                        [[0,1,1],[0,1,0],[0,1,0]],\n                        [[0,0,0],[1,1,1],[0,0,1]],\n                        [[0,1,0],[0,1,0],[1,1,0]]\n                    ],\n                    colorIndex: 6,\n                    cssClass: \'block-J\'\n                },\n                \'L\': {\n                    shape: [\n                        [[0,0,1],[1,1,1],[0,0,0]],\n                        [[0,1,0],[0,1,0],[0,1,1]],\n                        [[0,0,0],[1,1,1],[1,0,0]],\n                        [[1,1,0],[0,1,0],[0,1,0]]\n                    ],\n                    colorIndex: 7,\n                    cssClass: \'block-L\'\n                }\n            };\n            var PIECE_TYPES = Object.keys(TETROMINOES);\n            var colorIndexToClassMap = {};\n            for (var type in TETROMINOES) {\n                colorIndexToClassMap[TETROMINOES[type].colorIndex] = TETROMINOES[type].cssClass;\n            }\n\n            // --- State Variables ---\n            var board = createEmptyBoard();\n            var currentPiece = null;\n            var nextPiece = null;\n            var score = 0;\n            var lines = 0;\n            var gameSpeed = speeds.medium;\n            var gameInterval = null;\n            var gameRunning = false;\n            var isGameOver = false;\n            var lockCounter = 0;\n\n            // --- Initialization and Drawing ---\n            function createEmptyBoard() {\n                return Array.from({ length: BOARD_HEIGHT }, () => Array(BOARD_WIDTH).fill(EMPTY_COLOR_INDEX));\n            }\n\n            function drawBoard() {\n                gameBoardElement.innerHTML = \'\';\n                for (var y = 0; y < BOARD_HEIGHT; y++) {\n                    for (var x = 0; x < BOARD_WIDTH; x++) {\n                        var colorIndex = board[y][x];\n                        if (colorIndex !== EMPTY_COLOR_INDEX) {\n                            var blockElement = document.createElement(\'div\');\n                            blockElement.classList.add(\'block\');\n                            var cssClass = colorIndexToClassMap[colorIndex];\n                            if (cssClass) {\n                                blockElement.classList.add(cssClass);\n                                blockElement.style.left = (x * BLOCK_SIZE) + \'px\';\n                                blockElement.style.top = (y * BLOCK_SIZE) + \'px\';\n                                gameBoardElement.appendChild(blockElement);\n                            } else {\n                                console.warn(\'drawBoard: No cssClass for index \' + colorIndex + \' at (\' + x + \', \' + y + \')\');\n                            }\n                        }\n                    }\n                }\n            }\n\n            function drawPiece(piece, targetElement) {\n                if (!piece || !targetElement) return;\n\n                // Xóa các khối đang rơi cũ nếu vẽ trên bảng game\n                if (targetElement.id === \'game-board\') {\n                    targetElement.querySelectorAll(\'.falling-piece\').forEach(function(b) { b.remove(); });\n                } else if (targetElement.id === \'next-piece-preview\') {\n                    // Xóa toàn bộ preview cũ trước khi vẽ mới\n                    targetElement.innerHTML = \'\';\n                }\n\n                var shape = piece.shape[piece.rotation % piece.shape.length];\n                var cssClass = piece.cssClass;\n                var size = shape.length;\n\n                for (var y = 0; y < size; y++) {\n                    for (var x = 0; x < size; x++) {\n                        if (shape[y][x]) {\n                            var blockElement = document.createElement(\'div\');\n                            blockElement.classList.add(\'block\', cssClass); // Class cơ bản và class màu\n\n                            var drawX, drawY;\n                            if (targetElement.id === \'game-board\') {\n                                // Thêm class \'falling-piece\' khi vẽ khối đang rơi\n                                blockElement.classList.add(\'falling-piece\');\n                                drawX = (piece.x + x) * BLOCK_SIZE;\n                                drawY = (piece.y + y) * BLOCK_SIZE;\n                                // Chỉ vẽ các phần nhìn thấy được trên bảng\n                                if (piece.y + y >= 0) {\n                                    blockElement.style.left = drawX + \'px\';\n                                    blockElement.style.top = drawY + \'px\';\n                                    targetElement.appendChild(blockElement);\n                                }\n                            } else if (targetElement.id === \'next-piece-preview\') {\n                                // Không thêm class \'falling-piece\' cho preview\n                                var offsetX = Math.floor((4 - size) / 2);\n                                var offsetY = Math.floor((4 - size) / 2);\n                                drawX = (offsetX + x) * BLOCK_SIZE;\n                                drawY = (offsetY + y) * BLOCK_SIZE;\n                                blockElement.style.left = drawX + \'px\';\n                                blockElement.style.top = drawY + \'px\';\n                                targetElement.appendChild(blockElement);\n                            }\n                        }\n                    }\n                }\n            }\n\n            function redrawGame() {\n                if (isGameOver) return;\n                drawBoard(); // Vẽ nền trước (khối đã khóa)\n                if (currentPiece) {\n                    drawPiece(currentPiece, gameBoardElement); // Vẽ khối đang rơi sau\n                }\n                // Vẽ preview\n                if (nextPiece) {\n                    drawPiece(nextPiece, nextPiecePreviewElement);\n                } else {\n                    nextPiecePreviewElement.innerHTML = \'\'; // Đảm bảo preview trống nếu không có nextPiece\n                }\n            }\n\n            // --- Piece Logic ---\n            function getRandomPieceType() {\n                var i = Math.floor(Math.random() * PIECE_TYPES.length);\n                return PIECE_TYPES[i];\n            }\n\n            function createPiece(type) {\n                var d = TETROMINOES[type];\n                var w = d.shape[0].length;\n                var x = Math.floor((BOARD_WIDTH - w) / 2);\n                return {\n                    type: type,\n                    shape: d.shape,\n                    cssClass: d.cssClass,\n                    colorIndex: d.colorIndex,\n                    rotation: 0,\n                    x: x,\n                    y: 0\n                };\n            }\n\n            function isValidMove(piece, testX, testY, testRotation) {\n                var shape = piece.shape[testRotation % piece.shape.length];\n                var size = shape.length;\n                for (var y = 0; y < size; y++) {\n                    for (var x = 0; x < size; x++) {\n                        if (shape[y][x]) {\n                            var bX = testX + x;\n                            var bY = testY + y;\n                            if (bX < 0 || bX >= BOARD_WIDTH || bY >= BOARD_HEIGHT) return false;\n                            if (bY >= 0 && board[bY][bX] !== EMPTY_COLOR_INDEX) return false;\n                        }\n                    }\n                }\n                return true;\n            }\n\n            // --- Movement and Rotation ---\n            function movePiece(dx, dy) {\n                if (!currentPiece || !gameRunning || isGameOver) return false;\n                var nX = currentPiece.x + dx;\n                var nY = currentPiece.y + dy;\n                if (isValidMove(currentPiece, nX, nY, currentPiece.rotation)) {\n                    currentPiece.x = nX;\n                    currentPiece.y = nY;\n                    return true;\n                }\n                return false;\n            }\n\n            function rotatePiece() {\n                if (!currentPiece || !gameRunning || isGameOver) return false;\n                var nR = (currentPiece.rotation + 1);\n                if (isValidMove(currentPiece, currentPiece.x, currentPiece.y, nR)) {\n                    currentPiece.rotation = nR % currentPiece.shape.length;\n                    return true;\n                }\n                return false;\n            }\n\n            function hardDrop() {\n                if (!currentPiece || !gameRunning || isGameOver) return;\n                var tY = currentPiece.y;\n                while (isValidMove(currentPiece, currentPiece.x, tY + 1, currentPiece.rotation)) {\n                    tY++;\n                }\n                currentPiece.y = tY;\n                handleLockSequence();\n            }\n\n            // --- Locking, Line Clearing, Spawning ---\n            function lockPieceToBoard() {\n                if (!currentPiece) return false;\n                lockCounter++;\n                var shape = currentPiece.shape[currentPiece.rotation % currentPiece.shape.length];\n                var size = shape.length;\n                var locked = false;\n                for (var y = 0; y < size; y++) {\n                    for (var x = 0; x < size; x++) {\n                        if (shape[y][x]) {\n                            var bX = currentPiece.x + x;\n                            var bY = currentPiece.y + y;\n                            if (bY >= 0 && bY < BOARD_HEIGHT && bX >= 0 && bX < BOARD_WIDTH) {\n                                board[bY][bX] = currentPiece.colorIndex;\n                                locked = true;\n                            }\n                        }\n                    }\n                }\n                currentPiece = null;\n                return locked;\n            }\n\n            function clearLines() {\n                var linesCleared = 0;\n                for (var y = BOARD_HEIGHT - 1; y >= 0; y--) {\n                    if (board[y].every(function(cell) { return cell !== EMPTY_COLOR_INDEX; })) {\n                        linesCleared++;\n                        for (var k = y; k > 0; k--) {\n                            board[k] = [...board[k - 1]];\n                        }\n                        board[0] = Array(BOARD_WIDTH).fill(EMPTY_COLOR_INDEX);\n                        y++;\n                    }\n                }\n                return linesCleared;\n            }\n\n            function spawnNewPiece() {\n                currentPiece = nextPiece || createPiece(getRandomPieceType());\n                nextPiece = createPiece(getRandomPieceType());\n                if (!isValidMove(currentPiece, currentPiece.x, currentPiece.y, currentPiece.rotation)) {\n                    handleGameOver();\n                    return false;\n                }\n                return true;\n            }\n\n            function handleLockSequence() {\n                try {\n                    if (!currentPiece) return;\n                    if (!lockPieceToBoard()) {\n                        console.error("LockPieceToBoard failed.");\n                        return;\n                    }\n                    var linesClearedCount = clearLines();\n                    if (linesClearedCount > 0) updateScore(linesClearedCount);\n                    var spawned = spawnNewPiece();\n                    if (spawned) redrawGame();\n                } catch (error) {\n                    console.error("Lỗi trong handleLockSequence:", error);\n                    handleGameOver();\n                }\n            }\n\n            // --- Scoring and Game Over ---\n            function updateScore(clearedCount) {\n                lines += clearedCount;\n                var points = 0;\n                if (clearedCount === 1) points = 40;\n                else if (clearedCount === 2) points = 100;\n                else if (clearedCount === 3) points = 300;\n                else if (clearedCount >= 4) points = 1200;\n                score += points;\n                scoreElement.textContent = score;\n                linesElement.textContent = lines;\n            }\n\n            function handleGameOver() {\n                isGameOver = true;\n                gameRunning = false;\n                if (gameInterval) clearInterval(gameInterval);\n                gameInterval = null;\n                console.error("--- GAME OVER ---");\n                setTimeout(function() {\n                    alert("Game Over!\\nĐiểm: " + score + "\\nSố dòng: " + lines);\n                    enableControls(true);\n                    speedRadios.forEach(function(radio) { radio.disabled = false; });\n                }, 50);\n            }\n\n            // --- Game Loop ---\n            function gameLoop() {\n                try {\n                    if (!gameRunning || isGameOver) return;\n                    var movedDown = movePiece(0, 1);\n                    if (!movedDown) {\n                        handleLockSequence();\n                    } else {\n                        redrawGame();\n                    }\n                } catch (error) {\n                    console.error("Lỗi trong gameLoop:", error);\n                    handleGameOver();\n                    if(gameInterval) clearInterval(gameInterval);\n                }\n            }\n\n            // --- Game Controls ---\n            function handleKeyPress(event) {\n                if (isGameOver || !gameRunning) return;\n                var actionTaken = false;\n                var needsRedraw = false;\n                switch (event.key) {\n                    case \'ArrowLeft\':\n                    case \'a\':\n                        actionTaken = movePiece(-1, 0);\n                        needsRedraw = actionTaken;\n                        break;\n                    case \'ArrowRight\':\n                    case \'d\':\n                        actionTaken = movePiece(1, 0);\n                        needsRedraw = actionTaken;\n                        break;\n                    case \'ArrowDown\':\n                    case \'s\':\n                        actionTaken = movePiece(0, 1);\n                        if(!actionTaken){\n                            handleLockSequence();\n                            needsRedraw = false;\n                        } else {\n                            needsRedraw = true;\n                        }\n                        break;\n                    case \'ArrowUp\':\n                    case \'w\':\n                        actionTaken = rotatePiece();\n                        needsRedraw = actionTaken;\n                        break;\n                    case \' \':\n                        hardDrop();\n                        needsRedraw = false;\n                        break;\n                }\n                if (needsRedraw) {\n                    redrawGame();\n                }\n                if ([\'ArrowLeft\', \'ArrowRight\', \'ArrowDown\', \'ArrowUp\', \' \'].includes(event.key)) event.preventDefault();\n            }\n\n            // --- State and Game Management ---\n            function enableControls(enable) {\n                speedRadios.forEach(function(radio) { radio.disabled = !enable; });\n                startButton.disabled = !enable;\n            }\n\n            function resetGame() {\n                board = createEmptyBoard();\n                score = 0;\n                lines = 0;\n                scoreElement.textContent = score;\n                linesElement.textContent = lines;\n                isGameOver = false;\n                gameRunning = false;\n                if (gameInterval) clearInterval(gameInterval);\n                gameInterval = null;\n                currentPiece = null;\n                lockCounter = 0;\n                nextPiece = createPiece(getRandomPieceType());\n                enableControls(true);\n                redrawGame();\n            }\n\n            function startGameLogic() {\n                resetGame();\n                var selectedSpeedValue = document.querySelector(\'input[name="speed"]:checked\').value;\n                gameSpeed = speeds[selectedSpeedValue] || speeds.medium;\n                enableControls(false);\n                speedRadios.forEach(function(radio) { radio.disabled = true; });\n                currentPiece = nextPiece;\n                nextPiece = createPiece(getRandomPieceType());\n                if (!isValidMove(currentPiece, currentPiece.x, currentPiece.y, currentPiece.rotation)) {\n                    handleGameOver();\n                } else {\n                    isGameOver = false;\n                    gameRunning = true;\n                    redrawGame();\n                    gameInterval = setInterval(gameLoop, gameSpeed);\n                }\n            }\n\n            // --- Attach Events ---\n            document.addEventListener(\'keydown\', handleKeyPress);\n            startButton.addEventListener(\'click\', startGameLogic);\n\n            // Initialize Game\n            resetGame();\n        })();\n    ')
        time.sleep(10)

    
    def caro():
        driver.execute_script('\n        // Kiểm tra nếu popup đã tồn tại thì không chèn nữa\n        if (document.getElementById(\'caro-game-popup\')) {\n            document.getElementById(\'caro-game-popup\').classList.add(\'visible\');\n            return;\n        }\n\n        // Chèn HTML popup\n        var popup = document.createElement(\'div\');\n        popup.id = \'caro-game-popup\';\n        popup.className = \'visible\';\n        popup.innerHTML = "<div class=\\"popup-header\\">" +\n            "<h1>Cờ Caro 15x15</h1>" +\n            "<button id=\\"close-caro-popup-btn\\" title=\\"Đóng\\">×</button>" +\n            "</div>" +\n            "<div class=\\"game-container\\">" +\n                "<div class=\\"controls\\">" +\n                    "<label for=\\"level\\">Chọn cấp độ AI:</label>" +\n                    "<select id=\\"level\\">" +\n                        "<option value=\\"easy\\">Dễ</option>" +\n                        "<option value=\\"medium\\">Vừa</option>" +\n                        "<option value=\\"hard\\">Khó</option>" +\n                        "<option value=\\"expert\\">Rất khó</option>" +\n                    "</select>" +\n                    "<button id=\\"restart\\">Chơi lại</button>" +\n                "</div>" +\n                "<div id=\\"game\\"></div>" +\n                "<p id=\\"status\\"></p>" +\n            "</div>";\n\n        popup.style.cssText = "width: 500px;" +\n            "position: fixed;" +\n            "top: 50%;" +\n            "left: 50%;" +\n            "transform: translate(-50%, -50%);" +\n            "z-index: 10000;" +\n            "background-color: #f5f5f5;" +\n            "border: 1px solid #ccc;" +\n            "box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);" +\n            "border-radius: 8px;" +\n            "padding: 15px;" +\n            "box-sizing: border-box;" +\n            "display: flex;" +\n            "flex-direction: column;" +\n            "align-items: center;";\n\n        document.body.appendChild(popup);\n\n        // Thêm CSS tạm thời\n        var style = document.createElement(\'style\');\n        style.textContent = "#caro-game-popup .popup-header {" +\n            "display: flex;" +\n            "justify-content: space-between;" +\n            "align-items: center;" +\n            "width: 100%;" +\n            "margin-bottom: 10px;" +\n            "}" +\n            "#caro-game-popup .popup-header h1 {" +\n            "margin: 0;" +\n            "font-size: 1.3em;" +\n            "color: #333;" +\n            "}" +\n            "#caro-game-popup #close-caro-popup-btn {" +\n            "background: none;" +\n            "border: none;" +\n            "font-size: 24px;" +\n            "cursor: pointer;" +\n            "padding: 0 5px;" +\n            "}" +\n            "#caro-game-popup .game-container {" +\n            "display: flex;" +\n            "flex-direction: column;" +\n            "align-items: center;" +\n            "width: 100%;" +\n            "}" +\n            "#caro-game-popup .controls {" +\n            "display: flex;" +\n            "align-items: center;" +\n            "margin-bottom: 10px;" +\n            "}" +\n            "#caro-game-popup .controls label {" +\n            "font-size: 17px;" +  // Tăng cỡ chữ "Chọn cấp độ AI"\n            "color: #008000;" +  // Màu xanh cho label\n            "margin-right: 10px;" +  // Giãn cách bên phải\n            "}" +\n            "#caro-game-popup .controls select {" +\n            "margin-right: 10px;" +  // Giãn cách giữa select và button\n            "padding: 5px;" +\n            "font-size: 14px;" +\n            "}" +\n            "#caro-game-popup .controls button {" +\n            "padding: 5px 10px;" +\n            "font-size: 14px;" +\n            "cursor: pointer;" +\n            "background-color: #4CAF50;" +\n            "color: white;" +\n            "border: none;" +\n            "border-radius: 5px;" +\n            "}" +\n            "#caro-game-popup #game {" +\n            "display: block;" +  // Thay từ inline-block để căn giữa dễ hơn\n            "margin: 6px auto;" +\n            "width: 400px;" +\n            "height: 400px;" +\n            "}" +\n            "#caro-game-popup .row {" +\n            "display: flex;" +\n            "margin-right: -15px;" +\n            "margin-left: 4px;" +\n            "}" +\n            "#caro-game-popup .cell {" +\n            "width: 26px;" +\n            "height: 26px;" +\n            "border: 1px solid #888;" +\n            "font-size: 18px;" +\n            "line-height: 26px;" +\n            "cursor: pointer;" +\n            "background: #fff;" +\n            "user-select: none;" +\n            "text-align: center;" +\n            "transition: background 0.2s;" +\n            "box-sizing: border-box;" +\n            "}" +\n            "#caro-game-popup .cell:hover {" +\n            "background: #e0e0e0;" +\n            "}" +\n            "#caro-game-popup #status {" +\n            "margin-top: 1px;" +\n            "margin-bottom: 1px;" +\n            "font-size: 17px;" +\n            "color: #008000;" +\n            "}";\n\n        document.head.appendChild(style);\n\n        // Gắn sự kiện đóng popup\n        document.getElementById(\'close-caro-popup-btn\').onclick = function() {\n            popup.remove();\n        };\n\n        // --- Game Logic ---\n        (function() {\n            var SIZE = 15;\n            var WIN = 5;\n            var board = [];\n            var player = \'X\';\n            var ai = \'O\';\n            var gameOver = false;\n\n            var levelSelect = document.getElementById(\'level\');\n            var gameDiv = document.getElementById(\'game\');\n            var statusP = document.getElementById(\'status\');\n            var restartBtn = document.getElementById(\'restart\');\n\n            function initBoard() {\n                board = Array.from({length: SIZE}, function() { return Array(SIZE).fill(\'\'); });\n                gameOver = false;\n                render();\n                statusP.textContent = "Đến lượt bạn (X)";\n            }\n\n            function render() {\n                gameDiv.innerHTML = \'\';\n                for (var i = 0; i < SIZE; i++) {\n                    var rowDiv = document.createElement(\'div\');\n                    rowDiv.classList.add(\'row\');\n                    for (var j = 0; j < SIZE; j++) {\n                        var cellDiv = document.createElement(\'div\');\n                        cellDiv.classList.add(\'cell\');\n                        cellDiv.dataset.row = i;\n                        cellDiv.dataset.col = j;\n                        cellDiv.textContent = board[i][j];\n                        cellDiv.onclick = handleCellClick;\n                        rowDiv.appendChild(cellDiv);\n                    }\n                    gameDiv.appendChild(rowDiv);\n                }\n            }\n\n            function handleCellClick(e) {\n                if (gameOver) return;\n                var row = +e.target.dataset.row;\n                var col = +e.target.dataset.col;\n                if (board[row][col] !== \'\') return;\n                board[row][col] = player;\n                render();\n                if (checkWin(row, col, player)) {\n                    statusP.textContent = "Bạn thắng!";\n                    gameOver = true;\n                    return;\n                }\n                if (isFull()) {\n                    statusP.textContent = "Hòa!";\n                    gameOver = true;\n                    return;\n                }\n                statusP.textContent = "Đến lượt máy (O)...";\n                setTimeout(aiMove, 200);\n            }\n\n            function isFull() {\n                return board.flat().every(function(cell) { return cell !== \'\'; });\n            }\n\n            function aiMove() {\n                if (gameOver) return;\n                var level = levelSelect.value;\n                var move;\n                if (level === \'easy\') {\n                    move = aiEasy();\n                } else if (level === \'medium\') {\n                    move = aiMedium();\n                } else if (level === \'hard\') {\n                    move = aiHard();\n                } else {\n                    move = aiExpert();\n                }\n                if (move) {\n                    board[move[0]][move[1]] = ai;\n                    render();\n                    if (checkWin(move[0], move[1], ai)) {\n                        statusP.textContent = "Máy thắng!";\n                        gameOver = true;\n                        return;\n                    }\n                    if (isFull()) {\n                        statusP.textContent = "Hòa!";\n                        gameOver = true;\n                        return;\n                    }\n                    statusP.textContent = "Đến lượt bạn (X)";\n                }\n            }\n\n            function aiEasy() {\n                var empty = [];\n                for (var i = 0; i < SIZE; i++)\n                    for (var j = 0; j < SIZE; j++)\n                        if (board[i][j] === \'\') empty.push([i, j]);\n                return empty[Math.floor(Math.random() * empty.length)];\n            }\n\n            function aiMedium() {\n                for (var i = 0; i < SIZE; i++) {\n                    for (var j = 0; j < SIZE; j++) {\n                        if (board[i][j] === \'\') {\n                            board[i][j] = ai;\n                            if (checkWin(i, j, ai)) {\n                                board[i][j] = \'\';\n                                return [i, j];\n                            }\n                            board[i][j] = \'\';\n                        }\n                    }\n                }\n                for (var i = 0; i < SIZE; i++) {\n                    for (var j = 0; j < SIZE; j++) {\n                        if (board[i][j] === \'\') {\n                            board[i][j] = player;\n                            if (checkWin(i, j, player)) {\n                                board[i][j] = \'\';\n                                return [i, j];\n                            }\n                            board[i][j] = \'\';\n                        }\n                    }\n                }\n                return aiEasy();\n            }\n\n            function aiHard() {\n                var maxScore = -Infinity;\n                var moves = [];\n                for (var i = 0; i < SIZE; i++) {\n                    for (var j = 0; j < SIZE; j++) {\n                        if (board[i][j] === \'\') {\n                            board[i][j] = player;\n                            var playerScore = getScore(i, j, player);\n                            board[i][j] = \'\';\n                            board[i][j] = ai;\n                            var aiScore = getScore(i, j, ai);\n                            board[i][j] = \'\';\n                            var score = Math.max(playerScore * 1.1, aiScore);\n                            if (score > maxScore) {\n                                maxScore = score;\n                                moves = [[i, j]];\n                            } else if (score === maxScore) {\n                                moves.push([i, j]);\n                            }\n                        }\n                    }\n                }\n                for (var k = 0; k < moves.length; k++) {\n                    var i = moves[k][0], j = moves[k][1];\n                    board[i][j] = ai;\n                    if (checkWin(i, j, ai)) {\n                        board[i][j] = \'\';\n                        return [i, j];\n                    }\n                    board[i][j] = \'\';\n                }\n                for (var k = 0; k < moves.length; k++) {\n                    var i = moves[k][0], j = moves[k][1];\n                    board[i][j] = player;\n                    if (checkWin(i, j, player)) {\n                        board[i][j] = \'\';\n                        return [i, j];\n                    }\n                    board[i][j] = \'\';\n                }\n                return moves[Math.floor(Math.random() * moves.length)];\n            }\n\n            function aiExpert() {\n                var bestScore = -Infinity;\n                var bestMoves = [];\n                var candidates = getCandidateMoves();\n                var depth = 2;\n\n                for (var k = 0; k < candidates.length; k++) {\n                    var i = candidates[k][0], j = candidates[k][1];\n                    board[i][j] = ai;\n                    var score = minimax(depth - 1, false, -Infinity, Infinity, i, j);\n                    board[i][j] = \'\';\n                    if (score > bestScore) {\n                        bestScore = score;\n                        bestMoves = [[i, j]];\n                    } else if (score === bestScore) {\n                        bestMoves.push([i, j]);\n                    }\n                }\n                return bestMoves[Math.floor(Math.random() * bestMoves.length)];\n            }\n\n            function getCandidateMoves() {\n                var moves = new Set();\n                for (var i = 0;  i < SIZE; i++) {\n                    for (var j = 0; j < SIZE; j++) {\n                        if (board[i][j] !== \'\') {\n                            for (var dx = -2; dx <= 2; dx++) {\n                                for (var dy = -2; dy <= 2; dy++) {\n                                    var ni = i + dx, nj = j + dy;\n                                    if (\n                                        ni >= 0 && ni < SIZE &&\n                                        nj >= 0 && nj < SIZE &&\n                                        board[ni][nj] === \'\'\n                                    ) {\n                                        moves.add(ni + \',\' + nj);\n                                    }\n                                }\n                            }\n                        }\n                    }\n                }\n                if (moves.size === 0) {\n                    return [[Math.floor(SIZE / 2), Math.floor(SIZE / 2)]];\n                }\n                return Array.from(moves).map(function(str) { return str.split(\',\').map(Number); });\n            }\n\n            function minimax(depth, isMaximizing, alpha, beta, lastI, lastJ) {\n                if (checkWin(lastI, lastJ, ai)) return 1000000 + depth;\n                if (checkWin(lastI, lastJ, player)) return -1000000 - depth;\n                if (isFull() || depth === 0) return evaluateBoard();\n\n                var moves = getCandidateMoves();\n                if (isMaximizing) {\n                    var maxEval = -Infinity;\n                    for (var k = 0; k < moves.length; k++) {\n                        var i = moves[k][0], j = moves[k][1];\n                        board[i][j] = ai;\n                        var evalScore = minimax(depth - 1, false, alpha, beta, i, j);\n                        board[i][j] = \'\';\n                        maxEval = Math.max(maxEval, evalScore);\n                        alpha = Math.max(alpha, evalScore);\n                        if (beta <= alpha) break;\n                    }\n                    return maxEval;\n                } else {\n                    var minEval = Infinity;\n                    for (var k = 0; k < moves.length; k++) {\n                        var i = moves[k][0], j = moves[k][1];\n                        board[i][j] = player;\n                        var evalScore = minimax(depth - 1, true, alpha, beta, i, j);\n                        board[i][j] = \'\';\n                        minEval = Math.min(minEval, evalScore);\n                        beta = Math.min(beta, evalScore);\n                        if (beta <= alpha) break;\n                    }\n                    return minEval;\n                }\n            }\n\n            function evaluateBoard() {\n                var score = 0;\n                for (var i = 0; i < SIZE; i++) {\n                    for (var j = 0; j < SIZE; j++) {\n                        if (board[i][j] === ai) score += evaluatePoint(i, j, ai);\n                        else if (board[i][j] === player) score -= evaluatePoint(i, j, player);\n                    }\n                }\n                return score;\n            }\n\n            function evaluatePoint(i, j, symbol) {\n                var total = 0;\n                var dirs = [[1, 0], [0, 1], [1, 1], [1, -1]];\n                for (var k = 0; k < dirs.length; k++) {\n                    var dx = dirs[k][0], dy = dirs[k][1];\n                    var count = 1, openEnds = 0;\n                    var x = i - dx, y = j - dy;\n                    while (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === symbol) {\n                        count++;\n                        x -= dx; y -= dy;\n                    }\n                    if (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === \'\') openEnds++;\n                    x = i + dx; y = j + dy;\n                    while (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === symbol) {\n                        count++;\n                        x += dx; y += dy;\n                    }\n                    if (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === \'\') openEnds++;\n                    if (count >= WIN && openEnds > 0) total += 100000;\n                    else if (count === WIN - 1 && openEnds === 2) total += 10000;\n                    else if (count === WIN - 1 && openEnds === 1) total += 1000;\n                    else if (count === WIN - 2 && openEnds === 2) total += 500;\n                    else if (count === WIN - 2 && openEnds === 1) total += 100;\n                    else if (count === WIN - 3 && openEnds === 2) total += 50;\n                }\n                return total;\n            }\n\n            function getScore(i, j, symbol) {\n                return (\n                    countLine(i, j, symbol, 1, 0) +\n                    countLine(i, j, symbol, 0, 1) +\n                    countLine(i, j, symbol, 1, 1) +\n                    countLine(i, j, symbol, 1, -1)\n                );\n            }\n\n            function countLine(i, j, symbol, dx, dy) {\n                var count = 1;\n                var x = i - dx, y = j - dy;\n                while (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === symbol) {\n                    count++;\n                    x -= dx; y -= dy;\n                }\n                x = i + dx; y = j + dy;\n                while (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === symbol) {\n                    count++;\n                    x += dx; y += dy;\n                }\n                if (count >= WIN - 1) return 1000 * count;\n                return count * count;\n            }\n\n            function checkWin(i, j, symbol) {\n                return (\n                    checkDirection(i, j, symbol, 1, 0) ||\n                    checkDirection(i, j, symbol, 0, 1) ||\n                    checkDirection(i, j, symbol, 1, 1) ||\n                    checkDirection(i, j, symbol, 1, -1)\n                );\n            }\n\n            function checkDirection(i, j, symbol, dx, dy) {\n                var count = 1;\n                var x = i - dx, y = j - dy;\n                while (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === symbol) {\n                    count++;\n                    x -= dx; y -= dy;\n                }\n                x = i + dx; y = j + dy;\n                while (x >= 0 && x < SIZE && y >= 0 && y < SIZE && board[x][y] === symbol) {\n                    count++;\n                    x += dx; y += dy;\n                }\n                return count >= WIN;\n            }\n\n            restartBtn.onclick = initBoard;\n            levelSelect.onchange = initBoard;\n\n            initBoard();\n        })();\n    ')
        time.sleep(10)

    
    def loadtrang():
        driver.refresh()

    label_content = ''
    
    def update_label():
        global label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content, label_content
        current_date = date.today().strftime('%d/%m')
        if current_date == '01/01':
            label_content = 'Chúc mừng năm mới!'
        elif current_date == '09/01':
            label_content = 'Ngày truyền thống học sinh, sinh viên Việt Nam'
        elif current_date == '17/01':
            label_content = 'Chúc anh chị em Kho Bạc mùa quyết toán thành công!'
        elif current_date == '03/02':
            label_content = 'Chúc mừng ngày thành lập Đảng CSVN!'
        elif current_date == '14/02':
            label_content = 'Ngày Valentine - Lễ Tình Nhân'
        elif current_date == '27/02':
            label_content = 'Chúc mừng ngày Thầy thuốc Việt Nam!'
        elif current_date == '08/03':
            label_content = 'Chúc mừng ngày Quốc tế Phụ nữ!'
        elif current_date == '20/03':
            label_content = 'Chúc mừng ngày Quốc tế Hạnh phúc!'
        elif current_date == '22/03':
            label_content = 'Ngày Nước sạch Thế giới'
        elif current_date == '26/03':
            label_content = 'Chúc mừng ngày thành lập Đoàn TNCSHCM!'
        elif current_date == '27/03':
            label_content = 'Chúc mừng ngày thể thao Việt Nam!'
        elif current_date == '01/04':
            label_content = 'Chúc mừng ngày thành lập KBNN!'
        elif current_date == '22/04':
            label_content = 'Chúc mừng ngày Trái đất!'
        elif current_date == '30/04':
            label_content = 'Chúc mừng ngày Giải phòng miền Nam!'
        elif current_date == '01/05':
            label_content = 'Chúc mừng ngày Quốc tế Lao động!'
        elif current_date == '07/05':
            label_content = 'Chúc mừng ngày chiến thắng Điện Biên Phủ!'
        elif current_date == '19/05':
            label_content = 'Chúc mừng ngày sinh chủ tịch Hồ Chí Minh!'
        elif current_date == '29/05':
            label_content = 'Chúc mừng ngày Truyền thống Kho bạc Nhà nước!'
        elif current_date == '01/06':
            label_content = 'Chúc mừng ngày Quốc tế Thiếu nhi!'
        elif current_date == '12/06':
            label_content = 'Chúc mừng sinh nhật Nguyễn Lê Trung Phương!'
        elif current_date == '17/06':
            label_content = 'Chúc mừng Ngày của Cha!'
        elif current_date == '21/06':
            label_content = 'Chúc mừng ngày Báo chí Cách mạng Việt Nam!'
        elif current_date == '28/06':
            label_content = 'Chúc mừng ngày Gia đình Việt Nam!'
        elif current_date == '11/07':
            label_content = 'Kỷ niệm ngày Dân số thế giới!'
        elif current_date == '27/07':
            label_content = 'Chúc mừng ngày Thương binh Liệt sĩ!'
        elif current_date == '28/07':
            label_content = 'Chúc mừng ngày thành lập Công đoàn Việt Nam!'
        elif current_date == '19/08':
            label_content = 'Chúc mừng ngày Cách mạng tháng Tám thành công!'
        elif current_date == '23/08':
            label_content = 'Chúc mừng sinh nhật Nguyễn Hữu Hải!'
        elif current_date == '28/08':
            label_content = 'Chúc mừng ngày truyền thống ngành Tài chính'
        elif current_date == '02/09':
            label_content = 'Chúc mừng ngày Quốc Khánh Việt Nam!'
        elif current_date == '10/09':
            label_content = 'Chúc mừng ngày thành lập Mặt trận Tổ quốc VN!'
        elif current_date == '01/10':
            label_content = 'Chúc mừng ngày quốc tế Người cao tuổi!'
        elif current_date == '02/10':
            label_content = 'Chúc mừng ngày Khuyến học Việt Nam!'
        elif current_date == '10/10':
            label_content = 'Chúc mừng ngày giải phóng thủ đô!'
        elif current_date == '13/10':
            label_content = 'Chúc mừng ngày Doanh nhân Việt Nam!'
        elif current_date == '14/10':
            label_content = 'Chúc mừng ngày thành lập Hội Nông dân Việt Nam!'
        elif current_date == '20/10':
            label_content = 'Chúc mừng ngày Phụ Nữ Việt Nam!'
        elif current_date == '24/10':
            label_content = 'Chúc mừng ngày thành lập Liên Hợp Quốc!'
        elif current_date == '31/10':
            label_content = 'Ngày Halloween'
        elif current_date == '09/11':
            label_content = 'Chúc mừng ngày Pháp luật Việt Nam!'
        elif current_date == '19/11':
            label_content = 'Chúc mừng ngày Quốc Tế Nam Giới!'
        elif current_date == '20/11':
            label_content = 'Chúc mừng ngày Nhà Giáo Việt Nam!'
        elif current_date == '23/11':
            label_content = 'Ngày thành lập Hội chữ thập đỏ Việt Nam!'
        elif current_date == '01/12':
            label_content = 'Ngày thế giới phòng chống AIDS'
        elif current_date == '06/12':
            label_content = 'Chúc mừng ngày Hội Cựu Chiến binh Việt Nam!'
        elif current_date == '19/12':
            label_content = 'Ngày toàn quốc kháng chiến'
        elif current_date == '24/12':
            label_content = 'Chúc mừng ngày Lễ Giáng Sinh!'
        elif current_date == '22/12':
            label_content = 'Chúc mừng ngày TL Quân đội Nhân dân Việt Nam!'
        else:
            data = get_google_sheet_data()
            if data:
                chu_chay = data[20][1]
                print(chu_chay)
                label_content = chu_chay
            else:
                
                try:
                    decrypted = BytesIO()
                    with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
                        office_file = msoffcrypto.OfficeFile(file)
                        office_file.load_key('kbcm@1234', **('password',))
                        office_file.decrypt(decrypted)
                        None(None, None, None)
                    with None:
                        if not None:
                            pass
                    decrypted.seek(0)
                    wb_ds = load_workbook(decrypted, True, **('data_only',))
                    ws_ds = wb_ds['Sheet1']
                    label_content = ws_ds['B21'].value
                finally:
                    pass
                except Exception:
                    _ul_err = None
                    
                    try:
                        print('Không tải được chữ chạy QC (GSheet + mạng nội bộ đều lỗi):', _ul_err)
                        label_content = 'Nguyễn Hữu Hải - hainh02@vst.gov.vn - Link Zalo'
                    finally:
                        _ul_err = None
                        del _ul_err
                    _ul_err = None
                    del _ul_err
                    return None



    
    def open_website(event):
        if label_content == 'Nguyễn Hữu Hải - Nguyễn Lê Trung Phương - Zalo':
            driver.get('https://zalo.me/0947043474')
        else:
            driver.get(f'''https://www.google.com/search?q={label_content}''')

    direction = 'right'
    dx = 1
    
    def move_label():
        global x, direction, dx, direction, dx
        x += dx
        label_tacgia.place(x, 100, **('x', 'y'))
        if direction == 'right' and x >= 345 - label_tacgia.winfo_width():
            direction = 'left'
            dx = -1
        elif direction == 'left' and x <= 5:
            direction = 'right'
            dx = 1
        root.after(50, move_label)

    
    def add_placeholder(entry_widget, placeholder_text):
        entry_widget.placeholder_added = False
        
        def on_focus_in(event = None):
            if entry_widget.get() == placeholder_text:
                entry_widget.delete(0, tk.END)
                entry_widget.config('black', ('Tahoma', 8, 'normal'), **('foreground', 'font'))
            entry_widget.placeholder_added = False

        
        def on_focus_out(event = None):
            if not entry_widget.get().strip() and entry_widget.placeholder_added:
                entry_widget.insert(0, placeholder_text)
                entry_widget.config('grey', ('Tahoma', 8, 'normal'), **('foreground', 'font'))
                entry_widget.placeholder_added = True

        entry_widget.delete(0, tk.END)
        entry_widget.insert(0, placeholder_text)
        entry_widget.config('grey', ('Tahoma', 8, 'normal'), **('foreground', 'font'))
        entry_widget.bind('<FocusIn>', on_focus_in)
        entry_widget.bind('<FocusOut>', on_focus_out)
        entry_widget.placeholder_added = True

    
    class ToolTip:
        
        def __init__(self, widget, text, max_width = (300,)):
            self.widget = widget
            self.text = text
            self.max_width = max_width
            self.tooltip = None
            self.widget.bind('<Enter>', self.show_tooltip)
            self.widget.bind('<Leave>', self.hide_tooltip)

        
        def show_tooltip(self, event = (None,)):
            (x, y, _, _) = self.widget.bbox('insert')
            x += self.widget.winfo_rootx() + 25
            y += self.widget.winfo_rooty() + 25
            self.tooltip = tk.Toplevel(self.widget)
            self.tooltip.wm_overrideredirect(True)
            self.tooltip.wm_geometry(f'''+{x}+{y}''')
            label = tk.Label(self.tooltip, self.text, '#ffffe0', 'solid', 'w', 1, self.max_width, 'left', ('Tahoma', 8, 'normal'), **('text', 'background', 'relief', 'anchor', 'borderwidth', 'wraplength', 'justify', 'font'))
            label.pack()
            self.tooltip.update_idletasks()
            width = self.tooltip.winfo_reqwidth()
            height = self.tooltip.winfo_reqheight()
            self.tooltip.geometry(f'''{min(width, self.max_width)}x{height}''')

        
        def hide_tooltip(self, event = (None,)):
            if self.tooltip and self.tooltip.winfo_exists():
                self.tooltip.destroy()
                self.tooltip = None


    
    def create_tooltip(widget, text, max_width = (170,)):
        return ToolTip(widget, text, max_width)

    
    def get_machine_activation_key():
        
        try:
            serial = subprocess.check_output([
                'wmic',
                'bios',
                'get',
                'serialnumber'], True, **('shell',))
            activation_key = serial.decode().strip().split('\n')[1].strip()
            print('Serial Number:', activation_key)
        finally:
            return None
            except Exception:
                e = None
                
                try:
                    print(f'''Lỗi khi lấy serial: {e}''')
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def check_activation(activation_key):
        
        try:
            decrypted = BytesIO()
            with open('\\\\10.96.1.20\\inbox\\public\\HAINH02\\BCDT-CDCT\\DS.xlsx', 'rb') as file:
                office_file = msoffcrypto.OfficeFile(file)
                office_file.load_key('kbcm@1234', **('password',))
                office_file.decrypt(decrypted)
                None(None, None, None)
            with None:
                if not None:
                    pass
            decrypted.seek(0)
            wb = load_workbook(decrypted, True, **('data_only',))
            ws = wb['Sheet1']
            sheet = wb.active
            for row in sheet.iter_rows(3, 3, True, **('min_col', 'max_col', 'values_only')):
                if activation_key in str(row[0]):
                    pass
                return True
        finally:
            return False
            except Exception:
                e = None
                
                try:
                    pass
                finally:
                    e = None
                    del e
                    return False
                    e = None
                    del e
                    return None



    
    def select_pdf():
        pdf_path = filedialog.askopenfilename('Chọn file PDF', [
            ('PDF files', '*.pdf')], **('title', 'filetypes'))
        if pdf_path:
            label_status.config(pdf_path, 'black', **('text', 'foreground'))
            return pdf_path

    
    def convert_pdf():
pass  # DECOMPILE CRASHED: convert_pdf

    root = tk.Tk()
    current_toast = None
    
    def update_notification(title, message, is_init, keep_open = (False, False)):
        
        def _action():
            global current_toast, current_toast
            if is_init:
                if current_toast and current_toast.winfo_exists():
                    current_toast.close_toast()
                current_toast = ToastNotification(root, title, message)
            elif current_toast and current_toast.winfo_exists():
                current_toast.append_text(message)
            else:
                current_toast = ToastNotification(root, title, message)
            if keep_open and current_toast and current_toast.winfo_exists():
                current_toast.hold()

        root.after(0, _action)

    worker = DVCBackgroundWorker(update_notification)
    
    def start_worker_delayed():
        '''Khởi động worker sau khi UI sẵn sàng để popup hiển thị đúng'''
        bg_thread = threading.Thread(worker.run_loop, True, **('target', 'daemon'))
        bg_thread.start()
        intake_thread = threading.Thread(worker.run_intake_loop, True, **('target', 'daemon'))
        intake_thread.start()

    
    def on_closing():
        worker.is_running = False
        driver.quit()
        root.destroy()

    root.protocol('WM_DELETE_WINDOW', on_closing)
    root.title('Hỗ trợ Dịch Vụ Công KBNN 4.6')
    root.geometry('360x305+0+0')
    
    try:
        root.iconbitmap(str(APP_ICON_PATH))
    finally:
        pass
    except (OSError, tk.TclError):
        pass
    topbar = tk.Frame(root, '#3c5999', 42, **('bg', 'height'))
    topbar.pack('x', **('fill',))
    font_info = ('Tahoma', 9, 'normal')
    button_login = tk.Button(topbar, 'Open DVC', 'white', 'hand2', 'black', 9, login, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
    button_login.place(5, 9, **('x', 'y'))
    button_baonodvc = tk.Button(topbar, 'B.Nợ DVC', 'white', 'hand2', 'black', 8, baono_dvc, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
    button_baonodvc.place(85, 9, **('x', 'y'))
    workbook = load_workbook('Ma-KB.xlsx')
    sheet = workbook.active
    (saved_dvc_user, _saved_dvc_password) = get_shared_dvc_credentials()
    if not sheet['F2'].value:
        pass



legacy_dvc_user = ''
if not sheet['F3'].value:
    pass
legacy_dvc_password = ''
if saved_dvc_user and legacy_dvc_user:
    save_shared_dvc_credentials(legacy_dvc_user, legacy_dvc_password)
if legacy_dvc_user or legacy_dvc_password:
    sheet['F2'] = None
    sheet['F3'] = None
    workbook.save('Ma-KB.xlsx')

def open_settings():
    settings_window = tk.Toplevel(root)
    settings_window.title('Settings')
    settings_window.geometry('340x290')
    
    try:
        settings_window.iconbitmap(str(APP_ICON_PATH))
    finally:
        pass
    except (OSError, tk.TclError):
        pass
    settings_window.transient(root)
    settings_window.grab_set()
    frame_tk_kdl = ttk.LabelFrame(settings_window, 'TK KDL - DVC', 170, **('text', 'height'))
    frame_tk_kdl.pack('x', 1, 1, **('fill', 'padx', 'pady'))
    label_kdl = tk.Label(frame_tk_kdl, 'TK KDL:', 'black', font_info, **('text', 'foreground', 'font'))
    label_kdl.place(2, 1, 60, **('x', 'y', 'width'))
    label_dvc = tk.Label(frame_tk_kdl, 'TK DVC:', 'black', font_info, **('text', 'foreground', 'font'))
    label_dvc.place(100, 1, 60, **('x', 'y', 'width'))
    label_makb = tk.Label(frame_tk_kdl, 'Mã KB:', 'black', font_info, **('text', 'foreground', 'font'))
    label_makb.place(200, 1, 60, **('x', 'y', 'width'))
    user_kdl = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    user_kdl.place(2, 20, 90, **('x', 'y', 'width'))
    add_placeholder(user_kdl, 'user KDL')
    pass_kdl = tk.Entry(frame_tk_kdl, '*', '#faf3bb', **('show', 'bg'))
    pass_kdl.place(2, 40, 90, **('x', 'y', 'width'))
    add_placeholder(pass_kdl, 'pass KDL')
    user_dvc = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    user_dvc.place(100, 20, 90, **('x', 'y', 'width'))
    add_placeholder(user_dvc, 'user DVC')
    pass_dvc = tk.Entry(frame_tk_kdl, '*', '#faf3bb', **('show', 'bg'))
    pass_dvc.place(100, 40, 90, **('x', 'y', 'width'))
    add_placeholder(pass_dvc, 'pass DVC')
    kb_tinh = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    kb_tinh.place(200, 20, 90, **('x', 'y', 'width'))
    add_placeholder(kb_tinh, 'ma KB tinh')
    kb_huyen = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    kb_huyen.place(200, 40, 90, **('x', 'y', 'width'))
    add_placeholder(kb_huyen, 'ma KB huyen')
    ap_NH = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    ap_NH.place(2, 60, 140, **('x', 'y', 'width'))
    add_placeholder(ap_NH, 'Nhập áp chuyển khoản NH')
    create_tooltip(ap_NH, 'Chỉ áp dụng KB Huyện - Nhập áp C.khoản đi NH. Ví dụ:  \n2.NH_Cong_Thuong_CN Hà Nội_TTSP')
    ap_TMNH = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    ap_TMNH.place(155, 60, 135, **('x', 'y', 'width'))
    add_placeholder(ap_TMNH, 'Nhập áp tiền mặt đi NH')
    create_tooltip(ap_TMNH, 'Chỉ áp dụng KB Huyện - Nhập áp tiền mặt đi NH. Ví dụ:  \n4.NHA_P.trả về séc TT qua NHTM (Điện tử)')
    url_bcdt = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    url_bcdt.place(2, 80, 140, **('x', 'y', 'width'))
    add_placeholder(url_bcdt, 'Nhập địa chỉ tới file BCDT.xlsx')
    create_tooltip(url_bcdt, 'Địa chỉ tới file BCDT.xlsx. Ví dụ: \\\\192.168.1.1\\public\\BCDT.xlsx')
    ten_kb = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    ten_kb.place(155, 80, 135, **('x', 'y', 'width'))
    add_placeholder(ten_kb, 'Nhập tên KB tỉnh')
    create_tooltip(ten_kb, 'Nhập tên kho bạc tỉnh để xóa mã địa bàn ở UNC')
    mdp = tk.Entry(frame_tk_kdl, '#faf3bb', **('bg',))
    mdp.place(100, 120, 30, **('x', 'y', 'width'))
    add_placeholder(mdp, 'Mã dự phòng')
    create_tooltip(mdp, 'Nhập mã dự phòng (3 chữ số)')
    if not sheet['D2'].value:
        pass

    user_kdl_value = ''
    if not sheet['D3'].value:
        pass
    pass_kdl_value = ''
    
    try:
        (user_dvc_value, pass_dvc_value) = get_shared_dvc_credentials()
    finally:
        pass
    except Exception:
        (user_dvc_value, pass_dvc_value) = ('', '')
    if not sheet['E2'].value:
        pass

    kb_tinh_value = ''
    if not sheet['E3'].value:
        pass
    kb_huyen_value = ''
    if not sheet['H2'].value:
        pass
    ap_NH_value = ''
    if not sheet['H3'].value:
        pass
    ap_TMNH_value = ''
    if not sheet['H4'].value:
        pass
    url_bcdt_value = ''
    if not sheet['H5'].value:
        pass
    ten_kb_value = ''
    if not sheet['I2'].value:
        pass
    mdp_value = ''
    add_placeholder(user_kdl, 'user KDL')
    if user_kdl_value:
        user_kdl.delete(0, tk.END)
        user_kdl.insert(0, user_kdl_value)
        user_kdl.config('black', **('foreground',))
    add_placeholder(pass_kdl, 'pass KDL')
    if pass_kdl_value:
        pass_kdl.delete(0, tk.END)
        pass_kdl.insert(0, pass_kdl_value)
        pass_kdl.config('black', **('foreground',))
    add_placeholder(user_dvc, 'user DVC')
    if user_dvc_value:
        user_dvc.delete(0, tk.END)
        user_dvc.insert(0, user_dvc_value)
        user_dvc.config('black', **('foreground',))
    add_placeholder(pass_dvc, 'pass DVC')
    if pass_dvc_value:
        pass_dvc.delete(0, tk.END)
        pass_dvc.insert(0, pass_dvc_value)
        pass_dvc.config('black', **('foreground',))
    add_placeholder(kb_tinh, 'ma KB tinh')
    if kb_tinh_value:
        kb_tinh.delete(0, tk.END)
        kb_tinh.insert(0, kb_tinh_value)
        kb_tinh.config('black', **('foreground',))
    add_placeholder(kb_huyen, 'ma KB huyen')
    if kb_huyen_value:
        kb_huyen.delete(0, tk.END)
        kb_huyen.insert(0, kb_huyen_value)
        kb_huyen.config('black', **('foreground',))
    add_placeholder(ap_NH, 'Nhập áp chuyển khoản NH')
    if ap_NH_value:
        ap_NH.delete(0, tk.END)
        ap_NH.insert(0, ap_NH_value)
        ap_NH.config('black', **('foreground',))
    add_placeholder(ap_TMNH, 'Nhập áp tiền mặt đi NH')
    if ap_TMNH_value:
        ap_TMNH.delete(0, tk.END)
        ap_TMNH.insert(0, ap_TMNH_value)
        ap_TMNH.config('black', **('foreground',))
    add_placeholder(url_bcdt, 'Nhập địa chỉ tới file BCDT.xlsx')
    if url_bcdt_value:
        url_bcdt.delete(0, tk.END)
        url_bcdt.insert(0, url_bcdt_value)
        url_bcdt.config('black', **('foreground',))
    add_placeholder(ten_kb, 'Nhập tên Kho bạc tỉnh cấu hình')
    if ten_kb_value:
        ten_kb.delete(0, tk.END)
        ten_kb.insert(0, ten_kb_value)
        ten_kb.config('black', **('foreground',))
    add_placeholder(mdp, 'Mã dự phòng')
    if mdp_value:
        mdp.delete(0, tk.END)
        mdp.insert(0, mdp_value)
        mdp.config('black', **('foreground',))
    checkbox_tax_var = tk.IntVar(sheet['G2'].value, **('value',))
    checkbox_off_dinhkhoan_var = tk.IntVar(sheet['G3'].value, **('value',))
    checkbox_dutoan_offline_var = tk.IntVar(sheet['G4'].value, **('value',))
    checkbox_mdp_var = tk.IntVar(sheet['G5'].value, **('value',))
    checkbox_in_c203_var = tk.IntVar(sheet['G6'].value, **('value',))
    checkbox_tax = tk.Checkbutton(frame_tk_kdl, 'In 2 liên thuế', checkbox_tax_var, ('Tahoma', 8, 'normal'), **('text', 'variable', 'font'))
    checkbox_tax.place(0, 100, 90, **('x', 'y', 'width'))
    checkbox_off_dinhkhoan = tk.Checkbutton(frame_tk_kdl, 'Tắt định khoản', checkbox_off_dinhkhoan_var, ('Tahoma', 8, 'normal'), **('text', 'variable', 'font'))
    checkbox_off_dinhkhoan.place(100, 100, 90, **('x', 'y', 'width'))
    checkbox_dutoan_offline = tk.Checkbutton(frame_tk_kdl, 'Check DT offline', checkbox_dutoan_offline_var, ('Tahoma', 8, 'normal'), **('text', 'variable', 'font'))
    checkbox_dutoan_offline.place(200, 100, 100, **('x', 'y', 'width'))
    create_tooltip(checkbox_dutoan_offline, 'Phải nhập địa chỉ tới file BCDT.xlsx ở trên trước nhé. Ví dụ: \\\\192.168.1.1\\public\\BCDT.xlsx')
    checkbox_mdp = tk.Checkbutton(frame_tk_kdl, 'Mã dự phòng', checkbox_mdp_var, ('Tahoma', 8, 'normal'), **('text', 'variable', 'font'))
    checkbox_mdp.place(0, 120, 90, **('x', 'y', 'width'))
    checkbox_in_c203 = tk.Checkbutton(frame_tk_kdl, 'In c.từ C2-03', checkbox_in_c203_var, ('Tahoma', 8, 'normal'), **('text', 'variable', 'font'))
    checkbox_in_c203.place(200, 120, 86, **('x', 'y', 'width'))
    frame_auto_check = ttk.LabelFrame(settings_window, 'Cài đặt Auto Check', 70, **('text', 'height'))
    frame_auto_check.pack('x', 1, 1, **('fill', 'padx', 'pady'))
    label_tg_popup = tk.Label(frame_auto_check, 'TG popup(p):', 'black', ('Tahoma', 8), **('text', 'foreground', 'font'))
    label_tg_popup.place(5, 1, **('x', 'y'))
    entry_tg_popup = tk.Entry(frame_auto_check, '#faf3bb', 5, **('bg', 'width'))
    entry_tg_popup.place(5, 20, 40, **('x', 'y', 'width'))
    create_tooltip(label_tg_popup, 'Thời gian hiển thị popup thông báo (phút). Mặc định: 1')
    label_chu_ky = tk.Label(frame_auto_check, 'Chu kỳ(p):', 'black', ('Tahoma', 8), **('text', 'foreground', 'font'))
    label_chu_ky.place(80, 1, **('x', 'y'))
    entry_chu_ky = tk.Entry(frame_auto_check, '#d3d3d3', 5, 'readonly', '#d3d3d3', **('bg', 'width', 'state', 'readonlybackground'))
    entry_chu_ky.place(80, 20, 40, **('x', 'y', 'width'))
    create_tooltip(label_chu_ky, 'Chu kỳ kiểm tra định kỳ (phút). Giá trị được đọc từ Google Sheet ô I2.')
    label_canh_bao = tk.Label(frame_auto_check, 'CB TN(h):', 'black', ('Tahoma', 8), **('text', 'foreground', 'font'))
    label_canh_bao.place(155, 1, **('x', 'y'))
    entry_canh_bao = tk.Entry(frame_auto_check, '#faf3bb', 5, **('bg', 'width'))
    entry_canh_bao.place(155, 20, 40, **('x', 'y', 'width'))
    create_tooltip(label_canh_bao, 'Cảnh báo khi hồ sơ đã qua bao nhiêu giờ (giờ). Mặc định: 20')
    label_auto_tn = tk.Label(frame_auto_check, 'Auto TN(h):', 'black', ('Tahoma', 8), **('text', 'foreground', 'font'))
    label_auto_tn.place(230, 1, **('x', 'y'))
    entry_auto_tn = tk.Entry(frame_auto_check, '#faf3bb', 5, **('bg', 'width'))
    entry_auto_tn.place(230, 20, 40, **('x', 'y', 'width'))
    create_tooltip(label_auto_tn, 'Tự động tiếp nhận khi hồ sơ đã qua bao nhiêu giờ (giờ). Mặc định: 22')
    if not sheet['J2'].value:
        pass
    tg_popup_value = '1'
    
    try:
        gs_data = get_google_sheet_data()
        chu_ky_value = gs_data[1][8] if gs_data and len(gs_data) > 1 and len(gs_data[1]) > 8 else '5'
    finally:
        pass
    chu_ky_value = '5'
    if not sheet['J4'].value:
        pass

    canh_bao_value = '20'
    if not sheet['J5'].value:
        pass
    auto_tn_value = '22'
    entry_tg_popup.insert(0, str(tg_popup_value))
    entry_chu_ky.config('normal', **('state',))
    entry_chu_ky.insert(0, str(chu_ky_value))
    entry_chu_ky.config('readonly', **('state',))
    entry_canh_bao.insert(0, str(canh_bao_value))
    entry_auto_tn.insert(0, str(auto_tn_value))
    
    def save_settings():
        entries = {
            'D2': (user_kdl.get(), 'user KDL'),
            'D3': (pass_kdl.get(), 'pass KDL'),
            'E2': (kb_tinh.get(), 'ma KB tinh'),
            'E3': (kb_huyen.get(), 'ma KB huyen'),
            'H2': (ap_NH.get(), 'Nhập áp chuyển khoản NH'),
            'H3': (ap_TMNH.get(), 'Nhập áp tiền mặt đi NH'),
            'H4': (url_bcdt.get(), 'Nhập địa chỉ tới file BCDT.xlsx'),
            'H5': (ten_kb.get(), 'Nhập tên KB tỉnh cấu hình xóa mã địa bàn UNC'),
            'G2': (checkbox_tax_var.get(), None),
            'G3': (checkbox_off_dinhkhoan_var.get(), None),
            'G4': (checkbox_dutoan_offline_var.get(), None),
            'G5': (checkbox_mdp_var.get(), None),
            'G6': (checkbox_in_c203_var.get(), None),
            'I2': (mdp.get(), 'Mã dự phòng'),
            'J2': (entry_tg_popup.get(), None),
            'J4': (entry_canh_bao.get(), None),
            'J5': (entry_auto_tn.get(), None) }
        white_font = Font('FFFFFFFF', **('color',))
        for value, placeholder in entries.items():
            if cell.startswith('G') or cell.startswith('J'):
                sheet[cell] = value
            elif value != placeholder:
                sheet[cell] = value if value.strip() != '' else None
            else:
                sheet[cell] = None
            sheet[cell].font = white_font
        workbook.save('Ma-KB.xlsx')
        dvc_user_value = '' if user_dvc.get() == 'user DVC' else user_dvc.get().strip()
        dvc_pass_value = '' if pass_dvc.get() == 'pass DVC' else pass_dvc.get()
        save_shared_dvc_credentials(dvc_user_value, dvc_pass_value)
        settings_window.destroy()

    
    def download_and_install_extension():
        '''Tải extension từ máy chủ và cài đặt vào thư mục local'''
        
        try:
            source_path = '\\\\10.96.1.20\\outbox\\Public\\HAINH02\\TraCuuDMDC_extension'
            dest_path = 'C:\\TraCuuDMDC_extension'
            if not os.path.exists(source_path):
                messagebox.showerror('Lỗi', f'''Không tìm thấy thư mục extension:\n{source_path}''')
        finally:
            return None
            if os.path.exists(dest_path):
                shutil.rmtree(dest_path)
            shutil.copytree(source_path, dest_path)
            result = messagebox.askyesno('Thành công', 'Đã cài đặt extension Tra cứu DMDC vào Chrome\n\nBạn có muốn khởi động lại Chrome để áp dụng ngay không?\n(Lưu ý: Các tab đang mở sẽ bị đóng)')
            if result:
                restart_chrome_with_extension()
        except Exception:
            e = None
            
            try:
                messagebox.showerror('Lỗi', f'''Không thể cài đặt extension:\n{str(e)}''')
            finally:
                e = None
                del e
            e = None
            del e
            return None



    
    def restart_chrome_with_extension():
        '''Khởi động lại Chrome với extension mới'''
        global driver
        
        try:
            driver.quit()
        finally:
            pass
        ext_path = 'C:\\TraCuuDMDC_extension'
        if os.path.exists(ext_path) and f'''--load-extension={ext_path}''' not in str(chrome_options.arguments):
            chrome_options.add_argument(f'''--load-extension={ext_path}''')

        
        try:
            service = webdriver.chrome.service.Service('.\\driver\\chromedriver.exe', **('executable_path',))
            driver = webdriver.Chrome(service, chrome_options, **('service', 'options'))
            messagebox.showinfo('Thành công', 'Chrome đã được khởi động lại với extension mới!')
        finally:
            pass
        except Exception:
            e = None
            
            try:
                messagebox.showerror('Lỗi', f'''Không thể khởi động lại Chrome:\n{str(e)}''')
            finally:
                e = None
                del e
            e = None
            del e
            return None



    save_button = tk.Button(settings_window, 'Lưu cài đặt', '#3c5999', 'hand2', 'white', 12, save_settings, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
    save_button.place(2, 262, **('x', 'y'))
    ext_status = '✅' if os.path.exists('C:\\TraCuuDMDC_extension') else '❌'
    btn_install_ext = tk.Button(settings_window, f'''📥 Cài tiện ích {ext_status}''', '#28a745', 'hand2', 'white', 14, download_and_install_extension, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
    btn_install_ext.place(110, 262, **('x', 'y'))
    create_tooltip(btn_install_ext, 'Tải extension từ nguồn và cài đặt tự động.\nIcon: ✅ = đã cài, ❌ = chưa cài')
    settings_window.wait_window()

button_tuyetroi = tk.Button(topbar, '⚙', 'white', 'hand2', 'black', 3, open_settings, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_tuyetroi.place(155, 9, **('x', 'y'))
create_tooltip(button_tuyetroi, "Bấm đây   -> mở cấu hình; \nNhấn nút '*' -> tuyết rơi; \nNhấn nút '.' -> pháo hoa; \nNhấn nút 'q' -> quay lixi; \nNhấn nút 'x' -> Xếp hình; \nNhấn nút 'y' -> Rắn săn mồi; \nNhấn nút 'c' -> Cờ Caro; \nNhấn nút 'r' -> load lại trang")
button_check_bke = tk.Button(topbar, 'Check B.Kê 20', 'white', 'hand2', 'black', 10, bangke, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_check_bke.place(190, 9, **('x', 'y'))
create_tooltip(button_check_bke, 'Kiểm tra bảng kê 20')
button_check = tk.Button(topbar, 'Check DT/TG', 'white', 'hand2', 'black', 10, check_sodu, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_check.place(275, 9, **('x', 'y'))
create_tooltip(button_check, 'Kiểm tra dự toán  \nKiểm tra số dư tiền gửi')
root.bind('<Return>', (lambda event: login()))
root.bind('<KeyPress-asterisk>', (lambda event: tuyetroi()))
root.event_add('<<CtrlI>>', '<Control-i>')
root.bind('<<CtrlI>>', (lambda event: inhoso()))
root.event_add('<<CtrlN>>', '<Control-n>')
root.bind('<<CtrlN>>', (lambda event: nhanhoso()))
root.event_add('<<CtrlX>>', '<Control-x>')
root.bind('<<CtrlX>>', (lambda event: xulyhs()))
root.event_add('<<CtrlD>>', '<Control-d>')
root.bind('<<CtrlD>>', (lambda event: doichieu()))
root.event_add('<<RKey>>', '<r>')
root.bind('<<RKey>>', (lambda event: loadtrang()))
root.event_add('<<Dot>>', '<period>')
root.bind('<<Dot>>', (lambda event: phaohoa()))
root.event_add('<<QKey>>', '<q>')
root.bind('<<QKey>>', (lambda event: quaylixi()))
root.event_add('<<XKey>>', '<x>')
root.bind('<<XKey>>', (lambda event: xep_hinh()))
root.event_add('<<YKey>>', '<y>')
root.bind('<<YKey>>', (lambda event: ran_san_moi()))
root.event_add('<<CKey>>', '<c>')
root.bind('<<CKey>>', (lambda event: caro()))
tool = ttk.LabelFrame(root, 'Chức năng hỗ trợ DVC', 140, **('text', 'height'))
tool.pack('x', 1, 2, **('fill', 'padx', 'pady'))
label_tuhs = tk.Label(tool, 'Từ HS:', 'black', font_info, **('text', 'foreground', 'font'))
label_tuhs.place(120, 5, 40, **('x', 'y', 'width'))
tuhs = tk.Entry(tool, '#faf3bb', **('bg',))
tuhs.place(165, 5, 20, **('x', 'y', 'width'))
label_denhs = tk.Label(tool, '->', 'black', **('text', 'foreground'))
label_denhs.place(190, 5, 20, **('x', 'y', 'width'))
denhs = tk.Entry(tool, '#faf3bb', **('bg',))
denhs.place(210, 5, 20, **('x', 'y', 'width'))
add_day_var = tk.IntVar(0, **('value',))
checkbox_day = tk.Checkbutton(tool, 'In ngày hôm sau', add_day_var, font_info, **('text', 'variable', 'font'))
checkbox_day.place(115, 21, 120, **('x', 'y', 'width'))
off_day_var = tk.IntVar(0, **('value',))
checkbox_offday = tk.Checkbutton(tool, 'Tắt in ngày', off_day_var, font_info, **('text', 'variable', 'font'))
checkbox_offday.place(115, 40, 90, **('x', 'y', 'width'))
off_gdv_var = tk.IntVar(0, **('value',))
checkbox_offgdv = tk.Checkbutton(tool, 'Tắt in Số CT-GDV', off_gdv_var, font_info, **('text', 'variable', 'font'))
checkbox_offgdv.place(115, 59, 123, **('x', 'y', 'width'))
on_bk_var = tk.IntVar(0, **('value',))
checkbox_onbk = tk.Checkbutton(tool, 'In Bảng kê 20', on_bk_var, font_info, **('text', 'variable', 'font'))
checkbox_onbk.place(115, 78, 103, **('x', 'y', 'width'))
create_tooltip(checkbox_onbk, '* Cấu hình máy in khổ ngang trước')
button_nhanhoso = tk.Button(tool, 'Nhận', '#3c5999', 'hand2', 'white', 5, nhanhoso, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_nhanhoso.place(7, 0, **('x', 'y'))
button_inhoso = tk.Button(tool, 'In HS', '#3c5999', 'hand2', 'white', 5, inhoso, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_inhoso.place(55, 0, **('x', 'y'))
button_xlhs = tk.Button(tool, 'Xử lý Hồ Sơ', '#3c5999', 'hand2', 'white', 12, xulyhs, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_xlhs.place(250, 0, **('x', 'y'))
button_cache = tk.Button(tool, 'Xóa Cache', '#3c5999', 'hand2', 'white', 12, delete_cache, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_cache.place(7, 30, **('x', 'y'))
button_pheduyet = tk.Button(tool, 'LĐ/KTT P.duyệt', '#3c5999', 'hand2', 'white', 12, pheduyet, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_pheduyet.place(7, 60, **('x', 'y'))
button_doichieu = tk.Button(tool, 'Đối Chiếu DVC', '#3c5999', 'hand2', 'white', 12, doichieu, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_doichieu.place(250, 30, **('x', 'y'))
button_xlhs = tk.Button(tool, 'Ktra Hồ Sơ', '#3c5999', 'hand2', 'white', 12, check_c202a, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_xlhs.place(250, 60, **('x', 'y'))
label_tacgia = tk.Label(tool, 'Nguyễn Hữu Hải - hainh02@vst.gov.vn - Link Zalo', 'blue', 'hand2', font_info, **('text', 'foreground', 'cursor', 'font'))
label_tacgia.place(50, 95, 300, **('x', 'y', 'width'))
label_tacgia.bind('<Button-1>', open_website)
update_label()
x = label_tacgia.winfo_x()
move_label()
quangcao = ttk.LabelFrame(root, 'Tiện ích hỗ trợ bổ sung', 120, **('text', 'height'))
quangcao.pack('x', 1, 1, **('fill', 'padx', 'pady'))
label_bk09_excel = tk.Label(quangcao, 'Chuyển file PDF sang Excel:', 'blue', font_info, 'w', **('text', 'foreground', 'font', 'anchor'))
label_bk09_excel.place(1, 5, 340, **('x', 'y', 'width'))
button_chonfile = tk.Button(quangcao, '...', '#3c5999', 'hand2', 'white', 3, select_pdf, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_chonfile.place(235, 0, **('x', 'y'))
button_tracuu = tk.Button(quangcao, 'pdf to excel', '#3c5999', 'hand2', 'white', 10, convert_pdf, font_info, **('text', 'bg', 'cursor', 'foreground', 'width', 'command', 'font'))
button_tracuu.place(275, 0, **('x', 'y'))
label_status = tk.Label(quangcao, 'Chưa chọn file pdf:', 'black', font_info, 'w', **('text', 'foreground', 'font', 'anchor'))
label_status.place(1, 30, 340, **('x', 'y', 'width'))

def open_edvc_management():
    
    try:
        if os.name == 'nt':
            import ctypes
            hwnd = ctypes.windll.user32.FindWindowW(None, 'iDVC - Đồng bộ chứng từ (RQ + SQL)')
            if hwnd:
                ctypes.windll.user32.ShowWindow(hwnd, 9)
                ctypes.windll.user32.SetForegroundWindow(hwnd)
            return None
        if None:
            subprocess.Popen([
                sys.executable,
                '--idvc'], str(APP_DIR), **('cwd',))
        else:
            script = APP_DIR / 'edvc_gui.py'
            if not script.exists():
                messagebox.showerror('Quản lý DVC', f'''Không tìm thấy module: {script}''')
            return None
        None.Popen([
            sys.executable,
            str(script)], str(APP_DIR), **('cwd',))
    finally:
        pass
    except Exception:
        exc = None
        
        try:
            messagebox.showerror('Quản lý DVC', f'''Không mở được giao diện iDVC:\n{exc}''')
        finally:
            exc = None
            del exc
        exc = None
        del exc
        return None



button_edvc_management = tk.Button(quangcao, 'Quản lý và Đồng bộ dữ liệu DVC', '#3c5999', 'hand2', 'white', open_edvc_management, font_info, **('text', 'bg', 'cursor', 'foreground', 'command', 'font'))
button_edvc_management.place(1, 55, 350, 28, **('x', 'y', 'width', 'height'))
if __name__ == '__main__':
    root.after(1000, start_worker_delayed)
    root.after(2500, start_sla_auto_loop)
    root.mainloop()
