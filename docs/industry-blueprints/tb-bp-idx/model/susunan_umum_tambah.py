"""Susunan workbook, LAPIS UMUM bagian tambahan: pos lapis umum yang belum ada di `susunan_umum.rangka`.

Dipakai paket yang menghidupkan pos ini: beban umum di luar sewa, jasa profesional, dan ATK; provisi; uang muka pelanggan
dan pemasok; pajak tangguhan; penghasilan komprehensif lain; serta aset operasi lain, liabilitas operasi lain, dan beban
keuangan yang diekspor engine. Tidak menyebut engine atau lapis khusus.

Pakai: `baris, blok = lengkapi(*U.rangka(...), keuangan_lain, aset_lancar_lain, liab_lain)`, lalu modul ini ikut `gabung`
sesudah lapis umum: `U.gabung(U, rangka, susunan_umum_tambah, ENGINE, KHUSUS)`.
Pos yang nol di suatu paket tidak muncul. PPh final selalu disusun; investasi dan kas dibatasi disusun bila engine menyerahkannya
(parameter investasi, kas_dibatasi). Pos yang belum disusun di sini (selisih kurs, derivatif, dana talangan) tetap disebut di rumus jumlah, sehingga pembangkit berhenti dan menyebut barisnya bila paket menghidupkannya.
"""
from susunan_umum import A, B, R, T, G, SW, idb

UMUM_LAIN = [('UTIL_KANTOR', 'Listrik dan air kantor'), ('KOMUNIKASI', 'Telepon dan internet'), ('PERJALANAN', 'Perjalanan dinas'), ('IZIN', 'Perizinan dan retribusi'),
             ('ASURANSI', 'Asuransi'), ('TI', 'Perangkat lunak dan TI'), ('PEML_KANTOR', 'Pemeliharaan kantor dan kendaraan'), ('REPRESENTASI', 'Jamuan dan representasi'),
             ('SUMBANGAN', 'Sumbangan'), ('BANK', 'Administrasi bank'), ('LAIN_UMUM', 'Beban umum lainnya')]


def _sisip(blok, sheet, judul, sesudah, ids):
    isi = next(x[1] for x in blok[sheet] if x[0] == judul)
    pos = len(isi) if sesudah is None else [idb(q) for q in isi].index(sesudah) + 1
    isi[pos:pos] = list(ids)


