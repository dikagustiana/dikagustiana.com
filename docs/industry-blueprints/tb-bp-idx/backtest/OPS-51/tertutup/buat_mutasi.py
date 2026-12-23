"""Daftar mutasi OPS-51; dijalankan langsung menulis MUTASI.csv. Kolom kelima = bendera peniru di hitung_tangan.hitung()."""
import csv
E = 'L2.E5.'; X = 'L3.OPS51.'
M = [
 ('rombel tambahan tidak masuk kursi terpasang', X+'KURSI_FISIK', '(L3.OPS51.ROMBEL_AKTIF + L3.OPS51.ROMBEL_TAMBAHAN)', 'L3.OPS51.ROMBEL_AKTIF', 'rombel tambahan terlupa'),
 ('siswa lanjut lupa porsi mutasi keluar', X+'SISWA_LANJUT', ' * (L1.0.SATU - L3.OPS51.KELUAR_PCT[c])', '', 'siswa keluar terlupa'),
 ('siswa baru lupa porsi pendaftar layak', X+'SISWA_BARU', ' * L3.OPS51.PORSI_LAYAK[c]', '', 'porsi layak terlupa'),
 ('terjual tidak dibatasi kapasitas', E+'TERJUAL', ' * MIN(L1.0.SATU, JIKA(JUMLAH_c(L2.E5.PERMINTAAN_BP[t,c]), L2.E5.KAP_BULAN[t] / JUMLAH_c(L2.E5.PERMINTAAN_BP[t,c]), L1.0.NOL))', '', 'terjual tidak dibatasi kapasitas'),
 ('tarif kursi tanpa uang pangkal per bulan', X+'TARIF_EFEKTIF', ' + L3.OPS51.UP_BULAN[c]', '', 'tarif tanpa uang pangkal'),
 ('uang pangkal diterima dikurangi potongan', X+'UANG_PANGKAL_TERIMA', 'L3.OPS51.SISWA_BARU[c]', 'L3.OPS51.SISWA_BARU[c] * (L1.0.SATU - L3.OPS51.POTONGAN_PCT[c])', 'uang pangkal diterima dikurangi potongan'),
 ('masa uang pangkal dalam tahun bukan bulan', X+'MASA_PANGKAL', ' * L1.0.BULAN_PER_TAHUN', '', 'masa uang pangkal lupa dikali dua belas'),
 ('dasar tagihan tidak dikurangi pembayaran di muka yang diperhitungkan', E+'IF_DASAR_PIUTANG', ' - L2.E5.DIAKUI_MUKA[c]', '', 'dasar tagihan tidak dikurangi muka'),
 ('volume kegiatan dari permintaan bukan siswa terisi', E+'VOL_LAYANAN', 'L2.E5.TERJUAL[t,c]', 'L2.E5.PERMINTAAN_BP[t,c]', 'volume layanan dari permintaan'),
 ('target stok bahan memakai bulan berjalan', E+'STOK_TARGET', 'BERIKUT(L2.E5.PAKAI_M[m])', 'L2.E5.PAKAI_M[m]', 'target stok memakai bulan berjalan'),
 ('biaya bahan kegiatan dinilai harga beli bukan harga rata-rata', E+'BIAYA_BAHAN_Q', 'L2.E5.HARGA_RATA[m]', 'L2.E5.HARGA_BAHAN[m]', 'biaya bahan layanan dinilai harga beli'),
 ('energi langsung kegiatan tanpa indeks inflasi', E+'ENERGI_Q', ' * L1.1.IDX_INFL', '', 'energi tanpa indeks'),
 ('honor jam lebih lupa dibagi kursi per rombel', X+'HONOR_PER_KURSI', 'L3.OPS51.JAM_LEBIH * L3.OPS51.HONOR_JAM / L3.OPS51.KURSI_PER_ROMBEL', 'L3.OPS51.JAM_LEBIH * L3.OPS51.HONOR_JAM', 'honor lupa dibagi kursi'),
 ('honor borongan tanpa indeks upah', E+'UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah borongan tanpa indeks'),
 ('honor pelatih terlupa', E+'UPAH_VARIABEL', ' + JUMLAH_q(L2.E5.VOL_LAYANAN_Q[q] * L2.E5.TARIF_BORONG_Q[q])', '', 'honor pelatih terlupa'),
 ('upah langsung dibagi menurut jam alat', E+'UPAH_T', 'L2.E5.JAM_ORANG_T[t] / JUMLAH_t(L2.E5.JAM_ORANG_T[t])', 'L2.E5.JAM_MESIN_T[t] / JUMLAH_t(L2.E5.JAM_MESIN_T[t])', 'upah langsung dibagi menurut jam alat'),
 ('tarif air memakai jam alat bukan unit terjual', E+'POOL_AIR_GERAK', 'L2.E5.VOL_OUTPUT_T[t]', 'L2.E5.JAM_MESIN_T[t]', 'tarif air memakai jam alat'),
 ('tarif listrik tanpa indeks inflasi', E+'POOL_LISTRIK_GERAK', ' * L1.1.IDX_INFL', '', 'tarif listrik tanpa indeks'),
 ('bagian mengikuti kegiatan listrik ikut nilai pool', E+'POOL_NILAI', 'L2.E5.POOL_LISTRIK_POKOK', 'L2.E5.POOL_LISTRIK', 'bagian bertarif listrik ikut nilai pool'),
 ('bagian listrik mengikuti kegiatan dibagi menurut unit terjual', E+'OVH_GERAK', 'L2.E5.POOL_LISTRIK_GERAK * L2.E5.JAM_MESIN_T[t] / JUMLAH_t(L2.E5.JAM_MESIN_T[t])', 'L2.E5.POOL_LISTRIK_GERAK * L2.E5.VOL_OUTPUT_T[t] / JUMLAH_t(L2.E5.VOL_OUTPUT_T[t])', 'bagian listrik bertarif dibagi menurut terjual'),
 ('bagian mengikuti kegiatan tidak masuk overhead per tipe', E+'OVH_T', ' + L2.E5.OVH_GERAK[t]', '', 'bagian bertarif tidak masuk overhead per tipe'),
 ('faktor serap tanpa okupansi normal', E+'FAKTOR_SERAP', 'L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL', 'L2.E5.OKUPANSI_TOTAL', 'faktor serap tanpa okupansi normal'),
 ('beban kapasitas menganggur tidak masuk beban pokok', E+'IF_HPP', ' + L2.E5.IDLE', '', 'beban menganggur tidak masuk beban pokok'),
 ('honor jam lebih dijumlah lagi di memo beban guru', X+'F_GURU', 'L2.E5.UPAH_T[t=kursi kelas]', 'L2.E5.UPAH_T[t=kursi kelas] + JUMLAH_c(L2.E5.TERJUAL[t=kursi kelas,c]) * L3.OPS51.HONOR_PER_KURSI', 'honor jam lebih dijumlah lagi di memo guru'),
 ('beban bahan kegiatan tidak diakui', E+'BIAYA_BAHAN_Q', 'L2.E5.PAKAI_LAYANAN[q,m]', 'L1.0.NOL', 'beban bahan kegiatan tidak diakui'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-51/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(m[:4] for m in M)
    print(len(M), 'mutasi')
