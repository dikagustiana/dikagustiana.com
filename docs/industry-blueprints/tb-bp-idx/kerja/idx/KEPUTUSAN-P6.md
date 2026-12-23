# KEPUTUSAN MANDOR atas LAPORAN-P6 (Fable)

Berlaku untuk revisi spec, lapis umum, dan engine baru. Nomor merujuk LAPORAN-P6.md.

## Engine per paket (final)
| Paket | Engine | Pemilik pendapatan per kanal |
|---|---|---|
| PRD-57 migas hulu | E3 | E3 |
| OPS-58 jasa pengeboran | E5 | E5 |
| PRD-59 HTI | E4, E3 | E4 menjual kayu ke E3 lewat PORSI_INTERNAL; E3 untuk produk olahan |
| PRD-60 kedirgantaraan | E7 | E7 (produk serial dan suku cadang: varian, bukan engine) |
| PRD-61 perakitan | E2 | E2 |
| OPS-62 limbah | E6, E5 | E5; E6 hanya biaya armada (harga nol) |
| OPS-63 konsultan dan TI | E8, E7 | E8 kanal jam orang; E7 kanal harga tetap |
| OPS-64 holding | E9 | E9 |
| PRD-65 minuman beralkohol | E3 | E3 |
| PRD-66 rokok | E2 | E2 |
| OPS-67 agen perjalanan | E12 | E12 |
| OPS-68 periklanan | E12, E8 | E12 kanal media pihak ketiga; E8 kanal fee kreatif |
| OPS-69 media siaran dan film | E5, E10 | E5 slot iklan dan lisensi; E10 kanal berbayar. Bioskop keluar ke OPS-55 (paket alternatif E621) |
| OPS-70 ritel online | E1, E12 | E1 penjualan langsung; E12 marketplace |
| PRD-71 farmasi | E2 | E2 |
| PRD-72 pengembang | E11, E5 | E11 penjualan unit; E5 sewa berulang |
| OPS-73 platform internet | E12, E10 | E12 komisi; E10 langganan |
| OPS-74 perangkat lunak | E10, E8 | E10 langganan dan lisensi; E8 implementasi |
| OPS-75 konsesi | E5 | E5 (blok konsesi) |
| OPS-76 telekomunikasi | E10, E5 | E10 ritel; E5 grosir dan sewa menara/serat |
| PRD-77 listrik | E3, E5 | E5 pendapatan kapasitas dan energi menurut perjanjian (blok konsesi); E3 biaya pembangkitan (harga nol) |
| OPS-78 gas dan air | E3, E10 | E10 ritel; E3 transmisi, terminal, dan biaya olah; E3 menjual ke E10 lewat PORSI_INTERNAL |
| OPS-79 angkutan berjadwal | E6, E5 | E5; E6 hanya biaya armada |
| PRD-80 kilang, petrokimia, pupuk | E3 | E3; subsidi sebagai kanal "pemerintah" |

Tambahan setelah revisi spec: OPS-76 interkoneksi (menit × tarif) di E10; OPS-73 iklan di E10 (mode pemakaian); OPS-74 implementasi harga tetap dimodelkan jam × tarif di E8; OPS-63 layanan terkelola di kanal E7.

Aturan umum: **satu kanal satu engine pemilik pendapatan**. Engine lain di paket yang sama mengekspor nol untuk kanal itu.

