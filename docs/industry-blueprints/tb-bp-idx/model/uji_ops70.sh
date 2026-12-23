R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-70
set -e
# workbook OPS-70 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o70 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops70.py o70x.xlsx o70x.json
python3 $R o70x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o70x.xlsx o70x.json /tmp/o70/hasil.csv
