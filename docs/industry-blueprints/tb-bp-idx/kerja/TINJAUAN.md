# TINJAUAN — catatan mandor

## Fase 1a (13 Des 2026): skema v1 dan pilot PRD-03
- Registry v1: 262 definisi baris. Validator v1: 0 gagal.
- Penasihat P1 (Fable) memberi 30 temuan, 22 di antaranya wajib. Dari 18 mutasi salah yang diuji Fable, semuanya lolos validator v1, jadi v1 **ditolak**.

## Fase 1b: skema v2 dan pilot PRD-03 dibangun ulang
Perubahan utama mengikuti P1:

| Temuan P1 | Perbaikan v2 |
|---|---|
| 1 | Upah satu jalur: L1.9.BIAYA_SDM[k] → L2.IF.UPAH_LANGSUNG → L2.E2.UPAH_PRODUK. Upah harian dan borongan dipilih per stasiun lewat BASIS_UPAH |
| 2 | POOL_NILAI = SUSUN_g dari 10 baris pool, lalu dipecah jadi bagian variabel dan tetap |
| 3 | Kapasitas menganggur pindah ke lapis 2: faktor serap = MIN(1, utilisasi ÷ kapasitas normal). Sisanya masuk beban pokok |
| 4, 5 | Mutasi unit dan Rp untuk bahan dan barang jadi memakai rata-rata tertimbang. WIP memakai hari WIP. Ditambah CEK mutasi |
| 6 | Grade 2 kini punya pendapatan sendiri (produk KW). Jam mesin dihitung dari unit masuk stasiun |
| 7 | Semua beban masuk laba rugi: imbalan kerja, ROU, prepaid, varians, kapasitas menganggur, afkir, retur, dan alokasi bersama |
| 8 | CEK_KAS dihapus; CEK_NERACA menjadi cek independen. Hanya porsi pokok sewa yang masuk pendanaan |
| 9 | Utang THR, bonus, dan imbalan kerja punya saldo dan pembayaran |
| 10 | MIN_BATAS; dasar upah diindeks |
| 11 | PPN keluaran dan masukan, setoran, saldo. Piutang dan utang termasuk PPN. Ditambah utang opex dan capex |
| 12 | PPh dihitung YTD dengan kompensasi rugi |
| 14 | Mutasi aset tetap lengkap (AdP, reklasifikasi, pelepasan) |
| 15 | Biaya variabel didefinisikan eksplisit |
| 16, 17 | Prinsip 1 diuji lewat graf jangkauan. Token bebas dilarang tata bahasa |
| 18 | Nama nyata dipindah ke `alat/larangan.txt`, yang tidak ikut paket |
| 19 | Tipe KONSTANTA |
| 20 | Afkir dan 3 cek `tie` menjadi CEK |
| 21 | Antarmuka L2.IF dengan 13 baris |
| 23–30 | Validator v2 dengan uji negatif |

## Hasil pemeriksaan v2
- `periksa_bp.py`: **0 gagal**. 404 definisi baris (L1 233, L2-IF 13, L2-E2 133, L3 48) dan 87 akun usulan. 10 input berstatus kendala, artinya hanya menjangkau CEK.
- Terurai untuk lima produk, empat stasiun, 12 bahan, empat kanal, dan 10 pool: sekitar 2.032 baris, belum termasuk daftar aset, sewa, pinjaman, dan GL.
- `uji_periksa.py`: 37 dari 37 uji lulus. Registry asli lulus, dan 34 mutasi, folder kosong, serta daftar larangan yang tidak ada semuanya ditolak.
- 10 baris L3 acak dicocokkan ke langkah spec: GAS_PAK, LISTRIK_PAK, PAK_BAGUS_AKTUAL, CEK_POTONG, RESEP_ADONAN, POTONG_AKTUAL, KEMASAN_PAK, TAKARAN_BATCH, CEK_RESEP, dan REJECT_AKTUAL. Semuanya cocok dengan teks, data, dan UE langkahnya.
- Akun penampung: setiap baris ARUS atau SALDO berakun; setiap input menjangkau akun atau CEK (diuji validator).

## Belum selesai
- Engine E1, E3–E8 belum dibangun. Lapis 3 untuk 55 sub-industri lain dan 10 modul emiten juga belum.
- Iuran BPJS pekerja harian belum dihitung (L1.9).
- Pajak tangguhan belum ada (L1.13).
- Penghapusan piutang belum dipisah dari CKPN (L1.14).
- Produk KW dianggap terjual di bulan yang sama dan biayanya tidak dipisah (L2.E2.PDPT_GRADE2).
- Retur dianggap rusak dan tidak kembali ke persediaan (L2.E2.RETUR).
- Kode akun penampung masih usulan; pencocokan ke templat TB ada di repo.
- Registry belum dibangkitkan menjadi workbook atau artifact.
- Validator tidak menghitung angka. Keseimbangan neraca baru terbukti secara struktur; uji isi dengan data REKAAN belum dibuat.

## Penasihat P2 (Fable) atas v2
- Selesai: 10 temuan wajib P1 (1–7, 10, 15, 17).
- Sebagian: 8, 9, 11, 16, 18, 21, dan semua celah validator 23–30.
- Neraca seimbang secara aljabar. Namun kas menjadi penyeimbang, jadi beban yang hilang tidak tertangkap CEK_NERACA.
- Dari 45 mutasi baru buatan penasihat, 39 lolos validator v2. Status v2: **belum diterima**.
- Wajib sebelum membangun engine lain:
  - P2-01: varians tanpa lawan persediaan.
  - P2-02: dasar PPN tidak konsisten.
  - P2-04: tujuan penyusutan berupa teks bebas.
  - P2-09: input kendala (menunggu keputusan pemilik).
  - P2-10: uji prinsip 1 masih trivial.
  - P2-11: satuan dan jenis akun belum dicek.
  - P2-12: kelengkapan laporan dan CEK wajib.
  - P2-17: antarmuka harus menjadi kontrak ekspor per engine, dengan paket per sub-industri.
  - P2-18: antarmuka aset dan liabilitas operasi selain persediaan.
  - P2-19: validator masih terkunci ke pilot.
- Sebaiknya: P2-03, 05, 06, 07, 13, 14, 15, 16, 20. Catatan: P2-08.

## Fase 2: kuli per engine
### K7: E7 proyek dan kontrak, OPS-46
- periksa_bp: 0 gagal.
- 10 baris acak L3 cocok dengan langkah spec (OP-E1.2, OP-E1.4, OP-E2.1, OP-E3.4, OP-E4.1 dua baris, OP-E5.3, OP-E6.2, OP-E7.3).
- Akun penampung lulus aturan jenis dan jangkauan validator.
- Ragu, untuk ditinjau penasihat:
  - provisi kerugian dikali (1 − % selesai);
  - PPN termin dihitung atas dasar neto;
  - NILAI_RAB memakai SKEN_HARGA.
- Kandidat naik lapis: dimensi r dan i di skema, konstanta minggu per bulan, utang retensi subkon.
- Status: diterima sementara, menunggu penasihat engine.
### K4: E4 kohort biologis, PRD-06 dan PRD-07
- Kedua paket lulus periksa_bp dengan 0 gagal. 10 baris acak cocok dengan langkahnya.
- Ragu:
  - basis JAM_MESIN dipakai sebagai ekor-hari (perlu basis EKOR_HARI di enum);
  - penyesuaian nilai wajar saat panen;
  - biaya gabungan dialokasi menurut bobot.
- Catatan desain: input L1 TARIF_JAM_HARIAN dan HARI_LIBUR hanya punya konsumen di engine. Engine yang tidak memakainya membuat paket gagal prinsip 1. Di E4 ini diselesaikan lewat JAM_KURANG (kekurangan jam ditutup pekerja harian); secara model masuk akal.
- Status: diterima sementara.

### K2: lapis 3 E2 untuk PRD-17, 18, 21, 22, 23, 24, 25, 26
- Kedelapan paket ditambah PRD-03 (regresi) lulus dengan 0 gagal.
- 10 baris acak: 9 cocok persis. TARIF_BORONG di PRD-17 dirujuk ke PR-E7.1 (rekap upah); masih dapat diterima.
- Ragu:
  - jasa luar (subkon, sterilisasi) dimodelkan sebagai bahan jasa;
  - satu harga untuk semua kanal;
  - satuan campuran per produk.
- Kandidat naik lapis untuk E2:
  - baris biaya jasa luar;
  - harga terikat harga bahan;
  - KAP_JAM dan ORANG_PER_LINI disambungkan ke jam tersedia.
- Status: diterima sementara.
### K6: E6 armada dan trip, OPS-37, OPS-38, OPS-41
- Ketiga paket lulus dengan 0 gagal.
- 10 baris acak: 9 cocok. **Tidak cocok:** L3.OPS38.AWAK_HARI (gaji awak per hari kapal) dirujuk ke OP-E6.3, yang berisi penyusutan docking. Harus dipindah ke langkah gaji awak.
- Ragu:
  - docking dan kasbon masuk aset operasi lain, sehingga arus kas docking jatuh ke operasi;
  - harga beli dan harga jual unit lewat register L1.11.
- Kandidat naik lapis:
  - antarmuka aset tetap lain dari engine;
  - atribut kelas armada di register.
- Status: diterima sementara dengan satu perbaikan langkah.
### K8: E8 jam orang, OPS-50, OPS-52, OPS-53, OPS-54
- Keempat paket lulus dengan 0 gagal. 10 baris acak cocok.
- Perlu dicek penasihat:
  - OPS-52 memodelkan THR dan utang gaji di engine, sehingga berisiko tumpang tindih dengan L1.9 THR untuk tenaga yang ditempatkan;
  - POOL_PENY berbasis jam mesin di sub-industri tanpa alat (pembagi nol).
- Kandidat naik lapis: utang gaji dan BPJS di L1; uang muka dinas.
- Status: diterima sementara.
### K3: E3 konversi yield, PRD-01, 02, 05, 11, 12, 14, 16, 19, 45
- Kesembilan paket lulus dengan 0 gagal. 10 baris acak cocok.
- **Wajib diperbaiki:** kolom sumber PETA-PRD-16 dan PETA-PRD-45 masih menyalin angka dan kode emiten benchmark dari flowchart. Kolom sumber PETA harus dibersihkan sebelum dirilis.
- Celah nyata yang lolos validator:
  - PRD-45 DEPLESI dan AKRESI berupa SUBTOTAL tanpa akun, sehingga tidak masuk neraca maupun laba rugi;
  - PRD-16 ASET_KONTRAK tanpa lawan.

  Validator belum menangkap baris ber-FSLI beban atau aset yang berupa SUBTOTAL tanpa sumber berakun.
- Belum: rendemen per pemasok (PR-E2.4 di PRD-01 dan PRD-02) menunggu dimensi pemasok.
- Status: diterima sementara.
### K5: E5 kapasitas × waktu, OPS-40, 43, 48, 51, 55, 56
- Keenam paket lulus dengan 0 gagal. 10 baris acak cocok.
- Tabrakan folder parts dengan K3 sudah diperiksa: OPS-40 tidak lagi merujuk L2.E3, dan bangun_K3 tidak memuat OPS-40.
- Ragu:
  - uang pangkal diakui lewat tarif efektif;
  - PB1 dan service charge digabung;
  - sewa garis lurus tanpa aset sewa garis lurus;
  - properti investasi belum punya saldo.
- Belum: OPS-55 OP-E5.1 (kas per metode bayar).
- Status: diterima sementara.
### K1: E1 arus persediaan, OPS-27 sampai 36 (kecuali 33) dan PRD-13
- Kesepuluh paket lulus dengan 0 gagal.
- 10 baris acak: 9 cocok. **Lemah:** PRD13.TITIK_PESAN_SKU dirujuk ke PR-E1.6 (proyeksi kg calon benih), bukan langkah titik pesan.
- Ragu:
  - beban penjualan engine digabung dalam satu pintu (gaji SPG, selisih kas);
  - waktu pengakuan BBN;
  - empat CEK tambahan tanpa tie_ref.
- Kandidat naik lapis: selisih kas dan piutang karyawan di L1; rincian beban penjualan engine; selisih kurs pembelian.
- Status: diterima sementara.

## Penasihat P3a (Fable): E1, E3, E4
- Status: **E1, E3, dan E4 belum diterima.** Ada 9 temuan wajib, dan 5 dari 7 mutasi salah buatan penasihat lolos validator.
- Wajib:
  - PRD-45: deplesi, akresi, dan properti tambang tanpa akun.
  - PRD-16: aset kontrak tanpa lawan pendapatan.
  - OPS-30 dan OPS-27/36: gaji masuk akun beban penjualan atau tol, sehingga terhitung ganda dengan L1.9.
  - E1 punya dua jalur kirim dan komisi.
  - PRD-45: royalti dimodelkan sebagai bahan.
  - E3: neraca massa tautologis.
  - CEK identitas dipakai untuk memenuhi tie di PRD-16, 01, 11, 45, dan E4.
  - Validator perlu aturan 19–21.
  - IF beban keuangan.
- Rencana mandor:
  1. Keraskan validator dengan aturan 19, 20, 21, 23, 25, ditambah uji isi data REKAAN (22).
  2. Kartu perbaikan untuk K1, K3, dan K4.

## Penasihat P3b (Fable): E5, E6, E7, E8
- Status: **E5–E8 belum diterima.** Ada 10 temuan wajib, dan 5 dari 11 mutasi lolos validator.
- Wajib:
  - E8: varians saling meniadakan.
  - E5 dan E8: HPP berakun ganda.
  - E6: BBM dan perawatan tidak menutup semua input.
  - E5 dan E7: PPN atas uang muka.
  - OPS-52: dimensi s kosong.
  - E6: capex per unit belum ada.
  - CEK identitas.
  - Validator V1–V4.

