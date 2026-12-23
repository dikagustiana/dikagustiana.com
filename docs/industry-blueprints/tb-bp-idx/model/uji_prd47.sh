R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-47
set -e
# workbook PRD-47 tiga bulan, dua engine (plant E2 + kontrak pasang E7; data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p47 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd47.py p47x.xlsx p47x.json
python3 $R p47x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p47x.xlsx p47x.json /tmp/p47/hasil.csv
# per bulan: cek neraca dan jumlah baris HITUNGAN nol; galat mesin yang tampil di workbook
python3 - <<'PY'
import json, csv, openpyxl
wb = openpyxl.load_workbook('p47x.xlsx', data_only=True); P = json.load(open('p47x.json')); ws = wb['Cek']
h = [r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == 'HITUNGAN'][0]
akhir = [r for r in range(h, ws.max_row + 1) if ws.cell(r, 1).value == 'Cek neraca'][0]
bulan = [[ws.cell(r, c).value or 0 for r in range(h + 1, akhir) if ws.cell(r, 1).value] for c in (5, 6, 7)]
rn = P['L1.91.NERACA|'][1]; ner = [wb['Neraca'].cell(rn, c).value for c in (5, 6, 7)]
galat = {r['id'] for r in csv.DictReader(open('/tmp/p47/galat.csv')) if r['jenis'] == 'galat'}
print('cek neraca per bulan', ner, '| jumlah cek HITUNGAN per bulan', [sum(abs(v) for v in b) for b in bulan],
      '| galat mesin', len(galat), '| galat tampil', sorted({k.split('|')[0] for k in P} & galat))
PY
