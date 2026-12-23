raise SystemExit('Usang sejak revisi 10: hitung.py dan kunci_md.py diubah langsung, jangan dirakit ulang.')
# Merakit hitung.py: kepala.txt (baru, OPS-38) + bagian D dan lapis umum hitung tangan OPS-41 yang disesuaikan butir per butir.
S = open('/home/claude/skenario_ops41/hitung.py', encoding='utf-8').read().split('\n')
body = '\n'.join(S[310:644])
ganti = [
 ("jam = sum(REV[t][vc]['sendiri'] * JAM_ORANG.get(vc, 0) for vc in VC)", "jam = sum(REV[t][vc]['sendiri'] * Lc('L2.E6.JAM_ORANG_LAYANAN', *vc, t) for vc in VC)"),
 ("premi = sum(REV[t][vc]['sendiri'] * PREMI_AWAK.get(vc, 0) for vc in VC) * IUPAH[t]", "premi = sum(REV[t][vc]['sendiri'] * Lc('L2.E6.PREMI_LAYANAN', *vc, t) for vc in VC) * IUPAH[t] * (1 + SK['UPAH'][t])"),
 ("harian = jam * TARIF_JAM * IUPAH[t]", "harian = jam * TARIF_JAM * IUPAH[t] * (1 + SK['UPAH'][t])"),
 ("dasar = (GP[k] + TJ[k]) * IUPAH[t]", "dasar = (GP[k] + TJ[k]) * IUPAH[t] * (1 + SK['UPAH'][t])"),
 ("jht = HC[k] * dasar * TJHT; jkk = HC[k] * dasar * TJKK; jkm = HC[k] * dasar * TJKM",
  "jht = HC[k] * min(dasar, BATAS['JHT']) * TJHT; jkk = HC[k] * min(dasar, BATAS['JKK']) * TJKK; jkm = HC[k] * min(dasar, BATAS['JKM']) * TJKM"),
 ("SD[t]['TIDAK_LANGSUNG']['tot'], 'staf", "SD[t]['TIDAK_LANGSUNG']['tot'] * BERSAMA_E, 'staf"),
 ("SD[t]['STAF_PABRIK']['tot'],", "SD[t]['STAF_PABRIK']['tot'] * BERSAMA_E,"),
 ("'penyusutan armada': peny_tuj(t, 'PABRIK')", "'penyusutan armada': peny_tuj(t, 'PABRIK') * BERSAMA_E"),
 ("pool[g_] = v_ * I                 # skenario energi kosong", "pool[g_] = v_ * I * (1 + (SK['ENERGI'][t] if g_ == 'utilitas pool' else 0))"),
 ("gerak = {g_: POOL_TARIF[g_][i] * uhs_tot * I for g_ in POOL_TARIF}", "gerak = {g_: POOL_TARIF[g_][i] * uhs_tot * I * (1 + (SK['ENERGI'][t] if g_ == 'utilitas pool' else 0)) for g_ in POOL_TARIF}"),
 ("SENDIRI_V[t][v] / LAYANAN_HARI[v] for v in V}        # K-31", "bagi(SENDIRI_V[t][v], VPH[t][v]) for v in V}        # K-31"),
 ("Lg['tot'] * awak[v] / awak_tot ", "Lg['tot'] * BERSAMA_E * awak[v] / awak_tot "),
 ("listing = sum(LISTING.get(c, 0) for c in C)", "listing = LISTING[t]"),
 ("jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)", "jual_khusus = JUAL_KHUSUS[t]"),
 ("bersama = BIAYA_BERSAMA * PORSI_ENTITAS", "bersama = BERSAMA[t]"),
 ("peny_umum + IMBAL + PP", "peny_umum + IMBAL[t] + PP"),
 ("LS[t]['bunga'] - PDPT_BUNGA\n", "LS[t]['bunga'] - PDPT_BUNGA[t]\n"),
 ("st['kor_ytd'] += KOREKSI\n", "st['kor_ytd'] += KOREKSI[t]\n"),
 ("st['pph'] + pph - PPH25 - pph29", "st['pph'] + pph - PPH25[t] - pph29"),
 ("st['imb'] + IMBAL - PESANGON", "st['imb'] + IMBAL[t] - PESANGON"),
 ("hasil_unit + PDPT_BUNGA + LAIN", "hasil_unit + PDPT_BUNGA[t] + LAIN"),
 ("setor + PPH25 + pph29", "setor + PPH25[t] + pph29"),
]
for a, b in ganti:
    assert body.count(a) == 1, (body.count(a), a)
    body = body.replace(a, b)
body = body.replace("['kredit investasi']", "[KI]").replace("['rekening koran']", "[RK]")
a = "O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']"
assert body.count(a) == 1
body = body.replace(a, a + "\nassert O['saldo_laba'] == S0('L1.13.SALDO_LABA'), 'neraca pembuka tidak seimbang'")
open('/home/claude/skenario_ops38/kunci/hitung.py', 'w', encoding='utf-8').write(open('/home/claude/skenario_ops38/kunci/kepala.txt', encoding='utf-8').read() + body + '\n' + open('/home/claude/skenario_ops38/kunci/ekor.txt', encoding='utf-8').read())