def lengkapi(baris, blok, keuangan_lain=(), aset_lancar_lain=(), liab_lain=(), pl_lain=None, aset_tetap_lain=None, investasi_lain=(), kas_operasi_lain=(), kas_dibatasi=(), investasi=None):
    """Tambah pos lapis umum ke hasil `rangka`. Tiga daftar dari engine, masing-masing [(kode, rumus, label)]:
    keuangan_lain = beban keuangan engine; aset_lancar_lain dan liab_lain = saldo operasi lain engine (kode tanpa awalan N_).
    pl_lain (pilihan) = pos laba rugi lain engine yang ditampilkan per baris menggantikan L2.IF.PL_LAIN; None = dilebur tanpa baris.
    aset_tetap_lain (pilihan) = aset tetap kelolaan engine per baris di aset tidak lancar (id L1.90.N_<kode>), menggantikan
    L2.IF.ASET_TETAP_LAIN; investasi_lain = arus kas investasi engine (L1.90.K_<kode>, misal belanja dan hasil pelepasan aset
    kelolaan engine); kas_operasi_lain = penyesuaian nonkas arus kas operasi dari engine (L1.90.K_<kode>, misal laba pelepasan).
    kas_dibatasi (pilihan) = kas dibatasi engine (L1.90.N_<kode> sesudah kas, L1.90.K_<kode> di operasi), menggantikan L2.IF.KAS_DIBATASI.
    investasi (pilihan) = dict dari engine investasi, tiap kunci [(kode, rumus, label)]: saldo = saldo investasi per baris di aset tidak
    lancar (L1.90.N_<kode>, menggantikan L2.IF.INVESTASI); usaha dan lain = pendapatan investasi neto di atas laba usaha dan sesudah beban
    keuangan (L1.90.<kode>, menggantikan L2.IF.PDPT_INVESTASI_USAHA dan _LAIN); oci = OCI investasi (L1.90.<kode>, menggantikan
    L2.IF.OCI_INVESTASI di L1.13.OCI). PPh final (beban dan saldo bertanda) selalu disusun; nol di paket tanpa PPh final."""
    b = baris
    tambah = lambda i, t: b[i].__setitem__('rumus', b[i]['rumus'] + t)
    # laba rugi: beban umum
    umum = [('U_' + k, f'JUMLAH_d(L1.10.{k}[d])', lab) for k, lab in UMUM_LAIN] + [('U_ALOKASI', 'L1.18.ALOKASI_DITERIMA', 'Alokasi biaya bersama')]
    for k, rm, lab in umum: b[A + k] = R(rm, lab)
    tambah('L1.15.BEBAN_UMUM', ''.join(' + ' + A + k for k, _, _ in umum))
    _sisip(blok, 'Laba Rugi', 'BEBAN UMUM DAN ADMINISTRASI', A + 'ATK', [A + k for k, _, _ in umum])
    # laba rugi: lain-lain, keuangan, pajak, penghasilan komprehensif lain
    b[A + 'PROVISI'] = R('L1.0.NOL - L1.12.PROVISI_BEBAN', 'Pembentukan provisi')
    b['L1.15.LAIN'] = dict(rumus='L1.90.LABA_ASET + L1.90.LAIN + L1.90.PROVISI + L2.IF.PL_LAIN + L1.12.DERIVATIF_LR')
    b['L1.15.EBIT'] = dict(rumus='L1.15.LABA_KOTOR - L1.15.BEBAN_JUAL - L1.15.BEBAN_UMUM + L1.15.LAIN + L2.IF.PDPT_INVESTASI_USAHA')
    lr = next(x for x in blok['Laba Rugi'] if x[0] == 'PENDAPATAN LAIN')[1]
    lr[:] = [A + 'LABA_ASET', A + 'LAIN', A + 'PROVISI', B('L1.15.LAIN', 'Jumlah pendapatan (beban) lain', **T), B('L1.15.EBIT', **T)]
    if pl_lain is not None:
        for k, rm, lab in pl_lain: b[A + k] = R(rm, lab)
        b['L1.15.LAIN']['rumus'] = b['L1.15.LAIN']['rumus'].replace(' + L2.IF.PL_LAIN', ''.join(' + ' + A + k for k, _, _ in pl_lain))
        lr[3:3] = [A + k for k, _, _ in pl_lain]
    for k, rm, lab in keuangan_lain: b[A + k] = R(rm, lab)
    b['L1.15.LSP'] = dict(rumus='L1.15.EBIT - L1.90.BUNGA - L1.90.BUNGA_SEWA' + ''.join(' - ' + A + k for k, _, _ in keuangan_lain) +
                          ' + L1.90.JASA_GIRO + L2.IF.BUNGA_DIKAPITALISASI + L1.12.SELISIH_KURS + L2.IF.PDPT_INVESTASI_LAIN')
    _sisip(blok, 'Laba Rugi', 'KEUANGAN', A + 'BUNGA_SEWA', [A + k for k, _, _ in keuangan_lain])
    b['L1.15.LABA_BERSIH'] = dict(rumus='L1.15.LSP - L1.90.PPH - L1.13.PAJAK_TANGGUHAN - L1.13.PPH_FINAL')
    _sisip(blok, 'Laba Rugi', 'KEUANGAN', A + 'PPH', ['L1.13.PAJAK_TANGGUHAN', 'L1.13.PPH_FINAL'])
    pos = [x[0] for x in blok['Laba Rugi']].index('KEUANGAN') + 1
    blok['Laba Rugi'].insert(pos, ('PENGHASILAN KOMPREHENSIF LAIN', ['L1.13.OCI_UKUR_ULANG', 'L1.13.OCI_LINDUNG', B('L1.13.OCI', 'Jumlah penghasilan komprehensif lain', **T),
                                                                 B('L1.15.LABA_KOMPREHENSIF', 'LABA KOMPREHENSIF', **G)]))
    # neraca
    aset = [('N_' + k, rm, lab) for k, rm, lab in aset_lancar_lain] + [('N_UM_PEMASOK', 'L1.14.UM_PEMASOK', 'Uang muka pemasok'), ('N_TALANGAN', 'L1.14.PIUTANG_TALANGAN', 'Piutang dana talangan'),
                                                                 ('N_PPH_FINAL_MUKA', 'MAKS(L1.0.NOL - L1.13.SALDO_PPH_FINAL, L1.0.NOL)', 'PPh final dibayar di muka')]
    liab = [('N_UM_PELANGGAN', 'JUMLAH_c(L1.14.UM_PELANGGAN[c])', 'Uang muka pelanggan'), ('N_PROVISI', 'L1.12.PROVISI', 'Provisi'),
            ('N_PPH_FINAL', 'MAKS(L1.13.SALDO_PPH_FINAL, L1.0.NOL)', 'Utang PPh final')] + [('N_' + k, rm, lab) for k, rm, lab in liab_lain]
    for k, rm, lab in aset + liab: b[A + k] = R(rm, lab)
    b[A + 'N_PAJAK_TANGGUHAN'] = R('L1.13.PAJAK_TANGGUHAN_SALDO', 'Aset pajak tangguhan')
    b[A + 'N_OCI'] = R('L1.13.AKUM_OCI', 'Akumulasi penghasilan komprehensif lain')
    tambah(A + 'N_LANCAR', ''.join(' + ' + A + k for k, _, _ in aset))
    tambah(A + 'N_TAKLANCAR', ' + L1.90.N_PAJAK_TANGGUHAN')
    tambah('L1.15.TOTAL_ASET', ' + L2.IF.ASET_TETAP_LAIN + L2.IF.INVESTASI + L2.IF.KAS_DIBATASI + L1.12.KAS_DIBATASI_LAIN + L1.12.DERIVATIF_NW')
    tambah('L1.15.TOTAL_LIAB', ''.join(' + ' + A + k for k, _, _ in liab))
    tambah('L1.15.EKUITAS', ' + L1.90.N_OCI')
    _sisip(blok, 'Neraca', 'ASET', A + 'N_MUKA', [A + k for k, _, _ in aset])
    _sisip(blok, 'Neraca', 'ASET', A + 'N_ROU', [A + 'N_PAJAK_TANGGUHAN'])
    _sisip(blok, 'Neraca', 'LIABILITAS', A + 'N_IMBALAN', [A + k for k, _, _ in liab])
    _sisip(blok, 'Neraca', 'EKUITAS', 'L1.13.SALDO_LABA', [A + 'N_OCI'])
    # arus kas operasi
    kas = [('K_TANGGUHAN', 'L1.13.PAJAK_TANGGUHAN', 'Beban (manfaat) pajak tangguhan'), ('K_UKUR_ULANG', 'L1.13.OCI_UKUR_ULANG', 'Pengukuran kembali imbalan kerja')]
    kas += [('K_' + k[2:], f'AWAL({A}{k}) - {A}{k}', lab) for k, _, lab in aset] + [('K_' + k[2:], f'{A}{k} - AWAL({A}{k})', lab) for k, _, lab in liab]
    for k, rm, lab in kas: b[A + k] = R(rm, lab)
    tambah('L1.15.AK_OPERASI', ''.join(' + ' + A + k for k, _, _ in kas))
    _sisip(blok, 'Arus Kas', 'OPERASI', A + 'K_IMBALAN', [A + k for k, _, _ in kas])
    # aset tetap kelolaan engine, arus kas investasinya, dan penyesuaian nonkasnya (pilihan)
    if aset_tetap_lain is not None:
        for k, rm, lab in aset_tetap_lain: b[A + 'N_' + k] = R(rm, lab)
        tambah(A + 'N_TAKLANCAR', ''.join(' + ' + A + 'N_' + k for k, _, _ in aset_tetap_lain))
        b['L1.15.TOTAL_ASET']['rumus'] = b['L1.15.TOTAL_ASET']['rumus'].replace(' + L2.IF.ASET_TETAP_LAIN', '')
        _sisip(blok, 'Neraca', 'ASET', A + 'N_ROU', [A + 'N_' + k for k, _, _ in aset_tetap_lain])
    for nama, daftar, sesudah in (('L1.15.AK_INVESTASI', investasi_lain, A + 'K_LEPAS'), ('L1.15.AK_OPERASI', kas_operasi_lain, A + 'K_LABA_ASET')):
        for k, rm, lab in daftar: b[A + 'K_' + k] = R(rm, lab)
        tambah(nama, ''.join(' + ' + A + 'K_' + k for k, _, _ in daftar))
        _sisip(blok, 'Arus Kas', 'INVESTASI' if nama.endswith('INVESTASI') else 'OPERASI', sesudah, [A + 'K_' + k for k, _, _ in daftar])
    # kas dibatasi engine (pilihan): aset lancar tersendiri sesudah kas, menggantikan L2.IF.KAS_DIBATASI; kenaikannya mengurangi arus kas operasi
    if kas_dibatasi:
        for k, rm, lab in kas_dibatasi: b[A + 'N_' + k] = R(rm, lab); b[A + 'K_' + k] = R(f'AWAL({A}N_{k}) - {A}N_{k}', lab)
        tambah(A + 'N_LANCAR', ''.join(' + ' + A + 'N_' + k for k, _, _ in kas_dibatasi))
        tambah('L1.15.AK_OPERASI', ''.join(' + ' + A + 'K_' + k for k, _, _ in kas_dibatasi))
        b['L1.15.TOTAL_ASET']['rumus'] = b['L1.15.TOTAL_ASET']['rumus'].replace(' + L2.IF.KAS_DIBATASI', '')
        _sisip(blok, 'Neraca', 'ASET', 'L1.15.KAS', [A + 'N_' + k for k, _, _ in kas_dibatasi])
        _sisip(blok, 'Arus Kas', 'OPERASI', A + 'K_MUKA', [A + 'K_' + k for k, _, _ in kas_dibatasi])
    # investasi pada investee (pilihan): saldo, pendapatan investasi neto, dan OCI investasi per baris
    if investasi is not None:
        saldo, usaha, lain, oci = (list(investasi.get(k, ())) for k in ('saldo', 'usaha', 'lain', 'oci'))
        for k, rm, lab in saldo: b[A + 'N_' + k] = R(rm, lab)
        for k, rm, lab in usaha + lain + oci: b[A + k] = R(rm, lab)
        jml = lambda xs, awal='': ''.join(' + ' + A + awal + k for k, _, _ in xs)
        tambah(A + 'N_TAKLANCAR', jml(saldo, 'N_'))
        b['L1.15.TOTAL_ASET']['rumus'] = b['L1.15.TOTAL_ASET']['rumus'].replace(' + L2.IF.INVESTASI', '')
        b['L1.15.EBIT']['rumus'] = b['L1.15.EBIT']['rumus'].replace(' + L2.IF.PDPT_INVESTASI_USAHA', jml(usaha))
        b['L1.15.LSP']['rumus'] = b['L1.15.LSP']['rumus'].replace(' + L2.IF.PDPT_INVESTASI_LAIN', jml(lain))
        if oci: b['L1.13.OCI'] = dict(rumus='L1.13.OCI_UKUR_ULANG + L1.13.OCI_LINDUNG' + jml(oci))
        for sh, jd, sebelum, ids in (('Neraca', 'ASET', A + 'N_TAKLANCAR', [A + 'N_' + k for k, _, _ in saldo]), ('Laba Rugi', 'PENDAPATAN LAIN', 'L1.15.EBIT', [A + k for k, _, _ in usaha]),
                                     ('Laba Rugi', 'KEUANGAN', 'L1.15.LSP', [A + k for k, _, _ in lain]), ('Laba Rugi', 'PENGHASILAN KOMPREHENSIF LAIN', 'L1.13.OCI', [A + k for k, _, _ in oci])):
            isi = next(x[1] for x in blok[sh] if x[0] == jd); pos = [idb(q) for q in isi].index(sebelum); isi[pos:pos] = ids
    return b, blok


