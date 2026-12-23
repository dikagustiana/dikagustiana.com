"""Bandingkan saldo TB hasil mesin dengan TB aktual perusahaan, per akun per periode.

Pakai:
  python3 -I banding_aktual.py <folder keluaran mesin> <tb-aktual.csv> <peta-akun.csv> <keluar.csv> [--tb-awal <tb_awal.csv>]

- Model: <folder keluaran>/tb_akhir.csv (akun usulan, debit positif).
- Aktual: tb-aktual.csv, format lebar (kode_akun, nama_akun, AWAL, <YYYY-MM>...) atau panjang
  (kode_akun, nama_akun, periode, saldo). Debit positif, kredit negatif.
- Peta: peta-akun.csv (akun_usulan, kode_akun_perusahaan dipisah `;`, grup_banding opsional).
- --tb-awal: tb_awal.csv masukan mesin, untuk menghitung mutasi model bulan pertama.

Keluaran:
- <keluar.csv>: satu baris per kunci banding per periode. selisih = model - aktual (sisi yang tidak ada dihitung nol,
  dan statusnya menjelaskan), selisih_mutlak = |selisih|, selisih_persen = selisih / |aktual| x 100 (kosong bila
  aktual nol atau tidak ada). Juga mutasi bulan (saldo bulan ini - bulan lalu).
- <keluar>_ringkas.csv: jumlah per kelompok laporan, jenis akun, dan periode, beserta hitungan status.
Tidak ada ambang, tidak ada lulus/gagal: status hanya menyatakan ketersediaan data. Penilaian wajar atau tidak ada pada pemilik."""
import csv, os, re, sys
from collections import OrderedDict, defaultdict
from decimal import Decimal, InvalidOperation, getcontext
getcontext().prec = 60
NOL = Decimal(0)
KLP = {'aset': 'NERACA', 'liabilitas': 'NERACA', 'ekuitas': 'NERACA', 'pendapatan': 'LABA RUGI', 'beban': 'LABA RUGI'}


def baca(p):
    with open(p, encoding='utf-8-sig') as f:
        return [{(k or '').strip(): (v or '').strip() for k, v in r.items()} for r in csv.DictReader(f)]


def dec(s):
    s = (s or '').strip()
    if s == '':
        return None
    try:
        return Decimal(s)
    except InvalidOperation:
        return 'GALAT'


def fmt(d):
    if d is None:
        return ''
    if isinstance(d, str):
        return d
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def kode_list(s):
    return [k.strip() for k in s.replace(',', ';').split(';') if k.strip()]


def bulan_lalu(p):
    y, m = map(int, p.split('-'))
    return f'{y - 1:04d}-12' if m == 1 else f'{y:04d}-{m - 1:02d}'


