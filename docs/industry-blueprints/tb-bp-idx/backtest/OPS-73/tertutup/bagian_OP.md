## O. Engine dan lapis khusus OPS-73 yang tidak memengaruhi laporan

Pos analisis berikut adalah memo atau subtotal ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di engine marketplace (E12):**
- NTB menurut peran, NTB prinsipal yang tidak dijual kredit (dasar K-26; nol), pendapatan neto menurut peran, dan rasionya terhadap NTB. Peran tanpa NTB menghasilkan rasio nol.
- Rasio pendapatan neto terhadap NTB per kanal.
- Laba kotor dan laba kotor per transaksi per kanal.
- Bagian variabel beban pokok, upah variabel, dan overhead variabel per kanal.
- Kebutuhan staf layanan; penerimaan tunai; penyelesaian kepada mitra seluruhnya.
- Cek kapasitas jam layanan, cek kuota blok, dan cek mutasi blok.
- Cek struktur kas dibatasi lawan dana titipan dan piutang refund; cek alokasi habis.

**Memo di engine langganan (E10):**
- ARR, yaitu pendapatan berulang tahunan = pelanggan akhir × harga paket setelah skenario × 12.
- ARR awal bulan = pelanggan akhir bulan lalu × harga paket bulan lalu × 12. Untuk Januari, harga paket bulan lalu dibaca dari saldo awal harga paket.
- ARR hilang karena berhenti = pelanggan berhenti × harga paket bulan lalu × 12.
- Ekspansi ARR = (pelanggan bulan lalu − berhenti) × (harga paket bulan itu − harga paket bulan lalu) × 12.
- Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal. Bila ARR awal nol, nilainya nol; ini terjadi di paket pengguna gratis.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi dan segmen penentu (K-230); volume tertagih total.
- Susut jaringan dan persennya (K-229a). Pos ini tidak bermakna di paket ini karena volume voucher dan volume tayang berbeda satuan.
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek kapasitas segmen; cek kapitalisasi tidak melebihi biaya SDM; cek alokasi habis; cek mutasi perangkat.

**Memo di lapis khusus:**
- Pendapatan komisi; take rate terhadap NTB; pendapatan langganan dan pendapatan iklan; pendapatan iklan per tayang.
- Insentif sebagai pengurang pendapatan; pengguna aktif dan retensi bulanan.
- Saldo prabayar, dompet, utang kepada mitra, dana pengguna dan mitra, dan kas dibatasi.
- Biaya hosting dan biaya per pengguna aktif; biaya verifikasi, moderasi, dukungan, pembayaran, dan penipuan.
- Provisi lapis umum.
- Beban pemasaran engine dan biaya akuisisi per pengguna baru. Dasarnya beban penjualan kedua engine saja, tanpa promosi lapis umum.
- Saldo perangkat lunak, amortisasi, dan beban penelitian.
- Utang pajak (pungutan + saldo PPN).
- Beban pokok kedua engine **sebelum** eliminasi internal.
- Pendapatan neto seluruh jalur, ARPU, dan laba kotor per pengguna. Baris L3 ini hanya menjumlah pendapatan neto E12 dan **tidak** sama dengan pendapatan bersih laporan (K-243).
- Memo di luar laba kotor.
- Cek porsi biaya bersama (= porsi E12 + porsi E10 − 1) dan cek kepemilikan kanal (pendapatan kanal milik engine lain). Keduanya bernilai nol di masukan ini.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E12: NTB menurut sistem, setoran menurut rekening koran, saldo rekening penampung, konfirmasi pemasok, nota komisi, uang muka, piutang refund, persediaan blok, dan deposit menurut buku besar, serta unit terbit dan unit disetel.
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter; beban pokok menurut buku besar dan kartu biaya.
- Lapis khusus: tagihan penyedia cloud dan perangkat lunak dalam pengembangan menurut buku besar.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L2.E12.TIKET_TERBIT_AKTUAL, L2.E12.TIKET_SETEL_AKTUAL, L3.OPS73.PEL_BILLING_E10 (mengisi L2.E10.PEL_BILLING; jangan mengisi L2.E10.PEL_BILLING), L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS73.TAGIHAN_CLOUD, L3.OPS73.PL_DEV_GL.

**Akun TB untuk biaya SDM dan tenaga teknologi E10.** TB mencatat biaya SDM **menurut sifat**. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif.

| Akun TB | Isi | Engine |
|---|---|---|
| GAJI_POKOK, UPAH_HARIAN, THR, BONUS, BPJS_* | biaya SDM lima kelompok, penuh; tidak dikurangi bagian yang dikapitalisasi atau menjadi beban riset (K-58) | umum |
| K14_BEBAN_RD | beban penelitian dan pengembangan (K-229b butir 4) | E10 |
| KAPITALISASI_BIAYA | pengurang beban: jumlah biaya yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 3); **kredit**; tidak termasuk komisi perolehan pelanggan yang dikapitalisasi (K-223) | E10 saja; E12 tidak mengapitalisasi biaya |
| IDLE | beban kapasitas menganggur (K-34, K-234) | E12 + E10 |

