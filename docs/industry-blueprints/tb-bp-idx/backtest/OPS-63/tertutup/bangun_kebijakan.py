"""Menyusun ../KEBIJAKAN.md = kepala + A + bagian_BE + F-N + bagian_OP. Bagian A dan F-N: dasar_AFN.md (salinan teks OPS-52, registry L1 identik;
disalin sekali, tidak dibaca ulang dari sana) yang K-nn-nya diganti teks ganti_AFN.md. Tanda † otomatis pada K-nn yang isinya berbeda dari kerangka penyiap."""
import re
T = '/home/claude/backtest/OPS-63/tertutup/'
def blok(t):
    d = {}
    for m in re.finditer(r'(?ms)^(?:\[SESUAIKAN\] )?\*\*(K-\d+[a-z]?)†? .*?(?=^(?:\[SESUAIKAN\] )?\*\*K-\d|^---$|^## |\Z)', t):
        d[m[1]] = re.sub(r'^\*\*(K-\d+[a-z]?)†', r'**\1', m[0].replace('[SESUAIKAN] ', '')).strip()
    return d
baca = lambda p: open(T + p, encoding='utf-8').read()
GANTI = [('OPS-52', 'OPS-63'), ('jenis klien', 'kanal'), ('lini penempatan', 'lini jasa')]
ker, gan, das = blok(baca('KEBIJAKAN-kerangka-asli.md')), blok(baca('ganti_AFN.md')), baca('dasar_AFN.md')
pakai, ubah = set(), []
def rakit(t):
    for k, isi in blok(t).items():
        asli = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d|^---$|^## |\Z)', t)[0]; baru = gan.get(k, isi); pakai.add(k)
        for a, b in GANTI: baru = baru.replace(a, b)
        if re.sub(r'\s+', ' ', baru) != re.sub(r'\s+', ' ', ker[k]): baru = baru.replace(f'**{k} ', f'**{k}† ', 1); ubah.append(k)
        assert t.count(asli) == 1, k
        t = t.replace(asli, baru + '\n\n')
    return t
i = das.index('## F. '); A, FN = rakit(das[:i]), rakit(das[i:])
assert set(gan) <= pakai, set(gan) - pakai
if __name__ == '__main__':
    print('dari dasar tanpa ganti:', sorted(pakai - set(gan)))
t = baca('kepala.md') + A + baca('bagian_BE.md').strip() + '\n\n' + FN + baca('bagian_OP.md').strip() + '\n'
open(T + '../KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('K lapis umum:', len(pakai), '| bertanda †:', len(ubah), ', '.join(ubah))
