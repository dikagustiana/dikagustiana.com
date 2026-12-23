#!/bin/bash
# rakit dan periksa semua paket; cetak kode dan jumlah gagal
cd /home/claude
for k in $(ls kerja/bp/registry-L3-*.csv | sed 's/.*registry-L3-//; s/.csv//'); do
  python3 -I alat/rakit_paket.py kerja/bp specs56/list-induk.json $k kerja/paket/$k >/dev/null
  n=$(python3 -I alat/periksa_bp.py kerja/paket/$k kerja/spec-induk.json alat/scan.json alat/larangan.txt | grep -c '^GAGAL')
  echo "$k $n"
done
