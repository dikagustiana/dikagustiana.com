R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-50
set -e
# workbook OPS-50 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin (paket ini tidak punya kunci hitung tangan)
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o50 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops50.py o50x.xlsx o50x.json
python3 $R o50x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o50x.xlsx o50x.json /tmp/o50/hasil.csv
