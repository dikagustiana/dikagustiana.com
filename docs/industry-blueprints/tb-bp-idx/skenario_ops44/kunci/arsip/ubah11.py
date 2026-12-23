import re
D='/home/claude/skenario_ops44/kunci/'
def sub(f, prs):
    s=open(D+f,encoding='utf-8').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
sub('hitung.py',[
("# Hitung tangan KUNCI OPS-44, langsung","# Revisi 11: K-27, K-111, K-112, K-131/K-133 (dan K-14, K-38, K-117 revisi 10).\n# Hitung tangan KUNCI OPS-44, langsung"),
# K-14 / K-111 / K-117: blok yang harus kosong supaya aturan khususnya memang tidak kena
("# --------------------------------------------------------------- B.1 armada tanpa",
"""# K-14, K-38, K-111, K-117 (revisi 10): cabang yang tidak dihitung di sini harus benar-benar kosong di masukan
KOSONG = ('L2.E6.UNIT_LEPAS_KELOLA', 'L2.E6.HASIL_LEPAS_UNIT', 'L2.E6.UNIT_SISA_UMUR', 'L2.E6.UJ_LAYANAN', 'L2.E6.HARI_KASBON', 'L2.E6.RUTE_LAYANAN',
          'L2.E6.TARIF_TANGANI', 'L2.E6.SUBKON_PCT', 'L2.E6.TARIF_VENDOR', 'L2.E6.KOSONG_PCT', 'L2.E6.SERVIS_BULAN_UNIT', 'L2.E6.DOCKING_BAYAR',
          'L2.E6.BEBAN_JUAL_LAIN', 'L2.E7.PORSI_KAPITAL', 'L2.E7.MASA_AMORT_PENGEMBANGAN', 'L2.E7.MARKUP', 'L2.E7.DISKON_NEGO', 'L2.E7.KOEF',
          'L2.E7.TARIF_BORONG', 'L2.E7.TARIF_SEWA', 'L2.E7.OVH_TUNDA', 'L2.E7.PORSI_INTERNAL', 'L2.E7.NILAI_KONTRAK_LANGSUNG', 'L2.E7.HARGA_VO')
assert not [k_ for k_, v_ in IS.items() if k_[0] in KOSONG and v_ not in ('', None) and (not v_.replace('.', '').isdigit() or F(v_) != 0)]

# --------------------------------------------------------------- B.1 armada tanpa"""),
("               rugi=s0('L2.E7.RUGI_KONTRAK_SALDO', r=r)) for r in RK}\nfor t in T:\n",
"""               rugi=s0('L2.E7.RUGI_KONTRAK_SALDO', r=r), nk0=None, tarif=None, vk=None,
               kum={i: s0('L2.E7.KURVA_S_KUM', r=r, i=i) for i in IT}) for r in RK}     # K-111: porsi volume kumulatif pembuka wajib dibaca
for t in T:
"""),
("fs = min(F(1), UTIL7[t] / g('L2.E7.KAP_NORMAL', t)); idle = sm(tet.values()) * (1 - fs)\n",
"""fs = min(F(1), UTIL7[t] / g('L2.E7.KAP_NORMAL', t)); idle_pool = sm(tet.values()) * (1 - fs)
    idle_tk = tk('LANGSUNG') * P7 if jml['jo'] == 0 else F(0)      # K-131, K-133: tenaga langsung tanpa jam orang
    idle = idle_pool + idle_tk
"""),
("util=UTIL7[t], idle=idle, tunai","util=UTIL7[t], idle=idle, idle_pool=idle_pool, idle_tk=idle_tk, tunai"),
("        d['nk0'] = sm(k_['vk'][i] * d['tarif'][i] for i in IT)\n",
"""        # K-111 nilai kontrak awal: Januari penuh; sesudahnya kenaikan tarif hanya atas volume belum dikerjakan di awal bulan
        d['kum0'] = s_['kum']
        if s_['nk0'] is None:
            d['naik'] = {i: F(0) for i in IT}; d['nk0'] = sm(k_['vk'][i] * d['tarif'][i] for i in IT); d['nk_lalu'] = None
        else:
            d['naik'] = {i: s_['vk'][i] * (1 - s_['kum'][i]) * (d['tarif'][i] - s_['tarif'][i])
                         + (k_['vk'][i] - s_['vk'][i]) * d['tarif'][i] for i in IT}
            d['nk_lalu'] = s_['nk0']; d['tarif_lalu'] = s_['tarif']; d['nk0'] = s_['nk0'] + sm(d['naik'].values())
        d['kum'] = {i: s_['kum'][i] + g('L3.OPS44.PORSI_VOL_BULAN', t, r=r, i=i) for i in IT}   # tanpa skenario, tanpa VO
"""),
("d['vo'] = sm(k_['vo'][i] * d['nk0'] * k_['cu'][i] / k_['bac0'] for i in IT)","d['vo'] = sm(k_['vo'][i] * d['tarif'][i] for i in IT)"),
("d['upah'] = tk('LANGSUNG') * P7 * k_['jo'] / jml['jo']","d['upah'] = tk('LANGSUNG') * P7 * k_['jo'] / jml['jo'] if jml['jo'] else F(0)"),
("peml=d['peml'], rugi=d['rugi'])\n    X['tender']","peml=d['peml'], rugi=d['rugi'],\n                      nk0=d['nk0'], tarif=d['tarif'], vk=k_['vk'], kum=d['kum'])\n    X['tender']"),
("jr = lambda t, f_:",
"""# K-27: piutang klaim = klaim bulan itu (paling banyak penuh) + bagian klaim bulan lalu yang belum cair (paling banyak penuh)
KLAIM = {}
for i, t in enumerate(T):
    kl = sm(BO[t][v]['pulih'] for v in V); hk = g('L2.E6.HARI_KLAIM', t)
    kl0 = sm(BO[prv(i)][v]['pulih'] for v in V) if i else F(0)
    p1 = min(F(1), hk / DAYS[t]); p0 = min(F(1), max(F(0), hk - DAYS[t]) / DAYS[prv(i)]) if i else F(0)
    KLAIM[t] = dict(kl=kl, kl0=kl0, p1=p1, p0=p0, saldo=kl * p1 + kl0 * p0, cek=min(F(0), DAYS[t] + DAYS[prv(i)] - hk) if i else F(0))
jr = lambda t, f_:"""),
("x['pklaim'] = x['pulih'] * g('L2.E6.HARI_KLAIM', t) / D","x['pklaim'] = KLAIM[t]['saldo']"),
("- jr(t, 'ovh') - k7['idle']))","- jr(t, 'ovh') - k7['idle_pool']))"),
("- jr(t, 'upah')))\n        o.append((t, 'biaya armada dibagikan'","- jr(t, 'upah') - k7['idle_tk']))\n        o.append((t, 'biaya armada dibagikan'"),
("            o.append((t, f'uang muka {r}'",
"""            # K-111 dihitung lagi dengan jalan lain: volume tiap bulan pada tarif saat dikerjakan + sisa volume pada tarif bulan itu
            alt = F(0)
            for it in IT:
                kum, vkk = s0('L2.E7.KURVA_S_KUM', r=r, i=it), KT[t][r]['vk'][it]
                alt += kum * vkk * KO[T[0]]['r'][r]['tarif'][it]; sisa = 1 - kum
                for tt in T[:i]:
                    p = g('L3.OPS44.PORSI_VOL_BULAN', tt, r=r, i=it); alt += p * vkk * KO[tt]['r'][r]['tarif'][it]; sisa -= p
                alt += sisa * vkk * d['tarif'][it]
            o.append((t, f'nilai kontrak awal jalan kedua {r}', d['nk0'] - alt))
            o.append((t, f'pendapatan kumulatif {r}', d['pk0'] + d['pdpt'] - d['nk'] * d['poc']))
            o.append((t, f'uang muka {r}'"""),
])
sub('kunci_md.py',[
("indeks harga solar naik ke 1,08 sehingga seluruh nilai kontrak dinilai ulang, ","indeks harga solar naik ke 1,08 sehingga tarif naik untuk volume yang belum dikerjakan (volume yang sudah dikerjakan tetap pada nilai lamanya), "),
("f'Klaim pulih {n(x[\"pulih\"])}; piutang klaim = × 60 ÷ {D} = {n(x[\"pklaim\"])}. ","f'Klaim pulih {n(x[\"pulih\"])}; piutang klaim (K-27) = {n(KLAIM[t][\"kl\"])} × {q(KLAIM[t][\"p1\"])} + klaim bulan lalu {n(KLAIM[t][\"kl0\"])} × {q(KLAIM[t][\"p0\"])} = {n(x[\"pklaim\"])}; cek hari klaim (memo) {n(KLAIM[t][\"cek\"])} hari. "),
("""        P('- Nilai kontrak awal (K-111) = ' + ' + '.join(f'{n(k_["vk"][i])} × {q(d["tarif"][i])}' for i in it) + f' = {n(d["nk0"])}.')
""","""        if d['nk_lalu'] is None:
            P('- Nilai kontrak awal (K-111, seluruh volume) = ' + ' + '.join(f'{n(k_["vk"][i])} × {q(d["tarif"][i])}' for i in it) + f' = {n(d["nk0"])}.')
        else:
            P(f'- Nilai kontrak awal (K-111) = nilai bulan lalu {n(d["nk_lalu"])} + ' + ' + '.join(f'{n(k_["vk"][i])} × (1 − {q(d["kum0"][i])}) × ({q(d["tarif"][i])} − {q(d["tarif_lalu"][i])})' for i in it) + f' = {n(d["nk0"])}.')
"""),
("× ({n(d[\"nk0\"])} × {n(k_[\"cu\"][i])} ÷ {n(k_[\"bac0\"])})'","× tarif efektif {q(d[\"tarif\"][i])}'"),
("menganggur = {n(sm(k7[\"tet\"].values()))} × (1 − {n(k7[\"fs\"], 6)}) = {n(k7[\"idle\"])}.","menganggur = {n(sm(k7[\"tet\"].values()))} × (1 − {n(k7[\"fs\"], 6)}) + tenaga langsung tanpa jam orang {n(k7[\"idle_tk\"])} = {n(k7[\"idle\"])}."),
])
