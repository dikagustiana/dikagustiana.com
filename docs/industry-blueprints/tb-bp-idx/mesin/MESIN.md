# MESIN HITUNG BERDIMENSI (registry TB/BP berlapis)

Status: dipakai untuk backtest rekaan (backtest/KONTRAK.md). Tidak mengubah registry.

## 1. Berkas

| Berkas | Isi |
|---|---|
| `hitung.py` | Mesin. `python3 -I hitung.py <folder paket> <folder masukan> <folder keluaran> [--bagi-nol=nol]` |
| `rumus.py` | Parser tata bahasa §4 menjadi pohon sintaks |
| `uji/uji_mesin.py` | 22 kasus uji unit (registry mini), angka harapan dihitung tangan di komentar; k22 dimensi tanpa anggota |
| `uji_neraca_dim.py` | Uji keseimbangan berdimensi 80 paket (fase A dan B, ddmin pemicu) |
| `uji_neraca_dim/` | Hasil benih 1: `<KODE>.txt`, `RINGKAS.csv`, `GALAT80.csv` (galat asal hitung penuh, mode ketat) |
| `uji_neraca_dim_benih2/` | Ulangan benih 2 |
| `alat_analisis/statis.py` | Analisis statis rumus 80 paket (parse, indeks tak terikat, selektor) |
| `alat_analisis/lacak.py` | Lacak satu sel beserta rujukannya: `lacak.py <KODE> <id> [t]` |
| `alat_analisis/galat80.py` | Hitung penuh 80 paket mode ketat, kumpulkan galat ke `GALAT80.csv` |

## 2. Masukan dan keluaran

Masukan mengikuti KONTRAK: `anggota.csv`, `isian.csv`, `saldo_awal.csv`, `tb_awal.csv`, `periode.csv` (wajib; yang lain boleh tidak ada).
- Nilai `YYYY-MM` dibaca sebagai periode (ordinal bulan). Angka lain Decimal. Selain itu teks.
- `isian.csv` per periode menimpa baris `*`.

Keluaran:
- `hasil.csv` (`id, indeks, periode, nilai`): semua baris RUMUS, CEK, ASUMSI, AKTUAL, semua sel, semua bulan. Sel galat bertulis `GALAT`. Nilai kosong = string kosong. Baris bersatuan bulan/tanggal yang bernilai periode ditulis `YYYY-MM`.
- `cek.csv`: baris CEK plus kolom `dinilai` (`TIDAK` bila CEK merujuk AKTUAL di bulan BP, §8).
- `tb_akhir.csv` (`akun, periode, nilai`, debit positif): lihat §6.
- `tb_rekon.csv`: per akun yang punya baris ARUS dan baris SALDO: `dari_arus`, `dari_saldo`, `beda`.
- `galat.csv` (`jenis, id, indeks, periode, pesan`): `galat` (bagi nol, indeks tak terikat, teks dalam aritmetika, rumus tak terbaca), `sirkular` (dinamis, berisi jalur sel), `sirkular-statis` (SCC baris), `bagi-nol` (hanya mode `--bagi-nol=nol`), `peringatan`.
- `ringkas.txt`: jumlah sel, galat, dan CEK_NERACA per bulan.

## 3. Model hitung

