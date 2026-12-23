R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-53
set -e
# workbook OPS-53 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tidak punya kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o53 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops53.py o53x.xlsx o53x.json
python3 $R o53x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o53x.xlsx o53x.json /tmp/o53/hasil.csv
