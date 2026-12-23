"""K20: tambal blok E2, E7, E8 (idempoten; tanpa angka bisnis; netral bila tidak diisi).
  E2: royalti (beban dan utang), liabilitas rabat dan retur dengan tagihan bruto, aset hak pengembalian barang,
      PPnBM sebagai pungutan (utang dan piutang, tanpa laba rugi), cadangan persediaan usang (bahan dan jadi).
  E7: kapitalisasi pengembangan dari pool SDM (amortisasi di luar HPP lewat IF_PL_LAIN), cadangan bahan usang.
  E8: kapitalisasi pengembangan dari pool SDM (amortisasi ke IF_HPP).
Garansi E2 dan kapitalisasi E2 sudah ada dari tambal_e2e3_blok.py (K18); skrip ini tidak mengubahnya.
Menulis akun-tambahan-K20.csv. Pakai: python3 -I tambal_k20_blok.py <folder bp>
Urutan: sesudah tambal_engine.py dan tambal_e2e3_blok.py."""
import csv, os, re, sys

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
exec(open('/home/claude/alat/kuli/K20_bersama.py', encoding='utf-8').read())
exec(open('/home/claude/alat/kuli/K18_bersama.py', encoding='utf-8').read())
NAMA = {}
for f in sorted(os.listdir(BP)):
    if f == 'akun-tb-usulan.csv' or re.fullmatch(r'akun-tambahan-K\d+\.csv', f):
        for a in csv.DictReader(open(os.path.join(BP, f), encoding='utf-8')): NAMA[a['kunci']] = a['nama']
for k, n, _, _ in AKUN_K18 + AKUN_K20: NAMA[k] = n

EKSPOR_BAWAAN = {
    'BEBAN_KEUANGAN': 'L1.0.NOL', 'ASET_TETAP_LAIN': 'L1.0.NOL', 'CAPEX_LAIN': 'L1.0.NOL', 'PENY_LAIN': 'L1.0.NOL',
    'PL_LAIN': 'L1.0.NOL', 'LIAB_OPS_LAIN': 'L1.0.NOL', 'ASET_OPS_LAIN': 'L1.0.NOL',
    'DASAR_PPN_MASUKAN': '{E}.IF_CAPEX_LAIN',
}
LABEL = {'BEBAN_KEUANGAN': 'beban keuangan', 'ASET_TETAP_LAIN': 'aset tetap', 'CAPEX_LAIN': 'pengeluaran aset tetap', 'PENY_LAIN': 'penyusutan dan amortisasi',
         'PL_LAIN': 'laba rugi lain', 'LIAB_OPS_LAIN': 'liabilitas operasi lain', 'ASET_OPS_LAIN': 'aset operasi lain', 'DASAR_PPN_MASUKAN': 'dasar PPN masukan'}