- **Sel** = (id, anggota per huruf dimensi, bulan). Evaluasi malas per sel dengan memo, berurutan bulan demi bulan. Ini sama dengan urutan topologis dalam satu bulan. Rujukan di dalam `AWAL`/`SEBELUM_YTD` membaca bulan sebelumnya (memutus sirkular antarbulan). `BERIKUT` membaca bulan sesudahnya.
- **Sirkular**: sel yang sedang dihitung diminta lagi → semua sel di siklus menjadi `GALAT`, jalur dicatat (`sirkular`). Tidak pernah diam-diam nol. Selain itu, SCC tingkat baris (di luar AWAL/SEBELUM_YTD/BERIKUT, termasuk jalur masuk_ke dan baris atribut selektor) dilaporkan sebagai `sirkular-statis`.
- **Galat merambat**: sel yang bergantung pada sel galat ikut `GALAT`. Yang dicatat hanya sel asal.
- **Aritmetika**: Decimal presisi 34. Kosong (ASUMSI/AKTUAL tidak diisi) = nol dalam aritmetika, tetapi tetap "kosong" bagi `KOSONG`, `MIN_BATAS`, dan `HITUNG_KOSONG`. Rujukan murni dan `JIKA` meneruskan kosong apa adanya.
- **Bagi nol**: baku = galat sel (id, indeks, periode). `--bagi-nol=nol` hanya untuk uji identitas: hasil bagi dihitung 0 dan tiap kejadian dicatat `bagi-nol`. Bagi nol di cabang JIKA yang tidak diambil tidak dievaluasi (JIKA malas).
- **AKTUAL** (§8):
  - baris AKTUAL selain teks hanya berlaku di bulan berstatus AKTUAL, dan kosong di bulan BP walau diisi;
  - pengecualian: AKTUAL teks (register: tanggal, POSISI), dan AKTUAL yang hanya dirujuk di cabang "ya" `JIKA(BULAN_PERTAMA(..), X, ..)` (register saldo pembuka, mis. `L1.11.HARGA_AWAL`, `AKUM_AWAL`, K-06/K-60). Keduanya berlaku di semua bulan.
- `L1.1.STATUS` dibaca dari `periode.csv`. `L1.1.PERIODE` bernilai ordinal bulan berjalan.

### 3.1 Anggota dimensi dan lingkup huruf

Lingkup baris: `L1`, `IF`, `E<n>`, `L3`. Huruf baris engine dibaca di engine itu bila engine punya baris DIMENSI huruf itu (atau SUSUN). Selain itu huruf dibaca di lapis 1. Huruf baris L2.IF dibaca di lapis 1.

Huruf baris lapis 3 diarahkan ke engine:
1. engine tujuan `masuk_ke`;
2. bila tidak ada, engine yang paling sering dirujuk dengan huruf itu terikat;
3. bila tidak ada, baris L3 lain;
   3b. bila tidak ada, engine baris lapis 3 yang MEMAKAI baris ini (rujukan balik, termasuk sebagai atribut saringan; terbanyak). Ditambah 19 Des 2026: tanpa ini isian lapis khusus milik engine kedua di paket multi-engine dibaca di engine DIMENSI L3 pertama;
4. bila tidak ada, engine tujuan baris DIMENSI L3 berhuruf itu;
5. bila semua tidak ada, lapis 1.

Daftar anggota untuk (lingkup, huruf):
1. `anggota.csv` dengan (huruf, lingkup) persis;
2. untuk engine yang DIMENSI-nya diisi DIMENSI lapis 3 (`masuk_ke`): `anggota.csv` lingkup `L3`, bila huruf itu hanya dipakai satu DIMENSI L3; selain itu catatan baris L3;
3. catatan baris DIMENSI, HANYA bila masukan tidak punya `anggota.csv` sama sekali (registry mini dan uji unit). Pemisah `;` (atau `,` bila tanpa `;`); kalimat ekor sesudah ". " dan butir berisi `:` atau diawali "Milik/Tiap/Urutan/Kunci" dibuang. Bila `anggota.csv` ada, itulah daftar resmi: dimensi yang tidak tercantum di sana **tidak punya anggota** (kosong; jumlah atasnya nol, tidak ada sel berindeks huruf itu). Diubah 19 Des 2026 (paket kerja kelima, `kerja/SISA-CELAH.md`): sebelumnya kalimat catatan registry ("Diisi lapis khusus", "Anggota ditulis di lapis khusus", "Botol, krat, dan keg ...") menjadi anggota semu di 31 paket (PRD-57 dimensi `b`); semua sel anggota semu itu bernilai nol atau kosong, dan semua sel lain identik sesudah perubahan. Nama anggota pool menurut `SUSUN` (di bawah) tidak terkena aturan ini;
4. `c` di lapis 1 tanpa DIMENSI = gabungan kanal semua engine, urut engine ("kanal dipakai bersama").

Pool `g`: anggota mengikuti urutan argumen `SUSUN_g`. Nama diambil dari anggota.csv bila jumlahnya sama, lalu dari catatan DIMENSI bila jumlahnya sama, lalu dari id argumen (`POOL_PENY`, ...).

Nama anggota dicocokkan tanpa membedakan huruf besar kecil dan spasi ganda (T-13).

