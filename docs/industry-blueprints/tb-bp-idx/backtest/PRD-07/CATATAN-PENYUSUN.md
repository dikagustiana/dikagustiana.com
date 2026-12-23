# CATATAN PENYUSUN: skenario dan kunci PRD-07 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-07, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh OPS-31 serta PRD-01 yang diizinkan (kebijakan OPS-31, catatan penyusun OPS-31, contoh berkas masukan dan kunci OPS-31, skrip `skenario_ops31/*.py`, `skenario_prd01/tulis.py`). Skrip: `/home/claude/skenario_prd07/hitung.py`, `tulis.py`, `kunci_md.py`. Semua angka REKAAN.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. Satu-satunya `ls` yang dijalankan adalah pada `/home/claude/skenario_prd01/` (folder skrip yang diizinkan; isinya tiga berkas `.py`). Folder `backtest/PRD-07/` dan `backtest/OPS-31/` tidak pernah didaftar; berkas di sana dibuka hanya dengan nama yang disebut di tugas.
3. BP-SKEMA §1–§3 tidak dibaca karena berada di `kerja/`. Semua tafsiran berasal dari KEBIJAKAN saja.
4. Lapis umum (K-40..K-104) disalin dari `skenario_ops31/hitung.py` lalu disesuaikan sesudah membandingkan teks tiap kebijakan PRD-07 dengan OPS-31 kalimat per kalimat. Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

**Baris AKUN**

1. **Tanda.** Debit positif, kredit negatif (sama dengan `tb_awal.csv` dan OPS-31).
2. **Akun laba rugi diisi menurut sifat, kumulatif sejak Januari.** `PENJUALAN` = pendapatan kotor produk (kredit); `POTONGAN`, `KLAIM`, `RETUR`; `PDPT_SAMPINGAN` = penjualan ekor culling (kredit); `GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*` = semua kelompok SDM termasuk yang dikapitalisasi; `PENY` = semua aset tetap; `PENY_ROU`; `OVH_T_*` = pool 4–9 (bagian dasar + bertarif); `GA_*`; `JASA_MANAJEMEN` = alokasi biaya bersama; `KIRIM`, `KOMISI`, `PROMOSI`, `LISTING`, `JUAL_KHUSUS`, `CKPN_BEBAN`; `UNTUNG_NW` (kredit bila untung). Kebijakan tidak menyebut akun mana menampung apa; selisih di baris ini dibaca sebagai beda penyajian lebih dulu.
3. **`AKUN:HPP`, `IDLE`, `BEBAN_DEPLESI`, `SUSUT_PERS`** diisi menurut fungsi: beban pokok produk terjual (K-36b), beban kapasitas menganggur, beban kematian dan culling, beban susut persediaan. Karena biaya farm dikapitalisasi ke aset biologis dan persediaan hasil, jumlah semua baris `AKUN:` **tidak** nol (akun sifat dan akun fungsi sama-sama terisi dan tidak ada akun "biaya dikapitalisasi" di AKUN-TB). Yang diuji nol di `tulis.py` adalah: akun neraca + laba rugi menurut pos laporan + saldo laba awal − dividen. `AKUN:VARIANS` tidak ditulis (nol).
4. **`AKUN:SALDO_LABA` tidak ditulis** (mengikuti OPS-31). `AKUN:MODAL` memuat setoran Februari.
5. **Akun PPN dan PPh** mengikuti pola OPS-31: `UTANG_PPN` = saldo awal + keluaran kumulatif − setoran kumulatif; `PPN_MASUK` = masukan kumulatif; `UTANG_PPH` = beban pajak kini kumulatif; `PPH25` = angsuran kumulatif. Di Februari saldo PPN neto lebih bayar tetapi `UTANG_PPN` tetap kredit bruto.

**Engine (B–E)**

