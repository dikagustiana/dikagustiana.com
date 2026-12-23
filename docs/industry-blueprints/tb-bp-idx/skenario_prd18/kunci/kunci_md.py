# KUNCI.md PRD-18: cerita, masukan dalam bahasa biasa, langkah hitung per pos per bulan (dibangkitkan dari hitung.py).
exec(open('/home/claude/skenario_prd18/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def f(x, d=2):
    x = F(x); s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return f"{float(F(x))*100:.4g}%"
def fl(x): return f"{float(F(x)):.6g}".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
t0 = T[0]

w('# KUNCI PRD-18: skenario rekaan pabrik cat dan kimia formulasi')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-18 dan `masukan/*.csv` apa adanya (masukan dibuat penyusun workbook dan tidak diubah). '
  'Tidak ada rumus registry, paket, skrip mesin, atau keluaran mesin yang dibaca. Hitungan pendamping: `/home/claude/skenario_prd18/kunci/hitung.py`. '
  'Presisi pecahan penuh (K-01); hanya angka di `kunci.csv` (rupiah) dan `kunci_rinci.csv` (6 desimal) yang dibulatkan. '
  'Angka di dokumen ini 2 desimal, pemisah ribuan titik, desimal koma.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik cat dan kimia formulasi rekaan dengan satu jalur produksi lima stasiun berurutan: penimbangan dan premix, dispersi dan penggilingan, '
  'let-down dan tinting, blending kimia, uji dan pengisian. Empat produk (liter): cat dekoratif air, cat dekoratif solvent, cat industri dan coating '
  '(ketiganya melewati semua stasiun kecuali blending kimia), dan kimia formulasi (melewati penimbangan, blending, dan uji-pengisian saja). '
  'Lima kanal: distributor dan toko cat, kontraktor dan proyek, pabrik pengguna, ritel modern, daring. '
  'Penjualan naik tajam Februari dan Maret (musim proyek), sehingga dispersi dan penggilingan melampaui jam shift dasar dan membuka satu shift cadangan '
  'pada Februari dan Maret. Mesin giling baru dibeli Februari–Maret dan siap pakai Maret; kendaraan distribusi lama dijual Februari dengan laba. '
  'Gudang barang jadi disewa mulai Januari (PSAK 116). THR dibayar Maret; dividen Maret. Kas Januari tertekan pembelian bahan untuk musim ramai, '
  'sehingga rekening koran ditarik Januari, dilunasi Februari, dan ditarik lagi Maret. Semua bulan BP, tanpa skenario dan tanpa valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f(num("L1.1.HARI_LIBUR", t),0)} | {f(HK[t],0)} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} |')
w()
w('Inflasi 0,4% tiap bulan; kenaikan upah 6% diisi Januari dan berlaku penuh mulai Januari.')
w()
w('### Penjualan (K-10..K-16)')
w('| Produk | Kanal | Volume Jan / Feb / Mar (liter) | Harga | Potongan kanal | Klaim | Retur |')
w('|---|---|---|---|---|---|---|')
for p in P:
    for c in C:
        if any(VOL[t][(p, c)] for t in T):
            w(f'| {p} | {c} | {" / ".join(f(VOL[t][(p,c)],0) for t in T)} | {f(REV[t0][(p,c)]["h"],0)} | {pc(num("L3.PRD18.DISKON_KANAL", c=c))} | '
              f'{pc(num("L2.E2.KLAIM_PCT", p=p, c=c))} | {pc(num("L3.PRD18.RETUR_KANAL", p=p, c=c))} |')
w()
w('Afal terjual (porsi reject × harga bersih per liter): ' + '; '.join(f'{p} {pc(num("L3.PRD18.AFAL_JUAL_PCT", p=p))} @ {f(num("L3.PRD18.NRV_AFAL", p=p),0)}' for p in P) + '.')
w('Per kanal: ' + '; '.join(f'{c}: kirim {f(num("L1.8.KIRIM_UNIT", c=c),0)}/liter, komisi {pc(num("L1.8.KOMISI_PCT", c=c))}, DSO {f(num("L1.14.DSO", c=c),0)} hari, '
                         f'cadangan {pc(num("L1.14.CKPN_PCT", c=c))}, kena PPN {pc(num("L1.13.PORSI_KENA_PPN", c=c))}, listing {f(num("L1.8.LISTING", c=c),0)}' for c in C) + '. '
  f'Promosi dasar {f(num("L1.8.PROMOSI_DASAR"),0)} × indeks inflasi.')
w()
w('### Stasiun (K-20..K-22a, K-33)')
w('| Stasiun | Golongan | Basis upah | Lini × shift × jam | Henti lain | Setup jam × kali | Shift cadangan | Biaya/shift |')
w('|---|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {GRUP[s]} | {BASIS[s]} | {f(num("L3.PRD18.LINI_L3", s=s),0)} × {f(num("L3.PRD18.SHIFT_L3", s=s),0)} × {f(num("L3.PRD18.JAM_SHIFT_L3", s=s),0)} | '
      f'{pc(num("L3.PRD18.HENTI_LAIN_PCT", s=s))} | {fl(num("L3.PRD18.SETUP_JAM", s=s))} × {f(num("L3.PRD18.SETUP_KALI", s=s),0)} | {f(num("L2.E2.SHIFT_CADANGAN", s=s),0)} | {f(num("L2.E2.BIAYA_SHIFT_DASAR", s=s),0)} |')
w()
w(f'Kapasitas normal {pc(num("L3.PRD18.UTIL_NORMAL"))}. Tarif jam harian {f(TARIF_JAM,0)}; tarif borongan uji dan pengisian {f(num("L3.PRD18.TARIF_BORONG_L3", s="uji dan pengisian"),0)}/liter keluar (keduanya × indeks upah). Titik pakai bahan proses: {", ".join(SPROSES)}.')
w()
w('| Produk | Stasiun | Lewat | Reject | Jam mesin/liter masuk | Jam orang/liter masuk | Energi/liter keluar |')
w('|---|---|---|---|---|---|---|')
for p in P:
    for s in S:
        ener = ', '.join(f'{j} {fl(num("L3.PRD18.ENERGI_STD", p=p, s=s, j=j))}' for j in J if num('L3.PRD18.ENERGI_STD', p=p, s=s, j=j))
        w(f'| {p} | {s} | {"ya" if lewat(p,s) else "tidak"} | {pc(rej(p,s,t0))} | {fl(CAP[t0]["jm_u"][(p,s)])} | {fl(CAP[t0]["jo_u"][(p,s)])} | {ener} |')
w()
w('Jam mesin dispersi per liter = jam giling per batch × (1 + giling ulang) ÷ liter per batch: ' + '; '.join(
    f'{p} {fl(num("L3.PRD18.JAM_GILING_BATCH", p=p))} × {fl(1+num("L3.PRD18.ULANG_GILING_PCT", p=p))} ÷ {f(num("L3.PRD18.LITER_BATCH", p=p),0)} = {fl(CAP[t0]["jm_u"][(p, SDISP)])}' for p in P if lewat(p, SDISP)) + '. '
  'Harga energi: ' + ', '.join(f'{j} {f(num("L3.PRD18.HARGA_ENERGI_L3", j=j),0)}' for j in J) + ' (× indeks inflasi).')
w()
w('### Produk: stok, resep (K-23, K-24)')
w('| Produk | Liter/batch | Hari FG | Hapus | Hari WIP | Rework | Luas | Stok FG awal (liter) | Nilai FG awal | WIP awal |')
w('|---|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f(num("L3.PRD18.LITER_BATCH", p=p),0)} | {f(num("L3.PRD18.HARI_FG", p=p),0)} | {pc(num("L3.PRD18.HAPUS_PCT", p=p))} | {f(num("L3.PRD18.HARI_BDP", p=p),0)} | '
      f'{pc(num("L3.PRD18.REWORK_L3", p=p))} | {f(num("L2.E2.LUAS_PRODUK", p=p),0)} | {f(sa("L2.E2.STOK_JADI_UNIT", p=p),0)} | {f(sa("L2.E2.SALDO_JADI", p=p),0)} | {f(sa("L2.E2.SALDO_WIP", p=p),0)} |')
w()
w('Resep per liter (kg atau buah):')
w('| Produk | ' + ' | '.join(M) + ' |'); w('|---|' + '---|' * len(M))
for p in P: w(f'| {p} | ' + ' | '.join(fl(USE[t0][(p, m)]['resep']) for m in M) + ' |')
w('FORMULA = takaran per batch ÷ liter per batch; AKTIF = takaran × (1 + kelebihan aktif) ÷ liter per batch; TINTER dan KEMASAN diisi per liter.')
w()
w('### Bahan (K-25..K-27)')
w('| Bahan | Kelompok | Basis pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Selisih pakai | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {KEL[m]} | {BPAKAI[m]} | {" / ".join(f(num("L3.PRD18.HARGA_PO", t, m=m),0) for t in T)} | {pc(num("L3.PRD18.POTONGAN_LOT", m=m))} | {f(num("L3.PRD18.ONGKOS_ANGKUT", m=m),0)} | '
      f'{pc(num("L3.PRD18.SUSUT_TERIMA", m=m))} | {f(num("L3.PRD18.HARI_STOK", m=m),0)} | {pc(num("L3.PRD18.SELISIH_PAKAI_STD", m=m))} | {f(sa("L2.E2.STOK_UNIT", m=m),0)} | {f(sa("L2.E2.SALDO_BAHAN", m=m),0)} |')
w()
w('### Overhead pabrik (K-29..K-31)')
BAS = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'produksi bagus', 'asuransi pabrik': 'jam mesin'}
w('| Pool | Dasar/bulan | Tarif/jam mesin | Porsi variabel | Basis |'); w('|---|---|---|---|---|')
for g in G:
    d = f(num(POOL_ID[g]), 0) + ' × indeks inflasi' if g in POOL_ID else {'SDM tidak langsung': 'biaya SDM TIDAK_LANGSUNG', 'staf pabrik': 'biaya SDM STAF_PABRIK', 'penyusutan pabrik': 'penyusutan PABRIK + hak guna'}[g]
    w(f'| {g} | {d} | {f(num(TARIF_ID[g]),0) if g in TARIF_ID else ""} | {pc(num("L3.PRD18.POOL_VAR_L3", g=g))} | {BAS[g]} |')
