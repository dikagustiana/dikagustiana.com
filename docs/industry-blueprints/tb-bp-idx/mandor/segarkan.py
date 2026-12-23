"""Mandor: segarkan berkas mekanis backtest/<KODE>/ sesudah revisi registry TANPA menimpa KEBIJAKAN.md.
Pakai: python3 -I segarkan.py [--tulis] <KODE> ...   (tanpa --tulis: hanya melaporkan beda)
Menjalankan alat/siapkan_backtest.py ke folder sementara (--keluar), lalu menyalin HANYA paket/, DAFTAR-INPUT.csv, POS-SALDO.csv, AKUN-TB.csv.
KEBIJAKAN.md, POS-RINCI.csv, masukan/, kunci, dan tertutup/ tidak disentuh."""
import filecmp, os, re, shutil, subprocess, sys
A = '/home/claude'; T = '/tmp/sb10'
tulis = '--tulis' in sys.argv; ks = [a for a in sys.argv[1:] if not a.startswith('--')]
for K in ks:
    eng = sorted((re.search(r'registry-L2-(E\d+)\.csv', f).group(1) for f in os.listdir(f'{A}/kerja/paket/{K}') if re.search(r'registry-L2-E\d+\.csv', f)), key=lambda e: int(e[1:]))
    d = f'{T}/{K}'; shutil.rmtree(d, ignore_errors=True)
    r = subprocess.run(['python3', '-I', f'{A}/alat/siapkan_backtest.py', K, '+'.join(eng), '--keluar', d], capture_output=True, text=True)
    if r.returncode: print(K, 'GAGAL siapkan:', r.stderr.strip()[-200:]); continue
    D = f'{A}/backtest/{K}'; beda = []
    for f in ['DAFTAR-INPUT.csv', 'POS-SALDO.csv', 'AKUN-TB.csv', 'POS-LAPORAN.csv']:
        if not os.path.exists(f'{D}/{f}') or not filecmp.cmp(f'{d}/{f}', f'{D}/{f}', shallow=False): beda.append(f)
    c = filecmp.dircmp(f'{d}/paket', f'{D}/paket')
    pk = sorted(c.diff_files + c.left_only + [x + ' (hapus)' for x in c.right_only])
    if tulis:
        for f in beda:
            if f != 'POS-LAPORAN.csv': shutil.copy(f'{d}/{f}', f'{D}/{f}')
        if pk: shutil.rmtree(f'{D}/paket'); shutil.copytree(f'{d}/paket', f'{D}/paket')
    print(K, '+'.join(eng), '| berkas beda:', ', '.join(beda) or 'tidak ada', '| paket beda:', ', '.join(pk)[:160] or 'tidak ada', '| DITULIS' if tulis and (beda or pk) else '')
