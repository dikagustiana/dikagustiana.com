R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-09
set -e
# workbook PRD-09 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p09 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd09.py p09x.xlsx p09x.json
python3 $R p09x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p09x.xlsx p09x.json /tmp/p09/hasil.csv