def main():
    av = sys.argv[1:]
    opt = {}
    if '--tb-awal' in av:
        i = av.index('--tb-awal'); opt['tb_awal'] = av[i + 1]; del av[i:i + 2]
    if len(av) != 4:
        sys.exit(__doc__)
    K, A, P, OUT = av

    # model
    model, per_model = defaultdict(dict), []
    for r in baca(os.path.join(K, 'tb_akhir.csv')):
        model[r['akun']][r['periode']] = dec(r['nilai'])
        if r['periode'] not in per_model:
            per_model.append(r['periode'])
    tb_awal = {}
    if opt.get('tb_awal'):
        tb_awal = {r['akun']: dec(r['nilai']) for r in baca(opt['tb_awal'])}

    # aktual
    rows = baca(A)
    aktual, nama_akt, per_akt = defaultdict(dict), {}, []
    if rows and 'periode' in rows[0]:
        for r in rows:
            pr = 'AWAL' if r['periode'].upper() == 'AWAL' else r['periode']
            v = dec(r.get('saldo'))
            if v is not None:
                aktual[r['kode_akun']][pr] = aktual[r['kode_akun']].get(pr, NOL) + v if v != 'GALAT' else v
            nama_akt[r['kode_akun']] = r.get('nama_akun', '')
            if pr != 'AWAL' and pr not in per_akt:
                per_akt.append(pr)
    else:
        kol = list(rows[0].keys()) if rows else []
        per_akt = [c for c in kol if re.fullmatch(r'\d{4}-\d{2}', c)]
        for r in rows:
            if not r.get('kode_akun'):
                continue
            nama_akt[r['kode_akun']] = r.get('nama_akun', '')
            for c in ['AWAL'] + per_akt:
                v = dec(r.get(c))
                if v is not None:
                    aktual[r['kode_akun']][c] = aktual[r['kode_akun']].get(c, NOL) + v if v != 'GALAT' else v
    for kd, d in aktual.items():
        for c, v in d.items():
            if v == 'GALAT':
                sys.exit(f'tb-aktual: akun {kd} periode {c} bukan angka (pakai titik desimal, tanpa pemisah ribuan)')

    # peta -> kunci banding
    peta = baca(P)
    kunci = OrderedDict()   # kunci -> dict(akun=[...], kode=[...], jenis=set, nama=[...])
    kode_ke = defaultdict(list)
    for r in peta:
        a = r['akun_usulan']
        k = 'GRUP:' + r['grup_banding'] if r.get('grup_banding') else a
        d = kunci.setdefault(k, dict(akun=[], kode=[], jenis=set(), nama=[]))
        d['akun'].append(a); d['jenis'].add(r.get('jenis_akun_usulan', '')); d['nama'].append(r.get('nama_akun_usulan', ''))
        for kd in kode_list(r.get('kode_akun_perusahaan', '')):
            if kd not in d['kode']:
                d['kode'].append(kd)
            if k not in kode_ke[kd]:
                kode_ke[kd].append(k)
    dipeta = {a for d in kunci.values() for a in d['akun']}
    for a in model:   # akun model yang tidak tercantum di peta-akun sama sekali
        if a not in dipeta:
            kunci[a] = dict(akun=[a], kode=[], jenis={'TIDAK DIKETAHUI'}, nama=['(tidak ada di peta-akun)'])

    periode = per_model or per_akt
    hanya_akt = [p for p in per_akt if p not in per_model]

    def nilai_model(d, p):
        ada = [a for a in d['akun'] if p in model.get(a, {})]
        if not ada:
            return None
        vs = [model[a][p] for a in ada]
        if any(v == 'GALAT' for v in vs):
            return 'GALAT'
        return sum((v for v in vs if v is not None), NOL)

    def nilai_akt(kodes, p):
        ada = [kd for kd in kodes if p in aktual.get(kd, {})]
        return sum((aktual[kd][p] for kd in ada), NOL) if ada else None

    def model_lalu(d, p, i, lr):
        if lr and p.endswith('-01'):
            return NOL
        if i > 0:
            return nilai_model(d, periode[i - 1])
        if tb_awal:
            return sum((tb_awal.get(a) or NOL for a in d['akun']), NOL)
        return None

    def akt_lalu(kodes, p, i, lr):
        if lr and p.endswith('-01'):
            return NOL
        return nilai_akt(kodes, periode[i - 1] if i > 0 else 'AWAL')

    def kurang(a, b):
        if a is None or b is None or a == 'GALAT' or b == 'GALAT':
            return None
        return a - b

    kol = ['kunci_banding', 'akun_usulan', 'nama_akun_usulan', 'kelompok_laporan', 'jenis_akun', 'kode_akun_perusahaan',
           'nama_akun_perusahaan', 'periode', 'model_saldo', 'aktual_saldo', 'selisih', 'selisih_mutlak', 'selisih_persen',
           'model_mutasi', 'aktual_mutasi', 'selisih_mutasi', 'status', 'catatan']
    out = []
    for k, d in kunci.items():
        jenis = '/'.join(sorted(j for j in d['jenis'] if j)) or 'TIDAK DIKETAHUI'
        klp = KLP.get(jenis, 'MEMO' if jenis == 'memo' else 'CAMPURAN' if '/' in jenis else 'TIDAK DIKETAHUI')
        lr = klp == 'LABA RUGI'
        ganda = [kd for kd in d['kode'] if len(kode_ke[kd]) > 1]
        hilang = [kd for kd in d['kode'] if kd not in aktual]
        for i, p in enumerate(periode):
            m = nilai_model(d, p)
            a = nilai_akt(d['kode'], p) if d['kode'] else None
            catat = []
            if not d['kode']:
                status = 'TANPA PETA'
            elif m == 'GALAT':
                status = 'MODEL GALAT'
            elif m is None:
                status = 'TIDAK ADA DI MODEL'
            elif a is None:
                status = 'AKTUAL TIDAK ADA'
            else:
                status = 'DIBANDINGKAN'
            if ganda:
                catat.append('kode dipetakan ke lebih dari satu kunci, dihitung penuh di tiap kunci: ' + ';'.join(ganda))
            if hilang:
                catat.append('kode di peta tidak ada di tb-aktual: ' + ';'.join(hilang))
            if m == 'GALAT':
                sel = None
            else:
                sel = (m or NOL) - (a or NOL) if (m is not None or a is not None) else None
            pct = (sel / abs(a) * 100) if (sel is not None and a not in (None, NOL)) else None
            mm = kurang(m, model_lalu(d, p, i, lr)) if m is not None else None
            am = kurang(a, akt_lalu(d['kode'], p, i, lr)) if a is not None else None
            out.append(dict(kunci_banding=k, akun_usulan=';'.join(d['akun']), nama_akun_usulan='; '.join(d['nama']),
                            kelompok_laporan=klp, jenis_akun=jenis, kode_akun_perusahaan=';'.join(d['kode']),
                            nama_akun_perusahaan='; '.join(nama_akt.get(kd, '') for kd in d['kode']), periode=p,
                            model_saldo=fmt(m), aktual_saldo=fmt(a), selisih=fmt(sel),
                            selisih_mutlak=fmt(abs(sel)) if sel is not None else '', selisih_persen=fmt(pct),
                            model_mutasi=fmt(mm), aktual_mutasi=fmt(am),
                            selisih_mutasi=fmt(mm - am) if (mm is not None and am is not None) else '',
                            status=status, catatan=' | '.join(catat)))
    # akun aktual tanpa padanan
    for kd in aktual:
        if kd in kode_ke:
            continue
        for i, p in enumerate(periode):
            a = nilai_akt([kd], p)
            am = kurang(a, nilai_akt([kd], periode[i - 1] if i > 0 else 'AWAL')) if a is not None else None
            out.append(dict(kunci_banding='AKTUAL:' + kd, kode_akun_perusahaan=kd, nama_akun_perusahaan=nama_akt.get(kd, ''),
                            kelompok_laporan='TIDAK DIKETAHUI', jenis_akun='TIDAK DIKETAHUI', periode=p,
                            aktual_saldo=fmt(a), selisih=fmt(-a) if a is not None else '',
                            selisih_mutlak=fmt(abs(a)) if a is not None else '',
                            selisih_persen=fmt(Decimal(-100) * (1 if a > 0 else -1)) if a not in (None, NOL) else '',
                            aktual_mutasi=fmt(am), status='AKTUAL TANPA PADANAN',
                            catatan='akun perusahaan tidak dipetakan ke akun usulan'))
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=kol); w.writeheader(); w.writerows(out)

    # ringkasan per kelompok laporan
    g = OrderedDict()
    for r in out:
        kk = (r['kelompok_laporan'], r['jenis_akun'], r['periode'])
        s = g.setdefault(kk, dict(model=NOL, aktual=NOL, mutlak=NOL, n=defaultdict(int)))
        if r.get('model_saldo', '') not in ('', 'GALAT'):
            s['model'] += Decimal(r['model_saldo'])
        if r.get('aktual_saldo'):
            s['aktual'] += Decimal(r['aktual_saldo'])
        if r.get('selisih_mutlak'):
            s['mutlak'] += Decimal(r['selisih_mutlak'])
        s['n'][r['status']] += 1
    st = ['DIBANDINGKAN', 'TANPA PETA', 'AKTUAL TANPA PADANAN', 'TIDAK ADA DI MODEL', 'AKTUAL TIDAK ADA', 'MODEL GALAT']
    kol2 = ['kelompok_laporan', 'jenis_akun', 'periode', 'jumlah_model', 'jumlah_aktual', 'selisih_jumlah',
            'jumlah_selisih_mutlak'] + ['n_' + x.lower().replace(' ', '_') for x in st]
    base = OUT[:-4] if OUT.lower().endswith('.csv') else OUT
    with open(base + '_ringkas.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(kol2)
        for (a, b, c), s in sorted(g.items()):
            w.writerow([a, b, c, fmt(s['model']), fmt(s['aktual']), fmt(s['model'] - s['aktual']), fmt(s['mutlak'])]
                       + [s['n'].get(x, 0) for x in st])
    hit = defaultdict(int)
    for r in out:
        hit[r['status']] += 1
    print(f'{len(out)} baris ({len(kunci)} kunci banding x {len(periode)} periode, ditambah akun aktual tanpa padanan)')
    for x in st:
        if hit.get(x):
            print(f'  {x:<22} {hit[x]}')
    if hanya_akt:
        print('  periode di tb-aktual yang tidak dihitung mesin (tidak dibandingkan): ' + ', '.join(hanya_akt))
    print(f'Keluaran: {OUT} dan {base}_ringkas.csv. Tanpa ambang; selisih dilaporkan apa adanya.')


if __name__ == '__main__':
    main()
