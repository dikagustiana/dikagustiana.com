R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-45
set -e
# workbook PRD-45 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p45 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd45.py p45x.xlsx p45x.json
python3 $R p45x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p45x.xlsx p45x.json /tmp/p45/hasil.csv
