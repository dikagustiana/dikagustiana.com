"""Menyusun KEBIJAKAN.md OPS-38 dari bagian/AE.md + bagian/FN.md + bagian/OP.md.
Sejak revisi 10 bagian F-N disimpan sendiri di bagian/FN.md. Sebelumnya ia diturunkan dari KEBIJAKAN OPS-41 lewat penggantian per kalimat;
cara itu dilepas karena OPS-41 ikut direvisi, sehingga hasil rakitan paket ini bisa berubah tanpa disengaja."""
D = '/home/claude/backtest/OPS-38/'; B = D + 'tertutup/bagian/'
ae, fn, op = (open(B + n, encoding='utf-8').read() for n in ('AE.md', 'FN.md', 'OP.md'))
t = ae.rstrip() + '\n\n' + fn.rstrip() + '\n\n' + op
for x in ['OPS-41', 'OPS41', 'hari sewa', 'sopir', 'perawatan besar', 'shuttle', 'penyewa', 'SESUAIKAN', 'bahan bakar', 'mobil', 'kerusakan']:
    for ln in t.splitlines():
        if x in ln: print('PERIKSA', x, '|', ln[:160])
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('selesai', t.count('\n'), 'baris')