w(f'Porsi biaya bersama {f(num("L2.E2.PORSI_BERSAMA"),0)}.')
w()
w('### SDM (K-50..K-58)')
w('| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | THR | Bonus |'); w('|---|---|---|---|---|---|---|')
for k in K: w(f'| {k} | {f(num("L1.9.HC_DASAR", k=k),0)} | {f(num("L1.9.GAJI_POKOK", k=k),0)} | {f(num("L1.9.TUNJANGAN", k=k),0)} | {pc(num("L1.9.LEMBUR_PCT", k=k))} | {fl(num("L1.9.FAKTOR_THR", k=k))} | {fl(num("L1.9.FAKTOR_BONUS", k=k))} |')
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS} (hanya diakru). BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). '
  f'Hari gaji belum dibayar {f(num("L1.9.HARI_BAYAR_GAJI"),0)}, BPJS {f(num("L1.9.HARI_BAYAR_BPJS"),0)}. Imbalan kerja {f(num("L1.9.IMBALAN_KERJA"),0)}/bulan; pesangon Februari {f(num("L1.9.BAYAR_PESANGON","2027-02"),0)}.')
w()
w('### Lapis umum lain')
w('- Beban umum dasar (keuangan dan umum): ' + ', '.join(f'{g.split(".")[-1]} {f(num(g, d=DEPT),0)}' for g in GA_ID if has(g, d=DEPT)) + ' (× indeks inflasi). '
  f'Hari akrual {f(num("L1.12.HARI_AKRUAL"),0)}, hari utang bahan {f(num("L1.14.DPO_BAHAN"),0)}, hari utang lain {f(num("L1.14.DPO_LAIN"),0)}.')
