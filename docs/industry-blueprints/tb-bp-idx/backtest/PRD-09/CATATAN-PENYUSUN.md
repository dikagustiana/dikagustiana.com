# CATATAN PENYUSUN KUNCI: PRD-09 (kebun sawit E4 + PKS E3, REKAAN)

Bahan kerja: `KONTRAK.md`, `KEBIJAKAN.md` PRD-09, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ada di `masukan/` (dibaca apa adanya, tidak diubah), dan pola PRD-01 (`KEBIJAKAN.md` tidak dibuka; dipakai `CATATAN-PENYUSUN.md`, `kunci.csv`, dan skrip `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip kunci: `/home/claude/skenario_prd09/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dicari, atau dijalankan: tidak ada `registry-*.csv`, `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `banding*.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`, berkas `/tmp`, atau `.xlsx`. Folder `skenario_prd09/` hanya berisi skrip saya di `kunci/`.
2. `TAMBAHAN-KUNCI-G.md` dibaca baris 1–21 saja (sampai sebelum "Pelajaran gelombang 1"); bagian itu memuat juga petunjuk untuk penulis kebijakan, yang tidak memuat angka atau rumus.
3. Tidak ada mesin hitung yang dijalankan selain skrip saya.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Akun TB (O.2, KONTRAK butir 9).** `AKUN:HPP` = beban pokok CPO + beban pokok TBS terjual ke kedua kanal (termasuk PKS sendiri, sebelum eliminasi). `AKUN:PERS_BAHAN` = bahan PKS + pupuk dan herbisida (keduanya berakun "Persediaan bahan baku dan kemasan"). PPN dan PPh dipecah bruto seperti PRD-01: `UTANG_PPN` = awal + keluaran kum − setoran kum (kredit), `PPN_MASUK` = masukan kum; `UTANG_PPH` = awal + beban kini kum, `PPH25` = angsuran kum. Akun laba rugi yang menurut O.2 nol ikut ditulis bernilai 0 (VARIANS, UNTUNG_NW, BEBAN_NRV, K3_* dan K18_* laba rugi, LISTING, JASA_MANAJEMEN, dll.). `SALDO_LABA` tidak ditulis sebagai akun (pola PRD-01). Pos terpengaruh: baris `AKUN:`.
2. **K-119/K-120, pokok mati dan pokok-hari bulan tanam.** Pokok mati = masuk × afkir + (pokok awal + masuk × (1 − afkir)) × mortalitas; pokok akhir = awal + masuk bruto − mati. Pokok-hari = [awal + (masuk bruto − mati) × 0,5] × hari. Terpengaruh: `POP`, `EKOR_HARI`, `JAM_ORANG_H`, `PAKAI_M`, pool berbasis pokok-hari, `KEMATIAN_RP` blok TBM Februari–Maret.
3. **K-135, sisa hari produksi.** Dipakai umur akhir bulan itu (K-121): sisa = max(hari kalender; 9.125 − umur akhir + hari kalender); porsi amortisasi = porsi TM × hari ÷ sisa; dasar amortisasi = biaya tersedia − beban kematian. Biaya per pokok membagi dengan pokok awal + pokok masuk bruto. Terpengaruh: `AMORT`, `BIO_BIAYA`, `HPP_KG`, lalu harga TBS kebun sendiri dan biaya CPO.
4. **K-29/K-129/K-62, penyusutan PABRIK.** Seluruh penyusutan register bertujuan PABRIK (mesin PKS, jalan dan bangunan kebun, boiler mulai Februari) + penyusutan aset hak guna tangki (PABRIK) dibagi 0,65/0,35. Pool 3 kebun dialokasi menurut luas blok bulan itu (TBM 400 ha Januari, 450 ha Februari–Maret), pool 3 PKS seluruhnya ke CPO. Terpengaruh: `OVH_H`, `KAPITAL`, `OVH_PRODUK`, `IDLE` Februari.
5. **K-52/K-56/K-58, upah harian.** Upah harian dan borongan PKS + kebun seluruhnya masuk biaya SDM LANGSUNG dan dasar utang gaji LANGSUNG, tidak masuk dasar BPJS, THR, atau bonus. Terpengaruh: `UPAH_H`, upah langsung CPO, `UTANG_GAJI`, arus kas operasi.
6. **K-62, register aset lama.** Penyusutan aset lama = (harga − nilai sisa) ÷ umur sejak bulan register, memakai akumulasi pembuka apa adanya walau tidak sama dengan bulan berlalu × penyusutan (jalan: 138 × 125 jt ≠ 17 miliar; truk: 48 × 22,5 jt ≠ 960 jt). Truk dilepas Maret dengan akumulasi akhir Februari (1.005 jt), rugi 95 jt.
7. **K-110/K-142, transfer TBS.** Porsi kanal 34 digit dipakai apa adanya; kg ke PKS sendiri berbeda dari kg TBS kebun sendiri dibeli PKS sekitar 1e-21 kg (1e-18 Rp). Selisih itu ikut menjadi pembelian bersih (K-142); tidak mengubah angka bulat.
8. **K-25, harga TBS kebun sendiri.** Dihitung lewat rantai harga transfer ÷ (1 + skenario harga) × (1 + skenario harga) × (1 − refaksi) ÷ (1 + skenario bahan) ÷ (1 − refaksi) × (1 + skenario bahan); dalam pecahan tepat sama dengan biaya per kg TBS kebun bulan itu.
9. **K-23b, produk ikutan bulan terakhir.** Target stok Maret memakai kg terbentuk Maret (K-03). Nilai masuk memakai NRV bulan itu (harga tetap).
10. **K-123a, jam tersedia.** Orang hamparan = ancak × orang per ancak (boleh pecahan), × jam kerja per orang per hari × hari kerja. Jam kurang per hamparan minimal nol (hamparan TM Maret nol).
11. **K-123b, janjang rata-rata.** Pembagi = pokok-hari terisi hamparan (bukan produktif). Tarif tidak diindeks; indeks upah dikalikan di K-52.
12. **K-65, biaya dibayar di muka.** Saldo pembuka 150 jt ÷ masa manfaat 12 = 12,5 jt/bln; pembayaran Januari 240 jt ÷ 12 = 20 jt/bln mulai Januari.
13. **K-81/K-103, PPN belanja modal.** PPN masukan atas capex dibayar tunai bersama capex (tanpa utang); hanya dipakai di cek kas metode langsung, tidak mengubah pos laporan.
14. **K-02, modal kerja pembuka.** Dihitung dari `saldo_awal.csv`: saldo PPN 600 jt (positif) dan utang PPh 0 di liabilitas modal kerja; aset biologis, persediaan kebun, dan persediaan PKS di aset modal kerja.
15. **K-40, unit terjual.** Kg TBS ke PKS sendiri ikut dihitung tetapi ongkos kirimnya kosong (nol); kg CPO terjual sebelum retur (retur nol).

## C. Pos yang dilewati

Tidak ada. Semua 41 pos `POS-LAPORAN.csv` × 3 bulan dan 39 pos `POS-RINCI.csv` per anggota × 3 bulan dihitung. Syarat P (versi gelombang ini: tidak ada syarat skenario) tidak berlaku; pembagi tak dijaga di P(b) semuanya tidak nol pada masukan ini.

## D. Tidak teruji oleh masukan ini

Shift tambahan PKS (cadangan kosong), skenario L1.17, harga USD dan kurs, nilai wajar aset biologis, plasma kebun, culling dan panen pokok, beban kapasitas menganggur kebun (faktor serap kebun 1), retur, uang muka, provisi, OCI, pajak tangguhan, rugi fiskal, PPh 29, pencairan pinjaman, batas plafon rekening koran, bulan AKTUAL dan varians. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; pemeriksaan yang benar-benar terpisah hanya identitas di bagian 7 (`KUNCI.md`): neraca, kas metode langsung, kas awal + arus bersih, massa per tahap, kredit ikutan, alokasi pool habis (PKS dan kebun), SDM LANGSUNG habis dibagi, mutasi pokok, aset biologis, dan persediaan TBS.

## Revisi 11 (jenis `tb`: hanya akun TB)

1. **K-nn yang diubah di hitungan:** tidak ada. Komponen K-28, K-32, K-33, K-132, dan K-133 diambil dari hitungan lama. Yang ditambah hanya akun O.2 `BIAYA_DISERAP`.
2. **Akun baru `AKUN:BIAYA_DISERAP`** (kredit, kumulatif) Januari / Februari / Maret = -5.279.701.753 / -10.624.525.818 / -16.155.387.248. Isi: PKS (upah langsung + energi proses + overhead per produk, sebelum kredit produk ikutan) + kebun, semua blok (upah langsung + overhead, dikapitalisasi maupun tidak). Rincian per komponen ada di `KUNCI.md` bagian 8. Jumlah yang sama didapat lewat jalan kedua: seluruh biaya SDM LANGSUNG + energi + semua pool kedua engine − beban kapasitas menganggur kedua engine (sama tepat dalam pecahan).
3. **Akun bernilai nol yang tidak ditulis:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`. Kebijakan menyatakan keduanya nol; tidak ditambahkan sebagai baris nol. Tidak ada akun yang keluar.
4. **Kontrol TB** (di `tulis.py`, presisi penuh, atas semua akun yang ditulis): jumlah akun neraca + saldo laba (termasuk laba berjalan) + OCI = 0 tiap bulan; jumlah akun laba rugi = −laba bersih kumulatif + saldo IDLE tiap bulan, sisa 0. Saldo IDLE Januari / Februari / Maret = 0 / 84.781.219 / 84.781.219. `SALDO_LABA` dan OCI tetap tidak ditulis sebagai baris `AKUN:`, seperti semula.
5. **Bukti tidak ada yang lain berubah:** 468 baris lama `kunci.csv` (123 baris pos laporan dan 345 baris akun) sama semua dengan salinan lama; hanya 3 baris bertambah. `kunci_rinci.csv` (279 baris) sama byte demi byte. Salinan lama: `/home/claude/skenario_prd09/kunci/lama10/`.
6. **Tafsiran baru yang berisiko:** tidak ada; O.2 menyebut komponennya satu per satu. Pernyataan lama di catatan ini bahwa akun menurut sifat ditulis tanpa akun lawan kapitalisasi tidak berlaku lagi: lawannya sekarang `BIAYA_DISERAP`, dan sisa selisih hanya IDLE.
7. **Berkas terlarang:** isi registry, `paket/`, `tertutup/`, mesin, keluaran mesin, dan skrip pembuat masukan tidak dibuka. Nama folder dan berkas terlarang sempat tampak di daftar isi folder.
