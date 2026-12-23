R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-25
set -e
# workbook PRD-25 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p25 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd25.py p25x.xlsx p25x.json
python3 $R p25x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p25x.xlsx p25x.json /tmp/p25/hasil.csv
