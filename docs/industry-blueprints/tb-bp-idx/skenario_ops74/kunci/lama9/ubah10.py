import re
D='/home/claude/skenario_ops74/kunci/'
def ed(f,subs):
    s=open(D+f,encoding='utf-8').read()
    for a,b in subs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
ed('hitung.py',[
("        DL[t][p] = dict(dinas=dinas, tagih=dinas * V('L3.OPS74.TAGIH_DINAS_PCT_E8', t, p=p),\n",
 "        # K-15 rev 10: hanya perjalanan untuk unit yang ditagih\n        ptag = V('L3.OPS74.TAGIH_DINAS_PCT_E8', t, p=p); ftag = sdiv(VP[t][p]['tag'], VP[t][p]['kerja'])\n        DL[t][p] = dict(dinas=dinas, ptag=ptag, ftag=ftag, tagih=dinas * ptag * ftag,\n"),
("                        dasar=tagihan * (1 - PINT8[t][c]))",
 "                        dasar=tagihan * (1 - PINT8[t][c]),                      # butir 7: dasar piutang\n                        dasar_ppn=(tagihan + um) * (1 - PINT8[t][c]))           # butir 6: dasar PPN (rev 10)"),
("saldo = S0('L2.E8.SALDO_PENGEMBANGAN')\n",
 "saldo = S0('L2.E8.SALDO_PENGEMBANGAN')\nDV_AWAL = saldo; dv_sisa = saldo\nSISA_DV = V('L2.E8.SISA_MASA_PENGEMBANGAN', '*')     # kosong = saldo pembuka tidak diamortisasi (rev 10)\n"),
("    amort = sum((x for _, x in cic), F(0)); s0 = saldo;",
 "    am_awal = min(DV_AWAL / SISA_DV, dv_sisa) if SISA_DV else F(0); dv_sisa -= am_awal\n    amort = sum((x for _, x in cic), F(0)) + am_awal; s0 = saldo;"),
("DV[t].update(cic=cic, amort","DV[t].update(cic=cic, am_awal=am_awal, amort"),
("    ug_e = (SD[t]['LANGSUNG']['gaji'] + SD[t]['LANGSUNG']['harian']) * V('L3.OPS74.HARI_UTANG_GAJI_E8', t) / DAYS[t]\n",""),
("sb=sb, ug_e=ug_e, hpp=hpp8","sb=sb, hpp=hpp8"),
(" + S0('L2.E8.UTANG_GAJI') + sum("," + sum("),
("for o in O) * (1 - PINT10[t][c]) + KT[t][c]['dasar']\n                 for c in C}","for o in O) * (1 - PINT10[t][c])\n                 + KT[t][c]['dasar_ppn'] for c in C}"),
(" + lk8 + c8['ug_e']\n"," + lk8                 # K-96 rev 10: tanpa utang gaji E8\n"),
("        # pembagi wajib tidak nol\n","""        # rev 10: dasar PPN E8 = (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak) x (1 - porsi internal)
        for c in C:
            k_ = KT[t][c]
            out.append((t, f'dasar PPN E8 dari sisi saldo {c}', k_['dasar_ppn']
                        - (k_['neto'] - (k_['ak'] - k_['ak0']) + (k_['lk'] - k_['lk0'])) * (1 - PINT8[t][c])))
            out.append((t, f'dasar PPN - dasar piutang = uang muka bagian luar {c}',
                        k_['dasar_ppn'] - k_['dasar'] - k_['um'] * (1 - PINT8[t][c])))
        out.append((t, 'perjalanan ditagih ulang per unit ditagih', c8['tagih_dinas'] - sum(
            VP[t][p]['tag'] * V('L3.OPS74.DINAS_UNIT_E8', t, p=p) * V('L3.OPS74.TARIF_DINAS_E8', t, p=p) * IINF[t]
            * V('L3.OPS74.TAGIH_DINAS_PCT_E8', t, p=p) for p in P)))
        # mutasi saldo lapis umum, dari saldo pembuka dan arus kumulatif
        tt = T[:T.index(t) + 1]
        def kum(f): return sum((R[q][f] for q in tt), F(0))
        out.append((t, 'mutasi utang PPh', S0('L1.13.UTANG_PPH') + kum('pph') - kum('pph25') - kum('pph29') - x['pph_akhir']))
        out.append((t, 'mutasi saldo PPN', S0('L1.13.SALDO_PPN') + kum('ppn_k') - kum('ppn_m') - kum('setor') - x['ppn_akhir']))
        out.append((t, 'mutasi saldo laba', S0('L1.13.SALDO_LABA') + kum('lb') - kum('div') - x['sl']))
        out.append((t, 'mutasi liabilitas imbalan', S0('L1.9.LIAB_IMBALAN') + kum('imbal') - kum('pesangon') + kum('ukur') - x['imb']))
        out.append((t, 'mutasi provisi umum', S0('L1.12.PROVISI') + kum('prov_b') - kum('prov_p') - x['prov']))
        out.append((t, 'mutasi pinjaman berjangka', S0('L1.12.PINJAMAN', f=FAS[0]) + kum('cair') - kum('angs') - x['ki']))
        # pembagi wajib tidak nol
"""),
])
ed('tulis.py',[
("'K8_UTANG_GAJI': -c8['ug_e'],\n","\n"),
("'K8_BENCH': acc('bench', c8['bench']), 'K8_HPP': 0,",
 "'K8_BENCH': acc('bench', c8['bench']),\n        'K8_HPP': acc('bahan8', sum(INV8[t][m]['nilai_pakai'] for m in M)),                # rev 10: nilai bahan dipakai saja\n        'KAPITALISASI_BIAYA': -acc('kapbiaya', TK[t]['kap_t'] + DV[t]['kap']),            # rev 10: E10 + E8, kredit\n       "),
("""    # + nilai bahan E8 dipakai kumulatif (tidak punya akun beban) - kapitalisasi SDM E8 dan E10 kumulatif (akun SDM bruto)
""",""),
("""    bahan_cum = acc('_bahan', sum(INV8[t][m]['nilai_pakai'] for m in M))
    kap_cum = acc('_kap', DV[t]['kap'] + TK[t]['kap_t'])
""",""),
(" + bahan_cum - kap_cum\n","\n"),
("    assert tb == 0, (t, float(tb))\n","""    assert tb == 0, (t, float(tb))
    # O.2: jumlah akun laba rugi TB = -(laba bersih kumulatif) + IDLE + K8_BENCH + K14_BEBAN_RD
    jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    lr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('pendapatan', 'beban'))
    assert lr == -acc('_lb', x['lb']) + akun['IDLE'] + akun['K8_BENCH'] + akun['K14_BEBAN_RD'], (t, float(lr))
"""),
("kr('L2.E8.BENCH', '', t, c8['bench']); kr('L2.E8.UTANG_GAJI', '', t, c8['ug_e'])",
 "kr('L2.E8.BENCH', '', t, c8['bench'])\n    for c in C: kr('L2.E8.IF_DASAR_PPN', ix(c=c), t, KT[t][c]['dasar_ppn'])"),
("         'L2.E8.UTANG_GAJI': '-K8_UTANG_GAJI', 'L2.E8.SALDO","         'L2.E8.SALDO"),
])
ed('kunci_md.py',[
("f'× (1 − porsi internal) = {f0(k_[\"dasar\"])}.')",
 "f'dasar piutang = {f0(k_[\"tagihan\"])} × (1 − {f2(PINT8[t][c])}) = {f0(k_[\"dasar\"])}; '\n          f'dasar PPN = ({f0(k_[\"tagihan\"])} + {f0(k_[\"um\"])}) × (1 − {f2(PINT8[t][c])}) = {f0(k_[\"dasar_ppn\"])}.')"),
("Penagihan ulang dinas = {f0(c8[\"dinas\"])} × 0,6 = {f0(c8[\"tagih_dinas\"])}",
 "Penagihan ulang dinas (hanya unit ditagih) = {f0(DL[t][P1][\"dinas\"])} × {f2(DL[t][P1][\"ptag\"])} × ({f2(VP[t][P1][\"tag\"])} ÷ {f2(VP[t][P1][\"kerja\"])}) = {f0(c8[\"tagih_dinas\"])}"),
("""; utang gaji tenaga jasa = '
      f'({f0(SD[t]["LANGSUNG"]["gaji"])} + {f0(SD[t]["LANGSUNG"]["harian"])}) × 3 ÷ {DAYS[t]} = {f0(c8["ug_e"])}.')""",".')"),
("f'isi tagihan K-222, aset","f'mutasi PPN, PPh, saldo laba, dasar PPN E8 dari dua sisi, isi tagihan K-222, aset"),
])
