R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-01
set -e
# workbook PRD-01 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o01 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd01.py p01x.xlsx p01x.json
python3 $R p01x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p01x.xlsx p01x.json /tmp/o01/hasil.csv $P/kunci.csv
