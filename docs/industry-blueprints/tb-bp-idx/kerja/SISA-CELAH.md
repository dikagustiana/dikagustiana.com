# Sisa celah dari pencabutan pengganjal (paket kerja kelima perbaikan registry)

Status: USULAN. Dikerjakan 19 Des 2026. Aturan: BP-SKEMA §15. Tambal baru: `alat/tambal_sisa.py` (di `alat/bangun_semua.sh` sesudah `tambal_rute.py`).
Daftar sel yang berubah terhadap garis dasar: `kerja/SISA-SEL-BERUBAH.csv` (pembanding `alat/banding_sisa.py`).

## 1. Butir kerja

| No | Butir | Dikerjakan | Letak |
|---|---|---|---|
| 1 | Penjaga `L3.PRD17.PENY_CETAKAN_UNIT` | ya, kelas a, bentuk sama (`JIKA(d, a / d, L1.0.NOL)`); baris L3 berpola sama yang terlewat: `L3.PRD57.DEV_BOE` (tarif memo per boe) | `alat/data/penjaga.csv` (911 → 913 baris), `kerja/PENJAGA-PEMBAGI.csv` (dua baris aksi `JAGA_A`), aturan `alat/analisis_pembagi.py` |
| 2 | Anggota semu dari catatan DIMENSI | ya, di mesin | `mesin/hitung.py` (`Mesin.dari_catatan`), `mesin/MESIN.md` §3.1, `mesin/uji/uji_mesin.py` k22 |
| 3 | `CEK_JAM_ORANG` dengan operator shift tambahan | ya, E2 dan E3 (pola sama) | `tambal_sisa.py`: `JAM_ORANG_EFEKTIF` baru, `CEK_JAM_ORANG` diubah |
| 4 | Tarif borongan per produk × stasiun/tahap | ya, E2 dan E3 | `tambal_sisa.py`: `TARIF_BORONG_PRODUK`, `TARIF_BORONG_SELISIH` baru; `UPAH_VARIABEL` (E2, E3) dan `UPAH_VAR_PRODUK` (E2) diubah; `model/susunan_e2.py`, `susunan_e3.py` |
| 5 | Catatan rendemen lapis khusus | ya, hanya teks | `tambal_sisa.py`: `L3.OPS78.REND_PCT_E3`, `L3.PRD10.REND_TAHAP`, `L3.PRD61.JAM_MESIN_UNIT_PS` |
| 6 | Galat statis di workbook | ya | `model/bangun_excel.py`; uji `model/uji_galat_statis.py` |
| 7 | Baris kemasan terpisah PRD-14, PRD-21, PRD-23 | TIDAK (ragu); usulan di bagian 4 | |

### Rincian rancangan
- **Butir 1.** Aturan lama di `analisis_pembagi.py` menandai pembagi berpola `UMUR`/`CAD_DEV` sebagai "uang per masa" walau baris itu hanya tarif memo. Kini aturan itu hanya berlaku bila baris sampai laporan; dua baris memo ini jatuh ke kelas a. Baris L3 lain yang membagi tanpa penjaga (35 operasi) tetap, sesuai keputusan paket pertama: CEK 7 (validator), kelas b uang 15 (memo FSLI dan sejenisnya 13, sampai laporan 2), dan kelas a yang sampai laporan 13 (tarif deplesi, amortisasi, umur efektif; uang per masa atau ragu). Sesudahnya tidak ada lagi operasi bagi "TANPA penjaga, kelas a, memo" di registry.
- **Butir 2.** Bila masukan punya `anggota.csv`, dimensi yang tidak tercantum di sana kosong. Catatan DIMENSI hanya dipakai sebagai daftar anggota bila masukan tidak punya `anggota.csv` sama sekali (registry mini dan uji unit; k01, k12, k19 tetap lulus). Nama anggota pool menurut `SUSUN` tidak berubah (cabangnya tidak lewat aturan ini). Pelacakan di semua 79 paket (`/tmp/sisa/lc`, catatan mesin yang dibungkus): anggota semu dipakai di 31 paket, dari lima catatan registry L2 (E3 `b` dan `q`, E5 `o`, `q`, `w`); tidak ada paket yang memakai catatan sebagai daftar anggota sungguhan.
- **Butir 3.** `JAM_ORANG_EFEKTIF[s]` = `JAM_ORANG_TERSEDIA[s]` + `SHIFT_AKTIF[s]` × `ORANG_PER_LINI[s]` × `LINI[s]` × `JAM_SHIFT[s]` × hari kerja (pola `JAM_ORANG_TERSEDIA`, tanpa waktu henti). `JAM_ORANG_TERSEDIA` dan `HC_STASIUN` tetap shift dasar.
- **Butir 4.** Bentuk dipilih supaya hasil tanpa isian sama persis sampai digit terakhir: tarif stasiun tetap dikalikan jumlah keluaran per stasiun seperti dulu, lalu ditambah jumlah keluaran × selisih per produk (tepat nol bila kosong). Tarif produk di stasiun bukan BORONG tidak dipakai. E3 tetap membagi seluruh SDM langsung menurut jam orang, jadi di E3 tarif produk mengubah upah variabel total, bukan upah per produk secara langsung.
- **Butir 6.** `mul()` dulu mengembalikan nol untuk pembagi nol statis (baris lalu hilang karena bernilai nol). Kini simpul galat: sel ditulis `=NA()` (juga 0/0, seperti mesin), pembangkit mencetak pesan, dan `Jumlah cek` ditambah `SUMPRODUCT(--ISERROR(..))` per baris bergalat. Sapuan pembangkit atas 79 workbook (tanpa hitung ulang) sebelum perubahan: satu-satunya bagi nol statis adalah PRD-17 kantong; sesudah butir 1: tidak ada. Jadi tidak ada workbook paket lain yang berubah.

