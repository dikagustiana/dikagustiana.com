"""Mandor: tulis ulang bagian "Titik simpan Fase 7 kerja 11" di BACA-LANJUTAN.md dari keadaan berkas yang sebenarnya.
Pakai: python3 -I catat11.py ["sedang berjalan: ..."]
Daftar paket yang ditinjau ulang dibaca dari mandor/antre11.txt (kolom: KODE tahap jenis; jenis = penuh, tb, kalimat).
Status per paket: K = REVISI-11-KEBIJAKAN.md ada; U = CATATAN-PENYUSUN memuat "Revisi 11"; S = sudah diterima ulang (SELISIH-SEBELUM-REVISI-11.md ada)."""
import datetime, hashlib, os, re, sys
A = '/home/claude'; B = f'{A}/backtest'; f = f'{A}/BACA-LANJUTAN.md'
antre = [l.split() for l in open(f'{A}/mandor/antre11.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
def st(K):
    D = f'{B}/{K}'
    k = os.path.exists(f'{D}/REVISI-11-KEBIJAKAN.md')
    u = os.path.exists(f'{D}/CATATAN-PENYUSUN.md') and 'revisi 11' in open(f'{D}/CATATAN-PENYUSUN.md', encoding='utf-8').read().lower()
    s = os.path.exists(f'{D}/SELISIH-SEBELUM-REVISI-11.md')
    return k, u, s
def ring(K):
    s = open(f'{B}/{K}/SELISIH.md', encoding='utf-8').read()
    a = re.search(r'Pos laporan dan akun: (\d+) dari (\d+)', s); r = re.search(r'Pos rinci: (\d+) dari (\d+)', s); m = re.search(r'Uji mutasi rumus: (\d+) tertangkap dari (\d+)', s)
    t = f'{K} {a.group(1)}/{a.group(2)}' if a else K
    if r and r.group(1) != r.group(2): t += f' (rinci {r.group(1)}/{r.group(2)})'
    if m and m.group(1) != m.group(2): t += f' (mutasi {m.group(1)}/{m.group(2)})'
    if 'BELUM DIKLASIFIKASI' in s: t += ' (selisih BELUM diklasifikasi)'
    return t
H = datetime.date.today(); BL = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']
md5 = os.popen(f'cd {A} && md5sum kerja/bp/*.csv | md5sum').read()[:8]  # jalur relatif dari /home/claude, sama dengan cara di SERAH-TERIMA
t = [f'## Titik simpan Fase 7 kerja 11 ({H.day} {BL[H.month - 1]} {H.year})',
     f'Kerja 11 = sisa rumus registry yang salah jelas dan akun TB, lalu kebijakan dan kunci paket yang kena ditinjau ulang satu kali. Md5 registry saat catatan ini ditulis: {md5} (kerja 10: fd9ec928, kerja 9: 640a8aa8). Titik pulih sebelum revisi: `keluar/LANJUTAN-FASE7-KERJA-10.zip`.']
for tahap in sorted({a[1] for a in antre}):
    ps = [a for a in antre if a[1] == tahap]
    sel = [ring(a[0]) for a in ps if st(a[0])[2]]
    kb = [a[0] for a in ps if st(a[0])[0] and not st(a[0])[2] and not st(a[0])[1]]
    ku = [a[0] for a in ps if st(a[0])[1] and not st(a[0])[2]]
    bl = [a[0] + ('' if a[2] == 'penuh' else f' ({a[2]})') for a in ps if not any(st(a[0]))]
    t.append(f'Tahap {tahap}, {len(ps)} paket. Sudah diterima ulang ({len(sel)}): ' + ('; '.join(sel) or 'belum ada') + '. '
             + (f'Kunci sudah direvisi, belum diterima: {", ".join(ku)}. ' if ku else '')
             + (f'Kebijakan sudah direvisi, kunci BELUM (kunci di paket ini masih kunci lama dan TIDAK cocok dengan mesin sekarang): {", ".join(kb)}. ' if kb else '')
             + (f'Belum disentuh (kebijakan dan kunci masih versi kerja 10, TIDAK cocok dengan mesin sekarang bila jenisnya penuh): {", ".join(bl)}.' if bl else ''))
if len(sys.argv) > 1: t.append('Sedang berjalan saat zip dibuat (belum tentu utuh): ' + sys.argv[1])
t += [l.rstrip('\n') for l in open(f'{A}/mandor/catatan11.md', encoding='utf-8') if l.strip()]
t.append('Langkah mandor per paket di kerja 11: `python3 -I mandor/cek_kebijakan.py <KODE> --rev11` sesudah penulis kebijakan; `python3 -I mandor/terima11.py <KODE>` sesudah penyusun kunci. Arahan agen: `tugas/arahan11-kebijakan.md`, `tugas/arahan11-kunci.md`.')
s = open(f, encoding='utf-8').read(); i = s.find('## Titik simpan Fase 7 kerja 11')
s = (s[:i].rstrip('\n') if i >= 0 else s.rstrip('\n')) + '\n\n' + '\n'.join(t) + '\n'
open(f, 'w', encoding='utf-8').write(s)
for x in t[1:5]: print(x[:400])
