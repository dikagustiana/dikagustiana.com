# RANCANG FASE 5: cakupan IDX-IC, engine baru, dan tambahan lapis umum (USULAN)

Dasar: rilis TB-BP-56 (lapis 1 bagian 0–18, engine E1–E8, 25 antarmuka `L2.IF.*`, 56 paket). Tidak ada angka, nama perusahaan, atau toleransi.

## 1. Peta cakupan (`PETA-IDX-IC.csv`)
130 kode: 73 ADA (pakai paket lama), 40 BARU (24 paket baru), 17 LUAR (bank, pembiayaan, sekuritas, asuransi, produk investasi; dikecualikan pemilik).

Perubahan dari versi spec awal:
- K121 kapal penumpang dan K131 kereta → OPS-79, keluarga angkutan berjadwal.
- C223 alat kantor → OPS-35 perdagangan barang industri.
- A112: agen BBM dan LPG tetap di OPS-42; pipa transmisi dan terminal tangki → OPS-78.
- A111 dipecah: hulu di PRD-57; kilang di paket baru PRD-80. B111 kimia dasar dan B112 kimia pertanian (pupuk) → PRD-80.
- Kecocokan lemah yang tetap di paket lama: E321 (PRD-21), E522 (OPS-53), H112 (OPS-53), I232 (PRD-23).

Engine per paket baru:

| Paket | Engine | | Paket | Engine |
|---|---|---|---|---|
| PRD-57 migas hulu | E3 | | OPS-69 media dan film | E5, E7, E10 |
| OPS-58 jasa pengeboran | E5 | | OPS-70 ritel online dan marketplace | E1, E12 |
| PRD-59 HTI | E4, E3 | | PRD-71 farmasi | E2 |
| PRD-60 kedirgantaraan | E7, E2 | | PRD-72 pengembang real estat | E11, E5 |
| PRD-61 perakitan kendaraan dan mesin | E2 | | OPS-73 platform internet | E12, E10 |
| OPS-62 limbah | E6, E5 | | OPS-74 perangkat lunak | E10, E8 |
| OPS-63 konsultan dan TI | E8, E7 | | OPS-75 konsesi tol, rel, bandara | E5 (blok konsesi) |
| OPS-64 holding dan investasi | E9 | | OPS-76 telekomunikasi | E10, E5 |
| PRD-65 minuman beralkohol | E3 | | PRD-77 listrik | E3, E10 |
| PRD-66 rokok | E2 | | OPS-78 gas dan air | E3, E10 |
| OPS-67 agen perjalanan | E12 | | OPS-79 angkutan berjadwal | E6, E5 |
| OPS-68 periklanan | E12 | | PRD-80 kilang, petrokimia, pupuk | E3 |

## 2. Engine baru

Semua engine mengikuti kontrak yang sama dengan E1–E8: mengekspor semua kunci `L2.IF.*` (yang tidak relevan diisi `L1.0.NOL`), membawa kapasitas atau batas dan ceknya, volume dan harga per anggota dimensi, pendapatan bruto sampai neto, input per unit × harga, pool overhead dengan `SUSUN_g`, mutasi aset atau liabilitas operasi dalam unit dan Rp, minimal satu CEK pembanding nyata, `PORSI_BERSAMA`, dan `PORSI_INTERNAL`.

### E9 holding dan investasi (TB entitas induk)
- Model untuk **TB entitas induk**, bukan konsolidasian. Konsolidasi tetap di L1.18 dan proses IC.
- Dimensi `b` investee, dengan atribut metode: BIAYA (anak di laporan tersendiri induk), EKUITAS (asosiasi dan ventura bersama), NW_LR (nilai wajar lewat laba rugi), NW_OCI (nilai wajar lewat OCI).
- Mutasi per investee: saldo awal + akuisisi atau setoran − pelepasan ± bagian laba (EKUITAS) − dividen (EKUITAS) ± perubahan nilai wajar − penurunan nilai.
- Pendapatan: dividen (BIAYA, NW), bagian laba asosiasi, perubahan nilai wajar ke laba rugi, bunga pinjaman ke anak, jasa manajemen ke anak.
- Pinjaman ke anak sebagai piutang pihak berelasi dengan bunga dan pelunasan.
- Laba pelepasan = hasil kas − nilai tercatat; reklasifikasi OCI saat pelepasan NW_OCI tidak ke laba rugi (instrumen ekuitas).
- CEK: nilai tercatat per investee lawan register penyertaan atau laporan investee; dividen lawan rekening koran; nilai wajar lawan harga kuotasi atau laporan penilai.

