R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-06
set -e
# workbook PRD-06 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p06 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd06.py p06x.xlsx p06x.json
python3 $R p06x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p06x.xlsx p06x.json /tmp/p06/hasil.csv
