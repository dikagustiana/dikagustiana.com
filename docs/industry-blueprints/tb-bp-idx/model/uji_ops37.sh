R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-37
set -e
# workbook OPS-37 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tidak punya kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o37 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops37.py o37x.xlsx o37x.json
python3 $R o37x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o37x.xlsx o37x.json /tmp/o37/hasil.csv
