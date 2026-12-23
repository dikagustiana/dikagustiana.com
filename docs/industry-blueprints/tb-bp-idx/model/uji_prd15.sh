R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-15
set -e
# workbook PRD-15 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p15 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd15.py p15x.xlsx p15x.json
python3 $R p15x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p15x.xlsx p15x.json /tmp/p15/hasil.csv
