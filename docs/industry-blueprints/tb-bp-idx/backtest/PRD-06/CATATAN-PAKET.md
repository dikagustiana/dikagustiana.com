# CATATAN PAKET PRD-06 (engine E4, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Angka di sini adalah usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Peternakan ayam terpadu. Empat flok:
- **layer berjalan**: 30.000 ekor umur 450 hari, HDP 82% turun ke 80,5%, telur 63 g. Diafkir bertahap 2% per bulan, lalu 15% di Maret.
- **layer pengganti**: 6.500 pullet umur 84 hari di kandang pullet. Pullet siap bertelur 1.500 ekor dibeli Februari. Mulai bertelur Februari (fase produksi 10%, lalu 40%) dan pindah ke kandang layer Maret. Biayanya dikapitalisasi 100%, 90%, lalu 60%.
- **broiler mandiri**: chick-in DOC tiap bulan, 20.000 / 13.000 / 24.000 ekor. Panen sekitar 30 hari pada 1,7–1,8 kg. Separuh flok diukur pada nilai wajar.
- **broiler kemitraan**: dipelihara di kandang plasma. Perusahaan menanggung DOC, pakan, dan OVK, dan membayar plasma Rp 1.800/kg hidup.

Produk: telur grade besar, sedang, kecil, serta retak dan reject; ayam hidup broiler; ayam afkir layer. Empat kanal: agen, ritel modern, industri dan horeka, pengepul.

Jalannya tiga bulan:
- **Januari**: tanpa kejadian khusus.
- **Februari**: chick-in broiler mandiri dikurangi karena kandang diistirahatkan. Utilisasi rata-rata 71% di bawah normal 75%, jadi faktor serap 0,95 dan **kapasitas menganggur Rp 5,07 jt** (hanya bulan ini). Nilai wajar broiler turun Rp 23 jt.
- **Maret**: harga naik menjelang hari raya, layer afkir besar, dividen Rp 100 jt.

Hasil:
- Pendapatan Rp 2,45 / 2,21 / 2,51 M.
- Laba kotor Rp 287 / 193 / 373 jt (11,7% / 8,7% / 14,9%).
- Laba bersih Rp 131 / 7 / 224 jt.
- Kas Rp 0,81 / 1,16 / 1,17 M. Rekening koran tidak terpakai.
- Jam kurang kandang broiler 170 jam di Januari, dibayar tarif harian. Di kandang lain nol.

Lapis umum disalin dari masukan PRD-07:
- Aset dan sewa dinamai ulang (mesin grading telur baru, lahan kandang sewaan), besaran disesuaikan.
- Baris berkanal ditulis ulang.
- Telur dan ayam hidup dibebaskan PPN, jadi porsi kena PPN dan porsi PPN masukan diisi 0.
- Saldo laba pembuka menjadi penyeimbang neraca pembuka.

