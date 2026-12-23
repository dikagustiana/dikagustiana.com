"""Revisi registry 11, tahap a (BP-SKEMA §20). Rincian dan dampak: kerja/REVISI-11.md. Rencana: kerja/RENCANA-REVISI-10a.md dan -10b.md.

Idempoten; tanpa angka bisnis. Tiap sel yang diubah ditegaskan sama dengan isi lama (lalu diganti) atau sudah sama dengan isi baru
(dilewati); selain itu berhenti. Baris yang bukan sasaran tidak disentuh. Lapis umum tidak disentuh.
Pakai: python3 -I tambal_revisi11.py <folder bp> <folder peta>. Dijalankan sesudah tambal_revisi10b.py, sebelum gabung_spec.py.

R-b06  E5: utang kontraktor tidak melebihi saldo awal ditambah tagihan bulan ini.
R-b04  E12: uang muka prinsipal hanya atas bagian yang tidak dijual kredit.
R-a15  E6: piutang klaim dengan hari melebihi sebulan memakai klaim bulan lalu; cek batas umur klaim.
R-a18  OPS-44: tarif baru hanya berlaku untuk volume yang belum dikerjakan.
R-a19  OPS-44: harga pekerjaan tambah memakai tarif kontrak.
R-a11  E3 dan PRD-80: hak ambil-atau-bayar bahan menjadi uang muka, bukan aset tetap. Akun baru.
R-a12  PRD-80: bobot biaya gabungan dinormalkan dengan kuantitas umpan yang dikalikannya.
R-a13  PRD-80: harga gas bakar tidak ikut indeks inflasi.
R-a14  PRD-59, PRD-77: catatan sisa umur (isiannya diubah di masukan).
R-a08  PRD-66: tarif borongan per produk.
R-a05  OPS-32: kompensasi harga kumulatif dan pembagi yang sama dengan dasar saldo.
R-a02  E1: klaim terima tanpa biaya proses sendiri.
R-a07  OPS-35: harga rupiah masuk harga penawaran. Laten.
R-a10  PRD-60, PRD-61, PRD-71: pengisi porsi internal dihapus. Laten.
R-a22  E7: tenaga langsung tanpa jam orang masuk beban menganggur. Laten.
R-b15  OPS-51, OPS-58: upah variabel tidak dijumlah lagi. Memo.
R-a23  OPS-30, OPS-34, OPS-36: rumus memo.
"""
import csv, os, re, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
PETA = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/kerja/peta'
E1, E3, E5, E6, E7, E12 = (f'registry-L2-E{n}.csv' for n in (1, 3, 5, 6, 7, 12))
P80 = 'registry-L3-PRD-80.csv'


