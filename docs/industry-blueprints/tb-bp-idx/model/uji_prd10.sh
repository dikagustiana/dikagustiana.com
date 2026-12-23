R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-10
set -e
# workbook PRD-10 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p10 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd10.py p10x.xlsx p10x.json
python3 $R p10x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p10x.xlsx p10x.json /tmp/p10/hasil.csv
