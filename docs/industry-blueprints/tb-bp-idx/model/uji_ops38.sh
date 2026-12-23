R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-38
set -e
# workbook OPS-38 tiga bulan (data REKAAN, tanpa kunci hitung tangan): bangun, hitung ulang, bandingkan dengan mesin
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o38 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops38.py o38x.xlsx o38x.json
python3 $R o38x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o38x.xlsx o38x.json /tmp/o38/hasil.csv
