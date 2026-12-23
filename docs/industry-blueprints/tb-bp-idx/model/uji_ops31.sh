R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/OPS-31
set -e
# workbook OPS-31 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/o31 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_ops31.py o31x.xlsx o31x.json
python3 $R o31x.xlsx 180 | tr -d '\n'; echo
python3 banding.py o31x.xlsx o31x.json /tmp/o31/hasil.csv $P/kunci.csv
