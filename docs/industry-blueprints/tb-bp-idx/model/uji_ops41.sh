R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-41
set -e
# workbook OPS-41 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o41 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops41.py o41x.xlsx o41x.json
python3 $R o41x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o41x.xlsx o41x.json /tmp/o41/hasil.csv $P/kunci.csv
