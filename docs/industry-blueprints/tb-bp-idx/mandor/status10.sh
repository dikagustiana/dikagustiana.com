#!/bin/bash
# Mandor: status paket kerja 10 (mandor/antre10.txt). K = REVISI-10-KEBIJAKAN ada, U = CATATAN-PENYUSUN memuat "Revisi 10", S = diterima ulang; menit sejak berkas terakhir berubah
cd /home/claude/backtest; now=$(date +%s)
grep -v '^#' ../mandor/antre10.txt | while read k tahap jenis; do
  [ -z "$k" ] && continue
  s=$(echo $k | tr 'A-Z' 'a-z' | tr -d '-')
  kb=$([ -f $k/REVISI-10-KEBIJAKAN.md ] && echo K || echo -)
  ku=$(grep -qi 'revisi 10' $k/CATATAN-PENYUSUN.md 2>/dev/null && echo U || echo -)
  se=$([ -f $k/SELISIH-SEBELUM-REVISI-10.md ] && echo S || echo -)
  t=$(find $k ../skenario_$s -type f -not -path '*/keluaran/*' -not -path '*/paket/*' -printf '%T@\n' 2>/dev/null | sort -n | tail -1 | cut -d. -f1)
  echo "$k $kb$ku$se $(( (now - t) / 60 ))m"
done | tr '\n' ';'; echo
