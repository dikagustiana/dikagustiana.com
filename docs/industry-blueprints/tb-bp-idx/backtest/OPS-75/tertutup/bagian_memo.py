    # ---------------- pos memo lapis khusus (bagian O)
    J = lambda i, t: sum(d[t] for (i2, ix), d in R.items() if i2 == i)
    for t in T:
        lt = S[(t, JLN)] + S[(t, TRM)]; nt = {x: sum(PN[(t, x, c)] for c in C) for x in TT}; ly = sum(PL[(t, q, c)] for q in QQ for c in C)
        nk = sum(NETC[(t, c)] for c in C); be, km = J(E + 'BUNGA_EFEKTIF', t), J(E + 'PDPT_KOMP_C', t); by = sum(v(X + 'BIAYA_SERTIFIKAT', t, o=o) for o in O)
        op_ = J(E + 'UPAH_T', t) + J(E + 'ENERGI_T', t) + CO[t]['tunai']; pb, pa = R[(E + 'POOL_PEML_BANG', '')][t], R[(E + 'POOL_PEML_ALAT', '')][t]; am = J(E + 'AMORT_HAK', t)
        bt = {x: sum(PKT[(t, x, m)] * INV[(t, m)]['hr'] for m in MM) for x in TT}; yu = dv(nk + km + be, lt); bu_ = dv(R[(E + 'IF_HPP', '')][t] - by, lt)
        adp = sum(R[(E + 'SALDO_HAK', f'o={o}')][t] for o in O if raw(X + 'SISA_LALIN_PROYEKSI', t, o=o) in (None, '')); bg = J(E + 'BAGI_HASIL', t)
        for c in C: put(X + 'KOMPOSISI_GOLONGAN', f'c={c}', t, dv(JU[(t, JLN, c)] + JU[(t, TRM, c)], lt))
        for nm, y in (('LALIN_TOTAL', lt), ('UTILISASI_KAP', dv(lt, KP[(t, JLN)][0] + KP[(t, TRM)][0])), ('OKUPANSI_KOMERSIAL', dv(S[(t, RNG)], KP[(t, RNG)][0])),
                      ('TARIF_RATA_TERTIMBANG', dv(nt[JLN] + nt[TRM], lt)), ('KOMERSIAL_PER_UNIT', dv(nt[RNG] + ly, lt)), ('KOMPENSASI_PER_UNIT', dv(km, lt)), ('BUNGA_PER_UNIT', dv(be, lt)),
                      ('YIELD_UNIT', yu), ('BIAYA_UNIT', bu_), ('LABA_KOTOR_UNIT', yu - bu_), ('AMORT_PER_UNIT', dv(am, lt)), ('PEML_RUTIN_LAJUR', dv(bt[JLN] + pb + pa, KP[(t, JLN)][2])),
                      ('PROVISI_TAHUN', J(E + 'TAMBAH_PROVISI', t) * 12), ('PERSEN_BAGI_EFEKTIF', dv(bg, nk)), ('MEMO_KONSTRUKSI', J(E + 'PDPT_KONSTRUKSI', t) - by), ('OPERASI_PER_UNIT', dv(op_, lt)),
                      ('MEMO_AKRESI', J(E + 'AKRESI_LIAB', t) + J(E + 'AKRESI_PROVISI', t)), ('BIAYA_PER_UKURAN', dv(by, KP[(t, JLN)][3] + KP[(t, TRM)][3])), ('F_ADP', adp), ('F_PDPT_KONSTRUKSI', J(E + 'PDPT_KONSTRUKSI', t)),
                      ('F_BEBAN_KONSTRUKSI', by), ('F_HAK', J(E + 'SALDO_HAK', t) - adp), ('F_ASET_KEUANGAN', J(E + 'SALDO_PIUT_KONS', t)), ('F_AMORT', am), ('F_TOL', nt[JLN]), ('F_AERO', nt[TRM]),
                      ('F_KOMERSIAL', nt[RNG] + ly), ('F_KOMPENSASI', km), ('F_PIUT_KOMP', J(E + 'SALDO_PIUT_KOMP', t)), ('F_PIUT_PENERBIT', R[('L1.14.PIUTANG', 'c=pengguna uang elektronik')][t]),
                      ('F_CKPN', R[('L1.14.CKPN_BEBAN', '')][t]), ('F_PEML_RUTIN', sum(bt.values()) + pa + pb), ('F_PEML_PERIODIK', J(E + 'TAMBAH_PROVISI', t)), ('F_DENDA', J(E + 'BEBAN_DENDA', t)),
                      ('F_BAGI_HASIL', bg), ('F_LIAB_KONSESI', J(E + 'SALDO_UTANG_BAGI', t) + J(E + 'SALDO_LIAB_KONS', t)), ('F_MUKA', J(E + 'SALDO_MUKA', t)), ('F_OPERASI', op_), ('F_BUNGA_EFEKTIF', be),
                      ('F_BIAYA_BAYAR', J(E + 'BIAYA_PEMBAYARAN', t)), ('F_PROVISI', J(E + 'SALDO_PROVISI', t)), ('F_AKRESI_PROVISI', J(E + 'AKRESI_PROVISI', t)), ('F_AKRESI_LIAB', J(E + 'AKRESI_LIAB', t))):
            put(X + nm, '', t, y)

