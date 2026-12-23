#!/bin/bash
# Mandor: rangkaian pemeriksaan akhir kerja 11. Keluaran ringkas ke stdout; rincian di /tmp/akhir11_*.txt, /tmp/sapu11.txt, /tmp/uji_wb.txt
cd /home/claude
echo "== tunggu penerimaan yang masih jalan"; while pgrep -f "terima11.py|cek_kebijakan.py" > /dev/null; do sleep 15; done; date -u +%H:%M
echo "== bangun 1"; bash alat/bangun_semua.sh > /tmp/akhir11_b1.txt 2>&1; echo "rc=$?"; md5sum kerja/bp/*.csv | md5sum
echo "== bangun 2"; bash alat/bangun_semua.sh > /tmp/akhir11_b2.txt 2>&1; echo "rc=$?"; md5sum kerja/bp/*.csv | md5sum
echo "paket lulus cek: $(grep -c -E '^(PRD|OPS)-[0-9]+ 0$' /tmp/akhir11_b2.txt) dari 80"
n=0; for K in $(ls kerja/paket); do diff -rq kerja/paket/$K backtest/$K/paket > /dev/null || n=$((n+1)); done; echo "paket backtest yang beda dari kerja/paket: $n"
echo "== rakitan kebijakan"; python3 -I alat/cek_rakitan.py 2>&1 | tail -3
echo "== sapu akhir 80 paket"; python3 -I mandor/sapu_akhir.py > /tmp/sapu11.txt 2>&1; tail -3 /tmp/sapu11.txt; date -u +%H:%M
echo "== regresi workbook penuh"; bash model/uji_semua_workbook.sh > /tmp/akhir11_wb.log 2>&1; echo "baris uji: $(wc -l < /tmp/uji_wb.txt)"; date -u +%H:%M
echo "== selesai"
