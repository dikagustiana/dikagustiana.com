R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-04
set -e
# workbook PRD-04 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p04 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd04.py p04x.xlsx p04x.json
python3 $R p04x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p04x.xlsx p04x.json /tmp/p04/hasil.csv
