R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-67
set -e
# workbook OPS-67 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o67 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops67.py o67x.xlsx o67x.json
python3 $R o67x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o67x.xlsx o67x.json /tmp/o67/hasil.csv $P/kunci.csv