Rujukan ke anggota yang tidak terdaftar di lingkup baris tujuan bernilai 0. Contoh: kanal E1 dirujuk lewat L2.IF di sel kanal E2.

### 3.2 Selektor
- `X[p,c]`: indeks dari anggota terikat (dimensi baris atau variabel `JUMLAH_x`). Indeks yang tidak terikat menjadi galat `indeks x untuk X tidak terikat`. Tidak ada penjumlahan diam-diam.
- `X[k=LANGSUNG]`: anggota tetap. Bila huruf itu sedang terikat ke anggota lain (baris berdimensi sama atau di dalam JUMLAH_k), rujukan bernilai 0 ("hanya ikut di anggota tersebut", §4). Anggota tetap yang tidak ada di daftar → 0, ditambah `peringatan` (sekali per baris).
- `X[a: ATR=NILAI]`: sel X ikut hanya bila atribut `ATR` pada indeks itu sama dengan NILAI (enum/teks, tanpa beda huruf besar). Kalau NILAI berupa huruf, yang dipakai anggota yang sedang terikat untuk huruf itu (`[a: L1.11.TUJUAN=u]`). Di luar JUMLAH ini penyaring (0 bila tidak cocok); di dalam JUMLAH_a ini penjumlahan bersyarat.
- **Sumber atribut (T-14):** isian baris atribut lebih dahulu, lalu kolom `atribut` anggota.csv (kunci = id baris lengkap atau segmen terakhir). Bila keduanya diisi dan berbeda, isian dipakai dan `peringatan` dicatat.

### 3.3 masuk_ke
Sel ASUMSI/AKTUAL/DIMENSI tujuan diisi baris lapis 3:
- Pengisi berlaku di sel yang cocok dengan selektornya (anggota tetap dan/atau saringan atribut). Nilainya sel pengisi pada proyeksi indeks yang sama; pengisi berdimensi lebih sedikit disiarkan ke dimensi lain (`TRADE_SPEND[c]` → `DISKON_PCT[p,c]`).
- Bila beberapa pengisi cocok, yang paling khusus menang: anggota tetap bernilai 2, saringan bernilai 1. Bila seri, pengisi pertama dipakai dan `peringatan` dicatat.
- Sel yang tidak dicakup pengisi mana pun tetap dibaca dari isian.
- DIMENSI L3 ke DIMENSI engine memberi daftar anggota (§3.1).

## 4. Fungsi (semua yang muncul di 80 paket, hasil pindai 25 nama)