### E10 pendapatan berlangganan
- Dimensi `o` paket atau plan; kanal `c` dari lapis 1.
- Pelanggan: awal + baru − berhenti (churn); ARPU per paket; biaya aktivasi; diskon dan bundling (alokasi harga transaksi ke perangkat dan jasa).
- Mode tagih per paket: PRABAYAR (kas dulu → pendapatan diterima di muka) dan PASCABAYAR (pendapatan belum ditagih → piutang).
- Mode pemakaian untuk utilitas: volume per pelanggan × tarif berjenjang; susut jaringan (distribusi vs tertagih) sebagai CEK lawan meter; kompensasi atau subsidi tarif dari pemerintah sebagai piutang.
- Biaya mendapatkan kontrak (komisi penjualan inkremental) dikapitalisasi dan diamortisasi selama umur pelanggan rata-rata.
- Perangkat di lokasi pelanggan (dekoder, modem, meter) lewat `IF_ASET_TETAP_LAIN`, `IF_CAPEX_LAIN`, `IF_PENY_LAIN`.
- Biaya per pemakaian: interkoneksi, bagi hasil konten, lisensi per pelanggan, server per pengguna.
- CEK: pelanggan model lawan sistem billing; pendapatan lawan billing; saldo diterima di muka lawan buku besar.

### E11 pengembang properti
- Dimensi `r` proyek atau tahap, `y` tipe unit.
- Bank tanah → tanah dalam pengembangan → aset real estat (persediaan): biaya tanah, BPHTB dan perizinan, konstruksi, prasarana, bunga dikapitalisasi selama pengembangan aktif.
- Penjualan: unit dipesan, PPJB, uang muka dan cicilan pelanggan (liabilitas kontrak), KPR cair, serah terima.
- Pengakuan pendapatan: titik waktu saat serah terima (bawaan) atau sepanjang waktu untuk unit dengan hak tagih atas pekerjaan selesai (mode per proyek).
- HPP: biaya per meter persegi menurut nilai jual relatif; biaya untuk menyelesaikan sebagai provisi bila sudah diserahterimakan.
- Pajak: PPh final atas pengalihan tanah dan bangunan (dasar `IF_DASAR_PPH_FINAL`); PPN unit (kecuali yang dibebaskan).
- Pendapatan berulang (sewa mal, perkantoran, hotel) tetap di E5.
- CEK: unit terjual lawan register penjualan; biaya terkapitalisasi lawan kartu biaya proyek; uang muka lawan rekening koran.

### E12 agen dan dana titipan
- Dimensi `w` peran per kanal atau pemasok: AGEN (pendapatan neto = komisi atau take rate) atau PRINSIPAL (pendapatan bruto + HPP).
- Nilai transaksi bruto (GTV/GMV), take rate, insentif dan promo (pengurang pendapatan bila ke pelanggan; beban pemasaran bila bukan imbalan ke pelanggan).
- Dana pelanggan dititipkan (liabilitas), utang ke pemasok atau merchant, deposit ke pemasok (aset), refund.
- **Kas dibatasi** (rekening penampung) sebagai aset tersendiri, **bukan bagian modal kerja** dan bukan kas; perubahannya di arus kas operasi sebagai pos tersendiri. Usul antarmuka `IF_KAS_DIBATASI` (lihat §3).
- Piutang pelanggan korporat yang membayar kredit.
- CEK: GTV lawan laporan sistem; penyelesaian ke pemasok lawan rekening koran; dana titipan lawan saldo rekening penampung.

