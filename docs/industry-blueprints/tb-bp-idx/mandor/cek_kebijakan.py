"""Mandor: periksa hasil PENULIS KEBIJAKAN satu paket sebelum penyusun kunci dijalankan.
Pakai: python3 -I cek_kebijakan.py <KODE> [--tanpa-mutasi] [--rev10 | --rev11]
--revN: juga wajib ada REVISI-10-KEBIJAKAN.md tanpa fungsi rumus, bagian "Revisi 10" di CATATAN-PENULIS, dan KEBIJAKAN tanpa id baris yang dihapus.
Tidak mengubah berkas paket. Keluaran mesin garis dasar dibuat ulang di /tmp/s7/f/<KODE>.
Yang diperiksa:
 1. berkas wajib ada; KEBIJAKAN tanpa sisa penanda dan tanpa fungsi rumus registry
 2. POS-RINCI: kepala kolom, jumlah pos, tiap id ada di keluaran mesin
 3. masukan/ dan paket/ tidak berubah dari catatan awal sesi (mandor/jejak/md5_masukan_paket_awal.txt)
 4. tiap mutasi TERPASANG dan MENGUBAH angka pos laporan, akun TB, atau pos rinci (mutasi mati tidak akan pernah tertangkap kunci)
 5. pindai nama terlarang (hanya jalur)
"""
import csv, hashlib, os, re, shutil, subprocess, sys, tempfile
K = sys.argv[1]; A = '/home/claude'; D = f'{A}/backtest/{K}'; M = f'{A}/mesin/hitung.py'
gagal = []; catat = []
def ada(f):
    ok = os.path.exists(f'{D}/{f}')
    if not ok: gagal.append('tidak ada: ' + f)
    return ok
for f in ['KEBIJAKAN.md', 'POS-RINCI.csv', 'tertutup/MUTASI.csv', 'tertutup/CATATAN-PENULIS.md']: ada(f)
if gagal: print(K, 'GAGAL', '; '.join(gagal)); sys.exit(1)
t = open(f'{D}/KEBIJAKAN.md', encoding='utf-8').read()
sisa = re.findall(r'SESUAIKAN|DITULIS DI SINI', t)
if sisa: gagal.append(f'sisa penanda {len(sisa)}')
fung = re.findall(r'JUMLAH_[A-Z]+\(|MAKS\(|MIN\(|SUSUN_|PILIH_BASIS|AWAL\(|BERIKUT\(|JIKA\(|GARIS_LURUS\(|KOSONG\(|BULAT_ATAS\(', t)
if fung: gagal.append(f'fungsi rumus di KEBIJAKAN {len(fung)}: {sorted(set(fung))}')
RV = next((x[5:] for x in sys.argv if re.fullmatch(r'--rev\d+', x)), None)
if RV:
    rv = f'{D}/REVISI-{RV}-KEBIJAKAN.md'
    if not os.path.exists(rv): gagal.append(f'tidak ada: REVISI-{RV}-KEBIJAKAN.md')
    else:
        tr = open(rv, encoding='utf-8').read()
        fr = re.findall(r'JUMLAH_[A-Z]+\(|MAKS\(|MIN\(|SUSUN_|PILIH_BASIS|AWAL\(|BERIKUT\(|JIKA\(|GARIS_LURUS\(|KOSONG\(|BULAT_ATAS\(', tr)
        if fr: gagal.append(f'fungsi rumus di REVISI-{RV}-KEBIJAKAN {len(fr)}')
    if f'revisi {RV}' not in open(f'{D}/tertutup/CATATAN-PENULIS.md', encoding='utf-8').read().lower(): gagal.append(f'CATATAN-PENULIS tanpa bagian "Revisi {RV}"')
    mati = re.findall(r'L2\.E8\.(?:HARI_)?UTANG_GAJI\b|L3\.OPS\d+\.HARI_(?:UTANG_)?GAJI_E8\b', t)
    if mati: gagal.append(f'KEBIJAKAN masih menyebut baris yang dihapus: {sorted(set(mati))}')
cp = open(f'{D}/tertutup/CATATAN-PENULIS.md', encoding='utf-8').read()
if 'tak teruji' not in cp.lower(): catat.append('CATATAN-PENULIS tanpa bagian "Cabang tak teruji"')
# 3. md5
def md5cat(p):
    h = hashlib.md5()
    for f in sorted(os.listdir(p)):
        if p.endswith('masukan') and not f.endswith('.csv'): continue
        h.update(open(f'{p}/{f}', 'rb').read())
    return h.hexdigest()[:12]
awal = {r.split()[0]: r.split()[1:] for r in open(f'{A}/mandor/jejak/md5_masukan_paket_awal.txt')}
if md5cat(f'{D}/masukan') != awal[K][0]: gagal.append('masukan/ BERUBAH')
if md5cat(f'{D}/paket') != awal[K][1]: gagal.append('paket/ BERUBAH')
# garis dasar mesin
out0 = f'/tmp/s7/f/{K}'
r = subprocess.run(['python3', '-I', M, f'{D}/paket', f'{D}/masukan', out0], capture_output=True, text=True)
if r.returncode: print(K, 'GAGAL mesin garis dasar'); sys.exit(1)
norm = lambda x: '|'.join(sorted(p for p in x.split('|') if p))
def baca(o):
    H = {}
    for x in csv.DictReader(open(o + '/hasil.csv', encoding='utf-8')): H[(x['id'], norm(x['indeks']), x['periode'])] = x['nilai']
    for x in csv.DictReader(open(o + '/tb_akhir.csv', encoding='utf-8')): H[('AKUN:' + x['akun'], '', x['periode'])] = x['nilai']
    return H
