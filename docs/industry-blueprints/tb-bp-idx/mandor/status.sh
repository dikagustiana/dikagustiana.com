#!/bin/bash
# Mandor: status 36 paket sisa. Kolom: kebijakan selesai (CATATAN-PENULIS), kunci selesai (CATATAN-PENYUSUN), diterima (SELISIH), berkas terakhir berubah (menit lalu)
cd /home/claude/backtest; now=$(date +%s)
for k in PRD-47 PRD-59 PRD-60 PRD-80 PRD-77 PRD-13 $(awk '$1 ~ /^OPS/ {print $1}' ../mandor/antre.txt); do
  s=$(echo $k | tr 'A-Z' 'a-z' | tr -d '-')
  kb=$([ -f $k/tertutup/CATATAN-PENULIS.md ] && echo K || { [ -d $k/tertutup ] && echo k || echo -; })
  ku=$([ -f $k/CATATAN-PENYUSUN.md ] && echo U || { [ -d ../skenario_$s/kunci ] && echo u || echo -; })
  se=$([ -f $k/SELISIH.md ] && echo S || echo -)
  [ "$kb$ku$se" = "---" ] && [ "$1" != "-a" ] && continue
  t=$(find $k ../skenario_$s -type f -not -path '*/keluaran/*' -printf '%T@\n' 2>/dev/null | sort -n | tail -1 | cut -d. -f1)
  echo "$k $kb$ku$se $(( (now - t) / 60 ))m"
done | tr '\n' ';'; echo
