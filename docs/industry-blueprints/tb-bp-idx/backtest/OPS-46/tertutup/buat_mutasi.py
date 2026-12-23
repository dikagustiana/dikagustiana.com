"""Menulis tertutup/MUTASI.csv (format OPS-41: nama,id,lama,baru) dan memeriksa tiap baris terhadap rumus registry dan parser."""
import csv, sys
sys.path.insert(0, '/home/claude/mesin')
import rumus
D = '/home/claude/backtest/OPS-46/'
reg = {}
for f in ['paket/registry-L1.csv', 'paket/registry-L2-E7.csv', 'paket/registry-L2-IF.csv', 'paket/registry-L3-OPS-46.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
E, L = 'L2.E7.', 'L3.OPS46.'
M = [
 ('markup dihitung sebagai tambahan atas biaya bukan margin atas RAB', E+'NILAI_RAB', 'L2.E7.RAP_TOTAL[r] / (L1.0.SATU - L2.E7.MARKUP[r])', 'L2.E7.RAP_TOTAL[r] * (L1.0.SATU + L2.E7.MARKUP[r])'),
 ('nilai kontrak langsung diabaikan', E+'NILAI_KONTRAK_AWAL', 'JIKA(KOSONG(L2.E7.NILAI_KONTRAK_LANGSUNG[r]), JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r])), L2.E7.NILAI_KONTRAK_LANGSUNG[r])', 'JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r]))'),  # revisi 10: rumus baru
 ('harga kontrak per item dibagi RAP total termasuk overhead', E+'HARGA_KONTRAK', 'JUMLAH_i(L2.E7.RAP_LANGSUNG[r,i])', 'L2.E7.RAP_TOTAL[r]'),
 ('seluruh VO dikerjakan dianggap sah', E+'NILAI_VO_SAH', ' * L2.E7.VO_SAH_PCT[r]', ''),
 ('anggaran biaya langsung tidak ditambah VO', E+'BAC_KUM', '(L2.E7.VOL_RAP[r,i] + L2.E7.VOL_VO_KUM[r,i])', 'L2.E7.VOL_RAP[r,i]'),
 ('sisa biaya langsung lupa kenaikan biaya sisa', E+'SISA_LANGSUNG', ' * (L1.0.SATU + L2.E7.OVERRUN_SISA[r])', ''),
 ('EAC lupa sisa overhead lapangan', E+'EAC', ' + L2.E7.SISA_OVH[r]', ''),
 ('persentase penyelesaian memakai progres fisik bukan biaya terhadap EAC', E+'POC_KUM', 'L2.E7.BIAYA_KUM[r] / L2.E7.EAC[r]', 'L2.E7.PROGRES_KUM[r]'),
 ('pelunasan uang muka tidak dibatasi saldo', E+'POTONG_UM', 'MIN(AWAL(L2.E7.UM_SALDO[r]) + L2.E7.UM_DITERIMA[r], L2.E7.TERMIN_BRUTO[r] * L2.E7.UM_PCT[r])', 'L2.E7.TERMIN_BRUTO[r] * L2.E7.UM_PCT[r]'),
 ('retensi dihitung dari termin setelah pelunasan uang muka', E+'RETENSI_DITAHAN', 'L2.E7.TERMIN_BRUTO[r] * L2.E7.RETENSI_PCT[r]', '(L2.E7.TERMIN_BRUTO[r] - L2.E7.POTONG_UM[r]) * L2.E7.RETENSI_PCT[r]'),
 ('retensi ditagih tidak termasuk retensi bulan serah terima', E+'RETENSI_CAIR', 'AWAL(L2.E7.RETENSI_SALDO[r]) + L2.E7.RETENSI_DITAHAN[r]', 'AWAL(L2.E7.RETENSI_SALDO[r])'),
 ('uang muka diterima tidak kena PPN keluaran', E+'IF_DASAR_PPN', 'L2.E7.UM_DITERIMA[r: L2.E7.PEMILIK=c] + ', ''),
 ('beban pemeliharaan dari termin bukan pendapatan', E+'BEBAN_PEML', 'L2.E7.PDPT_POC[r]', 'L2.E7.TERMIN_BRUTO[r]'),
 ('kerugian kontrak diakui penuh tanpa dikurangi bagian yang sudah lewat progres', E+'RUGI_TARGET', ' * (L1.0.SATU - L2.E7.POC_KUM[r])', ''),
 ('target stok memakai pemakaian bulan itu bukan bulan berikut', E+'STOK_TARGET', 'BERIKUT(L2.E7.PAKAI_M[m])', 'L2.E7.PAKAI_M[m]'),
 ('penerimaan material boleh negatif', E+'BELI_UNIT', 'MAKS(L1.0.NOL, L2.E7.PAKAI_M[m] + L2.E7.STOK_TARGET[m] - AWAL(L2.E7.STOK_UNIT[m]))', 'L2.E7.PAKAI_M[m] + L2.E7.STOK_TARGET[m] - AWAL(L2.E7.STOK_UNIT[m])'),
 ('biaya material dinilai harga beli bulan itu bukan harga rata-rata', E+'BIAYA_BAHAN', 'L2.E7.HARGA_RATA[m]', 'L2.E7.HARGA_BAHAN[m]'),
 ('cadangan material usang tidak mengurangi persediaan', E+'IF_SALDO_PERSEDIAAN', ' - (JUMLAH_m(L2.E7.CAD_USANG_BAHAN[m]))', ''),
 ('jam tersedia memakai hari kalender bukan hari kerja', E+'JAM_TERSEDIA', 'L1.1.HARI_KERJA', 'L1.1.HARI_KAL'),
 ('utilisasi memakai seluruh jam termasuk yang disewa', E+'UTILISASI', 'L2.E7.JAM_SENDIRI[s]', 'L2.E7.JAM_SD[s]'),
 ('subkon dan sewa alat tidak masuk pembelian lapis umum', E+'IF_BELI', ' + JUMLAH_r(L2.E7.BIAYA_SUBKON_SEWA[r])', ''),
 ('jam orang per satuan item lupa jam per hari', L+'JAM_ORANG_DARI_HARI', ' * L2.E7.JAM_HARI_ORANG', ''),
 ('tarif utilitas dikali jam milik sendiri bukan seluruh jam sumber daya', E+'POOL_UTIL_LAP_GERAK', 'JUMLAH_r(L2.E7.JAM_MESIN_R[r])', 'JUMLAH_s(L2.E7.JAM_SENDIRI[s])'),
 ('bagian bertarif uji mutu dibagi ke proyek menurut jam sumber daya', E+'OVH_GERAK', 'L2.E7.POOL_UJI_MUTU_GERAK * L2.E7.EV_BULAN[r] / JUMLAH_r(L2.E7.EV_BULAN[r])', 'L2.E7.POOL_UJI_MUTU_GERAK * L2.E7.JAM_MESIN_R[r] / JUMLAH_r(L2.E7.JAM_MESIN_R[r])'),
 ('bagian mengikuti kegiatan ikut nilai pool', E+'POOL_NILAI', 'L2.E7.POOL_PEML_ALAT_POKOK', 'L2.E7.POOL_PEML_ALAT'),
 ('basis jam orang dan jam sumber daya tertukar', E+'DRIVER_PROYEK', 'L2.E7.JAM_ORANG_R[r], L2.E7.JAM_MESIN_R[r]', 'L2.E7.JAM_MESIN_R[r], L2.E7.JAM_ORANG_R[r]'),
 # revisi 10
 ('nilai kontrak dari anggaran terkunci satu bulan terlalu cepat', E+'NILAI_KONTRAK_AWAL', 'JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r])', 'JIKA(L2.E7.KONTRAK_BERLAKU[r]'),
 ('seluruh upah tidak langsung lapangan dikapitalisasi sebagai pengembangan', E+'KAPITAL_SDM_TL', ' * L2.E7.PORSI_KAPITAL', ''),
 # revisi 11
 ('tenaga langsung masuk beban menganggur walau ada jam orang', E+'SDM_TANPA_JAM', 'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)', 'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA)'),
]
w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru'])
for nama, i, lama, baru in M:
    ru = reg[i]['rumus']
    assert lama and ru.count(lama) >= 1, (nama, ru)
    b = ru.replace(lama, baru, 1); assert b != ru
    rumus.parse(ru); rumus.parse(b)
    if ru.count(lama) > 1: print('lama muncul', ru.count(lama), 'kali (yang pertama diganti):', nama)
    w.writerow([nama, i, lama, baru])
print(len(M), 'mutasi; nama unik:', len({m[0] for m in M}))
