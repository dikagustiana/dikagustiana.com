R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-61
set -e
# workbook PRD-61 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tanpa kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p61 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd61.py p61x.xlsx p61x.json
python3 $R p61x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p61x.xlsx p61x.json /tmp/p61/hasil.csv
