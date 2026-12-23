# KARTU R17: lapis 3 OPS-33 dan OPS-39 (milik K12)
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K12.py. Engine jangan diubah.

1. **Wajib (OPS-33):** `CEK_KAP_KURSI` selalu nol, karena sel berpengisi tunggal. Ganti dengan pembanding nyata, mis. kursi terjual menurut POS lawan model.
2. **Wajib (OPS-33):** nilai transfer bahan E1 ke dapur E2 belum dijaga. Sisi jual memakai skenario harga, sisi beli memakai skenario bahan. Tambahkan CEK nilai Rp: pendapatan internal E1 (`IF_PDPT_INTERNAL`) lawan pembelian bahan dari gudang di E2. Tulis di catatan bahwa skenario harga kanal internal harus sama dengan skenario bahan.
3. **Sebaiknya (OPS-33):** `KOMISI_PLATFORM` masuk BEBAN_JUAL_LAIN, sementara L1.8.KOMISI terbuka. Pilih satu jalur.
4. **Sebaiknya (OPS-39):** kargo pelanggan (`M3_KONSOL → E1.VOL_PESAN`) dijadikan produk persediaan, sehingga akun penjualan dan persediaan barang dagang ikut terbawa. Pastikan harga, saldo persediaan, dan pendapatan E1 untuk produk itu nol, dengan catatan bahwa hanya pool gudang yang dipakai. Kalau tidak bisa tanpa mengubah engine, tulis kandidat naik lapis (jasa gudang tanpa kepemilikan barang).

Selesai bila OPS-33, OPS-39, dan OPS-42 lulus dengan 0 gagal. Hasil: hasil-R17.zip dan laporan.