6. **K-21, bulan dengan ekor masuk.** Dipakai harfiah: di Februari seluruh kelompok penggemukan (157,6 ekor lama + 100 baru) berumur 430 + 28 × 0,4 = 441,2 hari dan berbobot 384 + 1,2 × 28 × 0,4 = 397,44 kg; bobot lama (387,2 kg) dibuang. Bakalan sengaja dibuat berat (400 kg kirim) supaya nilai wajar tidak melompat tidak wajar. Terpengaruh: `BOBOT`, `UMUR`, `PANEN_KG`, `PDPT_AFKIR`, `ADJ_NW`, `UBAH_NW`, produk jadi, dan semua yang di hilirnya di Februari dan Maret. **Ini tafsiran paling berisiko.**
7. **K-20, porsi bulan.** Dikalikan ke mutasi bersih (masuk bruto − mati − culling − panen), termasuk ekor mati saat tiba. Porsi bulan diisi di semua kelompok dan semua bulan (0,5; penggemukan Februari 0,4).
8. **K-19.** Ekor mati = mati saat tiba + tersedia × mortalitas; "tersedia" sudah tanpa ekor mati saat tiba. Biaya per ekor (K-35) dibagi populasi awal + masuk **bruto**, sehingga ekor mati saat tiba ikut membawa biaya ke beban kematian.
9. **K-35 butir 5–7.** Kelompok tanpa umur afkir (penggemukan): sisa hari = hari kalender, porsi amortisasi nol karena porsi laktasi kosong. Porsi amortisasi memakai porsi laktasi isian (bukan rasio ekor-hari). Dasar amortisasi sudah dikurangi beban kematian dan biaya ternak dipanen bulan itu. Umur yang dipakai umur akhir bulan itu.
10. **K-35a.** Saldo awal penyesuaian nilai wajar penggemukan diisi 240.000.000 (angka bulat; rumus atas saldo pembuka memberi 240.960.000). Selisih 960.000 masuk keuntungan nilai wajar Januari. Nilai wajar memakai bobot hidup seluruh populasi akhir × porsi 40%. "Dilepas saat panen" boleh negatif dan dipakai apa adanya.
11. **K-35b.** Utang plasma dihitung ulang dari biaya kemitraan bulan itu × 10 ÷ hari; saldo pembuka 2.000.000 angka rekaan. Kas dibayar = biaya − kenaikan utang.
12. **K-36a.** Susut pengolahan karkas (50%) berlaku untuk panen semua kelompok yang masuk produk karkas, termasuk afkir induk perah (bauran jual induk perah 100% karkas). Kambing dan domba: 40% biaya kelompok + amortisasi menjadi biaya susu; biaya kemitraan masuk lewat bauran jual.
13. **K-36b.** Urutan: stok target dari produksi bulan itu; susut dari stok awal; volume jual = sisa. Batas nol volume jual tidak pernah mengikat.
14. **K-11.** Harga susu per kg = harga per liter ÷ 1,03 untuk semua susu, termasuk susu kambing dan domba yang berat per liternya 1,04. Sel produk × kanal tanpa porsi kanal tidak diberi harga.
15. **K-14.** Bobot akhir bulan itu (di Februari: 397,44 kg). Diterima tunai berikut PPN 11% penuh.
16. **K-23 dan K-52, kelompok pindah pen.** Di Maret `kandang kambing dan domba` kosong: kapasitasnya tetap masuk pembagi utilisasi, ekor-hari dan jam kurangnya nol. Ekor-hari kambing dan domba Maret dibayar borongan dengan tarif `pen penggemukan` (400), dan jam orangnya ikut menimbulkan jam kurang di pen itu.
17. **K-23a.** Anak kandang per pen pecahan (0,5 dan 0,4) tidak dibulatkan; jam tersedia memakai hari kerja (26 / 24 / 26).
18. **K-24.** Kg segar per kg bahan kering mineral diisi 1 (kosong berarti nol). Vaksin dipakai per ekor-hari oleh induk perah dan kambing dan domba, dan per ekor masuk oleh penggemukan. Alas kandang diisi lewat `L3.PRD07.OBAT_EKOR_HARI`.
19. **K-26.** Hari stok dan hari kalender bulan itu; Maret memakai pemakaian Maret sendiri. Harga konsentrat naik di Februari. Silase Januari: unit dibeli nol, harga rata-rata = saldo awal ÷ stok awal.
20. **K-28.** Harga bakalan, bobot kirim, susut, dan umur masuk diisi `*` untuk penggemukan walau ekor masuk hanya Februari.
21. **K-29, pool 3.** Memuat penyusutan kandang, mesin perah baru (mulai Februari), dan aset hak guna sewa lahan hijauan (tujuan PABRIK, mulai Februari).
22. **K-30, K-31.** Porsi variabel pool 1 diisi 20% (tabel hanya menyebut SEMI). Beban menganggur mencakup bagian tetap kesembilan pool, termasuk SDM dan penyusutan.
23. **K-29a.** Bagian bertarif = tarif × ekor-hari semua kelompok × indeks inflasi; ikut dasar akrual, PPN masukan, dan utang lain-lain; dibagi ke kelompok menurut ekor-hari tanpa faktor serap.
24. **K-32, pool 8.** Basis keluaran = susu kg + bobot **hidup** dipanen (sebelum susut karkas).
25. **K-33.** Upah langsung = seluruh biaya SDM LANGSUNG (gaji, harian dan borongan, THR, bonus, BPJS), dibagi menurut jam orang kelompok.

