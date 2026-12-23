"""K18: tambal blok E2 dan E3 (idempoten; tanpa angka bisnis; netral bila tidak diisi).
Menambah baris ke registry-L2-E2.csv dan registry-L2-E3.csv, dan menyunting rumus ekspor engine:
  - pungutan per unit (cukai, pajak rokok): tarif per produk, pita ditebus atau cukai saat keluar pabrik, saldo pita,
    cukai melekat ke barang jadi lalu beban pokok saat jual, utang cukai berjangka, jaminan penundaan (E2 dan E3, rumus sama);
  - PPN hasil tembakau atas harga jual eceran lewat IF_DASAR_PPN (E2 dan E3);
  - garansi produk dan kapitalisasi biaya pengembangan dari pool SDM (E2);
  - kemasan beredar dan jaminan kemasan (E3).
Menulis juga akun-tambahan-K18.csv (akun engine dan lapis 3 milik K18).
Pakai: python3 -I tambal_e2e3_blok.py <folder bp>
Urutan: boleh sebelum atau sesudah tambal_engine.py; paling baik sesudahnya."""
import csv, os, sys

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
exec(open('/home/claude/alat/kuli/K18_bersama.py', encoding='utf-8').read())
NAMA = {k: n for k, n, _, _ in AKUN_K18}
NAMA['PERS_JADI'] = 'Persediaan barang jadi'
NAMA['PENYISIHAN_PERS'] = 'Penyisihan penurunan nilai persediaan'
NAMA['BEBAN_NRV'] = 'Beban pokok – penurunan nilai persediaan'

# ekspor yang dibuat tambal_engine; dibuat di sini bila belum ada (isi bawaan sama)
EKSPOR_BAWAAN = {  # sama dengan yang dibuat tambal_engine.py: label, rumus bawaan, dimensi
    'BEBAN_KEUANGAN': ('Ekspor: beban keuangan dari engine', 'Export: engine finance cost', 'L1.0.NOL', '-'),
    'ASET_TETAP_LAIN': ('Ekspor: aset tetap yang dikelola engine', 'Export: engine-managed fixed assets', 'L1.0.NOL', '-'),
    'CAPEX_LAIN': ('Ekspor: pengeluaran aset tetap engine', 'Export: engine capital expenditure', 'L1.0.NOL', '-'),
    'PENY_LAIN': ('Ekspor: penyusutan dan amortisasi aset engine', 'Export: engine depreciation and amortisation', 'L1.0.NOL', '-'),
    'PL_LAIN': ('Ekspor: laba rugi lain dari engine', 'Export: other engine profit or loss', 'L1.0.NOL', '-'),
    'LIAB_OPS_LAIN': ('Ekspor: liabilitas operasi lain dari engine', 'Export: other operating liabilities', 'L1.0.NOL', '-'),
    'DASAR_PPN_MASUKAN': ('Ekspor: dasar PPN masukan engine tanpa utang lapis umum', 'Export: engine input VAT base', '{E}.IF_CAPEX_LAIN', '-'),
    'DASAR_PPN': ('Ekspor: dasar PPN keluaran per kanal', 'Export: output VAT base by channel', '{E}.IF_DASAR_PIUTANG[c]', 'c'),
}


class Tambal:
    def __init__(s, e):
        s.e = e; s.E = f'L2.{e}'
        s.f = os.path.join(BP, f'registry-L2-{e}.csv')
        rd = csv.DictReader(open(s.f, encoding='utf-8')); s.kol = rd.fieldnames; s.rows = list(rd)

    def idx(s, i):
        for k, r in enumerate(s.rows):
            if r['id'] == i: return k
        return None

    def baris(s, nm, bag, lid, len_, sat, tipe, ars, rumus='', dim='-', sifat='', basis='', langkah='', fsli='', akun='', src='', cat=''):
        """Upsert baris engine; akun = kunci akun (NAMA)."""
        r = {k: '' for k in s.kol}
        r.update(id=f'{s.E}.{nm}', lapis='2', bagian=str(bag), label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
                 rumus=rumus.replace('{E}', s.E), dimensi=dim, sifat=sifat, basis_alokasi=basis, langkah=langkah, fsli=fsli,
                 akun_penampung=('TB:' + NAMA[akun]) if akun else '', sumber_aktual=src, catatan=cat)
        k = s.idx(r['id'])
        if k is None: s.rows.append(r)
        else: s.rows[k] = r

    def pastikan_ekspor(s, key):
        i = f'{s.E}.IF_{key}'
        if s.idx(i) is None:
            lid, len_, rm, dim = EKSPOR_BAWAAN[key]
            r = {k: '' for k in s.kol}
            r.update(id=i, lapis='2', bagian='0', label_id=lid, label_en=len_, satuan='Rp',
                     tipe='RUMUS', arus_saldo='SUBTOTAL', rumus=rm.replace('{E}', s.E), dimensi=dim, fsli='Antarmuka')
            s.rows.append(r)
        return s.rows[s.idx(i)]

    def suku(s, key, term):
        """Tambahkan suku ke rumus ekspor IF_<key> bila belum ada (isi bawaan nol diganti)."""
        r = s.pastikan_ekspor(key); term = term.replace('{E}', s.E)
        if term in r['rumus']: return
        r['rumus'] = term if r['rumus'].strip() == 'L1.0.NOL' else r['rumus'] + ' + ' + term

    def simpan(s):
        w = csv.DictWriter(open(s.f, 'w', newline='', encoding='utf-8'), fieldnames=s.kol); w.writeheader(); w.writerows(s.rows)


