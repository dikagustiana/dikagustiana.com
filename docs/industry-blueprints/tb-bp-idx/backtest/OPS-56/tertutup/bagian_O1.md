## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel zona × kategori yang tidak punya isian (ritel × kantor, kantor × anchor, kantor × lini) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS56.SEWA_EFEKTIF | Sewa efektif garis lurus per m² per bulan, per zona × kategori (K-10a) = tarif berlaku × (masa sewa − bulan bebas) ÷ masa sewa; **sebelum** potongan sewa; **bukan** tarif tagih. |
| L3.OPS56.TARIF_TAGIH | Tarif ditagih per m² per bulan (K-10b) = tarif berlaku × (1 − porsi luas dalam masa bebas sewa bulan itu); **tidak** diratakan dan **sebelum** potongan sewa. |
| L3.OPS56.TOR_TARIF | Tarif sewa bagi hasil omzet per kategori (K-15) = omzet × persen − sewa efektif zona ritel, minimal nol; hanya **kelebihan** di atas sewa pokok; belum dikali porsi luas bagi hasil. |
| L3.OPS56.M2_PERMINTAAN | Luas disewa menurut rencana per zona × kategori (K-21a) = diminta − tertunda − kosong; **sebelum** pembatasan kapasitas. |
| L2.E5.KAP_BULAN | Kapasitas per zona dalam m²-bulan (K-20) = luas sewa bersih − luas tidak dapat disewakan; **tidak** dikali jumlah hari. |
| L2.E5.TERJUAL | m²-bulan disewa per zona × kategori (K-21), sesudah pembatasan pro rata; **termasuk** luas dalam masa bebas sewa; **tidak** termasuk yang ditolak. |
| L2.E5.DITOLAK | Luas ditolak per zona × kategori (K-21) = permintaan − disewa; **tidak** termasuk luas tertunda dan kosong. |
| L2.E5.OKUPANSI_TOTAL | Jumlah disewa kedua zona ÷ jumlah kapasitas kedua zona (K-21); **bukan** rata-rata okupansi per zona. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor sewa garis lurus per zona × kategori (K-10); **sebelum** potongan; **tidak** termasuk pendapatan pendukung; **bukan** nilai tagihan. |
| L2.E5.DISKON | Potongan sewa per zona × kategori (K-11); angka positif (pengurang pendapatan); **tidak** termasuk bulan bebas sewa dan amortisasi insentif. |
| L2.E5.PDPT_NETO | Pendapatan neto sewa per zona × kategori (K-14) = kotor − potongan; **tidak** termasuk pendapatan pendukung dan **tidak** dikurangi amortisasi insentif. |
| L2.E5.VOL_LAYANAN | Volume pendapatan pendukung per lini × kategori (K-23) dalam satuan lininya (m²-bulan, kWh, kendaraan, hari); dihitung dari luas **disewa**. |
| L2.E5.PDPT_LAYANAN | Pendapatan pendukung per lini × kategori (K-15) = volume × tarif; **tanpa** potongan, indeks, dan PPN. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kategori (K-16) = sewa neto kedua zona + kelima lini pendukung − **amortisasi insentif**; **termasuk** selisih sewa garis lurus; **tidak** dikurangi komisi agen dan sewa di muka. |
| L2.E5.SELISIH_SEWA | Selisih sewa bulan itu per kategori (K-10b) = luas disewa × (sewa efektif − tarif tagih); bertanda, boleh negatif; **tidak** dikurangi potongan; sudah termasuk di pendapatan. |
| L2.E5.SALDO_SEWA_GL | **Saldo** aset sewa garis lurus per kategori (K-10b) = lalu + selisih bulan itu; **termasuk** saldo pembuka; **bukan** aset kontrak (K-19a). |
| L2.E5.INSENTIF_AMORT | Amortisasi kontribusi fit-out bulan itu per kategori (K-16a), mulai bulan pembayaran; mengurangi pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_INSENTIF | **Saldo** insentif sewa ditangguhkan per kategori (K-16a) = lalu + dibayar − amortisasi; **termasuk** saldo pembuka yang tidak bergerak. |
| L3.OPS56.MUKA_SEWA | Sewa **diterima** di muka bulan itu per kategori (K-18) = porsi × pendapatan **kotor** sewa garis lurus; **tidak** termasuk pendapatan pendukung; **tidak** dikurangi potongan; tanpa PPN. |
| L2.E5.DIAKUI_MUKA | Sewa di muka yang **diperhitungkan** bulan itu per kategori (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** sewa diterima di muka per kategori (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk uang jaminan. |
| L3.OPS56.DEPOSIT_MASUK | Uang jaminan **diterima** bulan itu per kategori (K-19 langkah 1); dasarnya **termasuk** luas perpanjangan. |
| L3.OPS56.DEPOSIT_KELUAR | Uang jaminan atas unit yang diserahkan kembali (K-19 langkah 2), **sebelum** dipecah menjadi dikembalikan dan dipotong; **tidak** termasuk unit yang diperpanjang. |
| L2.E5.SALDO_DEPOSIT | **Saldo** uang jaminan per kategori (K-19) = lalu + diterima − dikembalikan − dipotong; **tidak** termasuk sewa di muka. |
| L2.E5.SALDO_PROPERTI | **Saldo** properti investasi pada harga perolehan (K-16b) = lalu + perolehan; **tidak** disusutkan; **tidak** termasuk aset tetap di register. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kategori (K-19a) = pendapatan neto **sewa** × hari belum bernota ÷ hari kalender; **tidak** termasuk pendapatan pendukung dan PPN; tidak menumpuk dari bulan lalu. |
| L3.OPS56.KOMISI_AGEN | Komisi agen sewa per kategori (K-13) = persen × masa sewa × luas baru dan perpanjangan × sewa efektif; nilai **seluruh masa sewa**, dibebankan sekaligus; **bukan** komisi lapis umum. |
| L2.E5.UPAH_VARIABEL | Upah harian dan upah juru parkir (K-52) = (jam orang **zona ritel saja** × tarif jam + jumlah kendaraan × 250) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan jam orang zona kantor; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per zona (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang zona; **termasuk** gaji, upah harian, juru parkir, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian bahan perawatan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik dan air **penyewa** per zona (K-28), sesudah indeks inflasi; **tidak** termasuk listrik dan air area bersama (pool 4 dan 5). |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah m²-bulan disewa kedua zona × indeks inflasi; **tidak** termasuk bagian dasar dan air penyewa. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua zona. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per zona (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per zona (K-34) = bahan perawatan + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur dan komisi agen. |
| L3.OPS56.BIAYA_OPS_GEDUNG | Biaya operasi gedung = pool 4 sampai 8 penuh (bagian dasar **dan** bagian mengikuti kegiatan, sebelum faktor serap) + energi langsung kedua zona + pemakaian Rp bahan perawatan; **tidak** termasuk pool 9 (mutu), pool 10 (asuransi), semua SDM, upah juru parkir, dan penyusutan; pos memo. |
| L3.OPS56.NOI_BULAN | NOI bulanan = pendapatan neto ketiga kategori (K-16) − biaya operasi gedung (pos di atas); jadi **belum** dikurangi SDM, asuransi, mutu, komisi agen, dan penyusutan; pos memo. |

