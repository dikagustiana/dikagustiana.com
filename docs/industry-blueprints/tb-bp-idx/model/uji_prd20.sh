R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-20
set -e
# workbook PRD-20 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p20 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd20.py p20x.xlsx p20x.json
python3 $R p20x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p20x.xlsx p20x.json /tmp/p20/hasil.csv
