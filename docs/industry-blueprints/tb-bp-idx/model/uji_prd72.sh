R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-72
set -e
# workbook PRD-72 tiga bulan, dua engine E11+E5 (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p72 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd72.py p72x.xlsx p72x.json
python3 $R p72x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p72x.xlsx p72x.json /tmp/p72/hasil.csv