**Lapis umum (F–N)**

26. **K-45, biaya bersama.** 10.000.000 × 30% = 3.000.000 per bulan; tidak diindeks, tunai, tanpa PPN, tidak masuk akrual dan utang lain-lain; akun `JASA_MANAJEMEN` (tebakan). Pos ini belum pernah diuji di OPS-31.
27. **K-40, K-41.** Pengiriman memakai kg semua produk per kanal (susu dalam kg); komisi memakai pendapatan neto kanal tanpa penjualan culling.
28. **K-52, K-56.** Upah harian dan borongan masuk dasar utang gaji LANGSUNG; tidak menambah dasar BPJS, THR, atau bonus.
29. **K-66.** Dasar akrual = 6 pos beban umum tunai + pool 4–9 (dasar + bertarif).
30. **K-72.** Setoran modal 500 juta di Februari (belum pernah diuji di OPS-31).
31. **K-82.** Februari lebih bayar -129.506.599; tidak ada setoran di Maret, saldo terkompensasi menjadi 17.775.333.
32. **K-83.** Penghasilan kena pajak kumulatif Februari negatif, dipotong nol; beban pajak kini Februari -17.685.843. Maret = 22% × kumulatif Maret.
33. **K-103.** Arus kas operasi dikurangi kerugian pengukuran kembali imbalan kerja (6 juta, Maret), terbukti lewat uji kas metode langsung.
34. **K-65.** Saldo pembuka dibayar di muka diamortisasi 1/12 per bulan; `L1.12.SISA_MASA_AWAL` kosong.
35. **Ditulis dua kali** seperti OPS-31: aset tetap pembuka di `isian.csv` (`L1.11.HARGA_AWAL`, `L1.11.AKUM_AWAL`) dan `saldo_awal.csv` (`L1.11.HARGA`, `L1.11.AKUM`); tujuan aset, tujuan sewa, dan jenis fasilitas di atribut `anggota.csv` dan di isian.

**Berkas**

36. `kunci_rinci.csv` memuat `L2.E4.PDPT_NETO` untuk semua 16 sel produk × kanal; 9 sel tanpa porsi kanal bernilai nol. `L2.E4.PAKAI` = pemakaian **rencana** (sesudah selisih pakai). `L2.E4.HPP_KG` = biaya rata-rata tertimbang bulan itu. `L2.E4.UPAH_VARIABEL` sesudah indeks upah.
37. `saldo_awal.csv`: `L2.E4.KG_HIDUP` = populasi × bobot awal; `L2.E4.MASUK_KUM` diisi 220 / 130 / 450 (memo); `KELUAR_KUM` dan `HASIL_KG_KUM` tidak diisi.
38. Pos `L1.13.MODAL` di kunci = modal sesudah setoran.

## C. Syarat skenario bagian P