## Fase 3: perbaikan (mandor)
- Validator:
  - aturan 19 (arus laba rugi sampai laba bersih tanpa lewat saldo);
  - aturan 20 (subtotal beban, aset, atau provisi butuh sumber berakun; uang yang dicatat di lapis 1 lewat antarmuka diakui);
  - aturan 21 (input Rp MEMO tidak boleh hanya mencapai CEK);
  - aturan 23 (CEK definisi; rujukan yang sama dengan selektor berbeda dikecualikan);
  - aturan 25 (kunci akun unik; ASET_KONTRAK di K5 diganti ASET_KONTRAK_E5);
  - V3: evaluator angka acak `evaluasi.py`, yang menolak CEK tie yang selalu nol.
- Lapis 1 dan antarmuka:
  - Antarmuka baru: SDM_DISERAP, PDPT_INTERNAL, DASAR_PPN, BEBAN_KEUANGAN, ASET_TETAP_LAIN, CAPEX_LAIN, PENY_LAIN.
  - L1.9.CEK_SDM_BERSAMA.
  - Eliminasi penjualan internal dari pendapatan, beban pokok, pembelian, dan PPN.
  - PPN keluaran dari DASAR_PPN.
- `tambal_engine.py` diterapkan ke semua engine:
  - PORSI_BERSAMA mengalikan semua rujukan biaya bersama;
  - PORSI_INTERNAL;
  - upah variabel memakai ekspor milik engine sendiri.
- `bangun_registry.py` tidak lagi menghapus berkas kuli.
- Uji negatif 55 dari 55 lulus setelah perubahan.
- Kartu perbaikan R1–R8 dijalankan.

## R2 (E2 lapis 3: PRD-17, 18, 21–26). Diterima sementara.
- Validator: 8 dari 8 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- Sampel PRD-23:
  - Cocok: SELISIH_PAKAI_STD (PR-E2.3), KG_TEMBAGA_M (PR-E4.1).
  - Lemah: M_KELUAR_EXTRUDER (PR-E4.4 adalah potong cacat). Ini tidak memblokir.
- Penampung:
  - Pembanding GL kini AKTUAL berakun.
  - Ragu: OVH_GL berakun MAP (memo pemetaan). Usulan: akun agregat overhead pabrik, kandidat naik lapis.
  - Risiko hitung ganda NILAI_CETAKAN dengan L1.11 dicatat.
- BELUM: jalur jasa luar di E2 (subkon, sterilisasi) sebagai kandidat naik lapis.

## R8 (E8: OPS-50, 52, 53, 54). Diterima sementara.
- Validator: 4 dari 4 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- Varians: VARIANS_P sudah dihapus, HPP = BIAYA_LAYANAN, dan IF_HPP menambah VARIANS sekali. Saya cek di CSV, dan varians tidak lagi saling meniadakan.
- HPP berupa SUBTOTAL tanpa akun. Sudah saya cek.
- Sampel OPS-52 cocok: SERAGAM_UNIT (OP-E2.2), AKRUAL_THR_ORANG (OP-E4.2).
- Ragu: anggota s OPS-52 adalah rancangan kuli, karena tidak ada halaman FA di flowchart. Perlu dikonfirmasi pemilik.
- BELUM: utang BPJS di lapis 1, sebagai kandidat naik lapis.

## R6 (E6: OPS-37, 38, 41). Diterima sementara.
- Validator: 3 dari 3 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- Partisi input: kelompok LAIN ditambah, dengan CEK_PAKAI_BEBAN. Saya cek baris BEBAN_INPUT_LAIN, dan akunnya berupa beban pokok.
- Docking dan unit baru masuk lewat IF_ASET_TETAP_LAIN, IF_CAPEX_LAIN, dan IF_PENY_LAIN. Saya cek baris IF_ASET_TETAP_LAIN.
- AWAK_HARI OPS-38 dipindah ke langkah PAY P-A.
- Masalah (sebaiknya): IF_CAPEX_LAIN dikurangi nilai buku unit yang dilepas, sehingga dasar PPN masukan lapis 1 ikut turun. Tugas mandor: antarmuka IF_PELEPASAN_LAIN di lapis 1 → BELUM.
- BELUM: pelepasan unit lama lewat register L1.11; langkah capex unit OPS-37 dan OPS-38 tidak ada di spec.

## R5 (E5: OPS-40, 43, 48, 51, 55, 56). Diterima sementara.
- Validator: 6 dari 6 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- HPP_T dan HPP_Q kini SUBTOTAL tanpa akun.
- Keputusan mandor tentang IF_DASAR_PPN: rumus kuli diterima, yaitu PDPT_NETO − DIAKUI_MUKA − SELISIH_SEWA + TERIMA_MUKA.
  - PPN terutang saat uang muka diterima.
  - Pendapatan yang diakui dari uang muka tidak dipajaki lagi.
  - Kalimat di kartu R5 keliru, dan pembacaan kuli yang benar.
- Komisi OPS-48 kini lewat L1.8 saja, tidak ganda.
- Ragu (catatan): OPS-51 punya dua jalur uang pangkal, dan F_GEDUNG memakai seluruh nilai buku. OPS-56 nilai properti = nilai tercatat GL.
- BELUM:
  - OPS-55 OP-E5.1: kas per metode bayar, kandidat naik lapis.
  - OPS-43 sewa alat TKBM belum punya baris.
  - Akun properti investasi tersendiri.

## R4 (E4: PRD-06, PRD-07). Diterima sementara.
- Validator: 2 dari 2 lulus dengan 0 gagal. Sudah saya jalankan ulang. PRD-08, 09, dan 10 kini tidak lagi gagal di E4.NW.
- NW kini PORSI_NW × (BIO_BIAYA + ADJ_NW), bersumber dari saldo berakun. Pengukuran pasar dipindah ke NW_UKUR (memo).
- CEK biaya kohort, flok, dan kelompok kini lawan data aktual (register atau laporan tutup flok).
- Biaya plasma dikapitalisasi ke persediaan hasil. Perlu dikonfirmasi pemilik, karena spec F6 menyebut beban pokok kemitraan.
- Afkir dijual lewat PDPT_SAMPINGAN. FCR dibandingkan dengan rekap aktual (kuantitas, hanya CEK: INFO).
- Catatan untuk penasihat akhir: risiko hitung ganda baris AKTUAL yang memakai akun yang sama dengan baris model.
- BELUM: tanaman menghasilkan (IF_ASET_TETAP_LAIN) diputuskan di R10 (PRD-08 sampai 10).

## R7 (E7: OPS-46). Diterima sementara.
- Validator: lulus dengan 0 gagal. Sudah saya jalankan ulang.
- BIAYA_SUBKON dan BIAYA_SEWA_I kini ARUS berakun, dan induknya SUBTOTAL.
- IF_DASAR_PPN mencakup uang muka diterima; pencairan retensi tidak dipajaki lagi.
- CEK identitas diganti pembanding nyata. CEK_TERMIN_KUM dan CEK_KURVA_S ditambah.
- Ragu (catatan): BIAYA_KARTU diubah dari AKTUAL menjadi ASUMSI MEMO karena masuk_ke mensyaratkan ASUMSI. Isinya data kartu proyek (aktual). Usulan untuk penasihat akhir: izinkan masuk_ke ke AKTUAL, atau ganti dengan rujukan langsung. Validator tidak dilonggarkan sekarang.
- BELUM: biaya dari engine lain ke EAC proyek, dan akun upah langsung proyek. Keduanya kandidat naik lapis.

## R1 (E1: 10 sub-industri). Dikembalikan sebagian.
- Validator: 10 dari 10 lulus dengan 0 gagal, menurut laporan kuli.
- Diterima:
  - gaji ganda dengan L1.9 dipindah ke headcount atau jam orang L1.9;
  - jalur tunggal kirim dan komisi;
  - IF_BEBAN_KEUANGAN;
  - pool gudang pembanding GL;
  - rabat per prinsipal;
  - PRD-13 titik pesan dipindah ke PR-E4.5.
- Ditolak dan dikembalikan:
  1. PRD-13.BIAYA_PROSES_RP lewat BELI_RP hanya meminjam akun tanpa menampung uang (prinsip 1).
  2. TUTUP_KASIR harus dibandingkan dengan penjualan kotor.
  3. Upah teknisi OPS-32 dan mekanik OPS-34 masih di luar L1.9 (gaji ganda).
- Revisi R1 diterima sementara:
  - PROSES_KAP kini ARUS berakun PERS_DAGANG, lalu ke HPP saat terjual.
  - CEK tutup kasir lawan PDPT_KOTOR.
  - Teknisi dan mekanik lewat L1.9.HC[k=JUAL].
- Ragu: kelompok JUAL untuk teknisi dan mekanik. Kandidat naik lapis: kelompok SDM jasa purna jual.

## R3 (E3: PRD-01, 02, 05, 11, 12, 14, 16, 19, 45). Diterima sementara.
- Validator: 9 dari 9 lulus dengan 0 gagal. Seluruh paket: 54 dari 56 lulus, sisa 4 gagal di PRD-15 dan PRD-20 (CEK_PDPT identitas, milik R9).
- PRD-45:
  - properti tambang lewat IF_ASET_TETAP_LAIN;
  - deplesi masuk HPP dan IF_PENY_LAIN;
  - provisi reklamasi menjadi saldo liabilitas;
  - akresi masuk beban keuangan;
  - royalti jadi beban pokok tanpa persediaan.
- PRD-16 aset kontrak berakun dengan lawan pendapatan progres. Pendapatan total = termin + (progres − termin) = progres.
- Neraca massa kini lawan susut terukur.
- Ragu: royalti tanpa utang dan PPN, sehingga efeknya tunai. Komisi kanal ikut pendapatan progres.
- BELUM:
  - liabilitas kontrak dan biaya menurut progres (PRD-16 PR-E5.5);
  - rendemen per pemasok (PRD-01 dan 02 PR-E2.4);
  - utang royalti.

## R9 (PRD-04, 15, 20). Diterima sementara.
- Validator: 3 dari 3 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- PORSI_BERSAMA per engine (6 baris) dan PORSI_INTERNAL di PRD-20 (kanal transfer ke produksi mebel). Saya cek masuk_ke-nya.
- CEK_PDPT kini memakai volume faktur aktual lawan model. Ini pembanding nyata untuk volume. Pembanding Rp GL: catatan.
- BELUM: PR-E8.6 pemecahan varians di PRD-15 dan 20; laba antar-engine di persediaan akhir.

## R11 (OPS-44, PRD-47, OPS-49). Diterima sementara.
- Validator: 3 dari 3 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- PORSI_BERSAMA per engine. PRD-47 punya PORSI_INTERNAL pasokan E2 ke E7, dengan harga transfer = HPP_UNIT, dan CEK_ELIMINASI_INTERNAL.
- Ragu: CEK_NILAI_TARIF OPS-44 hampir selalu nol. Biaya armada E6 di OPS-44 yang dibebankan ke kontrak E7 berisiko terhitung ganda kalau EAC juga memuatnya. Bawa ke penasihat akhir.
- BELUM: PRD-47 PR-E4.1 kapasitas truk mixer.

## R12 (OPS-33, 39, 42). Diterima sementara.
- Validator: 3 dari 3 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- 7 baris PORSI_BERSAMA. Transfer bahan OPS-33 dari E1 ke dapur E2 kini bernilai harga rata-rata dan dieliminasi lewat PORSI_INTERNAL. CEK kuantitas memakai E2.BELI_UNIT.
- Celah validator yang dilaporkan kuli: aturan Rp MEMO hanya mengenali satuan persis "Rp". TALANGAN_BULAN (Rp/bulan) lolos. Mandor akan memperketat.
- Validator: aturan Rp MEMO diperketat ke satuan 'Rp/...'. Hanya OPS-39.TALANGAN_BULAN yang tertangkap, dan sudah dikembalikan ke R12.

## R10 (PRD-08, 09, 10). Diterima sementara.
- Validator: 3 dari 3 lulus dengan 0 gagal. Sudah saya jalankan ulang.
- PORSI_BERSAMA E4 dan E3, ditambah CEK_PORSI_BERSAMA. PORSI_INTERNAL E4 ke pabrik sendiri.
- 4 CEK identitas berantai diganti pembanding nyata (BIO_GL, COGM_KARTU, restan fisik).
- Keputusan: tanaman tetap lewat jalur aset biologis E4, bukan L1.11.
- Celah validator: identitas lewat definisi engine berantai belum tertangkap evaluator. Saya bawa ke penasihat akhir.
- BELUM: capex TBM di arus kas investasi (E4 IF_CAPEX_LAIN); bunga dikapitalisasi pada TBM.

## Mandor: lapis 1 tambahan
- L1.14.TALANGAN, HARI_TAGIH_TALANGAN, dan PIUTANG_TALANGAN (akun baru PIUTANG_TALANGAN), masuk MK_ASET.
- Antarmuka baru PELEPASAN_LAIN (nilai buku aset engine yang dilepas), masuk AK_INVESTASI. IF_CAPEX_LAIN kembali bruto. Wajib diekspor semua engine; isi bawaan NOL lewat tambal.
- Setelah dibangun ulang: 55 dari 56 lulus. OPS-39 menunggu revisi R12, dan E6 menunggu revisi R6.
- Revisi R6 (PELEPASAN_LAIN) dan R12 (talangan ke L1.14) diterima. **Seluruh paket: 56 dari 56 lulus dengan 0 gagal. Uji negatif: 55 dari 55 mutasi ditolak.**

## Penasihat P4 (Fable): tinjauan akhir
Ada 28 temuan, 9 di antaranya wajib. Laporan lengkap ada di riwayat sesi. Ringkasan dan tindak lanjutnya ada di bagian berikut.

## Putaran 4: perbaikan dari temuan P4
### Dikerjakan mandor
1. **IF_SDM_DISERAP mengalikan porsi dua kali** (P4-1). Penyebabnya, tambal_engine membungkus baris ekspor itu sendiri. Sekarang baris itu dibentuk ulang secara kanonik dan tidak dibungkus.
2. **evaluasi.py** (P4-17 dan 18):
   - kunci AWAL dan selektor kini disanitasi, sehingga tidak ada lagi kutip bersarang;
   - pembagian dengan nol pada isian acak tidak lagi dibaca sebagai NaN;
   - sel yang hanya punya satu pengisi dinilai sama dengan pengisinya;
   - CEK tie yang bernilai NaN dihitung gagal.
   
   Hasilnya, dari 1.487 CEK hanya 0 yang tak terbaca. Evaluator baru menangkap CEK_ALOKASI T4 di PRD-15 dan PRD-20 sebagai identitas.