def blok_pungutan(t):
    """Pungutan per unit: cukai dan pajak rokok. Dimensi p milik engine. Tidak lewat IF_BELI."""
    b = t.baris
    b('PUNGUT_TARIF', 6, 'Tarif cukai per unit produk', 'Excise rate per product unit', 'Rp/unit', 'ASUMSI', 'TARIF', dim='p', langkah='TAX T-A',
      src='Ketentuan tarif cukai menurut golongan', cat='Kosong bila produk bukan barang kena cukai; blok pungutan seluruhnya netral bila kosong. Tarif perlu dikonfirmasi ke aturan berlaku')
    b('PUNGUT_PAJAK_PCT', 6, 'Pajak rokok sebagai persen dari cukai', 'Cigarette tax as share of excise', '%', 'ASUMSI', 'TARIF', dim='p', langkah='TAX T-A',
      cat='Kosong untuk produk tanpa pajak rokok; dipungut bersama cukai dan menempel ke barang jadi')
    b('PUNGUT_PORSI_KELUAR', 6, 'Porsi pungutan yang dilunasi saat barang keluar pabrik', 'Share of levy settled when goods leave the plant', '%', 'ASUMSI', 'TARIF',
      dim='p', langkah='TAX T-D', cat='Pemicu keluar: pungutan atas porsi ini timbul saat barang keluar dan langsung menjadi beban pokok tanpa persediaan pita. Sisanya memakai pemicu tebus pita. Kosong berarti seluruhnya lewat tebus pita')
    b('PUNGUT_RUSAK_PCT', 6, 'Pita rusak terhadap pita terpakai pada barang baik', 'Spoiled stamps relative to good units', '%', 'ASUMSI', 'TARIF', dim='p', langkah='INV I-H',
      cat='Nilai pita rusak ikut menempel ke biaya barang jadi')
    b('PUNGUT_DIO_PITA', 6, 'Hari persediaan pita target', 'Target stamp stock days', 'hari', 'ASUMSI', 'KUANTITAS', dim='p', langkah='INV I-C')
    b('PUNGUT_TUNDA_PCT', 12, 'Porsi pungutan yang ditunda dengan jaminan', 'Share of levy deferred under guarantee', '%', 'ASUMSI', 'TARIF', dim='p', langkah='P2P K',
      cat='Kosong berarti dibayar tunai saat ditebus atau saat keluar')
    b('PUNGUT_HARI_TUNDA', 12, 'Hari penundaan pelunasan pungutan', 'Levy deferral days', 'hari', 'ASUMSI', 'KUANTITAS', dim='p', langkah='P2P K')
    b('PUNGUT_JAMINAN_PCT', 12, 'Biaya jaminan bank atas penundaan, persen per tahun', 'Bank guarantee fee on deferral, per year', '%', 'ASUMSI', 'TARIF', langkah='TRS T-E',
      cat='Biaya jaminan masuk beban keuangan, bukan beban pokok')
    b('PUNGUT_REFUND_PCT', 6, 'Porsi pungutan atas barang musnah yang dimintakan kembali', 'Share of levy refunded on destroyed goods', '%', 'ASUMSI', 'TARIF', dim='p', langkah='INV I-H')
    b('PUNGUT_NILAI_UNIT', 6, 'Nilai pita per unit (cukai ditambah pajak rokok)', 'Stamp value per unit (excise plus cigarette tax)', 'Rp/unit', 'RUMUS', 'TARIF',
      '{E}.PUNGUT_TARIF[p] * (L1.0.SATU + {E}.PUNGUT_PAJAK_PCT[p])', dim='p')
    # pita: unit
    b('PITA_PAKAI_UNIT', 6, 'Pita terpakai pada barang baik dan rusak', 'Stamps affixed on good and spoiled units', 'unit', 'RUMUS', 'KUANTITAS',
      '{E}.VOL_PROD[p] * (L1.0.SATU + {E}.PUNGUT_RUSAK_PCT[p]) * (L1.0.SATU - {E}.PUNGUT_PORSI_KELUAR[p])', dim='p',
      cat='Hanya porsi bermode tebus pita; porsi bermode keluar tidak memakai persediaan pita')
    b('PITA_TARGET_UNIT', 6, 'Persediaan pita target akhir bulan', 'Target closing stamp stock', 'unit', 'RUMUS', 'KUANTITAS',
      'BERIKUT({E}.PITA_PAKAI_UNIT[p]) * {E}.PUNGUT_DIO_PITA[p] / L1.1.HARI_KAL', dim='p')
    b('PITA_TEBUS_UNIT', 6, 'Pita ditebus', 'Stamps redeemed', 'unit', 'RUMUS', 'KUANTITAS',
      'MAKS(L1.0.NOL, {E}.PITA_PAKAI_UNIT[p] + {E}.PITA_TARGET_UNIT[p] - AWAL({E}.PITA_STOK_UNIT[p]))', dim='p')
    b('PITA_STOK_UNIT', 6, 'Persediaan pita akhir', 'Closing stamp stock', 'unit', 'RUMUS', 'KUANTITAS',
      'AWAL({E}.PITA_STOK_UNIT[p]) + {E}.PITA_TEBUS_UNIT[p] - {E}.PITA_PAKAI_UNIT[p]', dim='p')
    # pita: Rp
    b('PITA_TEBUS_RP', 6, 'Nilai pita ditebus (cukai dan pajak rokok)', 'Value of stamps redeemed (excise and cigarette tax)', 'Rp', 'RUMUS', 'ARUS',
      '{E}.PITA_TEBUS_UNIT[p] * {E}.PUNGUT_NILAI_UNIT[p]', dim='p', fsli='Persediaan pita cukai', akun='K18_PERS_PITA',
      cat='Tidak lewat IF_BELI: tanpa PPN masukan dan tanpa utang usaha; pelunasannya tunai atau lewat utang cukai berjangka')
    b('PITA_RATA', 6, 'Nilai rata-rata tertimbang pita per unit', 'Weighted average stamp value per unit', 'Rp/unit', 'RUMUS', 'TARIF',
      'JIKA(KOSONG({E}.PUNGUT_TARIF[p]), L1.0.NOL, (AWAL({E}.PITA_SALDO[p]) + {E}.PITA_TEBUS_RP[p]) / (AWAL({E}.PITA_STOK_UNIT[p]) + {E}.PITA_TEBUS_UNIT[p]))', dim='p')
    b('PITA_PAKAI_RP', 6, 'Nilai pita ditempel dan pindah ke barang jadi', 'Value of stamps affixed and moved to finished goods', 'Rp', 'RUMUS', 'ARUS',
      '{E}.PITA_PAKAI_UNIT[p] * {E}.PITA_RATA[p]', dim='p', fsli='Persediaan pita cukai ke persediaan barang jadi', akun='K18_PERS_PITA')
    b('PITA_SALDO', 6, 'Saldo persediaan pita cukai', 'Excise stamp inventory', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.PITA_SALDO[p]) + {E}.PITA_TEBUS_RP[p] - {E}.PITA_PAKAI_RP[p]', dim='p', fsli='Persediaan pita cukai', akun='K18_PERS_PITA')
    b('CEK_PITA_MUTASI', 6, 'Cek saldo pita = unit × nilai rata-rata', 'Stamp roll-forward check', 'Rp', 'CEK', 'MEMO',
      '{E}.PITA_SALDO[p] - {E}.PITA_STOK_UNIT[p] * {E}.PITA_RATA[p]', dim='p')
    # cukai melekat pada barang jadi dan beban pokok
    b('RATA_JADI_PUNGUT', 6, 'Pungutan melekat rata-rata per unit barang jadi', 'Average attached levy per finished unit', 'Rp/unit', 'RUMUS', 'TARIF',
      'JIKA(KOSONG({E}.PUNGUT_TARIF[p]), L1.0.NOL, (AWAL({E}.CUKAI_JADI_SALDO[p]) + {E}.PITA_PAKAI_RP[p]) / (AWAL({E}.STOK_JADI_UNIT[p]) + {E}.VOL_PROD[p]))', dim='p')
    b('BEBAN_CUKAI_JUAL', 6, 'Cukai dan pajak rokok melekat pada barang terjual', 'Attached levy on goods sold', 'Rp', 'RUMUS', 'ARUS',
      '{E}.VOL_JUAL_P[p] * {E}.RATA_JADI_PUNGUT[p]', dim='p', sifat='VAR', fsli='Beban pokok penjualan – cukai dan pajak rokok', akun='K18_BEBAN_CUKAI')
    b('BEBAN_CUKAI_KELUAR', 6, 'Cukai dan pajak rokok dilunasi saat barang keluar pabrik', 'Levy settled on exit from the plant', 'Rp', 'RUMUS', 'ARUS',
      '{E}.VOL_JUAL_P[p] * {E}.PUNGUT_PORSI_KELUAR[p] * {E}.PUNGUT_NILAI_UNIT[p]', dim='p', sifat='VAR', fsli='Beban pokok penjualan – cukai dan pajak rokok', akun='K18_BEBAN_CUKAI')
    b('BEBAN_CUKAI_HAPUS', 6, 'Cukai melekat pada barang afkir dikurangi pengembalian', 'Attached levy on written-off goods net of refund', 'Rp', 'RUMUS', 'ARUS',
      '{E}.UNIT_HAPUS[p] * {E}.RATA_JADI_PUNGUT[p] * (L1.0.SATU - {E}.PUNGUT_REFUND_PCT[p])', dim='p', fsli='Beban pokok – afkir dan kedaluwarsa cukai', akun='K18_BEBAN_CUKAI')
    b('CUKAI_JADI_SALDO', 6, 'Cukai dan pajak rokok melekat di persediaan barang jadi', 'Attached levy in finished goods inventory', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.CUKAI_JADI_SALDO[p]) + {E}.PITA_PAKAI_RP[p] - {E}.BEBAN_CUKAI_JUAL[p] - {E}.UNIT_HAPUS[p] * {E}.RATA_JADI_PUNGUT[p]', dim='p',
      fsli='Persediaan barang jadi – cukai melekat', akun='PERS_JADI', cat='Bagian dari persediaan barang jadi di neraca saldo; dipisah di sini agar cukai melekat dapat ditelusuri')
    b('CEK_CUKAI_JADI', 6, 'Cek cukai melekat = unit barang jadi × rata-rata', 'Attached levy roll-forward check', 'Rp', 'CEK', 'MEMO',
      '{E}.CUKAI_JADI_SALDO[p] - {E}.STOK_JADI_UNIT[p] * {E}.RATA_JADI_PUNGUT[p]', dim='p')
    # utang berjangka
    b('PUNGUT_ALIRAN_CUKAI', 12, 'Cukai timbul bulan ini (tebus pita dan keluar pabrik)', 'Excise arising this month', 'Rp', 'RUMUS', 'MEMO',
      '({E}.PITA_TEBUS_UNIT[p] + {E}.VOL_JUAL_P[p] * {E}.PUNGUT_PORSI_KELUAR[p]) * {E}.PUNGUT_TARIF[p]', dim='p', fsli='Utang cukai')
    b('UTANG_CUKAI', 12, 'Saldo utang cukai berjangka', 'Deferred excise payable', 'Rp', 'RUMUS', 'SALDO',
      '{E}.PUNGUT_ALIRAN_CUKAI[p] * {E}.PUNGUT_TUNDA_PCT[p] * {E}.PUNGUT_HARI_TUNDA[p] / L1.1.HARI_KAL', dim='p', fsli='Utang cukai', akun='K18_UTANG_CUKAI',
      cat='Ekspor ke IF_LIAB_OPS_LAIN; arus kas keluar lewat perubahan saldo ini dan saldo pita, tidak ada kas langsung di engine')
    b('UTANG_PAJAK_ROKOK', 12, 'Saldo utang pajak rokok berjangka', 'Deferred cigarette tax payable', 'Rp', 'RUMUS', 'SALDO',
      '{E}.PUNGUT_ALIRAN_CUKAI[p] * {E}.PUNGUT_PAJAK_PCT[p] * {E}.PUNGUT_TUNDA_PCT[p] * {E}.PUNGUT_HARI_TUNDA[p] / L1.1.HARI_KAL', dim='p', fsli='Utang pajak rokok', akun='K18_UTANG_PAJAK_ROKOK',
      cat='Pajak rokok sebagai persen dari cukai; disetor mengikuti pelunasan cukai')
    b('BEBAN_JAMINAN_CUKAI', 12, 'Biaya jaminan atas penundaan cukai', 'Guarantee fee on deferred excise', 'Rp', 'RUMUS', 'ARUS',
      'JUMLAH_p({E}.UTANG_CUKAI[p] + {E}.UTANG_PAJAK_ROKOK[p]) * {E}.PUNGUT_JAMINAN_PCT / L1.0.BULAN_PER_TAHUN', fsli='Beban keuangan – jaminan penundaan cukai', akun='K18_BEBAN_JAMINAN_CUKAI',
      cat='Ekspor ke IF_BEBAN_KEUANGAN, bukan ke IF_HPP')
    t.suku('HPP', 'JUMLAH_p({E}.BEBAN_CUKAI_JUAL[p] + {E}.BEBAN_CUKAI_KELUAR[p] + {E}.BEBAN_CUKAI_HAPUS[p])')
    t.suku('HPP_VAR', 'JUMLAH_p({E}.BEBAN_CUKAI_JUAL[p] + {E}.BEBAN_CUKAI_KELUAR[p])')
    t.suku('SALDO_PERSEDIAAN', 'JUMLAH_p({E}.PITA_SALDO[p] + {E}.CUKAI_JADI_SALDO[p])')
    t.suku('LIAB_OPS_LAIN', 'JUMLAH_p({E}.UTANG_CUKAI[p] + {E}.UTANG_PAJAK_ROKOK[p])')
    t.suku('BEBAN_KEUANGAN', '{E}.BEBAN_JAMINAN_CUKAI')


