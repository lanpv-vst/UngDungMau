# Source Generated with Decompyle++
# File: edvc_db.pyc (Python 3.9)

__doc__ = 'Kho dữ liệu SQLite cho eDVC Historical Sync (bản Python, thay SQL Server).\n\nSchema bám theo DatabaseHelper.cs / GiayRutDuToanParser.cs / UyNhiemChiParser.cs\nnhưng rút gọn cho nhẹ (dùng TEXT/INTEGER, không cần NVARCHAR/DATETIME).\n\nBảng chính:\n  ho_so, chi_tiet_ho_so,\n  giay_rut_du_toan, giay_rut_du_toan_chi_tiet,\n  uy_nhiem_chi, uy_nhiem_chi_chi_tiet,\n  danh_muc_dv_qhns, danh_muc_hop_dong, dm_ma_nh,\n  danh_muc_ndkt, danh_muc_chuong            (phục vụ validate MLNS)\n\nGhi chú nhẹ nhàng & hiệu quả:\n  - PRAGMA journal_mode=WAL (đọc/ghi song song, ít lock)\n  - PRAGMA foreign_keys=ON (xoá theo cascade)\n  - Index trên MaHoSo, SoChungTu/SoUyNhiem, HopDongQuyetDinh\n  - Amount cột chi tiết lưu INTEGER (VND), header tổng lưu TEXT giữ định dạng gốc.\n'
from __future__ import annotations
import sqlite3
import threading
import re
import unicodedata
from datetime import date, datetime
from pathlib import Path
from typing import Iterable, Optional
# WARNING: Decompyle incomplete
