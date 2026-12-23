# Menerapkan perubahan revisi 11 atas skrip lama (sekali jalan, dari lama10/).
D='/home/claude/skenario_prd80/kunci/'
def ganti(f, daftar):
    s=open(D+'lama10/'+f,encoding='utf-8').read()
    for a,b in daftar:
        assert s.count(a)==1,(f,s.count(a),a)
        s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
ganti('hitung.py',[
("""# ------------------------------------------------------------------ harga komersial (K-11) dan bobot RSV (K-24)
HKOM, NRVSP, BOBOT, BOBOT_U = {}, {}, {}, {}""","""# ------------------------------------------------------------------ harga komersial (K-11) dan NRV titik pisah (K-24)
HKOM, NRVSP, BOBOT, BOBOT_U = {}, {}, {}, {}"""),
("""    tert = sum(HASIL[p] * NRVSP[(t, p)] for p in P if GAB[p])
    for p in P:
        if GAB[p]: BOBOT[(t, p)] = NRVSP[(t, p)] * HASIL_TOT / tert if tert != 0 else F(0)
        else: BOBOT[(t, p)] = F(1)
        BOBOT_U[(t, p)] = PORSI_UTAMA[p] * BOBOT[(t, p)]
    BOBOT[(t, '_tert')] = tert

""","\n"),
("""# ------------------------------------------------------------------ jam mesin, jam orang, utilisasi (K-22, K-31)
""","""# ------------------------------------------------------------------ bobot nilai jual relatif (K-24, revisi 11)
# ditimbang ton umpan masuk unit (input produksi K-21, sebelum olah ulang), bukan hasil persen
RSV = {}
for t in T:
    ton = sum(PR[t][p]['inp'] for p in P if GAB[p])
    nilai = sum(PR[t][p]['inp'] * NRVSP[(t, p)] for p in P if GAB[p])
    rata = nilai / ton if ton != 0 else F(0)
    RSV[t] = dict(ton=ton, nilai=nilai, rata=rata)
    for p in P:
        if GAB[p]: BOBOT[(t, p)] = NRVSP[(t, p)] / rata if nilai != 0 else F(0)
        else: BOBOT[(t, p)] = F(1)
        BOBOT_U[(t, p)] = PORSI_UTAMA[p] * BOBOT[(t, p)]

# ------------------------------------------------------------------ jam mesin, jam orang, utilisasi (K-22, K-31)
"""),
("""# ------------------------------------------------------------------ aset kelolaan engine (K-39) dan provisi (K-39a)
EA = {}""","""# ------------------------------------------------------------------ aset kelolaan engine (K-39), hak ambil-atau-bayar (K-39b), provisi (K-39a)
EA, HAK = {}, {}"""),
("assert ea0 == kat + ta + top\n","assert ea0 == kat + ta\nhak0 = sa('L2.E3.SALDO_HAK_BAHAN')\nassert hak0 == top      # hak yang sama, tidak dijumlah (K-39b)\n"),
("    belanja = pasang + kap + bayar\n    beban = am_kat + am_ta + hapus + pakai_hak + hangus\n","    belanja = pasang + kap                  # K-39 langkah 3\n    beban = am_kat + am_ta + hapus          # K-39 langkah 4\n"),
("    assert ea1 == kat1 + ta1 + top1\n    EA[t] = dict(gas_ambil=gas_ambil, kurang=kurang, bayar=bayar, hangus=hangus, pakai_hak=pakai_hak, top0=top, top1=top1,\n                 pasang",
 "    assert ea1 == kat1 + ta1\n    HAK[t] = dict(gas_ambil=gas_ambil, kurang=kurang, bayar=bayar, hangus=hangus, pakai_hak=pakai_hak,\n                  beban=pakai_hak + hangus, top0=top, top1=top1)\n    EA[t] = dict(pasang"),
(" * BOBOT_U[(t, p)] * hgas * I * (1 + ske)"," * BOBOT_U[(t, p)] * hgas * (1 + ske)"),
(" * (1 - PORSI_UTAMA[p]) * hgas * I * (1 + ske)"," * (1 - PORSI_UTAMA[p]) * hgas * (1 + ske)"),
("alok=alok[p], kredit=","alok=alok[p], serap_konv=upah[p] + en[p]['tot'] + ovh, kredit="),
("    mka = piut - ck + pers + pre0\n","    mka = piut - ck + pers + pre0 + hak0\n"),
("    hpp = hpp_p + idle + afk + hpp_ik + depl + bprov\n","    bhak = HAK[t]['beban']; bayar_hak = HAK[t]['bayar']      # K-39b\n    hpp = hpp_p + idle + afk + hpp_ik + depl + bprov + bhak\n"),
("(beli_b + dasar_lain + capex + belanja) * TPPN * PMASUK","(beli_b + dasar_lain + capex + belanja + bayar_hak) * TPPN * PMASUK"),
("pers_i + PP[t]['akhir']\n","pers_i + HAK[t]['top1'] + PP[t]['akhir']\n"),
("(capex + belanja) * (1 + TPPN * PMASUK)","(capex + belanja + bayar_hak) * (1 + TPPN * PMASUK)"),
("hpp_ik=hpp_ik, depl=depl,","hpp_ik=hpp_ik, depl=depl, bhak=bhak, bayar_hak=bayar_hak, hak1=HAK[t]['top1'],\n                serap_konv=sum(CO[t][p]['serap_konv'] for p in P),"),
("e['ea1'] - e['kat1'] - e['ta1'] - e['top1']))","e['ea1'] - e['kat1'] - e['ta1']))\n        h_ = HAK[t]\n        out.append((t, 'mutasi hak ambil-atau-bayar', h_['top0'] + h_['bayar'] - h_['hangus'] - h_['pakai_hak'] - h_['top1']))\n        out.append((t, 'mutasi PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))\n        out.append((t, 'mutasi PPh', x['pph_awal'] + x['pph'] - x['pph25'] - x['pph29'] - x['pph_akhir']))"),
("""        out.append((t, 'bobot: jumlah hasil x bobot - 0,92', sum(HASIL[p] * BOBOT[(t, p)] for p in P if GAB[p]) - HASIL_TOT))
""","""        out.append((t, 'bobot: jumlah ton masuk x bobot - jumlah ton masuk', sum(PR[t][p]['inp'] * BOBOT[(t, p)] for p in P if GAB[p]) - RSV[t]['ton']))
"""),
("round(float(EA[t]['bayar']))","round(float(HAK[t]['bayar']))"),
])
ganti('tulis.py',[
("'HPP_IKUTAN', 'K3_DEPLESI',\n","'HPP_IKUTAN', 'BIAYA_DISERAP', 'K3_DEPLESI', 'K3_BEBAN_HAK_BAHAN',\n"),
("'K3_DEPLESI': x['depl'], ","'K3_DEPLESI': x['depl'],\n         'BIAYA_DISERAP': -x['serap_konv'], 'K3_BEBAN_HAK_BAHAN': x['bhak'], "),
("'K3_ASET_ENGINE': x['ea1'],\n","'K3_ASET_ENGINE': x['ea1'], 'K3_HAK_BAHAN': x['hak1'],\n"),
("    for k_ in LR_KEYS: akun[k_] = cum[k_]\n","""    # kontrol TB (O.2)
    LBK = sum(R[u]['lb'] for u in T[:i + 1])
    assert sum(akun.values()) == 0, ('akun neraca', t, float(sum(akun.values())))
    assert sum(cum.values()) == -LBK + cum['IDLE'], ('akun laba rugi', t, float(sum(cum.values()) + LBK - cum['IDLE']))
    print('kontrol TB', t, 'akun neraca 0; akun laba rugi', rnd(sum(cum.values())), '= -laba kumulatif', rnd(-LBK), '+ IDLE', rnd(cum['IDLE']))
    for k_ in LR_KEYS: akun[k_] = cum[k_]
"""),
("kr('L3.PRD80.BAYAR_TOP', '', t, EA[t]['bayar'])","kr('L3.PRD80.BAYAR_TOP', '', t, HAK[t]['bayar'])"),
("""assert AKUN and all(TB0[a] == v for a, v in [('KAS', sa('L1.15.KAS')), ('K3_ASET_ENGINE', ea0),
                                              ('K3_PROVISI_ENGINE', -sa('L2.E3.SALDO_PROVISI_LAIN'))])
""","""def js(id_): return sum((F(v) for (i_, _), v in SAW.items() if i_ == id_), F(0))
TB_CEK = {'KAS': js('L1.15.KAS'), 'PIUTANG': js('L1.14.PIUTANG'), 'CKPN': -js('L1.14.CKPN_SALDO'), 'PREPAID': pre0,
          'PERS_BAHAN': js('L2.E3.SALDO_BAHAN'), 'PERS_WIP': js('L2.E3.SALDO_WIP'), 'PERS_JADI': js('L2.E3.SALDO_JADI'),
          'PERS_IKUTAN': js('L2.E3.SALDO_IKUTAN'), 'ASET_TETAP': js('L1.11.HARGA'), 'AKUM': -js('L1.11.AKUM'), 'ADP': js('L1.11.ADP'),
          'ROU': js('L1.12.ROU'), 'LIAB_SEWA': -js('L1.12.LIAB_SEWA'), 'K3_ASET_ENGINE': ea0, 'K3_HAK_BAHAN': hak0,
          'UTANG_USAHA': -js('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -js('L1.14.UTANG_LAIN'), 'AKRUAL': -js('L1.12.AKRUAL'),
          'UTANG_PPN': -js('L1.13.SALDO_PPN'), 'UTANG_PPH': -js('L1.13.UTANG_PPH'), 'UTANG_THR': -js('L1.9.UTANG_THR'),
          'UTANG_GAJI': -js('L1.9.UTANG_GAJI'), 'UTANG_BPJS': -js('L1.9.UTANG_BPJS'), 'UTANG_BONUS': -js('L1.9.UTANG_BONUS'),
          'LIAB_IMBALAN': -js('L1.9.LIAB_IMBALAN'), 'K3_PROVISI_ENGINE': -js('L2.E3.SALDO_PROVISI_LAIN'),
          'UTANG_BANK': -js('L1.12.PINJAMAN'), 'MODAL': -js('L1.13.MODAL'), 'SALDO_LABA': -js('L1.13.SALDO_LABA')}
assert set(TB0) <= set(TB_CEK)
for a_k, v_k in TB_CEK.items(): assert TB0.get(a_k, F(0)) == v_k, a_k
"""),
])
ganti('kunci_md.py',[
("gas bakar 6,5 USD × kurs, listrik Rp1.500/kWh, keduanya × indeks inflasi.","gas bakar 6,5 USD × kurs bulan itu tanpa indeks; listrik Rp1.500/kWh × indeks inflasi."),
("katalis 40 M, turnaround 6 M, hak ambil-atau-bayar 2 M. Volume","katalis 40 M, turnaround 6 M (jumlah 46 M). Hak ambil-atau-bayar gas awal 2 M (aset operasi, terpisah). Volume"),
("e = EA[t]; pv","e = EA[t]; hk = HAK[t]; rs = RSV[t]; pv"),
("bobot = {f2(NRVSP[(t, p)])} × 0,92 ÷ {f2(BOBOT[(t, \"_tert\")])} = ","bobot = {f2(NRVSP[(t, p)])} ÷ {f2(rs[\"rata\"])} = "),
("""    w()
    w('**K-10 / K-23 / K-21 volume jual""","""    w(f'- Rata-rata NRV tertimbang ton masuk unit (input produksi K-21, tabel berikut; sebelum olah ulang) = {f2(rs["nilai"])} ÷ {f4(rs["ton"])} = {f2(rs["rata"])}.')
    w()
    w('**K-10 / K-23 / K-21 volume jual"""),
("Harga gas bakar {f0(c_[\"hgas\"])} × indeks.","Harga gas bakar {f0(c_[\"hgas\"])} (tanpa indeks). Biaya konversi diserap (upah + energi + overhead, kelima produk) = {f2(x[\"serap_konv\"])}."),
("**K-39 / K-39a aset kelolaan engine dan provisi.**","**K-39 / K-39a / K-39b aset kelolaan engine, provisi, dan hak ambil-atau-bayar.**"),
("""gas diambil {f4(e["gas_ambil"])}; kekurangan {f4(e["kurang"])}; '
      f'bayar {f2(e["bayar"])}; hangus {f2(e["hangus"])}; pemakaian hak = ({f2(e["top0"])} + {f2(e["bayar"])} − {f2(e["hangus"])})""",
 """gas diambil {f4(hk["gas_ambil"])}; kekurangan {f4(hk["kurang"])}; '
      f'bayar {f2(hk["bayar"])}; hangus {f2(hk["hangus"])}; pemakaian hak = ({f2(hk["top0"])} + {f2(hk["bayar"])} − {f2(hk["hangus"])})"""),
("{f2(e[\"pakai_hak\"])}; saldo hak {f2(e[\"top1\"])}.","{f2(hk[\"pakai_hak\"])}; beban hak {f2(hk[\"beban\"])}; saldo hak **{f2(hk[\"top1\"])}**."),
("+ beban aset engine {4} + penambahan provisi {5} = **{6}**.","+ beban aset engine {4} + penambahan provisi {5} + beban hak ambil-atau-bayar {6} = **{7}**."),
("f2(x['bprov']), f2(x['hpp'])))","f2(x['bprov']), f2(x['bhak']), f2(x['hpp'])))"),
("+ capex {5} + belanja engine {6}; '","+ capex {5} + belanja engine {6} + ambil-atau-bayar {11}; '"),
("f2(x['ppn_awal']), f2(x['ppn_akhir'])))\n","f2(x['ppn_awal']), f2(x['ppn_akhir']), f2(x['bayar_hak'])))\n"),
("dibayar di muka {f2(x[\"prepaid\"])}.","dibayar di muka {f2(x[\"prepaid\"])}; hak ambil-atau-bayar {f2(x[\"hak1\"])}."),
])