def blok_nrv(t):
    """Cadangan penurunan nilai persediaan barang jadi (pola CAD_NRV E11), netral bila NRV per unit kosong."""
    b = t.baris
    b('CAD_NRV_UNIT', 6, 'Nilai bersih terealisasi per unit barang jadi', 'Net realisable value per finished unit', 'Rp/unit', 'ASUMSI', 'TARIF', dim='p', langkah='INV I-H',
      cat='Kosong berarti tidak ada cadangan; biaya per unit termasuk pungutan melekat')
    b('CAD_TARGET', 6, 'Cadangan penurunan nilai yang dibutuhkan', 'Required inventory write-down allowance', 'Rp', 'RUMUS', 'MEMO',
      'JIKA(KOSONG({E}.CAD_NRV_UNIT[p]), L1.0.NOL, {E}.STOK_JADI_UNIT[p] * MAKS(L1.0.NOL, {E}.HPP_UNIT[p] + {E}.RATA_JADI_PUNGUT[p] - {E}.CAD_NRV_UNIT[p]))', dim='p',
      fsli='Cadangan penurunan nilai persediaan')
    b('BEBAN_NRV', 6, 'Beban penurunan nilai persediaan barang jadi', 'Finished goods write-down expense', 'Rp', 'RUMUS', 'ARUS',
      '{E}.CAD_TARGET[p] - AWAL({E}.CAD_NRV[p])', dim='p', fsli='Beban pokok – penurunan nilai persediaan', akun='BEBAN_NRV')
    b('CAD_NRV', 6, 'Saldo cadangan penurunan nilai persediaan barang jadi', 'Finished goods write-down allowance', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.CAD_NRV[p]) + {E}.BEBAN_NRV[p]', dim='p', fsli='Cadangan penurunan nilai persediaan', akun='PENYISIHAN_PERS', cat='Mengurangi IF_SALDO_PERSEDIAAN; bebannya ke IF_HPP')
    b('CEK_CAD_NRV', 6, 'Cek saldo cadangan sama dengan kebutuhan', 'Allowance vs required check', 'Rp', 'CEK', 'MEMO', '{E}.CAD_NRV[p] - {E}.CAD_TARGET[p]', dim='p')
    t.suku('HPP', 'JUMLAH_p({E}.BEBAN_NRV[p])')
    t.suku('SALDO_PERSEDIAAN', '(L1.0.NOL - JUMLAH_p({E}.CAD_NRV[p]))')


