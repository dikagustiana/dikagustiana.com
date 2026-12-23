    # ---------------- E. pool, faktor serap, alokasi, upah langsung, beban pokok operasi (K-29..K-34)
    CO, OP = {}, {}
    for t in T:
        I = IINF[t]
        sja, svo, sjo = (sum(z) for z in ([JA[(t, x)] for x in TT], [S[(t, x)] for x in TT], [JO[(t, x)] for x in TT]))
        bas = {'JO': {x: JO[(t, x)] for x in TT}, 'JA': {x: JA[(t, x)] for x in TT}, 'VO': {x: S[(t, x)] for x in TT}, 'LU': {x: KP[(t, x)][1] for x in TT}}
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB, SD[t]['STAF_PABRIK']['tot'] * PB, peny_tuj(t, 'PABRIK') * PB, v(X + 'LISTRIK_FASILITAS', t) * I * (1 + SKE[t]),
               v(X + 'AIR_FASILITAS', t) * I, v(X + 'PEML_ALAT_RUTIN', t) * I, v(X + 'PEML_JALAN_REL', t) * I, v(X + 'KEAMANAN_KEBERSIHAN', t) * I,
               v(X + 'KESELAMATAN_LAYANAN', t) * I, v(X + 'ASURANSI_ASET', t) * I]
        lg = v(E + 'POOL_LISTRIK_TARIF', t) * sja * I * (1 + SKE[t]); ag = v(E + 'POOL_AIR_TARIF', t) * svo * I; pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * sja * I
        ovg = {x: dv((lg + pg) * JA[(t, x)], sja) + dv(ag * S[(t, x)], svo) for x in TT}
        var = [nil[i] * v(E + 'POOL_VAR_PCT', t, g=G[i]) for i in range(10)]; tet = [nil[i] - var[i] for i in range(10)]
        ok = dv(svo, sum(KP[(t, x)][0] for x in TT))
        fs = min(F(1), ok / (v(X + 'UTIL_NORMAL', t) if 'faktor serap tanpa utilisasi normal' not in M else 1))
        ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser)
        ovh = dict(ovg) if 'bagian mengikuti kegiatan tidak masuk overhead per tipe' not in M else {x: F(0) for x in TT}
        for i in range(10):
            b = bas[BASIS_POOL[i]]; sb = sum(b.values())
            for x in TT: ovh[x] += dv((var[i] + ser[i]) * b[x], sb); put(E + 'ALOKASI', f'g={G[i]}|t={x}', t, dv((var[i] + ser[i]) * b[x], sb))
            for nm, y in (('POOL_NILAI', nil[i]), ('POOL_VAR', var[i]), ('POOL_TETAP', tet[i]), ('TETAP_DISERAP', ser[i])): put(E + nm, f'g={G[i]}', t, y)
        hpt, ut_ = {}, {}
        for x in TT:
            ut_[x] = SD[t]['LANGSUNG']['tot'] * PB * (JO[(t, x)] / sjo if 'upah langsung dibagi menurut jam alat' not in M else JA[(t, x)] / sja)
            for m in MM: put(E + 'BIAYA_BAHAN_T', f't={x}|m={m}', t, PKT[(t, x, m)] * INV[(t, m)]['hr'])
            hpt[x] = sum(PKT[(t, x, m)] * INV[(t, m)]['hr'] for m in MM) + ut_[x] + EN[(t, x)] + ovh[x]
            net = sum(PN[(t, x, c)] for c in C); tn = dv(net, S[(t, x)])
            for nm, y in (('UPAH_T', ut_[x]), ('OVH_GERAK', ovg[x]), ('OVH_T', ovh[x]), ('HPP_T', hpt[x]), ('TARIF_NETO', tn), ('REVPAR', dv(net, KP[(t, x)][0])),
                          ('BIAYA_TERJUAL', dv(hpt[x], S[(t, x)])), ('BIAYA_TERSEDIA', dv(hpt[x], KP[(t, x)][0])), ('MARGIN_T', tn - dv(hpt[x], S[(t, x)]))):
                put(E + nm, f't={x}', t, y)
        for q in QQ: put(E + 'HPP_Q', f'q={q}', t, F(0))
        tunai = sum(nil[3:]) + lg + ag + pg; CO[t] = dict(tunai=tunai); OP[t] = sum(hpt.values()) + idle
        for nm, y in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_LISTRIK_POKOK', nil[3]), ('POOL_AIR_POKOK', nil[4]),
                      ('POOL_PEML_ALAT_POKOK', nil[5]), ('POOL_PEML_BANG', nil[6]), ('POOL_KEBERSIHAN', nil[7]), ('POOL_MUTU', nil[8]), ('POOL_ASURANSI', nil[9]),
                      ('POOL_LISTRIK_GERAK', lg), ('POOL_AIR_GERAK', ag), ('POOL_PEML_ALAT_GERAK', pg), ('POOL_LISTRIK', nil[3] + lg), ('POOL_AIR', nil[4] + ag),
                      ('POOL_PEML_ALAT', nil[5] + pg), ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', lg + ag + pg), ('OKUPANSI_TOTAL', ok), ('FAKTOR_SERAP', fs),
                      ('IDLE', idle), ('VARIANS', F(0))):
            put(E + nm, '', t, y)

    # ---------------- K-35a..K-35h: perjanjian konsesi, satu bulan (dipanggil dari putaran lapis umum karena batas bunga pinjaman)
    KS = {n: {o: sa(E + n, o=o) for o in O} for n in ('SALDO_HAK', 'SALDO_PIUT_KONS', 'SALDO_UTANG_BAGI', 'SALDO_LIAB_KONS', 'SALDO_PROVISI', 'SALDO_PIUT_KOMP', 'UTANG_KONTRAKTOR')}
    KS0 = {n: sum(d.values()) for n, d in KS.items()}

    def konsesi(t, bunga_pinjaman):
        z = {n: F(0) for n in ('biaya', 'amort', 'bagi', 'tprov', 'bef', 'denda', 'akl', 'akp', 'tambah', 'bkap', 'ukon', 'pprov')}
        lalin = sum(S[(t, x)] for x in TT) if 'lalu lintas konsesi tanpa ruang komersial' not in M else S[(t, JLN)] + S[(t, TRM)]
        for o in O:
            f = lambda n: v(X + n, t, o=o)
            by = f('BIAYA_SERTIFIKAT'); pj = f('PORSI_JAMINAN'); hak0 = KS['SALDO_HAK'][o]; piu0 = KS['SALDO_PIUT_KONS'][o]
            tagihan = by * (1 + (TPPN * PMS if 'utang kontraktor tanpa PPN' not in M else 0)); ukon = tagihan * v(X + 'HARI_UTANG_KONTRAKTOR', t) / DAYS[t]
            batas = (KS['UTANG_KONTRAKTOR'][o] if 'batas utang kontraktor tanpa saldo bulan lalu' not in M else 0) + tagihan
            if 'utang kontraktor tanpa batas tagihan' not in M: ukon = min(batas, ukon)
            bk = min(hak0 * f('TARIF_BUNGA_KAPITAL') / (12 if 'bunga dikapitalisasi setahun penuh dalam sebulan' not in M else 1), bunga_pinjaman)
            th = PKO[(t, o)] * (1 - (pj if 'bagian dijamin ikut menjadi hak konsesi' not in M else 0)) + bk + f('KEWAJIBAN_TETAP')
            ll_ = lalin * f('PORSI_LALIN_KONSESI'); sl_ = raw(X + 'SISA_LALIN_PROYEKSI', t, o=o)
            am = F(0) if sl_ in (None, '') else (hak0 + (th if 'amortisasi tanpa penambahan hak bulan itu' not in M else 0)) * min(F(1), ll_ / F(sl_))
            hak = hak0 + th - am
            tp = PKO[(t, o)] * pj; be = (piu0 + (tp if 'bunga efektif atas saldo sesudah penambahan' in M else 0)) * f('SUKU_EFEKTIF') / 12
            piu = piu0 + tp + be - f('PEMBAYARAN_KETERSEDIAAN')
            bh = sum((NETC if 'bagi hasil termasuk pendapatan konstruksi dan kompensasi' not in M else NETL)[(t, c)] for c in C) * f('PORSI_LALIN_KONSESI') * f('PERSEN_BAGI_HASIL')
            ub0 = KS['SALDO_UTANG_BAGI'][o]; sb = ub0 if 'bagi hasil disetor bulan itu juga' not in M else bh; ubg = ub0 + bh - sb
            li0 = KS['SALDO_LIAB_KONS'][o]; al = (li0 + (f('KEWAJIBAN_TETAP') if 'akresi termasuk kewajiban baru' in M else 0)) * f('TARIF_AKRESI') / 12
            li = li0 + f('KEWAJIBAN_TETAP') + al - f('BAYAR_TETAP')
            sik = f('SIKLUS_PEML'); tpv = dv(f('ESTIMASI_BESAR'), sik); pr0 = KS['SALDO_PROVISI'][o]; ap = pr0 * f('DISKONTO_PEML') / 12
            pr = pr0 + tpv + ap - f('PEKERJAAN_BESAR'); kp = KS['SALDO_PIUT_KOMP'][o] + f('KLAIM_KOMP') - f('TERIMA_KOMP'); dd_ = f('HARI_LANGGAR') * f('DENDA_PER_HARI')
            for n, y in (('UTANG_KONTRAKTOR', ukon), ('BUNGA_KAPITAL', bk), ('TAMBAH_HAK', th), ('LALIN_PERIODE', ll_), ('AMORT_HAK', am), ('SALDO_HAK', hak), ('TAMBAH_PIUT', tp),
                         ('BUNGA_EFEKTIF', be), ('SALDO_PIUT_KONS', piu), ('BAGI_HASIL', bh), ('SETOR_BAGI', sb), ('SALDO_UTANG_BAGI', ubg), ('AKRESI_LIAB', al), ('SALDO_LIAB_KONS', li),
                         ('TAMBAH_PROVISI', tpv), ('AKRESI_PROVISI', ap), ('SALDO_PROVISI', pr), ('SALDO_PIUT_KOMP', kp), ('BEBAN_DENDA', dd_)):
                put(E + n, f'o={o}', t, y)
                if n in KS: KS[n][o] = y
            for n, y in (('biaya', by), ('amort', am), ('bagi', bh), ('tprov', tpv), ('bef', be), ('denda', dd_), ('akl', al), ('akp', ap), ('tambah', th), ('bkap', bk),
                         ('ukon', ukon), ('pprov', f('PEKERJAAN_BESAR'))): z[n] += y
        z['bayar'] = sum(BYR[(t, c)] for c in C)
        z['hpp'] = z['biaya'] + z['amort'] + z['bagi'] + z['tprov'] + z['bayar']
        z['hak'] = sum(KS['SALDO_HAK'].values()); z['aset'] = sum(KS['SALDO_PIUT_KONS'].values()) + sum(KS['SALDO_PIUT_KOMP'].values())
        z['liab'] = z['ukon'] + sum(sum(KS[n].values()) for n in ('SALDO_UTANG_BAGI', 'SALDO_LIAB_KONS', 'SALDO_PROVISI'))
        z['pl'] = z['bef'] - (z['denda'] if 'denda pelayanan tidak mengurangi laba lain' not in M else 0)
        z['keu'] = z['akl'] + (z['akp'] if 'akresi provisi tidak masuk beban keuangan' not in M else 0)
        z['ppn'] = z['biaya'] + (z['pprov'] if 'PPN masukan tanpa pekerjaan pemeliharaan besar' not in M else 0)
        return z

