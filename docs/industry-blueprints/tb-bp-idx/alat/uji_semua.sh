#!/bin/bash
# Uji neraca skalar dan beda_awal kurs untuk semua paket hasil rakit.
cd /home/claude
for d in kerja/paket/*/; do k=$(basename $d)
  n=$(python3 -I kerja/uji/neraca_skalar.py $d | python3 -I -c "import sys,re,ast; l=sys.stdin.read(); v=[abs(float(x)) for x in ast.literal_eval(re.search(r'\[.*\]',l).group(0))]; print('ok' if max(v)<1e-6 else 'TIDAK_SEIMBANG')")
  b=$(python3 -I kerja/uji/beda_awal.py $d L1.1.KURS | tail -1)
  echo "$k $n $b"
done
# uji multi-periode isian lebar (syarat terima sejak P7)
python3 -I kerja/uji/multi_lebar.py kerja/paket/*/
