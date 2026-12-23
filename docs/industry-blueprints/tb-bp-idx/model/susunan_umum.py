"""Susunan workbook, bagian LAPIS UMUM: berlaku untuk semua paket, tidak menyebut engine atau lapis khusus.

Isi: baris laporan dan sheet yang hanya bersumber dari lapis umum (SDM, beban, aset tetap, sewa, pinjaman, modal kerja,
pajak), rangka tiga laporan, penggabung susunan, dan alat penulis lembar tambahan.

Tiga laporan butuh baris dari engine (pendapatan, beban pokok, persediaan) dan kadang dari lapis khusus (beban penjualan
tambahan). Baris itu masuk lewat `rangka(...)`, sehingga rumus jumlahnya disusun di sini dan engine cukup menyebut barisnya.

Susunan satu paket = `gabung(UMUM, ENGINE, KHUSUS)`. Tiap lapis boleh punya:
  BARIS        {id: dict}         baris tambahan atau pengganti rumus
  BLOK         {sheet: [(judul, [id...])]}
  SISIP        [(sheet, judul, sesudah, [id...])]   menyisipkan baris ke blok lapis di bawahnya; sesudah '^' = di awal, None = di akhir
  SISIP_BLOK   [(sheet, sesudah_judul, (judul, [id...]))]   menyisipkan blok baru; sesudah_judul '^' = di awal
  URUT_SHEET, URUT_BLOK {sheet: [judul...]}        urutan akhir; lapis yang lebih khusus menang
  SATUKAN, LEBUR, TANGGAL, HIDUP, SARING, BULANAN, FORMAT, TOTAL, LABEL, BUKA_TETAP, KOLD, NAMA, JUDUL, JUDUL_BLOK
"""
T, G = dict(tebal=1, garis=1), dict(tebal=1, garis=2, spasi=1)
B = lambda i, label=None, **k: (i, dict(k, **({'label': label} if label else {})))
def R(rumus, label, dim='', **k): return dict(rumus=rumus, label_id=label, dimensi=dim, **k)
A = 'L1.90.'          # baris laporan
C = 'L1.91.'          # baris cek workbook
SW = lambda *ids: ['AWAL:' + i for i in ids]
idb = lambda q: q if isinstance(q, str) else q[0]

BARIS = {
 'L1.1.IDX_INFL': dict(rumus='AWAL(L1.1.IDX_INFL) * (L1.0.SATU + L1.1.INFLASI)'),
 'L1.1.IDX_UPAH': dict(rumus='AWAL(L1.1.IDX_UPAH) * (L1.0.SATU + L1.1.NAIK_UPAH)'),
 'L1.11.HARGA': dict(rumus='AWAL(L1.11.HARGA[a]) + L1.11.RIL[a] - L1.11.HARGA_LEPAS[a]'),
 'L1.11.AKUM': dict(rumus='AWAL(L1.11.AKUM[a]) + L1.11.PENY[a] - L1.11.AKUM_LEPAS[a]'),
 'L1.12.PREPAID_AMORT_AWAL': dict(rumus='MIN(AWAL(L1.12.PREPAID_SISA_AWAL), PEMBUKA(L1.12.PREPAID_SALDO) / L1.12.MASA_AWAL_EF)'),
 'L1.12.PREPAID_SISA_AWAL': dict(rumus='AWAL(L1.12.PREPAID_SISA_AWAL) - L1.12.PREPAID_AMORT_AWAL', arus_saldo='SALDO'),
 'L1.12.KAS_SEBELUM_REVOLVER': dict(rumus='AWAL(L1.15.KAS) + L1.15.AK_OPERASI + L1.15.AK_INVESTASI + L1.15.AK_PENDANAAN_DASAR'),
 C+'NERACA': R('BULAT(ABS(L1.15.TOTAL_ASET - L1.90.N_LE))', 'Cek neraca', tipe='CEK'),
 C+'PENY': R('BULAT(ABS(JUMLAH_a(L1.11.PENY[a]) - JUMLAH_u(L1.11.PENY_TUJUAN[u])))', 'Cek penyusutan', tipe='CEK'),
 C+'KASMIN': R('BULAT(MAKS(L1.12.KAS_MIN - L1.15.KAS, L1.0.NOL))', 'Kas di bawah minimum', tipe='CEK'),
}

# ---------- rangka tiga laporan
JUAL = [('KIRIM', 'JUMLAH_c(L1.8.KIRIM[c])', 'Pengiriman'), ('KOMISI', 'JUMLAH_c(L1.8.KOMISI[c])', 'Komisi'), ('PROMOSI', 'L1.8.PROMOSI', 'Promosi dan iklan'),
        ('LISTING', 'JUMLAH_c(L1.8.LISTING[c])', 'Listing'), ('SDM_JUAL', 'L1.8.SDM_JUAL', 'SDM penjualan'), ('PENY_JUAL', 'L1.8.PENY_JUAL', 'Penyusutan aset penjualan'),
        ('CKPN', 'L1.14.CKPN_BEBAN', 'Kerugian piutang')]