3. **Aturan validator baru:**
   - aturan 26: angka aktual Rp tidak boleh mengalir ke baris model berakun tanpa penjaga STATUS;
   - pengisi dan sel harus sejenis: AKTUAL mengisi AKTUAL, ASUMSI atau RUMUS mengisi ASUMSI;
   - masuk_ke ke lapis umum hanya ke sel yang catatannya "diisi lapis khusus".
   
   Uji negatif: 57 dari 57.
4. **Lapis 1:**
   - L1.9.HC dipecah menjadi HC_DASAR + HC_KHUSUS. Lapis 3 kini mengisi HC_KHUSUS, sehingga tenaga penjualan lain tetap bisa diisi.
   - Ditambah UTANG_GAJI, UTANG_BPJS, PAJAK_TANGGUHAN_SALDO, dan PAJAK_TANGGUHAN. Laba bersih, arus kas operasi, dan total aset ikut disesuaikan.
   - Ditambah antarmuka LABA_LEPAS_LAIN. PELEPASAN_LAIN kini berisi hasil kas, dan arus kas operasi mengeluarkan laba pelepasan.
5. **Bug lapis 1 yang ditemukan uji neraca:**
   - L1.11.HASIL_JUAL masuk arus kas investasi **setiap bulan**. Sekarang lewat L1.11.KAS_LEPAS, yang hanya terisi di bulan pelepasan.
6. **Uji neraca skalar** (`/home/claude/uji/`):
   - cara: bulan pertama dari nol, satu anggota per dimensi, isian acak;
   - hasil: 56 dari 56 paket tanpa isian penggeser neraca.
   - Batas uji ini: metode kas tidak langsung membuat pos modal kerja yang hilang tetap seimbang. Mutasi "UTANG_BPJS dibuang dari MK_LIAB" **tidak tertangkap**. Jadi uji ini hanya menangkap arus kas atau laba rugi tanpa lawan neraca. Ini bukan uji REKAAN multi-periode.
### Dikerjakan kuli (R13–R18), semua diterima sementara setelah bangun ulang bersih
- **R13:**
  - TERMIN_BULAN kini RUMUS dari PDPT_NETO kanal kontrak;
  - liabilitas kontrak dan utang royalti ditambah;
  - CEK_ALOKASI T4 di PRD-15 dan PRD-20 kini lawan OVH_GL;
  - harga transfer PRD-20 = biaya.
- **R14 (E6):**
  - PELEPASAN_LAIN = hasil kas, dan LABA_LEPAS_LAIN ditambah;
  - unit kelolaan dipisah dari unit lama;
  - amortisasi saldo pembuka (sisa umur).
- **R15 (E7):**
  - BIAYA_KARTU kembali AKTUAL;
  - sel BIAYA_ENGINE_LAIN masuk BIAYA_KUM dan EAC (armada OPS-44);
  - mobilisasi punya akun sendiri;
  - mode nilai kontrak langsung;
  - PRD-47 kirim satu jalur.
- **R16 (E5):**
  - DASAR_PPN × (1 − PORSI_INTERNAL);
  - komisi OPS-55 lewat L1.8;
  - properti investasi dengan akun K5_PROP_INV. Ragu: tanpa penyusutan.
- **R17 (OPS-33, 39):**
  - CEK_KURSI_POS;
  - CEK_TRANSFER_RP;
  - komisi platform satu jalur;
  - CEK kargo bukan milik.
- **R18:**
  - CEK_TRANSFER_RP di PRD-08, 09, 10;
  - PENY_CETAKAN memakai nilai model;
  - OVH_GL menjadi RUMUS dari L1.16 menurut atribut KELOMPOK_GL, tanpa akun MAP.
### Hasil bangun ulang bersih (`alat/bangun_semua.sh`)
- 56 dari 56 lulus dengan 0 gagal.
- Uji negatif 57 dari 57.
- Uji neraca skalar 56 dari 56.
- Pindaian nama terlarang di peta: bersih.

## Penasihat P5 (Fable): verifikasi
- Hasil: 7 SELESAI, 4 SEBAGIAN, 0 TIDAK.
- Masalah baru N1–N5:
  - N2 dan N3 (celah validator) sudah ditutup mandor. Masuk_ke ke L1 kini lewat daftar tetap. Aturan 26 kini mengupas AWAL, penjaga STATUS, dan BULAN_PERTAMA. Dua mutasi ditambah, sehingga uji negatif menjadi 59 dari 59.
  - N1 ditutup R19.
- Penghapusan piutang: tidak perlu akun sendiri; alasannya ditulis di catatan CKPN_BEBAN.

## R19 (PRD-08, 09, 10, OPS-33, PRD-15, PRD-20, OPS-44). Diterima.
- Harga transfer = biaya, dengan skenario dinetralkan di kedua sisi. Saya cek di PRD-09: sisi jual HPP_KG/(1+SKEN_HARGA) dan sisi beli dibagi faktor skenario bahan dan refaksi, sehingga engine kembali ke HPP_KG.
- OVH_GL di PRD-15 dan PRD-20 menjadi RUMUS dari L1.16.
- OPS-44 punya penjaga pendapatan E6 kosong.

## Status akhir rilis
- Bangun ulang bersih: 56 dari 56 lulus dengan 0 gagal.
- Uji negatif: 59 dari 59.
- Uji neraca skalar: 56 dari 56.
- **BELUM (wajib sebelum back test):**
  - uji REKAAN multi-periode berdimensi dengan KUNCI.md tulisan tangan;
  - pembangkit TB atau workbook yang menghitung hanya RUMUS dan ASUMSI sebagai pembawa akun, supaya GL tidak masuk lewat dua pintu (P4-9);
  - pengujian neraca pembuka dari TB.
- **BELUM (boleh tercatat):**
  - rendemen per pemasok (PRD-01, 02);
  - pemecahan varians PR-E8.6 (PRD-15, 20);
  - kas per metode bayar (OPS-55);
  - kapasitas truk mixer (PRD-47);
  - sewa alat TKBM (OPS-43);
  - bunga dikapitalisasi dan capex TBM di arus investasi (PRD-09, 10);
  - BPJS pekerja harian;
  - jalur jasa luar E2;
  - kelompok SDM purna jual;
  - penyusutan properti investasi (OPS-56);
  - biaya kontrak menurut progres (PRD-16);
  - dasar komisi kanal proyek;
  - mode jasa tanpa kepemilikan barang (OPS-39);
  - atribut kelompok GL di L1.16;
  - kode akun final;
  - laba antar-engine di persediaan (kini nol karena harga transfer = biaya);
  - keputusan pemilik soal input kendala;
  - keputusan pemilik soal kapitalisasi plasma (R4) dan anggota s OPS-52 (R8).

