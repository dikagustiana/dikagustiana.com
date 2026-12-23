# CATATAN PENYUSUN: skenario dan kunci OPS-46 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-46, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh OPS-41 (masukan, kebijakan, kunci, catatan penyusun, tiga skrip hitung tangan). Skrip: `/home/claude/skenario_ops46/hitung.py`, `tulis.py`, `kunci_md.py`. Semua angka rekaan; tanpa nama perusahaan, orang, merek, atau kota.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`, dan tidak ada berkas lain di `/home/claude/tugas/` selain berkas tugas. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. Satu hal yang perlu dicatat dengan jujur: saya menjalankan `ls` pada `backtest/OPS-41/masukan/` (subfolder paket OPS-41 yang isinya, `masukan/*.csv`, memang boleh dibaca) dan pada `/home/claude/skenario_ops31/`. Tidak ada `ls` pada `backtest/OPS-46/` atau folder paket lain; `paket/` dan `tertutup/` OPS-46 tidak pernah disentuh.
3. BP-SKEMA §1–§3 dan `PRD-03/masukan/anggota.csv` tidak dibaca (di luar daftar yang boleh); pola anggota lapis umum diambil dari `OPS-41/masukan/anggota.csv`.
4. Lapis umum disalin dari `skenario_ops41/hitung.py`, lalu setiap K-nn bagian A dan F–N dibandingkan kalimat per kalimat dengan OPS-41 lewat `diff` dua berkas kebijakan; semua butir bertanda † dibaca ulang. Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Saldo pembuka pendapatan kumulatif dan provisi kerugian (K-15, K-19c).** Kebijakan tidak menyebut cara menetapkannya. Penyusun menurunkannya dari rumus K-14/K-15/K-19c atas saldo pembuka (biaya kum, nilai terpasang kum, anggaran termasuk VO, kenaikan biaya sisa), lalu membulatkan ke juta. Akibatnya pendapatan Januari hanya memuat sisa pembulatan dan perubahan karena kegiatan Januari, bukan koreksi estimasi besar. Terpengaruh: `PDPT_POC` dan `BEBAN_RUGI` Januari gedung dan sipil jalan.
2. **`L2.E7.NILAI_VO_SAH` (POS-RINCI, "Nilai VO sah")** ditulis sebagai nilai VO sah **bulan itu**, bukan kumulatif (kumulatif ada di POS-SALDO sebagai `VO_SAH_KUM`). Bila mesin menyajikan kumulatif, gedung berbeda 300 juta + VO sebelumnya.
3. **`L2.E7.PAKAI_M`** = pemakaian **rencana** (sesudah waste), sama dengan basis penerimaan K-21 dan harga rata-rata K-22.
4. **`L2.E7.UTILISASI`** = jam milik sendiri ÷ jam tersedia (K-25); **`UPAH_VARIABEL`** = upah harian + borongan sesudah indeks upah; **`OVH_GERAK`** = jumlah bagian mengikuti kegiatan pool 5, 6, 10 yang dibebankan ke proyek; **`POOL_UTIL_LAP_GERAK`** dan **`POOL_UJI_MUTU_GERAK`** = bagian bertarif total sesudah indeks; **`TAGIH_PIUTANG`** = termin neto + retensi ditagih, tanpa PPN; **`BEBAN_RUGI`** = beban bulan itu (bisa negatif = pembalikan).
5. **`L2.E7.HARGA_KONTRAK` pada item ber-take-off nol** (sipil jalan × arsitektur, MEP × persiapan, MEP × pekerjaan luar) tetap dihitung dari rumus K-12 (nilai kontrak × biaya langsung anggaran per satuan ÷ anggaran proyek), jadi tidak nol.
6. **Pelunasan uang muka bila saldo nol (K-19).** min(0; bruto × porsi) = 0. Sipil jalan punya porsi uang muka 15% tetapi saldo nol: pelunasan nol. Di `KUNCI.md` kasus itu ikut bertanda "mengikat" karena secara aritmetika batas saldo yang dipakai.
7. **Uang muka diterima termasuk PPN keluaran** (K-19, K-80): uang muka dicatat tanpa PPN di saldo uang muka kontrak; PPN atasnya masuk PPN keluaran bulan itu. Uang muka tidak masuk piutang (diterima tunai).
8. **Retensi dan PPN (K-80, K-90).** Retensi ditahan sudah kena PPN keluaran saat termin; retensi ditagih tidak kena PPN lagi, tetapi tetap dikalikan (1 + porsi kena PPN × tarif) di piutang, sesuai bunyi K-90. Ini membuat piutang pemerintah Maret besar (7,93 miliar) karena hari piutang 60.
9. **Serah terima akhir sipil jalan Maret** saat pekerjaan fisik baru 99,5% (sisa kecil tidak pernah dikerjakan dalam horizon). Rekaan; kebijakan tidak mengaitkan serah terima dengan progres.
10. **Saldo uang muka gedung 150 juta** sengaja kecil dibanding uang muka awal 10% (rekaan, untuk syarat P-8), tidak diturunkan dari riwayat termin.
11. **Biaya kontrak proyek tanpa kegiatan.** Design and build Januari: luas nol (tidak ditulis), volume nol, sehingga biaya kontrak, EAC-nya hanya sisa anggaran, POC 0, pendapatan 0. Sipil jalan Maret: volume nol tetapi luas 3.000 → menerima pool 4 dan 9, plus demobilisasi; pendapatan Maret kecil (1,16 juta).
12. **Pool 3** = penyusutan register bertujuan PABRIK + penyusutan hak guna gudang dan base camp (PABRIK, mulai Februari). Kendaraan operasional lapangan (PABRIK) sudah habis umur per Des 2026 (2022-01 + 60 bulan), tidak disusutkan, dilepas Maret dengan laba 15 juta.
13. **Faktor serap (K-31)**: semua pool, termasuk pool 1–3, dipecah variabel/tetap; hanya pool 1, 5, 6, 10 punya porsi variabel. Sumber daya penentu Januari dan Februari = perancah; Maret = regu tukang (utilisasi 1,17, tanpa sewa).
14. **Akrual (K-66)** = (beban umum tunai + pool 4–10 bagian dasar dan bertarif) × hari akrual ÷ hari kalender; pool 1–3 tidak masuk (bukan tunai engine). Hari akrual 6.
15. **K-52**: jam orang item JAM sudah dikurangi porsi subkon (K-27); volume borongan = volume dikerjakan sendiri. Upah harian dan borongan masuk dasar utang gaji LANGSUNG (K-56) dan tidak masuk dasar BPJS, THR, bonus.
16. **K-41 komisi** hanya diisi untuk pengembang properti (1%); pendapatan kelas itu tidak pernah negatif, jadi komisi negatif tidak teruji.
17. **Akun penampung baris `AKUN:`** (kebijakan tidak menyebut): `PDPT_KONSTRUKSI` (kredit); `HPP_BAHAN_KONTRAK` = nilai material terpasang; `HPP_SUBKON_KONTRAK`, `HPP_SEWA_ALAT_KONTRAK`, `HPP_OVH_TUNDA`, `K7_HPP_MOBIL_DEMOB`, `HPP_PEMELIHARAAN`, `HPP_RUGI_KONTRAK`, `BEBAN_NRV`; `OVH_LAP_*` = pool 4–10 bagian dasar **plus** bertarif; upah langsung dan pool 1–2 tetap di akun SDM menurut sifat (`GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*`); pool 3 di `PENY`/`PENY_ROU`; `JUAL_KHUSUS` = beban tender dan jaminan; `JASA_MANAJEMEN` = alokasi biaya bersama; `IDLE` = beban menganggur kumulatif sebagai reklasifikasi (dikeluarkan dari uji neraca saldo). `UTANG_PPN` dan `UTANG_PPH` bruto (PPN masukan di `PPN_MASUK`, PPh 25 di `PPH25`), pola KONTRAK butir 9. `KIRIM`, `UM_JUAL`, `VARIANS_KONTRAK` ditulis nol. Tidak ditulis: `HPP` lain, `SALDO_LABA`, `K18_ASET_PENGEMBANGAN`.
18. **Ditulis dua kali** (pola OPS-41): saldo pembuka register di `isian.csv` (`HARGA_AWAL`, `AKUM_AWAL`) dan `saldo_awal.csv` (`HARGA`, `AKUM`); tujuan aset, tujuan sewa, jenis fasilitas di atribut anggota dan di `isian.csv`. Kelas pemilik dan basis upah **hanya** di atribut anggota (bagian P melarang ganda).
19. **Saldo pembuka memo** `BUKU_PESANAN` = nilai kontrak efektif pembuka − pendapatan kumulatif pembuka (dibulatkan); `KURVA_S_KUM` hanya diisi untuk gedung dan sipil jalan (angka rekaan, tidak dipakai hitungan).
20. **Saldo pembuka modal kerja** (piutang, utang usaha, utang lain, akrual, utang gaji, BPJS) angka rekaan bulat, tidak diturunkan dari rumus hari.
21. **K-71**: Januari kas melunasi seluruh rekening koran (1 miliar); Februari tanpa gerakan; Maret ditarik 4,49 miliar (di bawah plafon 5 miliar).
22. **K-83**: laba sebelum pajak kumulatif Januari dan Februari negatif sehingga PPh tahun berjalan nol; Maret positif sehingga beban pajak kini Maret 30,05 juta. Utang PPh lebih bayar sejak Februari (K-84, tetap di liabilitas modal kerja).