| Fungsi | Semantik mesin | Tinjau |
|---|---|---|
| `JUMLAH_x(e)` | Σ e atas anggota x (x diikat ulang, membayangi ikatan luar) | |
| `MAKS_x(e)`, `MIN_x(e)`, `RATA_x(e)` | maks/min/rata-rata atas anggota x. MIN_x dan RATA_x tidak dipakai paket, disediakan | |
| `ARGMAKS_x(e)` | nama anggota dengan e terbesar; seri → anggota pertama | seri |
| `PERTAMA_x(e)` | e di anggota pertama x | |
| `PRODUK_HILIR_x(e)` | Π e dari anggota x yang terikat sampai anggota terakhir (urutan daftar = hulu ke hilir) | |
| `SUSUN_x(a1..an)` | di anggota ke-k nilai a_k | |
| `PILIH_BASIS(pool[g], jo, jm, vol, luas)` | pilih argumen menurut `basis_alokasi` baris sumber SUSUN untuk anggota g: JAM_ORANG, JAM_MESIN, VOL_OUTPUT, LUAS. Basis lain → galat | |
| `MIN(..)`, `MAKS(..)` | min/maks numerik (kosong = 0) | |
| `JIKA(c, a, b)` | malas; c benar bila bool benar, angka ≠ 0, teks tak kosong. Tanpa b → 0 | |
| `SAMA(a, b)` | teks: sama tanpa beda huruf besar; angka/periode: sama nilai; teks lawan angka: salah; kosong = kosong | |
| `KOSONG(x)` | x kosong (input tak diisi, atau rujukan yang meneruskan kosong) | |
| `HITUNG_KOSONG(L1.16.MAP_GL)` | jumlah anggota n tanpa pemetaan akun (atribut `MAP_GL`/`AKUN` anggota.csv, atau nama anggota = kunci/nama akun) | ya |
| `BARIS_BP(L1.16.MAP_GL[n])` | saldo TB model (tanda alami, §6) akun yang dipetakan ke n; tanpa peta → kosong | ya |
| `MIN_BATAS(a, batas)` | batas kosong → a; selain itu min(a, batas) | |
| `BULAT_ATAS(x)` | bilangan bulat terkecil yang tidak kurang dari x; kosong = 0. Dipakai biaya berjenjang (shift tambahan) | |
| `AWAL(e)` | e di bulan sebelumnya. Di bulan pertama lihat §5 | |
| `BERIKUT(e)` | e di bulan berikutnya; bulan terakhir horizon → e bulan itu sendiri + `peringatan` (K-03, T-09) | ya |
| `YTD(e)` | Σ e dari Januari tahun berjalan s.d. bulan ini, dalam horizon. Bulan sebelum horizon tidak diketahui (dianggap nol) | ya bila horizon tidak mulai Januari |
| `SEBELUM_YTD(e)` | e di bulan sebelumnya bila masih tahun buku yang sama; Januari → 0; bulan pertama bukan Januari → saldo pembuka e (+ peringatan) | |
| `BULAN_KE(p)` | nomor bulan 1–12 | |
| `BULAN_PERTAMA(p)` | p = bulan pertama horizon | |
| `HARI_DALAM_BULAN(p)` | `hari_kalender` periode.csv bila ada, selain itu kalender | |
| `INDEKS_KUMULATIF(x)` | Π (1 + x_j) untuk j = bulan pertama s.d. bulan ini, termasuk bulan ini; basis 1 sebelum horizon (K-07, T-11). x dianggap tarif per bulan | ya |
| `NILAI_KINI(a, r, n)` | anuitas di muka: a·(1−(1+r)^−n)/r·(1+r); r = 0 → a·n (K-64, T-06) | ya |
| `GARIS_LURUS(j, n, mulai)` | dua mode, lihat bawah | ya |

`GARIS_LURUS`:
- **Mode jendela** (mulai = tanggal/periode, mis. `TGL_MULAI[a]`, `MULAI_SEWA[l]`): j/n bila mulai ≤ bulan < mulai + n, termasuk bulan mulai (T-07). Mulai kosong → 0. j dan n dibaca di bulan berjalan, jadi penambahan atau pelepasan mengubah beban mulai bulan itu.
- **Mode kohort** (mulai = `L1.1.PERIODE`, dipakai prepaid, docking, capex unit, pendapatan diterima di muka): tiap bulan j ≤ t dalam horizon menyumbang j_j / n_j selama t − j < n_j. Pembayaran sebelum horizon tidak diamortisasi oleh rumus ini (saldo pembukanya tetap di baris saldo).
- Masa ≤ 0 untuk jumlah tidak nol diperlakukan sebagai bagi nol.

Enum dan teks (`AKTUAL`, `BP`, `LANGSUNG`, …) bernilai teks. Huruf dimensi sebagai nilai (`SAMA(L2.E4.KANDANG_H[h], s)`) bernilai nama anggota yang terikat.

## 5. Bulan pertama: AWAL dan saldo pembuka

`AWAL(e)` di bulan pertama menghitung e dalam konteks pembuka. Di konteks itu setiap rujukan bernilai:
1. `saldo_awal.csv` bila diisi, untuk baris apa pun, termasuk KUANTITAS seperti `L2.E2.STOK_UNIT` (T-15) dan MEMO;
2. untuk baris penjumlah saldo, nilai yang disusun dari saldo awal komponennya (T-08). Baris penjumlah saldo = RUMUS SUBTOTAL/SALDO tanpa fungsi lintas bulan, yang hanya merujuk baris SALDO, konstanta, atau baris penjumlah saldo lain (rekursif). Contoh: `L1.15.MK_ASET`, `MK_LIAB`, `L2.IF.SALDO_PERSEDIAAN`. Jadi `AWAL(L1.15.MK_LIAB)` di Januari = Σ saldo awal PIUTANG, UTANG_GAJI, dan seterusnya, bukan nol;
3. selain itu kosong. Arus bulan sebelum horizon tidak diketahui, sehingga baris SALDO yang tidak merujuk dirinya (mis. `L1.9.UTANG_GAJI`) harus diisi di saldo_awal.