def blok_ppn_ht(t):
    """PPN hasil tembakau: dasar harga jual eceran lewat IF_DASAR_PPN untuk produk yang ditandai (tarif terisi)."""
    b = t.baris
    b('PPN_HT_HJE', 3, 'Harga jual eceran per unit untuk dasar PPN hasil tembakau', 'Retail selling price per unit for tobacco VAT base', 'Rp/unit', 'ASUMSI', 'TARIF', dim='p', langkah='TAX T-B',
      cat='Harga banderol per unit; kosong untuk produk yang memakai dasar tagihan biasa')
    b('PPN_HT_TARIF', 3, 'Tarif efektif PPN hasil tembakau atas harga jual eceran', 'Effective tobacco VAT rate on retail price', '%', 'ASUMSI', 'TARIF', dim='p', langkah='TAX T-B',
      cat='Penanda produk: terisi berarti dasar PPN keluaran memakai harga jual eceran. Tarif efektif perlu dikonfirmasi ke aturan berlaku')
    b('PPN_HT_SELISIH', 3, 'Selisih dasar PPN hasil tembakau terhadap dasar tagihan', 'Tobacco VAT base minus billing base', 'Rp', 'RUMUS', 'SUBTOTAL',
      'JIKA(KOSONG({E}.PPN_HT_TARIF[p]), L1.0.NOL, ({E}.VOL_JUAL_BP[p,c] * {E}.PPN_HT_HJE[p] * {E}.PPN_HT_TARIF[p] / L1.13.TARIF_PPN - {E}.PDPT_NETO[p,c]) * (L1.0.SATU - {E}.PORSI_INTERNAL[c]))',
      dim='p,c', fsli='Dasar PPN keluaran', cat='Dasar setara = harga jual eceran × tarif efektif ÷ tarif PPN umum, agar L1.13.PPN_KELUARAN menghasilkan PPN efektif; dasar tagihan produk itu dikeluarkan')
    t.suku('DASAR_PPN', 'JUMLAH_p({E}.PPN_HT_SELISIH[p,c])')


