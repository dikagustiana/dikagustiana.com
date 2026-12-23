"""Susunan workbook untuk paket MULTI-ENGINE: menggabungkan susunan dua engine atau lebih dalam satu workbook.

Dipakai susunan paket: `globals().update(M.gabung(U, [(E2, 'Minuman'), (E3, 'Susu')], KHUSUS))`. Cara pakai: MULTI-ENGINE.md.
Susunan engine (`susunan_e<n>.py`) dipakai apa adanya; modul ini hanya mengganti nama dan menempatkan ulang bagiannya:
  - sheet milik engine (misal Penjualan, Produksi) menjadi '<sheet> <nama>'; blok Asumsi milik engine pindah ke sheet 'Asumsi <nama>',
    termasuk isian engine yang disisipkan ke blok lapis umum (tarif borongan, saldo awal engine);
  - baris cek engine (L1.91.X) menjadi L1.91.<engine>_X; cek upah langsung memakai porsi biaya bersama engine itu;
  - baris engine untuk tiga laporan diberi kode <engine>_X dan label ', <nama>'; ditambah eliminasi penjualan antar-engine
    (L2.IF.PDPT_INTERNAL) di pendapatan dan beban pokok, sama dengan rumus registry L1.15.PENDAPATAN dan L1.15.HPP;
  - SATUKAN (porsi biaya bersama = 1 untuk paket satu engine) dibuang: porsi dibaca dari isian; L1.9.CEK_SDM_BERSAMA ditampilkan.
Blok pilihan engine (OPSI, KONTRAK, ASET_LAIN, CUKAI, PUNGUT, KEMASAN, LISENSI, KEMBANG, ...) dan daftar `susunan_umum_tambah.lengkapi`
ikut lewat entri ketiga per engine (spek, lihat `gabung`). Kode L1.90 milik engine diberi awalan engine juga di rumus blok pilihan;
cek REKON yang membandingkan total laporan (L1.15.*) dengan ekspor satu engine dibuang dan diganti REKON gabungan lawan L2.IF.* (semua engine).
"""
from susunan_umum import A, C, B, R, idb, ringkas_cek as U_ringkas
import re

BLOK_CEK = 'CEK REGISTRY TANPA PEMBULATAN'
ELIM = [('ELIM_PDPT', 'L1.0.NOL - L2.IF.PDPT_INTERNAL', 'Eliminasi penjualan antar-engine', '')]
ELIM_HPP = [('ELIM_HPP', 'L1.0.NOL - L2.IF.PDPT_INTERNAL', 'Eliminasi beban pokok antar-engine', '')]
# daftar lengkapi -> awalan id L1.90 yang dibuat lengkapi untuk kode itu
LENGKAPI = {'keuangan_lain': ('',), 'aset_lancar_lain': ('N_', 'K_'), 'liab_lain': ('N_', 'K_'), 'pl_lain': ('',), 'aset_tetap_lain': ('N_',),
            'investasi_lain': ('K_',), 'kas_operasi_lain': ('K_',), 'kas_dibatasi': ('N_', 'K_')}
INVESTASI = {'saldo': ('N_',), 'usaha': ('',), 'lain': ('',), 'oci': ('',)}
# pengganti per engine bila engine lain menyerahkan daftar yang menggantikan ekspor L2.IF (lengkapi membuang L2.IF.* itu)
GANTI_IF = {'pl_lain': ('PL_LAIN', 'IF_PL_LAIN', 'Laba rugi lain engine'), 'aset_tetap_lain': ('ASET_TETAP_LAIN', 'IF_ASET_TETAP_LAIN', 'Aset tetap kelolaan engine'),
            'kas_dibatasi': ('KAS_DIBATASI', 'IF_KAS_DIBATASI', 'Kas dibatasi engine')}


def _kode(k, e): return f'N_{e}_{k[2:]}' if k.startswith('N_') else f'{e}_{k}'


