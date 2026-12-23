"""Bangkitkan templat KOSONG back test data nyata untuk satu paket.

Pakai:
  python3 -I buat_templat.py <KODE> <folder keluar> [--periode 2026-01..2026-06 | --periode 2026-01,2026-02]
                             [--anggota <anggota.csv terisi>] [--akar <folder backtest>]

Bahan (dibaca dari <akar>/<KODE>/): DAFTAR-INPUT.csv, POS-LAPORAN.csv, AKUN-TB.csv (bila tidak ada:
paket/akun-tb-usulan.csv), paket/registry-*.csv (catatan, sumber_aktual, pemilik, rumus untuk nama anggota
yang dirujuk dan baris yang dibaca AWAL), ISIAN-MINIMUM.md bila ada (kelas WAJIB/DIANJURKAN/AMAN KOSONG).

Keluaran (semua tanpa angka nilai; label periode bukan nilai):
  isian-driver.csv   id, indeks, periode, nilai  + kolom bantu_*
  anggota.csv        dimensi, lingkup, anggota, atribut + kolom bantu_*
  saldo-awal.csv     id, indeks, nilai + kolom bantu_*
  peta-akun.csv      akun_usulan, nama_akun_usulan, jenis_akun_usulan, kode_akun_perusahaan, grup_banding + bantu_*
  tb-aktual.csv      kode_akun, nama_akun, AWAL, <periode...> (hanya judul kolom)
  periode.csv        periode, hari_kalender, status
Kolom berawalan `bantu_` tidak dibaca mesin maupun pembanding; hanya penjelas. Spesifikasi: FORMAT-PEMBANDING.md.
Semua isi berstatus usulan."""
import csv, glob, os, re, sys
from collections import OrderedDict, defaultdict

AKAR_BAKU = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backtest')


def argumen(av):
    pos, opt = [], {}
    i = 0
    while i < len(av):
        if av[i].startswith('--'):
            k = av[i][2:]
            if '=' in k:
                k, v = k.split('=', 1)
            else:
                i += 1
                v = av[i] if i < len(av) else ''
            opt[k] = v
        else:
            pos.append(av[i])
        i += 1
    return pos, opt


def baca(p):
    with open(p, encoding='utf-8') as f:
        return [{k: (v or '') for k, v in r.items()} for r in csv.DictReader(f)]


def tulis(p, kolom, baris):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=kolom)
        w.writeheader()
        for b in baris:
            w.writerow({k: b.get(k, '') for k in kolom})


def deret_periode(s):
    s = s.strip()
    if '..' in s:
        a, b = s.split('..')
        ya, ma = map(int, a.split('-')); yb, mb = map(int, b.split('-'))
        out = []
        while (ya, ma) <= (yb, mb):
            out.append(f'{ya:04d}-{ma:02d}')
            ma += 1
            if ma == 13:
                ya, ma = ya + 1, 1
        return out
    out = [x.strip() for x in s.split(',') if x.strip()]
    for x in out:
        if not re.fullmatch(r'\d{4}-\d{2}', x):
            sys.exit(f'periode tidak berformat YYYY-MM: {x}')
    return out


def lingkup_id(i):
    """Lingkup dari id baris: L1 / L2.IF -> L1, L2.E<n> -> E<n>, L3 -> L3."""
    b = i.split('.')
    if b[0] == 'L1':
        return 'L1'
    if b[0] == 'L2':
        return 'L1' if b[1] == 'IF' else b[1]
    return 'L3'


def huruf(dim):
    return [x.strip() for x in dim.replace(';', ',').split(',') if x.strip() and x.strip() != '-']


