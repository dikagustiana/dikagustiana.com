# Catatan penulis kebijakan PRD-01 (tertutup bagi penyusun kunci)

Paket ini semula tidak punya folder `tertutup/`; dibuat pada revisi 11. `MUTASI.csv` disalin dari akar paket lalu ditambah di sini; berkas di akar tidak diubah.

## Revisi 11 (jenis `tb`)

- **Berubah:** K-17, K-34, dan bagian O, subbagian baru "Isi akun TB: biaya konversi yang diserap dan hubungan kontrol". KEBIJAKAN lama disimpan di `tertutup/KEBIJAKAN-sebelum-revisi11.md`.
- **Rakitan:** KEBIJAKAN disunting langsung; paket ini tidak punya perakit.
- **Pos rinci:** tetap (31 baris, semua id masih dihitung mesin).
- **Mutasi:** semua mutasi lama masih terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses" atas `L2.E3.BIAYA_KONVERSI`; mengubah akun BIAYA_DISERAP dan juga biaya produksi. Jumlah kini 19. Ditambahkan langsung ke CSV. Belum diuji dengan mesin.
- **Pemeriksaan (`periksa_rev11.py`):** sel lama 4296 dari 4296 di `hasil.csv` dan 366 dari 366 di `tb_akhir.csv` sama, tanpa pengecualian; akun TB menurut kalimat kebijakan 18 dari 18 (BIAYA_DISERAP dengan dua cara, HPP, IDLE, dua akun hak bahan, tiga bulan); hubungan kontrol 9 dari 9. Komponen diambil dari baris engine, bukan hitung tangan penuh.
- **Keraguan:**
1. K-95 dan K-82, K-84 di paket ini masih memakai kalimat lama tentang pajak lebih bayar (disajikan sebagai aset), berbeda dengan PRD-02, 05, dan 11. Sudah dicatat di CATATAN-PENULIS PRD-05. Di masukan ini PPN dan PPh badan kurang bayar di ketiga bulan, jadi angkanya tidak kena. Di luar revisi 11, tidak diubah.
2. IDLE masih mencatat ulang biaya yang sudah ada menurut sifat, menunggu keputusan pemilik soal akun lawan (`REVISI-11b.md` bagian 5).
- **Tidak teruji di masukan ini:** hak ambil-atau-bayar bahan (kosong); varians produksi pada bulan AKTUAL.