`AWAL(JUMLAH_c(L1.14.CKPN_SALDO[c]))` otomatis menjumlah saldo awal per kanal. Uji: kasus k20.

## 6. TB (`tb_akhir.csv`, `tb_rekon.csv`)
- Pembawa akun: baris RUMUS dan ASUMSI ber-`akun_penampung` dengan arus_saldo ARUS atau SALDO. AKTUAL tidak membawa akun (cermin, §8).
- Saldo akun (KONTRAK butir 9, Fase 6 C-01):
  - akun neraca (aset, liabilitas, ekuitas) yang punya baris SALDO berakun: `Σ SALDO` berakun. Bila rumus SALDO itu, di tingkat teratas (+/−, termasuk `JUMLAH_x`), menetto baris ARUS yang berakun ke akun neraca **lain** yang tidak punya baris SALDO (SALDO_PPN − PPN_MASUKAN; UTANG_PPH − PPH25), saldo akun lawan itu (`tb_awal + Σ ARUS`-nya) ditambahkan kembali dengan koefisiennya, sehingga TB bruto per akun (`_koef_dangkal`, `tb_alami`);
  - akun lain yang punya baris ARUS (akun laba rugi, akun neraca tanpa baris SALDO): `tb_awal + Σ tanda × ARUS`. Akun laba rugi ditutup di Januari bila horizon melewati tahun;
  - akun lain: `tb_awal`.
- Alasan C-01: registry bukan pembukuan berpasangan; untuk banyak akun neraca hanya satu kaki jurnal yang berakun (KAS hanya hasil jual dan efek kurs; PERS_JADI hanya biaya selesai; utang THR/bonus hanya pembayaran), sehingga `tb_awal + Σ ARUS` tidak bermakna untuk akun itu. Back test PRD-03 (SELISIH.md C-01).
- Saldo normal akun berjenis pendapatan adalah kredit, kecuali akun pengurang pendapatan yang namanya berawalan potongan, retur, klaim, pengurang pendapatan, atau promo dan rafaksi (debit). Klaim ditambahkan sesudah kunci PRD-01 menemukan tandanya terbalik.
- Tanda ARUS terhadap akunnya dibaca dari koefisien baris itu di rumus SALDO akun yang sama (`AWAL(S) + masuk − keluar`, juga lewat subtotal tak berakun sampai 4 tingkat). Bila tidak ditemukan, tandanya +1 ke arah saldo normal.
- Saldo normal: aset dan beban debit; liabilitas, ekuitas, dan pendapatan kredit.
- Tinjau (heuristik nama): aset bernama "Akumulasi…/Cadangan…" dianggap kredit; pendapatan bernama "Potongan…/Retur…" dianggap debit.
- **Batas:** registry bukan pembukuan berpasangan. Banyak saldo neraca (KAS, utang gaji, PPN) dibentuk dari jadwalnya, bukan dari ARUS berakun yang sama. Karena itu `tb_rekon.csv` (ARUS lawan SALDO) wajar berisi beda untuk akun seperti KAS, UTANG_THR, dan SALDO_LABA; `tb_akhir.csv` sejak C-01 memakai SALDO untuk akun neraca itu. TB keseluruhan belum seimbang: akun biaya produksi diakunkan menurut sifat dan lagi lewat HPP/AFKIR/IDLE, dan SALDO_LABA (SALDO) sudah memuat laba berjalan; akun neraca saja saling seimbang.

## 7. Konvensi TEMUAN-KEBIJAKAN PRD-03 (T-06 s.d. T-18)

