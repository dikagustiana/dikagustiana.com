#!/bin/bash
# Buat PETA otomatis hanya untuk paket yang belum punya PETA di kerja/peta (tidak menimpa hasil tinjauan kuli).
cd /home/claude
rm -rf /tmp/peta_otomatis && mkdir -p /tmp/peta_otomatis
python3 -I alat/petakan.py kerja/spec-induk.json specs56/list-induk.json kerja/bp /tmp/peta_otomatis > /dev/null
for f in /tmp/peta_otomatis/PETA-*.csv; do b=$(basename $f); case $b in PETA-56-ringkas.csv) continue;; esac; [ -e kerja/peta/$b ] || { cp $f kerja/peta/$b; echo "baru: $b"; }; done