for a in A:
    d0 = AS[a]
    w(f'- Aset {a}: tujuan {d0["tuj"]}, umur {d0["umur"]} bulan, nilai sisa {f(d0["sisa"],0)}, ' + (f'perolehan {d0["tgl"]}, harga {f(d0["h0"],0)}, akum awal {f(d0["ak0"],0)}' if d0['tgl'] else
      'capex ' + ', '.join(f'{t} {f(num("L1.11.CAPEX", t, a=a),0)}' for t in T if num('L1.11.CAPEX', t, a=a)) + f', siap pakai {d0["siap"]}')
      + (f'; dilepas {d0["lepas"]} dengan hasil {f(num("L1.11.HASIL_JUAL", d0["lepas"], a=a),0)}' if d0['lepas'] else '') + '.')
w(f'- Sewa {SEWA} ({SEWA_TUJ}): mulai {SEWA_MULAI}, {SEWA_MASA} bulan, bayar {f(BAYAR0,0)} di muka tiap bulan, diskonto {pc(SEWA_DISK)}/tahun.')
w(f'- Biaya dibayar di muka: saldo awal {f(PRE0,0)} (÷ {MASA_MANFAAT} bulan), bayar Januari {f(num("L1.12.PREPAID_BAYAR","2027-01"),0)} (÷ {MASA_MANFAAT}).')
w(f'- Kredit investasi: saldo awal {f(sa("L1.12.PINJAMAN", f=KI[0]),0)}, bunga {pc(num("L1.12.BUNGA_PCT", f=KI[0]))}, angsuran 40 jt/bulan, pencairan Februari 400 jt. '
  f'Rekening koran: saldo awal 0, plafon {f(num("L1.12.PLAFON", f=RK),0)}, bunga {pc(num("L1.12.BUNGA_PCT", f=RK))}. Kas minimum {f(num("L1.12.KAS_MIN"),0)}.')