## Fase 5 (13 Des 2026): cakupan IDX-IC
### Pemulihan
- Sesi lama terputus; dikerjakan ulang dari RILIS-TB-BP-56.zip dan fase5-spec-IDX.zip. Bangun ulang bersih identik dengan rilis: 56 dari 56 lulus, uji negatif 59 dari 59, neraca skalar seimbang.
- `spec56.json` dan `scan.json` dibangkitkan ulang dari repo Flowchart Factory (hanya dibaca). `larangan.txt` disusun ulang (nama entitas grup dan kode emiten pembanding di spec); mungkin tidak sama persis dengan versi asli.
- Dua skrip kuli (K3, K8) membaca peta asli dari luar rilis; bahannya dipindah ke `alat/kuli/K3/peta_asli` dan `alat/kuli/K8/peta_asli`.
- Revisi spec SX1–SX3, PRD-80, tambahan lapis 1, dan engine E12 dari sesi lama hilang; dikerjakan ulang. Tinjauan Fable atas spec diulang (P6).
### Penasihat P6 (Fable): spec, peta, rancangan engine, lapis umum
- Vonis: A–D layak dengan perbaikan; 5 spec tidak layak sebelum diperbaiki (PRD-57, PRD-66, PRD-65, OPS-79, OPS-64). 50 temuan WAJIB per spec (B-01–B-50), 38 temuan lintas (T1–T38). Laporan: `idx/LAPORAN-P6.md`. Keputusan mandor: `idx/KEPUTUSAN-P6.md`.
### Mandor
- Peta cakupan: remap pasca-tinjauan, engine final, kolom `paket_alternatif` (semua 56 paket lama kini terjangkau).
- Alat: engine dua digit; `gabung_spec.py` (spec-induk, list-induk; tulis atomik); `peta_baru.sh`; `cek_spec.py`.
- Lapis 1: 12 antarmuka baru, pajak final, OCI, kurs, derivatif, kas dibatasi lain, cek bunga dikapitalisasi. 56 paket lama tetap 0 gagal; uji negatif 59 dari 59; neraca skalar seimbang; `beda_awal.py L1.1.KURS` 0 gagal di 56 paket.
### Revisi spec
- SX5 (PRD-80 baru): 8 halaman, 20 simpul, 28 baris, 6 tie; cek_spec 0 gagal.
- SX2 (PRD-60, 61, 65, 66, 71, 72): semua B-17–B-30 dikerjakan; cek_spec 0 gagal. Ragu: mode pelunasan cukai, dasar PPN hasil tembakau, tarif PPh final properti perlu konfirmasi.
- SX3 (OPS-62, 63, 64, 67, 68, 79) dan SX4 (OPS-69, 70, 73, 74, 76): semua B-31–B-50 dikerjakan; cek_spec 0 gagal. Keputusan kanal tambahan dicatat di KEPUTUSAN-P6.
- SX1 (PRD-57 hulu, OPS-58, PRD-59, PRD-77, OPS-78, OPS-75): B-01–B-16 dikerjakan; cek_spec 0 gagal. Kuli menukar arah cabang ya/tidak di 28 simpul keputusan yang terbalik. Arah cabang di spec lain belum diperiksa; hanya memengaruhi gambar alur, tidak memengaruhi registry (BELUM, boleh tercatat).
- Seluruh 24 spec final: 24 dari 24 cek_spec 0 gagal.
### K14: E10 berlangganan + OPS-74 (E10, E8). Diterima sementara.
- Validator 0 gagal, neraca skalar seimbang; saya jalankan ulang sendiri.
- SDM langsung yang dipikul E10 dibagi tiga: dikapitalisasi (aset perangkat lunak), beban riset (IF_PL_LAIN), sisanya pool operasi ke HPP; dijaga CEK_KAPITAL. Tidak ganda dengan lapis 1.
- Catatan: beban riset masuk "lain-lain" di dalam laba usaha (kandidat baris beban riset tersendiri). Mode tagih sebagai porsi prabayar per plan. Provisi kontrak merugi tinggal di E10 karena E8 tanpa EAC.
- Kandidat naik lapis: CEK L1.8.KOMISI_PCT kosong untuk kanal engine yang mengkapitalisasi komisi; pungutan regulator; EAC untuk E8.
- BELUM: pelepasan perangkat pelanggan; PETA OP-E1.1 dan OP-E2.5.
### Mandor: perubahan validator dan bangun
- Prinsip 1: input lapis umum bercatatan "dibaca engine" (L1.17.SKEN_*, L1.9.TARIF_JAM_HARIAN, L1.1.STATUS) yang tidak dirujuk sama sekali di paket kini INFO "tidak dipakai paket ini". Input yatim tetap gagal (uji negatif 59 dari 59). Alasan: paket tanpa bahan atau pekerja harian (holding, agen) terpaksa menyambung skenario ke beban yang tidak relevan.
- `bangun_semua.sh`: membaca semua skrip kuli otomatis, menjalankan blok tambal fase 5, dan putaran kedua skrip kuli K13+ setelah tambal (skrip yang membaca PORSI_BERSAMA engine lain).
### K13: E9 holding + OPS-64. Dikembalikan sebagian.
- Validator 0 gagal, neraca skalar dan beda_awal lulus. Mutasi investasi ditutup lewat NONKAS dan ARUS; piutang dividen digabung ke saldo investasi.
- Dikembalikan: skenario bahan dan energi pada beban jasa pendukung, upah harian, hari kerja sebagai basis piutang dividen, CEK_POSISI_USAHA; semuanya dibuat hanya untuk lolos prinsip 1.
- Kandidat naik lapis: dividen diumumkan dan utang dividen; pemindahan AKUM_OCI ke saldo laba saat pelepasan NW_OCI; piutang bunga dan amortisasi surat utang; titipan kas pihak berelasi ke pendanaan.
### K16: E12 agen + OPS-67. Diterima sementara.
- Validator 0 gagal, neraca skalar dan beda_awal lulus (saya jalankan ulang lewat bangun_semua).
- Promo dibatasi pendapatan, kelebihan ke beban penjualan engine; refund agen lewat dana titipan; kas dibatasi lewat PORSI_PENAMPUNG.
- Catatan untuk penasihat akhir: pembanding non-GL bernilai Rp (GTV sistem) harus berakun karena aturan input Rp MEMO; akun cermin tidak bermakna. Promo lewat IF_BEBAN_JUAL_ENGINE ikut dasar PPN masukan lapis 1 (DASAR_BELI_LAIN).
### K18: blok cukai, garansi, pengembangan, kemasan beredar di E2/E3 + PRD-66, PRD-65. Diterima sementara.
- 26 paket lama pemakai E2/E3 tetap 0 gagal dan seimbang. PRD-66 dan PRD-65 0 gagal.
- Kandidat naik lapis: PPN hasil tembakau dibayar di muka saat tebus pita; liabilitas diskon dan retur sebagai saldo; cadangan penurunan nilai persediaan yang dibukukan.
### K17: blok konsesi dan pustaka konten di E5 + OPS-75. Diterima sementara.
- 9 paket E5 tetap 0 gagal dan seimbang. Tiga mode konsesi lewat PORSI_DIJAMIN; aset konten di aset operasi lain (arus operasi).
- Kandidat naik lapis: antarmuka arus pendanaan dari engine (pembayaran liabilitas konsesi kini di operasi); ECL aset keuangan konsesi; PPN atas pendapatan konstruksi nonkas.
- Revisi K13 diterima sementara: skenario, upah harian, CEK tambahan dihapus; POSISI_USAHA ditandai "hanya penyajian". OPS-64 validator 0 gagal, neraca dan beda_awal lulus (saya jalankan ulang).
- Validator (mandor): pengecualian "dibaca engine" kini berlaku bila input tidak menjangkau apa pun di paket (L1.1.HARI_LIBUR ditandai), juga untuk aturan driver biaya; kelas INFO "input penyajian" untuk ASUMSI bercatatan "hanya penyajian" yang sampai ke laporan. Uji negatif tetap 59 dari 59.
### K15: E11 pengembang + PRD-72 (E11, E5). Diterima sementara.
- Validator 0 gagal, neraca skalar dan beda_awal lulus (bangun ulang penuh).
- Liabilitas kontrak neto per proyek, akresi uang muka > setahun, dana KPR ditahan di aset operasi lain E11, PPh final atas kas, bunga dikapitalisasi unit belum terjual.
- BELUM: PPh final sewa, penyusutan, dan nilai wajar properti investasi di E5 (PETA PR-E7.4, PR-E7.6, F20, F21); pemindahan persediaan ke properti investasi.
### Mandor: antarmuka BEBAN_JUAL_NONKAS
- Dilaporkan K14, K15, K16: beban penjualan engine yang nonkas (amortisasi komisi) atau tanpa PPN (promo ke pengguna) ikut dasar PPN masukan dan utang lain-lain lewat L1.13.DASAR_BELI_LAIN. Antarmuka baru BEBAN_JUAL_NONKAS dikurangkan dari dasar itu; bawaan NOL. Engine E10, E11, E12 perlu mengekspornya (putaran perbaikan).
- Bangun ulang penuh: 64 paket, 0 gagal; neraca skalar dan beda_awal kurs lulus di 64 paket.
### K19: PRD-57, PRD-80, PRD-59. Diterima sementara, satu butir ke putaran perbaikan.
- Ketiganya validator 0 gagal, neraca skalar dan beda_awal lulus; tanpa akun baru.
- Perbaikan: PRD-59 harga transfer bibit E3 → E4 memakai ASUMSI standar, bukan biaya (melanggar aturan harga transfer = biaya; laba internal tidak tereliminasi). Alasan kuli: rumus sirkular lewat BELI_MASUK.
- Ragu untuk penasihat: PRD-57 sumur kering dan penurunan nilai masuk HPP; ARO tanpa kapitalisasi aset; PRD-80 kredit produk ikutan menurut massa; PRD-59 pembanding penilai memakai akun aset biologis.
- Kandidat naik lapis: kelas beban di luar HPP (penghapusan, penurunan nilai), kapitalisasi ARO, jalur penyisihan NRV, piutang klaim asuransi di engine.
- BELUM: PRD-80 pemulihan logam mulia (PR-E4.5) dan suku cadang kritis (PR-E6.5); PRD-59 penyisihan NRV kayu (PR-E6.6).
### K23: OPS-68 (E12+E8), OPS-70 (E1+E12), OPS-73 (E12+E10). Diterima sementara.
- Ketiganya validator 0 gagal, neraca skalar dan beda_awal lulus; tanpa akun baru; tanpa input yang disambung demi prinsip 1.
- Ragu: nama akun E12 bernuansa perjalanan dipakai untuk iklan penjual (OPS-70); dompet tidak termasuk kas dibatasi (OPS-73 T2); provisi retur, sengketa, denda hanya menunjuk L1.12.PROVISI.
- Kandidat naik lapis: provisi berbasis driver (retur, sengketa, klaim, denda); dompet berizin di kas dibatasi E12; nama akun E12 generik; fee kinerja di E12.
- BELUM: OPS-70 OP-E5.5; OPS-73 OP-E7.4, OP-E8.4.
### K22: OPS-78 (E3+E10), OPS-76 (E10+E5), OPS-69 (E5+E10). Diterima sementara, dua butir ke putaran perbaikan.
- Ketiganya validator 0 gagal, neraca skalar dan beda_awal lulus; 3 akun baru.
- Diturunkan menjadi catatan: huruf dimensi yang sama di dua engine (o, w, t, g di E5 dan E10) sah menurut BP-SKEMA §2 (arti huruf engine berlaku dalam engine itu); lapis 3 mengisinya lewat masuk_ke ke baris engine tertentu. Yang sengaja dipakai bersama hanya kanal c. Pembangkit TB atau workbook harus memperlakukan huruf engine sebagai lokal.
- Perbaikan 2 (blok konsesi E5): mode amortisasi garis lurus untuk hak dan izin; kini disiasati lewat SISA_LALIN, amortisasi nol bila tidak ada lalu lintas terjual.
- Ragu: OPS-78 provisi pembongkaran dibebankan, tidak dikapitalisasi; pungutan E5 atas pendapatan neto; jumlah PORSI_SITUS/PORSI_PITA tanpa CEK.
- Kandidat naik lapis: aset hak ambil-atau-bayar; piutang kompensasi pemerintah; dimensi jenis (gas/air) di E10; kapitalisasi provisi pembongkaran; utang interkoneksi per mitra.
### K20: PRD-61, PRD-71, PRD-60, OPS-63 dan K21: OPS-58, OPS-62, OPS-79, PRD-77. Diterima sementara.
- Terhenti karena batas pemakaian 5 jam, dilanjutkan setelah pulih. Ketiga uji lulus. K20 menambah `alat/tambal_k20_blok.py` (royalti, rabat dan hak kembali, PPnBM, persediaan usang di E2; kapitalisasi pengembangan di E7/E8), masuk bangun_semua.
- Kandidat naik lapis (K21): akun provisi E5 bernama netral; blok biaya pemenuhan kontrak (mobilisasi); amortisasi lahan urug menurut volume; loyalitas dan antarpengangkut di E5; ambil-atau-bayar bahan bakar dengan hak ambil kembali; provisi pembongkaran dikapitalisasi.
### Penasihat P7 (Fable): engine baru, blok, lapis 1, validator
- Laporan: `idx/LAPORAN-P7.md`. 7 temuan WAJIB, 12 SEBAIKNYA. Dari 22 mutasi salah, 17 lolos semua uji (jenis "seimbang tetapi salah": hitung ganda, pajak, klasifikasi).
- Dikerjakan mandor: P7-1 (kemasan beredar: penghapusan ikut IF_PENY_LAIN; seluruh 21 paket E3 kini lulus uji multi-periode), P7-2 (poin ditebus bukan pendapatan), P7-3 (E9 membebankan biaya bersama yang diserap), P7-4 (koreksi fiskal memakai dividen yang masuk laba), P7-5 (ekspor BEBAN_JUAL_NONKAS di E10, E11, E12; daftar IFK salinan di K13, K14, K16 diperbarui), P7-6 dan P7-8 (pengecualian validator menjadi daftar id tetap; mutasi M01 dan yatim bertanda masuk uji negatif: 61 dari 61), P7-7 (uji multi-periode isian lebar `uji/multi_lebar.py` menjadi syarat terima; semua 80 paket LULUS), P7-12, P7-14a (PPh final lebih setor disajikan sebagai aset), P7-24.
- Bangun: `bangun_semua.sh` putaran pertama toleran untuk skrip fase 5; skrip K22 bawaan membangun ketiga paket.
- Putaran perbaikan kuli: K17 (mode garis lurus konsesi, CEK komisi), K15 (P7-10a/b, P7-11, P7-19), K19 (harga transfer bibit), K16 (P7-17), K18 (P7-18a/c).
- BELUM (diterima): P7-9 (penjaga umum hitung ganda = uji REKAAN dengan KUNCI hitung tangan), P7-13 (antarmuka penambahan aset nonkas dan arus pendanaan engine), P7-14b–e, P7-15 (kelas pembanding non-GL dan pembersihan akun cermin), P7-16, P7-20–23.
- K19 perbaikan diterima: harga transfer bibit = biaya per unit bulan sebelumnya (AWAL), sisi jual dinetralkan skenario; CEK volume dan nilai transfer. PRD-59 lulus keempat uji termasuk multi-periode. Catatan: selisih biaya antarbulan menimbulkan laba internal kecil yang tidak dieliminasi.
- K16 perbaikan P7-17 diterima: dasar PPN E12 per peran (agen: komisi neto + biaya layanan; prinsipal: nilai tagih). OPS-67, 68, 70, 73 lulus keempat uji. Dasar nilai lain biro perjalanan perlu konfirmasi aturan.
- K15 perbaikan diterima: PPh final atas uang muka batal dibebankan; akresi masuk koreksi fiskal (tanda diperiksa: KOREKSI_R = laba final neto, diekspor negatif); saldo real estat negatif menjadi liabilitas taksiran biaya penyelesaian; progres dari tagihan kontraktor kumulatif; CEK komisi lapis 1. PRD-72 lulus keempat uji. Tetap BELUM: P7-10d (PPh final sewa, penyusutan atau nilai wajar properti investasi di E5).
- K17 perbaikan diterima: PORSI_GARIS_LURUS[o] di blok konsesi (kosong = mode lalu lintas; penuh = garis lurus; saldo habis di bulan terakhir); CEK_KOMISI_KANAL. OPS-76 dan OPS-69 kini garis lurus untuk hak frekuensi (siasat SISA_LALIN dihapus). PRD-77 tetap pola sisa energi proyeksi (pola pemakaian nyata), porsi garis lurus tersedia. OPS-75, 76, 69, 77, 43 lulus keempat uji.
- K18 perbaikan diterima: CEK cukai timbul lawan dokumen pita, cukai dibayar lawan arus kas; blok cadangan penurunan nilai persediaan (NRV) netral di E2/E3, beban ke HPP, cadangan mengurangi saldo persediaan. PRD-66, PRD-65, PRD-03, PRD-12 lulus keempat uji; 24 paket E2/E3 lain 0 gagal dan seimbang.

## Status akhir rilis fase 5 (TB-BP-IDX)
- Cakupan: 80 paket (56 lama + 24 baru) untuk 113 dari 130 kode IDX-IC; 17 kode di luar lingkup (bank, pembiayaan, sekuritas, asuransi, produk investasi).
- Bangun ulang bersih (`alat/bangun_semua.sh`): 80 dari 80 lulus validator dengan 0 gagal.
- Uji negatif 61 dari 61; neraca skalar 80 dari 80; beda_awal kurs 80 dari 80; multi-periode isian lebar 80 dari 80; cek_spec 24 dari 24.
- Pindaian nama terlarang dan kode emiten di seluruh rilis: bersih.
- Penasihat: P6 (spec dan rancangan) dan P7 (engine, blok, lapis 1, validator); semua temuan WAJIB P7 dikerjakan.
- **BELUM (wajib sebelum back test):** uji REKAAN multi-periode berdimensi dengan KUNCI.md hitungan tangan per engine; pembangkit TB atau workbook (hanya RUMUS dan ASUMSI pembawa akun; huruf dimensi engine lokal); uji neraca pembuka dari TB.
- **BELUM (boleh tercatat):** P7-9, P7-13, P7-14b–e, P7-15 (kelas pembanding non-GL), P7-16, P7-10d (PPh final sewa dan properti investasi E5), P7-18b (PPN di piutang), arah cabang ya/tidak di gambar spec lama, kandidat naik lapis per kuli di atas, butir BELUM rilis 56.
- Keputusan menunggu pemilik: input kendala; kapitalisasi plasma (PRD-06); peralatan OPS-52; kelompok SDM purna jual; pengakuan subsidi pupuk dan PSO (PSAK 115 atau 220); perlakuan pajak dividen dan nilai wajar holding; mode pelunasan cukai dan dasar PPN hasil tembakau; tarif PPh final properti.