| Butir | Penanganan mesin |
|---|---|
| T-06 NILAI_KINI | anuitas di muka (§4). ROU_AWAL dihitung ulang tiap bulan dari BAYAR_SEWA bulan itu, persis rumus (tidak dibekukan saat mulai sewa) |
| T-07 GARIS_LURUS | mode jendela termasuk bulan mulai, n bulan lalu berhenti; TGL/BULAN_SIAP berformat `YYYY-MM` |
| T-08 AWAL subtotal | disusun dari saldo awal komponen (§5); diuji k20 |
| T-09 BERIKUT bulan terakhir | nilai bulan itu sendiri + peringatan (K-03) |
| T-10 penyebut hari | mengikuti rumus apa adanya (hari kalender bulan berjalan) |
| T-11 INDEKS_KUMULATIF | termasuk bulan berjalan, basis 1 sebelum bulan pertama, tarif dianggap bulanan |
| T-12 format bulan | `YYYY-MM` → periode; angka → angka. BULAN_THR/BONUS diisi 1–12 dan dibandingkan dengan BULAN_KE; BULAN_SIAP, BULAN_LEPAS, MULAI_SEWA, TGL diisi `YYYY-MM` |
| T-13 nama anggota | dicocokkan tanpa beda huruf besar kecil. Selektor ke anggota yang tidak ada → 0 + `peringatan` di galat.csv (bukan diam-diam) |
| T-14 sumber atribut | isian dahulu, lalu atribut anggota.csv; bila beda, `peringatan` |
| T-15 saldo awal KUANTITAS | diterima untuk baris apa pun |
| T-16 dua revolver | mesin menghitung rumus apa adanya: tiap fasilitas REVOLVER menarik seluruh kekurangan kas, jadi dua revolver menarik ganda. Neraca tetap seimbang (kas dan utang naik bersama), sehingga uji neraca tidak menangkapnya. Temuan registry `L1.12.REVOLVER` |
| T-17 pembagi nol | baku: galat sel yang merambat (laba rugi dan neraca menjadi `GALAT`, tidak hilang diam-diam). `--bagi-nol=nol` hanya untuk uji identitas, dan setiap kejadian dicatat |
| T-18 PORSI_BERSAMA kosong | kosong = 0 sesuai aturan umum, tanpa bawaan 1. Biaya bersama keluar dari biaya produk dan `L1.9.CEK_SDM_BERSAMA` tidak nol. Isian wajib 1 untuk paket satu engine |

Rumus registry yang membuat hasil tak bermakna (dilaporkan, tidak diubah): T-16 revolver ganda; bagi nol tanpa penjaga (§9.3); indeks tak terikat di OPS-39 (§9.3; OPS-33 ditutup di registry).

## 8. Uji unit (`python3 -I uji/uji_mesin.py`)

21 kasus, 122 pemeriksaan, **semua lulus**. Kasus:
- k01 JUMLAH_p dan anggota dari catatan;
- k02 MAKS_s, ARGMAKS_s, PERTAMA_s, PRODUK_HILIR_s;
- k03 JIKA, SAMA, KOSONG, MIN, MAKS, MIN_BATAS, kosong = nol;
- k04 AWAL dengan saldo awal, tiga bulan;
- k05 YTD dan SEBELUM_YTD melewati tahun buku;
- k06 BULAN_KE, BULAN_PERTAMA, HARI_DALAM_BULAN dari periode.csv, pola THR;
- k07 NILAI_KINI di muka (dibanding jumlah faktor diskonto satu per satu) dan r = 0;
- k08 GARIS_LURUS jendela, mulai kosong, kohort;
- k09 INDEKS_KUMULATIF;
- k10 selektor anggota `[k=LANGSUNG]` di baris skalar, di baris berdimensi sama, dan di dalam JUMLAH;
- k11 selektor atribut (huruf `=u` dan enum `=REVOLVER`), atribut dari isian dan dari anggota.csv;
- k12 masuk_ke: saringan atribut, anggota tetap, siaran dimensi, DIMENSI L3 ke engine, sel tak tercakup tetap kosong;
- k13 sirkular dinamis dan statis, AWAL memutus sirkular;
- k14 bagi nol menjadi galat dan merambat, JIKA menjaga, mode nol;
- k15 SUSUN_g, PILIH_BASIS, alokasi pool;
- k16 BERIKUT termasuk bulan terakhir;
- k17 AKTUAL hanya di bulan AKTUAL, register teks, register saldo pembuka di bulan BP;
- k18 tb_akhir dan tb_rekon (tanda ARUS dari rumus SALDO);
- k19 kanal bersama lintas engine lewat L2.IF;
- k20 AWAL subtotal disusun dari saldo awal komponen, saldo awal KUANTITAS;
- k21 BULAT_ATAS dan pola ambang (cadangan membatasi, JIKA menjaga pembagi nol).

