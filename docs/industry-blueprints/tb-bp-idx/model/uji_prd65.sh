R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-65
set -e
# workbook PRD-65 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p65 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd65.py p65x.xlsx p65x.json
python3 $R p65x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p65x.xlsx p65x.json /tmp/p65/hasil.csv
