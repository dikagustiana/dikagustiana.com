cd /home/claude
python3 -I alat/kuli/bangun_K11.py >/dev/null || exit 1
for k in "$@"; do python3 -I alat/rakit_paket.py kerja/bp alat/data/list56.json $k kerja/paket/$k >/dev/null && python3 -I alat/periksa_bp.py kerja/paket/$k kerja/spec56.json alat/scan.json alat/larangan.txt | grep -v "^baris\|^per tipe" | cut -c1-260; done