UMUM = [('SEWA', 'JUMLAH_d(L1.10.SEWA_KANTOR[d])', 'Sewa kantor'), ('PROF', 'JUMLAH_d(L1.10.PROFESIONAL[d])', 'Jasa profesional'), ('ATK', 'JUMLAH_d(L1.10.ATK[d])', 'Alat tulis dan cetakan'),
        ('SDM_UMUM', 'L1.10.SDM_UMUM', 'SDM kantor'), ('PENY_UMUM', 'L1.10.PENY_UMUM', 'Penyusutan aset kantor'), ('IMBALAN', 'L1.9.IMBALAN_KERJA', 'Imbalan kerja'),
        ('PREPAID', 'L1.12.PREPAID_AMORT', 'Amortisasi biaya dibayar di muka')]
LIAB = [('UBAHAN', 'L1.14.UTANG_BAHAN', 'Utang usaha bahan'), ('ULAIN', 'L1.14.UTANG_LAIN', 'Utang usaha lain'), ('AKRUAL', 'L1.12.AKRUAL', 'Beban akrual'),
        ('GAJI', 'JUMLAH_k(L1.9.UTANG_GAJI[k]) + JUMLAH_k(L1.9.UTANG_BPJS[k])', 'Utang gaji dan BPJS'), ('THR', 'JUMLAH_k(L1.9.UTANG_THR[k]) + JUMLAH_k(L1.9.UTANG_BONUS[k])', 'Utang THR dan bonus'),
        ('PPN', 'L1.13.SALDO_PPN', 'Utang PPN'), ('PPH', 'L1.13.UTANG_PPH', 'Utang PPh badan'), ('IMBALAN', 'L1.9.LIAB_IMBALAN', 'Liabilitas imbalan kerja')]


