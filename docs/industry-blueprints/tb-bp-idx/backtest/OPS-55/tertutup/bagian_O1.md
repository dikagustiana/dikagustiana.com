## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya slot venue × loket) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS55.HARGA_EFEKTIF | Harga tiket efektif per kanal (K-10) = harga dasar × (1 + premi musim); **sebelum** diskon paket, kompensasi, dan komisi; **tidak** termasuk pajak hiburan; bukan harga venue. |
| L3.OPS55.KLAIM_HENTI | Persen kompensasi per kanal (K-12 langkah 2) = porsi tiket dikompensasi × porsi jam henti; pecahan, **bukan** rupiah. |
| L2.E5.KAP_BULAN | Kapasitas per tipe sebulan dalam pengunjung atau slot (K-20 langkah 4), **sudah** dikurangi hari tutup; tidak dibatasi permintaan dan tidak dibatasi kemampuan wahana. |
| L2.E5.TERJUAL | Pengunjung atau slot terjual per tipe × kanal (K-21), sesudah pembatasan kapasitas pro rata; **termasuk** tiket yang kemudian hangus; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per tipe × kanal (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe (K-21); **bukan** rata-rata okupansi per tipe dan **bukan** okupansi kuota pengunjung saja. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tiket dan venue per tipe × kanal (K-10), **sesudah** premi musim, **sebelum** potongan dan kompensasi; **tidak** termasuk belanja pengunjung, pungutan, dan tiket hangus. |
| L2.E5.DISKON | Potongan per tipe × kanal (K-11) = pendapatan kotor tiket × persen diskon; nol untuk venue; **tidak** termasuk kompensasi; angka positif (pengurang pendapatan). |
| L2.E5.KLAIM | Kompensasi jam henti per tipe × kanal (K-12) = (kotor − potongan) tiket × persen kompensasi; nol untuk venue; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × kanal (K-14) = kotor − potongan − kompensasi; **tidak** termasuk belanja pengunjung dan **tidak** dikurangi komisi. |
| L2.E5.PDPT_LAYANAN | Pendapatan belanja per lini × kanal (K-15) = transaksi × nilai per transaksi; **tanpa** potongan, kompensasi, pungutan, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kanal (K-16) = pendapatan neto kapasitas kedua tipe + pendapatan ketiga lini belanja; **tidak** dikurangi komisi dan uang muka; **tidak** termasuk pungutan dan tiket hangus. |
| L3.OPS55.MUKA_TERIMA | Uang muka **diterima** bulan itu per kanal (K-18) = porsi × pendapatan kotor tiket **dan** venue; **tidak** termasuk belanja pengunjung dan tiket hangus; **tidak** dikurangi potongan dan kompensasi. |
| L2.E5.DIAKUI_MUKA | Uang muka yang **diperhitungkan** bulan itu per kanal (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** uang muka per kanal (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak. |
| L3.OPS55.TIKET_HANGUS | Tiket hangus per kanal (K-19) = porsi tidak dipakai × pendapatan kotor **tiket**; **tidak** termasuk venue; masuk pendapatan lain-lain, **bukan** pendapatan bersih. |
| L2.E5.PUNGUT | Pajak hiburan yang ditagih bulan itu per kanal (K-19b) = 10% × (kotor − potongan) tiket dan venue; **tidak** dikurangi kompensasi; **tidak** termasuk pungutan atas belanja (tidak ada). |
| L2.E5.SALDO_PUNGUT | **Saldo** utang pungutan per kanal (K-19b) = lalu + ditagih − disetor; setoran = saldo bulan lalu, jadi saldonya sama dengan pungutan bulan itu. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kanal (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk belanja pengunjung dan pungutan; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual tipe × jam staf per satuan; **termasuk** slot venue walaupun upahnya bulanan; **bukan** jam kerja tersedia. |
| L2.E5.JAM_MESIN_T | Jam alat per tipe (K-23a) = terjual tipe × jam alat per satuan; **bukan** jam operasi wahana. |
| L2.E5.UPAH_VARIABEL | Upah harian (K-52) = jam orang **kuota pengunjung saja** × tarif jam × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan jam orang slot venue; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik dan air langsung per tipe (K-28), sesudah indeks inflasi; **termasuk** slot venue; **tidak** termasuk pool 4 dan 5. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar dan energi langsung. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah pengunjung dan slot terjual × indeks inflasi; **tidak** termasuk bagian dasar dan energi langsung. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar (perawatan preventif). |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua tipe. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = bahan kimia + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur, komisi, dan beban pokok belanja. |
| L2.E5.HPP_Q | Beban pokok per lini belanja (K-34): **hanya** bahan makanan minuman dan stok merchandise yang dipakai; nol untuk wahana berbayar; **tidak** ada upah, energi, dan overhead. |
| L3.OPS55.TIKET_NETO | Harga tiket neto setelah komisi = (pendapatan neto **tiket** ketiga kanal, K-14, − **seluruh** komisi K-41, termasuk komisi atas venue dan belanja) ÷ pengunjung terjual ketiga kanal; pos memo. |
| L3.OPS55.BIAYA_TETAP_HARI | Biaya tetap per hari buka = jumlah bagian tetap sepuluh pool (K-30, **sebelum** faktor serap) ÷ hari jual kuota pengunjung (K-20); **tidak** termasuk upah langsung bulanan, beban penjualan, dan beban umum; pos memo. |
| L3.OPS55.MARGIN_PENGUNJUNG | Margin kontribusi per pengunjung = (pendapatan neto ketiga kanal, K-16, **termasuk** venue dan belanja, − bagian variabel beban pokok) ÷ pengunjung terjual. Bagian variabel beban pokok = pemakaian Rp ketiga bahan (K-27) + upah harian (K-52) + energi langsung kedua tipe (K-28) + bagian variabel pool (K-30) + bagian mengikuti kegiatan ketiga pool (K-29a). **Tidak** dikurangi komisi, upah bulanan LANGSUNG, dan promosi; pos memo. |
| L3.OPS55.PENGUNJUNG_IMPAS | Pengunjung impas per hari = biaya tetap per hari buka ÷ margin kontribusi per pengunjung (kedua pos di atas); pos memo. |
