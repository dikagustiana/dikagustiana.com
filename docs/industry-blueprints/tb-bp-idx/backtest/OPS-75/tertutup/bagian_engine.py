    # ---------------- K-20..K-22: kapasitas, permintaan, terjual, ditagih
    KP, JU, TG, S = {}, {}, {}, {}
    FIS = {JLN: 'LAJUR_KM', TRM: 'KAP_TERMINAL', RNG: 'RUANG_SEWA'}
    for t in T:
        for x in TT:
            fis = v(X + FIS[x], t); ut = fis - (v(E + 'UNIT_TUTUP', t, t=x) if 'lajur tutup tidak mengurangi kapasitas' not in M else 0)
            hj = DAYS[t] - v(E + 'HARI_TUTUP', t, t=x); kap = ut * hj * v(X + 'PUTARAN_HARI', t, t=x); luas = ut * v(E + 'LUAS_UNIT', t, t=x)
            minta = {c: v(X + 'LALIN_DIMINTA', t, t=x, c=c) * (1 + SKV[t]) for c in C}; sm = sum(minta.values()); fk = min(F(1), dv(kap, sm))
            for c in C:
                ju = minta[c] * fk; mt = v(X + 'MIN_TAGIH_KONTRAK', t, t=x, c=c)
                tg = max(ju, mt) if 'minimum tagihan kontrak diabaikan' not in M else ju
                JU[(t, x, c)], TG[(t, x, c)] = ju, tg; ix = f't={x}|c={c}'
                for nm, y in (('PERMINTAAN_BP', minta[c]), ('TERJUAL', ju), ('TAGIH', tg), ('DITOLAK', minta[c] - ju)): put(E + nm, ix, t, y)
            S[(t, x)] = sm * fk; KP[(t, x)] = (kap, luas, ut, fis)
            for nm, y in (('UNIT_TERSEDIA', ut), ('HARI_JUAL', hj), ('KAP_BULAN', kap), ('LUAS_T', luas), ('OKUPANSI', dv(sm * fk, kap)),
                          ('VOL_OUTPUT_T', sm * fk), ('TOLAK_PCT', dv(sm - sm * fk, sm))):
                put(E + nm, f't={x}', t, y)
        for c in C: put(E + 'IF_VOL_JUAL', f'c={c}', t, sum(JU[(t, x, c)] for x in TT))

    # ---------------- K-10..K-16: pendapatan tarif, sewa, bagi hasil omzet
    PK, PN, VL, VQ, PL = {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            for c in C:
                lama, usul = v(X + 'TARIF_LAMA', t, t=x, c=c), raw(X + 'TARIF_USUL', t, t=x, c=c)
                tr = lama if usul in (None, '') or 'tarif usulan diabaikan' in M else F(usul)
                put(X + 'TARIF_BERLAKU', f't={x}|c={c}', t, tr); put(E + 'TARIF_BP', f't={x}|c={c}', t, tr * (1 + SKH[t]))
                kot = TG[(t, x, c)] * tr * (1 + SKH[t]); dis = kot * v(X + 'DISKON_LANGGANAN', t, t=x, c=c)
                kl = (kot - (dis if 'transaksi tak terbayar dihitung sebelum potongan' not in M else 0)) * v(X + 'KEBOCORAN_PCT', t, t=x, c=c)
                PK[(t, x, c)] = (kot, dis, kl); PN[(t, x, c)] = kot - dis - kl
                for nm, y in (('PDPT_KOTOR', kot), ('DISKON', dis), ('KLAIM', kl), ('PDPT_NETO', kot - dis - kl)): put(E + nm, f't={x}|c={c}', t, y)
        for q in QQ:
            for c in C:
                dsr = TG if 'omzet penyewa dari ruang ditagih' in M else JU
                VL[(t, q, c)] = dsr[(t, RNG, c)] * v(X + 'OMZET_PER_RUANG', t)
                PL[(t, q, c)] = VL[(t, q, c)] * (v(X + 'PERSEN_OMZET', t) if c == SEWA else 0) * (1 + SKH[t])
                put(E + 'VOL_LAYANAN', f'q={q}|c={c}', t, VL[(t, q, c)]); put(E + 'PDPT_LAYANAN', f'q={q}|c={c}', t, PL[(t, q, c)])
            VQ[(t, q)] = sum(VL[(t, q, c)] for c in C); put(E + 'VOL_LAYANAN_Q', f'q={q}', t, VQ[(t, q)])
    NETC = {(t, c): sum(PN[(t, x, c)] for x in TT) + sum(PL[(t, q, c)] for q in QQ) for t in T for c in C}

    # ---------------- K-16a: pendapatan konstruksi dan kompensasi per kanal (di luar pendapatan neto kanal)
    PKO, NETL, BYR = {}, {}, {}
    for t in T:
        for o in O:
            PKO[(t, o)] = v(X + 'BIAYA_SERTIFIKAT', t, o=o) * (1 + (v(X + 'MARGIN_KONSTR', t, o=o) if 'pendapatan konstruksi tanpa margin' not in M else 0))
            put(E + 'PDPT_KONSTRUKSI', f'o={o}', t, PKO[(t, o)])
        for c in C:
            kc = sum(PKO[(t, o)] for o in O) * v(X + 'PORSI_KANAL_KONSTRUKSI', t, c=c)
            pc = sum(v(X + 'KLAIM_KOMP', t, o=o) for o in O) * v(X + 'PORSI_KANAL_KOMPENSASI', t, c=c)
            NETL[(t, c)] = NETC[(t, c)] + kc + pc
            BYR[(t, c)] = sum(PN[(t, x, c)] if 'biaya layanan pembayaran atas pendapatan kotor' not in M else PK[(t, x, c)][0] for x in TT) * v(X + 'PERSEN_BIAYA_PENERBIT', t, c=c)
            for nm, y in (('PDPT_KONSTRUKSI_C', kc), ('PDPT_KOMP_C', pc), ('IF_PDPT_NETO', NETL[(t, c)]), ('BIAYA_PEMBAYARAN', BYR[(t, c)])): put(E + nm, f'c={c}', t, y)

    # ---------------- K-18, K-19, K-19a: penerimaan di muka, jaminan, aset kontrak
    DM, SM, SDP, AKK = {}, {}, {}, {}
    for c in C:
        sm, sd = sa(E + 'SALDO_MUKA', c=c), sa(E + 'SALDO_DEPOSIT', c=c)
        for t in T:
            trm = v(X + 'TERIMA_MUKA_KANAL', t, c=c)
            dm = sum(dv(v(X + 'TERIMA_MUKA_KANAL', tb, c=c), v(X + 'MASA_MUKA_KANAL', tb, c=c)) for tb in T if 0 <= mi(t) - mi(tb) < v(X + 'MASA_MUKA_KANAL', tb, c=c))
            sm += trm - dm; sd += v(X + 'JAMINAN_TERIMA', t, c=c) - v(X + 'JAMINAN_KEMBALI', t, c=c)
            dsr = sum(PN[(t, x, c)] for x in TT) if 'aset kontrak termasuk bagi hasil omzet' not in M else NETC[(t, c)]
            ak = dsr * v(X + 'HARI_TAGIH_KOMERSIAL', t, c=c) / DAYS[t]
            DM[(t, c)], SM[(t, c)], SDP[(t, c)], AKK[(t, c)] = dm, sm, sd, ak
            tag = NETC[(t, c)] - (dm if 'dasar tagihan tidak dikurangi penerimaan di muka yang diperhitungkan' not in M else 0)
            for nm, y in (('PDPT_NETO_KANAL', NETC[(t, c)]), ('DIAKUI_MUKA', dm), ('SALDO_MUKA', sm), ('SALDO_DEPOSIT', sd), ('ASET_KONTRAK', ak),
                          ('IF_DASAR_PIUTANG', tag), ('IF_DASAR_PPN', NETC[(t, c)] - dm + trm)):
                put(E + nm, f'c={c}', t, y)

    # ---------------- K-23..K-28: jam orang, jam alat, bahan, energi
    JO, JA, PKT, INV, EN, EQ = {}, {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            JO[(t, x)] = S[(t, x)] * v(X + 'JAM_ORANG_UNIT', t, t=x); JA[(t, x)] = S[(t, x)] * v(X + 'JAM_ALAT_UNIT', t, t=x)
            put(E + 'JAM_ORANG_T', f't={x}', t, JO[(t, x)]); put(E + 'JAM_MESIN_T', f't={x}', t, JA[(t, x)])
            for m in MM: PKT[(t, x, m)] = S[(t, x)] * v(X + 'PAKAI_MATERIAL', t, t=x, m=m)
        put(E + 'HC_BUTUH', '', t, sum(JO[(t, x)] for x in TT) / (v(E + 'JAM_ORANG_HARI', t) * HK[t]))
    PM = {(t, m): sum(PKT[(t, x, m)] for x in TT) for t in T for m in MM}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            tgt = PM[(nxt(i), m)] * v(E + 'DIO_BAHAN', t, m=m) / DAYS[t]
            bu = max(F(0), PM[(t, m)] + tgt - su); hb = v(X + 'HARGA_MATERIAL', t, m=m) * (1 + SKB[t])
            brp = bu * hb; hr = dv(sv + brp, su + bu)
            prp = PM[(t, m)] * hr; su, sv = su + bu - PM[(t, m)], sv + brp - prp
            INV[(t, m)] = dict(brp=brp, hr=hr, prp=prp, saldo=sv)
            for nm, y in (('PAKAI_M', PM[(t, m)]), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('HARGA_BAHAN', hb), ('BELI_RP', brp), ('HARGA_RATA', hr),
                          ('PAKAI_RP', prp), ('STOK_UNIT', su), ('SALDO_BAHAN', sv)):
                put(E + nm, f'm={m}', t, y)
    for t in T:
        for x in TT:
            en = sum(S[(t, x)] * v(X + 'ENERGI_PER_UNIT', t, t=x, j=j) * v(X + 'HARGA_ENERGI_OPS', t, j=j) for j in JJ)
            EN[(t, x)] = en * IINF[t] * (1 + SKE[t]); put(E + 'ENERGI_T', f't={x}', t, EN[(t, x)])
        for q in QQ: EQ[(t, q)] = F(0); put(E + 'ENERGI_Q', f'q={q}', t, F(0))