def engine(U, mod, nama, spek=None):
    """Satu engine untuk workbook multi-engine. spek (pilihan): dict dengan
       blok = [dict blok pilihan engine, misal mod.OPSI, mod.CUKAI], urut seperti U.gabung paket satu engine;
       pendapatan, beban_pokok, persediaan, beban_jual = daftar penuh untuk rangka (bawaan: mod.PENDAPATAN, dst.);
       lengkapi = dict argumen susunan_umum_tambah.lengkapi milik engine ini (keuangan_lain, aset_lancar_lain, liab_lain, pl_lain,
                  aset_tetap_lain, investasi_lain, kas_operasi_lain, kas_dibatasi, investasi), misal mod.TAMBAH.
    Mengembalikan (lapis, rangka, milik, urut_asumsi, tambah)."""
    spek = spek or {}
    e = mod.E.split('.')[1]
    umum_sheet = set(U.BLOK) | set(U.URUT_LAPORAN)
    blok_pilihan = list(spek.get('blok', ()))
    semua_blok = [mod.BLOK] + [getattr(b, 'BLOK', None) if not isinstance(b, dict) else b.get('BLOK') for b in blok_pilihan]
    milik = {sh: f'{sh} {nama}' for bl in semua_blok if bl for sh in bl if sh not in umum_sheet}       # sheet milik engine
    milik['Asumsi'] = f'Asumsi {nama}'
    ambil = lambda L, k, d=None: (L.get(k, d) if isinstance(L, dict) else getattr(L, k, d))
    blok_asumsi = [jd for bl in semua_blok if bl for jd, _ in bl.get('Asumsi', [])]
    # kode rangka dan lengkapi milik engine -> id baru
    rangka = {k: list(spek.get(k, getattr(mod, a, []))) for k, a in (('pendapatan', 'PENDAPATAN'), ('beban_pokok', 'BEBAN_POKOK'),
                                                                     ('persediaan', 'PERSEDIAAN'), ('beban_jual', 'BEBAN_JUAL_LAIN'))}
    # baris eliminasi penjualan antar-engine milik engine (INTERNAL/HPP_INTERNAL = -IF_PDPT_INTERNAL di E1, E4, E8, E9, E12) dibuang:
    # gabung sudah mengeliminasi sekali untuk semua engine (ELIM_PDPT/ELIM_HPP = -L2.IF.PDPT_INTERNAL). Ditemukan di OPS-49.
    for k in ('pendapatan', 'beban_pokok'):
        rangka[k] = [x for x in rangka[k] if mod.E + 'IF_PDPT_INTERNAL' not in x[1]]
    ganti = {}
    for lst in rangka.values():
        for k, *_ in lst: ganti[A + k] = A + _kode(k, e)
    leng = dict(spek.get('lengkapi') or {})
    info = [(f'{e}_{c}', rm, f'{lab}, {nama.lower()}') for c, rm, lab in spek.get('baris_info', ())]
    for c, *_ in spek.get('baris_info', ()): ganti[A + c] = A + f'{e}_{c}'
    tambah = {}
    for k, pre in LENGKAPI.items():
        if k in leng and leng[k] is not None:
            tambah[k] = [(f'{e}_{c}', rm, f'{lab}, {nama.lower()}') for c, rm, lab in leng[k]]
            for c, *_ in leng[k]:
                for p in pre: ganti[A + p + c] = A + p + f'{e}_{c}'
                if k == 'aset_lancar_lain': ganti.setdefault(A + c, A + 'N_' + f'{e}_{c}')    # pola perluas (E5): aset lancar lain = L1.90.<kode>
    if leng.get('investasi') is not None:
        tambah['investasi'] = {}
        for k, pre in INVESTASI.items():
            tambah['investasi'][k] = [(f'{e}_{c}', rm, f'{lab}, {nama.lower()}') for c, rm, lab in leng['investasi'].get(k, ())]
            for c, *_ in leng['investasi'].get(k, ()):
                for p in pre: ganti[A + p + c] = A + p + f'{e}_{c}'
    ubah_rumus = lambda rm: re.sub(r'L1\.9[01]\.[A-Z0-9_]+', lambda m: ganti.get(m.group(0), m.group(0)), rm)
    # cek engine
    buang = set()
    for L in [mod] + blok_pilihan:
        for i, d in (ambil(L, 'BARIS') or {}).items():
            if i.startswith(C):
                if 'L1.15.' in d.get('rumus', ''): buang.add(i)          # REKON total laporan lawan ekspor satu engine: diganti REKON gabungan
                else: ganti[i] = C + f'{e}_' + i[len(C):]
    gid = lambda q: (ganti.get(q, q) if isinstance(q, str) else (ganti.get(q[0], q[0]),) + tuple(q[1:]))
    gids = lambda ids: [gid(q) for q in ids if idb(q) not in buang]
    milik_engine = lambda ids: all(idb(q).startswith(('L2.', 'AWAL:L2.')) for q in ids)
    lapis_semua, urut_asumsi, isi_engine = [], [jd for jd in mod.URUT_BLOK.get('Asumsi', blok_asumsi) if jd in blok_asumsi], {}
    for L in [mod] + blok_pilihan:
        baris = {}
        for i, d in (ambil(L, 'BARIS') or {}).items():
            if i in buang: continue
            d = dict(d)
            if 'rumus' in d: d['rumus'] = ubah_rumus(d['rumus'])
            if i.startswith(C):
                d['label_id'] = f"{d.get('label_id', '')} ({nama.lower()})"
                d['rumus'] = d['rumus'].replace('L1.9.BIAYA_SDM[k=LANGSUNG]', f'(L1.9.BIAYA_SDM[k=LANGSUNG] * {mod.E}PORSI_BERSAMA)')
            baris[gid(i)] = d
        blok = {}
        for sh, bl in (ambil(L, 'BLOK') or {}).items():
            for jd, ids in bl:
                blok.setdefault(milik.get(sh, sh), []).append((jd, gids(ids)))
                if sh == 'Asumsi':
                    if jd not in urut_asumsi: urut_asumsi.append(jd)
                    isi_engine.setdefault(jd, set()).update(idb(q) for q in ids)
        sisip = []
        for sh, jd, sesudah, ids in ambil(L, 'SISIP') or ():
            ids = gids(ids)
            if not ids: continue
            if sh == 'Asumsi' and jd not in blok_asumsi and milik_engine(ids):     # isian engine di blok lapis umum: pindah ke sheet engine
                if jd in isi_engine:
                    sisip.append((milik['Asumsi'], jd, sesudah if sesudah in isi_engine[jd] or sesudah == '^' else None, ids))
                else:
                    blok.setdefault(milik['Asumsi'], []).append((jd, ids)); urut_asumsi.append(jd)
                isi_engine.setdefault(jd, set()).update(idb(q) for q in ids)
                continue
            sisip.append((milik.get(sh, sh) if sh != 'Asumsi' or jd in blok_asumsi else sh, jd, gid(sesudah) if sesudah not in (None, '^') else sesudah, ids))
        sisip_blok = [(milik.get(sh, sh), sesudah, (jd, gids(ids))) for sh, sesudah, (jd, ids) in ambil(L, 'SISIP_BLOK') or ()]
        sel = lambda d: {gid(k): v for k, v in (ambil(L, d) or {}).items() if k not in buang}
        lapis_semua.append(dict(BARIS=baris, BLOK=blok, SISIP=sisip, SISIP_BLOK=sisip_blok,
                                LEBUR=ambil(L, 'LEBUR', set()), HIDUP=ambil(L, 'HIDUP', set()), TEKS_HIDUP=ambil(L, 'TEKS_HIDUP', set()), BULANAN=ambil(L, 'BULANAN', set()),
                                TANGGAL=ambil(L, 'TANGGAL', set()), FORMAT=sel('FORMAT'), TOTAL=sel('TOTAL'), LABEL=sel('LABEL'), SARING=sel('SARING')))
    judul = {}
    for L in [mod] + blok_pilihan:                # judul sheet engine dan blok pilihan (misal E5.KONSESI 'Konsesi'); sheet tanpa judul memakai namanya
        judul.update({milik.get(sh, sh): (f'{t} - {nama.upper()}' if sh in milik else t) for sh, t in (ambil(L, 'JUDUL') or {}).items()})
    for sh, baru in milik.items(): judul.setdefault(baru, f'{sh.upper()} - {nama.upper()}')
    judul[milik['Asumsi']] = f'ASUMSI {nama.upper()}'
    urut = {milik.get(sh, sh): v for sh, v in getattr(mod, 'URUT_BLOK', {}).items() if sh != 'Asumsi'}
    urut[milik['Asumsi']] = urut_asumsi
    lapis_semua[0].update(JUDUL=judul, URUT_BLOK=urut)
    if info:                                     # baris tampilan yang dirujuk cek blok pilihan tetapi tidak dijumlah laporan
        lapis_semua[0]['BARIS'].update({A + c: R(ubah_rumus(rm), lab) for c, rm, lab in info})
        tambah['_info'] = [A + c for c, _, _ in info]
    tag = lambda lst, n: [(_kode(k, e), ubah_rumus(rm), f'{lab}, {nama.lower()}') + tuple(r[:n]) for k, rm, lab, *r in lst]
    rangka = dict(pendapatan=tag(rangka['pendapatan'], 1), beban_pokok=tag(rangka['beban_pokok'], 1), persediaan=tag(rangka['persediaan'], 0),
                  beban_jual=tag(rangka['beban_jual'], 0))
    if 'lengkapi' in spek:
        tambah = {k: (v if k == 'investasi' or k.startswith('_') else [(c, ubah_rumus(rm), lab) for c, rm, lab in v]) for k, v in tambah.items()}
        tambah['_ada'] = True
    return lapis_semua, rangka, milik, urut_asumsi, tambah


