s=open('kunci_md.py',encoding='utf-8').read()
def g(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
g("tanpa melihat rumus registry atau hasil mesin. Pembulatan","tanpa melihat rumus registry atau hasil mesin. Angka di sini sudah mengikuti **revisi 10** kebijakan: unit kelolaan yang dilepas tidak disusutkan lagi sejak bulan lepas (K-28a, K-28b), dan uang jalan serta tol dibayar tunai lewat kasbon sehingga tidak masuk akrual, utang lain-lain, dan dasar PPN masukan (K-24, K-66, K-81, K-92). Pembulatan")
g("    tb(['Kelas', 'Penyusutan saldo pembuka = min(cicilan; sisa pembuka; nilai buku awal − dilepas)', 'Penyusutan pembelian baru = min(Σ cicilan; batas)',",
"""    tb(['Kelas', 'Porsi unit dilepas = dilepas ÷ unit awal', 'Dasar saldo pembuka = dasar lalu × (1 − porsi)', 'Sisa saldo pembuka = sisa lalu × (1 − porsi)', 'Harga perolehan pembelian: awal', 'Ikut dilepas = porsi × awal', 'Harga perolehan pembelian: akhir'],
       [[v, (f"{q(e['lepas_u'])} ÷ {q(e['uk0'])} = {q(e['porsi'], 9)}" if e['uk0'] else '0 (unit awal nol)'),
         f"{n2(e['dasar0'])} × (1 − {q(e['porsi'], 9)}) = {n2(e['dasar'])}", f"{n2(e['usisa0'])} × (1 − {q(e['porsi'], 9)}) = {n2(e['batas_a'])}",
         n2(e['bruto0']), n2(e['bruto_lepas']), f"{n2(e['bruto0'])} + {n0(e['beli_rp'])} − {n2(e['bruto_lepas'])} = {n2(e['bruto'])}"] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas)', 'Penyusutan pembelian baru = min(Σ cicilan − cicilan yang ikut dilepas; batas), paling sedikit nol',""")
g("for tb_, _ in e['cic_u'])} = {n2(e['cicil_baru'])}","for tb_, _ in e['cic_u'])}{''.join(f' − {n2(x_ * UMUR_EKONOMIS[v])} ÷ {UMUR_EKONOMIS[v]}' for _, x_ in e['cic_turun'])} = {n2(e['cicil_baru'])}")
g(" + uang jalan {n2(x['uj'])} + rute {n2(x['rute'])} + penanganan {n2(x['tangani'])} + pihak ketiga {n2(x['vendor'])} + kerusakan {n0(x['rusak'])} = {n2(x['ovh_tunai'])}.",
  " + rute {n2(x['rute'])} + penanganan {n2(x['tangani'])} + pihak ketiga {n2(x['vendor'])} + kerusakan {n0(x['rusak'])} = {n2(x['ovh_tunai'])}. Uang jalan dan tol {n2(x['uj'])} tidak termasuk (tunai lewat kasbon, K-24).")
g("rugi {n0(-EA[T[1]][MP]['laba'])}. Bus","rugi {n0(-EA[T[1]][MP]['laba'])}. Kelas itu membeli 12 unit di Januari, sehingga di Februari cicilan saldo pembuka turun dari {n0(EA[T[0]][MP]['p_buka'])} ke {n0(EA[T[1]][MP]['p_buka'])} dan cicilan pembelian dari {n0(EA[T[0]][MP]['p_baru'])} ke {n0(EA[T[1]][MP]['p_baru'])}. Bus")
open('kunci_md.py','w',encoding='utf-8').write(s)
