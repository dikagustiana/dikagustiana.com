"""Mandor: terima kunci beberapa paket sekaligus dan tulis SELISIH.md. Pakai: python3 -I terima.py <KODE> [<KODE> ...]
Menjalankan terima_kunci.sh (mesin, pembanding pos laporan dan akun, pembanding rinci, uji mutasi), lalu selisih.py.
Klasifikasi otomatis HANYA untuk satu pola yang sudah dikenal: semua baris tidak cocok berstatus TIDAK ADA DI MODEL dan berkunci nol
(akun bernilai nol yang tidak dikeluarkan mesin). Pola lain dicetak ringkas dan ditulis BELUM DIKLASIFIKASI untuk ditinjau mandor."""
import csv, os, subprocess, sys
A = '/home/claude'
for K in sys.argv[1:]:
    o = subprocess.run(['bash', f'{A}/mandor/terima_kunci.sh', K], capture_output=True, text=True).stdout.strip().splitlines()
    print(' | '.join(x.strip() for x in o))
    try: b = [r for r in csv.DictReader(open(f'{A}/backtest/{K}/banding.csv', encoding='utf-8')) if r['status'].strip() != 'OK']
    except FileNotFoundError: print('  banding.csv tidak ada'); continue
    try: br = [r for r in csv.DictReader(open(f'{A}/backtest/{K}/banding_rinci.csv', encoding='utf-8')) if r['status'].strip() != 'OK']
    except FileNotFoundError: br = []
    cat = ''
    if b and not br and all(r['status'].strip() == 'TIDAK ADA DI MODEL' and float(r['kunci'] or 0) == 0 for r in b):
        akun = sorted({r['pos'] for r in b})
        cat = f'beda penyajian akun: {len(b)} baris ({", ".join(akun)}) berkunci nol dan akun itu tidak dikeluarkan mesin. Semua pos laporan dan pos rinci cocok. Bukan salah model, bukan salah hitung.'
    elif b or br:
        print(f'  PERLU DITINJAU: {len(b)} pos laporan/akun, {len(br)} sel rinci')
        for r in b[:12]: print('   ', r['pos'], r['periode'], 'kunci', r['kunci'], 'mesin', r['model'][:22] or '(tidak ada)', 'selisih', r['selisih'][:16], r['status'].strip())
        for r in br[:8]: print('   ', {k: (v[:24] if isinstance(v, str) else v) for k, v in r.items()})
    s = subprocess.run(['python3', '-I', f'{A}/mandor/selisih.py', K] + ([cat] if cat else []), capture_output=True, text=True)
    rw = f'{A}/backtest/{K}/RIWAYAT-SELISIH.md'
    if os.path.exists(rw) and '## Riwayat penerimaan' not in open(f'{A}/backtest/{K}/SELISIH.md', encoding='utf-8').read():
        open(f'{A}/backtest/{K}/SELISIH.md', 'a', encoding='utf-8').write('\n' + open(rw, encoding='utf-8').read())
    print('  SELISIH:', s.stdout.strip() or s.stderr.strip()[-200:], '| klasifikasi:', 'otomatis (akun nol)' if cat else ('tidak ada selisih' if not b and not br else 'BELUM'))
