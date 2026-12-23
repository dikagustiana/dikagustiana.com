R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-57
set -e
# workbook PRD-57 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p57 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd57.py p57x.xlsx p57x.json
python3 $R p57x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p57x.xlsx p57x.json /tmp/p57/hasil.csv
