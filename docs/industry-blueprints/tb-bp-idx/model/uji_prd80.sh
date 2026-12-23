R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-80
set -e
# workbook PRD-80 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p80 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd80.py p80x.xlsx p80x.json
python3 $R p80x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p80x.xlsx p80x.json /tmp/p80/hasil.csv
