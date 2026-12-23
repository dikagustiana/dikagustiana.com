R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude
set -e
# keluaran mesin pembanding dibangkitkan di sini supaya uji ini berdiri sendiri
mkdir -p /tmp/o; python3 -I $F/mesin/hitung.py $F/backtest/PRD-03/paket m12 k12 > /dev/null; python3 -I $F/mesin/hitung.py $F/backtest/PRD-03/paket $F/backtest/PRD-03/masukan /tmp/o > /dev/null
bash bangun.sh m12 m12x; VERSI3=1 bash bangun.sh $F/backtest/PRD-03/masukan m3x
python3 $R m12x.xlsx 180 | tr -d '\n'; python3 $R m3x.xlsx 180| tr -d '\n'; echo
python3 banding.py m12x.xlsx m12x.json k12/hasil.csv; python3 banding.py m3x.xlsx m3x.json /tmp/o/hasil.csv $F/backtest/PRD-03/kunci.csv