def gabung(U, mesin, khusus, UT=None):
    """mesin = [(modul susunan engine, nama lini[, spek])], khusus = susunan lapis khusus paket (dict), UT = susunan_umum_tambah
    (wajib bila ada engine yang memberi spek 'lengkapi'). Hasil: nama-nama untuk bangun_excel.py."""
    hasil = [engine(U, m[0], m[1], m[2] if len(m) > 2 else None) for m in mesin]
    jumlah = lambda k: [x for _, r, _, _, _ in hasil for x in r[k]]
    baris, blok = U.rangka(jumlah('pendapatan') + ELIM, jumlah('beban_pokok') + ELIM_HPP, jumlah('persediaan'), jumlah('beban_jual'))
    lapis_umum = []
    if any(t.get('_ada') for *_, t in hasil):
        assert UT is not None, 'spek lengkapi butuh UT = susunan_umum_tambah'
        arg = {}
        for k in LENGKAPI:
            if any(k in t for *_, t in hasil):
                arg[k] = [x for *_, t in hasil for x in t.get(k, [])]
                if k in GANTI_IF:                       # engine tanpa daftar ini tetap menyumbang ekspornya per baris
                    kode, ek, lab = GANTI_IF[k]
                    arg[k] += [(f'{m[0].E.split(".")[1]}_{kode}', m[0].E + ek, f'{lab}, {m[1].lower()}') for m, (*_, t) in zip(mesin, hasil) if k not in t]
        if any('investasi' in t for *_, t in hasil):
            arg['investasi'] = {k: [x for *_, t in hasil for x in t.get('investasi', {}).get(k, [])] for k in INVESTASI}
            for m, (*_, t) in zip(mesin, hasil):
                if 'investasi' in t: continue
                e = m[0].E.split('.')[1]; n = m[1].lower()
                arg['investasi']['saldo'].append((f'{e}_INVESTASI', m[0].E + 'IF_INVESTASI', f'Investasi engine, {n}'))
                arg['investasi']['usaha'].append((f'{e}_PDPT_INV_USAHA', m[0].E + 'IF_PDPT_INVESTASI_USAHA', f'Pendapatan investasi usaha, {n}'))
                arg['investasi']['lain'].append((f'{e}_PDPT_INV_LAIN', m[0].E + 'IF_PDPT_INVESTASI_LAIN', f'Pendapatan investasi lain, {n}'))
                arg['investasi']['oci'].append((f'{e}_OCI_INV', m[0].E + 'IF_OCI_INVESTASI', f'OCI investasi, {n}'))
        baris, blok = UT.lengkapi(baris, blok, **arg)
        lapis_umum = [UT]
    rangka = dict(BARIS=baris, BLOK=blok)
    mod0 = mesin[0][0]
    asumsi_umum = [jd for jd in mod0.URUT_BLOK['Asumsi'] if jd in {j for j, _ in U.BLOK['Asumsi']}]
    # urutan sheet: Asumsi, Asumsi per engine, lalu tiap jenis sheet milik engine (urutan URUT_SHEET engine) untuk semua engine, lalu sheet umum
    urut = ['Asumsi'] + [m['Asumsi'] for _, _, m, _, _ in hasil]
    jenis = [sh for m, (_, _, mk, _, _) in zip(mesin, hasil) for sh in list(m[0].URUT_SHEET) + [x for x in mk if x not in m[0].URUT_SHEET] if sh in mk and sh != 'Asumsi']
    for sh in dict.fromkeys(jenis): urut += [mk[sh] for _, _, mk, _, _ in hasil if sh in mk]
    urut += list(dict.fromkeys(sh for m in mesin for sh in m[0].URUT_SHEET if sh != 'Asumsi' and sh not in jenis))
    # cek registry tanpa pembulatan ditampilkan di blok sendiri (sebelum HITUNGAN); HITUNGAN memuat versi BULAT(ABS()) yang dijumlah 'Jumlah cek'
    bersama = dict(URUT_SHEET=urut, URUT_BLOK={'Asumsi': asumsi_umum},
                   BARIS={C+'SDM_BERSAMA': R('BULAT(ABS(L1.9.CEK_SDM_BERSAMA))', 'Cek biaya bersama habis terbagi ke engine', tipe='CEK'),
                          C+'REKON_PDPT_GABUNG': R('BULAT(ABS(L1.15.PENDAPATAN - JUMLAH_c(L2.IF.PDPT_NETO[c]) - L2.IF.PDPT_SAMPINGAN + L2.IF.PDPT_INTERNAL))',
                                                   'Cek pendapatan laporan = ekspor semua engine', tipe='CEK'),
                          C+'REKON_HPP_GABUNG': R('BULAT(ABS(L1.15.HPP - L2.IF.HPP + L2.IF.PDPT_INTERNAL))', 'Cek beban pokok laporan = ekspor semua engine', tipe='CEK')},
                   SISIP_BLOK=[('Cek', 'BATAS OPERASI', (BLOK_CEK, ['L1.9.CEK_SDM_BERSAMA']))],
                   SISIP=[('Cek', 'HITUNGAN', None, [C+'SDM_BERSAMA', C+'REKON_PDPT_GABUNG', C+'REKON_HPP_GABUNG'])] +
                         [('Cek', BLOK_CEK, None, t['_info']) for *_, t in hasil if t.get('_info')])
    out = U.gabung(U, rangka, *lapis_umum, *[x for l, _, _, _, _ in hasil for x in l], bersama, khusus)
    # baris bukan milik engine (misal KALENDER DAN INDEKS di sheet Penjualan tiap engine) ditempatkan sekali saja: yang pertama dipakai
    sudah, sheet = set(), []
    for sh, bl in out['SHEET']:
        bl2 = []
        for jd, ids in bl:
            ids2 = [q for q in ids if idb(q).startswith(('L2.E', 'AWAL:')) or idb(q) not in sudah]
            sudah |= {idb(q) for q in ids}
            if ids2: bl2.append((jd, ids2))
        sheet.append((sh, bl2))
    out['SHEET'] = sheet
    return out