w(f'- PPN {pc(TPPN)}, porsi PPN masukan {pc(PMASUK)}. PPh {pc(TPPH)}, koreksi fiskal 4 jt/bulan, PPh 25 30 jt/bulan. Pendapatan bunga 0,5 jt/bulan; lain-lain Februari +2 jt; dividen Maret 400 jt.')
w()
w('### Saldo pembuka 31 Des 2026')
w('| Akun TB | Nilai (debit +, kredit −) |'); w('|---|---|')
for a, v in TB0.items(): w(f'| {a} | {f(v,0)} |')
w(f'| **Jumlah** | {f(sum(TB0.values()),0)} |')
w(f'Neraca pembuka: aset {f(OPEN["aset"],0)} = liabilitas {f(OPEN["liab"],0)} + ekuitas {f(OPEN["ek"],0)}.')
w()
w('## 3. Tafsiran utama (rinci di `CATATAN-PENYUSUN.md`)')
w()
w('- Tanda `kunci.csv`: pos laba rugi positif menurut labelnya; `L1.15.LAIN` positif = pendapatan; arus kas bertanda; `L1.13.SALDO_PPN` dan `L1.13.UTANG_PPH` bertanda (K-104).')
w('- Baris `AKUN:` debit +, kredit −; akun neraca saldo akhir, akun laba rugi kumulatif sejak Januari. PPN dan PPh dipisah bruto (`UTANG_PPN` vs `PPN_MASUK`, `UTANG_PPH` vs `PPH25`). '
  'Akun biaya menurut sifat yang sebagian terserap persediaan (gaji, upah, BPJS, THR, bonus, penyusutan, energi, overhead pabrik) tidak diberikan.')
w('- `L2.E2.UPAH_VARIABEL` = upah harian + borongan + biaya shift tambahan (definisi K-52†); `L2.E2.UPAH_VAR_PRODUK` tanpa shift (K-33).')
w('- `L2.E2.POOL_NILAI` = nilai pool menurut K-29 tanpa bagian mengikuti kegiatan (K-29a dicatat terpisah).')
w()