def rangka(pendapatan, beban_pokok, persediaan, beban_jual_lain=()):
    """Baris dan blok Laba Rugi, Neraca, dan Arus Kas.
    pendapatan, beban_pokok: [(kode, rumus, label, dimensi)] dari engine; persediaan: [(kode, rumus, label)] dari engine;
    beban_jual_lain: [(kode, rumus, label)] dari lapis khusus. Kode menjadi id L1.90.<kode>."""
    jml = lambda baris: ' + '.join(f'JUMLAH_{d}({A}{k}[{d}])' if d else A + k for k, _, _, d in baris)
    jual = JUAL + list(beban_jual_lain); sedia = [k for k, _, _ in persediaan]
    b = {}
    for k, rm, lab, d in pendapatan: b[A + k] = R(rm, lab, d)
    b['L1.15.PENDAPATAN'] = dict(rumus=jml(pendapatan))
    for k, rm, lab, d in beban_pokok: b[A + k] = R(rm, lab, d)
    b['L1.15.HPP'] = dict(rumus=jml(beban_pokok))
    for k, rm, lab in jual: b[A + k] = R(rm, lab)
    b['L1.15.BEBAN_JUAL'] = dict(rumus=' + '.join(A + k for k, _, _ in jual))
    for k, rm, lab in UMUM: b[A + k] = R(rm, lab)
    b['L1.15.BEBAN_UMUM'] = dict(rumus=' + '.join(A + k for k, _, _ in UMUM))
    b.update({
     A+'LABA_ASET': R('JUMLAH_a(L1.11.LABA_JUAL[a])', 'Laba penjualan aset tetap'),
     A+'LAIN': R('L1.15.LAIN_LAIN', 'Lain-lain'),
     'L1.15.EBIT': dict(rumus='L1.15.LABA_KOTOR - L1.15.BEBAN_JUAL - L1.15.BEBAN_UMUM + L1.90.LABA_ASET + L1.90.LAIN'),
     A+'BUNGA': R('JUMLAH_f(L1.12.BUNGA[f])', 'Bunga pinjaman'),
     A+'BUNGA_SEWA': R('JUMLAH_l(L1.12.BUNGA_SEWA[l])', 'Bunga liabilitas sewa'),
     A+'JASA_GIRO': R('L1.15.PDPT_BUNGA', 'Pendapatan bunga'),
     'L1.15.LSP': dict(rumus='L1.15.EBIT - L1.90.BUNGA - L1.90.BUNGA_SEWA + L1.90.JASA_GIRO'),
     A+'PPH': R('L1.13.PPH', 'PPh badan'),
     'L1.15.LABA_BERSIH': dict(rumus='L1.15.LSP - L1.90.PPH'),
     A+'M_KOTOR': R('L1.15.LABA_KOTOR / L1.15.PENDAPATAN', 'Margin laba kotor', satuan='%', arus_saldo='MEMO'),
     A+'M_EBITDA': R('L1.15.EBITDA / L1.15.PENDAPATAN', 'Margin EBITDA', satuan='%', arus_saldo='MEMO'),
     A+'M_BERSIH': R('L1.15.LABA_BERSIH / L1.15.PENDAPATAN', 'Margin laba bersih', satuan='%', arus_saldo='MEMO'),
     # neraca
     A+'N_PIUTANG': R('JUMLAH_c(L1.14.PIUTANG[c]) - JUMLAH_c(L1.14.CKPN_SALDO[c])', 'Piutang usaha neto'),
    })
    for k, rm, lab in persediaan: b[A + k] = R(rm, lab)
    b.update({
     A+'N_MUKA': R('L1.12.PREPAID_SALDO', 'Biaya dibayar di muka'),
     A+'N_LANCAR': R(' + '.join(['L1.15.KAS', A + 'N_PIUTANG'] + [A + k for k in sedia] + [A + 'N_MUKA']), 'Jumlah aset lancar'),
     A+'N_HARGA': R('JUMLAH_a(L1.11.HARGA[a])', 'Aset tetap, harga perolehan'),
     A+'N_AKUM': R('L1.0.NOL - JUMLAH_a(L1.11.AKUM[a])', 'Akumulasi penyusutan'),
     A+'N_ADP': R('JUMLAH_a(L1.11.ADP[a])', 'Aset dalam penyelesaian'),
     A+'N_ROU': R('JUMLAH_l(L1.12.ROU[l])', 'Aset hak guna'),
     A+'N_TAKLANCAR': R('L1.90.N_HARGA + L1.90.N_AKUM + L1.90.N_ADP + L1.90.N_ROU', 'Jumlah aset tidak lancar'),
     'L1.15.TOTAL_ASET': dict(rumus='L1.90.N_LANCAR + L1.90.N_TAKLANCAR'),
    })
    for k, rm, lab in LIAB: b[A + 'N_' + k] = R(rm, lab)
    b.update({
     A+'N_PINJAMAN': R('L1.12.PINJAMAN[f]', 'Utang bank', 'f'),
     A+'N_SEWA': R('JUMLAH_l(L1.12.LIAB_SEWA[l])', 'Liabilitas sewa'),
     'L1.15.TOTAL_LIAB': dict(rumus=' + '.join([A + 'N_' + k for k, _, _ in LIAB] + ['JUMLAH_f(L1.90.N_PINJAMAN[f])', A + 'N_SEWA'])),
     'L1.15.EKUITAS': dict(rumus='L1.13.MODAL + L1.13.SALDO_LABA'),
     A+'N_LE': R('L1.15.TOTAL_LIAB + L1.15.EKUITAS', 'JUMLAH LIABILITAS DAN EKUITAS'),
     # arus kas
     A+'K_LABA': R('L1.15.LABA_BERSIH', 'Laba bersih'),
     A+'K_PENY': R('L1.15.PENY_TOTAL', 'Penyusutan'),
     A+'K_LABA_ASET': R('L1.0.NOL - L1.90.LABA_ASET', 'Laba penjualan aset tetap'),
     A+'K_PIUTANG': R('AWAL(L1.90.N_PIUTANG) - L1.90.N_PIUTANG', 'Piutang usaha neto'),
     A+'K_SEDIA': R('(' + ' + '.join(f'AWAL({A}{k})' for k in sedia) + ') - (' + ' + '.join(A + k for k in sedia) + ')', 'Persediaan'),
     A+'K_MUKA': R('AWAL(L1.90.N_MUKA) - L1.90.N_MUKA', 'Biaya dibayar di muka'),
    })
    for k, _, lab in LIAB: b[A + 'K_' + k] = R(f'L1.90.N_{k} - AWAL(L1.90.N_{k})', lab)
    operasi = ['LABA', 'PENY', 'LABA_ASET', 'PIUTANG', 'SEDIA', 'MUKA'] + [k for k, _, _ in LIAB]
    b.update({
     'L1.15.AK_OPERASI': dict(rumus=' + '.join(A + 'K_' + x for x in operasi)),
     A+'K_CAPEX': R('L1.0.NOL - JUMLAH_a(L1.11.CAPEX[a])', 'Pembelian aset tetap'),
     A+'K_LEPAS': R('JUMLAH_a(L1.11.KAS_LEPAS[a])', 'Hasil penjualan aset tetap'),
     'L1.15.AK_INVESTASI': dict(rumus='L1.90.K_CAPEX + L1.90.K_LEPAS'),
     A+'K_CAIR': R('JUMLAH_f(L1.12.CAIR[f])', 'Pencairan pinjaman'),
     A+'K_ANGSUR': R('L1.0.NOL - JUMLAH_f(L1.12.ANGSURAN[f])', 'Angsuran pokok pinjaman'),
     A+'K_SEWA': R('L1.0.NOL - JUMLAH_l(L1.12.POKOK_SEWA[l])', 'Pembayaran pokok sewa'),
     A+'K_MODAL': R('L1.13.SETOR_MODAL', 'Setoran modal'),
     A+'K_DIVIDEN': R('L1.0.NOL - L1.13.DIVIDEN', 'Dividen'),
     'L1.15.AK_PENDANAAN_DASAR': dict(rumus='L1.90.K_CAIR + L1.90.K_ANGSUR + L1.90.K_SEWA + L1.90.K_MODAL + L1.90.K_DIVIDEN'),
     A+'K_RK': R('JUMLAH_f(L1.12.REVOLVER[f])', 'Rekening koran, neto'),
     'L1.15.AK_PENDANAAN': dict(rumus='L1.90.K_CAIR + L1.90.K_ANGSUR + L1.90.K_SEWA + L1.90.K_MODAL + L1.90.K_DIVIDEN + L1.90.K_RK'),
     A+'K_AWAL': R('AWAL(L1.15.KAS)', 'Kas awal'),
     A+'K_AKHIR': R('L1.90.K_AWAL + L1.15.ARUS_KAS_BERSIH', 'Kas akhir', arus_saldo='SALDO'),
     'L1.15.KAS': dict(rumus='L1.90.K_AKHIR', arus_saldo='SALDO'),
    })
    blok = {
     'Laba Rugi': [
      (None, [A + k for k, _, _, _ in pendapatan] + [B('L1.15.PENDAPATAN', **T)]),
      (None, [A + k for k, _, _, _ in beban_pokok] + [B('L1.15.HPP', **T)]),
      (None, [B('L1.15.LABA_KOTOR', **T)]),
      ('BEBAN PENJUALAN', [A + k for k, _, _ in jual] + [B('L1.15.BEBAN_JUAL', 'Jumlah beban penjualan', **T)]),
      ('BEBAN UMUM DAN ADMINISTRASI', [A + k for k, _, _ in UMUM] + [B('L1.15.BEBAN_UMUM', 'Jumlah beban umum', **T)]),
      ('PENDAPATAN LAIN', [A+'LABA_ASET', A+'LAIN', B('L1.15.EBIT', **T)]),
      ('KEUANGAN', [A+'BUNGA', A+'BUNGA_SEWA', A+'JASA_GIRO', B('L1.15.LSP', **T), A+'PPH', B('L1.15.LABA_BERSIH', 'LABA BERSIH', **G)]),
      ('RASIO', ['L1.15.PENY_TOTAL', B('L1.15.EBITDA', 'EBITDA'), A+'M_KOTOR', A+'M_EBITDA', A+'M_BERSIH']),
     ],
     'Neraca': [
      ('ASET', ['L1.15.KAS', A+'N_PIUTANG'] + [A + k for k in sedia] + [A+'N_MUKA', B(A+'N_LANCAR', **T)] + [A+'N_'+x for x in 'HARGA AKUM ADP ROU'.split()] + [B(A+'N_TAKLANCAR', **T), B('L1.15.TOTAL_ASET', 'JUMLAH ASET', **G)]),
      ('LIABILITAS', [A + 'N_' + k for k, _, _ in LIAB] + [A+'N_PINJAMAN', A+'N_SEWA', B('L1.15.TOTAL_LIAB', **T)]),
      ('EKUITAS', ['L1.13.MODAL', 'L1.13.SALDO_LABA', B('L1.15.EKUITAS', 'Jumlah ekuitas', **T), B(A+'N_LE', **G)]),
      (None, [C+'NERACA']),
     ],
     'Arus Kas': [
      ('OPERASI', [A + 'K_' + x for x in operasi] + [B('L1.15.AK_OPERASI', **T)]),
      ('INVESTASI', [A+'K_CAPEX', A+'K_LEPAS', B('L1.15.AK_INVESTASI', **T)]),
      ('PENDANAAN', [A+'K_'+x for x in 'CAIR ANGSUR SEWA MODAL DIVIDEN'.split()] + [A+'K_RK', B('L1.15.AK_PENDANAAN', **T)]),
      (None, [B('L1.15.ARUS_KAS_BERSIH', 'Kenaikan (penurunan) kas', tebal=1), A+'K_AWAL', B(A+'K_AKHIR', 'KAS AKHIR', **G)]),
     ],
    }
    return b, blok


