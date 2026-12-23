R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-68
set -e
# workbook OPS-68 tiga bulan, dua engine E8+E12 (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o68 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops68.py o68x.xlsx o68x.json
python3 $R o68x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o68x.xlsx o68x.json /tmp/o68/hasil.csv
