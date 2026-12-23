R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; P=$F/backtest/PRD-07
set -e
# workbook PRD-07 tiga bulan: bangun, hitung ulang, bandingkan dengan mesin dan dengan kunci hitung tangan
# selisih kunci yang diketahui (SELISIH.md no. 1): MK_ASET, MK_LIAB, TOTAL_ASET, TOTAL_LIAB Februari, pajak lebih bayar
python3 -I $F/mesin/hitung.py $P/paket $P/masukan /tmp/p07 > /dev/null
python3 bangun_excel.py $F/mesin $P/paket $P/masukan susunan_prd07.py p07x.xlsx p07x.json
python3 $R p07x.xlsx 180 | tr -d '\n'; echo
python3 banding.py p07x.xlsx p07x.json /tmp/p07/hasil.csv $P/kunci.csv