## 2. Bukti

1. Garis dasar 79 paket berisian sebelum perubahan apa pun: `/tmp/sisa/gd` (hasil.csv, galat.csv); salinan bp, paket, salinan paket back test dan DAFTAR-INPUT, `alat/`, `mesin/`, berkas model yang diubah di `/tmp/sisa/simpan`. Sel GALAT 27.
2. `python3 -I alat/banding_sisa.py /tmp/sisa/gd <sesudah> kerja/SISA-SEL-BERUBAH.csv`: 79 paket ok, 0 gagal. Nilai berubah 0. Sel yang dulu GALAT kini bernilai 6 (PRD-17: `PENY_CETAKAN_UNIT` kantong 0 dan memo `CEK_PENY_CETAKAN` "hanya bulan AKTUAL", tiga bulan). Sel anggota semu hilang 4.155 di 31 paket, semuanya nol atau kosong. Sel baru 3.330 di 38 paket E2/E3, semuanya bernilai netral (`TARIF_BORONG_PRODUK` kosong, `TARIF_BORONG_SELISIH` nol, `JAM_ORANG_EFEKTIF` = `JAM_ORANG_TERSEDIA` tanpa shift tambahan). GALAT 27 → 21 (sisa: CEK lapis khusus OPS-37, OPS-39, PRD-19). `CEK_JAM_ORANG`: 0 sel berubah. Di 34 bulan-stasiun dengan shift tambahan terbuka, cek itu sudah nol dengan shift dasar, atau orang per lini tidak diisi (PRD-01). (`alat/banding_garis_dasar.py` lama melaporkan 46 paket "gagal" karena sel hilang/baru; skrip itu sengaja tidak dilonggarkan.)
3. Back test ber-kunci sama: PRD-03 201/201 (md5 kunci 8066396b); PRD-01 231/231 (rinci 225/225, mutasi kunci 18/18); OPS-31 387; OPS-40 291/294; PRD-07 368/372; OPS-41 396; OPS-46 396; OPS-54 378; OPS-64 366/369; OPS-67 423. Tidak ada kunci, masukan, skenario, atau KEBIJAKAN yang diubah.
4. `bash alat/bangun_semua.sh` dua kali: 80 paket 0 gagal; md5 seluruh `kerja/bp` + `kerja/paket` sama (1a7d9234471421b3566861a5fc882353).
5. `uji_periksa.py` 0 gagal dari 72; `uji_semua.sh` 80 ok; `uji_mesin.py` 22 kasus, 128 lulus (dulu 21 dan 122; k22 baru, mutasi perilaku lama menggagalkan 2 pemeriksaannya); `uji_gerak.py` 0 gagal (176), `--mutasi` 10/10; `uji_ambang.py` 0 gagal, `--mutasi` 8/8; `uji_penjaga.py` 0 gagal, `--mutasi` 7/7; `uji_rute.py` 559 pemeriksaan 0 gagal, `--mutasi` 16/16; `uji_gerak_engine.py --benih 1` 99 lulus, 0 gagal, 2 tidak aktif, 1 galat (OPS-33); `uji_neraca_dim.py --benih 1` dan `--benih 2` (keluaran `/tmp/sisa/nd1`, `nd2`): 79 seimbang, OPS-33 galat (sama dengan sebelumnya).
6. `bash model/uji_semua_workbook.sh`: 79 paket (80 baris dengan `uji_rute_workbook.sh`) 0 galat rumus dan cocok penuh dengan mesin; lawan kunci penuh kecuali PRD-07 107/111 (sama). `python3 model/uji_galat_statis.py`: 9 pemeriksaan lulus (paket asli tanpa galat, Jumlah cek 0; penjaga dicabut di salinan: satu baris `#N/A`, beda dari mesin hanya tiga sel itu dan mesin GALAT, Jumlah cek 1). `bash model/uji_borong_workbook.sh`: PRD-03 1.971/1.971 dan PRD-01 2.094/2.094 cocok, 0 galat rumus; tarif produk tampil di Asumsi hanya di sel yang diisi, tidak tampil tanpa isian; tarif diubah di Excel lalu dihitung ulang: cocok penuh dengan mesin.
7. `backtest/uji_sisa.py`: 38 pemeriksaan, 0 gagal. Harapan ditulis di skrip dari angka KUNCI.md (unit masuk oven, keluaran kemas, hari kerja, jam orang, upah harian dan borongan, biaya SDM langsung, jam orang per produk), tanpa menyalin rumus registry. `--mutasi`: 10 dari 10 tertangkap.

