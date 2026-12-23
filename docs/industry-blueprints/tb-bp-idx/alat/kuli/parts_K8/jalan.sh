#!/bin/bash
# usage: jalan.sh <parts...>   -> trial build (tanpa PETA) lalu validasi paket KODE
K=$1; shift
cd /home/claude/alat/kuli/parts_K8
cat "$@" > /tmp/k8_try.py
python3 - <<'P'
src=open('/home/claude/alat/kuli/parts_K8/p9.py',encoding='utf-8').read().split('# ======================= PETA')[0]
open('/tmp/k8_try.py','a',encoding='utf-8').write(src)
P
python3 -I /tmp/k8_try.py || exit 1
cd /home/claude/kerja
python3 -I /home/claude/alat/rakit_paket.py /home/claude/kerja/bp /home/claude/alat/data/list56.json $K /home/claude/kerja/paket/$K
python3 -I /home/claude/alat/periksa_bp.py /home/claude/kerja/paket/$K /home/claude/kerja/spec56.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt | grep -v "^INFO\|^baris\|^per tipe"
