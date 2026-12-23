R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-17
set -e
# workbook PRD-17 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p17 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd17.py p17x.xlsx p17x.json
python3 $R p17x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p17x.xlsx p17x.json /tmp/p17/hasil.csv
