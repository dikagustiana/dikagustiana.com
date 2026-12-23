R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-59
set -e
# workbook PRD-59 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p59 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd59.py p59x.xlsx p59x.json
python3 $R p59x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p59x.xlsx p59x.json /tmp/p59/hasil.csv
