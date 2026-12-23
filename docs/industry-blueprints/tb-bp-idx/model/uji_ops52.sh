R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-52
set -e
# workbook OPS-52 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tidak punya kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o52 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops52.py o52x.xlsx o52x.json
python3 $R o52x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o52x.xlsx o52x.json /tmp/o52/hasil.csv
