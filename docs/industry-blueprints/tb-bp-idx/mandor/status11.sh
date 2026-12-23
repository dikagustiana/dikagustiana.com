#!/bin/bash
# Mandor: status paket kerja 11 (mandor/antre11.txt). K = REVISI-11-KEBIJAKAN ada, U = CATATAN-PENYUSUN memuat "Revisi 11", S = diterima ulang; menit sejak berkas terakhir berubah
cd /home/claude/backtest; now=$(date +%s)
grep -v '^#' ../mandor/antre11.txt | while read k tahap jenis; do
  [ -z "$k" ] && continue
  s=$(echo $k | tr 'A-Z' 'a-z' | tr -d '-')
  kb=$([ -f $k/REVISI-11-KEBIJAKAN.md ] && echo K || echo -)
  ku=$(grep -qi 'revisi 11' $k/CATATAN-PENYUSUN.md 2>/dev/null && echo U || echo -)
  se=$([ -f $k/SELISIH-SEBELUM-REVISI-11.md ] && echo S || echo -)
  t=$(find $k ../skenario_$s -type f -not -path '*/keluaran/*' -not -path '*/paket/*' -printf '%T@\n' 2>/dev/null | sort -n | tail -1 | cut -d. -f1)
  echo "$k $kb$ku$se $(( (now - t) / 60 ))m"
done | tr '\n' ';'; echo
