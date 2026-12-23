R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-22
set -e
# workbook PRD-22 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p22 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd22.py p22x.xlsx p22x.json
python3 $R p22x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p22x.xlsx p22x.json /tmp/p22/hasil.csv
