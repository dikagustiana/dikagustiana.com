"""Susunan workbook PRD-03 (pabrik roti rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E2.

Berkas ini yang dibaca bangun_excel.py. Isinya hanya hal milik paket ini: baris lapis khusus dan tempat menyisipkannya,
nama entitas dan periode, saringan anggota, catatan, register node, dan lembar Ringkasan, Sensitivitas, Register Node.
Lapis umum ada di susunan_umum.py, engine di susunan_e2.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'PABRIK ROTI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - DESEMBER 2027', '2027'
if os.environ.get('VERSI3'): PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD03.'
E = 'L2.E2.'

BARIS = {
 A+'UE_ENERGI': R('L2.E2.ENERGI[p] / L2.E2.VOL_PROD[p]', 'Energi per pak', 'p', satuan='Rp/pak', arus_saldo='TARIF'),
 A+'UE_PROD': R('L2.E2.BIAYA_PROD[p] / L2.E2.VOL_PROD[p]', 'Biaya produksi per pak', 'p', satuan='Rp/pak', arus_saldo='TARIF'),
 A+'UE_HPP': R('L2.E2.HPP[p] / L2.E2.VOL_JUAL_P[p]', 'Beban pokok per pak terjual', 'p', satuan='Rp/pak', arus_saldo='TARIF'),
 A+'UE_MARGIN': R('L3.PRD03.HARGA_NETO_PAK[p] - L1.90.UE_HPP[p]', 'Margin kotor per pak', 'p', satuan='Rp/pak', arus_saldo='TARIF'),
 A+'UE_MARGIN_PCT': R('L1.90.UE_MARGIN[p] / L3.PRD03.HARGA_NETO_PAK[p]', 'Margin kotor', 'p', satuan='%', arus_saldo='TARIF'),
}
BEBAN_JUAL_LAIN = [('RETUR', 'JUMLAH_c(L3.PRD03.BIAYA_RETUR[c])', 'Penanganan retur')]     # masuk rangka laba rugi
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', E+'HARGA', [K+'TRADE_SPEND']),
 ('Asumsi', 'PENJUALAN', E+'KLAIM_PCT', [K+'RETUR_PASAR', K+'BIAYA_RETUR_PAK']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_ORANG_UNIT', [K+'REJECT_OVEN', K+'REJECT_KEMAS']),
 ('Asumsi', 'RESEP', '^', [K + x for x in 'BERAT_PAK OVERWEIGHT SUSUT_MASAK BERAT_ADONAN_BATCH TAKARAN_BATCH TRIM_PCT REWORK_KEMAS OIL_UPTAKE KEMASAN_PAK'.split()]),
 ('Asumsi', 'RESEP', E+'SELISIH_PAKAI', [K+'GAS_UNIT', K+'LISTRIK_UNIT']),
 ('Asumsi', 'STOK', E+'DIO_JADI', [K+'KEDALUWARSA']),
 ('SDM dan Beban', 'BEBAN PENJUALAN', 'L1.8.PROMOSI', [K+'BIAYA_RETUR']),
]
SISIP_BLOK = [  # (sheet, sesudah blok, blok baru)
 ('Produksi', 'KAPASITAS', ('RESEP PER PAK', [K+'PAK_PER_BATCH', K+'RESEP_ADONAN', K+'MINYAK_PAK', K+'GAS_PAK', K+'LISTRIK_PAK'])),
 ('Unit Economics', '^', ('OPERASI', [K+'FAKTOR_REJECT', K+'OEE'])),
 ('Unit Economics', '^', ('PER PAK', [K+'HARGA_NETO_PAK', K+'BAHAN_PAK', K+'UPAH_PAK', A+'UE_ENERGI', K+'OVH_PAK', B(A+'UE_PROD', **T), A+'UE_HPP', B(A+'UE_MARGIN', tebal=1), A+'UE_MARGIN_PCT'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'REWORK'}
SARING = {E+'BIAYA_SHIFT_DASAR': [('oven',)], 'L1.11.CAPEX': [('mesin kemas baru',)], 'L1.12.CAIR': [('kredit investasi',)], 'L1.12.ANGSURAN': [('kredit investasi',)]}
BULANAN = {K+'TRADE_SPEND', K+'RETUR_PASAR'}
FORMAT = {K+'TAKARAN_BATCH': '#,##0.00', K+'BERAT_PAK': '#,##0', K+'BERAT_ADONAN_BATCH': '#,##0'}
TOTAL = {i: 'rumus' for i in [K+'HARGA_NETO_PAK', K+'BAHAN_PAK', K+'UPAH_PAK', K+'OVH_PAK', K+'FAKTOR_REJECT'] + [A+'UE_'+x for x in 'ENERGI PROD HPP MARGIN MARGIN_PCT'.split()]}
TOTAL[K+'OEE'] = ''
LABEL = {
 K+'HARGA_NETO_PAK': 'Harga bersih per pak', K+'OEE': 'Utilisasi oven x hasil bagus', K+'TRADE_SPEND': 'Potongan dagang', K+'RETUR_PASAR': 'Retur', K+'BIAYA_RETUR_PAK': 'Biaya retur per pak',
 K+'SUSUT_MASAK': 'Susut masak', K+'TAKARAN_BATCH': 'Takaran per batch', K+'OIL_UPTAKE': 'Minyak per kg hasil', K+'KEMASAN_PAK': 'Kemasan per pak', E+'RESEP': 'Pemakaian per pak',
 K+'REJECT_OVEN': 'Reject oven', K+'REJECT_KEMAS': 'Reject kemas', K+'KEDALUWARSA': 'Barang jadi kedaluwarsa',
}

# ---------- gabung tiga lapis menjadi nama yang dibaca bangun_excel.py
_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E2.PENDAPATAN, E2.BEBAN_POKOK, E2.PERSEDIAAN, BEBAN_JUAL_LAIN)))
_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E2, _khusus))

CATATAN = [
 'Semua nilai uang dalam rupiah penuh.',
 'Data rekaan. Januari-Maret dari back test PRD-03, kecuali overhead pabrik yang dipecah menjadi bagian dasar dan tarif per jam mesin.',
 'April-Desember asumsi tambahan, belum punya kunci hitung tangan.',
 'Isi hanya sel kuning di sheet Asumsi.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya dan boleh ditimpa.',
 'Target stok Desember memakai volume Desember.',
 'Shift cadangan oven dan biayanya angka rekaan.',
 'Sensitivitas dan tangga kapasitas angka mati dari mesin pada skenario dasar.',
 'Volume tidak bereaksi terhadap harga, potongan, atau hari piutang.',
 'Listrik, air, dan pemeliharaan mesin pabrik punya bagian yang mengikuti jam mesin. Tarif per jam mesin angka rekaan.',
 'Bagian dasar overhead dan pool lain tetap jumlah per bulan, tidak mengikuti volume.',
 'Pemilik di Register Node adalah peran usulan.',
 'Revaluasi valas, penyisihan NRV, dan PPh final tidak dimodelkan.',
 'Kelompok aset, basis upah, dan basis alokasi tidak bisa diubah dari Asumsi.',
 'Utang bank belum dipisah jangka pendek dan jangka panjang.',
]
# (node, id, rincian, sifat, pemilik keputusan, kunci sensitivitas)
NODE = [
 ('Volume penjualan', 'L2.E2.VOL_JUAL', 'produk, kanal, bulan', 'Taksiran', 'Kepala penjualan', 'vol'),
 ('Harga jual daftar', 'L2.E2.HARGA', 'produk, kanal, bulan', 'Tuas', 'Kepala penjualan', 'harga'),
 ('Potongan dagang', 'L3.PRD03.TRADE_SPEND', 'kanal, bulan', 'Tuas', 'Kepala penjualan', 'potongan'),
 ('Retur', 'L3.PRD03.RETUR_PASAR', 'produk, kanal, bulan', 'Taksiran', 'Kepala penjualan', 'retur'),
 ('Harga beli bahan', 'L2.E2.HARGA_LOKAL', 'bahan, bulan', 'Taksiran', 'Kepala pembelian', 'bahan'),
 ('Reject oven', 'L3.PRD03.REJECT_OVEN', 'produk', 'Taksiran', 'Kepala produksi', 'reject'),
 ('Jam mesin per unit', 'L2.E2.JAM_MESIN_UNIT', 'produk, stasiun', 'Taksiran', 'Kepala produksi', 'jam_oven'),
 ('Shift cadangan', 'L2.E2.SHIFT_CADANGAN', 'stasiun', 'Tuas', 'Kepala produksi', None),
 ('Biaya per shift tambahan', 'L2.E2.BIAYA_SHIFT_DASAR', 'stasiun', 'Taksiran', 'Kepala SDM', None),
 ('Karyawan bulanan', 'L1.9.HC_DASAR', 'kelompok, bulan', 'Tuas', 'Kepala SDM', None),
 ('Gaji pokok', 'L1.9.GAJI_POKOK', 'kelompok', 'Tuas', 'Kepala SDM', 'upah'),
 ('Overhead pabrik tunai', 'L2.E2.POOL_LISTRIK_DASAR', 'pool', 'Taksiran', 'Kepala produksi', 'overhead'),
 ('Tarif overhead per jam mesin', 'L2.E2.POOL_LISTRIK_TARIF', 'pool', 'Taksiran', 'Kepala produksi', None),
 ('Harga energi', 'L2.E2.HARGA_ENERGI', 'jenis energi, bulan', 'Taksiran', 'Kepala pembelian', 'energi'),
 ('Barang jadi kedaluwarsa', 'L3.PRD03.KEDALUWARSA', 'produk', 'Taksiran', 'Kepala gudang', 'kedaluwarsa'),
 ('Hari stok barang jadi', 'L2.E2.DIO_JADI', 'produk', 'Tuas', 'Kepala produksi', 'dio'),
 ('Hari piutang', 'L1.14.DSO', 'kanal, bulan', 'Tuas', 'Kepala penjualan', 'dso'),
 ('Hari utang bahan', 'L1.14.DPO_BAHAN', 'bulan', 'Tuas', 'Kepala pembelian', 'dpo'),
 ('Pembayaran capex', 'L1.11.CAPEX', 'aset, bulan', 'Tuas', 'Direksi', None),
 ('Plafon rekening koran', 'L1.12.PLAFON', 'fasilitas', 'Tuas', 'Treasuri', None),
 ('Saldo kas minimum', 'L1.12.KAS_MIN', '', 'Tuas', 'Treasuri', None),
 ('Dividen', 'L1.13.DIVIDEN', 'bulan', 'Tuas', 'Direksi', None),
 ('Inflasi bulanan', 'L1.1.INFLASI', 'bulan', 'Luar', 'Tidak ada', 'inflasi'),
 ('Kenaikan upah', 'L1.1.NAIK_UPAH', 'bulan', 'Luar', 'Tidak ada', None),
 ('Tarif PPh badan', 'L1.13.TARIF_PPH', '', 'Luar', 'Tidak ada', None),
 ('Utilisasi shift dasar', 'L2.E2.UTILISASI', 'stasiun, bulan', 'Hasil', 'Kepala produksi', None),
 ('Shift tambahan dibuka', 'L2.E2.SHIFT_AKTIF', 'stasiun, bulan', 'Hasil', 'Kepala produksi', None),
 ('Alokasi overhead ke produk', 'L2.E2.ALOKASI', 'pool, produk, bulan', 'Hasil', 'Keuangan', None),
 ('Upah langsung per produk', 'L2.E2.UPAH_PRODUK', 'produk, bulan', 'Hasil', 'Keuangan', None),
 ('Beban pokok per produk', 'L2.E2.HPP', 'produk, bulan', 'Hasil', 'Kepala produksi', None),
 ('EBITDA', 'L1.15.EBITDA', 'bulan', 'Hasil', 'Direksi', None),
 ('Arus kas operasi', 'L1.15.AK_OPERASI', 'bulan', 'Hasil', 'Treasuri', None),
 ('Kas akhir', 'L1.15.KAS', 'bulan', 'Hasil', 'Treasuri', None),
]
PEMILIK_SENS = {k: p for _, _, _, _, p, k in NODE if k}
URUTAN = ['Ringkasan', 'Asumsi', 'Penjualan', 'Produksi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas',
          'Unit Economics', 'Sensitivitas', 'Register Node', 'Cek', 'Catatan']




def SELESAI(wb, peta, g):
    import json
    from openpyxl.styles import Border, Alignment
    CT, C0, N, RPF, PCT = g['CT'], g['C0'], g['N'], g['RPF'], g['PCT']
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    L, merah, sel, baris, rentang, lembar, kepala, isi = a.L, a.merah, a.sel, a.baris, a.rentang, a.lembar, a.kepala, a.isi
    rcek = U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-03 fase 6, mesin hitung berdimensi')
    if os.environ.get('VERSI3'): return
    S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sens12.json')))
    drv = {d['kunci']: d for d in S['driver']}

    # ---------- Sensitivitas
    ws = lembar('Sensitivitas', 'SENSITIVITAS DAN AMBANG KAPASITAS', None, [30, 16, 22, 16, 16, 20, 20, 22])
    ws.cell(6, 1, 'PER DRIVER').font = g['TEBAL']
    kepala(ws, 4, ['Uraian', 'Perubahan', 'EBITDA', 'Laba bersih', 'Kas akhir', 'Utilisasi oven', 'Pemilik'], kanan=(3, 4, 5, 6))
    r = 7
    for d in sorted(S['driver'], key=lambda z: -abs(z['d_ebitda'])):
        isi(ws, r, [d['nama'], d['ubah'], round(d['d_ebitda']), round(d['d_laba']), round(d['d_kas']), d['util'], PEMILIK_SENS.get(d['kunci'], '')], {3: RPF, 4: RPF, 5: RPF, 6: PCT}); r += 1
    r += 1; ws.cell(r, 1, 'TANGGA KAPASITAS OVEN').font = g['TEBAL']; r += 1
    kepala(ws, r, ['Kenaikan volume', 'Utilisasi oven', 'Bulan shift tambahan', 'Biaya shift', 'EBITDA', 'EBITDA tanpa ambang', 'Selisih', 'Beban pokok per pak'], kanan=(2, 3, 4, 5, 6, 7, 8)); r += 1
    for x in S['tangga']:
        isi(ws, r, [x['vol'], x['util'], x['bulan_shift'], round(x['biaya_shift']), round(x['ebitda']), round(x['ebitda_tanpa']), f'=E{r}-F{r}', round(x['hpp_pak'])],
            {1: '0%;(0%);"-"', 2: PCT, 3: '0;(0);"-"', 4: RPF, 5: RPF, 6: RPF, 7: RPF, 8: RPF}); ws.cell(r, 1).alignment = Alignment(horizontal='left'); r += 1
    r += 1; ws.cell(r, 1, 'INTERAKSI HARGA DAN VOLUME').font = g['TEBAL']; r += 1
    kepala(ws, r, ['Pendapatan', 'Perubahan', 'Selisih'], kanan=(3,)); r += 1; r1 = r
    it = S['interaksi']
    for lab, u, v in [('Volume', '+5%', round(it['vol'])), ('Harga jual', '-2%', round(it['harga'])), ('Interaksi', '', None), ('Gabungan', '', round(it['gabung']))]:
        isi(ws, r, [lab, u, v if v is not None else f'=C{r + 1}-C{r - 2}-C{r - 1}'], {3: RPF}, tebal=lab == 'Gabungan'); r += 1
    for j in range(1, 4): ws.cell(r - 1, j).border = Border(top=g['TIPIS'])
    ws.cell(r + 1, 1, 'Sumber: mesin hitung, skenario dasar, shift cadangan oven sesuai Asumsi').font = g['BIASA']
    penuh = next((x['vol'] for x in S['tangga'] if x['bulan_shift'] > 0), None)

    # ---------- Register node
    ws = lembar('Register Node', 'REGISTER NODE MATERIAL', None, [28, 22, 11, 10, 11, 18, 26, 16, 22, 30, 20, 26])
    kepala(ws, 4, ['Node', 'Rincian', 'Satuan', 'Sifat', 'Jenis link', 'Pemilik', 'Pelaku di flowchart', 'Langkah', 'Sumber data', 'Pos laporan', 'Sensitivitas EBITDA', 'Kode'], kanan=(11,))
    r = 6; sebelum = None; KEL = {'Tuas': 'TUAS DAN TAKSIRAN', 'Taksiran': 'TUAS DAN TAKSIRAN', 'Luar': 'VARIABEL LUAR', 'Hasil': 'HASIL'}
    for nama, i, rinci, sifat, pem, ks in NODE:
        if KEL[sifat] != sebelum:
            r += 1 if sebelum else 0; ws.cell(r, 1, KEL[sifat]).font = g['TEBAL']; r += 1; sebelum = KEL[sifat]
        x = g['ROWS'][i]
        pos = (x.get('akun_penampung') or '').replace('TB:', '') or x.get('fsli') or ''
        isi(ws, r, [nama, rinci, x['satuan'], sifat, (x.get('jenis_link') or '').capitalize() or None, pem, x.get('pemilik') or None, x.get('langkah') or None,
                    x.get('sumber_aktual') or None, pos.replace('\u2013', '-') or None, round(drv[ks]['d_ebitda']) if ks else None, i], {11: RPF})
        ws.cell(r, 12).font = g['KECIL']; r += 1
    ws.cell(r + 1, 1, 'Sumber: registry PRD-03, sensitivitas dari sheet Sensitivitas').font = g['BIASA']

    # ---------- Ringkasan
    ws = lembar('Ringkasan', 'RINGKASAN', None, [30, 18, 12, 20, 16, 14, 16, 26])
    kepala(ws, 4, ['Uraian', TOTAL_TEKS, 'Satuan'], kanan=(2,)); ws.cell(6, 1, 'RENCANA').font = g['TEBAL']
    util, sh = baris('L2.E2.UTILISASI|s=oven'), baris('L2.E2.SHIFT_AKTIF|s=oven')
    rk, vol = baris('L1.12.PINJAMAN|f=rekening koran'), rentang('L2.E2.VOL_JUAL_P')
    R1 = [('Pendapatan bersih', '=' + sel('L1.15.PENDAPATAN|'), 'Rp', RPF), ('EBITDA', '=' + sel('L1.15.EBITDA|'), 'Rp', RPF), ('Laba bersih', '=' + sel('L1.15.LABA_BERSIH|'), 'Rp', RPF),
          ('Arus kas operasi', '=' + sel('L1.15.AK_OPERASI|'), 'Rp', RPF), ('Kas akhir', '=' + sel('L1.90.K_AKHIR|'), 'Rp', RPF),
          ('Utilisasi oven tertinggi', f'=MAX({util})', '%', PCT), ('Bulan dengan shift tambahan', f'=COUNTIF({sh},">0")', 'bulan', '0;(0);"-"'),
          ('Biaya shift tambahan', '=' + sel('L2.E2.BIAYA_SHIFT|s=oven'), 'Rp', RPF), ('Rekening koran tertinggi', f'=MAX({rk})', 'Rp', RPF),
          ('Sisa plafon terendah', f'={sel("L1.12.PLAFON|f=rekening koran")}-MAX({rk})', 'Rp', RPF), ('Jumlah cek', f'=Cek!D{rcek}', '', RPF)]
    r = 7
    for lab, f, sat, nf in R1:
        isi(ws, r, [lab, f, sat], {2: nf}); r += 1
    merah(ws, f'B{r - 1}'); r += 1
    ws.cell(r, 1, 'DRIVER PEMBALIK').font = g['TEBAL']; r += 1
    kepala(ws, r, ['Driver', 'Rencana ' + TOTAL_TEKS, 'Satuan', 'Pemilik', 'EBITDA', 'Perubahan', 'Kas akhir', 'Ket.'], kanan=(2, 5, 7)); r += 1
    kotor, disk, ret = rentang('L2.E2.PDPT_KOTOR'), rentang('L2.E2.DISKON'), rentang('L2.E2.RETUR')
    R2 = [('Volume penjualan', f'=SUM({vol})', 'pak', RPF, 'vol', f'oven penuh di +{penuh:.0%}' if penuh else ''),
          ('Harga bersih per pak', f'=SUM({rentang("L1.90.PDPT")})/SUM({vol})', 'Rp/pak', RPF, 'harga', 'volume dianggap tetap'),
          ('Potongan dagang', f'=SUM({disk})/SUM({kotor})', '%', PCT, 'potongan', 'volume dianggap tetap'),
          ('Retur', f'=SUM({ret})/(SUM({kotor})-SUM({disk}))', '%', PCT, 'retur', ''),
          ('Biaya SDM', f'=SUM({rentang("L1.9.BIAYA_SDM")})', 'Rp', RPF, 'upah', ''),
          ('Pembelian bahan', f'=SUM({rentang("L2.E2.BELI_RP")})', 'Rp', RPF, 'bahan', ''),
          ('Hari piutang ritel', '=' + sel('L1.14.DSO|c=ritel modern', C0), 'hari', RPF, 'dso', 'makan kas, bukan laba'),
          ('Jam mesin oven per unit', None, 'jam/unit', None, 'jam_oven', 'penentu ambang shift')]
    for lab, f, sat, nf, ks, ket in R2:
        d = drv[ks]
        isi(ws, r, [lab, f, sat, PEMILIK_SENS[ks], round(d['d_ebitda']), d['ubah'], round(d['d_kas']), ket or None], {2: nf, 5: RPF, 7: RPF}); r += 1
    ws.cell(r + 1, 1, 'Sumber: sheet laporan dan Sensitivitas').font = g['BIASA']
    for n in ('Sensitivitas', 'Register Node', 'Ringkasan'): wb[n].print_area = f'A1:{L(wb[n].max_column)}{wb[n].max_row}'
    wb._sheets = [wb[n] for n in URUTAN]; wb.active = 0