## Fase 6 (15 Des 2026): kesiapan rilis dan back test data rekaan
### Penasihat P8 (Fable): kesiapan rilis
- Vonis: siap dirilis sebagai USULAN setelah 5 perbaikan kecil; belum siap back test (tidak ada mesin hitung berdimensi, tidak ada pembangkit TB, tidak ada uji REKAAN; 20 dari 27 mutasi baru lolos semua uji); belum siap klien. Laporan: `idx/LAPORAN-P8.md`.
### Perbaikan rilis P8 (kuli rilis). Diterima.
- Bahan bangun ulang masuk rilis (`alat/data/list56.json`, PETA asli K13, K16, K23); daftar akun per paket hanya akun yang dirujuk; BACA-DULU, BP-SKEMA §1/§5/§9, ATURAN-F5 disinkronkan; `uji/sensitivitas.py` diperbaiki; PETA deterministik (pemutus seri tetap di 14 skrip kuli); pembagi nol KEM_NBV_UNIT dijaga; istilah "PLN" diganti "pemasok listrik" (id baris OPS-40, OPS-56 berganti nama).
- Dua kali bangun ulang: 80 paket 0 gagal, md5 kerja/bp, peta, paket identik. Uji negatif 61 dari 61; uji_semua 80 dari 80.
### Back test data rekaan (berjalan)
- Kontrak berkas: `backtest/KONTRAK.md`; pembanding `backtest/bandingkan.py`. Paket pertama PRD-03.
- KEBIJAKAN PRD-03 (penulis kebijakan): 82 kebijakan untuk hitung tangan, 60 input wajib. Penyimpangan rumus untuk mandor (`backtest/PRD-03/TEMUAN-KEBIJAKAN.md`): T-01 dasar pemakaian minyak dan kemasan (RESEP per unit masuk stasiun pertama; rework ikut mengurangi), T-02 upah langsung tidak ditelusuri per produk, T-03 amortisasi prepaid dan pengembangan (GARIS_LURUS per sel; saldo pembuka tidak diamortisasi), T-04 dua sumber saldo pembuka aset tetap, T-05 saldo bertanda tidak dipisah. Ditunggu konfirmasinya lewat back test.
- Mesin hitung berdimensi (`/home/claude/mesin`): Decimal presisi 34, 25 fungsi dengan arti sebenarnya, sirkular dan bagi nol dilaporkan sebagai galat; 20 kasus uji unit (112 pemeriksaan) dengan angka hitung tangan. Uji neraca berdimensi (2+ anggota per dimensi, 6 bulan, saldo awal nol lalu saldo awal seimbang, dua benih): 79 dari 80 seimbang; OPS-33 galat struktural (indeks m tak terikat di L3.OPS33.KIRIM_KE_DAPUR; juga L3.OPS33.HARGA_TRANSFER, L3.OPS39.CEK_KONSOL_KELUAR_MASUK). 293 sel pembagi tanpa penjaga di 69 paket (rata-rata tertimbang, alokasi, rasio per volume). Uji neraca tidak bisa menangkap salah laba rugi (MUT2 lolos): penjaganya KUNCI.
- Skenario rekaan PRD-03 dan KUNCI hitung tangan (buta rumus): 2 produk, 2 kanal, 3 bulan, TB pembuka seimbang; 201 pos kunci; kunci seimbang presisi penuh.
- Back test pertama PRD-03: neraca model seimbang tiap bulan; 88 cocok, 113 tidak cocok dari 201 pos. Diagnosis per akar berjalan (`backtest/PRD-03/SELISIH.md`).
### Penerapan perbaikan back test PRD-03 ke sumber (penerap). Diterima.
- Diagnosis `backtest/PRD-03/SELISIH.md`: 3 salah model (A-01, A-02, A-03), 1 salah mesin (C-01), D-01 memo. Diterapkan di sumber, bukan di CSV hasil.
- **A-01** (`alat/bangun_registry.py`): baris baru `L2.E2.BASIS_PAKAI[m]` (MASUK/PROSES/BAGUS; kosong = MASUK = perilaku lama) dan `L2.E2.STASIUN_PROSES[s]` (YA); `L2.E2.PAKAI_STD` memilih basis per bahan. L3 PRD-03: `BASIS_PAKAI_KEMASAN` (BAGUS) dan `BASIS_PAKAI_MINYAK` (PROSES) mengisi `L2.E2.BASIS_PAKAI` lewat saringan `KELOMPOK_BAHAN` (ADONAN tidak diisi = MASUK), `STASIUN_GORENG` (YA ke `STASIUN_PROSES[s=oven]`). Dua pengisi bersaringan dipakai, bukan satu rumus JIKA, supaya KEMASAN/MINYAK tidak perlu masuk daftar enum validator.
- **A-02**: `UPAH_VAR_PRODUK` = upah jam dan borongan terlusur per produk; `UPAH_PRODUK = UPAH_VAR_PRODUK[p] + ((BIAYA_SDM[LANGSUNG] × PORSI_BERSAMA) − IF_UPAH_VARIABEL) × jam orang`. Beda dari usulan diagnosis (`(BIAYA_SDM − L1.9.UPAH_HARIAN[LANGSUNG]) × PORSI`): sama persis di paket satu engine, tetapi di paket multi-engine (OPS-33, PRD-04, 15, 20, 47) usulan diagnosis membuat jumlah upah E2 ≠ porsi SDM langsung yang diserap (UPAH_HARIAN = upah variabel semua engine). CEK baru `L2.E2.CEK_UPAH_UTUH` (jumlah upah per produk − SDM langsung × porsi): ≈1e-22 di PRD-03, 04, 15, 20, 47 dengan isian acak dua benih. `alat/tambal_engine.py`: UPAH_PRODUK bentuk baru dikecualikan dari pembungkusan PORSI dan penggantian UPAH_HARIAN (assert bentuk final).
- **A-03**: `L1.12.SISA_MASA_AWAL` (kosong = MASA_MANFAAT), `MASA_AWAL_EF`, `PREPAID_AMORT_AWAL`, `PREPAID_SISA_AWAL`; `PREPAID_AMORT` += amortisasi saldo pembuka. Pola sama untuk T-03 pengembangan (`alat/tambal_e2e3_blok.py`): `SISA_MASA_PENGEMBANGAN_AWAL`, `MASA_PENGEMBANGAN_AWAL_EF`, `AMORT_PENGEMBANGAN_AWAL`, `SISA_PENGEMBANGAN_AWAL`; masa amortisasi kosong = tanpa amortisasi (perilaku lama).
- **D-01**: `L3.PRD03.KEMAS_PAK_RP` = `JUMLAH_m(BIAYA_BAHAN[p,m: KELOMPOK_BAHAN=KEMASAN]) / VOL_PROD`.
- **C-01** (`mesin/hitung.py`, diff `diag03/patch/C01-mesin-tb_akhir.diff`): tb_akhir akun neraca ber-SALDO dibaca dari SALDO (bruto per akun). KONTRAK butir 9 dan MESIN.md §6 disesuaikan. Uji unit mesin 112/112.
- Validator: `alat/periksa_bp.py` dan `alat/evaluasi.py` (evaluator CEK yang diimpor validator) hanya menambah enum BAGUS, PROSES, MASUK, YA. Aturan lain tidak diubah.
- Bangun dua kali: 80 paket 0 gagal, md5 kerja/bp, peta, paket identik (706 berkas). uji_periksa 0 gagal dari 61; uji_semua 80/80 ok, multi-periode lulus. Uji neraca berdimensi (`mesin/uji_neraca_dim_fase6/`): 17 paket E2 + OPS-46, PRD-14 seimbang; OPS-33 tetap GALAT oleh cacat lama `L3.OPS33.KIRIM_KE_DAPUR` (di salinan /tmp dengan baris itu dibungkus JUMLAH_m: seimbang; cacat tidak diperbaiki di sumber).
- Back test ulang dengan paket hasil bangun baru (paket lama di `backtest/PRD-03/paket-lama`, keluaran lama di `keluaran-lama`): **201 cocok dari 201**; masukan dan kunci tidak diubah (pengisi L3 baru berupa rumus). CEK_NERACA ≈ 1e-18.
- Uji tangkap `backtest/uji_mutasi.py` (hasil `backtest/PRD-03/uji_mutasi.csv`): kontrol 201/201; 23 mutasi, 16 tertangkap (semua pembalikan A-01, A-02, A-03, C-01; N21, beban nonkas ikut dasar PPN, PPN masukan capex, MUT2, revolver ganda, N16, N17, porsi kena PPN), 7 lolos: D-01 (memo di luar kunci) dan N13, N13b, N18, N23, N09, N06 karena skenario tidak menggerakkan jalurnya (baris bernilai 0 semua bulan). Skenario berikut perlu mengisi NRV, kas valas, beban penjualan nonkas, dan PPh final.
- Catatan: di bulan tanpa produksi (jumlah jam orang 0) alokasi SDM langsung hilang (bagi nol); sama dengan rumus lama, kini terlihat di CEK_UPAH_UTUH (OPS-33 isian acak).

## Fase 6 lanjutan (17 Des 2026): ambang kapasitas, metadata pohon driver, workbook PRD-03

- Pemicu: esai driver tree pemilik. Model lolos rumus dan rekonsiliasi ke tiga laporan, tetapi kapasitas hanya sel merah, tidak ada pemilik, dan jenis hubungan tidak ditandai.
- Tata bahasa: fungsi baru `BULAT_ATAS` (mesin, evaluator skalar, validator, BP-SKEMA §4).
- Blok shift tambahan E2 dan E3 (`alat/tambal_kapasitas.py`, BP-SKEMA §11). Netral bila `SHIFT_CADANGAN` kosong.
- Metadata `pemilik` dan `jenis_link` di semua registry (`alat/tambah_meta.py`): ASUMSI berpemilik 4.646 dari 4.646; RUMUS 4.710 DEFINISI, 138 ALOKASI, 0 PERILAKU.
- Uji sesudah perubahan: bangun 80 paket 0 gagal, md5 sama pada dua kali bangun; uji_semua 80/80 dan multi-periode lebar 80; uji_periksa 68/68; uji_mesin 122/122; neraca berdimensi 79 seimbang dan OPS-33 GALAT (sama seperti sebelumnya) di benih 1 dan 2; back test PRD-03 201/201 dengan kunci.csv tidak berubah; uji_ambang 89 pemeriksaan lulus, mutasi 8 dari 8 tertangkap.
- uji_mutasi back test: 15 tertangkap, 7 lolos (sama seperti sebelumnya), U08 tidak terpasang karena berkas patch `diag03` tidak ikut paket kerja.
- Batas: blok shift teruji hitung tangan hanya di E2 (PRD-03). E3 baru teruji struktur dan neraca dengan isian acak (shift terbukti aktif di PRD-01, PRD-04, PRD-05).
- BELUM: DAFTAR-INPUT.csv dan ISIAN-MINIMUM.md PRD-03 belum memuat `SHIFT_CADANGAN` dan `BIAYA_SHIFT_DASAR` (menyusul butir lama SISA_MASA_AWAL dan lainnya); blok ambang untuk engine lain; driver outlet dan elastisitas harga; kolom aktual per node di workbook; pemilik bernama per klien.
- Temuan yang tidak diperbaiki: pool overhead pabrik tidak naik mengikuti volume (bagian variabelnya hanya klasifikasi), sehingga sensitivitas volume terlalu tinggi.

## Fase 6 lanjutan 2 (17 Des 2026): overhead mengikuti kegiatan, daftar isian PRD-03, workbook v3

- Pemulihan dari LANJUTAN-FASE6-KERJA-2.zip: semua cek sama dengan catatan sesi sebelumnya; md5 706 berkas kerja/bp, peta, paket sama dengan isi zip. `model/uji.sh` berhenti karena keluaran mesin pembanding (`k12`, `/tmp/o`) tidak ikut zip; skrip kini membangkitkannya sendiri.
- **Blok overhead mengikuti kegiatan** (`alat/tambal_gerak.py`, BP-SKEMA §12, masuk `bangun_semua.sh` sesudah `tambal_kapasitas.py`). Menutup temuan "pool overhead pabrik tidak naik mengikuti volume". Tarif per satuan basis untuk pool tunai SEMI berbasis kegiatan; bagian dasar tetap lewat nilai pool, porsi variabel, dan faktor serap; bagian mengikuti kegiatan ditelusuri langsung ke objek biaya. Netral bila tarif kosong.
- Cakupan: E1 sampai E8, E10, E12 (26 pool bertarif). E9 tanpa blok pool. E11 tidak diberi blok: pool SEMI-nya berbasis luas dan overhead-nya dikapitalisasi, sehingga validator menolak arus beban yang tidak sampai laba rugi tanpa lewat saldo (aturan tidak dilonggarkan; pool berbasis luas dikeluarkan dari blok).
- Pemakai nilai pool di luar pola umum ikut ditambah bagian mengikuti kegiatan: `L2.E4.HPP_VAR_RASIO`, `L3.PRD04.CEK_ALOKASI_E2`, `L3.PRD04.CEK_ALOKASI_E3`. Skrip berhenti bila muncul pemakai `POOL_NILAI` atau `POOL_VAR` yang belum ditinjau.
- Akun penampung pool bertarif pindah dari `POOL_<x>` ke `POOL_<x>_POKOK` dan `POOL_<x>_GERAK`; `POOL_<x>` menjadi SUBTOTAL tanpa akun. Saldo TB per akun tidak berubah bila tarif kosong (354 saldo akun PRD-03 sama persis).
- **Urutan bukti.** Harapan `backtest/uji_gerak.py` ditulis dan dijalankan gagal lebih dulu (baris blok belum ada), baru blok dipasang. Sesudah dipasang: 176 pemeriksaan lulus pada jalan pertama; hitungan tangan Januari Rp7.636.306 cocok; 3.954 sel lama dan 354 saldo akun sama persis tanpa isian blok; mutasi 10 dari 10 tertangkap.
- Uji sesudah perubahan: bangun 80 paket 0 gagal, md5 sama pada dua kali bangun; uji_semua 80/80 dan multi-periode lebar 80; uji_mesin 122/122; back test PRD-03 201/201 dengan kunci.csv tidak berubah (md5 8066396b); uji_ambang 0 gagal dan mutasi 8 dari 8; uji_mutasi back test 15 tertangkap, 7 lolos, U08 tidak terpasang (sama seperti sebelumnya); neraca berdimensi 79 seimbang dan OPS-33 GALAT di benih 1 dan 2 (`mesin/uji_neraca_dim_gerak*`), dengan tarif ikut terisi acak.
- `mesin/uji_gerak_engine.py` (semua engine, isian acak, hitung ulang dari tarif isian dan baris basis): benih 1 98 pasangan paket-engine lulus, 0 gagal, 3 tidak aktif; benih 2 99 lulus, 0 gagal, 2 tidak aktif. Tidak aktif berarti jumlah basis nol di semua bulan (OPS-39 E1, PRD-72 E5, PRD-80 E3), jadi blok tidak bisa dinilai di sana. OPS-33 galat lama. Dua mutasi di engine lain (E1 basis salah, E5 tidak masuk overhead per objek) tertangkap.
- Temuan lama yang terlihat lagi, tidak diperbaiki: di bulan dengan jumlah driver alokasi nol, alokasi pool hilang dan `CEK_ALOKASI` tidak nol (29 bulan di benih 1, 25 di benih 2; sama di paket sebelum perubahan). Uji engine tidak menilai CEK alokasi di bulan itu.
- `uji_periksa.py`: 0 gagal dari 72 (tadinya 68). Dua uji anggota pool (`pool tanpa sifat`, `pool berbasis pendapatan`) diarahkan dari `POOL_AIR` ke `POOL_AIR_POKOK`, karena anggota pool sekarang bagian dasarnya; validator tidak diubah. Ditambah empat uji negatif blok.
- **Daftar isian PRD-03.** `DAFTAR-INPUT.csv` 234 menjadi 243 baris (SISA_MASA_AWAL, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, tiga tarif pool, BASIS_PAKAI, STASIUN_PROSES, SISA_MASA_PENGEMBANGAN_AWAL); kolom `basis` yang tadinya kosong di semua baris diisi dari registry. `ISIAN-MINIMUM.md`: jumlah ASUMSI 204, pasangan lapis khusus basis pakai, dan butir aman kosong untuk shift tambahan dan tarif pool.
- **Workbook PRD-03 v3.** Skenario 12 bulan: listrik, air, dan pemeliharaan mesin dipecah menjadi bagian dasar dan tarif per jam mesin (angka rekaan), porsi variabel ketiga pool dikosongkan. Excel lawan mesin 7.800 dari 7.800; workbook 3 bulan lawan kunci 87 dari 87; `uji_ubah.py` 8 kasus (satu kasus baru mengubah tarif) semua 7.800 dari 7.800. Sensitivitas dihitung ulang: volume +1% memberi EBITDA +43,5 juta (tadinya +45,7 juta); angka lama di `model/sens12_sebelum_gerak.json`.
- Batas: blok ini teruji hitung tangan hanya di E2 (PRD-03). Engine lain teruji struktur, neraca acak, dan hitung ulang acak. Januari-Maret di workbook 12 bulan tidak lagi sama dengan back test untuk pos overhead, karena tarif berlaku sepanjang tahun; ikatan ke kunci dibuktikan lewat workbook 3 bulan tanpa tarif.
- BELUM: pool SDM tidak langsung dan penyusutan tidak ikut bergerak; di engine yang basisnya ASUMSI (mis. jam per plan E10) tarif hanya bergerak bila isian basis diubah; pembagi nol alokasi saat jumlah driver nol; kunci hitung tangan April-Desember.

