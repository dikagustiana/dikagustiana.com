R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-16
set -e
# workbook PRD-16 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p16 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd16.py p16x.xlsx p16x.json
python3 $R p16x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p16x.xlsx p16x.json /tmp/p16/hasil.csv