## 9. Uji keseimbangan berdimensi (`python3 -I uji_neraca_dim.py [KODE ...] [--benih N] [--tanpa-bisect]`)

### 9.1 Rancangan

**Anggota:** setiap (lingkup, huruf) yang dipakai mendapat minimal 2 anggota, ditambah semua nama yang disebut selektor dan masuk_ke (mis. `k` mendapat LANGSUNG…UMUM, `s` mendapat `oven`). Pool `g` mengikuti SUSUN.

**Isian acak per bulan:**
- % 0,001–0,3;
- hari 5–60;
- bulan 6–60;
- Rp 1 jt–900 jt;
- Rp/x 1 rb–900 rb.

**Isian teks:**
- nomor bulan 1–6 untuk baris yang dibandingkan dengan BULAN_KE;
- periode di horizon atau sebelumnya untuk baris bulan/tanggal;
- untuk atribut: nilai enum dari selektor, SAMA, dan catatan, atau anggota huruf tujuan.

**Fase A:** 2027-01..06, saldo awal nol. ASUMSI yang hanya dipakai sebagai pembuka (cabang BULAN_PERTAMA) dikosongkan.

**Fase B:** saldo awal tidak nol yang **seimbang** = keadaan akhir fase A. Semua baris SALDO dan semua baris yang dirujuk di dalam AWAL/SEBELUM_YTD, termasuk KUANTITAS dan MEMO, menjadi saldo_awal. Register pembuka (`HARGA_AWAL`, `AKUM_AWAL`) diisi dari HARGA/AKUM akhir fase A. Isian acak baru, 2028-01..06.

**Toleransi:** |CEK_NERACA| ≤ max(0,001 Rp; 1e-24 × skala neraca). Pada isian acak, beberapa paket menghasilkan angka sekitar 1e27, sehingga presisi 34 digit memberi sisa pembulatan.

**Pemicu:** blok baris ASUMSI numerik dinolkan dengan ddmin sampai tersisa himpunan minimal yang masih tidak seimbang. Lalu dicetak baris Rp berakun yang tidak nol. Di fase B saldo awal tidak dibisect (subset saldo awal tidak seimbang).

**Bagi nol:** galat bagi nol dicatat dari jalan mode ketat, lalu neraca dinilai dengan `bagi_nol='nol'`. Banyak bagi nol berasal dari kuantitas acak negatif atau nol (mis. unit tersedia negatif), jadi keseimbangan tetap bisa diuji.

### 9.2 Hasil (benih 1 dan benih 2, fase A dan B)

- **79 dari 80 paket seimbang** di kedua fase dan kedua benih. Sisa terbesar sekitar 1e-9 Rp, pembulatan Decimal.
- **OPS-33 (sebelum Des 2026): GALAT** di semua bulan, jadi neraca tidak bisa dinilai. Penyebabnya `L3.OPS33.KIRIM_KE_DAPUR` (dimensi p, masuk_ke `L2.E1.VOL_PESAN[p,c=dapur outlet]`). Rumusnya `L2.E2.BELI_UNIT[m: L3.OPS33.ASAL_BAHAN=INTERNAL]` memakai huruf `m` yang tidak terikat, karena baris itu berdimensi p (produk E1), bukan m (bahan E2). Galat mengalir ke volume pesan E1, lalu ke persediaan, HPP, laba, kas, dan neraca. Pemetaan anggota p E1 ke m E2 tidak dinyatakan di registry.
- Tidak ada paket TIDAK SEIMBANG.

**Uji harness (mutasi salinan PRD-03 di /tmp, registry tidak diubah):**
- **MUT1**, `- L1.11.HARGA_LEPAS[a]` dihapus dari `L1.11.HARGA`: tertangkap (fase A bulan 4: 1.319.990.670). ddmin menunjuk `L1.11.CAPEX` sebagai pemicu minimal.
- **MUT2**, saringan `L1.11.PENY_TUJUAN` diubah ke `TUJUAN=PABRIK` (penyusutan JUAL/UMUM hilang dari laba rugi): **tetap seimbang**. Arus kas operasi menambahkan kembali `JUMLAH_a(PENY)`, bukan penyusutan yang dibebankan. Kesalahan laba rugi lalu mendarat di kas, sehingga laba, kas, dan ekuitas naik sama besar.