Kedelapan belas syarat terpenuhi; bukti angka di `KUNCI.md` bagian 5. Semua pembagi wajib tidak nol. Tidak ada syarat yang gagal.

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Plafon rekening koran tidak pernah mengikat. Teruji: lunasi sampai habis (Januari), tidak bergerak (Februari), tarik (Maret 358.625.604).
2. Batas nol volume jual (K-36b) dan batas bawah sisa hari produksi (K-35) pada kelompok laktasi tidak pernah mengikat. Batas nol unit dibeli hanya mengikat pada silase Januari.
3. Ekor masuk hanya pada penggemukan; porsi bulan kosong tidak teruji; nilai wajar hanya pada satu kelompok dan saldo penyesuaiannya selalu positif (yang negatif hanya perubahan Februari).
4. Tidak teruji: valas, input skenario L1.17, rugi fiskal awal, PPh 29, derivatif, kas dibatasi, dana talangan, blok K-17, bonus dibayar (bulan 12), jumlah orang khusus, lebih dari satu departemen, susut pengolahan produk selain karkas.
5. Hanya tiga bulan BP; varians dan pembanding aktual tidak teruji. Pos memo bagian O tidak masuk kunci.
6. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua. Pemeriksaan yang benar-benar terpisah: 168 identitas (`hitung.py: periksa`), kas metode langsung, neraca saldo menurut fungsi, dan biaya farm menurut sifat = biaya kelompok + beban menganggur.
7. Baris `AKUN:` laba rugi belum bisa diuji silang menjadi nol (lihat B-3); anggap sebagai usulan penyajian.

## Revisi 11

- Perubahan: satu akun TB baru, `AKUN:BIAYA_DISERAP`. K-34 hanya berubah kalimat; hitungan lain tidak disentuh.
- Isi: upah langsung per kelompok (K-33) + overhead per kelompok (K-32, termasuk K-29a), ketiga kelompok. Ditulis negatif, kumulatif sejak Januari. Diuji lewat jalan kedua (bagian O, butir Pemeriksaan): SDM LANGSUNG + sembilan pool + bagian mengikuti kegiatan − menganggur. Selisih nol tepat tiap bulan.
- B-3 dan D-7 (jumlah baris `AKUN:` tidak nol karena tidak ada akun biaya dikapitalisasi) tidak berlaku lagi: akunnya kini ada.

| Bulan | `AKUN:BIAYA_DISERAP` | Jumlah akun neraca | Jumlah akun laba rugi | Minus laba bersih kumulatif | Saldo `IDLE` |
|---|---|---|---|---|---|
| 2027-01 | -155.855.096 | 0 | -50.055.343 | -60.704.353 | 10.649.009 |
| 2027-02 | -332.933.165 | 0 | 29.875.324 | 19.226.317 | 10.649.009 |
| 2027-03 | -498.059.491 | 0 | -31.590.553 | -62.261.838 | 30.671.284 |

- Kontrol TB lulus tepat (pecahan penuh) di `tulis.py`: akun neraca berjumlah nol; akun laba rugi = minus laba bersih kumulatif + `IDLE`. `SALDO_LABA` tetap tidak ditulis di `kunci.csv`; di kontrol neraca nilainya diambil dari pos `L1.13.SALDO_LABA`. Akun lain di `AKUN-TB.csv` yang tidak ditulis bernilai nol; bila tidak, kontrol ini gagal.
- Bukti tidak ada yang ikut berubah: dibanding salinan lama (`/home/claude/skenario_prd07/lama10/`), `kunci.csv` hanya bertambah tiga baris itu, dan `kunci_rinci.csv` sama byte demi byte.
- Tafsiran baru yang berisiko: tidak ada. Masukan tidak diubah. Tidak ada berkas terlarang yang dibuka. Yang perlu diakui: `ls` atas folder paket memperlihatkan nama (bukan isi) berkas terlarang, dan bagian penulis kebijakan di `tugas/TAMBAHAN-KUNCI-G.md` ikut terbaca (aturan kerja umum, tanpa rumus atau angka).