# ---------- sheet dan blok lapis umum
SK = ['L1.17.SKEN_' + x for x in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')]
BLOK = {
 'Asumsi': [
  ('SKENARIO', SK),
  ('KALENDER DAN INDEKS', ['L1.1.HARI_LIBUR', 'L1.1.INFLASI', 'L1.1.NAIK_UPAH']),
  ('SDM', ['L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.LEMBUR_PCT', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.FAKTOR_THR', 'L1.9.BULAN_THR', 'L1.9.FAKTOR_BONUS', 'L1.9.BULAN_BONUS',
           'L1.9.TARIF_KES', 'L1.9.BATAS_KES', 'L1.9.TARIF_JHT', 'L1.9.TARIF_JKK', 'L1.9.TARIF_JKM', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP', 'L1.9.IMBALAN_KERJA', 'L1.9.BAYAR_PESANGON']),
  ('BEBAN JUAL DAN UMUM', ['L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT', 'L1.8.PROMOSI_DASAR', 'L1.8.LISTING', 'L1.10.SEWA_KANTOR_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.ATK_DASAR',
                           'L1.12.PREPAID_BAYAR', 'L1.12.MASA_MANFAAT', 'L1.12.SISA_MASA_AWAL', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA']),
  ('ASET TETAP DAN SEWA', ['L1.11.TGL', 'L1.11.UMUR', 'L1.11.NILAI_SISA', 'L1.11.CAPEX', 'L1.11.BULAN_SIAP', 'L1.11.BULAN_LEPAS', 'L1.11.HASIL_JUAL',
                           'L1.12.MULAI_SEWA', 'L1.12.MASA_SEWA', 'L1.12.DISKONTO', 'L1.12.BAYAR_SEWA']),
  ('PENDANAAN', ['L1.12.BUNGA_PCT', 'L1.12.CAIR', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.13.SETOR_MODAL', 'L1.13.DIVIDEN']),
  ('MODAL KERJA', ['L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.DPO_BAHAN', 'L1.14.DPO_LAIN', 'L1.9.HARI_BAYAR_GAJI', 'L1.9.HARI_BAYAR_BPJS', 'L1.12.HARI_AKRUAL']),
  ('PAJAK', ['L1.13.TARIF_PPN', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.TARIF_PPH', 'L1.13.KOREKSI', 'L1.13.PPH25', 'L1.13.BAYAR_PPH29']),
  ('SALDO AWAL', SW('L1.15.KAS', 'L1.14.PIUTANG', 'L1.14.CKPN_SALDO', 'L1.12.PREPAID_SALDO', 'L1.11.HARGA', 'L1.11.AKUM', 'L1.14.UTANG_BAHAN', 'L1.14.UTANG_LAIN', 'L1.12.AKRUAL',
                    'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR', 'L1.13.SALDO_PPN', 'L1.9.LIAB_IMBALAN', 'L1.12.PINJAMAN', 'L1.13.MODAL', 'L1.13.SALDO_LABA')),
 ],
 'SDM dan Beban': [
  ('SDM', ['L1.9.DASAR_UPAH', 'L1.9.GAJI_BULANAN', 'L1.9.UPAH_HARIAN', 'L1.9.THR', 'L1.9.BONUS', 'L1.9.KES', 'L1.9.JHT', 'L1.9.JKK', 'L1.9.JKM', 'L1.9.JP', B('L1.9.BIAYA_SDM', tebal=1)]),
  ('UTANG SDM', ['L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.BAYAR_THR', 'L1.9.UTANG_THR', 'L1.9.BAYAR_BONUS', 'L1.9.UTANG_BONUS', 'L1.9.LIAB_IMBALAN']),
  ('BEBAN PENJUALAN', ['L1.8.KIRIM', 'L1.8.KOMISI', 'L1.8.PROMOSI', 'L1.8.SDM_JUAL', 'L1.8.PENY_JUAL']),
  ('BEBAN UMUM', ['L1.10.SEWA_KANTOR', 'L1.10.PROFESIONAL', 'L1.10.ATK', 'L1.10.TOTAL_TUNAI', 'L1.10.SDM_UMUM', 'L1.10.PENY_UMUM']),
  ('BIAYA DIBAYAR DI MUKA', ['L1.12.PREPAID_AMORT_AWAL', 'L1.12.PREPAID_SISA_AWAL', 'L1.12.PREPAID_AMORT', 'L1.12.PREPAID_SALDO']),
 ],
 'Aset dan Utang': [
  ('ASET TETAP', ['L1.11.RIL', 'L1.11.ADP', 'L1.11.HARGA_LEPAS', B('L1.11.HARGA', tebal=1), 'L1.11.PENY', 'L1.11.AKUM_LEPAS', B('L1.11.AKUM', tebal=1), 'L1.11.KAS_LEPAS', 'L1.11.LABA_JUAL', 'L1.11.PENY_TUJUAN']),
  ('SEWA', ['L1.12.ROU_AWAL', 'L1.12.ROU_TAMBAH', 'L1.12.PENY_ROU', 'L1.12.PENY_ROU_TUJUAN', B('L1.12.ROU', tebal=1), 'L1.12.BUNGA_SEWA', 'L1.12.POKOK_SEWA', B('L1.12.LIAB_SEWA', tebal=1)]),
  ('PINJAMAN', ['L1.12.BUNGA', 'L1.15.AK_PENDANAAN_DASAR', 'L1.12.KAS_SEBELUM_REVOLVER', 'L1.12.REVOLVER', B('L1.12.PINJAMAN', tebal=1)]),
 ],
 'MK dan Pajak': [
  ('PIUTANG', ['L1.14.PIUTANG', 'L1.14.CKPN_SALDO', 'L1.14.CKPN_BEBAN']),
  ('UTANG USAHA', ['L1.13.DASAR_BELI_LAIN', 'L1.14.UTANG_BAHAN', 'L1.14.UTANG_LAIN', 'L1.12.AKRUAL']),
  ('PPN', ['L1.13.PPN_KELUARAN', 'L1.13.PPN_MASUKAN', 'L1.13.SETOR_PPN', B('L1.13.SALDO_PPN', tebal=1)]),
  ('PPH BADAN', ['L1.13.PPH_YTD', 'L1.13.PPH', B('L1.13.UTANG_PPH', tebal=1)]),
 ],
 'Unit Economics': [
  ('BIAYA VARIABEL DAN TITIK IMPAS', ['L1.7.BIAYA_VAR', 'L1.7.BIAYA_TETAP', B('L1.7.KONTRIBUSI', tebal=1), 'L1.7.RASIO_KONTRIB', 'L1.7.BEP_RP', 'L1.7.MOS', 'L1.7.DOL']),
 ],
 'Cek': [
  ('BATAS OPERASI', [C+'KASMIN']),
  ('HITUNGAN', [C+'PENY']),
 ],
}
LEBUR = {'L1.9.HC', 'L1.12.MASA_AWAL_EF', 'L1.11.TGL_MULAI', 'L1.15.KEUANGAN'}
TANGGAL = {'L1.11.TGL', 'L1.11.BULAN_SIAP', 'L1.11.BULAN_LEPAS', 'L1.12.MULAI_SEWA'}
HIDUP = set(SK) | {'L1.12.CAIR', 'L1.13.SETOR_MODAL', 'L1.13.BAYAR_PPH29'}
BULANAN = set('''L1.1.HARI_LIBUR L1.1.INFLASI L1.1.NAIK_UPAH L1.14.DSO L1.14.DPO_BAHAN L1.14.DPO_LAIN L1.9.HC_DASAR L1.8.LISTING L1.9.IMBALAN_KERJA L1.9.BAYAR_PESANGON
L1.11.CAPEX L1.11.HASIL_JUAL L1.12.BAYAR_SEWA L1.12.PREPAID_BAYAR L1.12.ANGSURAN L1.12.CAIR L1.13.KOREKSI L1.13.PPH25 L1.13.BAYAR_PPH29 L1.15.PDPT_BUNGA L1.15.LAIN_LAIN
L1.13.DIVIDEN L1.13.SETOR_MODAL'''.split())
BUKA_TETAP = {'L1.1.IDX_INFL': 1, 'L1.1.IDX_UPAH': 1, 'L1.12.PREPAID_SISA_AWAL': 'L1.12.PREPAID_SALDO'}
KOLD = {'Laba Rugi': None, 'Arus Kas': None, 'Cek': None, 'Unit Economics': None}      # kolom D kosong; Neraca diisi tanggal saldo awal oleh paket
NAMA = {'LANGSUNG': 'langsung', 'TIDAK_LANGSUNG': 'tidak langsung', 'STAF_PABRIK': 'staf pabrik', 'JUAL': 'penjualan', 'UMUM': 'umum', 'PABRIK': 'pabrik'}
RAPI = lambda x: x.replace(', dasar harga awal', '').replace(' porsi pemberi kerja', '').replace(' bagian perusahaan', '').replace(' setelah skenario', '')
JUDUL = {'Asumsi': 'ASUMSI DAN SALDO AWAL', 'SDM dan Beban': 'SDM DAN BEBAN USAHA', 'Aset dan Utang': 'ASET TETAP, SEWA, DAN PINJAMAN', 'MK dan Pajak': 'MODAL KERJA DAN PAJAK',
         'Unit Economics': 'UNIT ECONOMICS', 'Laba Rugi': 'LABA RUGI', 'Neraca': 'NERACA', 'Arus Kas': 'ARUS KAS', 'Cek': 'CEK'}
FORMAT = {'L1.13.TARIF_PPH': '0.0%', 'L1.9.TARIF_JKK': '0.00%', 'L1.9.TARIF_JKM': '0.00%', 'L1.9.TARIF_JHT': '0.00%', 'L1.9.BULAN_THR': '0', 'L1.9.BULAN_BONUS': '0'}
TOTAL = {A+'M_KOTOR': 'rumus', A+'M_EBITDA': 'rumus', A+'M_BERSIH': 'rumus', A+'K_AWAL': 'awal', 'L1.12.ROU_AWAL': '', 'L1.13.PPH_YTD': 'akhir', 'L1.12.KAS_SEBELUM_REVOLVER': '',
         'L1.9.HC_DASAR': '', 'L1.14.DSO': '', 'L1.14.DPO_BAHAN': '', 'L1.14.DPO_LAIN': '', 'L1.1.NAIK_UPAH': '', 'L1.1.INFLASI': '',
         'L1.7.RASIO_KONTRIB': 'rumus', 'L1.7.BEP_RP': 'rumus', 'L1.7.MOS': 'rumus', 'L1.7.DOL': 'rumus'}
LABEL = {
 C+'NERACA': 'Cek', 'L1.9.HC_DASAR': 'Karyawan bulanan', 'L1.1.HARI_LIBUR': 'Hari tidak bekerja', 'L1.1.NAIK_UPAH': 'Kenaikan upah',
 'L1.9.BATAS_KES': 'Batas dasar BPJS Kesehatan', 'L1.9.BATAS_JP': 'Batas dasar BPJS TK JP', 'L1.15.LAIN_LAIN': 'Lain-lain', 'L1.12.PREPAID_BAYAR': 'Pembayaran di muka',
 'L1.12.MASA_MANFAAT': 'Masa manfaat prabayar', 'L1.12.DISKONTO': 'Suku bunga sewa tahunan', 'L1.13.PORSI_PPN_MASUKAN': 'Porsi PPN masukan dikreditkan',
 'L1.9.HARI_BAYAR_GAJI': 'Hari utang gaji', 'L1.9.HARI_BAYAR_BPJS': 'Hari utang BPJS', 'L1.12.HARI_AKRUAL': 'Hari beban akrual', 'L1.14.DPO_LAIN': 'Hari utang lain',
 'L1.14.UTANG_LAIN': 'Utang usaha lain', 'L1.14.UTANG_BAHAN': 'Utang usaha bahan', 'L1.14.PIUTANG': 'Piutang usaha', 'L1.9.DASAR_UPAH': 'Dasar upah per orang',
 'L1.12.PREPAID_AMORT_AWAL': 'Amortisasi saldo awal', 'L1.12.PREPAID_SISA_AWAL': 'Sisa saldo awal', 'L1.15.AK_PENDANAAN_DASAR': 'Pendanaan sebelum rekening koran', 'L1.11.TGL': 'Bulan perolehan',
}
URUT_LAPORAN = ['Laba Rugi', 'Neraca', 'Arus Kas']
SALDO_LABA_AWAL = {'L1.15.KAS', 'L1.13.MODAL', 'L1.13.SALDO_LABA'}     # baris Neraca yang saldo pembukanya isian, bukan rumus


# ---------- penggabung
def gabung(*lapis):
    """Gabungkan susunan lapis umum, engine, dan khusus menjadi nama-nama yang dibaca bangun_excel.py."""
    ambil = lambda L, k, d=None: (L.get(k, d) if isinstance(L, dict) else getattr(L, k, d))
    out = {}
    for k in ('BARIS', 'SATUKAN', 'FORMAT', 'TOTAL', 'LABEL', 'BUKA_TETAP', 'KOLD', 'NAMA', 'JUDUL', 'SARING', 'JUDUL_BLOK', 'URUT_BLOK'):
        out[k] = {}
        for L in lapis: out[k].update(ambil(L, k) or {})
    for k in ('LEBUR', 'TANGGAL', 'HIDUP', 'BULANAN', 'TEKS_HIDUP'):
        out[k] = set()
        for L in lapis: out[k] |= set(ambil(L, k) or ())
    blok = {}
    for L in lapis:
        for sh, bl in (ambil(L, 'BLOK') or {}).items():
            for jd, ids in bl:
                ada = [x for x in blok.setdefault(sh, []) if x[0] == jd and jd is not None]
                if ada: ada[0][1].extend(ids)
                else: blok[sh].append((jd, list(ids)))
        for sh, sesudah, (jd, ids) in ambil(L, 'SISIP_BLOK') or ():
            bl = blok.setdefault(sh, []); pos = 0 if sesudah == '^' else [x[0] for x in bl].index(sesudah) + 1
            bl.insert(pos, (jd, list(ids)))
        for sh, jd, sesudah, ids in ambil(L, 'SISIP') or ():
            tujuan = [x for x in blok[sh] if x[0] == jd]
            assert len(tujuan) == 1, (sh, jd)
            isi = tujuan[0][1]
            pos = 0 if sesudah == '^' else len(isi) if sesudah is None else [idb(q) for q in isi].index(sesudah) + 1
            isi[pos:pos] = list(ids)
    urut_sheet = next(ambil(L, 'URUT_SHEET') for L in reversed(lapis) if ambil(L, 'URUT_SHEET'))
    assert set(urut_sheet) == set(blok), set(urut_sheet) ^ set(blok)
    sheet = []
    for sh in urut_sheet:
        bl = blok[sh]; urut = out['URUT_BLOK'].get(sh)
        if urut:
            assert sorted(urut) == sorted(x[0] for x in bl), (sh, set(urut) ^ {x[0] for x in bl})
            bl = [next(x for x in bl if x[0] == jd) for jd in urut]
        sheet.append((sh, [(out['JUDUL_BLOK'].get(jd, jd), ids) for jd, ids in bl]))
    out['SHEET'] = sheet
    neraca = [idb(q) for _, ids in dict(sheet)['Neraca'] for q in ids]
    out['BUKA_RUMUS'] = set(neraca) - SALDO_LABA_AWAL
    out['TOTAL'].update({i: 'akhir' for i in neraca})
    out['TOTAL'][C + 'NERACA'] = 'jumlah'
    for k in ('JUDUL_BLOK', 'URUT_BLOK'): out.pop(k)
    out['RAPI'] = RAPI
    return out


# ---------- alat penulis lembar tambahan (dipakai SELESAI milik paket)
def alat(wb, peta, g, entitas, periode_teks):
    """Kembalikan pembantu untuk menulis lembar di luar tata letak registry (ringkasan, sensitivitas, register, catatan)."""
    from types import SimpleNamespace
    from openpyxl.utils import get_column_letter as L
    from openpyxl.styles import Font, Border, Alignment
    from openpyxl.formatting.rule import CellIsRule
    CT, C0 = g['CT'], g['C0']
    merah = lambda ws, a: ws.conditional_formatting.add(a, CellIsRule(operator='notEqual', formula=['0'], font=Font(color='FF0000', bold=True)))
    q = lambda s: f"'{s}'" if ' ' in s else s
    def sel(k, kol=None):
        sh, r, j = peta[k]; return f"{q(sh)}!{L(kol or (4 if j == 'tetap' else CT))}{r}"
    def baris(k):
        sh, r, _ = peta[k]; return f"{q(sh)}!{L(C0)}{r}:{L(CT - 1)}{r}"
    def rentang(i, kol=None):
        ks = sorted((v[1], k) for k, v in peta.items() if k.split('|')[0] == i)
        assert ks and ks[-1][0] - ks[0][0] == len(ks) - 1, i
        return f"{sel(ks[0][1], kol)}:{L(kol or CT)}{ks[-1][0]}"
    def lembar(nama, judul, kepala, lebar):
        ws = wb.create_sheet(nama); ws.sheet_view.showGridLines = False; ws.sheet_view.zoomScale = 85
        ws['A1'], ws['A2'], ws['A3'] = entitas, judul, periode_teks
        for a in ('A1', 'A2', 'A3'): ws[a].font = g['TEBAL']
        for j, w in enumerate(lebar, 1): ws.column_dimensions[L(j)].width = w
        ws.freeze_panes = 'B5'; ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9
        ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToHeight = 1
        return ws
    def kepala(ws, r, isi, kanan=()):
        for j, v in enumerate(isi, 1):
            c = ws.cell(r, j, v); c.font, c.fill = g['TEBAL'], g['ABU']; c.border = Border(bottom=g['TIPIS'])
            c.alignment = Alignment(horizontal='right') if j in kanan else Alignment(horizontal='left', indent=1 if j > 1 else 0)
    def isi(ws, r, vals, fmt={}, tebal=False):
        for j, v in enumerate(vals, 1):
            if v is None: continue
            c = ws.cell(r, j, v); c.font = g['TEBAL'] if tebal else g['BIASA']
            if j in fmt: c.number_format = fmt[j]
            elif j > 1 and isinstance(v, str) and not v.startswith('='): c.alignment = Alignment(horizontal='left', indent=1)
    return SimpleNamespace(L=L, merah=merah, sel=sel, baris=baris, rentang=rentang, lembar=lembar, kepala=kepala, isi=isi)


def ringkas_cek(wb, peta, g, a, hitungan):
    """Tambah 'Cek neraca' dan 'Jumlah cek' di bawah sheet Cek. hitungan: id baris blok HITUNGAN. Mengembalikan baris 'Jumlah cek'."""
    CT, RPF, L = g['CT'], g['RPF'], a.L
    ws = wb['Cek']; r = ws.max_row + 1; r0 = min(v[1] for k, v in peta.items() if k.split('|')[0] in hitungan and v[0] == 'Cek'); rcek = r + 1
    rn = peta[C + 'NERACA|'][1]
    for lab, f in [('Cek neraca', f'=SUM(Neraca!D{rn}:{L(CT - 1)}{rn})'), ('Jumlah cek', f'=D{r}+SUM({L(CT)}{r0}:{L(CT)}{r - 1})')]:
        ws.cell(r, 1, lab).font = g['TEBAL']; ws.cell(r, 3, 'Rp' if lab == 'Cek neraca' else '').font = g['BIASA']
        c = ws.cell(r, 4, f); c.font = g['TEBAL']; c.number_format = RPF; a.merah(ws, f'D{r}'); r += 1
    ws.print_area = f'A1:{L(CT)}{r}'
    return rcek


def lembar_catatan(wb, g, entitas, catatan, sumber):
    cat = wb.create_sheet('Catatan'); cat.sheet_view.showGridLines = False
    cat['A1'], cat['A2'] = entitas, 'CATATAN'; cat['A1'].font = cat['A2'].font = g['TEBAL']
    for k, t in enumerate(catatan, 1): cat.cell(3 + k, 1, k).font = g['BIASA']; cat.cell(3 + k, 2, t).font = g['BIASA']
    cat.cell(5 + len(catatan), 1, sumber).font = g['BIASA']
    cat.column_dimensions['A'].width = 5; cat.column_dimensions['B'].width = 90