class Tambal:
    def __init__(s, e):
        s.e = e; s.E = f'L2.{e}'
        s.f = os.path.join(BP, f'registry-L2-{e}.csv')
        rd = csv.DictReader(open(s.f, encoding='utf-8')); s.kol = rd.fieldnames; s.rows = list(rd)

    def idx(s, i):
        for k, r in enumerate(s.rows):
            if r['id'] == i: return k
        return None

    def wajib(s, *nm):
        for n in nm:
            if s.idx(f'{s.E}.{n}') is None: raise SystemExit(f'{s.e}: baris dasar {n} tidak ada; jalankan tambal sebelumnya dulu')

    def baris(s, nm, bag, lid, len_, sat, tipe, ars, rumus='', dim='-', sifat='', langkah='', fsli='', akun='', src='', cat=''):
        if akun and akun not in NAMA: raise SystemExit(f'akun tidak terdaftar: {akun} ({nm})')
        r = {k: '' for k in s.kol}
        r.update(id=f'{s.E}.{nm}', lapis='2', bagian=str(bag), label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
                 rumus=rumus.replace('{E}', s.E), dimensi=dim, sifat=sifat, langkah=langkah, fsli=fsli,
                 akun_penampung=('TB:' + NAMA[akun]) if akun else '', sumber_aktual=src, catatan=cat)
        k = s.idx(r['id'])
        if k is None: s.rows.append(r)
        else: s.rows[k] = r

    def pastikan_ekspor(s, key):
        i = f'{s.E}.IF_{key}'
        if s.idx(i) is None:
            r = {k: '' for k in s.kol}
            r.update(id=i, lapis='2', bagian='0', label_id=f'Ekspor: {LABEL[key]} dari engine', label_en=f'Export: {key.lower()}', satuan='Rp', tipe='RUMUS',
                     arus_saldo='SUBTOTAL', rumus=EKSPOR_BAWAAN[key].replace('{E}', s.E), dimensi='-', fsli='Antarmuka')
            s.rows.append(r)
        return s.rows[s.idx(i)]

    def suku(s, key, term, tanda='+'):
        """Tambahkan suku ke rumus ekspor IF_<key> bila belum ada. tanda '-' mengurangkan."""
        r = s.pastikan_ekspor(key); term = term.replace('{E}', s.E)
        if term in r['rumus']: return
        if tanda == '-': r['rumus'] = r['rumus'] + ' - (' + term + ')'
        else: r['rumus'] = term if r['rumus'].strip() == 'L1.0.NOL' else r['rumus'] + ' + ' + term

    def simpan(s):
        w = csv.DictWriter(open(s.f, 'w', newline='', encoding='utf-8'), fieldnames=s.kol); w.writeheader(); w.writerows(s.rows)


def blok_royalti(t):
    b = t.baris
    b('ROYALTI_PCT', 6, 'Royalti sebagai persen pendapatan bersih produk berlisensi', 'Royalty as share of net revenue of licensed product', '%', 'ASUMSI', 'TARIF', dim='p', langkah='ACR F',
      cat='Kosong untuk produk tanpa lisensi; blok royalti netral bila kosong')
    b('ROYALTI_MIN', 6, 'Royalti minimum per bulan', 'Minimum royalty per month', 'Rp', 'ASUMSI', 'MEMO', dim='p', langkah='ACR F', sifat='TETAP',
      cat='Batas bawah royalti menurut perjanjian lisensi; kosong berarti tanpa minimum')
    b('HARI_BAYAR_ROYALTI', 12, 'Hari antara royalti terutang dan pembayaran', 'Days between royalty accrual and payment', 'hari', 'ASUMSI', 'KUANTITAS', dim='p', langkah='P2P K')
    b('BEBAN_ROYALTI', 6, 'Beban royalti produk berlisensi', 'Licensed product royalty expense', 'Rp', 'RUMUS', 'ARUS',
      'MAKS({E}.ROYALTI_MIN[p], JUMLAH_c({E}.PDPT_NETO[p,c]) * {E}.ROYALTI_PCT[p])', dim='p', sifat='VAR', fsli='Beban pokok penjualan – royalti', akun='K3_ROYALTI',
      cat='Royalti produk lisensi masuk beban pokok, bukan biaya persediaan; ke IF_HPP')
    b('SALDO_UTANG_ROYALTI', 12, 'Saldo utang royalti', 'Royalty payable balance', 'Rp', 'RUMUS', 'SALDO',
      '{E}.BEBAN_ROYALTI[p] * {E}.HARI_BAYAR_ROYALTI[p] / L1.1.HARI_KAL', dim='p', fsli='Utang royalti', akun='K3_UTANG_ROYALTI', cat='Ke IF_LIAB_OPS_LAIN')
    t.suku('HPP', 'JUMLAH_p({E}.BEBAN_ROYALTI[p])')
    t.suku('HPP_VAR', 'JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c]) * {E}.ROYALTI_PCT[p])')
    t.suku('LIAB_OPS_LAIN', 'JUMLAH_p({E}.SALDO_UTANG_ROYALTI[p])')


