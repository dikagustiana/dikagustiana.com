## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol. Pos "per hari rig" semuanya dibagi dengan jumlah hari rig terjual kedua kelas dan ketiga kode tagih (139, 83, 151), bukan hari operasi saja.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS58.POTONGAN_HENTI_PCT | Porsi jam henti kontraktor kelas rig itu, ditulis **sama untuk ketiga kode tagih** (juga siaga dan pindah); pecahan, **bukan** rupiah. Yang dipakai menghitung potongan hanya sel kode operasi (K-11). |
| L3.OPS58.TARIF_LAYANAN_NETO | Tarif layanan per lini × kode tagih = tarif kontrak × (1 − porsi ditolak) (K-15); **sebelum** skenario harga; tanpa PPN; nol bila tarif kontraknya kosong. |
| L2.E5.KAP_BULAN | Kapasitas per kelas rig dalam hari rig (K-20), **sudah** dikurangi rig dalam perawatan besar dan hari henti inspeksi; tidak dibatasi permintaan; **tidak** dikurangi jam henti kontraktor. |
| L2.E5.TERJUAL | Hari rig terjual per kelas × kode tagih (K-21), sesudah pembatasan kapasitas pro rata; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per kelas × kode tagih (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua kelas ÷ jumlah kapasitas kedua kelas (K-21); **termasuk** hari siaga dan pindah; **bukan** rata-rata utilisasi per kelas. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tarif harian per kelas × kode tagih (K-10); **termasuk** hari pindah penuh; **tidak** termasuk layanan; **sebelum** potongan dan sengketa. |
| L2.E5.DISKON | Potongan henti per kelas × kode tagih (K-11) = pendapatan kotor kode operasi × porsi jam henti; nol untuk siaga dan pindah; angka positif (pengurang pendapatan). |
| L2.E5.KLAIM | Tagihan disengketakan per kelas × kode tagih (K-12) = (kotor − potongan) × porsi disengketakan; **tidak** termasuk layanan yang ditolak operator; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per kelas × kode tagih (K-14) = kotor − potongan − disengketakan; **tidak** termasuk layanan. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × kode tagih (K-23), dari hari rig **terjual**; **termasuk** sel yang tidak punya tarif. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × kode tagih (K-15), **sudah** dikurangi layanan ditolak; **tidak** ada potongan henti, sengketa, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kode tagih (K-16) = pendapatan neto kapasitas kedua kelas + pendapatan ketiga lini layanan; **tidak** disesuaikan dengan mobilisasi di muka. |
| L3.OPS58.MOBILISASI_DITERIMA | Mobilisasi **diterima** di muka bulan itu per kode tagih (K-18) = porsi × pendapatan kotor kedua kelas; nol kecuali kode pindah; **bukan** tambahan pendapatan; **tidak** termasuk lini mobilisasi diamortisasi. |
| L2.E5.DIAKUI_MUKA | Mobilisasi di muka yang **diperhitungkan** bulan itu per kode tagih (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** mobilisasi di muka per kode tagih (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kode tagih (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan; tanpa PPN; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per kelas rig (K-23a) = terjual ketiga kode tagih × jam crew per hari rig; **bukan** jam kerja tersedia dan **bukan** dasar pembayaran upah. |
| L2.E5.JAM_MESIN_T | Jam alat per kelas rig (K-23a) = terjual ketiga kode tagih × jam operasi rig per hari rig; **tidak** dikurangi jam henti. |
| L2.E5.UPAH_T | Upah langsung per kelas rig (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang kelas; **termasuk** gaji, lembur, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah; jasa sub-kontrak **termasuk** volume kode siaga dan pindah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu dalam rupiah; tanpa PPN; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) dalam rupiah, juga untuk mata bor; **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian; nol untuk jasa sub-kontrak. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua kelas × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah hari rig terjual × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua kelas × indeks inflasi; **tidak** termasuk perawatan rutin dasar dan suku cadang. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi total ÷ utilisasi normal, paling besar 1; satu angka untuk kedua kelas. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = **seluruh** pool 7 dan pool 8 + bagian tetap delapan pool lain yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan upah langsung. |
| L2.E5.OVH_T | Overhead per kelas rig (K-32) = alokasi (variabel + tetap terserap) delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya mobilisasi (pool 7), akomodasi crew (pool 8), beban kapasitas menganggur, dan upah langsung. |
| L2.E5.HPP_T | Beban pokok per kelas rig (K-34) = empat bahan + upah langsung + overhead; **tidak** termasuk jasa sub-kontrak dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** jasa sub-kontrak yang dipakai; nol untuk dua lini lain; **tidak** ada upah dan overhead. |
| L3.OPS58.F_KLAIM_DITOLAK | Nilai layanan yang ditolak operator = jumlah atas lini dan kode tagih dari volume layanan × tarif **kontrak** × porsi ditolak; **tanpa** faktor skenario harga; sudah tercermin di pendapatan layanan, jadi **tidak** dikurangkan lagi; pos memo. |
| L3.OPS58.KETERSEDIAAN_TEKNIS | Per kelas rig = 1 − hari henti inspeksi ÷ hari kalender; **tidak** memperhitungkan rig dalam perawatan besar dan jam henti kontraktor; pos memo. |
| L3.OPS58.BACKLOG | Jumlah atas kelas rig dari hari kontrak tersisa × tarif **operasi** kelas itu; **tidak** dikurangi hari terjual bulan itu; pos memo. |
| L3.OPS58.LABA_KOTOR_PER_HARI | (Pendapatan bersih − beban pokok penjualan laporan, K-37, **termasuk** beban kapasitas menganggur) ÷ hari rig terjual; pos memo. |
| L3.OPS58.CREW_PER_HARI_RIG | Upah langsung kedua kelas (K-33) ÷ hari rig terjual; upah harian yang ditambahkan di atasnya nol; **tidak** termasuk SDM tidak langsung dan staf operasi; pos memo. |
| L3.OPS58.PERAWATAN_PER_HARI_RIG | (Pool 6, bagian dasar **dan** bagian mengikuti kegiatan, **sebelum** faktor serap, + nilai suku cadang yang dipakai kedua kelas) ÷ hari rig terjual; **tidak** termasuk perawatan besar yang dikapitalisasi; pos memo. |
| L3.OPS58.BAHAN_PER_HARI_RIG | Nilai BBM, lumpur, dan mata bor yang dipakai (K-27) ÷ hari rig terjual; **tidak** termasuk suku cadang dan jasa sub-kontrak; pos memo. |
| L3.OPS58.POTONGAN_PCT_PDPT | (Potongan henti + tagihan disengketakan, semua sel) ÷ pendapatan kotor tarif harian; pembagi dan pembilang **tidak** memuat layanan; pos memo. |
