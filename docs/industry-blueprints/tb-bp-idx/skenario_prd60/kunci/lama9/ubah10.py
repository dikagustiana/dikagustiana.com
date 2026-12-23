import re
D='/home/claude/skenario_prd60/kunci/'
def ed(f, prs):
    s=open(D+f,encoding='utf-8').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
ed('hitung.py',[
("BAHAN_U, BL_U, ANG_BL, ANG_R, RAP, DEN, NK, RAB = {}, {}, {}, {}, {}, {}, {}, {}\nfor t in T:\n",
"""BAHAN_U, BL_U, ANG_BL, ANG_R, RAP, DEN, NK, RAB = {}, {}, {}, {}, {}, {}, {}, {}
# K-11 (revisi 10): nilai kontrak langsung mengikuti isian tiap bulan; nilai dari anggaran terkunci sejak kontrak berlaku.
LANGSUNG_NK = {r: bool(dipakai_ix('L3.PRD60.HARGA_NOMINAL', r=r)) for r in RR}
BUKU0 = {r: sa('L2.E7.BUKU_PESANAN', r=r) for r in RR}
BERLAKU = {t: {} for t in T}
def nilai_kontrak(langsung, neto, rab, disk, lalu, berlaku_lalu):
    if langsung: return neto                     # tidak pernah terkunci
    return lalu if berlaku_lalu else rab * (1 - disk)
for ti, t in enumerate(T):
"""),
("def dipakai(id_):\n    return [k for k in ISI if k[0] == id_]\n",
"def dipakai(id_):\n    return [k for k in ISI if k[0] == id_]\ndef dipakai_ix(id_, **ix):\n    return [k for k in ISI if k[0] == id_ and k[1] == frozenset(ix.items()) and ISI[k] not in (None, '')]\n"),
("        NK[t][r] = nom - pct * nom                                                   # K-11\n",""),
("(1 + SKEN['SKEN_HARGA'][t])               # memo\n",
"""(1 + SKEN['SKEN_HARGA'][t])
        BERLAKU[t][r] = ((ti > 0 and BERLAKU[T[ti - 1]][r]) or BUKU0[r] > 0          # sejak awal horizon bila ada buku pesanan
                         or s_('L3.PRD60.BULAN_TTD', t, r=r) == t)
        NK[t][r] = nilai_kontrak(LANGSUNG_NK[r], nom - pct * nom, RAB[t][r], g('L2.E7.DISKON_NEGO', t, r=r),
                                 NK[T[ti - 1]][r] if ti else F(0), ti > 0 and BERLAKU[T[ti - 1]][r])      # K-11
"""),
("PR = {t: {} for t in T}\n",
"""assert all(LANGSUNG_NK.values()) and all(BERLAKU[t][r] for t in T for r in RR)       # K-11, O.3
for id_ in ('L2.E7.VOL_VO', 'L2.E7.HARGA_VO', 'L2.E7.VO_SAH_PCT'): assert not any(ISI[k] for k in dipakai(id_)), id_   # K-12
PR = {t: {} for t in T}
"""),
("    kap = (sdm_tl + sdm_sp) * PB[t] * KAP[t]\n",
"    kap_tl = sdm_tl * PB[t] * KAP[t]                 # bagian tenaga tidak langsung, pengurang pool 1\n    kap_sp = sdm_sp * PB[t] * KAP[t]                 # bagian staf, pengurang pool 2\n    kap = kap_tl + kap_sp\n"),
("dict(kap=kap, amort=","dict(kap=kap, kap_tl=kap_tl, kap_sp=kap_sp, amort="),
("sdm_tl * PB[t] * (1 - KAP[t])","sdm_tl * PB[t] - kap_tl"),
("sdm_sp * PB[t] * (1 - KAP[t])","sdm_sp * PB[t] - kap_sp"),
])
ed('tulis.py',[
("    perbaikan_kum = acc('perbaikan', x['perbaikan'])\n","    kap_kum = acc('kap', KAPDEV[t]['kap_tl'] + KAPDEV[t]['kap_sp'])\n"),
("        'K18_PROVISI_GARANSI': -perbaikan_kum,                                    # O.2: biaya perbaikan kumulatif (kredit)\n",""),
("        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],\n","        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'], 'SALDO_LABA': -x['sl'],       # O.2: saldo laba laporan\n"),
("        'KIRIM': 0, 'KOMISI'","        'KAPITALISASI_BIAYA': -kap_kum,                                           # O.2, K-29b: sebelum amortisasi, kredit\n        'KIRIM': 0, 'KOMISI'"),
("    for k_, v in pos.items(): KU","    assert set(akun) <= {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}\n    for k_, v in pos.items(): KU"),
])
s=open(D+'tulis.py',encoding='utf-8').read()
a=s.index("    # uji silang neraca saldo"); b=s.index("W(OUT + '/kunci.csv'")
s=s[:a]+"""    # uji silang O.2 (revisi 10): jumlah akun neraca nol; jumlah akun laba rugi = -(laba bersih kumulatif) + saldo IDLE
    jenis = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    ner = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('pendapatan', 'beban'))
    assert ner == 0, (t, float(ner))
    assert lr == -acc('lb', x['lb']) + akun['IDLE'], (t, float(lr))
    assert {jenis[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
"""+s[b:]
s=s.replace("neraca saldo AKUN berselisih tepat kapitalisasi kum - perbaikan kum","akun neraca berjumlah nol; akun laba rugi = laba bersih kum +/- IDLE")
open(D+'tulis.py','w',encoding='utf-8').write(s)
ed('kunci_md.py',[
("f\"Kapitalisasi pengembangan (K-29b) = ({n0(kd['sdm_tl'])} + {n0(kd['sdm_sp'])}) × {pc(KAP[t])} = {n0(kd['kap'])};",
 "f\"Kapitalisasi pengembangan (K-29b) = tenaga tidak langsung {n0(kd['sdm_tl'])} × {pc(KAP[t])} = {n0(kd['kap_tl'])} + staf {n0(kd['sdm_sp'])} × {pc(KAP[t])} = {n0(kd['kap_sp'])}, jumlah {n0(kd['kap'])};"),
("w()\nw('## 4. Pemeriksaan sendiri')\n","""w()
w('Nilai kontrak ketiga kontrak diisi langsung, jadi mengikuti isian tiap bulan dan tidak terkunci (K-11).')
w()
w('**Akun TB yang diperbarui di revisi 10 (O.2), kredit negatif.**')
kk = [sum(KAPDEV[u]['kap'] for u in T[:j + 1]) for j in range(len(T))]
tb(['Akun', 'Isi', 'Januari', 'Februari', 'Maret'], [
    ['KAPITALISASI_BIAYA', 'kapitalisasi pengembangan kumulatif, sebelum amortisasi'] + [n0(-v) for v in kk],
    ['PROVISI_PEMELIHARAAN', 'saldo provisi garansi, sudah dikurangi biaya perbaikan'] + [n0(-R[t]['peml']) for t in T],
    ['SALDO_LABA', 'saldo laba laporan, sudah memuat laba berjalan'] + [n0(-R[t]['sl']) for t in T]])
w('Jumlah akun neraca TB nol setiap bulan; jumlah akun laba rugi berbeda dari laba bersih kumulatif hanya sebesar saldo IDLE.')
w()
w('## 4. Pemeriksaan sendiri')
"""),
])