def blok_garansi(t):
    """Garansi (E2): dasar unit atau pendapatan, beban ke IF_HPP, saldo ke IF_LIAB_OPS_LAIN, pemakaian aktual."""
    b = t.baris
    b('GARANSI_PCT', 12, 'Garansi sebagai persen pendapatan bersih', 'Warranty as share of net revenue', '%', 'ASUMSI', 'TARIF', dim='p', langkah='ACR F')
    b('GARANSI_UNIT', 12, 'Garansi per unit terjual', 'Warranty per unit sold', 'Rp/unit', 'ASUMSI', 'TARIF', dim='p', langkah='ACR F', cat='Dasar unit; bersama dasar pendapatan, keduanya dijumlah')
    b('GARANSI_PAKAI_PCT', 12, 'Porsi saldo provisi garansi yang dipakai per bulan', 'Share of warranty provision utilised per month', '%', 'ASUMSI', 'TARIF', dim='p', langkah='ACR F')
    b('BEBAN_GARANSI', 12, 'Beban garansi produk', 'Product warranty expense', 'Rp', 'RUMUS', 'ARUS',
      'JUMLAH_c({E}.PDPT_NETO[p,c]) * {E}.GARANSI_PCT[p] + {E}.VOL_JUAL_P[p] * {E}.GARANSI_UNIT[p]', dim='p', sifat='VAR', fsli='Beban pokok penjualan – garansi', akun='K18_BEBAN_GARANSI',
      cat='Garansi bukan biaya persediaan: beban saat jual, ke IF_HPP')
    b('GARANSI_PAKAI', 12, 'Pemakaian provisi garansi (klaim diselesaikan)', 'Warranty provision utilised', 'Rp', 'RUMUS', 'ARUS',
      'AWAL({E}.SALDO_GARANSI[p]) * {E}.GARANSI_PAKAI_PCT[p]', dim='p', fsli='Provisi garansi', akun='K18_PROVISI_GARANSI')
    b('SALDO_GARANSI', 12, 'Saldo provisi garansi', 'Warranty provision balance', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.SALDO_GARANSI[p]) + {E}.BEBAN_GARANSI[p] - {E}.GARANSI_PAKAI[p]', dim='p', fsli='Provisi garansi', akun='K18_PROVISI_GARANSI')
    b('GARANSI_PAKAI_GL', 12, 'Pemakaian provisi garansi menurut buku besar', 'Warranty utilisation per ledger', 'Rp', 'AKTUAL', 'ARUS', dim='p', fsli='Provisi garansi', akun='K18_PROVISI_GARANSI',
      src='Register klaim garansi dan buku besar provisi')
    b('CEK_GARANSI_PAKAI', 12, 'Cek pemakaian garansi model vs buku besar', 'Warranty utilisation model vs ledger check', 'Rp', 'CEK', 'MEMO',
      '{E}.GARANSI_PAKAI[p] - {E}.GARANSI_PAKAI_GL[p]', dim='p', cat='Hanya bulan AKTUAL')
    t.suku('HPP', 'JUMLAH_p({E}.BEBAN_GARANSI[p])')
    t.suku('HPP_VAR', 'JUMLAH_p({E}.BEBAN_GARANSI[p])')
    t.suku('LIAB_OPS_LAIN', 'JUMLAH_p({E}.SALDO_GARANSI[p])')


