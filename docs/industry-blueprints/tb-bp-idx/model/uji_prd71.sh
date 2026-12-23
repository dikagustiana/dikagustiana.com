R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-71
set -e
# workbook PRD-71 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p71 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd71.py p71x.xlsx p71x.json
python3 $R p71x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p71x.xlsx p71x.json /tmp/p71/hasil.csv