## Antarmuka baru (lapis umum, dikerjakan mandor)
| Kunci | Isi | Ke lapis 1 |
|---|---|---|
| INVESTASI | Saldo penyertaan, investasi keuangan, pinjaman ke anak | TOTAL_ASET |
| PDPT_INVESTASI_USAHA | Pendapatan investasi bila investasi adalah usaha pokok (holding) | di atas laba usaha |
| PDPT_INVESTASI_LAIN | Pendapatan investasi entitas non-holding | di bawah laba usaha |
| NONKAS_INVESTASI | Pendapatan investasi dikurangi kas diterima (dividen, bunga) di operasi | dikurangkan di AK_OPERASI (T1) |
| OCI_INVESTASI | Perubahan nilai wajar NW_OCI | L1.13.OCI |
| ARUS_INVESTASI_NETO | Akuisisi, pinjaman ke anak (−), pelepasan dan pelunasan (+) | AK_INVESTASI |
| PPH_FINAL_BEBAN | Beban PPh final diakui | laba rugi, setelah laba sebelum pajak |
| PPH_FINAL_SETOR | PPh final disetor (atas kas diterima) | saldo pajak final (aset bila lebih setor) |
| KOREKSI_FISKAL | Koreksi fiskal dari engine (penghasilan final, dividen dikecualikan, nilai wajar belum terealisasi, penurunan nilai) | dasar PPH_YTD |
| KAS_DIBATASI | Kas dibatasi terkait operasi (dana titipan) | TOTAL_ASET; mutasi di AK_OPERASI |
| DASAR_PPN_MASUKAN | Dasar PPN masukan dari engine tanpa membentuk utang (capex ber-PPN, pembelian yang utangnya dikelola engine) | L1.13.PPN_MASUKAN (menggantikan CAPEX_LAIN; isi bawaan engine lama = CAPEX_LAIN) |
| BUNGA_DIKAPITALISASI | Bunga pinjaman lapis umum yang dikapitalisasi engine | mengurangi beban keuangan; CEK tidak melebihi bunga |

Baris lapis 1:
- OCI: pengukuran kembali imbalan kerja menjadi mutasi L1.9.LIAB_IMBALAN; OCI lindung nilai berpasangan dengan derivatif; translasi tidak dimodelkan (TB entitas). AKUM_OCI di ekuitas.
- Selisih kurs: revaluasi pinjaman valas dan liabilitas sewa valas (nonkas, ditambah balik); kas valas lewat baris efek kurs atas kas (tidak ditambah balik); piutang dan utang valas lewat saldo modal kerja.
- Derivatif: saldo nilai wajar neto di luar modal kerja; porsi efektif lindung nilai ke OCI; penyelesaian kas di operasi.
- Kas dibatasi lain (cadangan utang, jaminan reklamasi, dana pemulihan, KPR ditahan): baris L1 berarus investasi.
- L1.15.PDPT_BUNGA hanya bunga bank.
- Templat ini TB entitas; eliminasi konsolidasi di luar templat (T33).

## Keputusan engine
- **Cukai (T11):** blok "pungutan per unit" dicetak sama ke E2 dan E3: tarif per produk, pita ditebus, saldo pita, cukai melekat masuk biaya produk lalu HPP, utang cukai berjangka, pajak rokok persen cukai, dua mode pemicu (tebus pita, keluar pabrik). Tidak lewat IF_BELI. PPN hasil tembakau lewat IF_DASAR_PPN engine.
- **Garansi (T26) dan biaya pengembangan (T10):** di engine (E2, E7, E11, E10, E8), beban garansi ke IF_HPP, saldo ke IF_LIAB_OPS_LAIN; pengembangan lewat porsi pool SDM yang dikapitalisasi ke aset engine.
- **Konsesi (T8, T19):** blok di E5 dengan mode ASET_TAKBERWUJUD, ASET_KEUANGAN, CAMPURAN; jurnal sesuai T8; amortisasi lalu lintas berbasis sisa; liabilitas konsesi dengan akresi; CEK saldo nol di akhir masa. Paket yang butuh konsesi harus memuat E5.
- **Pustaka konten (T16):** blok di E5 (kapitalisasi per judul, amortisasi menurut pola tayang, penurunan nilai).
- **E9 (T1, T20), E10 (T21), E11 (T22), E12 (T23):** isi minimum mengikuti LAPORAN-P6 butir terkait.
- **Engine pengelola utang sendiri (E11, E12, blok konsesi):** IF_BELI = NOL, dasar PPN masukan lewat DASAR_PPN_MASUKAN, utang di IF_LIAB_OPS_LAIN. IF_DASAR_PIUTANG hanya tagihan yang belum dibayar.
- **Komisi dikapitalisasi (T21a, T22j):** kanal engine itu memakai KOMISI_PCT nol di L1.8; amortisasi lewat IF_BEBAN_JUAL_ENGINE.

## BELUM yang diterima
- T5 bagian paket lama (OPS-46, OPS-56, OPS-38) yang kena PPh final belum ditambal; tetap memakai PPh badan.
- T25: paket bermata uang fungsional USD dinyatakan sebagai batas templat Rp.
- T36: kompensasi berbasis saham tidak dimodelkan.
- OPS-78 varian air curah BOT dan PRD-77 varian ritel: di luar paket (tulis di `batas`).
