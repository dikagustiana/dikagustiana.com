"""Mandor: sapuan akhir semua paket berkunci. Pakai: python3 -I sapu_akhir.py [KODE ...]  (tanpa argumen: semua yang punya kunci.csv)
Per paket: jalankan mesin segar -> pembanding pos laporan/akun dan rinci lawan kunci -> bandingkan dengan catatan SELISIH.md;
ikatan neraca (aset = liabilitas + ekuitas) dan kas (kas akhir = kas bulan lalu + arus kas bersih) pada keluaran MESIN dan pada KUNCI;
cek internal mesin (cek.csv, hanya yang dinilai) dan galat.csv; md5 masukan dan paket lawan catatan awal sesi.
Uji mutasi tidak diulang di sini (sudah dijalankan per paket oleh terima_kunci.sh)."""
import csv, hashlib, os, re, subprocess, sys
A = '/home/claude'; B = f'{A}/backtest'
ks = sys.argv[1:] or sorted(d for d in os.listdir(B) if re.match(r'(OPS|PRD)-\d+$', d) and os.path.exists(f'{B}/{d}/kunci.csv'))
awal = {r.split()[0]: r.split()[1:] for r in open(f'{A}/mandor/jejak/md5_masukan_paket_awal.txt')}
def md5cat(p):
    h = hashlib.md5()
    for f in sorted(os.listdir(p)):
        if p.endswith('masukan') and not f.endswith('.csv'): continue
        h.update(open(f'{p}/{f}', 'rb').read())
    return h.hexdigest()[:12]
def ikat(V, per):
    """V[(id, periode)] -> selisih terbesar neraca dan kas"""
    n = max((abs(V[('L1.15.TOTAL_ASET', p)] - V[('L1.15.TOTAL_LIAB', p)] - V[('L1.15.EKUITAS', p)]) for p in per), default=0)
    k = max((abs(V[('L1.15.KAS', per[i])] - V[('L1.15.KAS', per[i-1])] - V[('L1.15.ARUS_KAS_BERSIH', per[i])]) for i in range(1, len(per))), default=0)
    return n, k
