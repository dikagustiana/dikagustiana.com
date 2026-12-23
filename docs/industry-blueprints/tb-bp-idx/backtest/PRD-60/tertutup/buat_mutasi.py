"""Menulis tertutup/MUTASI.csv PRD-60. Tiap baris: nama, id, potongan rumus lama, pengganti, dan bendera hitung_tangan yang
meniru mutasi itu (dipakai bukti_mutasi.py). Hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
D = '/home/claude/backtest/PRD-60/'
M = [
    ('denda memakai yang lebih besar antara batas dan denda harian', 'L3.PRD60.DENDA_ESTIMASI',
     'MIN(L3.PRD60.BATAS_DENDA[r], L3.PRD60.HARI_TERLAMBAT[r] * L3.PRD60.TARIF_DENDA_HARI[r])',
     'MAKS(L3.PRD60.BATAS_DENDA[r], L3.PRD60.HARI_TERLAMBAT[r] * L3.PRD60.TARIF_DENDA_HARI[r])', 'denda maks'),
    ('denda tidak mengurangi harga kontrak', 'L3.PRD60.HARGA_KONTRAK_NETO', ' - L3.PRD60.DENDA_ESTIMASI[r]', '', 'denda tidak mengurangi harga'),
    ('termin dihitung dari harga nominal sebelum denda', 'L2.E7.TERMIN_BRUTO', 'L2.E7.NILAI_EFEKTIF[r] * L2.E7.TERMIN_PCT[r]',
     'L3.PRD60.HARGA_NOMINAL[r] * L2.E7.TERMIN_PCT[r]', 'termin dari harga nominal'),
    ('harga bahan impor memakai kurs pencatatan', 'L2.E7.HARGA_BAHAN', 'L2.E7.HARGA_USD[m] * L1.1.KURS',
     'L2.E7.HARGA_USD[m] * L3.PRD60.KURS_CATAT', 'usd pakai kurs catat'),
    ('target stok bahan dibagi hari kerja', 'L2.E7.STOK_TARGET', '/ L1.1.HARI_KAL', '/ L1.1.HARI_KERJA', 'stok hari kerja'),
    ('utilisasi memakai jam dibutuhkan termasuk sewa', 'L2.E7.JAM_SENDIRI', ' * (L1.0.SATU - L2.E7.PORSI_SEWA[s])', '', 'utilisasi dari jam butuh'),
    ('faktor serap tanpa batas atas 1', 'L2.E7.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E7.UTIL_PENENTU / L2.E7.KAP_NORMAL)',
     'L2.E7.UTIL_PENENTU / L2.E7.KAP_NORMAL', 'serap kontrak tanpa batas'),
    ('jam orang tidak dikurangi porsi subkontrak', 'L2.E7.JAM_ORANG', ' * (L1.0.SATU - L2.E7.PORSI_SUBKON[r,i])', '', 'jam orang tanpa subkon'),
    ('upah harian tanpa indeks upah', 'L2.E7.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah harian tanpa indeks'),
    ('pool SDM tidak langsung tidak dikurangi kapitalisasi', 'L2.E7.POOL_SDM_TL', ' - L2.E7.KAPITAL_SDM_TL', '',
     'pool tl tanpa kapitalisasi'),
    ('kapitalisasi pengembangan tanpa SDM staf', 'L2.E7.KAPITAL_PENGEMBANGAN', ' + L2.E7.KAPITAL_STAF', '',
     'kapitalisasi tanpa staf'),
    ('amortisasi pengembangan hanya dari kapitalisasi bulan itu', 'L2.E7.AMORT_PENGEMBANGAN',
     'GARIS_LURUS(L2.E7.KAPITAL_PENGEMBANGAN, L2.E7.MASA_AMORT_PENGEMBANGAN, L1.1.PERIODE)',
     'L2.E7.KAPITAL_PENGEMBANGAN / L2.E7.MASA_AMORT_PENGEMBANGAN', 'amortisasi hanya bulan itu'),
    ('amortisasi pengembangan tidak masuk laba rugi lain', 'L2.E7.IF_PL_LAIN', '(L1.0.NOL - L2.E7.AMORT_PENGEMBANGAN)', 'L1.0.NOL',
     'amortisasi pengembangan di luar laba rugi lain'),
    ('amortisasi pengembangan tidak masuk penyusutan total', 'L2.E7.IF_PENY_LAIN', 'L2.E7.AMORT_PENGEMBANGAN', 'L1.0.NOL',
     'amortisasi bukan penyusutan'),
    ('kapitalisasi pengembangan dikenai PPN masukan', 'L2.E7.IF_DASAR_PPN_MASUKAN', ' - L2.E7.KAPITAL_PENGEMBANGAN', '',
     'kapitalisasi kena ppn masukan'),
    ('pool penyusutan fasilitas tanpa aset hak guna', 'L2.E7.POOL_PENY', ' + (L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E7.PORSI_BERSAMA)', '',
     'pool penyusutan tanpa sewa'),
    ('tarif pool inspeksi mutu tanpa indeks inflasi', 'L2.E7.POOL_UJI_MUTU_GERAK', ' * L1.1.IDX_INFL', '', 'tarif uji mutu tanpa indeks'),
    ('bagian mengikuti kegiatan tidak masuk overhead kontrak', 'L2.E7.OVH_PROYEK', ' + L2.E7.OVH_GERAK[r]', '', 'gerak kontrak tidak ke kontrak'),
    ('sisa overhead tidak dikurangi progres', 'L2.E7.SISA_OVH', 'L2.E7.RAP_OVH[r] * (L1.0.SATU - L2.E7.PROGRES_KUM[r])', 'L2.E7.RAP_OVH[r]',
     'sisa ovh tanpa progres'),
    ('retensi ditagih tanpa retensi ditahan bulan itu', 'L2.E7.RETENSI_CAIR', 'AWAL(L2.E7.RETENSI_SALDO[r]) + L2.E7.RETENSI_DITAHAN[r]',
     'AWAL(L2.E7.RETENSI_SALDO[r])', 'retensi cair tanpa bulan itu'),
    ('dasar PPN keluaran tanpa uang muka diterima', 'L2.E7.IF_DASAR_PPN', 'L2.E7.UM_DITERIMA[r: L2.E7.PEMILIK=c] + ', '', 'dasar ppn tanpa uang muka'),
    ('beban garansi dari termin bruto', 'L2.E7.BEBAN_PEML', 'L2.E7.PDPT_POC[r] * L2.E7.GARANSI_PCT[r]', 'L2.E7.TERMIN_BRUTO[r] * L2.E7.GARANSI_PCT[r]',
     'garansi dari termin'),
    # revisi 10
    ('pool staf program tidak dikurangi kapitalisasi', 'L2.E7.POOL_STAF', ' - L2.E7.KAPITAL_STAF', '', 'pool staf tanpa kapitalisasi'),
    ('bagian tenaga tidak langsung dikapitalisasi tanpa porsi kapitalisasi', 'L2.E7.KAPITAL_SDM_TL', ' * L2.E7.PORSI_KAPITAL', '',
     'kapital tl tanpa porsi'),
    ('bagian staf yang dikapitalisasi memakai biaya SDM umum', 'L2.E7.KAPITAL_STAF', 'L1.9.BIAYA_SDM[k=STAF_PABRIK]', 'L1.9.BIAYA_SDM[k=UMUM]',
     'kapital staf dari umum'),
    ('nilai kontrak langsung ikut terkunci sejak kontrak berlaku', 'L2.E7.NILAI_KONTRAK_AWAL',
     'L2.E7.DISKON_NEGO[r])), L2.E7.NILAI_KONTRAK_LANGSUNG[r])',
     'L2.E7.DISKON_NEGO[r])), JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_KONTRAK_LANGSUNG[r]))',
     'nilai langsung terkunci'),
    ('biaya perbaikan garansi tidak mengurangi provisi', 'L2.E7.PROVISI_PEML', ' - L2.E7.BIAYA_PERBAIKAN[r]', '', 'perbaikan tidak memakai provisi'),
    # revisi 11
    ('tenaga langsung masuk beban menganggur walau ada jam orang', 'L2.E7.SDM_TANPA_JAM', 'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)',
     'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA)', 'tenaga langsung selalu menganggur'),
]
if __name__ == '__main__':
    with open(D + 'tertutup/MUTASI.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for nama, i, lama, baru, _ in M: w.writerow([nama, i, lama, baru])
    print(len(M), 'mutasi')