# ---------- spek baku per engine dan blok pilihan (sama dengan cara pakai di paket satu engine; lihat komentar blok di susunan_e<n>.py)
def _gab(*ds):
    o = {}
    for d in ds:
        for k, v in (d or {}).items():
            if v is None: continue
            if k == 'investasi': o[k] = v
            else: o[k] = list(o.get(k, [])) + list(v)
    return o
_g = lambda m, *n: [x for k in n for x in getattr(m, k, [])]
_ko = lambda x: f'JUMLAH_o(L2.E5.{x}[o])'
PILIHAN = {  # (engine, nama blok) -> fungsi(modul) -> potongan spek; lengkapi digabung
 ('E2', 'OPSI'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_OPSI, persediaan=m.PERSEDIAAN_OPSI, lengkapi=dict(aset_lancar_lain=m.ASET_LANCAR_LAIN, liab_lain=m.LIAB_LAIN)),
 ('E2', 'CUKAI'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_CUKAI, persediaan=m.PERSEDIAAN_CUKAI, lengkapi=dict(keuangan_lain=m.KEUANGAN_CUKAI, liab_lain=m.LIAB_CUKAI)),
 ('E2', 'LISENSI'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_LISENSI, lengkapi=_gab(dict(liab_lain=m.LIAB_LISENSI), m.TAMBAH_LISENSI)),
 ('E3', 'KONTRAK'): lambda m: dict(pendapatan=m.PENDAPATAN_KONTRAK[len(m.PENDAPATAN):], lengkapi=dict(aset_lancar_lain=m.ASET_LANCAR_LAIN, liab_lain=m.LIAB_LAIN)),
 ('E3', 'ASET_LAIN'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_ASET_LAIN, lengkapi=m.TAMBAH_ASET_LAIN),
 ('E3', 'PUNGUT'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_PUNGUT, persediaan=m.PERSEDIAAN_PUNGUT, lengkapi=m.TAMBAH_PUNGUT),
 ('E3', 'KEMASAN'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_KEMASAN, lengkapi=m.TAMBAH_KEMASAN),
 ('E3', 'HAK_BAHAN'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_HAK_BAHAN, lengkapi=dict(aset_lancar_lain=m.ASET_LANCAR_HAK_BAHAN)),
 ('E3', 'JUAL_KHUSUS'): lambda m: dict(beban_jual=m.BEBAN_JUAL_KHUSUS),
 ('E2', 'JUAL_KHUSUS'): lambda m: dict(beban_jual=m.BEBAN_JUAL_KHUSUS),
 # E5: paket satu engine memakai perluas (susunan_ops40) dan konsesi_luas/properti; di sini dinyatakan dengan daftar lengkapi yang setara.
 # Bunga dikapitalisasi sudah masuk laba sebelum pajak lewat L2.IF.BUNGA_DIKAPITALISASI di lengkapi; barisnya tampil sebagai info cek.
 ('E5', 'KONSESI'): lambda m: dict(pendapatan=m.PENDAPATAN_KONSESI, beban_pokok=m.BEBAN_POKOK_KONSESI,
                                   lengkapi=dict(aset_lancar_lain=m.ASET_LANCAR_KONSESI + [('PIUT_KONS', _ko('SALDO_PIUT_KONS'), 'Aset keuangan konsesi')],
                                                 liab_lain=m.LIAB_KONSESI, pl_lain=m.PL_KONSESI,
                                                 keuangan_lain=[('AKRESI_LIAB', _ko('AKRESI_LIAB'), 'Akresi liabilitas konsesi'),
                                                                ('AKRESI_PROVISI', _ko('AKRESI_PROVISI'), 'Akresi provisi pemeliharaan besar')],
                                                 aset_tetap_lain=[('HAK', _ko('SALDO_HAK'), 'Hak pengusahaan konsesi')],
                                                 investasi_lain=[('HAK', 'L1.0.NOL - ' + _ko('TAMBAH_HAK'), 'Penambahan hak konsesi')]),
                                   baris_info=[('BUNGA_KAP', 'L1.0.NOL - ' + _ko('BUNGA_KAPITAL'), 'Bunga dikapitalisasi ke hak konsesi (info)')]),
 ('E5', 'SEWA'): lambda m: dict(pendapatan=m.PENDAPATAN_SEWA, lengkapi=dict(aset_lancar_lain=m.ASET_LANCAR_SEWA,
                                aset_tetap_lain=[('PROPERTI', 'L2.E5.SALDO_PROPERTI', 'Properti investasi')],
                                investasi_lain=[('PROPERTI', 'L1.0.NOL - L2.E5.CAPEX_PROPERTI', 'Perolehan properti investasi')])),
 ('E7', 'KEMBANG'): lambda m: dict(lengkapi={k: v for k, v in m.TAMBAH_KEMBANG.items() if k not in m.TAMBAH}),
 ('E5', 'KONTEN'): lambda m: dict(beban_pokok=m.BEBAN_POKOK_KONTEN, lengkapi=dict(aset_lancar_lain=m.ASET_LANCAR_KONTEN)),   # pustaka konten (OPS-69)
}


