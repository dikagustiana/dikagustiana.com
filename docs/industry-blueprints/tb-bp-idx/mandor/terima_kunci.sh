#!/bin/bash
# Mandor: terima kunci satu paket. Pakai: terima_kunci.sh <KODE>
K=$1; cd /home/claude/backtest
[ -f $K/kunci.csv ] || { echo "$K: kunci.csv belum ada"; exit 1; }
echo "$K md5 kunci $(md5sum $K/kunci.csv | cut -c1-8) rinci $(md5sum $K/kunci_rinci.csv 2>/dev/null | cut -c1-8) baris $(wc -l < $K/kunci.csv)"
python3 -I ../mesin/hitung.py $K/paket $K/masukan $K/keluaran > /tmp/tk_$K.log 2>&1 || { echo "mesin gagal"; tail -3 /tmp/tk_$K.log; }
python3 -I bandingkan.py $K | tail -1
[ -f $K/kunci_rinci.csv ] && python3 -I banding_rinci.py $K 2>&1 | tail -1
[ -f $K/MUTASI.csv ] || { [ -f $K/tertutup/MUTASI.csv ] && cp $K/tertutup/MUTASI.csv $K/MUTASI.csv; }
[ -f $K/MUTASI.csv ] && python3 -I uji_mutasi_kunci.py $K 2>&1 | tail -1
