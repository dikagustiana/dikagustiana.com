R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-60
set -e
# workbook PRD-60 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p60 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd60.py p60x.xlsx p60x.json
python3 $R p60x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p60x.xlsx p60x.json /tmp/p60/hasil.csv
# per bulan: cek neraca dan setiap baris HITUNGAN nol; pos memo yang galat di mesin tidak tampil
python3 - <<'PY'
import json, csv, openpyxl
wb = openpyxl.load_workbook('p60x.xlsx', data_only=True); P = json.load(open('p60x.json')); ws = wb['Cek']
rows = [r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == 'HITUNGAN']
h = rows[0]; akhir = [r for r in range(h, ws.max_row + 1) if ws.cell(r, 1).value == 'Cek neraca'][0]
bulan = [[ws.cell(r, c).value or 0 for r in range(h + 1, akhir) if ws.cell(r, 1).value] for c in (5, 6, 7)]
rn = P['L1.91.NERACA|'][1]; ner = [wb['Neraca'].cell(rn, c).value for c in (5, 6, 7)]
galat = {r['id'] for r in csv.DictReader(open('/tmp/p60/galat.csv')) if r['jenis'] == 'galat'}
tampil = sorted({k.split('|')[0] for k in P} & galat)
print('cek neraca per bulan', ner, '| jumlah cek HITUNGAN per bulan', [sum(abs(v) for v in b) for b in bulan], '| pos galat tampil', tampil)
PY