def spek(mod, *blok):
    """Spek baku satu engine untuk gabung: daftar rangka dan lengkapi seperti paket satu engine, ditambah blok pilihan yang disebut
    (misal spek(E2, 'OPSI', 'CUKAI')). Engine yang paket satu enginenya memakai lengkapi selalu mendapat spek lengkapi."""
    e = mod.E.split('.')[1]
    if hasattr(mod, 'TAMBAH'): dasar = dict(lengkapi=dict(mod.TAMBAH))
    elif any(hasattr(mod, k) for k in ('KEUANGAN_LAIN', 'PL_LAIN')) or e == 'E5':
        dasar = dict(lengkapi={k.lower(): getattr(mod, k) for k in ('KEUANGAN_LAIN', 'ASET_LANCAR_LAIN', 'LIAB_LAIN', 'PL_LAIN') if hasattr(mod, k)})
    else: dasar = {}
    o = dict(pendapatan=list(mod.PENDAPATAN), beban_pokok=list(mod.BEBAN_POKOK), persediaan=list(mod.PERSEDIAAN),
             beban_jual=list(getattr(mod, 'BEBAN_JUAL_LAIN', [])), blok=[])
    if 'lengkapi' in dasar: o['lengkapi'] = dasar['lengkapi']
    for b in blok:
        p = PILIHAN[(e, b)](mod)
        if b in vars(mod) and isinstance(getattr(mod, b), dict): o['blok'].append(getattr(mod, b))
        for k in ('pendapatan', 'beban_pokok', 'persediaan', 'beban_jual', 'baris_info'):
            o[k] = list(o.get(k, [])) + list(p.get(k, []))
        if 'lengkapi' in p: o['lengkapi'] = _gab(o.get('lengkapi'), p['lengkapi'])
    if e == 'E5' and 'KONSESI' in blok and 'SEWA' in blok:     # cek hak dan properti digabung (temuan OPS-76, susunan_e5.konsesi_sewa)
        ks = dict(zip(('KONSESI', 'SEWA'), mod.konsesi_sewa(mod.KONSESI, mod.SEWA)))
        o['blok'] = [ks['KONSESI'] if b is mod.KONSESI else ks['SEWA'] if b is mod.SEWA else b for b in o['blok']]
    return o


def ringkas_cek(wb, peta, g, a, hitungan):
    """Seperti susunan_umum.ringkas_cek, tetapi baris cek HITUNGAN yang 'tetap' (nilai hanya di kolom D) ikut dijumlah 'Jumlah cek'.
    Ditemukan di OPS-62 (cek porsi biaya bersama dari isian konstan). Mengembalikan baris 'Jumlah cek'."""
    rcek = U_ringkas(wb, peta, g, a, hitungan)
    ws = wb['Cek']; tetap = sorted(v[1] for k, v in peta.items() if k.split('|')[0] in hitungan and v[0] == 'Cek' and v[2] == 'tetap')
    if tetap: ws.cell(rcek, 4).value += ''.join(f'+D{r}' for r in tetap)
    return rcek