- KAPITALISASI_BIAYA adalah lawan dari penambahan K14_ASET_PL_DEV. Akun ini hanya menyangkut penyajian TB: laba rugi, neraca, dan arus kas laporan tidak berubah karenanya. Rilis dan amortisasi (K-229c) tidak mengubah akun ini.
- K14_BEBAN_RD dan IDLE mencatat sekali lagi biaya yang sudah ada di akun sifatnya (SDM, penyusutan, overhead). Karena itu kontrolnya: jumlah semua akun laba rugi TB **tanpa** K14_BEBAN_RD dan IDLE = − laba bersih kumulatif. Jumlah semua akun neraca TB = nol.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E12` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus (L3.OPS73.KANAL_E12, L3.OPS73.KANAL_E10, L3.OPS73.PERAN_PENDAPATAN, L3.OPS73.POOL_E12, L3.OPS73.PAKET_E10, L3.OPS73.JENJANG_E10, L3.OPS73.SEGMEN_E10, L3.OPS73.JENIS_BIAYA_E10, L3.OPS73.FASE_E10, L3.OPS73.POOL_E10).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `komisi transaksi platform`, `langganan konsumen`, `iklan tayang` (urutan ini) | kanal lapis umum (K-240) |
| kanal `c` | E12 | `komisi transaksi platform` | kanal marketplace (K-10) |
| kanal `c` | E10 | `langganan konsumen`, `iklan tayang` | kanal langganan dan iklan (K-210) |
| peran `w` | E12 | `AGEN`, `PRINSIPAL` | jenis peran; dirujuk rumus, nama wajib persis |
| komponen `m` | E12 | `komponen biaya langsung tidak dipakai` | biaya tur tidak hidup (K-29) |
| pool `g` | E12 | `upah tidak langsung`, `gaji staf layanan`, `penyusutan ruang dan peralatan layanan`, `sistem reservasi dan distribusi`, `pusat layanan pelanggan`, `biaya tetap gerbang pembayaran dan bank`, `pemeliharaan platform dan konten`, `asuransi dan jaminan usaha perjalanan`, `utilitas dan perawatan ruang layanan` | sembilan pool K-32, **berurutan** |
| paket `o` | E10 | `langganan konsumen bulanan`, `langganan konsumen tahunan prabayar`, `pengguna gratis dengan iklan` | K-210 |
| jenjang `t` | E10 | `jenjang tayang dasar`, `jenjang tayang volume` | urut dari volume rendah ke tinggi (K-213) |
| segmen `w` | E10 | `kapasitas komputasi dan penyimpanan` | K-230 |
| jenis biaya `y` | E10 | `hosting dan cloud`, `verifikasi akun`, `moderasi dan keamanan konten` | K-229 |
| fase `h` | E10 | `riset`, `pengembangan`, `pemeliharaan` | K-229b |
| perangkat `v` | E10 | `perangkat pelanggan tidak dipakai` | blok perangkat tidak hidup (K-228) |
| pool `g` | E10 | `biaya SDM operasi layanan`, `upah tidak langsung`, `gaji staf layanan`, `penyusutan fasilitas layanan`, `pusat data dan kolokasi`, `keamanan siber dan kepatuhan`, `pemeliharaan platform dan jaringan`, `asuransi layanan dan tanggung gugat` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk server, perangkat keamanan, dan klaster server baru, JUAL untuk kendaraan, UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `ruang pusat data sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS73.KANAL_E12, L3.OPS73.KANAL_E10, L3.OPS73.PERAN_PENDAPATAN, L3.OPS73.POOL_E12, L3.OPS73.PAKET_E10, L3.OPS73.JENJANG_E10, L3.OPS73.SEGMEN_E10, L3.OPS73.JENIS_BIAYA_E10, L3.OPS73.FASE_E10, L3.OPS73.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Dimensi `w` dipakai dua engine dengan arti berbeda: peran di E12, segmen kapasitas di E10. Lingkupnya memisahkan keduanya.
- Porsi variabel pool diisi menurut nama pool. Nama yang sama ("upah tidak langsung", "gaji staf layanan") di kedua engine adalah pool yang berbeda.
- Atribut teks per kanal E12 ditulis di `isian.csv` lewat id lapis khusus, bukan di `anggota.csv`: `L3.OPS73.PERAN_E12` = `AGEN` dan `L3.OPS73.PELANGGAN_KONTRAK_E12` = `MERCHANT`, indeks `c=komisi transaksi platform`, periode `*`.
- Isian berdimensi `o,c` hanya bermakna pada pasangan paket dan kanal yang sesuai (K-210). Pasangan lain bernilai nol.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol:
- harga rata-rata blok E12 dan harga rata-rata perangkat E10 (stok dan pembelian nol, K-28a, K-228): hasilnya nol;
- retensi pendapatan neto paket pengguna gratis (ARR awal nol) dan rasio pendapatan neto terhadap NTB untuk peran PRINSIPAL (NTB nol): memo, hasilnya nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E10:
  - umur pelanggan di **setiap** paket (K-215, K-223), termasuk paket tanpa aset komisi;
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234);
  - umur perangkat dipasang, diisi 1 sebagai pengganjal walaupun nilai buku nol (K-228);
  - harga jual berdiri sendiri perangkat + layanan berulang, diisi 1 + kosong (K-215).
- E12:
  - jumlah jam layanan semua kanal E12 (K-31);
  - utilisasi kapasitas normal E12 (K-34).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: alokasi pool bila jumlah basis nol (K-35, K-235), utilisasi segmen bila kapasitas kosong (K-230), utilisasi layanan E12 bila jam tersedia nol, dan rasio memo.
