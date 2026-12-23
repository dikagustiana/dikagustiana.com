R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-08
set -e
# workbook PRD-08 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p08 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd08.py p08x.xlsx p08x.json
python3 $R p08x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p08x.xlsx p08x.json /tmp/p08/hasil.csv