def blok_pengembangan(t):
    """Kapitalisasi pengembangan (E2): porsi pool SDM keluar dari HPP periode ke aset engine; amortisasi ke IF_HPP dan IF_PENY_LAIN."""
    b = t.baris
    b('PORSI_KAPITAL', 11, 'Porsi pool SDM tidak langsung dan staf pabrik yang dikapitalisasi sebagai pengembangan', 'Share of indirect and factory staff pool capitalised as development',
      '%', 'ASUMSI', 'TARIF', langkah='PAY P-G', cat='Hanya biaya fase pengembangan yang memenuhi kriteria pengakuan aset takberwujud (PSAK 238); kosong berarti seluruh pool SDM menjadi biaya produksi')
    b('MASA_AMORT_PENGEMBANGAN', 11, 'Masa amortisasi aset pengembangan, dalam bulan', 'Development asset amortisation period in months', 'bulan', 'ASUMSI', 'KUANTITAS', langkah='FA FA-D')
    b('KAPITAL_PENGEMBANGAN', 11, 'Biaya pengembangan dikapitalisasi dari pool SDM', 'Development cost capitalised from the labour pool', 'Rp', 'RUMUS', 'ARUS',
      '((L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * {E}.PORSI_BERSAMA) + (L1.9.BIAYA_SDM[k=STAF_PABRIK] * {E}.PORSI_BERSAMA)) * {E}.PORSI_KAPITAL',
      fsli='Aset pengembangan produk', akun='K18_ASET_PENGEMBANGAN',
      cat='Keluar dari POOL_SDM_TL dan POOL_STAF, jadi tidak masuk biaya produk; tidak lewat L1.11 dan tidak berPPN masukan')
    # T-03 (pola A-03): saldo pembuka aset pengembangan diamortisasi selama sisa masanya (kosong = masa amortisasi);
    # masa amortisasi dan sisa masa kosong = tanpa amortisasi (perilaku lama)
    b('SISA_MASA_PENGEMBANGAN_AWAL', 11, 'Sisa masa amortisasi saldo pembuka aset pengembangan, dalam bulan', 'Remaining amortisation period of opening development asset in months',
      'bulan', 'ASUMSI', 'KUANTITAS', langkah='FA FA-D', cat='Kosong berarti sama dengan masa amortisasi aset pengembangan')
    b('MASA_PENGEMBANGAN_AWAL_EF', 11, 'Masa amortisasi saldo pembuka aset pengembangan', 'Opening development asset period used', 'bulan', 'RUMUS', 'KUANTITAS',
      'JIKA(KOSONG({E}.SISA_MASA_PENGEMBANGAN_AWAL), {E}.MASA_AMORT_PENGEMBANGAN, {E}.SISA_MASA_PENGEMBANGAN_AWAL)')
    b('AMORT_PENGEMBANGAN_AWAL', 11, 'Amortisasi saldo pembuka aset pengembangan', 'Opening development asset amortisation', 'Rp', 'RUMUS', 'MEMO',
      'MIN(JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL({E}.SALDO_PENGEMBANGAN), AWAL({E}.SISA_PENGEMBANGAN_AWAL)), JIKA(BULAN_PERTAMA(L1.1.PERIODE), JIKA({E}.MASA_PENGEMBANGAN_AWAL_EF, AWAL({E}.SALDO_PENGEMBANGAN) / {E}.MASA_PENGEMBANGAN_AWAL_EF, L1.0.NOL), AWAL({E}.AMORT_PENGEMBANGAN_AWAL)))',
      fsli='Analisis', cat='Cicilan tetap saldo pembuka dibagi masa, berhenti saat sisa habis; masuk AMORT_PENGEMBANGAN')
    b('SISA_PENGEMBANGAN_AWAL', 11, 'Sisa saldo pembuka aset pengembangan belum diamortisasi', 'Opening development asset remaining', 'Rp', 'RUMUS', 'MEMO',
      'JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL({E}.SALDO_PENGEMBANGAN), AWAL({E}.SISA_PENGEMBANGAN_AWAL)) - {E}.AMORT_PENGEMBANGAN_AWAL', fsli='Analisis')
    b('AMORT_PENGEMBANGAN', 11, 'Amortisasi aset pengembangan', 'Development asset amortisation', 'Rp', 'RUMUS', 'ARUS',
      'JIKA(KOSONG({E}.MASA_AMORT_PENGEMBANGAN), L1.0.NOL, GARIS_LURUS({E}.KAPITAL_PENGEMBANGAN, {E}.MASA_AMORT_PENGEMBANGAN, L1.1.PERIODE)) + {E}.AMORT_PENGEMBANGAN_AWAL',
      fsli='Beban pokok penjualan – amortisasi pengembangan produk', akun='K18_BEBAN_AMORT_PENGEMBANGAN', cat='Ke IF_HPP sebagai beban periode dan ke IF_PENY_LAIN untuk EBITDA')
    b('SALDO_PENGEMBANGAN', 11, 'Saldo aset pengembangan produk', 'Development asset balance', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.SALDO_PENGEMBANGAN) + {E}.KAPITAL_PENGEMBANGAN - {E}.AMORT_PENGEMBANGAN', fsli='Aset pengembangan produk', akun='K18_ASET_PENGEMBANGAN')
    for pool in ('POOL_SDM_TL', 'POOL_STAF'):
        k = t.idx(f'{t.E}.{pool}')
        if k is not None and 'PORSI_KAPITAL' not in t.rows[k]['rumus']:
            t.rows[k]['rumus'] += f' * (L1.0.SATU - {t.E}.PORSI_KAPITAL)'
    t.suku('HPP', '{E}.AMORT_PENGEMBANGAN')
    t.suku('ASET_TETAP_LAIN', '{E}.SALDO_PENGEMBANGAN')
    t.suku('CAPEX_LAIN', '{E}.KAPITAL_PENGEMBANGAN')
    t.suku('PENY_LAIN', '{E}.AMORT_PENGEMBANGAN')
    # kapitalisasi internal bukan pembelian berPPN
    r = t.pastikan_ekspor('DASAR_PPN_MASUKAN')
    if 'KAPITAL_PENGEMBANGAN' not in r['rumus']:
        r['rumus'] = f'{t.E}.IF_CAPEX_LAIN - {t.E}.KAPITAL_PENGEMBANGAN'
        r['catatan'] = 'Kapitalisasi internal dikeluarkan dari dasar PPN masukan'


