R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-54
set -e
# workbook OPS-54 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o54 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops54.py o54x.xlsx o54x.json
python3 $R o54x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o54x.xlsx o54x.json /tmp/o54/hasil.csv $P/kunci.csv