H0 = baca(out0); ids0 = {k[0] for k in H0}
# 2. POS-RINCI
rd = csv.DictReader(open(f'{D}/POS-RINCI.csv', encoding='utf-8')); pr = list(rd)
if rd.fieldnames[:4] != ['id', 'dimensi', 'satuan', 'label_id']: gagal.append(f'kepala POS-RINCI {rd.fieldnames}')
hilang = [x['id'] for x in pr if x['id'] not in ids0]
if hilang: gagal.append(f'POS-RINCI tidak ada di keluaran mesin: {hilang}')
if not 25 <= len(pr) <= 60: catat.append(f'jumlah POS-RINCI {len(pr)}')
nsel = sum(1 for k in H0 if k[0] in {x['id'] for x in pr})
# pos yang akan dinilai kunci: POS-LAPORAN (indeks kosong), akun TB, POS-RINCI
PL = {x['id'] for x in csv.DictReader(open(f'{D}/POS-LAPORAN.csv', encoding='utf-8'))}; PRI = {x['id'] for x in pr}
def nilai(H):
    return {k: v for k, v in H.items() if (k[0] in PL and k[1] == '') or k[0].startswith('AKUN:') or k[0] in PRI}
N0 = nilai(H0)
def beda(a, b):
    n = 0
    for k in set(a) | set(b):
        try: n += abs(float(a.get(k, 'x')) - float(b.get(k, 'x'))) > 1e-6 * max(1.0, abs(float(a.get(k, 0))))
        except ValueError: n += 1
    return n
# 4. mutasi
rd = csv.DictReader(open(f'{D}/tertutup/MUTASI.csv', encoding='utf-8')); mut = list(rd)
if rd.fieldnames != ['nama', 'id', 'lama', 'baru']: gagal.append(f'kepala MUTASI {rd.fieldnames}')
mati = []; lepas = []; galat = 0; hanya_rinci = 0
if '--tanpa-mutasi' not in sys.argv and not any('kepala MUTASI' in g for g in gagal):
    for m in mut:
        d = tempfile.mkdtemp(prefix='ck_'); p = d + '/p'; shutil.copytree(f'{D}/paket', p); kena = False
        for f in os.listdir(p):
            if not f.startswith('registry-'): continue
            rr = csv.DictReader(open(f'{p}/{f}', encoding='utf-8')); kol = rr.fieldnames; rows = list(rr)
            for x in rows:
                if x['id'] == m['id'] and m['lama'] and m['lama'] in x['rumus']: x['rumus'] = x['rumus'].replace(m['lama'], m['baru'], 1); kena = True
            w = csv.DictWriter(open(f'{p}/{f}', 'w', newline='', encoding='utf-8'), kol); w.writeheader(); w.writerows(rows)
        if not kena: lepas.append(m['nama']); shutil.rmtree(d); continue
        r = subprocess.run(['python3', '-I', M, p, f'{D}/masukan', d + '/o'], capture_output=True, text=True)
        if r.returncode: galat += 1
        else:
            N1 = nilai(baca(d + '/o')); b = beda(N0, N1)
            if b == 0: mati.append(m['nama'])
            elif beda({k: v for k, v in N0.items() if k[0] not in PRI}, {k: v for k, v in N1.items() if k[0] not in PRI}) == 0: hanya_rinci += 1
        shutil.rmtree(d)
    if lepas: gagal.append(f'mutasi TIDAK TERPASANG {len(lepas)}: {lepas}')
    if mati: gagal.append(f'mutasi MATI (tidak mengubah pos yang dinilai) {len(mati)}: {mati}')
if not 15 <= len(mut) <= 35: catat.append(f'jumlah mutasi {len(mut)}')
# 5. pindai
pd = subprocess.run(['python3', '-I', f'{A}/mandor/pindai.py', D, f'{A}/alat/larangan.txt', 'paket', 'keluaran'], capture_output=True, text=True).stdout.strip().splitlines()
if pd and not pd[-1].endswith(' 0 kena'): gagal.append('pindai: ' + ' | '.join(pd[-4:]))
ht = os.path.exists(f'{D}/tertutup/hitung_tangan.py')
print(f"{K} {'GAGAL' if gagal else 'LULUS'} | KEBIJAKAN {len(t.splitlines())} baris {len(t)//1024} KB | POS-RINCI {len(pr)} pos {nsel} sel | MUTASI {len(mut)} (hanya rinci {hanya_rinci}, mesin galat {galat}) | hitung_tangan {'ada' if ht else 'TIDAK ADA'}")
for g in gagal: print('  GAGAL:', g)
for c in catat: print('  catatan:', c)
sys.exit(1 if gagal else 0)