def blok_rabat_retur(t):
    """Liabilitas rabat dan retur (tagihan bruto sebesar liabilitas, tanpa dampak kas) dan aset hak pengembalian barang."""
    b = t.baris
    b('HARI_LIAB_DISKON', 12, 'Hari rabat dan insentif terutang sebelum dikreditkan', 'Days incentives stay accrued before credit note', 'hari', 'ASUMSI', 'KUANTITAS', dim='p', langkah='R2C R-B')
    b('HARI_LIAB_RETUR', 12, 'Hari retur terutang sebelum diselesaikan', 'Days returns stay accrued before settlement', 'hari', 'ASUMSI', 'KUANTITAS', dim='p', langkah='R2C R-H')
    b('HAK_KEMBALI_PCT', 6, 'Porsi barang retur yang dipulihkan pada biaya pokok', 'Share of returned goods recovered at cost', '%', 'ASUMSI', 'TARIF', dim='p', langkah='R2C R-H',
      cat='Kosong berarti barang retur tidak bernilai; aset hak pengembalian hanya untuk porsi ini')
    b('LIAB_DISKON', 12, 'Saldo liabilitas rabat, insentif, dan potongan dagang', 'Accrued rebate and incentive liability', 'Rp', 'RUMUS', 'SALDO',
      'JUMLAH_c({E}.DISKON[p,c]) * {E}.HARI_LIAB_DISKON[p] / L1.1.HARI_KAL', dim='p', fsli='Liabilitas insentif dan diskon', akun='K20_LIAB_DISKON',
      cat='Diskon sudah mengurangi pendapatan neto; saldo ini adalah bagian yang belum dikreditkan ke pembeli')
    b('LIAB_RETUR', 12, 'Saldo liabilitas pengembalian dan retur', 'Refund liability for returns', 'Rp', 'RUMUS', 'SALDO',
      'JUMLAH_c({E}.RETUR[p,c]) * {E}.HARI_LIAB_RETUR[p] / L1.1.HARI_KAL', dim='p', fsli='Liabilitas pengembalian dan retur', akun='K20_LIAB_RETUR',
      cat='Retur sudah mengurangi pendapatan neto; saldo ini adalah bagian yang belum dikreditkan')
    b('PIUTANG_BRUTO', 12, 'Tagihan bruto atas rabat dan retur terutang', 'Gross billing on accrued rebates and returns', 'Rp', 'RUMUS', 'SALDO',
      '{E}.LIAB_DISKON[p] + {E}.LIAB_RETUR[p]', dim='p', fsli='Piutang usaha – tagihan bruto', akun='K20_PIUTANG_BRUTO',
      cat='Piutang pembeli masih tercatat bruto sampai kredit diterbitkan, sehingga penyajian bruto tidak mengubah kas')
    b('UNIT_RETUR', 6, 'Unit retur bulan ini', 'Units returned this month', 'unit', 'RUMUS', 'KUANTITAS', 'JUMLAH_c({E}.VOL_JUAL_BP[p,c] * {E}.RETUR_PCT[p,c])', dim='p')
    b('ASET_HAK', 6, 'Saldo aset hak pengembalian barang', 'Right-of-return asset balance', 'Rp', 'RUMUS', 'SALDO',
      '{E}.UNIT_RETUR[p] * {E}.HPP_UNIT[p] * {E}.HAK_KEMBALI_PCT[p] * {E}.HARI_LIAB_RETUR[p] / L1.1.HARI_KAL', dim='p', fsli='Aset hak pengembalian barang', akun='K20_ASET_HAK_KEMBALI',
      cat='Biaya pokok barang yang diperkirakan kembali; ke IF_ASET_OPS_LAIN')
    b('BEBAN_HAK_KEMBALI', 6, 'Penyesuaian beban pokok untuk hak pengembalian barang', 'Cost of sales adjustment for right of return', 'Rp', 'RUMUS', 'ARUS',
      'AWAL({E}.ASET_HAK[p]) - {E}.ASET_HAK[p]', dim='p', fsli='Beban pokok penjualan – hak pengembalian', akun='K20_BEBAN_HAK_KEMBALI',
      cat='Kenaikan aset mengurangi beban pokok; ke IF_HPP')
    t.suku('HPP', 'JUMLAH_p({E}.BEBAN_HAK_KEMBALI[p])')
    t.suku('LIAB_OPS_LAIN', 'JUMLAH_p({E}.LIAB_DISKON[p] + {E}.LIAB_RETUR[p])')
    t.suku('ASET_OPS_LAIN', 'JUMLAH_p({E}.PIUTANG_BRUTO[p] + {E}.ASET_HAK[p])')


