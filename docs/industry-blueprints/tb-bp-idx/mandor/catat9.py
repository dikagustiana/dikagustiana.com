"""Mandor: tulis ulang bagian "Titik simpan Fase 7 kerja 9" di BACA-LANJUTAN.md dari keadaan berkas yang sebenarnya.
Pakai: python3 -I catat9.py ["sedang berjalan: ..."]"""
import os, re, sys, datetime
A = '/home/claude'; B = f'{A}/backtest'; f = f'{A}/BACA-LANJUTAN.md'
BARU = ['PRD-47', 'PRD-59', 'PRD-60', 'PRD-80', 'PRD-77', 'PRD-13'] + [l.split()[0] for l in open(f'{A}/mandor/antre.txt') if l.startswith('OPS')]
semua = sorted(d for d in os.listdir(B) if re.match(r'(OPS|PRD)-\d+$', d))
ada = [d for d in semua if os.path.exists(f'{B}/{d}/SELISIH.md') and os.path.exists(f'{B}/{d}/kunci.csv')]
def ring(d):
    s = open(f'{B}/{d}/SELISIH.md', encoding='utf-8').read()
    a = re.search(r'Pos laporan dan akun: (\d+) dari (\d+)', s); r = re.search(r'Pos rinci: (\d+) dari (\d+)', s); m = re.search(r'Uji mutasi rumus: (\d+) tertangkap dari (\d+)', s)
    t = f'{d} {a.group(1)}/{a.group(2)}' if a else d
    if r and r.group(1) != r.group(2): t += f' (rinci {r.group(1)}/{r.group(2)})'
    if m and m.group(1) != m.group(2): t += f' (mutasi {m.group(1)}/{m.group(2)})'
    if 'BELUM DIKLASIFIKASI' in s: t += ' (selisih BELUM diklasifikasi)'
    return t
baru = [d for d in BARU if d in ada]; belum = [d for d in BARU if d not in ada]
keb = [d for d in belum if os.path.exists(f'{B}/{d}/tertutup/CATATAN-PENULIS.md')]
H = datetime.date.today(); BL = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
t = [f'## Titik simpan Fase 7 kerja 9 ({H.day} {BL[H.month-1]} {H.year})',
     f'Kunci tangan diterima mandor: {len(ada)} dari {len(semua)}. Baru sejak kerja 8 ({len(baru)}): ' + '; '.join(ring(d) for d in baru) + '. Angka = pos laporan dan akun yang cocok; pos rinci dan uji mutasi penuh kecuali disebut. Selisih yang ada hanya akun bernilai nol yang tidak dikeluarkan mesin, kecuali disebut lain di `SELISIH.md` paket.',
     f'Belum berkunci ({len(belum)}): ' + (', '.join(belum) or 'tidak ada') + '.' + (f' Kebijakan sudah jadi dan lulus `cek_kebijakan.py` tetapi kunci belum diterima: {", ".join(keb)}.' if keb else '')]
if len(sys.argv) > 1: t.append('Sedang berjalan saat zip dibuat (belum tentu utuh): ' + sys.argv[1])
t += [l.rstrip('\n') for l in open(f'{A}/mandor/catatan9.md', encoding='utf-8') if l.strip()]
t.append('Langkah mandor per paket: `python3 -I mandor/cek_kebijakan.py <KODE>` sesudah penulis kebijakan; `python3 -I mandor/terima.py <KODE>` sesudah penyusun kunci.')
s = open(f, encoding='utf-8').read(); i = s.find('## Titik simpan Fase 7 kerja 9')
s = (s[:i].rstrip('\n') if i >= 0 else s.rstrip('\n')) + '\n\n' + '\n'.join(t) + '\n'
open(f, 'w', encoding='utf-8').write(s); print(t[1][:300]); print(t[2][:300])
