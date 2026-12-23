R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-66
set -e
# workbook PRD-66 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p66 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd66.py p66x.xlsx p66x.json
python3 $R p66x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p66x.xlsx p66x.json /tmp/p66/hasil.csv
