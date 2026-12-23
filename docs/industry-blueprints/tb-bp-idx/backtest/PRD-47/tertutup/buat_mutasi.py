"""Menulis tertutup/MUTASI.csv PRD-47 (format PRD-01: nama,id,lama,baru). Kolom keempat bukti_mutasi.py: bendera hitung_tangan."""
import csv
D = '/home/claude/backtest/PRD-47/'
M = [
 ('faktor serap plant tanpa batas atas 1', 'L2.E2.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E2.UTIL_PENENTU / L2.E2.KAP_NORMAL)', 'L2.E2.UTIL_PENENTU / L2.E2.KAP_NORMAL', 'serap tanpa batas'),
 ('shift tambahan plant tanpa pembulatan ke atas', 'L2.E2.SHIFT_AKTIF', 'BULAT_ATAS(L2.E2.KURANG_JAM[s] / L2.E2.JAM_PER_SHIFT[s])', '(L2.E2.KURANG_JAM[s] / L2.E2.JAM_PER_SHIFT[s])', 'shift tanpa bulat'),
 ('biaya shift plant tanpa indeks upah', 'L2.E2.BIAYA_SHIFT', ' * L1.1.IDX_UPAH', '', 'shift tanpa indeks'),
 ('biaya shift plant dibagi menurut jam orang', 'L2.E2.SHIFT_PRODUK', 'L2.E2.JAM_MESIN_UNIT[p,s] / L2.E2.JAM_MESIN[s]', 'L2.E2.JAM_ORANG_UNIT[p,s] / L2.E2.JAM_ORANG[s]', 'shift menurut jam orang'),
 ('sisa upah plant tanpa mengurangi biaya shift', 'L2.E2.UPAH_PRODUK', '- L2.E2.IF_UPAH_VARIABEL)', '- L2.E2.UPAH_VARIABEL)', 'sisa upah plant tanpa shift'),
 ('biaya shift plant tidak dikirim ke lapis umum', 'L2.E2.IF_UPAH_VARIABEL', ' + JUMLAH_s(L2.E2.BIAYA_SHIFT[s])', '', 'shift tidak ke lapis umum'),
 ('beton siap pakai dihitung masuk pencetakan dan curing', 'L2.E2.INPUT_STASIUN', 'JIKA(L2.E2.LEWAT[p,s], L2.E2.INPUT_RANTAI[p,s], L1.0.NOL)', 'L2.E2.INPUT_RANTAI[p,s]', 'rute diabaikan'),
 ('energi plant dari unit masuk stasiun', 'L2.E2.ENERGI', 'L2.E2.OUTPUT_STASIUN[p,s] * L2.E2.ENERGI_UNIT', 'L2.E2.INPUT_STASIUN[p,s] * L2.E2.ENERGI_UNIT', 'energi dari unit masuk'),
 ('bagian mengikuti kegiatan plant tidak masuk overhead produk', 'L2.E2.OVH_PRODUK', ' + L2.E2.OVH_GERAK[p]', '', 'gerak tidak ke produk'),
 ('barang dalam proses plant dibagi hari kerja', 'L2.E2.SALDO_WIP', '/ L1.1.HARI_KAL', '/ L1.1.HARI_KERJA', 'wip hari kerja'),
 ('upah langsung plant tanpa porsi biaya bersama', 'L2.E2.UPAH_PRODUK', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E2.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah plant tanpa porsi'),
 ('harga acuan RAP elemen struktur memakai biaya pelat', 'L3.PRD47.TRANSFER_STRUKTUR', 'L2.E2.HPP_UNIT[p=precast struktur]', 'L2.E2.HPP_UNIT[p=precast pelat dan dinding]', 'rap struktur harga pelat'),
 ('pasokan internal tidak dieliminasi dari beban pokok', 'L1.15.HPP', ' - L2.IF.PDPT_INTERNAL', '', 'internal tidak dieliminasi dari beban pokok'),
 ('utang usaha tanpa pengurangan pasokan internal', 'L1.14.UTANG_BAHAN', ' - L2.IF.PDPT_INTERNAL', '', 'utang bahan tanpa eliminasi'),
 ('kanal pasokan tetap menjadi dasar piutang dan PPN', 'L2.E2.IF_DASAR_PIUTANG', ' * (L1.0.SATU - L2.E2.PORSI_INTERNAL[c])', '', 'internal tetap dasar piutang'),
 ('upah langsung kontrak tanpa porsi biaya bersama', 'L2.E7.UPAH_PROYEK', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah kontrak tanpa porsi'),
 ('upah langsung kontrak dibagi menurut jam sumber daya', 'L2.E7.UPAH_PROYEK', 'L2.E7.JAM_ORANG_R[r] / L2.E7.JAM_ORANG_TOTAL)', 'L2.E7.JAM_MESIN_R[r] / JUMLAH_r(L2.E7.JAM_MESIN_R[r]))', 'upah pasang menurut jam sumber daya'),
 ('jam orang kontrak tidak dikurangi porsi subkon', 'L2.E7.JAM_ORANG', ' * (L1.0.SATU - L2.E7.PORSI_SUBKON[r,i])', '', 'jam orang tanpa subkon'),
 ('faktor serap kontrak tanpa batas atas 1', 'L2.E7.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E7.UTIL_PENENTU / L2.E7.KAP_NORMAL)', 'L2.E7.UTIL_PENENTU / L2.E7.KAP_NORMAL', 'serap kontrak tanpa batas'),
 ('retensi ditagih tanpa retensi ditahan bulan itu', 'L2.E7.RETENSI_CAIR', 'AWAL(L2.E7.RETENSI_SALDO[r]) + L2.E7.RETENSI_DITAHAN[r]', 'AWAL(L2.E7.RETENSI_SALDO[r])', 'retensi cair tanpa bulan itu'),
 ('dasar PPN kontrak tanpa uang muka diterima', 'L2.E7.IF_DASAR_PPN', 'L2.E7.UM_DITERIMA[r: L2.E7.PEMILIK=c] + ', '', 'dasar ppn tanpa uang muka'),
 ('sisa overhead lapangan tidak dikurangi progres', 'L2.E7.SISA_OVH', 'L2.E7.RAP_OVH[r] * (L1.0.SATU - L2.E7.PROGRES_KUM[r])', 'L2.E7.RAP_OVH[r]', 'sisa ovh tanpa progres'),
 ('nilai kontrak dari anggaran tidak terkunci', 'L2.E7.NILAI_KONTRAK_AWAL', 'JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r]))', 'L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r])', 'nilai kontrak tidak terkunci'),
 ('semua kontrak dianggap berlaku sejak awal horizon', 'L2.E7.KONTRAK_BERLAKU', 'JIKA(AWAL(L2.E7.BUKU_PESANAN[r]), L1.0.SATU, L1.0.NOL)', 'L1.0.SATU', 'terkunci sejak awal horizon'),
 ('bagian mengikuti kegiatan kontrak tidak masuk overhead kontrak', 'L2.E7.OVH_PROYEK', ' + L2.E7.OVH_GERAK[r]', '', 'gerak kontrak tidak ke kontrak'),
 ('energi plant tidak masuk biaya konversi', 'L2.E2.BIAYA_KONVERSI', ' + L2.E2.ENERGI[p]', '', 'konversi tanpa energi'),
 ('tenaga langsung kontrak menganggur walau ada jam orang', 'L2.E7.SDM_TANPA_JAM', 'SAMA(L2.E7.JAM_ORANG_TOTAL, L1.0.NOL)', 'L1.0.SATU', 'tenaga langsung selalu menganggur'),
]
w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'))
w.writerow(['nama', 'id', 'lama', 'baru'])
for m in M: w.writerow(m[:4])
BENDERA = {m[0]: m[4] for m in M}
if __name__ == '__main__': print(len(M), 'mutasi')
