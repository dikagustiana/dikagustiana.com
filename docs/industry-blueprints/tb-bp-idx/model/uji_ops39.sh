R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-39
set -e
# workbook OPS-39 tiga bulan, dua engine (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o39 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops39.py o39x.xlsx o39x.json
python3 $R o39x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o39x.xlsx o39x.json /tmp/o39/hasil.csv