def blok_kemasan(t):
    """Kemasan beredar (E3): aset dengan penyusutan per putaran, jaminan kemasan sebagai liabilitas. Dimensi baru q."""
    b = t.baris
    b('KEMASAN', 11, 'Jenis kemasan beredar', 'Returnable packaging type', 'daftar', 'DIMENSI', 'TEKS', dim='q', langkah='INV I-C', cat='Botol, krat, dan keg yang kembali ke pabrik; diisi lapis khusus')
    b('KEM_HARGA', 11, 'Harga perolehan per kemasan beredar baru', 'Acquisition cost per new returnable pack', 'Rp/unit', 'ASUMSI', 'TARIF', dim='q', langkah='FA FA-B')
    b('KEM_BELI', 11, 'Kemasan beredar baru dibeli', 'New returnable packs acquired', 'unit', 'ASUMSI', 'KUANTITAS', dim='q', langkah='FA FA-B')
    b('KEM_KELUAR', 11, 'Kemasan keluar bersama produk terjual', 'Packs shipped with products sold', 'unit', 'ASUMSI', 'KUANTITAS', dim='q', langkah='INV I-D')
    b('KEM_KEMBALI_PCT', 11, 'Porsi kemasan di pasar yang kembali per bulan', 'Share of packs in market returned per month', '%', 'ASUMSI', 'TARIF', dim='q', langkah='INV I-E')
    b('KEM_HILANG_PCT', 11, 'Porsi kemasan di pasar yang hilang atau pecah per bulan', 'Share of packs in market lost or broken per month', '%', 'ASUMSI', 'TARIF', dim='q', langkah='INV I-H')
    b('KEM_PUTARAN', 11, 'Jumlah putaran per umur manfaat kemasan', 'Trips per pack useful life', 'putaran', 'ASUMSI', 'KUANTITAS', dim='q', langkah='FA FA-D')
    b('KEM_JAMINAN_UNIT', 12, 'Uang jaminan per kemasan', 'Deposit per pack', 'Rp/unit', 'ASUMSI', 'TARIF', dim='q', langkah='R2C R-D')
    b('KEM_KEMBALI', 11, 'Kemasan kembali dari pasar', 'Packs returned from market', 'unit', 'RUMUS', 'KUANTITAS', 'AWAL({E}.KEM_PASAR[q]) * {E}.KEM_KEMBALI_PCT[q]', dim='q')
    b('KEM_HILANG', 11, 'Kemasan hilang atau pecah', 'Packs lost or broken', 'unit', 'RUMUS', 'KUANTITAS', 'AWAL({E}.KEM_PASAR[q]) * {E}.KEM_HILANG_PCT[q]', dim='q')
    b('KEM_PASAR', 11, 'Kemasan di pasar akhir bulan', 'Packs in market at month end', 'unit', 'RUMUS', 'KUANTITAS',
      'AWAL({E}.KEM_PASAR[q]) + {E}.KEM_KELUAR[q] - {E}.KEM_KEMBALI[q] - {E}.KEM_HILANG[q]', dim='q')
    b('KEM_MILIK', 11, 'Kemasan dimiliki akhir bulan', 'Packs owned at month end', 'unit', 'RUMUS', 'KUANTITAS',
      'AWAL({E}.KEM_MILIK[q]) + {E}.KEM_BELI[q] - {E}.KEM_HILANG[q]', dim='q')
    b('KEM_BELI_RP', 11, 'Nilai kemasan beredar baru', 'Value of new returnable packs', 'Rp', 'RUMUS', 'ARUS', '{E}.KEM_BELI[q] * {E}.KEM_HARGA[q]', dim='q',
      fsli='Kemasan beredar (neto)', akun='K18_KEMASAN_BEREDAR', cat='Ke IF_CAPEX_LAIN, jadi berPPN masukan lewat DASAR_PPN_MASUKAN dan arus kas investasi')
    b('KEM_PENY', 11, 'Penyusutan kemasan beredar per putaran', 'Returnable pack depreciation per trip', 'Rp', 'RUMUS', 'ARUS',
      'JIKA(KOSONG({E}.KEM_PUTARAN[q]), L1.0.NOL, {E}.KEM_KELUAR[q] * {E}.KEM_HARGA[q] / {E}.KEM_PUTARAN[q])', dim='q', sifat='VAR',
      fsli='Beban pokok penjualan – penyusutan kemasan beredar', akun='K18_BEBAN_PENY_KEMASAN', cat='Biaya kemasan dibagi jumlah putaran, dikali kemasan keluar; ke IF_HPP dan IF_PENY_LAIN')
    b('KEM_NBV_UNIT', 11, 'Nilai tercatat neto rata-rata per kemasan', 'Average net book value per pack', 'Rp/unit', 'RUMUS', 'TARIF',
      'JIKA(KOSONG({E}.KEM_HARGA[q]), L1.0.NOL, JIKA(SAMA(AWAL({E}.KEM_MILIK[q]) + {E}.KEM_BELI[q], L1.0.NOL), L1.0.NOL, (AWAL({E}.SALDO_KEMASAN[q]) + {E}.KEM_BELI_RP[q] - {E}.KEM_PENY[q]) / (AWAL({E}.KEM_MILIK[q]) + {E}.KEM_BELI[q])))', dim='q')
    b('KEM_HAPUS_RP', 11, 'Penghapusan kemasan hilang atau pecah', 'Write-off of lost or broken packs', 'Rp', 'RUMUS', 'ARUS', '{E}.KEM_HILANG[q] * {E}.KEM_NBV_UNIT[q]', dim='q',
      fsli='Beban pokok penjualan – penghapusan kemasan beredar', akun='K18_BEBAN_HAPUS_KEMASAN')
    b('SALDO_KEMASAN', 11, 'Saldo kemasan beredar neto', 'Returnable packaging net balance', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.SALDO_KEMASAN[q]) + {E}.KEM_BELI_RP[q] - {E}.KEM_PENY[q] - {E}.KEM_HAPUS_RP[q]', dim='q', fsli='Kemasan beredar (neto)', akun='K18_KEMASAN_BEREDAR')
    b('CEK_KEM_MUTASI', 11, 'Cek saldo kemasan = unit dimiliki × nilai neto rata-rata', 'Returnable packaging roll-forward check', 'Rp', 'CEK', 'MEMO',
      '{E}.SALDO_KEMASAN[q] - {E}.KEM_MILIK[q] * {E}.KEM_NBV_UNIT[q]', dim='q')
    b('JAMINAN_HANGUS', 12, 'Uang jaminan kemasan hilang menjadi pendapatan', 'Forfeited packaging deposits recognised as income', 'Rp', 'RUMUS', 'ARUS',
      '{E}.KEM_HILANG[q] * {E}.KEM_JAMINAN_UNIT[q]', dim='q', fsli='Pendapatan – jaminan kemasan hangus', akun='K18_PDPT_JAMINAN_HANGUS', cat='Ke IF_PL_LAIN')
    b('SALDO_JAMINAN', 12, 'Saldo liabilitas jaminan kemasan', 'Packaging deposit liability', 'Rp', 'RUMUS', 'SALDO',
      'AWAL({E}.SALDO_JAMINAN[q]) + ({E}.KEM_KELUAR[q] - {E}.KEM_KEMBALI[q] - {E}.KEM_HILANG[q]) * {E}.KEM_JAMINAN_UNIT[q]', dim='q',
      fsli='Liabilitas jaminan kemasan', akun='K18_JAMINAN_KEMASAN', cat='Kemasan di pasar × jaminan per unit; ke IF_LIAB_OPS_LAIN')
    b('CEK_JAMINAN_MUTASI', 12, 'Cek saldo jaminan = kemasan di pasar × jaminan per unit', 'Deposit roll-forward check', 'Rp', 'CEK', 'MEMO',
      '{E}.SALDO_JAMINAN[q] - {E}.KEM_PASAR[q] * {E}.KEM_JAMINAN_UNIT[q]', dim='q')
    t.suku('HPP', 'JUMLAH_q({E}.KEM_PENY[q] + {E}.KEM_HAPUS_RP[q])')
    t.suku('HPP_VAR', 'JUMLAH_q({E}.KEM_PENY[q])')
    t.suku('PENY_LAIN', 'JUMLAH_q({E}.KEM_PENY[q] + {E}.KEM_HAPUS_RP[q])')
    t.suku('CAPEX_LAIN', 'JUMLAH_q({E}.KEM_BELI_RP[q])')
    t.suku('ASET_TETAP_LAIN', 'JUMLAH_q({E}.SALDO_KEMASAN[q])')
    t.suku('LIAB_OPS_LAIN', 'JUMLAH_q({E}.SALDO_JAMINAN[q])')
    t.suku('PL_LAIN', 'JUMLAH_q({E}.JAMINAN_HANGUS[q])')


def main():
    for e, blok in (('E2', (blok_pungutan, blok_ppn_ht, blok_nrv, blok_garansi, blok_pengembangan)),
                    ('E3', (blok_pungutan, blok_ppn_ht, blok_nrv, blok_kemasan))):
        if not os.path.exists(os.path.join(BP, f'registry-L2-{e}.csv')):
            print(e, 'tidak ada; dilewati'); continue
        t = Tambal(e)
        for fn in blok: fn(t)
        t.simpan(); print(e, 'ditambal:', ', '.join(f.__name__ for f in blok))
    with open(os.path.join(BP, 'akun-tambahan-K18.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['kunci', 'nama', 'lapis', 'jenis'])
        for k, n, l, j in AKUN_K18: w.writerow([k, n, l, j])


main()