Pembangkit: `skenario_prd06/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota setiap isian benar;
- nilai teks kandang adalah anggota kandang;
- porsi kanal dan bauran berjumlah 1;
- tidak ada sel engine yang diisi padahal punya pengisi di lapis 3.

## Input lapis khusus
- **Dihidupkan, semua 32 ASUMSI:**
  - populasi dan masuk: EKOR_DITERIMA, MATI_TIBA, BOBOT_DOC_G, UMUR_MASUK_HARI (hanya pullet; kosong untuk DOC sesuai catatan), HARGA_DOC;
  - pertumbuhan dan deplesi: ADG_G, MORT_BULANAN, CULL_BULANAN;
  - pakan dan OVK: PAKAN_G_EKOR_HARI, OVK_EKOR_HARI, DOSIS_VAKSIN_MASUK;
  - produksi telur: PORSI_KAPITAL_FASE, HDP, HDP_STD, BERAT_TELUR_G, FASE_PRODUKSI, BAURAN_GRADE;
  - penjualan dan stok: HARGA_GRADE (per bulan), UMUR_AFKIR_HARI, UMUR_STOK_HARI, SUSUT_STOK_PCT;
  - panen dan kemitraan: PORSI_PANEN_AFKIR, BAURAN_PANEN_PRODUK, TARIF_PLASMA_KG, HARI_BAYAR_PLASMA;
  - kandang dan SDM: KAP_KANDANG, JML_KANDANG, HARI_KOSONG_KDG, KANDANG_FLOK (per bulan), UPAH_EKOR_HARI_TARIF (kandang layer sengaja kosong), JAM_ORANG_EKOR_HARI_L3, LUAS_KANDANG_FLOK.
- **Tidak dihidupkan, 4 AKTUAL:** BOBOT_AKTUAL_G, POP_FISIK_FLOK, PAKAN_GUDANG, LAP_TUTUP_FLOK. Semua bulan berstatus BP.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - populasi dan kandang: PORSI_BULAN (broiler 1 di Februari, supaya bobot panen tidak jatuh karena bulan pendek), ORANG_PER_KANDANG, JAM_ORANG_HARI, HC_HARIAN, KAP_NORMAL;
  - bahan: SELISIH_PAKAI, TANDA_PAKAN, HARGA_LOKAL, DIO_BAHAN;
  - penjualan: PORSI_KANAL, DISKON/KLAIM/RETUR_PCT, BEBAN_JUAL_LAIN, PORSI_AFKIR_JUAL, HARGA_AFKIR;
  - nilai wajar: HARGA_WAJAR, BIAYA_JUAL_NW, PORSI_NW (broiler mandiri 50%);
  - overhead: pool dasar, tarif pool listrik dan sanitasi per ekor-hari (sanitasi kosong di Februari), POOL_VAR_PCT, PORSI_BERSAMA.

## Hasil mesin dan galat memo
- CEK_NERACA bernilai 0 di ketiga bulan (Februari 1e-18, pembulatan desimal).
- Semua cek yang dinilai YA bernilai nol: CEK_KAP, CEK_HDP_STD, dan cek hitungan engine.
- Cek yang merujuk AKTUAL tidak nol di bulan BP, dan memang tidak dinilai:
  - lapis 3: CEK_BOBOT, CEK_POPULASI, CEK_PAKAN, CEK_BIAYA_FLOK;
  - engine: CEK_PAKAI_GL, CEK_BIAYA_KOHORT, CEK_FCR;
  - lapis 1: L1.11.CEK_PENY.
- **Galat hanya di pos memo lapis 3, 23 sel**, semuanya karena pembagian dengan nol:
  - FCR_TELUR, 7 sel: flok tanpa telur, yaitu broiler di setiap bulan dan pengganti di Januari;
  - AFKIR_PER_KG_TELUR, 7 sel: pembagi HASIL_KG_KUM nol pada flok yang sama;
  - FCR_HIDUP, 2 sel, dan IP, 2 sel turunannya: layer berjalan Februari–Maret, karena pertambahan bobot dipotong ke nol;
  - BIAYA_KG_FLOK, UPAH_OVH_PER_KG, PAKAN_PER_KG, OVK_PER_KG, DOC_PER_KG, masing-masing 1 sel: pengganti Januari, karena KG_OUT nol.

  Tidak ada yang masuk laporan. Kesembilan baris itu tidak ditampilkan di workbook.

## Bukti workbook (`model/susunan_prd06.py`, `uji_prd06.sh`, `uji_ubah_prd06.py`)
- LibreOffice menghitung ulang 3.936 rumus dengan 0 galat.
- Excel lawan mesin: **3.492 dari 3.492 sel cocok**.
- Workbook: cek neraca 0 dan semua sel lembar Cek 0 di setiap bulan.
- Uji ubah asumsi: **7 dari 7 kasus cocok penuh**. Ketujuh kasus menyentuh input lapis khusus.
- Regresi `uji_prd07.sh` tetap: 3.147 dari 3.147 sel lawan mesin, 107 dari 111 lawan kunci. Keempat selisih itu sudah dikenal di SELISIH.md no. 1.
- `susunan_e4.py` dipakai apa adanya. Tidak ada berkas bersama yang diubah.

## Celah registry yang ditemui (registry tidak diubah)
1. **Pembagi tanpa penjaga di pos memo lapis 3** (daftar di atas). FCR_TELUR dan AFKIR_PER_KG_TELUR selalu galat untuk flok broiler. FCR_HIDUP galat untuk layer dewasa.
2. **HDP.** Labelnya "butir per ekor hidup per hari", tetapi engine mengalikannya dengan ekor-hari **produktif** (FASE_PRODUKSI). Kalau diisi per ekor hidup, produksi telur terpotong dua kali. Di skenario ini HDP diisi per ekor produktif.
3. **NILAI_AFKIR_EKOR** memakai harga ayam afkir layer untuk semua flok, termasuk broiler dan pullet. Barisnya hanya bermakna untuk layer.
4. **PPN keluaran atas penjualan ekor culling** (L1.13.PPN_KELUARAN menambahkan PDPT_SAMPINGAN tanpa porsi kena PPN). Akibatnya PPN tetap timbul walau semua kanal diisi bebas PPN. Nilainya sekitar Rp 1,6 jt per bulan.
5. **Sekam dan litter** bukan pakan maupun OVK, tetapi hanya bisa diisi lewat OVK_EKOR_HARI.
6. **Flok kemitraan di kandang plasma.** Kandang plasma tidak punya anggota, jadi KANDANG_FLOK dikosongkan dan flok itu tidak ikut utilisasi maupun cek kapasitas.
7. **Bobot pada bulan ada chick-in.** Bobot seluruh flok diganti BOBOT_MASUK + ADG × hari × porsi bulan (sama dengan PRD-07). Panen broiler yang terjadi sepanjang bulan dinilai pada bobot akhir bulan, dan bobot itu bergantung pada panjang bulan.
8. **IP** tanpa pengali skala (sesuai catatan registry), jadi nilainya sekitar 0,03, bukan sekitar 300 seperti kebiasaan industri.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Bagian B–E kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, Register Node belum ada.
- Uji ubah tidak mencakup isian teks (KANDANG_FLOK): `ubah_umum.py` membaca nilai teks sebagai tanggal.
- Celah 1 sampai 4 dan 6 menunggu keputusan pemilik.