# sumber data yang disarankan menurut kode langkah proses registry (kolom `langkah`)
LANGKAH = {
    'PAY': 'Data SDM dan penggajian (daftar gaji, rekap kehadiran, iuran)',
    'PRD': 'Laporan produksi (lembar batch, rekap jam mesin dan jam orang, resep standar)',
    'PR': 'Laporan produksi per tahap (lembar kerja stasiun, timbangan, meter)',
    'OP': 'Laporan operasi per aktivitas (rekap volume, trip, jam layanan)',
    'R2C': 'Penjualan dan penagihan (faktur, daftar harga, kebijakan potongan, umur piutang)',
    'P2P': 'Pembelian dan utang (faktur pemasok, PO, umur utang)',
    'INV': 'Persediaan (kartu stok, hasil opname)',
    'EXP': 'Buku besar beban dan anggaran beban',
    'ACR': 'Jurnal akrual dan tutup buku bulanan',
    'FA': 'Register aset tetap dan rencana capex',
    'LSE': 'Kontrak sewa',
    'TRS': 'Treasuri (rekening koran, perjanjian kredit, jadwal angsuran)',
    'TAX': 'Pajak (SPT Masa, peraturan tarif, rekonsiliasi fiskal)',
    'LAP': 'Data makro atau eksternal (inflasi, kurs, upah minimum)',
    'FSCP': 'Kalender tutup buku dan status periode',
    'IC': 'Rekonsiliasi antar entitas',
    'EQ': 'Akta dan keputusan pemegang saham (setoran modal, dividen)',
    'ITGC': 'Sistem informasi (pemetaan akun, master data)',
}
SATUAN = [
    (lambda s: s.startswith('Rp/') or s.startswith('USD/'), 'Daftar harga, faktur, atau kontrak'),
    (lambda s: s == 'Rp', 'Buku besar (rata-rata bulanan) atau anggaran'),
    (lambda s: s == '%', 'Kebijakan, kontrak, peraturan, atau rasio historis buku besar'),
    (lambda s: s in ('hari', 'bulan'), 'Kebijakan atau data historis (umur piutang/utang/stok)'),
    (lambda s: s in ('orang',), 'Data SDM (jumlah karyawan)'),
    (lambda s: s in ('teks', 'daftar', 'tanggal'), 'Master data atau register'),
]


def sumber_saran(reg, r):
    s = reg.get('sumber_aktual', '').strip()
    if s:
        return s
    kode = r.get('langkah', '').strip().split(' ')[0].rstrip(';')
    kode = kode.split('-')[0]
    if kode in LANGKAH:
        return LANGKAH[kode]
    for uji, teks in SATUAN:
        if uji(r.get('satuan', '').strip()):
            return teks
    return 'Data operasi terkait (lihat bantu_catatan)'


def kelas_isian_minimum(path, ids):
    """Kelas per id dari ISIAN-MINIMUM.md bila ada: bagian berjudul WAJIB, DIANJURKAN, AMAN KOSONG."""
    if not os.path.exists(path):
        return {}
    kelas, sek = {}, None
    pola = re.compile(r'\b(L[123]\.[A-Z0-9_]+\.[A-Z0-9_]+(?:\.[A-Z0-9_]+)*)|\b([A-Z][A-Z0-9_]{2,})\b')
    for baris in open(path, encoding='utf-8'):
        if baris.startswith('## '):
            j = baris.upper()
            sek = ('WAJIB' if 'WAJIB' in j else 'DIANJURKAN' if 'DIANJURKAN' in j
                   else 'AMAN KOSONG' if 'AMAN KOSONG' in j else None)
            continue
        if not sek:
            continue
        awal = None
        for m in pola.finditer(baris):
            if m.group(1):
                i = m.group(1)
                awal = i.rsplit('.', 1)[0]
            elif awal:
                i = awal + '.' + m.group(2)
            else:
                continue
            if i in ids and i not in kelas:
                kelas[i] = sek
    return kelas


def ref_awal(rumus):
    out = set()
    for m in re.finditer(r'\b(AWAL|SEBELUM_YTD)\(', rumus):
        d, j = 0, m.end() - 1
        for k in range(j, len(rumus)):
            if rumus[k] == '(':
                d += 1
            elif rumus[k] == ')':
                d -= 1
                if d == 0:
                    out |= set(re.findall(r'\b(L[123]\.[A-Z0-9_]+\.[A-Z0-9_]+)', rumus[j:k]))
                    break
    return out


