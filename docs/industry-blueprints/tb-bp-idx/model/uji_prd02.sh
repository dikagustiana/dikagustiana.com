R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-02
set -e
# workbook PRD-02 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p02 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd02.py p02x.xlsx p02x.json
python3 $R p02x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p02x.xlsx p02x.json /tmp/p02/hasil.csv
