R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-42
set -e
# workbook OPS-42 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o42 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops42.py o42x.xlsx o42x.json
python3 $R o42x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o42x.xlsx o42x.json /tmp/o42/hasil.csv