def blok_ppnbm(t):
    """PPnBM sebagai pungutan dari pembeli: utang setor dan piutang tagih; tidak masuk pendapatan maupun beban."""
    b = t.baris
    b('PPNBM_TARIF', 3, 'Tarif PPnBM atas harga neto unit kena', 'Luxury-goods tax rate on net price of taxable units', '%', 'ASUMSI', 'TARIF', dim='p', langkah='TAX T-A',
      cat='Kosong untuk produk tidak kena; tarif dan dasar perlu dikonfirmasi ke aturan berlaku')
    b('HARI_SETOR_PPNBM', 12, 'Hari antara pemungutan dan penyetoran PPnBM', 'Days between collection and remittance of luxury-goods tax', 'hari', 'ASUMSI', 'KUANTITAS', dim='p', langkah='TAX T-D')
    b('PPNBM_PUNGUT', 3, 'PPnBM dipungut bulan ini', 'Luxury-goods tax collected this month', 'Rp', 'RUMUS', 'MEMO',
      '{E}.PDPT_NETO[p,c] * {E}.PPNBM_TARIF[p] * (L1.0.SATU - {E}.PORSI_INTERNAL[c])', dim='p,c', fsli='Utang PPnBM',
      cat='Pungutan, bukan pendapatan dan bukan beban')
    b('UTANG_PPNBM', 12, 'Saldo utang PPnBM', 'Luxury-goods tax payable', 'Rp', 'RUMUS', 'SALDO',
      'JUMLAH_c({E}.PPNBM_PUNGUT[p,c]) * {E}.HARI_SETOR_PPNBM[p] / L1.1.HARI_KAL', dim='p', fsli='Utang PPnBM', akun='K20_UTANG_PPNBM', cat='Ke IF_LIAB_OPS_LAIN')
    b('PIUTANG_PPNBM', 12, 'Saldo piutang PPnBM dari pembeli', 'Luxury-goods tax receivable from buyers', 'Rp', 'RUMUS', 'SALDO',
      'JUMLAH_c({E}.PPNBM_PUNGUT[p,c] * L1.14.DSO[c]) / L1.1.HARI_KAL', dim='p', fsli='Piutang PPnBM', akun='K20_PIUTANG_PPNBM',
      cat='Ditagih bersama faktur sehingga umurnya mengikuti hari piutang kanal; ke IF_ASET_OPS_LAIN')
    t.suku('LIAB_OPS_LAIN', 'JUMLAH_p({E}.UTANG_PPNBM[p])')
    t.suku('ASET_OPS_LAIN', 'JUMLAH_p({E}.PIUTANG_PPNBM[p])')


