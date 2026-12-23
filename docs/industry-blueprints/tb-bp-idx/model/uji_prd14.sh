R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-14
set -e
# workbook PRD-14 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p14 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd14.py p14x.xlsx p14x.json
python3 $R p14x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p14x.xlsx p14x.json /tmp/p14/hasil.csv