## Fase 6 lanjutan 3 (17 Des 2026): susunan workbook dipisah per lapis

- Tujuan: workbook PRD-03 v3 menjadi acuan yang bisa diturunkan ke paket lain. Angka dan tampilan PRD-03 tidak boleh berubah.
- `model/susunan_prd03.py` (410 baris) dipisah menjadi `susunan_umum.py` (lapis umum, rangka tiga laporan, penggabung, alat lembar tambahan), `susunan_e2.py` (engine E2), dan `susunan_prd03.py` (lapis khusus, skenario, Ringkasan, Sensitivitas, Register Node).
- Baris engine masuk tiga laporan lewat `rangka(pendapatan, beban_pokok, persediaan, beban_jual_lain)`; rumus jumlah (pendapatan, beban pokok, aset lancar, perubahan persediaan di arus kas) disusun dari daftar itu. Lapis yang lebih khusus menyisipkan baris atau blok lewat `SISIP` dan `SISIP_BLOK`.
- `model/bangun_excel.py` tidak lagi menyebut E2: baris nilai pool dan ekspor engine dibaca dari paket. Paket yang memakai satu huruf dimensi di dua lingkup dengan anggota berbeda (multi-engine) ditolak dengan pesan, bukan salah diam-diam.
- Bukti tidak berubah: 23 nama susunan (BARIS, SHEET, FORMAT, TOTAL, LABEL, dan seterusnya) sama persis dengan susunan lama; workbook 12 bulan 18.626 sel dan workbook 3 bulan 8.833 sel sama persis dengan hasil bangun sebelum pemisahan (rumus, isian, format angka, tebal, warna, garis, lebar kolom) dan peta sel sama; nilai hasil hitung sama dengan v3 yang sudah dikirim. Excel lawan mesin 7.800 dari 7.800; lawan kunci 87 dari 87; `uji_ubah.py` 8 kasus semua 7.800 dari 7.800. Registry, mesin, dan back test tidak disentuh.
- Batas: pemisahan ini baru terbukti untuk PRD-03. Rangka laporan dan cara sisip belum pernah dipakai engine lain, jadi bentuknya mungkin perlu disesuaikan saat engine kedua dibuat. Lembar Ringkasan, Sensitivitas, dan Register Node masih milik PRD-03 (menyebut oven dan rekening koran). `bangun.sh`, `uji.sh`, `uji_ubah.py`, dan `sens12.py` masih pelari PRD-03.

## Fase 6 lanjutan 4 (18 Des 2026): back test rekaan engine E3 (PRD-01) dengan kunci hitung tangan

- Paket perintis E3: PRD-01 (pengolahan hasil pertanian berbasis rendemen), paket E3 tunggal terkecil. Folder `backtest/PRD-01/`.
- Bahan penyusun: `KEBIJAKAN.md` (bagian A dan F sampai N dari kebijakan lapis umum PRD-03; bagian B sampai E baru untuk E3 dan PRD-01, termasuk shift tambahan K-22a dan tarif pool K-29a), `DAFTAR-INPUT.csv` (259 input), `POS-LAPORAN.csv` (41 pos), `POS-RINCI.csv` (31 pos engine), `POS-SALDO.csv`, `AKUN-TB.csv`.
- Skenario dan kunci disusun agen terpisah yang dilarang membuka registry, mesin, dan keluaran mesin (`skenario_prd01/`, `KUNCI.md`, `CATATAN-PENYUSUN.md`). Penyusun mengaku tidak sengaja membaca BP-SKEMA §10 sampai §12 (uraian blok, tanpa rumus).
- Hasil jalan pertama: 228 dari 231 pos laporan dan akun TB cocok; 225 dari 225 pos rincian engine cocok. md5 kunci 29c85b8a dan e17af7f6 tidak berubah sesudahnya.
- Satu selisih, salah model: tanda `AKUN:KLAIM` di neraca saldo terbalik. `mesin/hitung.py` (`tanda_alami`) kini memperlakukan akun berawalan klaim, pengurang pendapatan, dan promo dan rafaksi sebagai pengurang pendapatan bersaldo normal debit. Laporan tidak terpengaruh; hanya `tb_akhir.csv`. Cacat ini juga ada di PRD-03 dan lolos karena kuncinya tidak memuat akun itu.
- Sesudah perbaikan: PRD-01 231 dari 231 dan 225 dari 225; PRD-03 tetap 201 dari 201 dengan kunci.csv tidak berubah; uji_mesin 122 dari 122; uji_ambang 0 gagal; uji_gerak 0 gagal dan mutasi 10 dari 10. Acuan `keluaran-sebelum-gerak/tb_akhir.csv` dibangkitkan ulang dengan mesin yang sudah diperbaiki dari paket sebelum blok tarif; bedanya hanya tiga baris akun klaim, `hasil.csv` sama persis.
- `backtest/uji_mutasi_kunci.py PRD-01` (daftar di `backtest/PRD-01/MUTASI.csv`): 18 mutasi rumus E3 dan lapis khusus, 18 tertangkap. Blok shift tambahan dan tarif pool E3 kini tertangkap kunci tangan (enam mutasi di antaranya).
- `backtest/banding_rinci.py`: pembanding kunci rinci berindeks.
- Batas: kebijakan B sampai E ditulis pihak yang sudah membaca rumus, jadi kunci membuktikan kesesuaian dengan kebijakan tertulis. Lapis umum kunci menyalin pola PRD-03. Skenario tidak menguji batas shift cadangan yang mengikat, pergantian tahap penentu, plafon rekening koran, bulan AKTUAL, dan valas. Lihat `backtest/PRD-01/SELISIH.md`.
- BELUM: workbook PRD-01 (`susunan_e3.py` dan susunan paketnya); `ISIAN-MINIMUM.md` PRD-01; dua awalan akun pengurang pendapatan selain klaim belum punya kunci.

## Fase 6 lanjutan 5 (18 Des 2026): workbook PRD-01 (engine E3), uji pertama pemisahan susunan

- `model/susunan_e3.py` (engine E3) dan `model/susunan_prd01.py` (lapis khusus dan skenario back test tiga bulan). `susunan_umum.py` tidak diubah: rangka tiga laporan dan cara sisip terpakai apa adanya, dengan produk ikutan masuk lewat daftar pendapatan, beban pokok, persediaan, dan beban jual engine.
- `model/bangun_excel.py`: dimensi yang tidak punya anggota di skenario (blok engine yang tidak dipakai) kini dijumlah nol, tidak lagi menghentikan pembangkit.
- Bukti: workbook PRD-01 0 galat rumus; Excel lawan mesin 2.091 dari 2.091; Excel lawan kunci hitung tangan 87 dari 87 pos laporan; jumlah cek nol. `model/uji_ubah_prd01.py`: 6 kasus ubah asumsi (shift, tarif pool, skenario, kadar zat, refaksi, harga produk ikutan, kelas mutu), semua 2.091 dari 2.091. Pelari: `model/uji_prd01.sh`.
- Uji ubah asumsi disatukan di `model/ubah_umum.py`; `uji_ubah.py` PRD-03 memakainya dan tetap 8 kasus cocok penuh. Workbook PRD-03 tetap sama persis dengan v3 (18.626 sel, 0 beda); 7.800 dari 7.800 dan 87 dari 87.
- Batas: workbook PRD-01 hanya tiga bulan; belum ada skenario 12 bulan, Ringkasan, Sensitivitas, dan Register Node. Blok E3 yang tidak dipakai PRD-01 (kontrak progres, royalti, cukai, kemasan beredar) belum disusun di `susunan_e3.py`.


## Fase 6 lanjutan 6: back test E1 (OPS-31) dan E5 (OPS-40), 18 Des 2026

Pola peran `backtest/PERAN.md`: penyiap, penulis kebijakan, penyusun kunci terpisah, mandor.

| Paket | Engine | Laporan dan akun | Rinci | Mutasi | Selisih |
|---|---|---|---|---|---|
| OPS-31 | E1 | 387 dari 387 (jalan pertama 381) | 309 dari 309 | 20 dari 20 | 2 akun bertanda terbalik: salah model, diperbaiki |
| OPS-40 | E5 | 291 dari 294 | 417 dari 417 | 20 dari 20 | `AKUN:HPP`: beda penyajian, dibiarkan |

- Perbaikan mesin (`tanda_alami`): akun aset berawalan penyisihan dan akun beban berawalan pengurang beban bersaldo normal kredit. Hanya penyajian `tb_akhir.csv`; di 80 paket hanya dua akun terkena.
- Regresi sesudah perbaikan: PRD-03 201 dari 201 (md5 kunci 8066396b), PRD-01 231 dan 225, uji mesin 122 lulus, uji gerak 0 gagal, uji ambang 0 gagal, uji gerak engine benih 1 98 lulus 0 gagal, neraca berdimensi 79 seimbang dan OPS-33 galat (lama).
- md5 kunci dicatat sebelum mesin dijalankan dan tidak berubah: OPS-31 3beb61bb / 0d7d6186, OPS-40 6224d4ff / 3226749b.
- Belum selesai: akun `HPP` di daftar akun OPS-40 tidak punya driver (keputusan pemilik); 31 akun laba rugi menurut sifat OPS-40 tidak ada di kunci; keraguan penulis kebijakan E5 soal pembayaran di muka dan aset kontrak belum dijawab. Rincian di `backtest/OPS-31/SELISIH.md` dan `backtest/OPS-40/SELISIH.md`.

## Fase 6 lanjutan 7: back test E4 (PRD-07) dan E6 (OPS-41), workbook E1 dan E5, 18 Des 2026

| Paket | Engine | Laporan dan akun | Rinci | Mutasi | Workbook lawan mesin | Workbook lawan kunci | Ubah asumsi |
|---|---|---|---|---|---|---|---|
| OPS-31 | E1 | 387 dari 387 | 309 dari 309 | 20 dari 20 | 2.307 dari 2.307 | 111 dari 111 | 9 dari 9 |
| OPS-40 | E5 | 291 dari 294 | 417 dari 417 | 20 dari 20 | 2.187 dari 2.187 | 114 dari 114 | 8 dari 8 |
| PRD-07 | E4 | 368 dari 372 | 483 dari 483 | 24 dari 24 | belum | belum | belum |
| OPS-41 | E6 | 396 dari 396 (jalan pertama 393) | 486 dari 486 | 25 dari 25 | belum | belum | belum |

- Perbaikan mesin kedua hari ini: baris pengisi lapis khusus yang berakun sama dengan sel engine tujuannya tidak lagi dihitung dua kali di `tb_akhir.csv` (11 baris pada 6 paket). Ditemukan kunci OPS-41.
- Keputusan terbuka untuk pemilik: penyajian PPN dan PPh lebih bayar (aset, atau bertanda di liabilitas). Rumus lapis umum sekarang bertanda. Rincian di `backtest/PRD-07/SELISIH.md`.
- `alat/siapkan_backtest.py` masih menulis kalimat K-82 dan K-84 lama di kerangka; belum dibetulkan menunggu keputusan di atas.
- Dua pembantu lapis umum workbook hidup berdampingan: `model/susunan_umum_tambah.py` (dipakai OPS-31 dan seterusnya) dan `perluas()` di `model/susunan_ops40.py`. Belum disatukan.
- Workbook mandor ulang: `uji_ops31.sh`, `uji_ops40.sh`, `uji_prd01.sh`, `uji.sh` semua cocok penuh; regresi mesin: uji mesin 122, uji gerak 0 gagal, uji ambang 0 gagal, uji gerak engine 98 lulus 0 gagal, neraca berdimensi 79 seimbang dan OPS-33 galat (lama).

## Fase 6 lanjutan 8: E7 (OPS-46), E8 (OPS-54), workbook E4 dan E6, 18 Des 2026 malam

Mulai gelombang ini agen pekerja memakai Opus; Fable hanya mandor.

| Paket | Engine | Laporan dan akun | Rinci | Mutasi | Workbook lawan mesin | Lawan kunci | Ubah asumsi |
|---|---|---|---|---|---|---|---|
| PRD-07 | E4 | 368 dari 372 | 483 | 24 dari 24 | 3.147 dari 3.147 | 107 dari 111 (4 pos pajak lebih bayar) | 7 dari 7 |
| OPS-41 | E6 | 396 dari 396 | 486 | 25 dari 25 | 2.853 dari 2.853 | 111 dari 111 | 8 dari 8 |
| OPS-46 | E7 | 396 dari 396 | 570 | 26 dari 26 | belum | belum | belum |
| OPS-54 | E8 | 378 dari 378 | 339 | 25 dari 25 | belum | belum | belum |

