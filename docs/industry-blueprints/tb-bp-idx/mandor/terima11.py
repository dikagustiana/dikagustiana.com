"""Mandor: terima kunci SESUDAH revisi registry 11 dan tinjau ulang kebijakan + kunci.
Pakai: python3 -I terima11.py <KODE> [<KODE> ...]
Urutan per paket: (1) SELISIH.md lama disimpan sekali sebagai SELISIH-SEBELUM-REVISI-11.md; (2) paragraf "Revisi registry 11" ditambahkan sekali ke
RIWAYAT-SELISIH.md (hasil sebelum revisi, md5 kunci lama dan baru); (3) terima.py dijalankan (mesin, pembanding, uji mutasi, SELISIH.md baru + riwayat).
Syarat: backtest/<KODE>/REVISI-11-KEBIJAKAN.md ada dan CATATAN-PENYUSUN.md memuat bagian "Revisi 11" (kecuali --paksa).
--kalimat: untuk paket yang rumusnya berubah tanpa mengubah angka; kunci tidak dihitung ulang (md5 harus sama dengan kerja 10), riwayat ditulis sesuai itu."""
import datetime, hashlib, os, re, shutil, subprocess, sys
A = '/home/claude'; B = f'{A}/backtest'; paksa = '--paksa' in sys.argv; kalimat = '--kalimat' in sys.argv
lama = {r.split()[0]: r.split()[1:] for r in open(f'{A}/mandor/jejak/md5_kunci_kerja10.txt')}
H = datetime.date.today(); BL = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']; TGL = f'{H.day} {BL[H.month - 1]} {H.year}'
m8 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()[:8] if os.path.exists(f) else '-'
def ring(s):
    a = re.search(r'Pos laporan dan akun(?: TB)?: (\d+) (?:cocok )?dari (\d+)', s); r = re.search(r'Pos rinci(?:an engine)?: (\d+) (?:cocok )?dari (\d+)', s); m = re.search(r'Uji mutasi(?: rumus)?: (\d+) tertangkap dari (\d+)', s)
    return '; '.join(x for x in [a and f'pos laporan dan akun {a.group(1)} dari {a.group(2)}', r and f'pos rinci {r.group(1)} dari {r.group(2)}', m and f'uji mutasi {m.group(1)} dari {m.group(2)}'] if x) or 'lihat berkas lama'
for K in [a for a in sys.argv[1:] if not a.startswith('--')]:
    D = f'{B}/{K}'
    if kalimat:
        if not os.path.exists(f'{D}/REVISI-11-KEBIJAKAN.md'): print(K, 'DITOLAK, belum ada: REVISI-11-KEBIJAKAN.md'); continue
        if m8(D + '/kunci.csv') != lama.get(K, ['?'])[0]: print(K, 'DITOLAK: mode --kalimat tetapi kunci.csv berubah dari kerja 10'); continue
    elif not paksa:
        kurang = [x for x, ok in [('REVISI-11-KEBIJAKAN.md', os.path.exists(f'{D}/REVISI-11-KEBIJAKAN.md')), ('bagian "Revisi 11" di CATATAN-PENYUSUN.md', os.path.exists(f'{D}/CATATAN-PENYUSUN.md') and 'revisi 11' in open(f'{D}/CATATAN-PENYUSUN.md', encoding='utf-8').read().lower())] if not ok]
        if kurang: print(K, 'DITOLAK, belum ada:', '; '.join(kurang)); continue
    sl = f'{D}/SELISIH-SEBELUM-REVISI-11.md'
    if not os.path.exists(sl): shutil.copy(f'{D}/SELISIH.md', sl)
    rw = f'{D}/RIWAYAT-SELISIH.md'; t = open(rw, encoding='utf-8').read() if os.path.exists(rw) else ''
    if 'Revisi registry 11' not in t and kalimat:
        p = (f'Revisi registry 11 ({TGL}): rumus templat di paket ini berubah tanpa mengubah angka pada masukan rekaan ini (baris atau akun baru bernilai nol, atau rumus yang hasilnya sama selama cabang barunya tidak hidup; rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`). '
             f'Kebijakan disesuaikan penulis kebijakan (lihat `REVISI-11-KEBIJAKAN.md`). Kunci TIDAK dihitung ulang: md5 `kunci.csv` tetap {m8(D + "/kunci.csv")} dan tetap dibandingkan dengan mesin sesudah revisi. Batas bukti: cabang rumus yang baru tidak teruji oleh kunci ini, dan akun baru bernilai nol tidak ada di kunci. '
             f'Hasil sebelum revisi: {ring(open(sl, encoding="utf-8").read())} (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). Hasil sesudah revisi ada di bagian atas berkas ini.')
        t = (t.rstrip('\n') + '\n\n' if t else f'## Riwayat penerimaan (mandor, {TGL})\n') + p + '\n'
        open(rw, 'w', encoding='utf-8').write(t)
    if 'Revisi registry 11' not in t:
        p = (f'Revisi registry 11 ({TGL}): rumus templat diperbaiki (rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; '
             f'kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: {ring(open(sl, encoding="utf-8").read())} (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). '
             f'md5 `kunci.csv` lama {lama.get(K, ["?", "?"])[0]}, baru {m8(D + "/kunci.csv")}; `kunci_rinci.csv` lama {lama.get(K, ["?", "?"])[1]}, baru {m8(D + "/kunci_rinci.csv")}. Hasil sesudah revisi ada di bagian atas berkas ini.')
        t = (t.rstrip('\n') + '\n\n' if t else f'## Riwayat penerimaan (mandor, {TGL})\n') + p + '\n'
        open(rw, 'w', encoding='utf-8').write(t)
    if os.path.exists(f'{D}/tertutup/MUTASI.csv'): shutil.copy(f'{D}/tertutup/MUTASI.csv', f'{D}/MUTASI.csv')  # mutasi revisi penulis kebijakan dipakai uji mutasi
    print(subprocess.run(['python3', '-I', f'{A}/mandor/terima.py', K], capture_output=True, text=True).stdout.rstrip())
