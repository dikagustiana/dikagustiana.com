R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-43
set -e
# workbook OPS-43 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o43 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops43.py o43x.xlsx o43x.json
python3 $R o43x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o43x.xlsx o43x.json /tmp/o43/hasil.csv
# cek per bulan di workbook: baris cek neraca (sheet Neraca) dan jumlah semua baris cek (sheet Cek), kolom E..G
# cek per bulan di workbook: baris cek neraca (sheet Neraca); jumlah baris cek HITUNGAN (sheet Cek); baris BATAS OPERASI dilaporkan terpisah (peringatan)
python3 - <<'PY'
import openpyxl
wb = openpyxl.load_workbook('o43x.xlsx', data_only=True); n = wb['Neraca']; c = wb['Cek']
rn = next(r for r in range(1, n.max_row + 1) if n.cell(r, 9).value == 'L1.91.NERACA')
rh = next(r for r in range(1, c.max_row + 1) if c.cell(r, 1).value == 'HITUNGAN')
hit = [r for r in range(rh + 1, c.max_row + 1) if str(c.cell(r, 9).value or '').startswith('L1.91.')]
bts = [r for r in range(5, rh) if str(c.cell(r, 9).value or '').startswith('L1.91.')]
for j, b in zip(range(5, 8), ('2027-01', '2027-02', '2027-03')):
    print(b, 'cek neraca', n.cell(rn, j).value, '| jumlah cek hitungan', sum(abs(c.cell(r, j).value or 0) for r in hit), '| peringatan batas operasi', sum(abs(c.cell(r, j).value or 0) for r in bts))
PY
