"""Menyusun ../KEBIJAKAN.md dari lima potongan di folder ini (sejak revisi 10 tidak lagi membaca OPS-54). Ubah potongannya, lalu jalankan ini.
Tanda \u2020 ditulis tangan di potongan: K-nn lapis umum yang isinya berbeda dari kerangka penyiap."""
T = '/home/claude/backtest/OPS-50/tertutup/'
t = ''.join(open(T + n + '.md', encoding='utf-8').read() for n in ('kepala', 'bagian_A', 'bagian_BE', 'bagian_FN', 'bagian_OP'))
open(T + '../KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('baris', t.count('\n'))