def main():
    pos, opt = argumen(sys.argv[1:])
    if len(pos) != 2:
        sys.exit(__doc__)
    kode, keluar = pos
    akar = opt.get('akar') or AKAR_BAKU
    D = os.path.join(akar, kode)
    if not os.path.isdir(D):
        sys.exit(f'folder paket tidak ada: {D}')
    if opt.get('periode'):
        periode = deret_periode(opt['periode'])
    else:
        periode = deret_periode('2027-01..2027-03')
        print('PERINGATAN: --periode tidak diberikan; dipakai label 2027-01..2027-03. Untuk back test data nyata '
              'beri bulan historis yang diuji, mis. --periode 2026-01..2026-06.')
    os.makedirs(keluar, exist_ok=True)

    daftar = baca(os.path.join(D, 'DAFTAR-INPUT.csv'))
    reg = {}
    for f in sorted(glob.glob(os.path.join(D, 'paket', 'registry-*.csv'))):
        for r in baca(f):
            reg.setdefault(r['id'], r)
    if not reg:
        sys.exit(f'registry paket tidak ditemukan di {D}/paket')
    akun_p = os.path.join(D, 'AKUN-TB.csv')
    if not os.path.exists(akun_p):
        akun_p = os.path.join(D, 'paket', 'akun-tb-usulan.csv')
    akun = baca(akun_p)
    pos_lap = baca(os.path.join(D, 'POS-LAPORAN.csv')) if os.path.exists(os.path.join(D, 'POS-LAPORAN.csv')) else []
    ids = {r['id'] for r in daftar}
    kelas_im = kelas_isian_minimum(os.path.join(D, 'ISIAN-MINIMUM.md'), ids)

    # --- lingkup huruf dan pengisi lapis 3 (masuk_ke)
    dim_rows = [r for r in daftar if r['tipe'] == 'DIMENSI' and huruf(r['dimensi'])]
    diisi_l3 = defaultdict(list)       # id tujuan -> [(id L3, selektor)]
    lingkup_l3 = defaultdict(set)      # huruf -> lingkup engine yang diisi DIMENSI L3
    for r in daftar:
        mk = r.get('masuk_ke', '').strip()
        if not mk:
            continue
        m = re.match(r'(L[123]\.[A-Z0-9_]+\.[A-Z0-9_]+)(?:\[(.*)\])?', mk)
        if not m:
            continue
        diisi_l3[m.group(1)].append((r['id'], m.group(2) or ''))
        if r['tipe'] == 'DIMENSI':
            for x in huruf(r['dimensi']):
                lingkup_l3[x].add(lingkup_id(m.group(1)))

    def lingkup_baris(i, x):
        """Lingkup tempat huruf x baris i dibaca (penyederhanaan MESIN.md §3.1, untuk templat)."""
        lk = lingkup_id(i)
        if lk != 'L3':
            return lk
        mk = reg.get(i, {}).get('masuk_ke', '') or next((r['masuk_ke'] for r in daftar if r['id'] == i), '')
        if mk:
            return lingkup_id(mk)
        c = sorted(lingkup_l3.get(x, []))
        return c[0] if len(c) == 1 else ('/'.join(c) if c else 'L3')

    # --- anggota dari berkas pengguna (opsional), untuk mengembangkan indeks
    anggota = defaultdict(list)
    if opt.get('anggota'):
        for r in baca(opt['anggota']):
            if r.get('anggota', '').strip():
                anggota[(r['dimensi'].strip(), r['lingkup'].strip())].append(r['anggota'].strip())

    def daftar_anggota(x, lk):
        for l in lk.split('/'):
            if anggota.get((x, l)):
                return anggota[(x, l)]
        if x == 'c' and lk == 'L1':
            gab = []
            for (h, l), v in anggota.items():
                if h == 'c':
                    gab += [a for a in v if a not in gab]
            if gab:
                return gab
        return None

    def indeks_semua(i, dims):
        if not dims:
            return ['']
        kombinasi = ['']
        for x in dims:
            ag = daftar_anggota(x, lingkup_baris(i, x))
            pilihan = [f'{x}={a}' for a in ag] if ag else [f'{x}=<isi anggota {x}>']
            kombinasi = [(k + '|' if k else '') + p for k in kombinasi for p in pilihan]
        return kombinasi

    # --- kelas tiap input
    def kelas(r):
        i = r['id']
        cat = (reg.get(i, {}).get('catatan', '') or r.get('catatan', '')).lower()
        catat = []
        if i in diisi_l3:
            pengisi = '; '.join(f"{a}{' [' + s + ']' if s else ''}" for a, s in diisi_l3[i])
            if any(not s for _, s in diisi_l3[i]):
                return 'JANGAN DIISI (diisi lapis 3)', f'diisi lewat {pengisi}; isi baris lapis 3-nya'
            catat.append(f'sel {pengisi} diisi lapis 3; sel lain dibaca dari isian ini')
        if i in kelas_im:
            return kelas_im[i] + ' (ISIAN-MINIMUM)', '; '.join(catat)
        if r['tipe'] == 'AKTUAL':
            reg_teks = r['satuan'] in ('teks', 'tanggal') or i.endswith('_AWAL')
            return ('AKTUAL REGISTER (dibaca di semua bulan)' if reg_teks
                    else 'AKTUAL (hanya dibaca di bulan berstatus AKTUAL)'), '; '.join(catat)
        if 'netral' in cat or 'kosong berarti' in cat:
            return 'AMAN KOSONG (menurut catatan registry)', '; '.join(catat)
        return 'BELUM DIKLASIFIKASI', '; '.join(catat)

    # 1. isian-driver.csv
    kol_isian = ['id', 'indeks', 'periode', 'nilai', 'bantu_label', 'bantu_satuan', 'bantu_tipe', 'bantu_dimensi',
                 'bantu_kelas', 'bantu_sumber_saran', 'bantu_pemilik_data', 'bantu_boleh_bintang', 'bantu_catatan']
    out = []
    for r in daftar:
        if r['tipe'] not in ('ASUMSI', 'AKTUAL'):
            continue
        i = r['id']
        g = reg.get(i, {})
        kl, tambahan = kelas(r)
        catatan = (g.get('catatan', '') or r.get('catatan', '')).replace('\n', ' ').strip()
        if tambahan:
            catatan = (catatan + ' | ' if catatan else '') + tambahan
        bintang = 'ya' if (r['satuan'] in ('teks', 'tanggal', 'daftar') or r['arus_saldo'] == 'TEKS'
                           or r['tipe'] == 'AKTUAL' and kl.startswith('AKTUAL REGISTER')) else ''
        for ix in indeks_semua(i, huruf(r['dimensi'])):
            for p in periode:
                out.append(dict(id=i, indeks=ix, periode=p, nilai='', bantu_label=r['label_id'],
                                bantu_satuan=r['satuan'], bantu_tipe=r['tipe'], bantu_dimensi=r['dimensi'],
                                bantu_kelas=kl, bantu_sumber_saran=sumber_saran(g, r),
                                bantu_pemilik_data=g.get('pemilik', ''), bantu_boleh_bintang=bintang,
                                bantu_catatan=catatan))
    tulis(os.path.join(keluar, 'isian-driver.csv'), kol_isian, out)
    n_isian = len(out)

    # 2. anggota.csv
    wajib_nama = defaultdict(set)   # (huruf, lingkup) -> nama anggota yang dirujuk rumus
    atr_saran = defaultdict(set)    # (huruf, lingkup) -> id atribut
    for i, g in reg.items():
        teks = (g.get('rumus', '') + ' ' + g.get('masuk_ke', ''))
        for m in re.finditer(r'(L[123]\.[A-Z0-9_]+\.[A-Z0-9_]+)\[([^\]]*)\]', teks):
            tgt = m.group(1)
            for bag in m.group(2).split(','):
                bag = bag.strip()
                mm = re.fullmatch(r'([a-z])\s*:\s*(L[123]\.[A-Z0-9_.]+)\s*=\s*(.+)', bag)
                if mm:
                    atr_saran[(mm.group(1), lingkup_baris(tgt, mm.group(1)))].add(mm.group(2))
                    continue
                mm = re.fullmatch(r'([a-z])\s*=\s*([^=]+)', bag)
                if mm and not re.fullmatch(r'[a-z]', mm.group(2).strip()) and not mm.group(2).strip().startswith('L'):
                    wajib_nama[(mm.group(1), lingkup_baris(tgt, mm.group(1)))].add(mm.group(2).strip())
    for r in daftar:   # baris teks berdimensi satu huruf: calon atribut anggota
        hs = huruf(r['dimensi'])
        if r['tipe'] == 'ASUMSI' and len(hs) == 1 and (r['arus_saldo'] == 'TEKS' or r['satuan'] == 'teks'):
            atr_saran[(hs[0], lingkup_baris(r['id'], hs[0]))].add(r['id'])
    susun = {}   # (huruf, lingkup) -> keterangan urutan anggota menurut SUSUN_x
    for g in reg.values():
        for m in re.finditer(r'SUSUN_([a-z])\(([^)]*)\)', g.get('rumus', '')):
            arg = [a.strip() for a in m.group(2).split(',') if a.strip()]
            if arg:
                lab = [reg.get(a, {}).get('label_id', a) for a in arg]
                susun[(m.group(1), lingkup_id(arg[0]))] = (
                    f'jumlah anggota WAJIB sama dengan jumlah pool berikut, urutan tetap mengikuti SUSUN_{m.group(1)}: ' + '; '.join(lab))
    kol_ag = ['dimensi', 'lingkup', 'anggota', 'atribut', 'bantu_baris_dimensi', 'bantu_keterangan',
              'bantu_atribut_saran', 'bantu_nama_wajib']
    ag_out, sudah = [], set()
    engine = sorted({lingkup_id(r['id']) for r in daftar if lingkup_id(r['id']).startswith('E')})
    for r in dim_rows:
        if r['id'] in diisi_l3 and any(a for a, _ in diisi_l3[r['id']]):
            continue          # DIMENSI engine diisi DIMENSI lapis 3: anggota ditulis sekali, di lingkup engine
        for x in huruf(r['dimensi']):
            lk = lingkup_baris(r['id'], x)
            if (x, lk) in sudah:
                continue
            sudah.add((x, lk))
            cat = (reg.get(r['id'], {}).get('catatan', '') or r.get('catatan', '')).replace('\n', ' ')
            if (x, lk) in susun:
                cat = susun[(x, lk)] + (' | ' + cat if cat else '')
            saran = ';'.join(sorted(atr_saran.get((x, lk), [])))
            ag_out.append(dict(dimensi=x, lingkup=lk, bantu_baris_dimensi=r['id'], bantu_keterangan=cat,
                               bantu_atribut_saran=saran))
            for nm in sorted(wajib_nama.get((x, lk), [])):
                ag_out.append(dict(dimensi=x, lingkup=lk, anggota=nm, bantu_baris_dimensi=r['id'],
                                   bantu_keterangan='nama ini dirujuk rumus registry; tulis persis atau hapus baris bila tidak ada',
                                   bantu_atribut_saran=saran, bantu_nama_wajib='ya'))
    if len(engine) > 1 and ('c', 'L1') not in sudah:
        ag_out.append(dict(dimensi='c', lingkup='L1', bantu_baris_dimensi='(tanpa baris DIMENSI)',
                           bantu_keterangan='paket multi-engine: kanal bersama lapis 1 = gabungan kanal semua engine (MESIN.md §3.1)'))
    p_ag = os.path.join(keluar, 'anggota.csv')
    if opt.get('anggota') and os.path.exists(p_ag) and os.path.samefile(p_ag, opt['anggota']):
        print('  anggota.csv tidak ditimpa (berkas itu yang diberikan lewat --anggota)')
    else:
        tulis(p_ag, kol_ag, ag_out)

    # 3. saldo-awal.csv: baris SALDO + baris non-SALDO yang dibaca lewat AWAL/SEBELUM_YTD (kecuali subtotal dan teks)
    dibaca_awal = set()
    for g in reg.values():
        dibaca_awal |= ref_awal(g.get('rumus', ''))
    kol_sa = ['id', 'indeks', 'nilai', 'bantu_label', 'bantu_satuan', 'bantu_jenis_baris', 'bantu_akun', 'bantu_kelas']
    sa_out = []
    for i, g in reg.items():
        if g['arus_saldo'] == 'SALDO':
            jenis, kl = 'SALDO', 'isi saldo pembuka bila ada (kosong = nol)'
        elif i in dibaca_awal and g['arus_saldo'] not in ('SUBTOTAL', 'TEKS') and g['tipe'] != 'DIMENSI':
            if g['arus_saldo'] == 'KUANTITAS':
                jenis, kl = 'KUANTITAS dibaca AWAL', 'isi kuantitas pembuka (mis. stok) bila saldo nilainya diisi'
            else:
                jenis, kl = f"{g['arus_saldo']} dibaca AWAL", 'pilihan: nilai bulan sebelum horizon'
        else:
            continue
        for ix in indeks_semua(i, huruf(g['dimensi'])):
            sa_out.append(dict(id=i, indeks=ix, bantu_label=g['label_id'], bantu_satuan=g['satuan'],
                               bantu_jenis_baris=jenis, bantu_akun=g.get('akun_penampung', ''), bantu_kelas=kl))
    tulis(os.path.join(keluar, 'saldo-awal.csv'), kol_sa, sa_out)

    # 4. peta-akun.csv
    dipakai = defaultdict(set)
    for i, g in reg.items():
        a = g.get('akun_penampung', '').strip()
        if a.startswith('TB:'):
            dipakai[a[3:]].add(i)
    pos_akun = defaultdict(list)
    for r in pos_lap:
        a = r.get('akun_penampung', '').strip()
        if a.startswith('TB:'):
            pos_akun[a[3:]].append(r['id'])
    klp = {'aset': 'NERACA', 'liabilitas': 'NERACA', 'ekuitas': 'NERACA', 'pendapatan': 'LABA RUGI',
           'beban': 'LABA RUGI'}
    kol_peta = ['akun_usulan', 'nama_akun_usulan', 'jenis_akun_usulan', 'kode_akun_perusahaan', 'grup_banding',
                'bantu_kelompok_laporan', 'bantu_dipakai_paket', 'bantu_pos_laporan', 'bantu_nama_akun_perusahaan',
                'bantu_catatan']
    peta = []
    for a in akun:
        nama = a['nama'].replace('\n', ' ')
        peta.append(dict(akun_usulan=a['kunci'], nama_akun_usulan=nama, jenis_akun_usulan=a['jenis'],
                         bantu_kelompok_laporan=klp.get(a['jenis'], 'MEMO'),
                         bantu_dipakai_paket='ya' if a['nama'] in dipakai else 'tidak',
                         bantu_pos_laporan=';'.join(pos_akun.get(a['nama'], []))))
    tulis(os.path.join(keluar, 'peta-akun.csv'), kol_peta, peta)

    # 5. tb-aktual.csv (judul saja) dan 6. periode.csv
    tulis(os.path.join(keluar, 'tb-aktual.csv'), ['kode_akun', 'nama_akun', 'AWAL'] + periode, [])
    tulis(os.path.join(keluar, 'periode.csv'), ['periode', 'hari_kalender', 'status'],
          [dict(periode=p, status='BP') for p in periode])

    from collections import Counter
    ck = Counter(o['bantu_kelas'] for o in out if o['periode'] == periode[0])
    print(f'{kode}: {len(periode)} periode ({periode[0]}..{periode[-1]}), akun usulan {len(peta)}')
    print(f'  isian-driver.csv  {n_isian} baris ({sum(1 for r in daftar if r["tipe"] in ("ASUMSI", "AKTUAL"))} input)')
    for k, v in sorted(ck.items()):
        print(f'      {v:>4} sel per periode  {k}')
    print(f'  anggota.csv       {len(ag_out)} baris; saldo-awal.csv {len(sa_out)} baris; peta-akun.csv {len(peta)} baris')
    sisa = sum(1 for o in out if '<isi anggota' in o['indeks'])
    if sisa:
        print(f'  {sisa} baris isian masih berindeks <isi anggota ...>: isi anggota.csv lalu jalankan ulang dengan --anggota')


if __name__ == '__main__':
    main()
