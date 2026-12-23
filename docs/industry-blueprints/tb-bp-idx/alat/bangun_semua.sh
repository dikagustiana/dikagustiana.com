#!/bin/bash
# Bangun ulang seluruh registry dari sumber, lalu tambal, gabung spec, bersihkan peta, rakit, dan periksa semua paket.
set -e
cd /home/claude/kerja
python3 -I /home/claude/alat/bangun_registry.py bp > /dev/null
# putaran pertama: K1-K12 wajib lulus; skrip fase 5 (K13+) boleh gagal di sini karena sebagian membaca baris hasil tambal
for f in $(ls /home/claude/alat/kuli/bangun_K*.py | sort -V); do n=$(basename $f .py | sed 's/bangun_K//')
  if [ "$n" -ge 13 ]; then python3 -I $f > /dev/null 2>&1 || true; else python3 -I $f > /dev/null; fi
done
python3 -I /home/claude/alat/tambal_engine.py bp > /dev/null
# blok tambahan engine lama (fase 5); netral bila tidak diisi
for t in tambal_e2e3_blok tambal_e5_blok tambal_k20_blok; do
  [ -e /home/claude/alat/$t.py ] && python3 -I /home/claude/alat/$t.py bp > /dev/null
done
python3 -I /home/claude/alat/tambal_engine.py bp > /dev/null
# putaran kedua skrip kuli fase 5: sebagian membaca baris hasil tambal (mis. PORSI_BERSAMA engine lain)
for f in $(ls /home/claude/alat/kuli/bangun_K*.py | sort -V); do n=$(basename $f .py | sed 's/bangun_K//'); [ "$n" -ge 13 ] && python3 -I $f > /dev/null; done
python3 -I /home/claude/alat/tambal_engine.py bp > /dev/null
# blok ambang kapasitas (shift tambahan) E2 dan E3; netral bila tidak diisi; harus sesudah tambal_engine yang terakhir
python3 -I /home/claude/alat/tambal_kapasitas.py bp > /dev/null
# blok overhead yang mengikuti kegiatan (tarif per satuan basis pool); netral bila tidak diisi; sesudah tambal_kapasitas
python3 -I /home/claude/alat/tambal_gerak.py bp > /dev/null
# penjaga pembagi nol (kelas a: hasil nol; kelas b: sisa pool tanpa basis ke kapasitas menganggur); netral bila pembagi tidak nol; sesudah tambal_gerak
python3 -I /home/claude/alat/tambal_penjaga.py bp > /dev/null
# rute produk per stasiun/tahap, rendemen kosong E3 = penuh, kapasitas unit dengan shift tambahan; netral bila rute tidak diisi; sesudah tambal_penjaga
python3 -I /home/claude/alat/tambal_rute.py bp > /dev/null
# sisa celah paket kelima: jam orang dengan shift tambahan, tarif borongan per produk x stasiun/tahap, catatan rendemen lapis khusus; netral bila tidak diisi; sesudah tambal_rute
python3 -I /home/claude/alat/tambal_sisa.py bp > /dev/null
# OPS-33: peta produk gudang ke bahan dapur (PRODUK_ASAL) untuk kiriman dan harga transfer; netral bila tidak diisi; sesudah tambal_sisa
python3 -I /home/claude/alat/tambal_ops33.py bp > /dev/null
# sisa registry Fase 7 (BP-SKEMA §17): kebutuhan operator dengan shift tambahan, dan butir berikutnya; netral bila tidak diisi; sesudah tambal_ops33
python3 -I /home/claude/alat/tambal_sisa7.py bp > /dev/null
# revisi registry 10 tahap 1 (BP-SKEMA §18): perbaikan E8, E10, E12, dan akun perbaikan garansi; mengubah angka di paket yang kena; sesudah tambal_sisa7
python3 -I /home/claude/alat/tambal_revisi10.py bp peta > /dev/null
# revisi registry 10 tahap 2 (BP-SKEMA §19): E6, E7, dan lapis khusus E1; mengubah angka di paket yang kena; sesudah tambal_revisi10 (akun KAPITALISASI_BIAYA)
python3 -I /home/claude/alat/tambal_revisi10b.py bp peta > /dev/null
# revisi registry 11 tahap a (BP-SKEMA §20): sisa butir E1, E3, E5, E6, E7, E12 dan lapis khusus; mengubah angka di paket yang kena; sesudah tambal_revisi10b
python3 -I /home/claude/alat/tambal_revisi11.py bp peta > /dev/null
# revisi registry 11 tahap b (BP-SKEMA §21): akun lawan di TB untuk E2, E3, E4, E5, E11; angka laporan tetap; sesudah tambal_revisi11
python3 -I /home/claude/alat/tambal_revisi11b.py bp > /dev/null
python3 -I /home/claude/alat/gabung_spec.py spec56.json idx/spec /home/claude/alat/data/list56.json idx/PETA-IDX-IC.csv spec-induk.json /home/claude/specs56/list-induk.json
python3 -I /home/claude/alat/bersihkan_peta.py peta > /dev/null
# metadata pemilik dan jenis_link di semua registry (tanpa mengubah hitungan); butuh spec-induk.json
python3 -I /home/claude/alat/tambah_meta.py bp spec-induk.json > /dev/null
bash /home/claude/alat/cek_semua.sh
