# KARTU K10: sub-industri multi-engine (putaran 2)

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: buat lapis 3 dan PETA untuk PRD-08, PRD-09, PRD-10. Engine-nya mengikuti kolom engine di `/home/claude/specs56/list56.json` dan sudah ada semua di `/home/claude/kerja/bp/registry-L2-E*.csv`. Rakit paket akan menggabungkan engine-engine itu otomatis.

Aturan tambahan untuk multi-engine:
- **Jangan menulis atau mengubah engine apa pun.** Kekurangan engine ditulis sebagai kandidat naik lapis.
- Setiap aliran uang (produk, layanan, atau tahap) dimiliki tepat satu engine. Tentukan pembagiannya di catatan baris DIMENSI lapis 3. Contoh: tahap pemeliharaan di E4, pengolahan di E3. Anggota dimensi engine yang tidak memiliki aliran itu dibiarkan kosong, supaya pendapatan, beban pokok, dan persediaan tidak terhitung dua kali.
- Kalau output satu engine menjadi input engine lain (mis. hasil panen menjadi bahan olahan), modelkan lewat baris lapis 3 yang mengisi harga transfer atau bahan engine penerima. Tambahkan CEK bahwa kuantitas keluar = kuantitas masuk.
- Simpan berkas kerja di `/home/claude/alat/kuli/K10/`, bukan folder bersama.
- Skrip: `/home/claude/alat/kuli/bangun_K10.py`. Hasil akhir: `/home/claude/kerja/hasil-K10.zip`.

Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tanpa OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