- Perubahan berkas bersama workbook oleh agen (sudah diuji ulang mandor, enam workbook cocok penuh): `bangun_excel.py` (saldo pembuka isian bulanan; saringan atribut teks yang berubah antarbulan; `BULAN_PERTAMA`), `susunan_umum.py` (amortisasi saldo pembuka prabayar memakai sisa masa awal; baris isian sisa masa awal tampil di Asumsi, jadi workbook PRD-03 bertambah satu baris isian, angka tidak berubah), `susunan_umum_tambah.py` (parameter pilihan baru).
- Kemungkinan salah registry yang ditemukan penulis kebijakan dan belum ditindak: lihat butir 4 di `backtest/OPS-54/SELISIH.md`, butir 3 di `backtest/OPS-41/SELISIH.md` dan `backtest/PRD-07/SELISIH.md`.
- Gelombang paket tanpa kunci tangan dimulai (PRD-17, PRD-02, OPS-27): bukti hanya Excel lawan mesin dan uji ubah asumsi; dicatat di `backtest/<KODE>/CATATAN-PAKET.md`.

## Fase 6 lanjutan 9: E9 (OPS-64), workbook E7 dan E8, gelombang paket tanpa kunci tangan, 18 Des 2026 malam

- OPS-64 (E9): 366 dari 369, rinci 588 dari 588, mutasi 24 dari 24. Selisih `AKUN:K13_BEBAN_PENDUKUNG`: beda penyajian, keputusan pemilik soal akun reklasifikasi fungsi (`backtest/OPS-64/SELISIH.md`).
- Workbook OPS-46 (E7): 4.002 dari 4.002, kunci 111 dari 111, ubah 8 dari 8. Workbook OPS-54 (E8): 2.391 dari 2.391, kunci 111 dari 111, ubah 8 dari 8.
- Paket tanpa kunci tangan (bukti: Excel lawan mesin dan uji ubah asumsi; catatan di `backtest/<KODE>/CATATAN-PAKET.md`): PRD-17 2.787, PRD-18 3.486 (E2); PRD-02 2.946, PRD-05 2.499 (E3); OPS-27 3.336, OPS-28 3.453 (E1); OPS-43 1.962 (E5). Semua cocok penuh.
- Mandor mengulang semua 15 uji workbook lewat `model/uji_semua_workbook.sh`: semuanya 0 galat rumus dan cocok penuh dengan mesin.
- Perubahan `bangun_excel.py` oleh agen: argumen MIN/MAX yang merujuk saldo pembuka kosong dibungkus N(); baris tanggal yang diisi lapis khusus tidak ditata dua kali.
- Celah registry yang dilaporkan agen paket belum ditindak; terkumpul di tiap CATATAN-PAKET.md (pembagi tanpa penjaga, label tidak sesuai rumus, cek kapasitas unit tidak mengenal rute dan shift tambahan, satuan bercampur).

## Fase 6 lanjutan 10: E12 (OPS-67), workbook E9 dan E12, gelombang paket kedua dan ketiga, 19 Des 2026 dini hari

- OPS-67 (E12): 423 dari 423, rinci 627 dari 627, mutasi 23 dari 23, tanpa selisih.
- Workbook OPS-64 (E9): 1.713 dari 1.713, kunci 117 dari 117, ubah 8 dari 8. Workbook OPS-67 (E12): 2.832 dari 2.832, kunci 111 dari 111, ubah 8 dari 8.
- Paket tanpa kunci tangan yang selesai dan diulang mandor (semua cocok penuh dengan mesin, 0 galat rumus): PRD-21, PRD-22, PRD-23, PRD-24 (E2); PRD-11, PRD-12, PRD-14, PRD-16 (E3); OPS-29, OPS-30, OPS-32, OPS-34 (E1); PRD-06 (E4); OPS-48 (E5).
- Jumlah workbook tie-out: 31 (10 ber-kunci tangan, 21 tanpa). Daftar dan angka: jalankan `model/uji_semua_workbook.sh`.
- Akal-akalan isian yang dipakai agen untuk menghindari pembagi nol yang masuk laporan (dicatat di CATATAN-PAKET masing-masing, perlu perbaikan registry): PRD-24 (box per palet sangat besar untuk produk tidak steril), PRD-23 (panjang drum untuk panel dan lampu), PRD-21 (efisiensi marker dan lini untuk produk tanpa proses itu), PRD-17 (cavity untuk produk tanpa molding), PRD-14 dan PRD-16 (rendemen tahap yang tidak dilalui diisi satu).
- 16 agen paket terhenti karena batas pemakaian lalu dilanjutkan: PRD-25, 26, 19, 45, 61, 66, 57, 65, 13, 60 dan OPS-35, 36, 51, 37, 55, 50.

## Fase 6 lanjutan 11: semua paket satu-engine selesai, 19 Des 2026

- 55 dari 55 paket satu-engine punya workbook tiga laporan (3 bulan, data rekaan; PRD-03 juga 12 bulan). Mandor mengulang semuanya lewat `model/uji_semua_workbook.sh`: 55 paket, 0 galat rumus, semua sel cocok dengan mesin; lawan kunci penuh kecuali PRD-07 107 dari 111 (keputusan pajak lebih bayar).
- Ber-kunci tangan: 10 (satu per engine E1–E9, E12). Tanpa kunci tangan: 45; buktinya Excel lawan mesin dan uji ubah asumsi.
- Satu kasus uji ubah belum cocok penuh: OPS-75 kasus 3, satu sel arus kas bersih Maret bernilai sisa titik mengambang (sekitar sepersejuta rupiah) lawan nol di mesin. Pembanding tidak dilonggarkan.
- Blok pilihan yang ditambahkan agen ke susunan engine (tanpa mengubah baris lama): E1 jasa dan garansi, valas dan bea, biaya proses; E2 opsi garansi/PPnBM/usang, cukai, lisensi (lisensi dan cukai belum bisa dipakai bersama); E3 kontrak progres, aset lain (royalti, deplesi, provisi), cukai dan kemasan beredar, beban jual khusus; E5 pungutan, sewa garis lurus dan properti investasi, konsesi; E7 pengembangan.
- Celah registry: tiap `backtest/<KODE>/CATATAN-PAKET.md` memuat daftarnya. Pola yang berulang: pembagi tanpa penjaga di jalur yang masuk laporan (memaksa isian pengganjal), engine tanpa rute produk per stasiun atau tahap, cek pembanding aktual tanpa penjaga status bulan, label tidak sesuai rumus, cek bertipe CEK yang memang tidak nol. Belum ada yang diperbaiki di registry.
- Berikutnya: pembangkit multi-engine (perintis PRD-04, E2 dan E3), lalu 24 paket multi-engine lain.

## Fase 6 lanjutan 12: perintis multi-engine PRD-04 dan perbaikan lingkup huruf, 19 Des 2026

- PRD-04 (E2 dan E3): workbook 3.837 dari 3.837 sel cocok dengan mesin, 0 galat rumus, ubah asumsi 6 dari 6; regresi 55 paket lama identik sel demi sel. Rancangan di `model/MULTI-ENGINE.md` (`model/susunan_multi.py`; `alat/siapkan_backtest.py` menerima `E2+E3`).
- Temuan perintis, salah model di mesin: isian lapis khusus berdimensi yang tidak punya `masuk_ke` dan tidak merujuk baris lain dibaca di engine DIMENSI L3 pertama, bukan di engine pemakainya (159 baris pada 20 dari 25 paket multi-engine). Diperbaiki di `mesin/hitung.py` dengan langkah 3b (rujukan balik), dicatat di `mesin/MESIN.md` §3.1.
- Bukti perbaikan netral di luar multi-engine: hasil.csv 55 paket satu-engine identik (md5) sebelum dan sesudah; PRD-03 201 dari 201 (md5 kunci 8066396b); sembilan back test ber-kunci lain tidak berubah; uji mesin 122 lulus; neraca berdimensi 79 seimbang dan OPS-33 galat (lama). Hanya PRD-04 yang berubah.
- Belum selesai dari temuan perintis: (2) baris FSLI lapis khusus yang menjumlah dua engine dalam satu baris hanya terhitung satu engine di mesin; (3) sisi pembeli penjualan internal tidak ada di registry, sehingga eliminasi beban pokok, utang bahan, dan PPN masukan tidak konsisten. Keduanya keputusan pemilik.

## Fase 6 lanjutan 13: gelombang multi-engine pertama, 19 Des 2026

| Paket | Engine | Excel lawan mesin | Ubah asumsi | Aliran antar-engine |
|---|---|---|---|---|
| PRD-04 | E2+E3 | 3.912 dari 3.912 | 6 dari 6 | penjualan internal dan biaya bersama |
| PRD-15 | E2+E3 | 4.227 dari 4.227 | 6 dari 6 | transfer ubin ke lini sanitasi, dieliminasi |
| PRD-08 | E3+E4 | 4.338 dari 4.338 | 6 dari 6 | panen tambak ke pabrik pada harga pokok |
| PRD-47 | E2+E7 | 3.723 dari 3.723 | 6 dari 6 | elemen pracetak ke kontrak pasang |
| OPS-39 | E1+E6 | 2.793 dari 2.793 | 7 dari 7 | volume konsolidasi ke gudang, biaya bersama |
| OPS-49 | E5+E8 | 4.350 dari 4.350 | 6 dari 6 | biaya bersama, penjamin bersama |
| OPS-62 | E5+E6 | 2.757 dari 2.757 | 6 dari 6 | trip armada dari tonase fasilitas |

- Semua tanpa kunci tangan. Mesin kedua kali diperluas (rujukan sebagai atribut saringan) dan tetap netral untuk 55 paket satu-engine (md5 hasil.csv identik), PRD-03 201 dari 201.
- `model/susunan_multi.py` diperbaiki terpusat: eliminasi penjualan antar-engine tidak lagi ganda untuk E1, E4, E8, E9, E12; judul sheet blok pilihan; cek tetap ikut jumlah cek.
- Celah registry atau mesin baru yang berulang di paket multi-engine (belum ditindak, keputusan pemilik): upah variabel dan biaya shift satu engine ikut terbagi ke engine lain lewat porsi biaya bersama; baris FSLI lapis khusus yang menjumlah dua engine hanya terhitung satu engine; sisi pembeli penjualan internal tidak ditautkan (harga beli diisi tangan sebesar harga pokok pemasok); pembagi tanpa penjaga memaksa isian pengganjal untuk engine yang "boleh kosong"; mesin membuat anggota dari kalimat catatan DIMENSI bila anggota tidak ditulis.

## Fase 6 lanjutan 14: semua paket multi-engine yang bisa dihitung selesai, 19 Des 2026

- Workbook tiga laporan tie-out: 79 dari 80 paket (55 satu-engine, 24 multi-engine). Mandor mengulang semuanya lewat `model/uji_semua_workbook.sh`: 79 paket, 0 galat rumus, semua sel cocok dengan mesin; lawan kunci penuh kecuali PRD-07 107 dari 111.
- OPS-33 (E1+E2+E5) TIDAK dikerjakan: `L3.OPS33.KIRIM_KE_DAPUR` (dimensi produk E1) merujuk baris berdimensi bahan E2 tanpa peta produk ke bahan, dan `L3.OPS33.HARGA_TRANSFER` sebaliknya. Galatnya masuk volume jual sampai neraca dan tidak bergantung data. Perlu keputusan pemilik: peta produk E1 ke bahan E2 di registry. Bukti di `backtest/OPS-33/CATATAN-PAKET.md`.
- Multi-engine gelombang kedua dan ketiga (semua cocok penuh, tanpa kunci tangan): PRD-20 3.336, PRD-09 3.249, PRD-10 4.551, PRD-59 2.955, OPS-42 3.069, OPS-70 3.642, OPS-69 2.535, PRD-72 3.819, OPS-79 2.871, OPS-44 3.138, OPS-63 3.120, OPS-68 3.057, PRD-77 2.196, OPS-76 3.315, OPS-73 2.463, OPS-78 4.215, OPS-74 3.183.
- E10 dan E11 kini punya susunan (`model/susunan_e10.py`, `model/susunan_e11.py`) tetapi TIDAK pernah diuji dengan kunci hitung tangan dan tidak punya paket satu-engine.
- Uji ubah asumsi yang tidak cocok penuh karena sisa titik mengambang Excel (pembanding tidak dilonggarkan): OPS-75 kasus 3 (satu sel), OPS-76 kasus 7 (satu sel). PRD-77 mengganti satu kasus karena sebab yang sama.
- Temuan pembangkit yang masih ditambal lokal di paket, belum dipindah ke berkas bersama: blok E5 KONSESI dan SEWA dipakai bersama membuat tiga cek REKON salah (ditambal di `susunan_ops76.py`); aset keuangan konsesi ditempatkan di aset lancar (dipindah lokal di `susunan_prd77.py`); cek bersatuan bukan rupiah tidak ikut jumlah cek (ditambal di `susunan_ops78.py`; PRD-08 dan PRD-59 belum diperiksa).
- Celah yang berulang di multi-engine dan menunggu keputusan pemilik: sisi pembeli penjualan internal tidak ditautkan (harga beli diisi tangan; utang bahan bisa negatif); pos FSLI dan total lapis khusus dihitung sebelum eliminasi atau hanya satu engine; upah variabel dan biaya shift ikut terbagi lewat porsi biaya bersama; utang gaji engine E8 berdampingan dengan utang gaji lapis umum; pembagi tanpa penjaga memaksa isian pengganjal.

## Fase 7 paket 1: penjaga pembagi nol di registry, 19 Des 2026

Dikerjakan agen Opus menurut `tugas/registry-penjaga.md`; diulang mandor. Rincian di `kerja/PENJAGA-PEMBAGI.md` dan `kerja/PENJAGA-PEMBAGI.csv`; aturan di `kerja/bp/BP-SKEMA.md` §13; skrip `alat/tambal_penjaga.py` (dipasang di `alat/bangun_semua.sh` sesudah `tambal_gerak.py`), data `alat/data/penjaga.csv`.

