"""Siapkan folder back test rekaan untuk satu paket (bagian mekanis). Pakai: python3 -I siapkan_backtest.py <KODE> <ENGINE>[+<ENGINE>...] [--keluar <folder>]
Paket multi-engine: engine digabung dengan '+', misal `PRD-04 E2+E3`; semua registry-L2 engine itu ikut. Keluaran satu engine tidak berubah.
Membuat backtest/<KODE>/: salinan paket, DAFTAR-INPUT.csv, POS-LAPORAN.csv, POS-SALDO.csv, AKUN-TB.csv, dan KEBIJAKAN.md
berisi bagian lapis umum (A dan F sampai N, dari kebijakan PRD-03 yang sudah teruji) dengan penanda [SESUAIKAN] di kalimat
yang menyebut hal milik engine. Bagian B sampai E, O, P, dan POS-RINCI.csv ditulis penulis kebijakan (pola: backtest/PRD-01)."""
import csv, glob, os, re, shutil, sys
kode, eng = sys.argv[1], sys.argv[2]
ENG = eng.split('+'); eng = ENG[0]                     # engine pertama dipakai di teks kebijakan lapis umum
F = '/home/claude'; D = sys.argv[sys.argv.index('--keluar') + 1] if '--keluar' in sys.argv else f'{F}/backtest/{kode}'; os.makedirs(D + '/masukan', exist_ok=True)
if os.path.exists(D + '/paket'): shutil.rmtree(D + '/paket')
shutil.copytree(f'{F}/kerja/paket/{kode}', D + '/paket')
shutil.copy(f'{F}/backtest/PRD-03/POS-LAPORAN.csv', D); shutil.copy(D + '/paket/akun-tb-usulan.csv', D + '/AKUN-TB.csv')
R = {}
for f in ['registry-L1.csv'] + [f'registry-L2-{e}.csv' for e in ENG] + [os.path.basename(x) for x in glob.glob(D + '/paket/registry-L3-*.csv')]:
    for r in csv.DictReader(open(D + '/paket/' + f, encoding='utf-8')): R[r['id']] = r
kol = 'id,lapis,bagian,label_id,satuan,tipe,arus_saldo,dimensi,sifat,basis,masuk_ke,langkah,fsli,akun_penampung,catatan'.split(',')
with open(D + '/DAFTAR-INPUT.csv', 'w', newline='', encoding='utf-8') as h:
    w = csv.DictWriter(h, kol); w.writeheader()
    for r in R.values():
        if r['tipe'] in ('ASUMSI', 'AKTUAL', 'DIMENSI', 'KONSTANTA'):
            q = {k: r.get(k, '') for k in kol if k != 'basis'}; q['basis'] = r['basis_alokasi']; w.writerow({k: q[k] for k in kol})
awal = set()
for r in R.values(): awal |= set(re.findall(r'(?:AWAL|PEMBUKA)\((L[123](?:\.[A-Z0-9_]+)+)', r['rumus']))
lama = {r['id'] for r in csv.DictReader(open(f'{F}/backtest/PRD-03/masukan/saldo_awal.csv', encoding='utf-8'))}
with open(D + '/POS-SALDO.csv', 'w', newline='', encoding='utf-8') as h:
    w = csv.writer(h); w.writerow(['id', 'dimensi', 'satuan', 'arus_saldo', 'label_id', 'akun_penampung', 'dipakai_di_contoh_PRD-03'])
    for i, r in R.items():
        if i in awal or r['arus_saldo'] == 'SALDO': w.writerow([i, r['dimensi'], r['satuan'], r['arus_saldo'], r['label_id'], r['akun_penampung'], 'ya' if re.sub(r'^L2\.(' + '|'.join(ENG) + r')\.', 'L2.E2.', i) in lama else ''])
old = open(f'{F}/backtest/PRD-03/KEBIJAKAN.md', encoding='utf-8').read().split('\n')
um = lambda a, b: '\n'.join(old[a - 1:b]).replace('L2.E2.', f'L2.{eng}.').replace('PRD-03', kode)
tanda = re.compile(r'\bpak\b|KW|stasiun|retur|E2|borongan' + ''.join('|' + e + r'\b' for e in ENG[1:]))
def beri(t): return '\n'.join(('[SESUAIKAN] ' + l) if tanda.search(l) and l.strip() and not l.startswith('#') else l for l in t.split('\n'))
kep = f'''# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: {kode}

Paket: lapis 1 umum, engine {', '.join(ENG)}, lapis khusus {kode}.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine {', '.join(ENG)} dan {kode}.

---

'''
open(D + '/KEBIJAKAN.md', 'w', encoding='utf-8').write(kep + beri(um(10, 38)) + '\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n\n' + beri(um(162, 390)) + '\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]\n')
print(kode, '+'.join(ENG), 'input', sum(1 for r in R.values() if r['tipe'] in ('ASUMSI', 'AKTUAL', 'DIMENSI', 'KONSTANTA')), 'baris L3', sum(1 for i in R if i.startswith('L3.')))