## C. Syarat skenario bagian P

Ke-24 syarat terpenuhi; bukti angka di `KUNCI.md` bagian 8. Semua "pembagi yang wajib tidak nol" diuji dengan `assert` di `hitung.py` (1 − markup, anggaran langsung proyek, nilai kontrak awal, anggaran termasuk VO, stok awal + diterima tiap material, jam tersedia tiap sumber daya, kapasitas normal, jumlah jam orang/jam sumber daya/nilai terpasang/luas tiap bulan). Catatan kecil: syarat 2(d) dipenuhi dengan serah terima akhir saat progres fisik 99,5% (butir B.9).

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Pendapatan bulanan negatif (K-15) dan akibatnya ke pemeliharaan dan komisi tidak teruji.
2. Saldo PPN lebih bayar (K-82) tidak terjadi; harga VO yang diisi nol, nilai kontrak langsung nol, dan porsi VO sah nol pada bulan ber-VO tidak teruji; plafon rekening koran tidak mengikat.
3. Tidak teruji: valas, input skenario L1.17, derivatif, kas dibatasi, dana talangan, blok K-17, PPh final, `HC_KHUSUS`, rugi fiskal awal, setoran modal, sewa dengan saldo pembuka, varians K-36 dan semua pembanding aktual (bulan BP).
4. Progres fisik tidak pernah di atas 1 dan POC tidak pernah dibatasi 1.
5. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia menunjukkan aritmetika tetapi bukan hitungan kedua. Pemeriksaan terpisah: 252 identitas (bagian 7), kas metode langsung, neraca saldo dari baris `AKUN:`, dan cek silang float atas K-12 (Σ take-off × harga kontrak = nilai kontrak awal), biaya bahan per satuan, nilai terpasang gedung Januari, beban tender, dan jam tersedia.
6. Pos analisis bagian O tidak masuk kunci.