- Inventaris: 1.325 operasi bagi di 1.253 baris. Sudah aman 310. Dijaga sekarang 924: kelas a 903 (hasil nol saat pembagi nol), kelas b 21 (alokasi pool: pool yang jumlah driver-nya nol dibebankan penuh ke beban kapasitas menganggur engine itu). Sengaja tidak diubah 91.
- Total 911 baris berubah (lapis umum 4, engine 121, lapis khusus 786).
- Ulang mandor: hasil mesin 79 paket identik di semua sel yang dulu bukan galat (0 berubah); sel galat 376 menjadi 21; PRD-03 201 dari 201 (md5 kunci 8066396b); sembilan back test ber-kunci lain sama dengan sebelumnya; `uji_penjaga.py` 0 gagal dan mutasi 7 dari 7; bangun ulang menghasilkan md5 yang sama (624 berkas); 80 salinan paket back test sama dengan `kerja/paket`.
- Dilaporkan agen dan tidak diulang mandor: uji_periksa 0 gagal dari 72, uji_semua 80 ok, uji mesin 122, uji gerak dan ambang 0 gagal, uji gerak engine 99 lulus dan OPS-33 galat, neraca berdimensi 79 seimbang dan OPS-33 galat.
- Keputusan pemilik yang timbul: (1) pool tanpa driver masuk beban kapasitas menganggur, perlakuan ini dipilih agen mengikuti pola yang ada; (2) 65 pembagian uang tanpa pos penampung sisa belum dijaga; (3) 19 kelas a yang ragu (faktor serap, input stasiun, dan lain-lain) belum dijaga; (4) 7 pembagi di baris CEK butuh aturan validator.
- Belum: pencabutan 30 isian pengganjal di data rekaan (daftar di `PENJAGA-PEMBAGI.md` bagian 4); kunci tangan penjaga baru ada untuk E2 saja; `kerja/CELAH-REGISTRY.md` belum ditandai mana yang sudah tertutup.

## Fase 7 paket 2: rute produk per stasiun dan tahap, 19 Des 2026

Dikerjakan agen Opus menurut `tugas/registry-rute.md`; diulang mandor. Rincian `kerja/RUTE-PRODUK.md`, sel berubah `kerja/RUTE-SEL-BERUBAH.csv`, aturan BP-SKEMA §14, skrip `alat/tambal_rute.py`.

- E2 dan E3 kini punya penanda `TIDAK_LEWAT[p,s]` (kosong = lewat, netral), rantai input per produk hanya atas stasiun/tahap yang dilewati, rendemen E3 kosong = penuh, dan cek kapasitas unit memakai kapasitas termasuk shift tambahan.
- Ulang mandor: 79 paket identik kecuali 22 sel `CEK_KAP_UNIT` di 16 paket (bulan dengan shift tambahan terbuka; memang tujuan perubahan); PRD-03 201 dari 201 (md5 kunci 8066396b); sembilan back test ber-kunci lain sama; `uji_rute.py` 559 pemeriksaan 0 gagal, mutasi 16 dari 16; `uji_penjaga.py` 0 gagal; regresi workbook 79 paket 0 galat rumus dan cocok penuh.
- Dilaporkan agen, tidak diulang mandor: bangun dua kali md5 sama; uji_periksa, uji_semua, uji mesin, uji gerak, uji ambang, uji gerak engine, neraca berdimensi benih 1 dan 2 (79 seimbang, OPS-33 galat).
- Perubahan di luar alat inti yang ditinjau dan diterima mandor: satu baris `backtest/PRD-01/MUTASI.csv` diarahkan ke baris rumus yang baru (isi mutasi sama, 18 dari 18); isian acak penanda rute di `mesin/uji_neraca_dim.py`; satu baris susunan PRD-05.
- Belum: pencabutan pengganjal (20 butir rute + 30 butir penjaga); `CEK_KAP_UNIT` dengan shift tambahan belum punya kunci tangan; cek jam orang belum menghitung shift cadangan; E1 belum punya rute; workbook belum mendukung penanda rute yang berbeda antarbulan.

## Fase 7 paket 3: perapian pembangkit workbook, 19 Des 2026

- Cek gabungan untuk blok E5 KONSESI dan SEWA yang dipakai bersama dipindah ke `model/susunan_e5.py` dan `model/susunan_multi.py`; tambalan lokal OPS-76 dibuang, workbook sama sel demi sel.
- Baris CEK bersatuan bukan rupiah kini ikut jumlah cek (`model/bangun_excel.py`); sebelumnya lolos di PRD-06 sampai PRD-10, PRD-20, PRD-59. Dibuktikan agen dengan menyuntik selisih di salinan sementara.
- Tidak diubah: aset keuangan konsesi, aset sewa garis lurus, dan insentif sewa tetap di aset modal kerja karena registry menaruhnya di sana; PRD-77 dan OPS-75 menampilkannya di aset tidak lancar lewat tambalan lokal. Keputusan pemilik: ikut registry atau ubah registry.
- Belum: PRD-08 masih memakai ringkasan cek lama sehingga cek porsi biaya bersama tidak ikut jumlah cek; hal serupa pada cek harga kontrak di OPS-46 dan PRD-60; cek porsi yang dibulatkan bisa nol untuk selisih kecil.
- Regresi workbook awal dan akhir sama: semua paket 0 galat rumus dan cocok penuh dengan mesin (diperiksa mandor dari `/tmp/uji_wb.txt`).

## Fase 7 paket 4: pencabutan isian pengganjal di 32 paket, 19 Des 2026

Tiap paket dikerjakan satu agen Opus menurut `tugas/cabut-<KODE>.md`; rincian per paket di bagian "Pengganjal dicabut (Des 2026)" tiap `backtest/<KODE>/CATATAN-PAKET.md`. Paket ber-kunci tangan tidak disentuh.

- Dicabut di 30 paket (isian pengganjal diganti penanda rute atau dihapus); OPS-29 dan PRD-66 tidak ada yang dicabut (isiannya ternyata data nyata atau bukan soal rute).
- Di kebanyakan paket laba dan aset tidak berubah. Yang berubah karena pengganjal ternyata membawa angka: PRD-13 (harga kontrak ikut tercabut), PRD-16, PRD-17, PRD-14, PRD-23, PRD-47 (borongan dikembalikan ke stasiun semestinya dengan tarif rekaan baru; tafsiran agen), PRD-12 (pengeringan minyak kasar), PRD-21 (zat warna), PRD-57 (kondensat), PRD-65 (pita bir), OPS-58 (biaya mobilisasi dan kamp kini tercatat menganggur tiap bulan karena tidak punya basis alokasi), OPS-44 dan OPS-69 (stok dummy).
- Dikembalikan atau dibiarkan dengan alasan: kadar utama PRD-12 dan muatan OPS-29 (data nyata); kemasan gulungan PRD-21, panjang drum PRD-23, isi sak PRD-14 (butuh baris kemasan terpisah di lapis khusus); armada OPS-39, regu OPS-44, perangkat OPS-73 (pembagian uang tanpa pos sisa, menunggu keputusan pemilik).
- Temuan registry baru dari pencabutan: `L3.PRD17.PENY_CETAKAN_UNIT` membagi tanpa penjaga dan workbook diam-diam membuang baris galat statis; tarif borongan butuh dimensi produk × stasiun (PRD-14, PRD-66); mesin masih membuat anggota semu dari kalimat catatan DIMENSI (PRD-57); cukai lunas saat keluar tidak masuk biaya per botol (PRD-65); biaya mobilisasi OPS-58 butuh basis alokasi; cek jam orang belum menghitung shift cadangan.
- `DAFTAR-INPUT.csv` 35 paket disegarkan mandor dari registry baru (hanya berkas itu; KEBIJAKAN, masukan, kunci tidak disentuh).
- Tinjauan mandor sesudah gelombang (19 Des): `uji_semua_workbook.sh` 80 baris, semua 0 galat rumus dan cocok penuh dengan mesin; sepuluh back test berkunci tidak berubah (PRD-03 201/201, md5 kunci 8066396b; OPS-40 291/294, PRD-07 368/372, OPS-64 366/369 seperti semula; rinci semua cocok); `uji_penjaga.py` 0 gagal; `uji_rute.py` 559 pemeriksaan 0 gagal. Uji ubah per paket dilaporkan agen, tidak diulang mandor.

## Fase 7 paket 5: sisa celah registry, 19 Des 2026
Dikerjakan satu agen Opus (`tugas/registry-sisa.md`); rincian `kerja/SISA-CELAH.md`, BP-SKEMA §15, tambal `alat/tambal_sisa.py`.
- Isi: penjaga `L3.PRD17.PENY_CETAKAN_UNIT` dan `L3.PRD57.DEV_BOE`; mesin tidak lagi membuat anggota semu dari catatan DIMENSI bila anggota.csv ada; `JAM_ORANG_EFEKTIF` dan `CEK_JAM_ORANG` E2/E3 menghitung shift tambahan; tarif borongan per produk (`TARIF_BORONG_PRODUK`, kosong = tarif stasiun); catatan rendemen 3 baris L3; workbook menampilkan bagi nol statis sebagai galat.
- Tidak dikerjakan: baris kemasan terpisah PRD-14/21/23 (dua alternatif tanpa pilihan; usulan di SISA-CELAH §4). `HC_STASIUN` dengan shift tambahan belum.
- Tinjauan mandor (dijalankan ulang): pembanding sendiri terhadap garis dasar 79 paket: 487.974 sel sama, 0 berubah, 6 galat menjadi bernilai (PRD-17), 4.155 sel hilang semuanya nol/kosong (anggota semu), 3.330 sel baru (441 bukan nol, semuanya memo `JAM_ORANG_EFEKTIF`). Sepuluh back test berkunci tidak berubah (PRD-03 201/201, md5 kunci 8066396b). 80 salinan paket sama dengan kerja/paket. `uji_sisa.py` 0 gagal, mutasi 10/10; `uji_penjaga.py` 0 gagal; `uji_rute.py` 559/0. `uji_semua_workbook.sh` 81 baris, semua 0 galat rumus dan cocok penuh.
- Dilaporkan agen, tidak diulang mandor: bangun dua kali md5 sama; uji_periksa, uji_semua, uji_mesin 128, uji_gerak, uji_ambang, uji_gerak_engine, uji_neraca_dim.

## Fase 7 paket 5b: pencabutan gelombang kedua (PRD-14, PRD-21, PRD-23), 19 Des 2026
- PRD-14: tarif borongan pengantongan kini per produk (tarif rekaan baru); laba bergeser di bawah setengah juta per bulan.
- PRD-21: volume garmen Maret yang dulu ditahan di bawah jam orang shift dasar dilepas (rekaan baru); laba Feb dan Mar naik karena volume, bukan rumus.
- PRD-23: jam orang kabel daya di ekstrusi dikembalikan ke hitungan operator per lini; upah total tetap, nilai persediaan bergeser.
- Dibiarkan: isi sak PRD-14, karton kain jadi PRD-21, panjang drum PRD-23 (butuh baris kemasan terpisah di lapis khusus); `HC_STASIUN` belum menghitung shift tambahan.
- Tinjauan mandor: `uji_prd14.sh`, `uji_prd21.sh`, `uji_prd23.sh` dijalankan ulang (hasil di laporan sesi); uji ubah dilaporkan agen.

## Paket kerja registry keenam (Des 2026): OPS-33 bisa dihitung
Dikerjakan satu agen Opus (`tugas/registry-ops33.md`); aturan BP-SKEMA §16, tambal `alat/tambal_ops33.py`, catatan `backtest/OPS-33/CATATAN-PAKET.md`.
- Penghubung: `L3.OPS33.PRODUK_ASAL[m]` (teks anggota produk gudang); `KIRIM_KE_DAPUR` dan `HARGA_TRANSFER` memakai saringan atribut berhuruf yang sudah ada. Mesin tidak diubah; `mesin/uji_neraca_dim.py` hanya tidak lagi menimpa domain atribut berhuruf dengan huruf yang tidak terikat dimensi baris (netral: hanya OPS-33 yang domainnya berubah).
- Bukti: 79 paket lain hasil.csv dan galat.csv identik byte demi byte; kunci tidak berubah; bangun dua kali md5 sama; uji_ops33 98 pemeriksaan 0 gagal, mutasi 8/8; workbook 3.537/3.537, uji ubah 7/7; neraca berdimensi kini 80 seimbang.
- Celah baru (tidak diperbaiki): skenario volume ganda di volume dine-in; memo resep bahan BELI nol; bahan INTERNAL tanpa peta berharga nol.

## Fase 7 paket 6: OPS-33 bisa dihitung, 19 Des 2026 (tinjauan mandor)
Dikerjakan agen Opus (`tugas/registry-ops33.md`), sempat terputus lalu dilanjutkan. Penghubung: isian teks `L3.OPS33.PRODUK_ASAL[m]` (bahan dapur menunjuk produk gudang pemasoknya; kosong = tidak ada kiriman). Mesin, validator, pembangkit Excel tidak diubah; `mesin/uji_neraca_dim.py` (uji, bukan mesin) diubah agen.
- Dijalankan ulang mandor: 79 paket lain 491.310 sel sama, 0 berubah, 0 hilang, 0 baru; sepuluh back test berkunci tidak berubah (PRD-03 201/201, md5 kunci 8066396b); 80 salinan paket sama; `uji_ops33.py` 0 gagal, mutasi 8/8; OPS-33 neraca 0 tiap bulan, hanya 5 peringatan BERIKUT; `uji_semua_workbook.sh` 82 baris semua 0 galat rumus dan cocok penuh (OPS-33 3.537/3.537).
- Dilaporkan agen, tidak diulang: bangun dua kali md5 sama, rangkaian uji lain, uji ubah OPS-33 7/7.
- Belum dan celah baru OPS-33: skenario volume terpakai dua kali di volume makan di tempat; memo biaya resep per porsi menilai nol bahan beli langsung; bahan internal tanpa peta dibeli harga nol (tampak di cek keluar-masuk); tanpa kunci tangan; KEBIJAKAN bagian B–E belum ditulis.
