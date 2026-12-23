D='/home/claude/skenario_ops73/kunci/'
def ed(f, prs):
    s=open(D+f,encoding='utf-8').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:60]); s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
ed('hitung.py',[
("        e['dasar_piut'] = e['tagih'] * (1 - e['pint'])\n",
"""        # K-20/K-90 (revisi 10): PPN di dalam tagihan kredit = dasar PPN keluaran (sudah sesudah eliminasi) x porsi kredit x porsi kena PPN x tarif
        e['ppn_kredit'] = e['dasar_ppn_k'] * pk * V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN
        e['tagih_elim'] = e['tagih'] * (1 - e['pint'])
        e['piut_bruto'] = e['tagih_elim'] + e['ppn_kredit']
"""),
("def piut_dasar(t, c): return (EN[t][c]['dasar_piut'] if c in C12 else F(0)) + (CE[t]['dasar_piut_c'][c] if c in C10 else F(0))",
"""def piut_dasar(t, c):     # K-90: tagihan termasuk PPN; PPN mengikuti engine pemilik kanal (K-240)
    return ((EN[t][c]['piut_bruto'] if c in C12 else F(0))
            + (CE[t]['dasar_piut_c'][c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) if c in C10 else F(0)))"""),
("piut_dasar(t, c) * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * V(","piut_dasar(t, c) * V("),
("        out.append((t, 'utang PPh = awal",
"""        out.append((t, 'saldo PPN = awal + keluaran - masukan - setoran', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'cadangan = awal + beban', x['ckpn0'] + x['bck'] - sum(x['ckpn'].values())))
        out.append((t, 'PPN di piutang E12 = PPN keluaran kanal E12 x porsi kredit', sum(EN[t][c]['ppn_kredit'] - ppn_dasar(t, c)
                    * V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN * V('L2.E12.PORSI_KREDIT', t, c=c) for c in C12)))
        out.append((t, 'utang PPh = awal"""),
])
ed('tulis.py',[
("        'K14_BEBAN_RD': acc('rd'","        'KAPITALISASI_BIAYA': -acc('kapbiaya', x10['kapital']),\n        'K14_BEBAN_RD': acc('rd'"),
("'K14_BEBAN_RD', 'IDLE', 'PPH_FINAL'","'K14_BEBAN_RD', 'KAPITALISASI_BIAYA', 'IDLE', 'PPH_FINAL'"),
("""    # uji silang neraca saldo akhir: semua akun (tanpa reklasifikasi) + saldo laba (awal - dividen) = biaya pengembangan dikapitalisasi
    # kumulatif (akun SDM menurut sifat memuat biaya yang dikapitalisasi; tidak ada akun TB lawan untuk kapitalisasi)
    kap_cum = sum(CE[tt]['kapital'] for tt in T[:i + 1])
""","""    # uji silang neraca saldo akhir: semua akun (tanpa reklasifikasi) + saldo laba (awal - dividen) = 0; KAPITALISASI_BIAYA (kredit)
    # adalah lawan penambahan K14_ASET_PL_DEV (bagian O revisi 10)
"""),
("assert tb == kap_cum, (t, float(tb), float(kap_cum))","assert tb == 0, (t, float(tb))"),
(" for tt in T[:i + 1]) - kap_cum"," for tt in T[:i + 1])"),
("(dengan kapitalisasi)","(selisih nol)"),
])
ed('kunci_md.py',[
("penerimaan tunai = (NTB + layanan) × 95% = {n0(e['terima'])}.\")",
"penerimaan tunai = (NTB + layanan) × 95% = {n0(e['terima'])}.\")\n    w(f\"- PPN di dalam tagihan kredit = dasar PPN keluaran {q(e['dasar_ppn_k'], 2)} (komisi neto + layanan, × 97%) × 5% × {pc(V('L1.13.PORSI_KENA_PPN', t, c=c))} × 11% = {q(e['ppn_kredit'], 2)}. Tagihan kredit sesudah eliminasi = × 97% = {q(e['tagih_elim'], 2)}; dasar piutang = {q(e['piut_bruto'], 2)}.\")"),
("    w(f\"- Piutang: \" +","    w(f\"- Piutang = tagihan termasuk PPN × hari piutang ÷ {D} (kanal komisi: tagihan kredit sesudah eliminasi + PPN di dalam tagihan kredit; kanal E10: tagihan terbit × (1 + PPN)): \" +"),
("w('## 5. Pemeriksaan')\nw()\n","""w('## 5. Pemeriksaan')
w()
w('Akun TB `KAPITALISASI_BIAYA` (kredit, kumulatif sejak Januari) = − jumlah dikapitalisasi: ' + tri(lambda t: n0(-sum(CE[tt]['kapital'] for tt in T[:T.index(t) + 1]))) + '. Dengan akun ini jumlah akun laba rugi TB tanpa `K14_BEBAN_RD` dan `IDLE` = − laba bersih kumulatif, selisih nol di ketiga bulan. Saldo pembuka piutang dan cadangan kanal komisi dipakai apa adanya (masih cara lama), jadi Januari memuat penyesuaian sekali.')
w()
"""),
])
