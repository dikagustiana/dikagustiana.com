# ------------------------------------------------------------------ penjualan, beban, pajak, kas
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = {id_: 'GA_' + id_.split('.')[2].replace('_DASAR', '') for id_ in GA_ID}
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
KI, RK = FAS
for f_ in FAS: assert gs('L1.12.JENIS', ix(('f', f_))) == ATTR[('f', f_)]['L1.12.JENIS']
assert gs('L1.12.JENIS', ix(('f', KI))) == 'BERJANGKA' and gs('L1.12.JENIS', ix(('f', RK))) == 'REVOLVER'

O = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', ix(('c', c))) for c in C},
         ckpn={c: sa('L1.14.CKPN_SALDO', ix(('c', c))) for c in C},
         bahan=sum(sa('L2.E3.SALDO_BAHAN', ix(('m', m))) for m in M), wip=sum(sa('L2.E3.SALDO_WIP', ix(('p', p))) for p in P),
         fg=sum(sa('L2.E3.SALDO_JADI', ix(('p', p))) for p in P), ikv=sum(sa('L2.E3.SALDO_IKUTAN', ix(('b', b))) for b in B), aset_e=sa('L2.E3.SALDO_ASET_LAIN'), prov_e=sa('L2.E3.SALDO_PROVISI_LAIN'),
         prepaid=pre0, akrual=sa('L1.12.AKRUAL'), provisi=sa('L1.12.PROVISI'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', ix(('k', k))) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', ix(('k', k))) for k in K},
         thr={k: sa('L1.9.UTANG_THR', ix(('k', k))) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', ix(('k', k))) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), dt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
         modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'),
         ki=sa('L1.12.PINJAMAN', ix(('f', KI))), rk=sa('L1.12.PINJAMAN', ix(('f', RK))),
         fa=sum(AS[a]['h0'] - AS[a]['ak0'] for a in A), adp=sum(sa('L1.11.ADP', ix(('a', a))) for a in A),
         rou=sa('L1.12.ROU', ql), liab_sewa=sa('L1.12.LIAB_SEWA', ql))
O['mka'] = sum(O['piut'].values()) - sum(O['ckpn'].values()) + O['bahan'] + O['wip'] + O['fg'] + O['ikv'] + O['prepaid']
O['mkl'] = (O['ub'] + O['ul'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) + sum(O['bpjs'].values())
            + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi'] + O['prov_e'])
O['aset'] = O['kas'] + O['mka'] + O['fa'] + O['adp'] + O['rou'] + O['dt'] + O['aset_e']
O['liab'] = O['mkl'] + O['ki'] + O['rk'] + O['liab_sewa']
O['ek'] = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['ub'], ul=O['ul'], imb=O['imbalan'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], modal=O['modal'], sl=O['sl'], dt=O['dt'], prov=O['provisi'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=O['mka'], mkl=O['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; eg = EG[t]
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik + eg['depl'] + eg['tambah']
    vol_c = {c: sum(rev[(p, c)]['v'] for p in P) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', t, ix(('c', c))) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, ix(('c', c))) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, ix(('c', c))) for c in C)
    olah_ik = sum(IK[t][b]['bjual'] for b in B) + sum(DIST[t].values())
    pk = {c: g('L1.13.PORSI_KENA_PPN', t, ix(('c', c))) for c in C}
    piut = {c: neto_c[c] * (1 + pk[c] * TPPN) * g('L1.14.DSO', t, ix(('c', c))) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, ix(('c', c))) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    ga = {id_: g(id_, t, ix(('d', DEPT))) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    imbal = g('L1.9.IMBALAN_KERJA', t); pesangon = g('L1.9.BAYAR_PESANGON', t) if t in ISI.get(('L1.9.BAYAR_PESANGON', ''), {}) else F(0)
    ukur = g('L1.9.UKUR_ULANG', t) if t in ISI.get(('L1.9.UKUR_ULANG', ''), {}) else F(0)
    jasa = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain_in = g('L1.15.LAIN_LAIN', t) if t in ISI.get(('L1.15.LAIN_LAIN', ''), {}) else F(0)
    prov_beban = g('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny'] + eg['depl']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, ix(('f', KI))) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, ix(('f', RK))) / 12
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t) if t in ISI.get(('L1.15.PDPT_BUNGA', ''), {}) else F(0)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + eg['akresi'] - pdpt_bunga
    lsp = ebit - keu
    kor = g('L1.13.KOREKSI', t) if t in ISI.get(('L1.13.KOREKSI', ''), {}) else F(0)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dt_akhir = g('L1.13.PAJAK_TANGGUHAN_SALDO', t) if ('L1.13.PAJAK_TANGGUHAN_SALDO', '') in ISI else st['dt']
    pt = st['dt'] - dt_akhir
    lb = lsp - pph - pt
    oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * pk[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g_] for g_ in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(EN[t][p]['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex + eg['capex']) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t) if t in ISI.get(('L1.13.PPH25', ''), {}) else F(0)
    pph29 = g('L1.13.BAYAR_PPH29', t) if t in ISI.get(('L1.13.BAYAR_PPH29', ''), {}) else F(0)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + pool_tunai + energi) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - g('L1.12.PROVISI_PAKAI', t)
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(g('L1.14.UM_PELANGGAN', t, ix(('c', c))) for c in C); um_pem = g('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + eg['prov']
    # arus kas (K-103)
    op = lb + peny_tot + pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - eg['capex']
    cair = sum(g('L1.12.CAIR', t, ix(('f', f_))) for f_ in FAS)
    angs = g('L1.12.ANGSURAN', t, ix(('f', KI))) if t in ISI.get(('L1.12.ANGSURAN', ix(('f', KI))), {}) else F(0)
    setor_modal = g('L1.13.SETOR_MODAL', t)
    dividen = g('L1.13.DIVIDEN', t) if t in ISI.get(('L1.13.DIVIDEN', ''), {}) else F(0)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    KAS_MIN = g('L1.12.KAS_MIN', t); PLAFON = g('L1.12.PLAFON', t, ix(('f', RK)))
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + pk[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + pdpt_bunga + lain_in + max(F(0), rv))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + (capex + eg['capex']) * (1 + TPPN * PMASUK) + eg['real'] + LS[t]['bayar'] + jasa
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + g('L1.12.CAIR', t, ix(('f', KI))) - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + dt_akhir + eg['aset']
    liab = mkl + ki + rk + LS[t]['liab']
    ek = st['modal'] + setor_modal + sl + O['oci']
    R[t] = dict(rev=rev, neto_c=neto_c, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk, hpp_ik=hpp_ik, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik, piut=piut,
                ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, pesangon=pesangon, jasa=jasa, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga,
                keu=keu, lsp=lsp, kor=kor, pkp=pkp, pph_ytd=pph_ytd, pph=pph, pt=pt, dt=dt_akhir, lb=lb, oci=oci,
                ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai, energi=energi,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov,
                pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, dividen=dividen,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], aset=aset, liab=liab, ek=ek,
                rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'],
                sdm_kas=sdm_kas, imb0=st['imb'], KAS_MIN=KAS_MIN, PLAFON=PLAFON, setor_modal=setor_modal)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              dt=dt_akhir, prov=prov, modal=st['modal'] + setor_modal,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

