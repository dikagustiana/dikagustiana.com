#!/bin/bash
# pakai: siap_paket.sh <KODE> <ENGINE> <KODE_POLA>
K=$1; E=$2; P=$3; k=$(echo $K | tr 'A-Z' 'a-z' | tr -d '-'); aw=$(echo $k | sed 's/prd/p/; s/ops/o/')
cd /home/claude && python3 -I alat/siapkan_backtest.py $K $E | tail -1 && mkdir -p skenario_$k && python3 tugas/buat.py paket $K $E "-" "-" $P $aw
[ "$P" = "PRD-03" ] && sed -i 's/uji_prd03\.sh/uji.sh/g; s/uji_ubah_prd03\.py/uji_ubah.py/g' tugas/paket-$K.md
