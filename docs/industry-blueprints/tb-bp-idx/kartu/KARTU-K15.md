# KARTU K15: engine E11 pengembang properti + paket PRD-72
Baca `ATURAN-F5.md` dulu.
Tulis `bangun_K15.py` → `registry-L2-E11.csv`, `registry-L3-PRD-72.csv` (PRD-72 = E11 + E5; E5 sudah ada), `akun-tambahan-K15.csv`, `PETA-PRD-72.csv`.
Isi E11: RANCANG §2 E11, dikoreksi LAPORAN-P6 T2, T3, T5, T22 dan KEPUTUSAN-P6. Wajib:
- Dimensi proyek/tahap dan tipe unit; bank tanah → tanah dalam pengembangan → aset real estat (persediaan) dalam unit (m², unit) dan Rp; biaya tanah tanpa PPN dengan BPHTB; konstruksi lewat utang kontraktor dengan retensi dan uang muka kontraktor (dikelola engine; IF_BELI = NOL; DASAR_PPN_MASUKAN).
- Penjualan: pesan, PPJB, uang muka dan cicilan (liabilitas kontrak di IF_LIAB_OPS_LAIN), KPR cair, dana KPR ditahan bank (kas dibatasi lain: kandidat isi L1.12.KAS_DIBATASI_LAIN lewat catatan, bukan masuk_ke), serah terima. Bawaan titik waktu; mode sepanjang waktu per proyek dengan aset kontrak.
- IF_DASAR_PIUTANG hanya tagihan belum dibayar (bukan pendapatan dari liabilitas kontrak). IF_DASAR_PPN atas kas diterima. Catatan: L1.14.UM_PELANGGAN harus kosong untuk paket E11.
- PPh final: PPH_FINAL_SETOR atas kas diterima, PPH_FINAL_BEBAN saat pendapatan diakui; KOREKSI_FISKAL mengeluarkan penghasilan final beserta bebannya.
- Bunga dikapitalisasi (T3): BUNGA_DIKAPITALISASI selama pengembangan aktif untuk unit belum terjual; tidak untuk mode sepanjang waktu atas unit terjual.
- HPP menurut nilai jual relatif per m²; komponen pendanaan signifikan atas uang muka > satu tahun; uang hangus dan refund; unit jadi belum terjual dan uji NRV; garansi (beban ke IF_HPP, saldo IF_LIAB_OPS_LAIN); komisi dikapitalisasi lewat IF_BEBAN_JUAL_ENGINE.
- CEK pembanding nyata: unit serah terima model lawan register berita acara; biaya terkapitalisasi lawan kartu biaya proyek; uang muka lawan rekening koran; KPR cair lawan rekening koran.
- PRD-72: E11 pemilik kanal penjualan unit; E5 pemilik kanal sewa berulang.
