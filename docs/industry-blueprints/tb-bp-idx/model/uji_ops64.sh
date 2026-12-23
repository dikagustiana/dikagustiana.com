R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-64
set -e
# workbook OPS-64 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o64 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops64.py o64x.xlsx o64x.json
python3 $R o64x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o64x.xlsx o64x.json /tmp/o64/hasil.csv $P/kunci.csv