def blok_usang(t, bahan_saldo, bahan_dim='m', jadi=True):
    """Cadangan persediaan usang: saldo dikurangkan dari persediaan, perubahannya beban pokok."""
    b = t.baris; E = t.E
    b('USANG_BAHAN_PCT', 6, 'Porsi saldo bahan yang diperkirakan usang', 'Share of material stock expected to be obsolete', '%', 'ASUMSI', 'TARIF', dim='m', langkah='INV I-H',
      cat='Kosong berarti tidak ada cadangan usang untuk bahan itu')
    b('CAD_USANG_BAHAN', 6, 'Cadangan penurunan nilai bahan usang', 'Obsolete material allowance', 'Rp', 'RUMUS', 'SALDO',
      f'{{E}}.{bahan_saldo}[m] * {{E}}.USANG_BAHAN_PCT[m]', dim='m', fsli='Cadangan penurunan nilai persediaan', akun='PENYISIHAN_PERS', cat='Dikurangkan dari IF_SALDO_PERSEDIAAN')
    suku_beban = 'JUMLAH_m({E}.CAD_USANG_BAHAN[m] - AWAL({E}.CAD_USANG_BAHAN[m]))'
    kurang = 'JUMLAH_m({E}.CAD_USANG_BAHAN[m])'
    if jadi:
        b('USANG_JADI_PCT', 6, 'Porsi saldo barang jadi yang diperkirakan usang', 'Share of finished stock expected to be obsolete', '%', 'ASUMSI', 'TARIF', dim='p', langkah='INV I-H',
          cat='Barang jadi dan suku cadang yang lambat bergerak atau modelnya dihentikan')
        b('CAD_USANG_JADI', 6, 'Cadangan penurunan nilai barang jadi usang', 'Obsolete finished goods allowance', 'Rp', 'RUMUS', 'SALDO',
          '{E}.SALDO_JADI[p] * {E}.USANG_JADI_PCT[p]', dim='p', fsli='Cadangan penurunan nilai persediaan', akun='PENYISIHAN_PERS', cat='Dikurangkan dari IF_SALDO_PERSEDIAAN')
        suku_beban += ' + JUMLAH_p({E}.CAD_USANG_JADI[p] - AWAL({E}.CAD_USANG_JADI[p]))'
        kurang += ' + JUMLAH_p({E}.CAD_USANG_JADI[p])'
    b('BEBAN_USANG', 6, 'Beban penurunan nilai persediaan usang', 'Obsolete inventory write-down expense', 'Rp', 'RUMUS', 'ARUS', suku_beban,
      fsli='Beban pokok – penurunan nilai persediaan usang', akun='BEBAN_NRV', cat='Perubahan cadangan; ke IF_HPP')
    t.suku('HPP', '{E}.BEBAN_USANG')
    t.suku('SALDO_PERSEDIAAN', kurang, '-')