for i, t in enumerate(T):
    x = R[t]; D = DAYS[t]; I = IINF[t]; cap = CAP[t]; c_ = CO[t]['_']
    n = 4 + i
    w(f'## {n}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {f(cap["hk"],0)})')
    w()
    w(f'### {n}.1 Rencana barang jadi dan alur liter (K-23, K-21)')
    for p in P:
        r = PR[t][p]
        w(f'- **{p}**: jual {f(r["jual"])}; target akhir = jual {NB[nxt(i)]} {f(JUAL[nxt(i)][p])} × {f(num("L3.PRD18.HARI_FG", p=p),0)} ÷ {D} = {f(r["target"])}; '
          f'dihapus = {f(r["awal"])} × {pc(num("L3.PRD18.HAPUS_PCT", p=p))} = {f(r["hapus"])}; produksi bagus = {f(r["jual"])} + {f(r["target"])} + {f(r["hapus"])} − {f(r["awal"])} = **{f(r["prod"])}**; stok akhir {f(r["akhir"])}.')
        w('  - liter masuk: ' + '; '.join(f'{s} {f(r["uin"][s])} (keluar {f(r["uout"][s])})' for s in S if lewat(p, s)) +
          f'. Unit input = {f(r["prod"])} ÷ ' + ' × '.join(f'(1 − {fl(rej(p,s,t))})' for s in S if lewat(p, s) and rej(p, s, t)) +
          f' = {f(r["inp"])}; reject = {f(r["reject"])}.')
    w()
    w(f'### {n}.2 Jam tersedia, jam mesin, utilisasi, shift tambahan (K-20..K-22a, K-31)')
    for s in S:
        w(f'- {s}: jam kotor {f(cap["gross"][s])}; henti = {fl(num("L3.PRD18.HENTI_LAIN_PCT", s=s))} + {fl(num("L3.PRD18.SETUP_JAM", s=s))}×{f(num("L3.PRD18.SETUP_KALI", s=s),0)} ÷ {f(cap["gross"][s])} = {pc(cap["henti"][s])}; '
          f'jam tersedia {f(cap["avail"][s])}; jam mesin = ' + ' + '.join(f'{f(PR[t][p]["uin"][s])}×{fl(cap["jm_u"][(p,s)])}' for p in P if cap['jm_ps'][(p, s)]) +
          f' = {f(cap["jm_s"][s])}; utilisasi {pc(cap["util"][s])}' +
          (f'; kekurangan {f(cap["kurang"][s])} ÷ jam per shift {f(cap["jps"][s])} → dibulatkan ke atas, dibatasi cadangan → {f(cap["shift"][s],0)} shift; biaya = {f(cap["shift"][s],0)} × {f(num("L2.E2.BIAYA_SHIFT_DASAR", s=s),0)} × {fl(IUPAH[t])} = {f(cap["biaya_shift"][s])}' if num('L2.E2.SHIFT_CADANGAN', s=s) else '') + '.')
    w(f'- Utilisasi penentu {pc(cap["umax"])}; faktor serap = min(1; {pc(cap["umax"])} ÷ {pc(cap["kapn"])}) = **{float(cap["fs"]):.10f}**.')
    w('- Jam mesin per produk: ' + '; '.join(f'{p} {f(cap["jm_p"][p])}' for p in P) + f' (jumlah {f(c_["jm_tot"])}). Jam orang per produk: ' + '; '.join(f'{p} {f(cap["jo_p"][p])}' for p in P) + '.')
    w()
    w(f'### {n}.3 Bahan (K-24..K-27)')
    for p in P:
        parts = []
        r = PR[t][p]
        for m in M:
            u = USE[t][(p, m)]
            if not u['plan']: continue
            sel = fl(1 + num('L3.PRD18.SELISIH_PAKAI_STD', m=m))
            if BPAKAI[m] == 'PROSES': parts.append(f'{m} = keluar let-down {f(sum(r["uout"][s] for s in SPROSES))} × {fl(u["resep"])} × {sel} = {f(u["plan"],4)}')
            elif BPAKAI[m] == 'BAGUS': parts.append(f'{m} = {f(r["prod"])} × {fl(u["resep"])} × {sel} = {f(u["plan"],4)}')
            else: parts.append(f'{m} = {f(r["inp"])} × {fl(u["resep"])} × (1 − {fl(num("L3.PRD18.REWORK_L3", p=p))}) × {sel} = {f(u["plan"],4)}')
        w(f'- **{p}**: ' + '; '.join(parts) + '.')
    w()
    w('| Bahan | Landed | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {f(b["hl"],4)} | {f(b["sq"],4)} | {f(b["sv"])} | {f(b["use"],4)} | {f(b["use_n"],4)} | {f(b["target"],4)} | {f(b["beli"],4)} | {f(b["beli_rp"])} | {f(b["avg"],4)} | {f(b["use_rp"])} | {f(b["eq"],4)} | {f(b["ev"])} |')
    w(f'Landed = (PO × (1 − potongan lot) + angkut) ÷ (1 − susut terima); target = pakai bulan berikut × hari stok ÷ {D}; beli = pakai + target − stok awal. '
      f'Pembelian bahan = **{f(x["beli_b"])}**; persediaan bahan = **{f(x["pers_b"])}**.')
    w()
    w(f'### {n}.4 Energi proses (K-28)')
    for p in P:
        e = CO[t][p]['en']
        w(f'- {p}: ' + ' + '.join(f'{s}/{j}: {f(PR[t][p]["uout"][s])} × {fl(num("L3.PRD18.ENERGI_STD", p=p, s=s, j=j))} × {f(num("L3.PRD18.HARGA_ENERGI_L3", j=j),0)} × {float(I):.9f} = {f(v)}' for (s, j), v in e['rinci'].items()) + f'; jumlah **{f(e["tot"])}**.')
    w(f'- Energi total {f(x["energi"])}.')
    w()
    w(f'### {n}.5 SDM (K-51..K-58)')
    w('| Kelompok | Dasar upah | Gaji+lembur | Upah harian+borongan+shift | THR akru | Bonus akru | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["dasar"])} | {f(s_["gaji"])} | {f(s_["harian"])} | {f(s_["thr"])} | {f(s_["bon"])} | {f(s_["bpjs"])} | {f(s_["tot"])} | {f(s_["ug"])} | {f(s_["ub"])} | {f(s_["thr_bayar"])} | {f(s_["thr_ak"])} | {f(s_["bon_ak"])} |')
    Ld = SD[t]['LANGSUNG']
    w(f'Upah harian LANGSUNG = jam orang let-down {f(sum(cap["jo_ps"][(p,s)] for p in P for s in S if BASIS[s]=="JAM"))} × {f(TARIF_JAM,0)} × {fl(IUPAH[t])} = {f(sum(UV[t][p]["har"] for p in P))}; '
      f'borongan = liter keluar uji {f(sum(PR[t][p]["uout"]["uji dan pengisian"] for p in P))} × 180 × {fl(IUPAH[t])} = {f(sum(UV[t][p]["bor"] for p in P))}; shift tambahan {f(Ld["shift"])}; '
      f'jumlah (K-52) **{f(Ld["harian"])}**. Utang gaji = (gaji + harian) × 5 ÷ {D}; utang BPJS = BPJS × 10 ÷ {D}.')
    w()
    w(f'### {n}.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    for a in A:
        d = FA[t][a]
        w(f'- {a} ({d["tuj"]}): harga awal {f(d["h_awal"])}, akum awal {f(d["ak_awal"])}, capex {f(d["capex"])}, pindah AdP {f(d["pindah"])}, penyusutan {f(d["peny"])}' +
          (f'; **dilepas**: laba = {f(d["hasil"])} − ({f(d["lepas_h"])} − {f(d["lepas_ak"])}) = {f(d["laba"])}' if d['lepas_h'] else '') + f' → harga {f(d["h"])}, akum {f(d["ak"])}, AdP {f(d["adp"])}.')
    ls = LS[t]
    if t == SEWA_MULAI:
        w(f'- Sewa: PV = {f(BAYAR0,0)} × (1 − (1 + {fl(rr)})^−{SEWA_MASA}) ÷ {fl(rr)} × (1 + {fl(rr)}) = {f(PV)}; bunga 0; liabilitas akhir {f(ls["liab"])}; penyusutan hak guna {f(ls["peny"])}; hak guna akhir {f(ls["rou"])}; pokok {f(ls["pokok"])}.')
    else:
        w(f'- Sewa: bunga = {f(ls["liab_awal"])} × 11%/12 = {f(ls["bunga"])}; liabilitas akhir = {f(ls["liab_awal"])} + {f(ls["bunga"])} − {f(ls["bayar"])} = {f(ls["liab"])}; penyusutan {f(ls["peny"])}; hak guna {f(ls["rou"])}; pokok {f(ls["pokok"])}.')
    pp = PP[t]
    w(f'- Prepaid: {f(pp["awal"])} + {f(pp["bayar"])} − amortisasi {f(pp["amort"])} = {f(pp["akhir"])}.')
    w(f'- Penyusutan PABRIK (pool 3) {f(c_["peny_pabrik"])}; JUAL {f(x["peny_jual"])}; UMUM {f(x["peny_umum"])}; **penyusutan total {f(x["peny_tot"])}** (K-101).')
    w()
    w(f'### {n}.7 Pool overhead dan alokasi (K-29..K-32)')
    w('| Pool | Nilai | Variabel | Tetap | Terserap | Tidak terserap | ' + ' | '.join(f'ke {p}' for p in P) + ' |')
    w('|---|---|---|---|---|---|' + '---|' * len(P))
    for g in G:
        w(f'| {g} | {f(c_["pool"][g])} | {f(c_["var"][g])} | {f(c_["tet"][g])} | {f(c_["serap"][g])} | {f(c_["tet"][g]-c_["serap"][g])} | ' + ' | '.join(f(CO[t][p]['alok'][g]) for p in P) + ' |')
    w(f'Bagian mengikuti kegiatan (K-29a) = tarif × jam mesin {f(c_["jm_tot"])} × {float(I):.9f}: ' + '; '.join(f'{g} {f(v)}' for g, v in c_['gerak'].items()) +
      f'; jumlah {f(c_["gerak_tot"])}, dibagi per jam mesin: ' + '; '.join(f'{p} {f(CO[t][p]["ovh_gerak"])}' for p in P) + '.')
    w(f'Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **{f(c_["idle"])}**. Overhead per produk = alokasi pool + bagian kegiatan: ' + '; '.join(f'{p} {f(CO[t][p]["ovh"])}' for p in P) + '.')
    w()
    w(f'### {n}.8 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-37)')
    w(f'Sisa upah LANGSUNG = {f(c_["langsung"])} − upah variabel {f(sum(UV[t][p]["tot"] for p in P))} − shift {f(sum(cap["biaya_shift"].values()))} = {f(c_["sisa_L"])}, dibagi jam orang (jumlah {f(c_["jo_tot"])}).')
    for p in P:
        co = CO[t][p]; u = co['upah']; r = PR[t][p]
        w(f'- **{p}**: upah variabel {f(u["var"])} (harian {f(u["har"])} + borongan {f(u["bor"])}) + shift {f(u["shift"])} + sisa {f(c_["sisa_L"])} × {f(cap["jo_p"][p])} ÷ {f(c_["jo_tot"])} = {f(u["bul"])} → upah langsung {f(u["tot"])}.')
        w(f'  - biaya produksi = bahan {f(co["bahan"])} + upah {f(u["tot"])} + energi {f(co["en"]["tot"])} + overhead {f(co["ovh"])} = **{f(co["biaya"])}**; '
          f'WIP akhir = × {f(num("L3.PRD18.HARI_BDP", p=p),0)} ÷ {D} = {f(co["wip1"])}; selesai = {f(co["biaya"])} + {f(co["wip0"])} − {f(co["wip1"])} = {f(co["sel"])}.')
        w(f'  - biaya per liter = ({f(co["fg0"])} + {f(co["sel"])}) ÷ ({f(r["awal"])} + {f(r["prod"])}) = {f(co["cpp"],4)}; beban pokok = {f(r["jual"])} × itu = {f(co["hpp"])}; '
          f'dihapus = {f(r["hapus"])} × itu = {f(co["afk"])}; barang jadi akhir {f(co["fg1"])}.')
    w(f'- **Beban pokok penjualan** = {f(x["hpp_p"])} + menganggur {f(x["idle"])} + afkir {f(x["afk"])} = **{f(x["hpp"])}** (K-37). Persediaan = {f(x["pers_b"])} + {f(x["pers_w"])} + {f(x["pers_j"])}.')
    w()
    w(f'### {n}.9 Pendapatan (K-10..K-16)')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |'); w('|---|---|---|---|---|---|---|')
    for (p, c), v in x['rev'].items():
        if v['kot']: w(f'| {p} | {c} | {f(v["v"],0)} × {f(v["h"],0)} = {f(v["kot"])} | {f(v["pot"])} | {f(v["kl"])} | {f(v["ret"])} | {f(v["neto"])} |')
    w('Afal: ' + '; '.join(f'{p} {f(PR[t][p]["reject"])} × {pc(num("L3.PRD18.AFAL_JUAL_PCT", p=p))} × {f(num("L3.PRD18.NRV_AFAL", p=p),0)} = {f(x["kw"][p])}' for p in P) +
      f'. **Pendapatan bersih** = neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))} = **{f(x["pend"])}**.')
    w()
    w(f'### {n}.10 Beban penjualan (K-40..K-44, K-90)')
    w('- Pengiriman = ' + ' + '.join(f'{f(x["vol_c"][c],0)}×{f(num("L1.8.KIRIM_UNIT", c=c),0)}' for c in C) + f' = {f(x["kirim"])}; komisi = ' +
      ' + '.join(f'{f(x["neto_c"][c])}×{pc(num("L1.8.KOMISI_PCT", c=c))}' for c in C if num('L1.8.KOMISI_PCT', c=c)) + f' = {f(x["komisi"])}; promosi {f(x["promosi"])}; listing {f(x["listing"])}.')
    w('- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × 1,11 × {f(num("L1.14.DSO", c=c),0)} ÷ {D} = {f(x["piut"][c])} (cadangan {f(x["ckpn"][c])})' for c in C) +
      f'. Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(sum(R[T[i-1]]["ckpn"].values()) if i else sum(sa("L1.14.CKPN_SALDO", c=c) for c in C))} = {f(x["bck"])}.')
    w(f'- **Beban penjualan** = {f(x["kirim"])} + {f(x["komisi"])} + {f(x["promosi"])} + {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + {f(x["bck"])} = **{f(x["bj"])}**.')
    w()
    w(f'### {n}.11 Beban umum, lain-lain, keuangan, pajak')
    w(f'- Beban umum = tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi prepaid {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"])} − provisi {f(x["prov_b"])} = **{f(x["lain"])}**. Laba usaha = **{f(x["ebit"])}**; EBITDA {f(x["ebitda"])}.')
    w(f'- Beban keuangan = ' + ' + '.join(f'bunga {fa} {f(x["pinj0"][fa])} × {pc(num("L1.12.BUNGA_PCT", f=fa))}/12 = {f(x["bunga"][fa])}' for fa in FAS) +
      f' + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**. LSP **{f(x["lsp"])}**.')
    w(f'- PPh: PKP kumulatif {f(x["pkp"])} × 22% = {f(x["pph_ytd"])}; beban bulan ini = {f(x["pph_ytd"])} − {f(R[T[i-1]]["pph_ytd"]) if i else "0"} = **{f(x["pph"])}**; tangguhan {f(x["b_pt"])}. '
      f'**Laba bersih {f(x["lb"])}**. Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"])} = **{f(x["pph_akhir"])}**.')
    w()
    w(f'### {n}.12 PPN (K-80..K-82)')
    w(f'- Keluaran = (neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))}) × 11% = {f(x["ppn_k"])}.')
    w(f'- Dasar non-bahan = beban umum tunai {f(x["ga_tot"])} + pool 4–10 termasuk bagian kegiatan {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} = **{f(x["dasar_lain"])}**.')
    w(f'- Masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}; setoran {f(x["setor"])}; saldo = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w(f'### {n}.13 Modal kerja (K-90..K-96)')
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,099 × 45 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}; akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}; imbalan {f(x["imb"])}.')
    w(f'- **Aset MK** = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan {f(x["pers_b"]+x["pers_w"]+x["pers_j"])} + prepaid {f(x["prepaid"])} = **{f(x["mka"])}**.')
    w(f'- **Liabilitas MK** = {f(x["ub"])} + {f(x["ul"])} + {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"])} + PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} = **{f(x["mkl"])}**.')
    w()
    w(f'### {n}.14 Arus kas (K-103, K-71)')
    w(f'- Operasi = {f(x["lb"])} + {f(x["peny_tot"])} + {f(x["b_pt"])} − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**. Pendanaan sebelum revolver = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(x["kmin"])}; revolver awal {f(x["pinj0"][RK])} → '
      + ('tarik ' if x['rv'] > 0 else 'lunasi ') + f'{f(abs(x["rv"]))}. Pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}**. Metode langsung: {f(x["kas_langsung"])}.')
    w()
    w(f'### {n}.15 Neraca (K-102)')
    w(f'- Aset = kas {f(x["kas"])} + MK {f(x["mka"])} + aset tetap ({f(x["fa_h"])} − {f(x["fa_ak"])}) + AdP {f(x["adp"])} + hak guna {f(x["rou"])} + pajak tangguhan {f(x["pt"])} = **{f(x["aset"])}**.')
    w(f'- Liabilitas = MK {f(x["mkl"])} + pinjaman ' + ' + '.join(f'{f(v)}' for v in x['pinj'].values()) + f' + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**.')
    w(f'- Ekuitas = modal {f(x["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["div"])} = {f(x["sl"])}) + OCI {f(x["akum_oci"])} = **{f(x["ek"])}**; selisih {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

w('## 7. Ringkasan kunci (sama dengan `kunci.csv`)')
w()
rows = list(csv.reader(open(OUT + '/kunci.csv')))[1:]
tab = {}
for pos, t, v in rows: tab.setdefault(pos, {})[t] = int(v)
w('| Pos | ' + ' | '.join(T) + ' |'); w('|---|---:|---:|---:|')
for pos, d in tab.items(): w(f'| {pos} | ' + ' | '.join(f(d[t], 0) for t in T) + ' |')
w()
w('## 8. Pemeriksaan sendiri')
w()
bad = [(a, b, v) for a, b, v in periksa() if v != 0]
w(f'{len(periksa())} identitas diperiksa dengan pecahan eksak (tb_awal jumlah nol; neraca pembuka dan tiap bulan seimbang; kas awal + arus bersih = kas akhir; '
  f'kas tidak langsung = kas langsung; mutasi bahan, WIP, barang jadi Rp dan liter menutup; pool = alokasi + menganggur; upah langsung habis teralokasi; '
  f'liter keluar stasiun terakhir = produksi bagus). Yang tidak nol: {len(bad)}.')
# ---------------------------------------------------------------- revisi 11: akun BIAYA_DISERAP dan kontrol TB (dari kontrol11.json buatan tulis.py)
import json
K11 = json.load(open('/home/claude/skenario_prd18/kunci/kontrol11.json'))
def r11(v): return f"{rnd(F(v)):,}".replace(',', '.')
w()
w('## 9. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)')
w()
w('Biaya konversi yang bulan itu dibebankan ke produk (K-33, K-28, K-32; bagian O): pengurang beban, saldo kredit, kumulatif sejak Januari. '
  'Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.')
w()
w('| Butir | ' + ' | '.join(c['t'] for c in K11) + ' |'); w('|---|' + '---:|' * len(K11))
for nm, kk in [('Upah langsung per produk', 'upah'), ('Energi proses', 'energi'), ('Overhead per produk', 'ovh'), ('Diserap bulan itu', 'bulan')]:
    w(f'| {nm} | ' + ' | '.join(r11(c[kk]) for c in K11) + ' |')
w('| **AKUN:BIAYA_DISERAP (kumulatif)** | ' + ' | '.join(f'**{r11(-F(c["diserap"]))}**' for c in K11) + ' |')
w('| Jumlah akun neraca | ' + ' | '.join(r11(c['neraca']) for c in K11) + ' |')
w('| Jumlah akun laba rugi | ' + ' | '.join(r11(c['lr']) for c in K11) + ' |')
w('| Laba bersih kumulatif | ' + ' | '.join(r11(c['lb_kum']) for c in K11) + ' |')
w('| Saldo akun IDLE | ' + ' | '.join(r11(c['idle_kum']) for c in K11) + ' |')
w('| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | ' + ' | '.join(r11(c['selisih_lr']) for c in K11) + ' |')
w('| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | ' + ' | '.join(r11(c['silang']) for c in K11) + ' |')
w('| Selisih: HPP + AFKIR lawan bahan dipakai + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | ' + ' | '.join(r11(c['hpp']) for c in K11) + ' |')
w()
w('Semua selisih diuji nol dalam pecahan tepat. Kontrol memakai akun yang tidak ditulis di `kunci.csv` (biaya menurut sifat dan SALDO_LABA) dari hitungan yang sama di `tulis.py`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(L), 'baris KUNCI.md')
