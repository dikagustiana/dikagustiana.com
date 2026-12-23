"""Tulis SELISIH.md dari banding.csv/banding_rinci.csv/uji mutasi. Pakai: selisih.py <KODE> [catatan klasifikasi]"""
import sys, csv, os, subprocess, datetime
K = sys.argv[1]; cat = sys.argv[2] if len(sys.argv) > 2 else ''
A = f'/home/claude/backtest/{K}'
def baca(f):
    r = list(csv.DictReader(open(f'{A}/{f}'))); bad = [x for x in r if x['status'].strip() != 'OK']
    return len(r), bad
n1, b1 = baca('banding.csv'); n2, b2 = baca('banding_rinci.csv')
mut = subprocess.run(['python3', '-I', 'uji_mutasi_kunci.py', K], cwd='/home/claude/backtest', capture_output=True, text=True).stdout.strip().splitlines()[-1]
md5 = subprocess.run(['md5sum', f'{A}/kunci.csv'], capture_output=True, text=True).stdout[:8]
BL = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']; H = datetime.date.today(); TGL = f'{H.day} {BL[H.month-1]} {H.year}'
s = [f'# SELISIH {K} (mandor, {TGL})', '', f'Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan {md5}.', '',
     f'- Pos laporan dan akun: {n1-len(b1)} dari {n1} cocok.', f'- Pos rinci: {n2-len(b2)} dari {n2} cocok.', f'- Uji mutasi rumus: {mut.split(":")[-1].strip()}.', '', '## Selisih']
if not b1 and not b2: s.append('Tidak ada.')
else:
    for x in b1 + b2:
        v = list(x.values()); s.append(f'- `{v[0]}` {v[1]} {v[2] if len(v)>6 else ""}: kunci {x.get("kunci")}, mesin {x.get("model") or "(tidak ada)"}, status {x["status"]}.')
    s += ['', 'Klasifikasi mandor: ' + (cat or 'BELUM DIKLASIFIKASI.'), 'Kunci tidak diubah.']
s += ['', '## Batas bukti', '- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.', '- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.', '- Semua berstatus usulan.']
open(f'{A}/SELISIH.md', 'w', encoding='utf-8').write('\n'.join(s) + '\n'); print(K, n1-len(b1), n1, n2-len(b2), n2, mut)
