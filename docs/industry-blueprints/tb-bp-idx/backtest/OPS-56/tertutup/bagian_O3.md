### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per m²-bulan (tersedia dan disewa) per zona; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan staf dan jam orang tersedia; cek kapasitas, jam orang, sewa di muka, uang jaminan, mutasi bahan, dan alokasi. Margin per zona tidak memuat pendapatan pendukung.

**Memo lapis khusus:** retensi (luas diperpanjang ÷ luas habis sewa); reversi sewa (tarif baru ÷ tarif lama − 1; pasangan zona × kategori yang tidak ada menghasilkan −100% dan tidak bermakna); sewa efektif dibanding tarif acuan (bukan cek yang harus nol); okupansi atrium; biaya operasi, NOI, dan pendapatan pendukung (parkir + area promosi) per m² luas tersedia; pendapatan per m² disewa; rasio pemulihan biaya ((service charge + pemulihan utilitas) ÷ biaya operasi gedung); tingkat kapitalisasi tersirat (NOI bulanan × 12 ÷ saldo properti investasi); penyusutan operasi (pool 3); dan penjumlah ulang pendapatan sewa, service charge, pemulihan utilitas, bagi hasil omzet, parkir dan area promosi, beban gedung, uang jaminan, sewa di muka, dan piutang bruto. Penjumlah ulang yang berlabel insentif sewa ditangguhkan memuat saldo properti investasi **dan** saldo insentif. Penjumlah ulang pendapatan sewa tidak dikurangi amortisasi insentif.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: luas menurut daftar unit, okupansi akhir bulan, batas minimum sewa zona, kWh menurut meter unit dan menurut tagihan pemasok, dan luas penyewa menunggak.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS56.NLA_DAFTAR, L3.OPS56.OKUPANSI_AKHIR, L3.OPS56.BATAS_ZONA, L3.OPS56.KWH_METER, L3.OPS56.KWH_PEMASOK_LISTRIK, L3.OPS56.M2_MENUNGGAK, dan pembanding beban pokok di K-36.

---

