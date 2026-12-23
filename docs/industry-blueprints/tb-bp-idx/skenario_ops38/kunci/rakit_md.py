raise SystemExit('Usang sejak revisi 10: hitung.py dan kunci_md.py diubah langsung, jangan dirakit ulang.')
# Merakit kunci_md.py: md_kepala.txt (baru) + penulisan bagian D, SDM, dan lapis umum yang disesuaikan dari contoh OPS-41.
S = open('/home/claude/skenario_ops41/kunci_md.py', encoding='utf-8').read().split('\n')
a = next(i for i, l in enumerate(S) if '.6 Aset kelolaan engine' in l); z = next(i for i, l in enumerate(S) if "w('## 8. Bukti syarat" in l)
B = '\n'.join(S[a:z])
g = [("' + '.join(f\"{q(REV[t][vc]['sendiri'])} × {q(JAM_ORANG[vc])}\" for vc in VC if vc in JAM_ORANG)", "jml([(REV[t][vc]['sendiri'], Lc('L2.E6.JAM_ORANG_LAYANAN', *vc)) for vc in VC])"),
     ("' + '.join(f\"{q(REV[t][vc]['sendiri'])} × {n0(PREMI_AWAK[vc])}\" for vc in VC if vc in PREMI_AWAK)", "jml([(REV[t][vc]['sendiri'], Lc('L2.E6.PREMI_LAYANAN', *vc)) for vc in VC])"),
     ("' + '.join(f\"{q(VOL_C[t][c])} × {n0(KIRIM_UNIT[c])}\" for c in KIRIM_UNIT)", "jml([(VOL_C[t][c], KIRIM_UNIT[c]) for c in C])"),
     ("for c in KOMISI_PCT)", "for c in C if KOMISI_PCT[c])"),
     ("imbalan kerja {n0(IMBAL)}", "imbalan kerja {n0(IMBAL[t])}"), ("{n0(x['imb0'])} + {n0(IMBAL)}", "{n0(x['imb0'])} + {n0(IMBAL[t])}"),
     ("pendapatan bunga {n0(PDPT_BUNGA)}", "pendapatan bunga {n0(PDPT_BUNGA[t])}"), ("PPh 25 {n0(PPH25)}", "PPh 25 {n0(PPH25[t])}"),
     ("{HC[k]} × {n0(d['dasar'])}", "{q(HC[k])} × {n0(d['dasar'])}")]
for x, y in g:
    assert B.count(x) == 1, (B.count(x), x); B = B.replace(x, y)
for x, y in [("['kredit investasi']", "[KI]"), ("['rekening koran']", "[RK]"), ('erawatan besar', 'ocking'), ('Unit baru', 'Kapal kelolaan'), ('unit baru', 'kapal kelolaan'),
             ('Ban dan pelumas', 'Pelumas'), ('Kerusakan', 'Perbaikan darurat'), ('kerusakan', 'perbaikan darurat'), ('BBM', 'Bunker'), ('Pihak ketiga', 'Carteran masuk'), ('pihak ketiga', 'carteran masuk'),
             ('unit kelolaan', 'kapal kelolaan')]:
    B = B.replace(x, y)
B = B.replace('pocking', 'docking').replace('Pocking', 'Docking').replace('jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan', 'jumlah akun neraca = nol dan jumlah akun laba rugi (tanpa `IDLE`) = −laba bersih kumulatif tiap bulan')
E = '''
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\\n'.join(L) + '\\n')
print('KUNCI.md', len(L), 'baris')
'''
open('/home/claude/skenario_ops38/kunci/kunci_md.py', 'w', encoding='utf-8').write(open('/home/claude/skenario_ops38/kunci/md_kepala.txt', encoding='utf-8').read() + B + E)
