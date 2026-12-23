import re
def ganti(f, prs):
    s=open(f,encoding='utf-8').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
ganti('hitung.py',[
("import csv\nfrom fractions","import csv, os\nfrom fractions"),
("OUT = '/home/claude/backtest/OPS-41'\nMAS","OUT = os.environ.get('OPS41_OUT', '/home/claude/backtest/OPS-41')   # folder uji coba boleh diberikan lewat OPS41_OUT\nMAS"),
("    nb = F(NB0[v]); uk = F(KELOLA0[v]); ubuka = F(NB0[v]); ubuka_sisa = ubuka\n",
"""    nb = F(NB0[v]); uk = F(KELOLA0[v]); ubuka = F(NB0[v]); ubuka_sisa = ubuka
    bruto = F(0); turun = []                       # revisi 10: harga perolehan pembelian yang masih dimiliki; (bulan lepas, bruto dilepas)
"""),
("        laba = hasil - nb_lepas\n",
"""        laba = hasil - nb_lepas
        porsi = lepas_u / uk if uk else F(0)                            # porsi unit dilepas (revisi 10)
        bruto0 = bruto; bruto_lepas = porsi * bruto0
        if bruto_lepas: turun.append((t, bruto_lepas))
"""),
("""        cicil_buka = ubuka / UNIT_SISA_UMUR[v] if v in UNIT_SISA_UMUR else F(0)
        batas_a = ubuka_sisa; batas_b""",
"""        dasar0 = ubuka; ubuka = ubuka * (1 - porsi)                     # dasar turun sebelum cicilan bulan lepas
        cicil_buka = ubuka / UNIT_SISA_UMUR[v] if v in UNIT_SISA_UMUR else F(0)
        batas_a = ubuka_sisa * (1 - porsi); batas_b"""),
("""        cicil_baru = sum(x for _, x in cic_u)
""","""        cic_turun = [(tl, x / UMUR_EKONOMIS[v]) for tl, x in turun if mi(tl) <= mi(t) < mi(tl) + UMUR_EKONOMIS[v]]
        cicil_baru = sum(x for _, x in cic_u) - sum(x for _, x in cic_turun)
"""),
("        p_baru = min(cicil_baru, batas_baru)\n","        p_baru = max(F(0), min(cicil_baru, batas_baru))\n        bruto = bruto0 + beli_rp - bruto_lepas\n"),
("        ubuka_sisa -= p_buka\n        nb =","        ubuka_sisa = batas_a - p_buka\n        nb ="),
("nb0=nb0, uk0=uk0, usisa0=usisa0, nb=nb, uk=uk)","nb0=nb0, uk0=uk0, usisa0=usisa0, nb=nb, uk=uk, porsi=porsi, dasar0=dasar0, dasar=ubuka,\n                        bruto0=bruto0, bruto_lepas=bruto_lepas, bruto=bruto, cic_turun=cic_turun, usisa=ubuka_sisa)"),
("    ovh_tunai = pool_tunai + servis + uj + rute + tangani + vendor + rusak   # K-66","    ovh_tunai = pool_tunai + servis + rute + tangani + vendor + rusak   # K-66 revisi 10: uang jalan tunai lewat kasbon"),
("              + (kasbon - st['kasbon']) + (umpk","              + uj + (kasbon - st['kasbon']) + (umpk"),
("            out.append((t, f'mutasi unit kelolaan {v}'",
"""            out.append((t, f'mutasi harga perolehan pembelian yang dimiliki {v}', e['bruto0'] + e['beli_rp'] - e['bruto_lepas'] - e['bruto']))
            # hitungan kedua K-28a: tiap rombongan pembelian dan saldo pembuka dikali sisa porsi sesudah tiap pelepasan
            def sisa_porsi(sejak):
                p = F(1)
                for tt in T[sejak:i + 1]: p *= 1 - EA[tt][v]['porsi']
                return p
            alt = F(NB0[v]) * sisa_porsi(0) / UNIT_SISA_UMUR[v] if v in UNIT_SISA_UMUR else F(0)
            alt += sum(EA[T[j]][v]['beli_rp'] * sisa_porsi(j + 1) / UMUR_EKONOMIS[v] for j in range(i + 1) if EA[T[j]][v]['beli_rp'])
            out.append((t, f'penyusutan unit baru = hitungan per rombongan {v}', e['peny'] - alt))
            out.append((t, f'mutasi unit kelolaan {v}'"""),
("            out.append((t, f'mutasi unit armada {v}'","            assert 0 <= e['porsi'] <= 1 and e['usisa'] >= 0 and e['bruto'] >= 0\n            out.append((t, f'mutasi unit armada {v}'"),
("        out.append((t, 'kas awal + arus kas bersih - kas akhir'",
"""        ppn0 = F(O['ppn']) if i == 0 else R[T[i - 1]]['ppn_akhir']; pph0 = F(O['pph']) if i == 0 else R[T[i - 1]]['pph_akhir']
        out.append((t, 'mutasi saldo PPN', ppn0 + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi utang PPh', pph0 + x['pph'] - PPH25 - x['pph29'] - x['pph_akhir']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir'"""),
])