SISIP = [
 ('Asumsi', 'SDM', 'L1.9.HC_DASAR', ['L1.9.HC_KHUSUS']),
 ('Asumsi', 'SDM', 'L1.9.BAYAR_PESANGON', ['L1.9.UKUR_ULANG']),
 ('Asumsi', 'BEBAN JUAL DAN UMUM', 'L1.10.ATK_DASAR', ['L1.10.' + k + '_DASAR' for k, _ in UMUM_LAIN] + ['L1.18.BIAYA_BERSAMA', 'L1.18.PORSI_ENTITAS']),
 ('Asumsi', 'BEBAN JUAL DAN UMUM', 'L1.15.LAIN_LAIN', ['L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI']),
 ('Asumsi', 'MODAL KERJA', None, ['L1.14.UM_PELANGGAN', 'L1.14.UM_PEMASOK']),
 ('Asumsi', 'PAJAK', None, ['L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.13.RUGI_FISKAL_AWAL']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.PREPAID_SALDO', SW('L1.14.UM_PEMASOK', 'L1.13.PAJAK_TANGGUHAN_SALDO')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.AKRUAL', SW('L1.14.UM_PELANGGAN', 'L1.12.PROVISI')),
 ('Asumsi', 'SALDO AWAL', None, SW('L1.13.AKUM_OCI')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.9.UTANG_THR', SW('L1.9.UTANG_BONUS')),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.13.SALDO_PPN', SW('L1.13.UTANG_PPH', 'L1.13.SALDO_PPH_FINAL')),
 ('SDM dan Beban', 'BEBAN UMUM', 'L1.10.ATK', ['L1.10.' + k for k, _ in UMUM_LAIN] + ['L1.18.ALOKASI_DITERIMA']),
 ('MK dan Pajak', 'UTANG USAHA', None, ['L1.12.PROVISI']),
 ('MK dan Pajak', 'PPH BADAN', None, ['L1.13.SALDO_PPH_FINAL']),
]
SISIP_BLOK = [
 ('MK dan Pajak', 'PPH BADAN', ('EKUITAS', ['L1.13.AKUM_OCI'])),
 ('MK dan Pajak', 'EKUITAS', ('MODAL KERJA', ['L1.15.MK_ASET', 'L1.15.MK_LIAB'])),
]
BULANAN = {'L1.9.HC_KHUSUS', 'L1.9.UKUR_ULANG', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.14.UM_PELANGGAN', 'L1.14.UM_PEMASOK', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.18.BIAYA_BERSAMA'}
LABEL = {'L1.13.PAJAK_TANGGUHAN_SALDO': 'Aset (liabilitas) pajak tangguhan, saldo akhir bulan', 'L1.14.UM_PELANGGAN': 'Uang muka pelanggan, saldo akhir bulan',
         'L1.14.UM_PEMASOK': 'Uang muka pemasok, saldo akhir bulan', 'L1.9.HC_KHUSUS': 'Karyawan bulanan tambahan', 'L1.15.MK_ASET': 'Aset modal kerja', 'L1.15.MK_LIAB': 'Liabilitas modal kerja'}
