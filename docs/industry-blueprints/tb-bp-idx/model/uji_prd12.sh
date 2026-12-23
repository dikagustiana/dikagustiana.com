R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-12
set -e
# workbook PRD-12 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p12 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd12.py p12x.xlsx p12x.json
python3 $R p12x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p12x.xlsx p12x.json /tmp/p12/hasil.csv
# cek neraca dan jumlah cek per bulan di workbook (sesudah hitung ulang)
python3 - <<'PY'
import openpyxl, json
v = lambda x: x if isinstance(x, (int, float)) else 0
wb = openpyxl.load_workbook('p12x.xlsx', data_only=True); P = json.load(open('p12x.json'))
sh, rn, _ = P['L1.91.NERACA|']; ws = wb['Cek']
r0 = next(r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == 'HITUNGAN'); r1 = next(r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == 'Cek neraca')
bt = [r for r in range(1, r0) if ws.cell(r, 3).value is not None]
for j, t in enumerate(['2027-01', '2027-02', '2027-03']):
    n = wb[sh].cell(rn, 5 + j).value; h = sum(abs(v(ws.cell(r, 5 + j).value)) for r in range(r0 + 1, r1)); b = sum(abs(v(ws.cell(r, 5 + j).value)) for r in bt)
    print(f'workbook {t}: cek neraca {n} | jumlah cek hitungan {h} | batas operasi {b}')
PY
