R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-18
set -e
# workbook PRD-18 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p18 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd18.py p18x.xlsx p18x.json
python3 $R p18x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p18x.xlsx p18x.json /tmp/p18/hasil.csv
