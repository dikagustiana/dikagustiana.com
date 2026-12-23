R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-49
set -e
# workbook OPS-49 tiga bulan, dua engine E5+E8 (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o49 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops49.py o49x.xlsx o49x.json
python3 $R o49x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o49x.xlsx o49x.json /tmp/o49/hasil.csv
