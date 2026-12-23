R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-11
set -e
# workbook PRD-11 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p11 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd11.py p11x.xlsx p11x.json
python3 $R p11x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p11x.xlsx p11x.json /tmp/p11/hasil.csv
