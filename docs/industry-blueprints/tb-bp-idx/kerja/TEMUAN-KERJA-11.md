# Temuan kerja 11

Status: USULAN. Data rekaan. Angka juta rupiah (jt), urut Januari / Februari / Maret. Ditulis 22 Des 2026.

Sumber: bagian "Revisi 11" di `backtest/<KODE>/tertutup/CATATAN-PENULIS.md` (74 paket) dan `backtest/<KODE>/CATATAN-PENYUSUN.md` (58 paket), serta bagian keraguan di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`. Butir yang sama dari banyak paket digabung. Berkas ini memuat rincian rumus, jadi tertutup bagi penyusun kunci.

Belum ada yang diperbaiki. Sebagian besar masih klaim agen. Butir yang rumusnya sudah dibaca ulang saat berkas ini disusun ditandai "rumus dibaca ulang"; dampaknya tetap belum diuji dengan memasang perbaikan.

"Hidup" berarti mengubah angka di masukan sekarang. "Laten" berarti nol selama isiannya seperti sekarang.

## 1. Rumus yang dicurigai masih salah

### 1a. Hidup di masukan sekarang
| No. | Engine atau paket | Masalah | Paket yang menyebut | Dampak | Usulan |
|---|---|---|---|---|---|
| T1 | PRD-80 | Gas susulan dibebankan dua kali. Pembelian gas memuat seluruh pemakaian pada harga penuh, sedangkan hak yang sudah dibayar di muka juga dibebankan untuk volume yang sama. Rumus dibaca ulang. | PRD-80 | gas yang dibeli lagi: 526,5 / 0 / 3.168,75 (hitungan penulis kebijakan). Sudah ada sebelum kerja 11, kini tampak di beban pokok dan EBITDA | kurangi pembelian gas dengan volume susulan; hitung ulang kunci PRD-80 |
| T2 | E5, utang kontraktor | Batas baru hanya mencegah utang melebihi saldo awal ditambah tagihan bulan itu. Bila hari bayar lebih dari sebulan, bagian di atas satu bulan ditaksir dari tagihan bulan ini, dan utang menjadi nol di bulan tanpa tagihan. Rumus dibaca ulang. | OPS-49, 51, 55, 75, PRD-77 | hidup di OPS-75 dan PRD-77 (45 hari), belum dihitung; laten di paket lain | pakai pola dua bulan seperti piutang klaim E6 |
| T3 | E6, saldo pembuka piutang klaim | Saldo pembuka dianggap cair seluruhnya di Januari, juga bila hari klaim lebih dari sebulan. | OPS-37, 38, 39, 41, 62, 79 | kas Januari bisa terlalu tinggi, paling banyak 300 di OPS-38 dan 25 di OPS-37; laten di paket lain | tambah isian sisa hari atau bagian saldo pembuka yang cair di Februari |
| T4 | E1, piutang klaim pemasok | Pola yang di E6 sudah diperbaiki masih ada di sini: saldo bisa melebihi klaim bulan itu dan sisa bulan lalu tidak terbawa. Rumus dibaca ulang. | OPS-42 | OPS-42, pemasok pendukung (45 hari): saldo melebihi klaim neto bulan itu 0,6 / 0,7 / 1,2. Isian OPS-30 (45 hari) dan OPS-35 (60 hari) juga di atas sebulan; belum dihitung | samakan dengan E6. Rencana 10a bagian 4 nomor 28 menyarankan dibiarkan, jadi perlu diputuskan |
| T5 | PRD-59, PRD-77, sisa umur | Belanja baru dibagi sisa umur aset lama, bukan umurnya sendiri. Di PRD-77 mengenai komponen baru 9.000 di Februari. Di PRD-59 belanja bulan itu juga disusutkan satu bulan penuh. | PRD-59, 77 | belum dihitung | pisahkan kelompok aset lama dan baru |
| T6 | PRD-13, biaya proses atas kg yang ditolak | Biaya proses dikapitalisasi atas seluruh kg dibeli, termasuk kg yang ditolak dan diklaim. Klaim kini tidak lagi menutupnya, jadi seluruhnya ditanggung kg layak. | PRD-13; laten di OPS-27, 28, 29, 30 | belum dihitung | pakai kg sesudah selisih terima bila barang ditolak sebelum diproses |
| T7 | OPS-32, penurunan harga | Sisa penurunan harga dikenakan pada seluruh saldo berumur, termasuk unit yang dibeli sesudah harga beli turun. | OPS-32 | belum dihitung | batasi ke unit yang dibeli sebelum harga turun |
| T8 | OPS-44, buku pesanan | Buku pesanan tidak memuat kenaikan nilai kontrak karena indeks, jadi kontrak sewa alat di Maret masih negatif. | OPS-44 | memo, minus 18,8 (sebelum kerja 11 minus 313,2); laporan tidak kena | masukkan kenaikan indeks ke buku pesanan |
| T9 | PRD-80, umpan | Umpan yang dipakai masih di atas umpan fisik karena porsi olah ulang per produk. Volume jual, produksi, dan umpan diolah tidak saling mengunci. | PRD-80 | sekitar 0,05 persen umpan; rupiah belum dihitung | tambah baris cek dulu |
| T10 | E12, uang muka | Uang muka dihitung sebelum refund, piutang sesudah refund. | OPS-68 | dasar berbeda 1 persen | samakan dasarnya bila engine E12 dibuka lagi |

### 1b. Laten
| No. | Engine atau paket | Masalah | Paket yang menyebut | Usulan |
|---|---|---|---|---|
| T11 | E6, hari klaim | Sisa klaim bulan lalu memakai hari klaim bulan berjalan. Bila isian berubah di tengah horizon, klaim lama ikut berubah. Klaim lebih tua dari bulan lalu hilang dari piutang; hanya `CEK_HARI_KLAIM` yang memberi tanda. | OPS-38, 39, 41, 42, 62, 79 | pakai hari klaim bulan terjadinya; cukup dicatat selama hari klaim di bawah dua bulan |
| T12 | OPS-58 | `CREW_PER_HARI_RIG` masih menjumlah upah variabel dua kali, padahal `F_CREW` sudah dibetulkan. Rumus dibaca ulang. Hidup bila basis upah diisi JAM. | OPS-58 | perbaiki seperti R-b15 |
| T13 | E2, jam orang nol | Sisa upah langsung pabrik dibagi jam orang semua produk tanpa penjaga. Bila nol, mesin galat. Rumus dibaca ulang. | PRD-47 | beri penjaga seperti R-a22 |
| T14 | OPS-44, volume selesai | Porsi volume selesai tidak memuat skenario volume dan pekerjaan tambah. Bila porsi lewat 1, kenaikan tarif justru menurunkan nilai kontrak. Bila porsi dikoreksi mundur, nilai yang sudah terkunci tidak ikut dikoreksi. | OPS-44, `REVISI-11.md` | batasi porsi pada 1; bereskan sebelum skenario dipakai |
| T15 | OPS-32, kompensasi harga | Kumulatif kompensasi tidak pernah turun, jadi model lama tetap mengurangi penurunan harga model berikutnya. Saldo pembukanya nol. | OPS-32 | nolkan saat stok lama habis; tambah saldo pembuka |
| T16 | Paket dua engine, TB | Kontrol TB laba rugi hanya berlaku bila porsi biaya bersama kedua engine berjumlah 1. Ini penalaran atas rumus, tidak diuji. | PRD-08, 09, 10 | tambah baris cek jumlah porsi |
| T17 | E1, biaya proses | Bila biaya proses diisi, biaya atas unit yang diklaim terserap ke unit layak, tidak menjadi beban sendiri (sebab yang sama dengan T6). | OPS-27, 28, 29, 30 | ikut T6 |

### 1c. Isian yang mudah salah dan tidak ada ceknya
| No. | Isian | Paket | Usulan |
|---|---|---|---|
| T18 | Sisa umur harus diturunkan sendiri tiap bulan; bila lupa, tidak ada peringatan. | PRD-59, 77 | tambah cek sisa umur turun satu tiap bulan |
| T19 | Penurunan harga diisi kumulatif, kompensasi diisi per bulan, dan catatannya hanya ada di isian pertama. Bila kompensasi diisi untuk semua bulan, penyisihan hilang. | OPS-32 | tambah catatan isian dan cek |
| T20 | Hak ambil-atau-bayar punya dua saldo pembuka, di engine dan di lapis khusus. Bila hanya satu diisi, laporan dan pemakaian hak memakai saldo berbeda; hanya `CEK_HAK_BAHAN` yang memberi tahu. | PRD-80 | isi dari satu tempat |
| T21 | Tarif borongan nol tidak sama dengan kosong. Nol berarti produk tidak memikul borongan. | PRD-66 | tulis di catatan isian |

## 2. Pilihan kebijakan untuk pemilik
| No. | Soal | Paket yang menyebut | Hidup atau laten | Usulan |
|---|---|---|---|---|
| T22 | Akun reklasifikasi masih tanpa akun lawan: `IDLE`, `K8_BENCH`, `K14_BEBAN_RD`, overhead proyek tak terserap E11, biaya bersama E9. Jumlah akun laba rugi TB berbeda dari laba sebesar akun ini. | hampir semua | hidup, hanya TB. Kumulatif Maret terbesar: OPS-73 3.136,9; OPS-58 2.672,5; OPS-74 2.616,6. Rincian 80 paket di `REVISI-11b.md` bagian 4 | satu keputusan untuk kelimanya. Pilihannya akun lawan dengan pola `BIAYA_DISERAP`, atau pos laporan tanpa akun |
| T23 | Nama akun `HPP`, "Beban pokok penjualan – per produk", menyesatkan di paket E5 karena isinya hanya bahan. Di PRD-77 akun itu mencampur biaya penuh E3 dan bahan E5. | OPS-40, 43, 48, 49, 51, 55, 62, 79, PRD-77 | hidup, hanya nama dan susunan TB | akun sendiri "pemakaian bahan layanan" untuk E5 |
| T24 | Saldo pembuka uang muka E12 masih menurut cara lama, jadi penurunan di Januari sebagian penyesuaian sekali. Arahnya berlawanan dengan penyesuaian piutang pembuka dari kerja 10. | OPS-68, 70; laten di OPS-67 | hidup: saldo turun 956,5 (OPS-68) dan 192,1 (OPS-70) di Januari; perkiraan bagian penyesuaian 950 dan 144 | biarkan, atau susun ulang kedua saldo pembuka bersama |
| T25 | Kenaikan tarif OPS-44 diakui menurut persentase penyelesaian, jadi sebagian mengenai pekerjaan lama. | OPS-44, `REVISI-11.md` | hidup, sekitar 850 di Maret menurut rencana 10a | pilih: tetap, atau diakui langsung per volume |
| T26 | PPN masukan diakui atas seluruh pembayaran ambil-atau-bayar saat dibayar, termasuk 20 persen yang langsung hangus. | PRD-80; laten di PRD-45, 57, 65, OPS-78 | hidup, 1.788 di Februari | pastikan perlakuan pajaknya |
| T27 | Uang muka pengiklan E12 tidak kena PPN, sedangkan uang muka kontrak E8 kena. | OPS-68 | hidup, sudah ada di STATUS C1 | tunggu kepastian skema pajak |
| T28 | Klaim ke pemasok ikut menagih kemasan dan ongkos pindah antar-gudang, padahal keduanya biaya sendiri seperti biaya proses. | PRD-13 | hidup, belum dihitung | keluarkan bila pemasok memang tidak menggantinya |
| T29 | Gaji bulanan, THR, dan BPJS tenaga langsung dibagi menurut jam orang. Produk lintingan tangan memikul upah borongan penuh dan bagian terbesar gaji bulanan. | PRD-66 | hidup, belum dihitung | pisahkan jam orang yang dibayar borongan |
| T30 | Tenaga langsung kontrak pindah seluruhnya ke beban menganggur bila jam orang nol, tetapi satu jam saja sudah memindahkan semuanya ke kontrak. | OPS-46, 63, PRD-60 | laten | pilih ambang atau pembagian menurut jam terpakai; terkait butir D OPS-63 di STATUS |
| T31 | Saldo iklan prabayar memuat 12 persen iklan yang dibeli ritel sendiri dan tidak dieliminasi. | OPS-70 | hidup, belum dihitung | eliminasi seperti penjualan internal lain |
| T32 | Hitungan ambil-atau-bayar pasokan OPS-78 tetap memo, tidak dibukukan. | OPS-78 | laten | hubungkan ke blok hak bahan E3 bila ingin dibukukan |

## 3. Yang tidak teruji oleh masukan sekarang
| No. | Cabang | Paket |
|---|---|---|
| T33 | Bulan berstatus AKTUAL dengan varians produksi. Belum terbukti kontrol TB laba rugi tetap berlaku, karena varians masuk akun `VARIANS` dan `BIAYA_DISERAP` mengikuti biaya rencana. | paket E2, E3, E4 |
| T34 | Hak ambil-atau-bayar bahan: kosong di semua paket E3 selain PRD-80. Di PRD-80, bayar dan pakai di bulan yang sama tidak teruji. | paket E3 |
| T35 | Batas utang kontraktor saat saldo bulan lalu tidak nol. Di OPS-75 batas hanya mengikat di bulan pertama konstruksi; di PRD-77 tidak mengikat. | OPS-75, PRD-77, paket E5 lain |
| T36 | Klaim E6: dua bulan berurutan dan saldo pembuka. OPS-37 menguji sisa bulan lalu di bawah satu, OPS-38 batas satu dan cek negatif. OPS-41 dan 42 tidak menguji sisa bulan lalu. | OPS-37, 38, 39, 41, 42, 62, 79 |
| T37 | Klaim terima dengan biaya proses terisi. Hanya PRD-13 yang mengujinya. | paket E1 lain |
| T38 | Jam orang nol di E7. Dicoba dengan angka coba-coba atas kalimat kebijakan, tidak lewat mesin; di registry dicoba di salinan PRD-47. | OPS-44, 46, 63, PRD-47, 60 |
| T39 | Porsi kredit yang berubah antarbulan. Rumus memakai porsi bulan berikut. | OPS-67, 68, 70 |
| T40 | Harga lokal di harga penawaran OPS-35; volume kontrak OPS-44 yang berubah di tengah horizon; kapitalisasi pengembangan E2 di luar PRD-71; porsi penjualan internal PRD-61 dan 71; pool tanpa basis alokasi PRD-03, 26, 61, 71; indeks inflasi nol di harga gas bakar PRD-80. | paket masing-masing |
| T41 | PRD-03: kuncinya tidak memuat akun laba rugi, jadi kesalahan yang hanya mengenai `BIAYA_DISERAP` tidak tertangkap kunci. Penjaganya hanya `tertutup/periksa_rev11.py`. | PRD-03 |
| T42 | 16 paket jenis kalimat: kunci tidak dihitung ulang, jadi cabang rumus baru tidak teruji kunci. | OPS-27, 28, 29, 30, 31, 34, 35, 36, 41, 46, 63, 67, 69, 73, PRD-03, 60 |

Tentang kemandirian kunci: penyusun OPS-39, 42, 44, 68, 70 melaporkan membaca angka contoh di kebijakan sebelum menghitung. Untuk pos itu kecocokan bukan bukti yang sepenuhnya buta.

## 4. Kerapian dokumen
| No. | Hal | Paket |
|---|---|---|
| T43 | Label akun `BIAYA_DISERAP` menyebut "persediaan dan aset biologis", padahal menu OPS-33 tidak pernah bersaldo. | OPS-33 |
| T44 | `HARGA_GAS_BAKAR` berisi harga yang sudah dibagi indeks, tetapi labelnya "harga gas bakar dalam rupiah". | PRD-80 |
| T45 | Honor pelatih muncul di dua pos memo, jadi keduanya tidak bisa dijumlah. | OPS-51 |
| T46 | Kebijakan tidak menyebut bahwa akun `POTONGAN` memuat potongan kedua engine, dan tidak menyebut akun amortisasi insentif penyewa. Ini sebab beda penyajian lama. | PRD-72 |
| T47 | Kalimat pajak lebih bayar di K-82, K-84, K-95 berbeda dari paket seengine. | PRD-01 |
| T48 | Kalimat bahwa pembagi nol memberi galat (K-15a dan bagian P) kira-kira usang; beberapa rumus sudah dijaga. | OPS-31 |
| T49 | `CATATAN-PAKET.md` butir 1 masih menyebut rumus lama penjualan hilang. | OPS-30 |
| T50 | `hitung_tangan.py` belum menghitung `BIAYA_DISERAP`; `uji_mutasi_tangan.py` PRD-09 belum mengenal dua mutasi baru. | PRD-08, 09, 10 |
| T51 | Potongan lama di `bagian/` PRD-80 dan `cek_operasi.py` PRD-66 tidak diperbarui; keduanya arsip. | PRD-66, 80 |
| T52 | `L3.OPS39.GP_PER_KG` (bagian R-a23) tidak dikerjakan; hanya memo. | OPS-39 |

## 5. Keraguan lama yang selesai di kerja 11
- Biaya konversi pabrik tercatat dua kali di TB: PRD-23, 24, 25, 47, 66 dan paket E2, E3, E4 lain.
- Bahan E5 tanpa akun beban: 15 paket berbahan E5. Bunga konsesi dan overhead E11 yang dikapitalisasi tanpa akun lawan: OPS-75, PRD-72, 77.
- Indeks solar berlaku surut dan harga pekerjaan tambah di OPS-44. Gas bakar diindeks di PRD-80.
- Penjualan hilang dikali jumlah kanal di OPS-30, selisih BBN dihitung dua kali di OPS-34, kebocoran per unit di OPS-36, honor jam lebih dihitung dua kali di OPS-51.
- Porsi kredit di uang muka OPS-68 dan 70. Upah langsung yang hilang bila jam orang nol di OPS-46.
