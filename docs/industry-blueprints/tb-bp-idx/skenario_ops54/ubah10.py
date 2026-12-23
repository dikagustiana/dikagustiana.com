def ed(f, subs):
    s = open(f, encoding='utf-8').read()
    for a, b in subs:
        assert s.count(a) == 1, (f, s.count(a), a)
        s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
ed('hitung.py', [
("MASA_AMORT = 36\n", "MASA_AMORT = 36\nSISA_PENGEMBANGAN = None                              # revisi 10, K-28: kosong = saldo pembuka tidak diamortisasi\n"),
("HARI_UTANG_GAJI = 3\n", ""),
("ug_engine=50000000,", "ug_engine=0,"),
("O['pers'] = {m:", "# ug_engine: utang gaji engine dihapus di revisi 10 (K-34); disimpan nol hanya karena bagian masukan tulis.py menyebutnya\nO['pers'] = {m:"),
("        tagih = dinas * DINAS_TAGIH.get(p, 0)\n",
 "        # K-15 revisi 10: hanya perjalanan hari-inspektur yang ditagih\n        ftag = VP[t][p]['tag'] / VP[t][p]['kerja'] if VP[t][p]['kerja'] else F(0)\n        tagih = dinas * DINAS_TAGIH.get(p, 0) * ftag\n"),
("dict(dinas=dinas, tagih=tagih,", "dict(dinas=dinas, ftag=ftag, tagih=tagih,"),
("diakui=diakui, lk=lk,\n                        tagihan=tagihan)", "diakui=diakui, lk=lk,\n                        tagihan=tagihan, dasar_ppn=tagihan + um)               # K-19 butir 6"),
("    amort = sum(x for _, x in cic)\n",
 "    am_baru = sum(x for _, x in cic)\n    am_awal = min(F(O['pengembangan']) / SISA_PENGEMBANGAN, sisa_dev) if SISA_PENGEMBANGAN else F(0)\n    sisa_dev -= am_awal\n    amort = am_baru + am_awal\n"),
("saldo = F(O['pengembangan'])\n", "saldo = F(O['pengembangan']); sisa_dev = F(O['pengembangan'])\n"),
("DV[t].update(cic=cic, amort=amort,", "DV[t].update(cic=cic, am_awal=am_awal, amort=amort,"),
("bench=bench, sb=sb,\n                      ug_e=(SD[t]['LANGSUNG']['gaji'] + SD[t]['LANGSUNG']['harian']) * HARI_UTANG_GAJI / DAYS[t])", "bench=bench, sb=sb)"),
("umd=F(O['um_dinas']), uge=F(O['ug_engine']),", "umd=F(O['um_dinas']),"),
("+ sum(O['liab_kontrak'].values()) + O['ug_engine'])", "+ sum(O['liab_kontrak'].values()))"),
("ppn_k = (sum(kt[c]['tagihan'] * PKENA[c]", "ppn_k = (sum(kt[c]['dasar_ppn'] * PKENA[c]"),
("    uge = c_['ug_e']\n", ""),
("+ prov + lk_tot + uge)", "+ prov + lk_tot)"),
("    sdm_kas -= (uge - st['uge'])\n", ""),
("sum(kt[c]['um'] for c in C)\n", "sum(kt[c]['um'] * (1 + PKENA[c] * TPPN) for c in C)\n"),
("lk_tot=lk_tot, uge=uge,", "lk_tot=lk_tot,"),
("umd0=st['umd'], uge0=st['uge'])", "umd0=st['umd'])"),
("umd=umd, uge=uge, modal=modal", "umd=umd, modal=modal"),
("'uge', rnd(x['uge']),\n              ", ""),
("        d = DV[t]\n        out.append((t, 'mutasi aset pengembangan'",
 "        out.append((t, 'mutasi saldo PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))\n"
 "        out.append((t, 'mutasi utang PPh', x['pph_awal'] + x['pph'] - PPH25 - x['pph29'] - x['pph_akhir']))\n"
 "        out.append((t, 'kontrol K-19: jumlah dasar PPN - (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak)',\n"
 "                    sum(KT[t][c]['dasar_ppn'] - (KT[t][c]['neto'] - KT[t][c]['ak'] + KT[t][c]['ak0'] + KT[t][c]['lk'] - KT[t][c]['lk0']) for c in C)))\n"
 "        d = DV[t]\n        out.append((t, 'mutasi aset pengembangan'"),
])
ed('tulis.py', [
("'K8_LIAB_MUKA': -x['lk_tot'], 'K8_UTANG_GAJI': -x['uge'],", "'K8_LIAB_MUKA': -x['lk_tot'], 'SALDO_LABA': -x['sl'],"),
("        'K8_DINAS': acc('dinas'", "        # revisi 10 (bagian O): K8_HPP = nilai bahan dipakai saja; KAPITALISASI_BIAYA = pengurang biaya SDM (kredit)\n"
 "        'K8_HPP': acc('bahan', sum(BB[t][(p, m)] for p in P for m in M)), 'KAPITALISASI_BIAYA': -acc('kap', x['kapital']),\n        'K8_DINAS': acc('dinas'"),
("    kr('L2.E8.UTANG_GAJI', '', t, c_['ug_e'])\n", ""),
("kr('L2.E8.TAGIHAN', ix(c=cc), t, k_['tagihan'])\n", "kr('L2.E8.TAGIHAN', ix(c=cc), t, k_['tagihan'])\n        kr('L2.E8.IF_DASAR_PPN', ix(c=cc), t, k_['dasar_ppn'])\n"),
])
s = open('tulis.py', encoding='utf-8').read()
a = s.index("    # uji silang: neraca saldo akhir berjumlah nol."); b = s.index("W(OUT + '/kunci.csv'")
s = s[:a] + """    # uji silang: akun neraca (SALDO_LABA akhir) berjumlah nol; akun laba rugi = -(laba bersih kumulatif) + IDLE + K8_BENCH (bagian O)
    tb_n = sum(F(v) for k_, v in akun.items() if JENIS[k_] in ('aset', 'liabilitas', 'ekuitas'))
    tb_lr = sum(F(v) for k_, v in akun.items() if JENIS[k_] in ('pendapatan', 'beban'))
    assert all(JENIS[k_] in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban') for k_ in akun)
    assert tb_n == 0, (t, float(tb_n))
    assert tb_lr == -acc('_lb', x['lb']) + akun['IDLE'] + akun['K8_BENCH'], (t, float(tb_lr))
""" + s[b:]
s = s.replace("TBCEK = {}\n", "JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}\n")
s = s.replace("neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan'", "akun neraca berjumlah nol dan akun laba rugi cocok dengan laba bersih tiap bulan'")
open('tulis.py', 'w', encoding='utf-8').write(s)
ed('kunci_md.py', [
(" Hari gaji terutang engine {HARI_UTANG_GAJI} (saldo awal {n0(O[\"ug_engine\"])}).", " Sisa masa amortisasi saldo pembuka aset pengembangan kosong."),
("         ['Utang gaji tenaga jasa (engine)', n0(O['ug_engine'])],\n", ""),
("'Penagihan ulang dinas', 'Subkontraktor", "'Penagihan ulang dinas = biaya dinas × porsi ditagihkan × (unit ditagih ÷ unit dikerjakan)', 'Subkontraktor"),
("× {pc(DINAS_TAGIH.get(p, 0))} = {n2(d['tagih'])}", "× {pc(DINAS_TAGIH.get(p, 0))} × ({q(VP[t][p]['tag'])} ÷ {q(VP[t][p]['kerja'])}) = {n2(d['tagih'])}"),
("'Dasar tagihan = neto − kenaikan aset kontrak − diakui'],", "'Dasar tagihan = neto − kenaikan aset kontrak − diakui', 'Dasar PPN keluaran = dasar tagihan + uang muka diterima'],"),
("− {n2(k_['diakui'])} = {n2(k_['tagihan'])}\"]", "− {n2(k_['diakui'])} = {n2(k_['tagihan'])}\",\n         f\"{n2(k_['tagihan'])} + {n0(k_['um'])} = {n2(k_['dasar_ppn'])}\"]"),
("(saldo pembuka tidak diamortisasi). Saldo", "(bagian saldo pembuka {n0(dv['am_awal'])}, sisa masanya kosong). Saldo"),
("f\"{n2(KT[t][c]['tagihan'])} × {pc(PKENA[c])}\" for c in C) + f\" + penagihan", "f\"dasar PPN {c} {n2(KT[t][c]['dasar_ppn'])} × {pc(PKENA[c])}\" for c in C) + f\" + penagihan"),
(" + utang gaji tenaga jasa {n2(x['uge'])}", ""),
("jumlah semua baris `AKUN:` (tanpa `IDLE` dan `K8_BENCH`) + nilai bahan dipakai kumulatif − kapitalisasi pengembangan kumulatif + saldo laba pembuka (kredit) − dividen kumulatif = nol tiap bulan;",
 "jumlah akun neraca (termasuk `SALDO_LABA` akhir) = nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`;"),
("'Hari gaji terutang engine 3, hari gaji belum dibayar lapis umum 5; saldo awal utang gaji tenaga jasa 50 juta.'", "'Hari gaji belum dibayar lapis umum 5; saldo awal utang gaji kelima kelompok tidak nol (jumlah 128 juta). Engine tidak punya utang gaji sendiri.'"),
("saldo awal 180 juta tidak diamortisasi.", "saldo awal 180 juta tidak diamortisasi karena sisa masanya kosong."),
])
s = open('kunci_md.py', encoding='utf-8').read().split('\n')
s = [l for l in s if 'Utang gaji tenaga jasa engine (K-34)' not in l]
open('kunci_md.py', 'w', encoding='utf-8').write('\n'.join(s))
