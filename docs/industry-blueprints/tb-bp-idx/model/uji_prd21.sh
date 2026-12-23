R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-21
set -e
# workbook PRD-21 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p21 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd21.py p21x.xlsx p21x.json
python3 $R p21x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p21x.xlsx p21x.json /tmp/p21/hasil.csv