## 3. Pengganjal dan celah yang kini bisa dicabut (data rekaan TIDAK diubah di paket ini)

| Paket | Isian pengganjal / celah | Letak | Status |
|---|---|---|---|
| PRD-21 | Maret dijaga di bawah batas jam orang shift dasar (RUTE no. 21) | `skenario_prd21/tulis_masukan.py`; CATATAN-PAKET celah 4 | bisa: jahit membuka satu shift di Maret, operatornya kini dihitung |
| PRD-23 | Maret dijaga di bawah batas jam orang shift dasar (RUTE no. 21) | `skenario_prd23/tulis_masukan.py`; CATATAN-PAKET celah 7 | bisa (stranding dan ekstrusi membuka satu shift di Maret) |
| PRD-66 | linting mencampur mesin dan tangan; borongan per produk (RUTE no. 23) | `L3.PRD66.TARIF_SATUAN_BORONG`, `TARIF_BORONG_LINTING`; CATATAN-PAKET celah baru 1 dan 3 | bisa secara engine (`L2.E2.TARIF_BORONG_PRODUK[p, linting]`); butuh pengisi L3 atau isian engine, dan hasil berubah |
| PRD-14 | satu tarif borongan pengantongan untuk semen kantong dan curah (tafsiran pencabut) | `TARIF_BORONG[pengantongan atau curah]` | bisa memakai tarif per produk bila pemilik memberi tarif berbeda |
| PRD-17 | memo `PENY_CETAKAN_UNIT` kantong GALAT; workbook membuang baris kantong | registry | tertutup (nol, tanpa galat); tidak ada isian yang perlu dicabut |
| PRD-57 | anggota semu dari catatan `L2.E3.IKUTAN` (150 sel berindeks `b`) | mesin | tertutup |
| OPS-78 | catatan `L3.OPS78.REND_PCT_E3` "kosong = tidak dilalui" | registry teks | tertutup; penanda rute tetap diisi di sel engine karena L3 OPS-78 tidak punya baris rute |

## 4. Usulan baris kemasan terpisah (butir 7, tidak dikerjakan)

Ketiga paket memakai satu anggota bahan campuran berharga tunggal (`karton dan kemasan` PRD-21, `kemasan dan drum` PRD-23, `kantong dan kemasan` PRD-14), lalu memakai isian satuan per kemasan (`PCS_PER_KARTON` kain jadi = meter per gulungan, `PANJANG_DRUM` panel/lampu, `ISI_SAK` curah dan bata ringan) untuk mewakili kemasan lain yang harganya berbeda.
- Usulan umum: anggota bahan baru per jenis kemasan (mis. "pembungkus gulungan", "peti dan karton", "segel dan bungkus palet") dengan harga sendiri, dan baris L3 ASUMSI baru "pemakaian kemasan lain per unit keluar" `[p]` yang `masuk_ke` `L2.E2.RESEP[p,m=<anggota baru>]` (PRD-21, PRD-23) atau `L2.E3.RESEP_KELUAR[p,m=<anggota baru>]` (PRD-14). Isian lama untuk produk itu lalu dikosongkan (pembaginya sudah dijaga).
- Alasan tidak dikerjakan: (a) catatan PRD-21 menyebut dua alternatif (baris per meter atau anggota bahan terpisah) tanpa pilihan; (b) anggota bahan dan harganya adalah data rekaan (`anggota.csv`, isian harga), yang di paket ini dilarang diubah, sehingga baris baru tidak bisa diuji pada data yang memakainya; (c) basis pemakaian (per unit keluar, per sak, atau per palet) dan perlakuan pecah/rusak kemasan belum ditentukan. Ini bukan perlakuan akuntansi baru (tetap bahan lewat resep), tetapi rancangannya belum jelas.

## 5. Belum selesai
- Pengganjal bagian 3 belum dicabut; kunci paket yang terdampak belum ditinjau.
- `HC_STASIUN` (kebutuhan operator, dibaca `L1.9.CEK_HC` lewat `IF_HC_BUTUH`) belum menghitung shift tambahan.
- Tarif borongan per produk: tarif produk yang diisi nol dibaca kosong oleh pembangkit workbook (beda dengan mesin, akan ketahuan di uji banding); mengisi atau mengosongkan sel tarif produk di Excel butuh bangun ulang workbook (sama dengan rendemen kosong E3).
- Kunci tangan untuk blok ini hanya di PRD-03 dan PRD-01.
- Butir 7 (usulan di bagian 4). Hal yang dilarang paket ini tetap terbuka: OPS-33, kelas b tanpa pos sisa (65), alokasi mobilisasi OPS-58, cukai PRD-65, sisi pembeli penjualan antar-engine.
