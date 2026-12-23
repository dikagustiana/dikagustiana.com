R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-13
set -e
# workbook PRD-13 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p13 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd13.py p13x.xlsx p13x.json
python3 $R p13x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p13x.xlsx p13x.json /tmp/p13/hasil.csv
# cek per bulan di workbook: baris cek neraca (sheet Neraca) dan jumlah semua baris cek (sheet Cek), kolom E..G
python3 - <<'PY'
import openpyxl
wb = openpyxl.load_workbook('p13x.xlsx', data_only=True); n = wb['Neraca']; c = wb['Cek']
rn = next(r for r in range(1, n.max_row + 1) if n.cell(r, 9).value == 'L1.91.NERACA')
for j, b in zip(range(5, 8), ('2027-01', '2027-02', '2027-03')):
    jum = sum(abs(c.cell(r, j).value or 0) for r in range(5, c.max_row + 1) if str(c.cell(r, 9).value or '').startswith('L1.91.'))
    print(b, 'cek neraca', n.cell(rn, j).value, '| jumlah cek', jum)
PY