def blok_pengembangan(t, di_luar_hpp):
    """Kapitalisasi pengembangan dari pool SDM (sama dengan blok K18 di E2). di_luar_hpp: amortisasi lewat IF_PL_LAIN, bukan IF_HPP."""
    b = t.baris
    t.wajib('POOL_SDM_TL', 'POOL_STAF', 'PORSI_BERSAMA')
    b('PORSI_KAPITAL', 11, 'Porsi pool SDM tidak langsung dan staf yang dikapitalisasi sebagai pengembangan', 'Share of indirect and staff pool capitalised as development',
      '%', 'ASUMSI', 'TARIF', langkah='PAY P-G', cat='Hanya biaya fase pengembangan yang memenuhi kriteria pengakuan aset takberwujud (PSAK 238); kosong berarti seluruh pool menjadi biaya')
    b('MASA_AMORT_PENGEMBANGAN', 11, 'Masa amortisasi aset pengembangan, dalam bulan', 'Development asset amortisation period in months', 'bulan', 'ASUMSI', 'KUANTITAS', langkah='FA FA-D')
    b('KAPITAL_PENGEMBANGAN', 11, 'Biaya pengembangan dikapitalisasi dari pool SDM', 'Development cost capitalised from the labour pool', 'Rp', 'RUMUS', 'ARUS',
      '((L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * {E}.PORSI_BERSAMA) + (L1.9.BIAYA_SDM[k=STAF_PABRIK] * {E}.PORSI_BERSAMA)) * {E}.PORSI_KAPITAL',
      fsli='Aset pengembangan produk', akun='K18_ASET_PENGEMBANGAN', cat='Keluar dari POOL_SDM_TL dan POOL_STAF; tidak lewat L1.11 dan tidak berPPN masukan')
    b('AMORT_PENGEMBANGAN', 11, 'Amortisasi aset pengembangan', 'Development asset amortisation', 'Rp', 'RUMUS', 'ARUS',
      'JIKA(KOSONG({E}.MASA_AMORT_PENGEMBANGAN), L1.0.NOL, GARIS_LURUS({E}.KAPITAL_PENGEMBANGAN, {E}.MASA_AMORT_PENGEMBANGAN, L1.1.PERIODE))',
      fsli='Beban amortisasi pengembangan produk', akun=('K20_BEBAN_AMORT_LUAR_HPP' if di_luar_hpp else 'K18_BEBAN_AMORT_PENGEMBANGAN'),
      cat=('Ke IF_PL_LAIN (di luar beban pokok) dan IF_PENY_LAIN' if di_luar_hpp else 'Ke IF_HPP dan IF_PENY_LAIN'))
    b('SALDO_PENGEMBANGAN', 11, 'Saldo aset pengembangan produk', 'Development asset balance', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.SALDO_PENGEMBANGAN) + {E}.KAPITAL_PENGEMBANGAN - {E}.AMORT_PENGEMBANGAN', fsli='Aset pengembangan produk', akun='K18_ASET_PENGEMBANGAN')
    for pool in ('POOL_SDM_TL', 'POOL_STAF'):
        k = t.idx(f'{t.E}.{pool}')
        if 'PORSI_KAPITAL' not in t.rows[k]['rumus']:
            t.rows[k]['rumus'] = f"({t.rows[k]['rumus']}) * (L1.0.SATU - {t.E}.PORSI_KAPITAL)"
    if di_luar_hpp: t.suku('PL_LAIN', '(L1.0.NOL - {E}.AMORT_PENGEMBANGAN)')
    else: t.suku('HPP', '{E}.AMORT_PENGEMBANGAN')
    t.suku('ASET_TETAP_LAIN', '{E}.SALDO_PENGEMBANGAN')
    t.suku('CAPEX_LAIN', '{E}.KAPITAL_PENGEMBANGAN')
    t.suku('PENY_LAIN', '{E}.AMORT_PENGEMBANGAN')
    r = t.pastikan_ekspor('DASAR_PPN_MASUKAN')
    if 'KAPITAL_PENGEMBANGAN' not in r['rumus']:
        r['rumus'] = f'{t.E}.IF_CAPEX_LAIN - {t.E}.KAPITAL_PENGEMBANGAN'
        r['catatan'] = 'Kapitalisasi internal dikeluarkan dari dasar PPN masukan'


def main():
    plan = (('E2', lambda t: (t.wajib('PDPT_NETO', 'DISKON', 'RETUR', 'HPP_UNIT', 'SALDO_JADI', 'SALDO_BAHAN', 'GARANSI_PCT', 'KAPITAL_PENGEMBANGAN', 'PORSI_INTERNAL'),
                              blok_royalti(t), blok_rabat_retur(t), blok_ppnbm(t), blok_usang(t, 'SALDO_BAHAN'))),
            ('E7', lambda t: (blok_pengembangan(t, True), blok_usang(t, 'SALDO_MATERIAL', jadi=False))),
            ('E8', lambda t: blok_pengembangan(t, False)))
    for e, fn in plan:
        if not os.path.exists(os.path.join(BP, f'registry-L2-{e}.csv')): print(e, 'tidak ada; dilewati'); continue
        t = Tambal(e); fn(t); t.simpan(); print(e, 'ditambal K20')
    with open(os.path.join(BP, 'akun-tambahan-K20.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['kunci', 'nama', 'lapis', 'jenis'])
        for k, n, l, j in AKUN_K20: w.writerow([k, n, l, j])


main()