**Batas uji:** model kas tidak langsung menyeimbangkan sendiri kesalahan di sisi laba rugi, apa pun asalnya (penyaringan, porsi, dimensi). Uji neraca hanya menangkap roll-forward saldo yang tidak cocok dengan turunan arus kasnya. Penjaga untuk kelas kesalahan lain adalah KUNCI hitung tangan (backtest), CEK `L1.11.CEK_PENY_TUJUAN`, dan `L1.9.CEK_SDM_BERSAMA`.

### 9.3 Galat di paket (hitung penuh mode ketat, isian acak benih 1: `uji_neraca_dim/GALAT80.csv`)

**Sirkular:** tidak ada di 80 paket, baik dinamis maupun statis.

**Indeks tak terikat** (galat struktural, tidak bergantung data):
- OPS-33 `L3.OPS33.KIRIM_KE_DAPUR` (m tak terikat) dan `L3.OPS33.HARGA_TRANSFER` (p tak terikat): DITUTUP Des 2026 di registry lewat peta `L3.OPS33.PRODUK_ASAL` (BP-SKEMA §16); mesin tidak diubah;
- OPS-39 `L3.OPS39.CEK_KONSOL_KELUAR_MASUK`: dimensi c, merujuk `L2.E1.VOL_JUAL_BP[p,c]`, sehingga p tak terikat.

**Bagi nol tanpa penjaga:** 293 sel asal di 69 paket. Yang muncul di banyak paket:
- `L2.E5.HARGA_RATA` (11 paket), `L2.E2.HPP_VAR` dan `L2.E3.HPP_VAR` (10), `L3.*.RABAT_PER_UNIT` (8);
- `L2.E6.OVH_VAR_ARMADA`, `UPAH_VAR_ARMADA`, `UTILISASI`, `UTIL_ARMADA`, `PDPT_HARI` (7), `UPAH_ARMADA` (6);
- `L2.E10.NRR` (5), `L2.E12.HARGA_RATA` dan `TAKE_NETO_PERAN` (4), `L2.E4.HARGA_NETO` (4), `L2.E3.PITA_RATA` (3), `L2.E1.HPP_UNIT`;
- `L2.E*.ALOKASI`, `OVH_VAR_PRODUK`, `UPAH_PRODUK`;
- banyak baris per unit lapis 3 (`*_PAK`, `*_UNIT`, `*_U`, `*_KG`).

Pola umumnya:
- rata-rata tertimbang dengan penyebut `AWAL(stok) + beli` yang bisa nol;
- alokasi dengan penyebut `JUMLAH_x(basis)` yang bisa nol;
- rasio per unit dengan penyebut volume produksi atau jual.

Sebagian penyebut nol muncul karena isian acak (kuantitas nol atau negatif). Pembaginya tetap tanpa penjaga, dan pada data nyata (produk tidak diproduksi bulan itu) laba rugi dan neraca akan menjadi GALAT. Daftar lengkap per paket ada di GALAT80.csv.

## 10. Batas dan tinjau
- Tafsiran yang bertanda tinjau ada di §4 dan §6: `NILAI_KINI`, `GARIS_LURUS` (mode kohort), `BERIKUT` bulan terakhir, `INDEKS_KUMULATIF`, `YTD` di horizon yang tidak mulai Januari, `ARGMAKS` seri, `HITUNG_KOSONG`, `BARIS_BP`, dan tanda TB.
- Anggota dari catatan DIMENSI bersifat heuristik. Backtest harus memakai anggota.csv.
- Huruf L3 di paket multi-engine dipetakan menurut aturan §3.1. Bila satu baris L3 mencampur huruf yang sama dari dua engine, anggota yang tidak cocok bernilai 0.
- Rujukan ke anggota lingkup lain bernilai 0 tanpa peringatan. Ini disengaja untuk kanal bersama.
- Horizon melewati tahun: akun laba rugi di TB ditutup di Januari tanpa dipindah ke saldo laba (TB tidak seimbang setelah penutupan; pos laporan di hasil.csv tidak terpengaruh).
- Kecepatan: hitung penuh satu paket 1–12 detik.
