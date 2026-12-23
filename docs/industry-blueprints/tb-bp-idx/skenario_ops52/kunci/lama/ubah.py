D='/home/claude/skenario_ops52/kunci/'
def ub(f, pas):
    s=open(D+f,encoding='utf-8').read()
    for a,b in pas:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(s)
ub('hitung.py',[
("    DV[t]['amort'] = sum(DV[u]['kap'] / masa for u in T[:i + 1] if mi(t) < mi(u) + masa)\n",
"""    # saldo pembuka hanya dicicil bila sisa masanya diisi (kosong di masukan ini)
    sm = V('L2.E8.SISA_MASA_PENGEMBANGAN', T[0]); awal = O('L2.E8.SALDO_PENGEMBANGAN')
    DV[t]['amort0'] = min(awal / sm, max(ZERO, awal - i * awal / sm)) if sm else ZERO
    DV[t]['amort'] = sum(DV[u]['kap'] / masa for u in T[:i + 1] if mi(t) < mi(u) + masa) + DV[t]['amort0']
"""),
("    d['ug'] = (SD[t]['LANGSUNG']['gaji'] + SD[t]['LANGSUNG']['har']) * V('L2.E8.HARI_UTANG_GAJI', t) / DAYS[t]    # K-34\n",""),
(" + tot('L2.E8.UTANG_GAJI'),",","),
("\n         uge=tot('L2.E8.UTANG_GAJI'), mka=","\n         mka="),
("    x['ppn_k'] = sum(kt[c]['tagihan'] * pkp[c] for c in C) * tp\n",
 "    x['ppn_um'] = sum(kt[c]['um'] * pkp[c] for c in C) * tp                    # K-80 revisi 10: terutang saat diterima\n    x['ppn_k'] = sum(kt[c]['tagihan'] * pkp[c] for c in C) * tp + x['ppn_um']\n"),
("; x['uge'] = co['ug']\n","\n"),
("                + x['lk'] + x['uge'])","                + x['lk'])"),
(" - (x['uge'] - s['uge'])\n","\n"),
("(1 + pkp[c] * tp) + kt[c]['um'] for c in C)","(1 + pkp[c] * tp) for c in C) + sum(kt[c]['um'] for c in C) + x['ppn_um']"),
("        Z('mutasi liab sewa',","        Z('mutasi saldo PPN', q0['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn'])\n        Z('mutasi utang PPh', q0['pph'] + x['pph_b'] - x['p25'] - x['p29'] - x['pph'])\n        Z('PPN keluaran = 11% x (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak)', x['ppn_k'] - F(11, 100) * (x['pend'] - x['ak'] + q0['ak'] + x['lk'] - q0['lk']))\n        Z('mutasi liab sewa',"),
("lsp_y=ZERO, kor_y=ZERO","ak=tot('L2.E8.ASET_BELUM_TAGIH'), lk=tot('L2.E8.PDPT_MUKA'), lsp_y=ZERO, kor_y=ZERO"),
])
ub('tulis.py',[
("NOL_L = [","NOL_L = ['ELIMINASI', 'MAP', "),
(", 'K8_UTANG_GAJI': -x['uge'],",","),
("'K8_LAIN': x['rek'],","'K8_LAIN': x['rek'], 'K8_HPP': INV[t]['nil'], 'KAPITALISASI_BIAYA': -DV[t]['kap'],"),
("IDLE dan K8_BENCH ganda; seragam dipakai tanpa akun; kapitalisasi masih di akun SDM","hanya IDLE dan K8_BENCH yang ganda (O.2)"),
("    lbk, nilk, kapk = acc('_lb', x['lb']), acc('_nil', INV[t]['nil']), acc('_kap', DV[t]['kap'])\n","    lbk = acc('_lb', x['lb'])\n"),
("    assert sum(v for k_, v in lr.items() if k_ not in ('IDLE', 'K8_BENCH')) + nilk - kapk == -lbk, t","    assert sum(lr.values()) - lr['IDLE'] - lr['K8_BENCH'] == -lbk, t"),
(", ('L2.E8.UTANG_GAJI', co['ug'])","\n                   , ('L3.OPS52.UTANG_GAJI_BPJS', SD[t]['LANGSUNG']['ug'] + SD[t]['LANGSUNG']['ub'])"),
("    for c in C:\n        kr('L3.OPS52.IDX_TARIF'","    for c in C:\n        kr('L3.OPS52.SELISIH_HARI_KAS', t, R[t]['dso'][c] - V('L1.9.HARI_BAYAR_GAJI', t), c=c)\n        kr('L3.OPS52.IDX_TARIF'"),
("assert tulis_ak <= ak;","assert tulis_ak == ak;"),
("       'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.13.SALDO_LABA': 'SALDO_LABA', 'L2.E8.UTANG_GAJI': 'K8_UTANG_GAJI', 'L1.13.SALDO_PPN': 'UTANG_PPN'}\nfor i_, a_ in pet.items(): assert abs(TB0[a_]) == tot(i_), i_\n",
"""       'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.13.SALDO_LABA': 'SALDO_LABA', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.14.CKPN_SALDO': 'CKPN',
       'L2.E8.PDPT_MUKA': 'K8_LIAB_MUKA', 'L2.E8.UM_DINAS': 'K8_UM_DINAS', 'L2.E8.SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN', 'L1.11.HARGA': 'ASET_TETAP',
       'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL',
       'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PEMASOK': 'UM_BELI',
       'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
       'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI'}
for i_, a_ in pet.items(): assert abs(TB0.get(a_, ZERO)) == abs(tot(i_)), i_
assert {i_ for i_, _ in SA} == set(pet) | {'L2.E8.STOK_UNIT'} and set(TB0) <= set(pet.values())
"""),
])
ub('kunci_md.py',[
("""    par(f"Utang gaji tenaga jasa di engine (K-34) = ({n2(Lg['gaji'])} + {n2(Lg['har'])}) × 3 ÷ {D} = {n2(co['ug'])}, di samping utang gaji lapis umum {n2(x['ug'])}.")""",
"""    par(f"Utang gaji semua kelompok = {n2(x['ug'])} (satu-satunya utang gaji, K-56). Utang gaji + utang BPJS LANGSUNG = {n2(Lg['ug'])} + {n2(Lg['ub'])} = {n2(Lg['ug'] + Lg['ub'])}.")"""),
("""- PPN keluaran = {n2(sum(KT[t][c]['tagihan'] for c in C))} × 11% =""","""- PPN keluaran (K-80) = (dasar tagihan {n2(sum(KT[t][c]['tagihan'] for c in C))} + uang muka kontrak diterima {n0(sum(KT[t][c]['um'] for c in C))}) × 11% ="""),
(" + gaji tenaga jasa {n2(x['uge'])} ="," ="),
("dan `masukan/` apa adanya,","revisi 10 dan `masukan/` apa adanya,"),
])
