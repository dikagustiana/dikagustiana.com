#!/bin/bash
# Mandor: jalankan semua uji workbook dan ringkas satu baris per paket. Keluaran: /tmp/uji_wb.txt
# Semua uji_*.sh ikut otomatis, termasuk uji_ops33.sh (tiga engine E2 + E5 + E1, sejak paket kerja "OPS-33 bisa dihitung").
cd /home/claude/model; : > /tmp/uji_wb.txt
for s in uji.sh uji_*.sh; do
  [ "$s" = "uji_semua_workbook.sh" ] && continue
  o=$(bash $s 2>&1)
  g=$(echo "$o" | grep -o '"total_errors": [0-9]*' | tr -d '"' | tr '\n' ' ')
  m=$(echo "$o" | grep '^mesin' | sed 's/ |.*//' | tr '\n' ';')
  k=$(echo "$o" | grep '^kunci' | sed 's/ |.*//' | tr '\n' ';')
  echo "$s | $g| $m | $k" | tee -a /tmp/uji_wb.txt
done
