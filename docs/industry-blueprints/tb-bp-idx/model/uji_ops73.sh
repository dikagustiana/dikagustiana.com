R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-73
set -e
# workbook OPS-73 tiga bulan, dua engine E12 + E10 (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o73 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops73.py o73x.xlsx o73x.json
python3 $R o73x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o73x.xlsx o73x.json /tmp/o73/hasil.csv
# cek per bulan di workbook: baris cek neraca (sheet Neraca); jumlah baris cek HITUNGAN (sheet Cek); baris BATAS OPERASI dilaporkan terpisah (peringatan)
python3 - <<'PY'
import openpyxl
wb = openpyxl.load_workbook('o73x.xlsx', data_only=True); n = wb['Neraca']; c = wb['Cek']
rn = next(r for r in range(1, n.max_row + 1) if n.cell(r, 9).value == 'L1.91.NERACA')
rh = next(r for r in range(1, c.max_row + 1) if c.cell(r, 1).value == 'HITUNGAN')
rj = next(r for r in range(1, c.max_row + 1) if c.cell(r, 1).value == 'Jumlah cek')
hit = [r for r in range(rh + 1, c.max_row + 1) if str(c.cell(r, 9).value or '').startswith('L1.91.')]
bts = [r for r in range(5, rh) if str(c.cell(r, 9).value or '').startswith('L1.91.')]
for j, b in zip(range(5, 8), ('2027-01', '2027-02', '2027-03')):
    print(b, 'cek neraca', n.cell(rn, j).value, '| jumlah cek hitungan', sum(abs(c.cell(r, j).value or 0) for r in hit),
          '| peringatan batas operasi', sum(abs(c.cell(r, j).value or 0) for r in bts))
tetap = [c.cell(r, 9).value for r in hit if c.cell(r, 4).value not in (None, '')]
print('Jumlah cek (sheet Cek, semua bulan):', c.cell(rj, 4).value, '| baris cek tetap (ikut Jumlah cek lewat kolom D, MM.ringkas_cek):', tetap)
PY