tot = dict(paket=0, pos=0, pos_ok=0, rinci=0, rinci_ok=0, beda_catatan=0, neraca_mesin=0, kas_mesin=0, neraca_kunci=0, kas_kunci=0, cek=0, cek_gagal=0, galat=0, md5=0)
ganjil = []
for K in ks:
    D = f'{B}/{K}'; tot['paket'] += 1; cat = []
    r = subprocess.run(['python3', '-I', f'{A}/mesin/hitung.py', f'{D}/paket', f'{D}/masukan', f'{D}/keluaran'], capture_output=True, text=True, cwd=B)
    if r.returncode: ganjil.append(f'{K}: mesin gagal'); continue
    h = subprocess.run(['python3', '-I', 'bandingkan.py', K], capture_output=True, text=True, cwd=B).stdout
    m = re.search(r'HASIL: (\d+) cocok, (\d+) tidak cocok dari (\d+)', h); c, t = int(m.group(1)), int(m.group(3)); tot['pos'] += t; tot['pos_ok'] += c
    rc = rt = 0
    if os.path.exists(f'{D}/kunci_rinci.csv'):
        h2 = subprocess.run(['python3', '-I', 'banding_rinci.py', K], capture_output=True, text=True, cwd=B).stdout
        m2 = re.search(r'RINCI: (\d+) cocok, (\d+) tidak cocok dari (\d+)', h2)
        if m2: rc, rt = int(m2.group(1)), int(m2.group(3)); tot['rinci'] += rt; tot['rinci_ok'] += rc
    s = open(f'{D}/SELISIH.md', encoding='utf-8').read() if os.path.exists(f'{D}/SELISIH.md') else ''
    a = re.search(r'Pos laporan dan akun: (\d+) dari (\d+)', s)
    if a and (int(a.group(1)), int(a.group(2))) != (c, t): cat.append(f'pos kini {c}/{t}, catatan {a.group(1)}/{a.group(2)}')
    a = re.search(r'Pos rinci: (\d+) dari (\d+)', s)
    if a and rt and (int(a.group(1)), int(a.group(2))) != (rc, rt): cat.append(f'rinci kini {rc}/{rt}, catatan {a.group(1)}/{a.group(2)}')
    if not s: cat.append('SELISIH.md tidak ada')
    if 'BELUM DIKLASIFIKASI' in s: cat.append('selisih belum diklasifikasi')
    if cat: tot['beda_catatan'] += 1
    # ikatan pada mesin
    V = {}
    for x in csv.DictReader(open(f'{D}/keluaran/hasil.csv', encoding='utf-8')):
        if x['id'].startswith('L1.15.') and not x['indeks']:
            try: V[(x['id'], x['periode'])] = float(x['nilai'])
            except ValueError: pass
    per = sorted({p for (i, p) in V if i == 'L1.15.TOTAL_ASET'})
    try:
        n, k = ikat(V, per)
        if n > 0.5: tot['neraca_mesin'] += 1; cat.append(f'neraca mesin selisih {n:.0f}')
        if k > 0.5: tot['kas_mesin'] += 1; cat.append(f'kas mesin selisih {k:.0f}')
    except KeyError as e: cat.append(f'pos mesin hilang {e}')
    # ikatan pada kunci (angka kunci dibulatkan per pos: toleransi 2 rupiah)
    W = {}
    for x in csv.DictReader(open(f'{D}/kunci.csv', encoding='utf-8')):
        try: W[(x['pos'], x['periode'])] = float(x['nilai'])
        except (ValueError, KeyError): pass
    try:
        n, k = ikat(W, per)
        if n > 2: tot['neraca_kunci'] += 1; cat.append(f'neraca kunci selisih {n:.0f}')
        if k > 2: tot['kas_kunci'] += 1; cat.append(f'kas kunci selisih {k:.0f}')
    except KeyError as e: cat.append(f'pos kunci hilang {e}')
    tbk = []
    for x in csv.DictReader(open(f'{D}/keluaran/cek.csv', encoding='utf-8')):
        if x['id'] not in ('L1.15.CEK_NERACA', 'L1.16.CEK_TB'): continue
        tot['cek'] += 1
        try: v = float(x['nilai'])
        except ValueError: v = float('nan')
        if not abs(v) <= 0.5:
            tot['cek_gagal'] += 1
            if x['id'] == 'L1.16.CEK_TB': tbk.append(f"{x['periode'][-2:]}: {v:,.0f}")
            else: cat.append(f"CEK_NERACA {x['periode']} = {v:,.0f}")
    if tbk: cat.append('TB mesin tidak seimbang (' + '; '.join(tbk) + ')')
    g = [x for x in csv.DictReader(open(f'{D}/keluaran/galat.csv', encoding='utf-8')) if x.get('jenis', '').strip() != 'peringatan']
    if g: tot['galat'] += len(g); cat.append(f'galat mesin {len(g)}: ' + ', '.join(sorted({x["id"] for x in g}))[:120])
    if md5cat(f'{D}/masukan') != awal[K][0] or md5cat(f'{D}/paket') != awal[K][1]: tot['md5'] += 1; cat.append('masukan atau paket BERUBAH')
    if cat: ganjil.append(f'{K}: ' + '; '.join(cat[:6]) + (f' (+{len(cat)-6} lagi)' if len(cat) > 6 else ''))
print(f"paket {tot['paket']} | pos laporan dan akun cocok {tot['pos_ok']} dari {tot['pos']} | sel rinci cocok {tot['rinci_ok']} dari {tot['rinci']} | paket yang hasilnya beda dari catatan SELISIH: {tot['beda_catatan']}")
print(f"ikatan: neraca mesin gagal {tot['neraca_mesin']} paket, kas mesin gagal {tot['kas_mesin']}, neraca kunci gagal {tot['neraca_kunci']}, kas kunci gagal {tot['kas_kunci']} | cek neraca dan TB mesin {tot['cek']} baris, tidak nol {tot['cek_gagal']} | galat mesin (bukan peringatan) {tot['galat']} | masukan/paket berubah {tot['md5']} paket")
for g in ganjil: print(' ', g)
