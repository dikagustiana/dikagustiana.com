R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-24
set -e
# workbook PRD-24 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p24 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd24.py p24x.xlsx p24x.json
python3 $R p24x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p24x.xlsx p24x.json /tmp/p24/hasil.csv
