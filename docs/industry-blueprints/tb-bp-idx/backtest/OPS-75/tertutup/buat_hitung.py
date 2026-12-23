"""Merakit hitung_tangan.py: lapis umum dari sumber_OPS55_hitung_tangan.py, salinan beku OPS-55 sebelum revisi 11 (registry L1, L2-IF, L2-E5 identik), engine dan konsesi dari berkas bagian."""
import sys
T = '/home/claude/backtest/'
s = open(T + 'OPS-75/tertutup/sumber_OPS55_hitung_tangan.py', encoding='utf-8').read()
eng, pool, memo = (open(p, encoding='utf-8').read() for p in sys.argv[1:4])
def ptg(a, b, isi):
    global s
    i = s.index(a); j = s.index(b); s = s[:i] + isi + s[j:]
ptg('    # ---------------- K-20..K-22', '    # ---------------- I, J. aset tetap', eng)
ptg('    # ---------------- E. pool, faktor', '    # ---------------- laporan lapis umum', pool)
def g(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
i = s.index('import csv, sys'); s = '"""Hitung tangan OPS-75 (E5, konsesi jalan tol, rel, dan bandara) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran mesin\n/tmp/s7/f/OPS-75 (dibuat mandor). Mesin hitung TIDAK dijalankan. Dirakit oleh buat_hitung.py: lapis umum dari OPS-55, engine dan konsesi baru.\nhitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""\n' + s[i:]
s = s.replace('OPS-55', 'OPS-75').replace('OPS55', 'OPS75')
s = s.replace('lapis umum dari OPS-75,', 'lapis umum dari OPS-55,')
g("TT, C, QQ, MM, JJ, G = (ANG[(x, 'E5')] for x in 'tcqmjg')", "TT, C, QQ, MM, JJ, G, O = (ANG[(x, 'E5')] for x in 'tcqmjgo')")
g("PGJ, VEN = TT; QFB, QMC, QWB = QQ; FNB, MRC, KIM = MM", "JLN, TRM, RNG = TT; SEWA = 'penyewa komersial'; TOL, REL, BDR = O")
g("    PB = v(E + 'PORSI_BERSAMA')\n", "    PB = v(E + 'PORSI_BERSAMA'); TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN')\n")
g("+ (sa(E + 'SALDO_PUNGUT', c=c) if 'utang pungutan tidak masuk liabilitas modal kerja' not in M else 0) for c in C))\n",
  "for c in C)\n            + KS0['UTANG_KONTRAKTOR'] + KS0['SALDO_UTANG_BAGI'] + KS0['SALDO_LIAB_KONS'] + KS0['SALDO_PROVISI'])\n    mka0 += KS0['SALDO_PIUT_KONS'] + KS0['SALDO_PIUT_KOMP']\n")
g("        pend = sum(NETC[(t, c)] for c in C)\n        hpp = R[(E + 'IF_HPP', '')][t]\n",
  "        pend = sum(NETL[(t, c)] for c in C)\n        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}; KZ = konsesi(t, sum(bpinj.values()))\n        hpp = OP[t] + KZ['hpp']; put(E + 'IF_HPP', '', t, hpp)\n")
g("        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}\n        keu", "        keu")
g("komisi = sum(NETC[", "komisi = sum(NETL[")
g("t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c))", "t, NETL[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c))")
g("potong = sum(DPT[(t, c)] for c in C) if 'tiket hangus tidak masuk pendapatan lain' not in M else F(0)", "potong = KZ['pl']")
g("        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_)\n", "        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_) + KZ['amort']\n")
g("- v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu", "+ KZ['keu'] - KZ['bkap'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu")
g("ovt = CO[t]['tunai'] +", "ovt = CO[t]['tunai'] + (KZ['bayar'] if 'biaya layanan pembayaran tidak masuk biaya operasi tunai' not in M else 0) +")
g("ppnm = (beli + dlain + capex) *", "ppnm = (beli + dlain + capex + KZ['ppn']) *")
g("aol = sum(AKK[(t, c)] for c in C);", "aol = sum(AKK[(t, c)] for c in C) + KZ['aset'];")
g(" + (SPG[(t, c)] if 'utang pungutan tidak masuk liabilitas modal kerja' not in M else 0) for c in C)", " for c in C) + KZ['liab']")
g("['hasil'] for a in A) - capex", "['hasil'] for a in A) - capex - KZ['tambah']")
g("aset = kas + mka + fah +", "aset = kas + mka + fah + KZ['hak'] +")
g("('IF_BEBAN_JUAL_ENGINE', bje)):", "('IF_BEBAN_JUAL_ENGINE', bje), ('IF_ASET_TETAP_LAIN', KZ['hak']), ('IF_CAPEX_LAIN', KZ['tambah']), ('IF_PENY_LAIN', KZ['amort']),\n                       ('IF_BEBAN_KEUANGAN', KZ['keu']), ('IF_BUNGA_DIKAPITALISASI', KZ['bkap']), ('IF_DASAR_PPN_MASUKAN', KZ['ppn'])):")
g("\n    return R\n", "\n" + memo + "    return R\n")
g("+ v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']", "+ v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']")
g("        'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)],\n", "        'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)],\n        'K17_PDPT_KONSTRUKSI': [(E + 'PDPT_KONSTRUKSI', -1)], 'K17_BEBAN_AMORT_HAK': [(E + 'AMORT_HAK', 1)], 'K17_PDPT_BUNGA_EFEKTIF': [(E + 'BUNGA_EFEKTIF', -1)],\n        'K17_BEBAN_BAGI_HASIL': [(E + 'BAGI_HASIL', 1)], 'K17_BEBAN_AKRESI_LIAB': [(E + 'AKRESI_LIAB', 1)], 'K17_BEBAN_PEML_PERIODIK': [(E + 'TAMBAH_PROVISI', 1)],\n        'K17_BEBAN_AKRESI_PROVISI': [(E + 'AKRESI_PROVISI', 1)], 'K17_PDPT_KOMPENSASI': [(E + 'PDPT_KOMP_C', -1)], 'K17_BEBAN_DENDA': [(E + 'BEBAN_DENDA', 1)],\n        'K17_BEBAN_LAYANAN_BAYAR': [(E + 'BIAYA_PEMBAYARAN', 1)], 'HPP': [(E + 'BIAYA_BAHAN_T', 1)], 'KAPITALISASI_BUNGA': [(E + 'BUNGA_KAPITAL', -1)],\n")
g("'JUAL_KHUSUS': (E + 'BEBAN_JUAL_LAIN', 1)}", "'JUAL_KHUSUS': (E + 'BEBAN_JUAL_LAIN', 1), 'K17_BEBAN_KONSTRUKSI': (X + 'BIAYA_SERTIFIKAT', 1)}")
g(" 'K5_UTANG_PUNGUT': (E + 'SALDO_PUNGUT', -1),", "\n               'K17_HAK_KONSESI': (E + 'SALDO_HAK', 1), 'K17_PIUT_KONSESI': (E + 'SALDO_PIUT_KONS', 1), 'K17_UTANG_PEMBERI': (E + 'SALDO_UTANG_BAGI', -1), 'K17_LIAB_KONSESI': (E + 'SALDO_LIAB_KONS', -1),\n               'K17_PROVISI_PEML': (E + 'SALDO_PROVISI', -1), 'K17_PIUT_KOMPENSASI': (E + 'SALDO_PIUT_KOMP', 1), 'K17_UTANG_KONTRAKTOR': (E + 'UTANG_KONTRAKTOR', -1),")
g("        out[('LAIN_LAIN', t)] -= cum(E + 'PDPT_DEPOSIT', t)\n", "")
open(T + 'OPS-75/tertutup/hitung_tangan.py', 'w', encoding='utf-8').write(s)
