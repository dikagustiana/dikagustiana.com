"""Pembaca nilai tersimpan workbook model/o74x.xlsx (hasil hitung ulang LibreOffice, sama dengan mesin sel demi sel menurut CATATAN-PAKET).
Hanya membaca; mesin hitung tidak dijalankan. W('L2.E10.IDLE') -> [Jan, Feb, Mar]; W('L2.E10.PEL_TAGIH', 'o=..|c=..')."""
import json, openpyxl
_M = json.load(open('/home/claude/model/o74x.json', encoding='utf-8'))
_WB = openpyxl.load_workbook('/home/claude/model/o74x.xlsx', data_only=True)
def W(i, idx=''):
    k = i + '|' + idx
    if k not in _M:
        cand = [x for x in _M if x.startswith(i + '|')]
        if not cand: raise KeyError(f'{k} tidak ada di workbook')
        return [0, 0, 0]  # baris statis nol tidak ditampilkan pembangkit
    sh, row, jenis = _M[k]; ws = _WB[sh]
    if jenis == 'bulan': return [ws.cell(row, c).value or 0 for c in (5, 6, 7)]
    v = ws.cell(row, 4).value or 0; return [v, v, v]
def ada(i): return [x for x in _M if x.startswith(i + '|')]
