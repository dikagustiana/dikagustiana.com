R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-26
set -e
# workbook PRD-26 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p26 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd26.py p26x.xlsx p26x.json
python3 $R p26x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p26x.xlsx p26x.json /tmp/p26/hasil.csv