### Blok konsesi di E5 (bukan engine sendiri)
- Mode per paket: ASET_TAKBERWUJUD (pengguna membayar; amortisasi menurut lalu lintas atau garis lurus) atau ASET_KEUANGAN (pemberi konsesi menjamin pembayaran; piutang konsesi dengan bunga efektif).
- Masa konstruksi: pendapatan dan beban konstruksi (margin konstruksi), aset konsesi dalam penyelesaian.
- Provisi pemeliharaan berat atau overlay (akresi ke beban keuangan), bagi hasil atau fee konsesi ke pemberi konsesi, penyesuaian tarif berkala.
- Masa konsesi dan serah balik.

## 3. Tambahan lapis umum (usulan)

Antarmuka baru (wajib diekspor semua engine; isi bawaan `L1.0.NOL` lewat `tambal_engine.py`):

| Kunci | Isi | Ke lapis 1 |
|---|---|---|
| INVESTASI | Saldo penyertaan dan investasi keuangan | TOTAL_ASET |
| PDPT_INVESTASI | Dividen, bunga, bagian laba, perubahan nilai wajar ke laba rugi, penurunan nilai, laba pelepasan investasi | Laporan laba rugi (baris tersendiri di atas EBIT) |
| NONKAS_INVESTASI | Bagian laba, perubahan nilai wajar, penurunan nilai, laba pelepasan (bagian nonkas) | dikurangkan di AK_OPERASI |
| OCI_INVESTASI | Perubahan nilai wajar NW_OCI | L1.13.OCI |
| ARUS_INVESTASI_NETO | Akuisisi (−) dan hasil pelepasan (+) | AK_INVESTASI |
| DASAR_PPH_FINAL | Dasar PPh final per bulan | L1.13 PPh final |
| KAS_DIBATASI | Saldo kas dibatasi | TOTAL_ASET; mutasinya di AK_OPERASI |

Baris lapis 1 baru:
- **Pajak final (L1.13):** TARIF_PPH_FINAL, PPH_FINAL (beban, baris tersendiri setelah laba sebelum pajak), UTANG_PPH_FINAL, SETOR_PPH_FINAL. Pendapatan yang dikenai PPh final dikoreksi negatif dari dasar PPh badan, beserta beban terkait (asumsi porsi).
- **OCI (L1.13):** OCI_LAIN (pengukuran kembali imbalan kerja, selisih translasi), OCI_LINDUNG, OCI = OCI_LAIN + OCI_LINDUNG + IF.OCI_INVESTASI, AKUM_OCI (saldo ekuitas), LABA_KOMPREHENSIF. EKUITAS menambah AKUM_OCI.
- **Selisih kurs (L1.12):** atribut mata uang per fasilitas pinjaman `f` dan saldo valas aset moneter lain (memo). REVAL_PINJAMAN[f] = saldo valas × perubahan kurs, masuk PINJAMAN[f] dan baris SELISIH_KURS (laba rugi, nonkas di AK_OPERASI). Kas valas lewat saldo valas kas.
- **Derivatif (L1.12):** DERIVATIF_NW (saldo nilai wajar neto, aset atau liabilitas), PERUBAHAN_NW, PORSI_LINDUNG (bagian efektif lindung nilai arus kas ke OCI_LINDUNG), sisanya laba rugi; penyelesaian kas.
- **Usulan dari spec yang belum diputuskan:**
  - Cukai (rokok, minuman beralkohol): pita cukai sebagai bahan engine (beli pita = pembelian, saldo pita = persediaan, pakai per unit = HPP), satu kali pemicu saat pesan pita; utang cukai berjangka; pajak rokok daerah sebagai persentase cukai. Alternatif: blok L1.13.
  - Aset dan liabilitas kontrak umum, provisi garansi, biaya pengembangan dikapitalisasi: aset dan liabilitas kontrak tetap di engine (E7, E11, E10); garansi lewat L1.12.PROVISI dengan dasar pendapatan (ASUMSI tarif garansi); biaya pengembangan dikapitalisasi lewat register L1.11 kelas takberwujud.

## 4. Alat
- `rakit_paket.py`, `periksa_bp.py`, `tambal_engine.py`, `evaluasi.py`, dan uji membaca engine bernomor dua digit (`E\d+`).
- Spec 24 paket baru digabung ke `spec56.json` menjadi `spec-induk.json`; `list56.json` diperluas.
