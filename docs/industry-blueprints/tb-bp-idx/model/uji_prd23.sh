R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-23
set -e
# workbook PRD-23 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p23 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd23.py p23x.xlsx p23x.json
python3 $R p23x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p23x.xlsx p23x.json /tmp/p23/hasil.csv
