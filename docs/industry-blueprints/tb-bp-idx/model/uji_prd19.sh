R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-19
set -e
# workbook PRD-19 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p19 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd19.py p19x.xlsx p19x.json
python3 $R p19x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p19x.xlsx p19x.json /tmp/p19/hasil.csv