def baca(f):
    with open(f, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


_BP1, _HK, _HKL = 'BULAN_PERTAMA(L1.1.PERIODE)', 'L1.1.HARI_KAL', 'L2.E6.HARI_KLAIM'
_KP = 'JUMLAH_v(L2.E6.KLAIM_PULIH[v])'
_TAG = 'L2.E5.BIAYA_KONSTRUKSI[o] * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN)'
_UK = f'{_TAG} * L2.E5.HARI_BAYAR_KONTRAKTOR / {_HK}'
_VR, _TE = 'L2.E7.VOL_RAP[r,i]', 'L3.OPS44.TARIF_EFEKTIF[r,i]'
_NT = f'JUMLAH_i({_VR} * {_TE})'
_SDM = 'JIKA(SAMA(L2.E7.JAM_ORANG_TOTAL, L1.0.NOL), L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)'
_IDLE = ('JUMLAH_g(L2.E7.POOL_TETAP[g]) - JUMLAH_g(L2.E7.TETAP_DISERAP[g]) + JUMLAH_g(JIKA(JUMLAH_r(L2.E7.DRIVER_PROYEK[g,r]), L1.0.NOL, '
         'L2.E7.POOL_VAR[g] + L2.E7.TETAP_DISERAP[g]))')
_CEKA = 'JUMLAH_g(L2.E7.POOL_NILAI[g]) + L2.E7.POOL_GERAK_TOTAL - JUMLAH_r(L2.E7.OVH_PROYEK[r]) - L2.E7.IDLE'
_HPP3 = ('JUMLAH_p(L2.E3.HPP[p]) + L2.E3.IDLE + L2.E3.VARIANS + JUMLAH_p(L2.E3.AFKIR[p]) + JUMLAH_b(L2.E3.HPP_IKUTAN[b]) + L2.E3.DEPLESI_ASET_LAIN '
         '+ L2.E3.BEBAN_PROVISI + L2.E3.BEBAN_ROYALTI + JUMLAH_p(L2.E3.BEBAN_CUKAI_JUAL[p] + L2.E3.BEBAN_CUKAI_KELUAR[p] + L2.E3.BEBAN_CUKAI_HAPUS[p]) '
         '+ JUMLAH_p(L2.E3.BEBAN_NRV[p]) + JUMLAH_q(L2.E3.KEM_PENY[q] + L2.E3.KEM_HAPUS_RP[q])')
_K = 'L3.PRD80.'
_BAG = f'{_K}GABUNGAN[p] * {_K}NRV_P[p]'
_BKG = f'(L1.0.SATU - {_K}GABUNGAN[p])'
_LND = 'L3.OPS35.HARGA_USD_PEMASOK[p] * L3.OPS35.KURS_PENAWARAN * (L1.0.SATU + L2.E1.BEA_PCT[p]) + L3.OPS35.FREIGHT_UNIT[p] + L3.OPS35.PPJK_UNIT[p]'
_TH, _PD, _PK = 'L3.OPS32.PENURUNAN_HARGA_UNIT[p]', 'L3.OPS32.PP_DITERIMA_UNIT[p]', 'L3.OPS32.PP_KUM_UNIT[p]'


def _nrv(bagi, pp): return f'JIKA({bagi}, MAKS(L1.0.NOL, {_TH} - {pp}) / {bagi}, L1.0.NOL)'
def _eks(pp): return f'JUMLAH_p(L2.E1.STOK_UNIT[p] * MAKS(L1.0.NOL, {_TH} - {pp}))'


_UPT, _TSD = 'L2.E5.UPAH_T[t=kursi kelas]', 'L2.E5.UNIT_TERSEDIA[t=kursi kelas]'
_HON = 'JUMLAH_c(L2.E5.TERJUAL[t=kursi kelas,c]) * L3.OPS51.HONOR_PER_KURSI'
_CUP = 'Upah langsung engine sudah memuat upah variabel lewat biaya SDM langsung'
_BOC = ('JIKA(L2.E1.VOL_JUAL_P[p], (L2.E1.SUSUT_RP[p] + L2.E1.RUSAK_RETUR[p] + L2.E1.AFKIR[p] + {} + '
        'JUMLAH_r(L2.E1.KLAIM_DITOLAK[r] * L2.E1.PORSI_PRINSIPAL[p,r]) + L2.E1.BEBAN_GARANSI[p]) / L2.E1.VOL_JUAL_P[p], L1.0.NOL)')
_PS = 'L2.E1.PENYISIHAN_SALDO[p]'
_MUB = ('L2.E1.MARGIN_UNIT[p=baru] + JIKA(L2.E1.VOL_JUAL_P[p=baru], (L2.E1.RABAT_BELI_RP[p=baru] + L2.E1.INSENTIF_RP[p=baru]) / L2.E1.VOL_JUAL_P[p=baru], L1.0.NOL) '
        '+ L3.OPS34.REFUND_PER_UNIT - L3.OPS34.BUNGA_STOK_UNIT[p=baru]')
_CUB = 'JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s=linting]) * {} * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH) - L3.PRD66.UPAH_BORONG_GL'
_CSU = 'Sisa umur termasuk bulan ini; berkurang tiap bulan supaya beban garis lurus tetap'

# (berkas, id, {kolom: (lama, baru)})
GANTI = [
 # R-b06
 (E5, 'L2.E5.UTANG_KONTRAKTOR', {
   'rumus': (_UK, f'MIN(AWAL(L2.E5.UTANG_KONTRAKTOR[o]) + {_TAG}, {_UK})'),
   'catatan': ('Utang dikelola blok ini (IF_BELI tidak dipakai); PPN masukan lewat DASAR_PPN_MASUKAN',
               'Utang dikelola blok ini (IF_BELI tidak dipakai); PPN masukan lewat DASAR_PPN_MASUKAN. Tidak melebihi saldo awal ditambah tagihan bulan ini')}),
 # R-b04
 (E12, 'L2.E12.UM_PELANGGAN', {
   'rumus': (f'BERIKUT(L2.E12.GTV_P[c]) * L2.E12.HARI_MUKA[c] / {_HK}', f'BERIKUT(L2.E12.GTV_P_TUNAI[c]) * L2.E12.HARI_MUKA[c] / {_HK}'),
   'catatan': ('Hanya peran prinsipal; pada peran agen dana pelanggan masuk dana titipan',
               'Hanya peran prinsipal dan hanya bagian yang tidak dijual kredit; pada peran agen dana pelanggan masuk dana titipan')}),
 # R-a15
 (E6, 'L2.E6.PIUTANG_KLAIM', {
   'rumus': (f'{_KP} * {_HKL} / {_HK}',
             f'{_KP} * MIN(L1.0.SATU, {_HKL} / {_HK}) + JIKA({_BP1}, L1.0.NOL, AWAL({_KP}) * MIN(L1.0.SATU, MAKS(L1.0.NOL, {_HKL} - {_HK}) / AWAL({_HK})))'),
   'catatan': ('', 'Klaim bulan ini ditambah bagian klaim bulan lalu yang belum cair bila hari klaim melebihi hari kalender. Saldo pembuka dianggap cair di bulan pertama')}),
 # R-a18
 ('registry-L3-OPS-44.csv', 'L3.OPS44.NILAI_TARIF', {
   'rumus': (_NT, f'JIKA({_BP1}, {_NT}, AWAL(L3.OPS44.NILAI_TARIF[r]) + JUMLAH_i(AWAL({_VR}) * (L1.0.SATU - AWAL(L2.E7.KURVA_S_KUM[r,i])) * ({_TE} - AWAL({_TE})) '
                  f'+ ({_VR} - AWAL({_VR})) * {_TE}))'),
   'catatan': ('Kontrak bertarif: nilai kontrak awal diisi langsung dari volume kali tarif lewat mode nilai kontrak langsung engine proyek; markup RAB tidak dipakai',
               'Kontrak bertarif: nilai kontrak awal diisi langsung dari volume kali tarif lewat mode nilai kontrak langsung engine proyek; markup RAB tidak dipakai. '
               'Tarif baru hanya berlaku untuk volume yang belum dikerjakan di awal bulan; tambahan volume kontrak memakai tarif bulan ini')}),
 # R-a19
 ('registry-L3-OPS-44.csv', 'L3.OPS44.TARIF_EFEKTIF', {
   'masuk_ke': ('', 'L2.E7.HARGA_VO'), 'catatan': ('', 'Juga menjadi harga satuan pekerjaan tambah')}),
 # R-a11, E3
 (E3, 'L2.E3.IF_ASET_OPS_LAIN', {'rumus': ('JUMLAH_c(L2.E3.SALDO_ASET_KONTRAK[c])', 'JUMLAH_c(L2.E3.SALDO_ASET_KONTRAK[c]) + L2.E3.SALDO_HAK_BAHAN')}),
 (E3, 'L2.E3.IF_HPP', {'rumus': (_HPP3, _HPP3 + ' + L2.E3.PAKAI_HAK_BAHAN + L2.E3.HANGUS_HAK_BAHAN')}),
 (E3, 'L2.E3.IF_DASAR_PPN_MASUKAN', {
   'rumus': ('L2.E3.IF_CAPEX_LAIN', 'L2.E3.IF_CAPEX_LAIN + L2.E3.BAYAR_HAK_BAHAN'),
   'catatan': ('', 'Pembayaran hak ambil-atau-bayar diperlakukan berfaktur pajak saat dibayar')}),
 # R-a11, PRD-80
 (P80, _K + 'BAYAR_TOP', {'masuk_ke': ('', 'L2.E3.BAYAR_HAK_BAHAN')}),
 (P80, _K + 'HANGUS_TOP', {'masuk_ke': ('', 'L2.E3.HANGUS_HAK_BAHAN')}),
 (P80, _K + 'AMORT_TOP', {'masuk_ke': ('', 'L2.E3.PAKAI_HAK_BAHAN')}),
 (P80, _K + 'CAPEX_TOTAL', {
   'rumus': (f'{_K}KATALIS_PASANG + {_K}TA_BIAYA_KAP + {_K}BAYAR_TOP', f'{_K}KATALIS_PASANG + {_K}TA_BIAYA_KAP'),
   'langkah': ('PR-E2.5; PR-E4.3; PR-E6.2', 'PR-E4.3; PR-E6.2')}),
 (P80, _K + 'DEPLESI_TOTAL', {
   'rumus': (f'{_K}AMORT_KAT + {_K}AMORT_TA + {_K}TA_HAPUS_SISA + {_K}AMORT_TOP + {_K}HANGUS_TOP', f'{_K}AMORT_KAT + {_K}AMORT_TA + {_K}TA_HAPUS_SISA'),
   'label_id': ('Amortisasi katalis, turnaround, dan hak ambil-atau-bayar', 'Amortisasi katalis dan turnaround'),
   'label_en': ('Catalyst, turnaround and take-or-pay amortisation', 'Catalyst and turnaround amortisation'),
   'fsli': ('Beban pokok – amortisasi katalis, turnaround, dan hak ambil-atau-bayar', 'Beban pokok – amortisasi katalis dan turnaround'),
   'langkah': ('PR-E4.4; PR-E6.3; PR-E6.6; PR-E2.5', 'PR-E4.4; PR-E6.3; PR-E6.6')}),
 (P80, _K + 'TOTAL_KOMP', {'rumus': (f'{_K}SALDO_KAT + {_K}SALDO_TA + {_K}SALDO_TOP', f'{_K}SALDO_KAT + {_K}SALDO_TA')}),
 (P80, _K + 'CEK_ASET_KOMPONEN', {'label_id': ('Cek saldo aset engine sama dengan katalis, turnaround, dan hak ambil-atau-bayar', 'Cek saldo aset engine sama dengan katalis dan turnaround')}),
 (P80, _K + 'FSLI_6', {'rumus': (f'L2.E3.SALDO_ASET_LAIN * {_K}SALDO_TOP / {_K}TOTAL_KOMP', 'L2.E3.SALDO_HAK_BAHAN')}),
 # R-a12
 (P80, _K + 'S_RSV', {
   'rumus': (f'JUMLAH_p({_K}GABUNGAN[p] * {_K}HASIL_PCT[p] * {_K}NRV_P[p])', f'JUMLAH_p({_K}GABUNGAN[p] * L2.E3.INPUT_UNIT[p] * {_K}NRV_P[p])'),
   'label_id': ('Nilai jual relatif tertimbang hasil', 'Nilai jual relatif atas umpan masuk unit'),
   'label_en': ('Yield weighted relative sales value', 'Relative sales value of unit feed'),
   'satuan': ('Rp/unit', 'Rp'), 'arus_saldo': ('TARIF', 'MEMO'), 'fsli': ('', 'Analisis')}),
 (P80, _K + 'BOBOT_RSV', {
   'rumus': (f'JIKA({_K}S_RSV, {_BAG} * {_K}Y_GABUNG / {_K}S_RSV, L1.0.NOL) + {_BKG}', f'JIKA({_K}S_RSV, {_BAG} * {_K}INPUT_GABUNG / {_K}S_RSV, L1.0.NOL) + {_BKG}'),
   'catatan': ('Sama dengan nilai jual neto produk dibagi nilai jual neto rata-rata tertimbang massa; jumlah umpan fisik tetap utuh',
               'Sama dengan nilai jual neto produk dibagi nilai jual neto rata-rata tertimbang umpan masuk unit; jumlah umpan fisik tetap utuh')}),
 # R-a13
 (P80, _K + 'HARGA_GAS_BAKAR', {
   'rumus': (f'{_K}HARGA_GAS_USD * L1.1.KURS', f'JIKA(L1.1.IDX_INFL, {_K}HARGA_GAS_USD * L1.1.KURS / L1.1.IDX_INFL, L1.0.NOL)'),
   'catatan': ('', 'Dibagi indeks inflasi karena engine mengalikannya kembali; harga gas mengikuti kontrak dan kurs, sama dengan gas umpan')}),
 # R-a14
 ('registry-L3-PRD-77.csv', 'L3.PRD77.SISA_UMUR_KOMPONEN', {'catatan': ('', _CSU)}),
 ('registry-L3-PRD-59.csv', 'L3.PRD59.SISA_UMUR_JALAN', {'catatan': ('', _CSU)}),
 # R-a08
 ('registry-L3-PRD-66.csv', 'L3.PRD66.TARIF_PAK_BORONG', {
   'masuk_ke': ('', 'L2.E2.TARIF_BORONG_PRODUK[p,s=linting]'), 'catatan': ('', 'Produk mesin tidak bertarif borongan, jadi tidak memikul upah borongan')}),
 ('registry-L3-PRD-66.csv', 'L3.PRD66.TARIF_BORONG_LINTING', {
   'catatan': ('Engine memakai tarif tunggal per stasiun; tarif per produk dibobot output stasiun supaya borongan total sama dengan jumlah setoran kali tarif produk',
               'Hanya tampilan dan pembanding cek: rata-rata tarif produk dibobot output stasiun. Engine memakai tarif per produk; tarif stasiun sengaja kosong'),
   'masuk_ke': ('L2.E2.TARIF_BORONG[s=linting]', '')}),
 ('registry-L3-PRD-66.csv', 'L3.PRD66.CEK_UPAH_BORONG', {
   'rumus': (_CUB.format('L2.E2.TARIF_BORONG[s=linting]'), _CUB.format('L3.PRD66.TARIF_BORONG_LINTING'))}),
 # R-a05
 ('registry-L3-OPS-32.csv', 'L3.OPS32.NRV_MODEL_LAMA', {
   'rumus': (_nrv('L2.E1.HARGA_BELI[p]', _PD), _nrv('L2.E1.HPP_UNIT[p]', _PK)),
   'catatan': ('', 'Dibagi biaya rata-rata persediaan, dasar yang sama dengan saldo yang disisihkan')}),
 ('registry-L3-OPS-32.csv', 'L3.OPS32.EKSPOSUR_MODEL_LAMA', {'rumus': (_eks(_PD), _eks(_PK))}),
 ('registry-L3-OPS-32.csv', 'L3.OPS32.PENURUNAN_HARGA_UNIT', {'catatan': ('', 'Penurunan kumulatif yang masih berlaku, bukan penurunan bulan ini saja')}),
 # R-a02
 (E1, 'L2.E1.KLAIM_TERIMA_RP', {
   'rumus': ('L2.E1.UNIT_KLAIM_TERIMA[p] * L2.E1.HARGA_BELI[p]', 'L2.E1.UNIT_KLAIM_TERIMA[p] * (L2.E1.HARGA_BELI[p] - L2.E1.BIAYA_PROSES_UNIT[p])'),
   'catatan': ('', 'Biaya proses sendiri tidak ditagihkan ke pemasok, sama dengan nilai pembelian')}),
 # R-a07
 ('registry-L3-OPS-35.csv', 'L3.OPS35.LANDED_ASUMSI', {'rumus': (_LND, 'L2.E1.HARGA_LOKAL[p] + ' + _LND)}),
 # R-a22
 (E7, 'L2.E7.IDLE', {
   'rumus': (_IDLE, f'{_IDLE} + L2.E7.SDM_TANPA_JAM'),
   'catatan': ('Langsung ke beban pokok, tidak dibebankan ke proyek',
               'Langsung ke beban pokok, tidak dibebankan ke proyek. Memuat tenaga langsung bila tidak ada jam orang kontrak')}),
 (E7, 'L2.E7.CEK_ALOKASI', {'rumus': (_CEKA, f'{_CEKA[:-len("L2.E7.IDLE")]}(L2.E7.IDLE - L2.E7.SDM_TANPA_JAM)')}),
 # R-b15
 ('registry-L3-OPS-51.csv', 'L3.OPS51.F_GURU', {'rumus': (f'{_UPT} + {_HON}', _UPT), 'catatan': ('', _CUP)}),
 ('registry-L3-OPS-51.csv', 'L3.OPS51.BIAYA_GURU_KURSI', {
   'rumus': (f'JIKA({_TSD}, ({_UPT} + {_HON}) / {_TSD}, L1.0.NOL)', f'JIKA({_TSD}, {_UPT} / {_TSD}, L1.0.NOL)'), 'catatan': ('', _CUP)}),
 ('registry-L3-OPS-58.csv', 'L3.OPS58.F_CREW', {'rumus': ('JUMLAH_t(L2.E5.UPAH_T[t]) + L2.E5.UPAH_VARIABEL', 'JUMLAH_t(L2.E5.UPAH_T[t])'), 'catatan': ('', _CUP)}),
 # R-a23
 ('registry-L3-OPS-30.csv', 'L3.OPS30.PENJUALAN_HILANG', {'rumus': ('JUMLAH_c(JUMLAH_p(L2.E1.PDPT_HILANG[p]))', 'JUMLAH_p(L2.E1.PDPT_HILANG[p])')}),
 ('registry-L3-OPS-36.csv', 'L3.OPS36.KEBOCORAN_UNIT', {
   'rumus': (_BOC.format(_PS), _BOC.format(f'({_PS} - AWAL({_PS}))')), 'catatan': ('', 'Usang memakai perubahan penyisihan bulan ini, bukan saldonya')}),
 ('registry-L3-OPS-34.csv', 'L3.OPS34.MARGIN_UNIT_BARU', {
   'rumus': (f'{_MUB} - L3.OPS34.SELISIH_BBN_UNIT[p=baru]', _MUB), 'catatan': ('', 'Selisih BBN sudah ada di biaya unit engine')}),
]


def brs(i, bagian, lid, len_, satuan, tipe, arus, rumus, dim, **lain):
    return dict(dict(id=i, lapis=i[1], bagian=bagian, label_id=lid, label_en=len_, satuan=satuan, tipe=tipe, arus_saldo=arus, rumus=rumus, dimensi=dim), **lain)


_AU, _AB = 'Uang muka – hak ambil-atau-bayar bahan', 'Beban pokok – ambil-atau-bayar bahan'
_CI = 'Diisi lapis khusus; kosong berarti tidak ada kontrak ambil-atau-bayar'
_H = 'L2.E3.{}_HAK_BAHAN'
# (berkas, sesudah id, baris baru)
BARU = [
 (E12, 'L2.E12.GTV_P', [
   brs('L2.E12.GTV_P_TUNAI', '3', 'Nilai transaksi bruto peran prinsipal yang tidak dijual kredit', 'Gross transaction value, principal role, non-credit part', 'Rp', 'RUMUS', 'MEMO',
       'L2.E12.GTV_P[c] * (L1.0.SATU - L2.E12.PORSI_KREDIT[c])', 'c', fsli='Analisis', catatan='Dasar uang muka pelanggan; bagian kredit masuk piutang, bukan uang muka')]),
 (E6, 'L2.E6.PIUTANG_KLAIM', [
   brs('L2.E6.CEK_HARI_KLAIM', '16', 'Cek hari klaim tidak melebihi bulan ini ditambah bulan lalu', 'Claim days within current plus prior month check', 'hari', 'CEK', 'MEMO',
       f'MIN(L1.0.NOL, {_HK} + JIKA({_BP1}, {_HKL}, AWAL({_HK})) - {_HKL})', '-',
       catatan='Negatif berarti sebagian klaim yang lebih lama belum terhitung sebagai piutang; butuh jadwal penerimaan klaim')]),
 (E3, 'L2.E3.SALDO_ASET_LAIN', [
   brs(_H.format('BAYAR'), '14', 'Pembayaran hak ambil-atau-bayar bahan', 'Take-or-pay material payment', 'Rp', 'ASUMSI', 'ARUS', '', '-', langkah='P2P D',
       fsli='Uang muka – hak bahan', akun_penampung='TB:' + _AU, catatan=_CI),
   brs(_H.format('PAKAI'), '14', 'Pemakaian hak ambil-atau-bayar bahan', 'Take-or-pay material right used', 'Rp', 'ASUMSI', 'ARUS', '', '-', langkah='P2P D',
       fsli='Beban pokok penjualan – ambil-atau-bayar bahan', akun_penampung='TB:' + _AB, catatan=_CI),
   brs(_H.format('HANGUS'), '14', 'Hak ambil-atau-bayar bahan yang hangus', 'Take-or-pay material right forfeited', 'Rp', 'ASUMSI', 'ARUS', '', '-', langkah='P2P D',
       fsli='Beban pokok penjualan – ambil-atau-bayar bahan', akun_penampung='TB:' + _AB, catatan=_CI),
   brs(_H.format('SALDO'), '14', 'Saldo hak ambil-atau-bayar bahan', 'Take-or-pay material right balance', 'Rp', 'RUMUS', 'SALDO',
       'AWAL({0}) + {1} - {2} - {3}'.format(*(_H.format(x) for x in ('SALDO', 'BAYAR', 'PAKAI', 'HANGUS'))), '-', fsli='Uang muka – hak bahan', akun_penampung='TB:' + _AU,
       catatan='Aset operasi, bukan aset tetap; pembayarannya arus kas operasi')]),
 (E7, 'L2.E7.UPAH_PROYEK', [
   brs('L2.E7.SDM_TANPA_JAM', '9', 'Tenaga langsung tanpa jam orang kontrak', 'Direct labour without contract man-hours', 'Rp', 'RUMUS', 'SUBTOTAL', _SDM, '-',
       fsli='Beban pokok – kapasitas menganggur', catatan='Terisi hanya bila tidak ada jam orang di semua kontrak; masuk beban menganggur')]),
 (P80, _K + 'SALDO_TOP', [
   brs(_K + 'CEK_HAK_BAHAN', '16', 'Cek saldo hak bahan engine sama dengan hak ambil-atau-bayar menurut model', 'Engine take-or-pay balance vs model', 'Rp', 'CEK', 'MEMO',
       f'L2.E3.SALDO_HAK_BAHAN - {_K}SALDO_TOP', '-', langkah='PR-E2.5', catatan='Saldo awal keduanya harus dimuat sama')]),
 (P80, _K + 'NRV_P', [
   brs(_K + 'INPUT_GABUNG', '4', 'Umpan gabungan masuk unit menurut produk', 'Joint feed entering the unit', 'unit', 'RUMUS', 'KUANTITAS',
       f'JUMLAH_p({_K}GABUNGAN[p] * L2.E3.INPUT_UNIT[p])', '-', langkah='PR-E3.3', catatan='Kuantitas yang dikalikan bobot; menjaga jumlah umpan tetap utuh')]),
 ('registry-L3-OPS-32.csv', 'L3.OPS32.PENURUNAN_HARGA_UNIT', [
   brs('L3.OPS32.PP_KUM_UNIT', '5', 'Price protection kumulatif per unit stok', 'Cumulative price protection per stock unit', 'Rp/unit', 'RUMUS', 'TARIF',
       f'AWAL({_PK}) + {_PD}', 'p', langkah='OP-E1.3', catatan='Kompensasi yang sudah menurunkan biaya persediaan tetap dihitung di bulan berikutnya')]),
]
# (berkas, id, satuan, berkas peta)
HAPUS = [('registry-L3-PRD-60.csv', 'L3.PRD60.PORSI_INTERNAL_C', '%', 'PETA-PRD-60.csv'), ('registry-L3-PRD-61.csv', 'L3.PRD61.PORSI_INTERNAL_PC', '%', 'PETA-PRD-61.csv'),
         ('registry-L3-PRD-71.csv', 'L3.PRD71.PORSI_INTERNAL_C', '%', 'PETA-PRD-71.csv')]
AKUN_F = 'akun-tambahan-K3.csv'
AKUN_BARU = [dict(kunci='K3_HAK_BAHAN', nama=_AU, lapis='2', jenis='aset'), dict(kunci='K3_BEBAN_HAK_BAHAN', nama=_AB, lapis='2', jenis='beban')]
# (berkas peta, langkah, potongan lama, potongan baru)
PETA_GANTI = [
 ('PETA-PRD-80.csv', 'PR-E2.5', f'{_K}SALDO_TOP; {_K}CAPEX_TOTAL; {_K}DEPLESI_TOTAL; {_K}FSLI_6', f'{_K}SALDO_TOP; L2.E3.SALDO_HAK_BAHAN; {_K}CEK_HAK_BAHAN; {_K}FSLI_6'),
 ('PETA-PRD-80.csv', 'PR-E3.3', f'{_K}NRV_P; {_K}S_RSV', f'{_K}NRV_P; {_K}INPUT_GABUNG; {_K}S_RSV'),
 ('PETA-OPS-32.csv', 'OP-E1.3', 'L3.OPS32.PENURUNAN_HARGA_UNIT; L3.OPS32.EKSPOSUR_MODEL_LAMA', 'L3.OPS32.PENURUNAN_HARGA_UNIT; L3.OPS32.PP_KUM_UNIT; L3.OPS32.EKSPOSUR_MODEL_LAMA'),
 ('PETA-PRD-60.csv', 'PR-E7.1', 'L3.PRD60.TERMIN_KONTRAK; L3.PRD60.PORSI_INTERNAL_C; L3.PRD60.FSLI_20', 'L3.PRD60.TERMIN_KONTRAK; L3.PRD60.FSLI_20'),
 ('PETA-PRD-61.csv', 'PR-E6.1', 'L3.PRD61.HARGA_DAFTAR; L3.PRD61.PORSI_INTERNAL_PC; L3.PRD61.HARGA_NETO_MEMO', 'L3.PRD61.HARGA_DAFTAR; L3.PRD61.HARGA_NETO_MEMO'),
 ('PETA-PRD-71.csv', 'PR-E6.1', 'L3.PRD71.HARGA_SALURAN; L3.PRD71.PORSI_INTERNAL_C; L3.PRD71.HARGA_NETO_MEMO', 'L3.PRD71.HARGA_SALURAN; L3.PRD71.HARGA_NETO_MEMO'),
]


def registry():
    """Semua berkas dihitung dan diperiksa dulu di memori; baru ditulis bila tidak ada yang gagal."""
    hasil = []
    for b in sorted({x[0] for x in GANTI} | {x[0] for x in BARU} | {x[0] for x in HAPUS}):
        f = os.path.join(BP, b); kol, rows = baca(f); byid = {r['id']: r for r in rows}; n = [0, 0, 0, 0]
        assert len(byid) == len(rows), f'{b}: id ganda'
        baru_b = [r['id'] for b2, _, baru in BARU if b2 == b for r in baru]; sudah = [i for i in baru_b if i in byid]
        assert len(sudah) in (0, len(baru_b)), f'{b}: baris baru hanya ada sebagian: {sudah}'
        for b2, i, sel in GANTI:
            if b2 != b: continue
            assert i in byid, f'{i} tidak ada di {b}'
            r = byid[i]
            for k, (lama, baru) in sel.items():
                if k == 'rumus': parse(baru)
                assert lama != baru, f'{i}.{k}: lama sama dengan baru'
                if r[k] == baru: n[1] += 1
                else:
                    assert r[k] == lama, f'{i}.{k}: bukan isi lama maupun baru; tinjau ulang\n  sekarang: {r[k]}\n  lama:     {lama}'
                    r[k] = baru; n[0] += 1
        assert n[0] == 0 or n[1] == 0, f'{b}: sebagian sel lama, sebagian baru'
        assert not baru_b or bool(sudah) == (n[0] == 0), f'{b}: baris baru dan sel yang diganti tidak sejalan'
        for b2, sesudah, baru in BARU:
            if b2 != b: continue
            assert sesudah in byid, f'{sesudah} tidak ada di {b}'
            k = [r['id'] for r in rows].index(sesudah) + 1
            for x in baru:
                if x['rumus']: parse(x['rumus'])
                lengkap = {c: x.get(c, '') for c in kol}
                if x['id'] in byid:
                    beda = [c for c in kol if c not in ('pemilik', 'jenis_link') and byid[x['id']][c] != lengkap[c]]
                    assert not beda, f'{x["id"]}: sudah ada tetapi berbeda dari rancangan di kolom {beda}'
                    continue
                rows.insert(k, lengkap); k += 1; n[2] += 1
        for b2, i, s, p in HAPUS:
            if b2 != b: continue
            di_peta = i in open(os.path.join(PETA, p), encoding='utf-8').read()
            assert (i in byid) == di_peta, f'{i}: registry dan peta tidak sejalan (registry {i in byid}, peta {di_peta})'
            if i in byid:
                assert byid[i]['satuan'] == s and byid[i]['tipe'] == 'ASUMSI', i
                rows = [r for r in rows if r['id'] != i]; n[3] += 1
        ids = [r['id'] for r in rows]; assert len(set(ids)) == len(ids)
        hasil.append((f, kol, rows, f'{b}: sel diganti {n[0]}, sudah baru {n[1]}, baris baru {n[2]}, baris dihapus {n[3]}'))
    return hasil


def akun():
    f = os.path.join(BP, AKUN_F); kol, rows = baca(f)
    assert 'K3_ASET_ENGINE' in {r['kunci'] for r in rows}, f'{AKUN_F}: bukan daftar akun engine yang diharapkan'
    ada = [a for a in AKUN_BARU if a in rows]
    assert len(ada) in (0, len(AKUN_BARU)), f'akun baru hanya ada sebagian: {ada}'
    if not ada:
        for a in AKUN_BARU: assert a['kunci'] not in {r['kunci'] for r in rows} and a['nama'] not in {r['nama'] for r in rows}, f'akun bentrok: {a}'
        rows += [dict(a) for a in AKUN_BARU]
    return f, kol, rows, f'{AKUN_F}: akun baru {0 if ada else len(AKUN_BARU)}'


def peta():
    isi = {}
    for b, langkah, lama, baru in PETA_GANTI:
        f = os.path.join(PETA, b)
        if f not in isi: isi[f] = baca(f)
        n = m = 0
        for r in isi[f][1]:
            if r['langkah'] != langkah: continue
            if baru in r['baris_bp']: m += 1
            elif lama in r['baris_bp']: r['baris_bp'] = r['baris_bp'].replace(lama, baru); n += 1
        assert n + m == 1, f'{b}: rujukan di {langkah} ditemukan {n + m}, seharusnya tepat sebuah'
        assert not any(i in r['baris_bp'] for r in isi[f][1] for _, i, _, p in HAPUS if p == b) or any(x[0] == b and x[1] != langkah for x in PETA_GANTI), f'{b}: rujukan ke baris yang dihapus masih ada'
    return [(f, kol, rows, f'{os.path.basename(f)}: rujukan disesuaikan') for f, (kol, rows) in isi.items()]


def periksa_sisa():
    """Tidak boleh ada rujukan tersisa ke baris yang dihapus, di registry mana pun atau di peta."""
    pola = re.compile(r'(?<![A-Z0-9_.])(' + '|'.join(re.escape(i) for _, i, _, _ in HAPUS) + r')(?![A-Z0-9_])')
    for d in (BP, PETA):
        for b in sorted(os.listdir(d)):
            if b.endswith('.csv'):
                m = pola.search(open(os.path.join(d, b), encoding='utf-8').read())
                assert not m, f'{b}: masih merujuk {m}'


for f, kol, rows, pesan in registry() + [akun()] + peta():
    tulis(f, kol, rows); print(pesan)
periksa_sisa()
