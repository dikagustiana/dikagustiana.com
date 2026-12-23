# Membangkitkan KUNCI.md OPS-30 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops30/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

L = []
def w(s=''): L.append(s)
def r0(x): return fmt(rnd(x), 0)
def r2(x): return fmt(x, 2)
def r4(x): return fmt(x, 4)
def r6(x): return fmt(x, 6)
BLN = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}

w('# KUNCI OPS-30 (data rekaan): jaringan toko ritel tiga format dengan pusat distribusi sendiri')
w()
w('Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` OPS-30 dan `masukan/` apa adanya, dengan skrip pecahan presisi penuh '
  '`/home/claude/skenario_ops30/kunci/hitung.py`; pembulatan hanya saat menulis. Angka di bawah dibulatkan untuk dibaca; '
  '`kunci.csv` dan `kunci_rinci.csv` adalah acuan.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah jaringan toko rekaan menjalankan tiga format toko: minimarket (6 toko di Januari, 7 mulai Februari), satu swalayan, dan '
  'tiga gerai segar. Barang dibeli per kg dari dua pemasok, dipotong dan dikemas ulang di pusat distribusi sendiri (susut trimming '
  'untuk barang segar dan berpendingin), disimpan, lalu dikirim ke toko dengan armada sendiri (gerai segar 40% lewat jasa angkut). '
  'Permintaan toko = toko × struk per hari × hari buka × unit per struk; yang terlayani dipotong fill rate pusat distribusi, rak '
  'kosong, dan kepatuhan planogram. Struk per hari turun di Maret. Listrik toko masuk pool listrik gudang; karyawan toko masuk '
  'kelompok SDM JUAL; luas area jual toko menjadi kapasitas ruang.')
w()
w('## 2. Masukan dalam bahasa biasa')
w()
w('- Kalender: hari kalender 31, 28, 31; hari libur 5, 4, 5 sehingga hari kerja 26, 24, 26. Semua bulan BP.')
w('- Inflasi bulanan 0,4%, 0,6%, 0,5% (indeks ' + ', '.join(r6(IINF[t]) for t in T) + '); kenaikan upah 5% di Januari (indeks upah 1,05).')
for c in C:
    w(f'- Kanal {c}: toko ' + '/'.join(r2(TOKO[t][c]) for t in T) + ', struk per hari '
      + '/'.join(r2(val("L3.OPS30.STRUK_HARI", t, c=c)) for t in T) + ', hari buka '
      + '/'.join(r2(val("L3.OPS30.HARI_BUKA", t, c=c)) for t in T) + f', rak kosong {r2(val("L3.OPS30.RAK_KOSONG_PCT", c=c) * 100)}%, '
      f'planogram {r2(val("L3.OPS30.KOMPLIANSI_PLANOGRAM", c=c) * 100)}%, komisi saluran {r2(val("L2.E1.KOMISI_SALURAN_PCT", c=c) * 100)}%, '
      f'porsi kena PPN {r2(PKENA[c])}, DSO {r2(val("L1.14.DSO", c=c))} hari.')
for p in P:
    w(f'- Produk {p}: fill rate {r2(val("L3.OPS30.FILL_DC", p=p) * 100)}%, harga per kg ' + '/'.join(r2(val("L3.OPS30.HARGA_PER_KG", t, p=p)) for t in T)
      + f' × {r2(val("L3.OPS30.KG_PER_UNIT", p=p))} kg + ongkos masuk {r2(val("L2.E1.ONGKOS_MASUK", p=p))}; selisih terima '
      f'{r2(INV[T[0]][p]["sel_terima"] * 100)}%, trimming {r2(INV[T[0]][p]["trim"] * 100)}%; stok pembuka {r0(sa("L2.E1.STOK_UNIT", p=p))} unit '
      f'senilai {r0(sa("L2.E1.SALDO_DAGANG", p=p))}.')
w('- Rabat pemasok: utama 1,02 × 2% = 2,04%; pendukung 0,9 × 1% = 0,9%. Klaim ditolak 3% dan 8%; hari tagih 30 dan 45.')
w('- Lapis umum: kas pembuka ' + r0(O['kas']) + '; kredit investasi 300 juta (12%, angsuran 10 juta); rekening koran 100 juta (15%), '
  'plafon 500 juta, kas minimum 400 juta; PPN 11% dengan porsi masukan 0,7; PPh 22%, PPh 25 sebesar 25 juta per bulan; '
  'dividen 200 juta di Maret; sewa toko baru 15 juta per bulan mulai Februari (24 bulan, 12%); perlengkapan toko baru 100 + 250 juta, '
  'siap Februari; kendaraan operasional lama dilepas Maret seharga 150 juta.')
w()
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']
    w()
    w(f'### {BLN[t]} ({t})')
    w()
    w(f'**K-18.** Karyawan toko = {r2(L18[t]["hc"])}; listrik toko + pusat distribusi = {r0(L18[t]["listrik"])} (× indeks {r6(IINF[t])} = '
      f'{r0(c_["pool"]["listrik"])}); ruang jual = {r2(L18[t]["ruang"])}.')
    w()
    w('**K-10 s.d. K-14, penjualan per produk × kanal** (permintaan × pemenuhan = volume; × harga = kotor; − potongan − promo − retur = neto):')
    w()
    w('| produk | kanal | permintaan | pemenuhan | volume | harga | kotor | potongan | promo | retur | neto |')
    w('|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for p in P:
        for c in C:
            v = x['rev'][(p, c)]
            w(f'| {p} | {c} | {r2(v["minta"])} | {r6(v["penuhi"])} | {r2(v["v"])} | {r0(v["h"])} | {r0(v["kot"])} | {r0(v["pot"])} | '
              f'{r0(v["promo"])} | {r0(v["ret"])} | {r0(v["neto"])} |')
    w()
    w(f'Pendapatan bersih (K-16) = {" + ".join(r0(x["neto_c"][c]) for c in C)} = **{r0(x["pend"])}**.')
    w()
    w('**K-15, K-15a, K-15b, pengiriman per kanal:**')
    w()
    w('| kanal | unit dikirim | trip (titik / muat) | trip | km | BBM | perawatan | tol | jasa angkut | biaya kirim | saluran | selisih kas |')
    w('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for c in C:
        s_ = SHIP[t][c]
        w(f'| {c} | {r2(s_["u"])} | {r4(s_["trip_a"])} / {r4(s_["trip_b"])} | {r4(s_["trip"])} | {r2(s_["km"])} | {r0(s_["bbm"])} | '
          f'{r0(s_["rawat"])} | {r0(s_["tol"])} | {r0(s_["jasa"])} | {r0(s_["kirim"])} | {r0(s_["saluran"])} | {r0(s_["khusus"])} |')
    w()
    w(f'Jam awak per unit = Σ(trip × jam per trip) {r4(sum(SHIP[t][c]["jam"] for c in C))} ÷ unit dikirim {r2(sum(KIRIMU[t].values()))} = {r6(AWAK[t])}.')
    w()
    w('**K-24 s.d. K-28a, pembelian dan persediaan per produk:**')
    w()
    w('| produk | terjual | retur (layak) | susut | hapus | target | faktor terima | dibeli | stok akhir | harga perolehan | biaya rata-rata | HPP barang | saldo Rp | penyisihan |')
    w('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for p in P:
        v = INV[t][p]
        w(f'| {p} | {r2(v["jual"])} | {r2(v["uret"])} ({r2(v["layak"])}) | {r2(v["susut"])} | {r2(v["hapus"])} | {r2(v["target"])} | '
          f'{r6(v["ft"])} | {r2(v["beli"])} | {r2(v["akhir"])} | {r0(v["hp"])} | {r4(v["avg"])} | {r0(v["hpp"])} | {r0(v["ev"])} | {r0(v["pen"])} |')
    w()
    w('Target stok = terjual bulan berikut × (tunggu + siklus + pengaman + stok tambahan) ÷ hari kalender; dibeli = (terjual − retur layak + '
      'hapus + susut + target − stok lalu) ÷ faktor terima; biaya rata-rata = (saldo lalu + pembelian − klaim terima − rabat − kompensasi) '
      '÷ (stok lalu + unit layak).')
    w()
    for p in P:
        v = INV[t][p]
        w(f'- {p}: pembelian {r0(v["beli_rp"])}, klaim terima {r0(v["klaim_rp"])}, rabat {r0(v["rabat"])} ({r4(v["rabat_pct"] * 100)}%), '
          f'kompensasi {r0(v["komp"])}, insentif {r0(v["insentif"])}, klaim rusak {r0(v["klaim_rusak"])}, beban rusak/susut/hapus '
          f'{r0(v["b_rusak"])} / {r0(v["b_susut"])} / {r0(v["b_hapus"])}.')
    for r in RR:
        q = PRN[t][r]
        w(f'- Pemasok {r}: klaim terhitung {r0(q["bagi"])} + rabat {r0(q["rab"])} = {r0(q["terhitung"])}; ditolak {r0(q["tolak"])}; '
          f'piutang = {r0(q["terhitung"] - q["tolak"])} × hari ÷ {DAYS[t]} = {r0(q["piut"])}; uang muka {r0(q["um"])}.')
    w(f'- Pembiayaan persediaan: saldo = {r0(FIN[t]["saldo"])}; bunga = {r0(FIN[t]["awal"])} × 10% ÷ 12 = {r0(FIN[t]["bunga"])}.')
    w()
    w('**K-20 s.d. K-23, kapasitas:**')
    w()
    w('| aktivitas | unit ditangani | jam tersedia | jam alat | jam orang | jam orang tersedia | rasio alat / unit / orang | utilisasi |')
    w('|---|---:|---:|---:|---:|---:|---:|---:|')
    for s in S:
        w(f'| {s} | {r2(cap["ua_s"][s])} | {r2(cap["avail"][s])} | {r4(cap["jm_s"][s])} | {r4(cap["jo_s"][s])} | {r2(cap["jo_av"][s])} | '
          f'{r4(cap["r1"][s])} / {r4(cap["r2"][s])} / {r4(cap["r3"][s])} | {r6(cap["util"][s])} |')
    w()
    w(f'Utilisasi penentu {r6(cap["umax"])}; utilisasi ruang = {r4(cap["ruang"])} ÷ {r2(cap["kap_ruang"])} = {r6(cap["util_ruang"])}; '
      f'faktor serap = min(1; {r6(cap["acuan"])} ÷ 0,85) = **{r6(cap["fs"])}**.')
    w()
    w('**K-50 s.d. K-58, SDM per kelompok:**')
    w()
    w('| kelompok | orang | dasar upah | gaji | upah harian+borongan | THR | bonus | BPJS | jumlah |')
    w('|---|---:|---:|---:|---:|---:|---:|---:|---:|')
    for k in K:
        d = SD[t][k]
        w(f'| {k} | {r2(d["hc"])} | {r0(d["dasar"])} | {r0(d["gaji"])} | {r0(d["upah_hb"])} | {r0(d["thr"])} | {r0(d["bon"])} | {r0(d["bpjs"])} | {r0(d["tot"])} |')
    L_ = SD[t]['LANGSUNG']
    w()
    w(f'Upah harian = jam orang JAM {r4(sum(cap["jo_s"][s] for s in S if BASIS[s] == "JAM"))} × 18.000 × 1,05 = {r0(L_["harian"])}; '
      f'borongan = unit terima {r2(cap["ua_s"]["terima"])} × 60 × 1,05 = {r0(L_["borong"])}.')
    w()
    w('**K-29 s.d. K-34, pool dan biaya layan:**')
    w()
    w('| pool | nilai dasar | variabel | tetap | tetap terserap | bagian kegiatan |')
    w('|---|---:|---:|---:|---:|---:|')
    for g_ in G:
        w(f'| {g_} | {r0(c_["pool"][g_])} | {r0(c_["var"][g_])} | {r0(c_["tet"][g_])} | {r0(c_["serap"][g_])} | {r0(c_["gerak"].get(g_, 0))} |')
    w()
    w(f'Beban kapasitas menganggur = {r0(c_["idle"])}. Biaya layan per produk (upah layan + biaya gudang): '
      + '; '.join(f'{p} {r0(CO[t][p]["upah"])} + {r0(CO[t][p]["ovh"])} = {r0(CO[t][p]["layan"])}' for p in P) + '.')
    w()
    w('**Laba rugi (K-37, K-44, K-45, K-100):**')
    w()
    w(f'- Beban pokok = HPP barang {r0(x["hpp_b"])} + layan {r0(x["layan"])} + menganggur {r0(x["idle"])} + rusak {r0(x["rusak"])} + susut '
      f'{r0(x["susut"])} + hapus {r0(x["hapus"])} + NRV {r0(x["b_nrv"])} + ditolak {r0(x["tolak"])} − insentif {r0(x["insentif"])} − klaim rusak '
      f'{r0(x["klaim_rusak"])} = **{r0(x["hpp"])}**.')
    w(f'- Beban penjualan = promosi {r0(x["promosi"])} + SDM JUAL {r0(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {r0(x["peny_jual"])} + kirim '
      f'{r0(x["kirim_e"])} + saluran {r0(x["saluran"])} + selisih kas {r0(x["khusus"])} = **{r0(x["bj"])}**.')
    w(f'- Beban umum = GA {r0(x["ga_tot"])} + SDM UMUM {r0(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {r0(x["peny_umum"])} + imbalan '
      f'{r0(x["imbal"])} + amortisasi {r0(PP[t]["amort"])} = **{r0(x["bu"])}**.')
    w(f'- Lain-lain = laba lepas {r0(x["laba_lepas"])} + lain {r0(x["lain_in"])} − provisi {r0(x["prov_b"])} = {r0(x["lain"])}.')
    w(f'- Laba usaha = {r0(x["pend"])} − {r0(x["hpp"])} − {r0(x["bj"])} − {r0(x["bu"])} + {r0(x["lain"])} = **{r0(x["ebit"])}**; '
      f'penyusutan total {r0(x["peny_tot"])}; EBITDA {r0(x["ebitda"])}.')
    w(f'- Keuangan = bunga KI {r0(x["bunga_ki"])} + RK {r0(x["bunga_rk"])} + sewa {r0(LS[t]["bunga"])} + stok {r0(x["bunga_stok"])} − '
      f'pendapatan bunga {r0(x["pbunga"])} = {r0(x["keu"])}; laba sebelum pajak {r0(x["lsp"])}.')
    w(f'- PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) {r0(x["pkp"])} × 22% = {r0(x["pph_ytd"])}; beban bulan ini {r0(x["pph"])}; '
      f'pajak tangguhan {r0(x["pt0"])} − {r0(x["pt"])} = {r0(x["b_pt"])}; laba bersih **{r0(x["lb"])}**; OCI {r0(x["oci"])}.')
    w()
    w('**Pajak dan modal kerja:**')
    w()
    w(f'- PPN keluaran {r0(x["ppn_k"])}; dasar non-bahan {r0(x["dasar_lain"])}; PPN masukan = ({r0(x["beli_b"])} + {r0(x["dasar_lain"])} + '
      f'{r0(x["capex"])}) × 11% × 0,7 = {r0(x["ppn_m"])}; setoran {r0(x["setor"])}; saldo PPN {r0(x["ppn_awal"])} → **{r0(x["ppn_akhir"])}**.')
    w(f'- Utang PPh {r0(x["pph_awal"])} + {r0(x["pph"])} − {r0(x["pph25"])} = **{r0(x["pph_akhir"])}**.')
    w(f'- Piutang {r0(sum(x["piut"].values()))}; persediaan neto {r0(x["pers"])}; utang usaha {r0(x["ub"])}; utang lain {r0(x["ul"])}; '
      f'akrual {r0(x["akr"])}; THR {r0(x["thr"])}; bonus {r0(x["bon"])}; gaji {r0(x["ug"])}; BPJS {r0(x["ubp"])}; imbalan {r0(x["imb"])}; '
      f'provisi {r0(x["prov"])}; pembiayaan {r0(x["pemb"])}.')
    w(f'- Aset modal kerja {r0(x["mka0"])} → {r0(x["mka"])}; liabilitas modal kerja {r0(x["mkl0"])} → {r0(x["mkl"])}.')
    w()
    w('**Arus kas dan neraca (K-71, K-102, K-103):**')
    w()
    w(f'- Operasi = laba bersih {r0(x["lb"])} + penyusutan {r0(x["peny_tot"])} + pajak tangguhan {r0(x["b_pt"])} − laba lepas '
      f'{r0(x["laba_lepas"])} − kenaikan aset MK {r0(x["mka"] - x["mka0"])} + kenaikan liabilitas MK {r0(x["mkl"] - x["mkl0"])} − '
      f'pengukuran kembali {r0(x["ukur"])} = **{r0(x["op"])}**.')
    w(f'- Investasi = {r0(x["hasil"])} − {r0(x["capex"])} = {r0(x["inv"])}; pendanaan sebelum RK = −{r0(x["angs"])} − pokok sewa '
      f'{r0(LS[t]["pokok"])} − dividen {r0(x["dividen"])} = {r0(x["fin0"])}; kas sebelum RK {r0(x["kas_pre"])}; RK {r0(x["rv"])}.')
    w(f'- Kas akhir = {r0(x["kas0"])} + {r0(x["op"] + x["inv"] + x["fin"])} = **{r0(x["kas"])}** (kas metode langsung: {r0(x["kas_langsung"])}).')
    w(f'- Aset = kas {r0(x["kas"])} + MK {r0(x["mka"])} + aset tetap neto {r0(x["fa_h"] - x["fa_ak"])} + AdP {r0(x["adp"])} + hak guna '
      f'{r0(x["rou"])} + pajak tangguhan {r0(x["pt"])} = **{r0(x["aset"])}**.')
    w(f'- Liabilitas = MK {r0(x["mkl"])} + KI {r0(x["ki"])} + RK {r0(x["rk"])} + sewa {r0(x["liab_sewa"])} = {r0(x["liab"])}; ekuitas = modal '
      f'{r0(x["modal"])} + saldo laba {r0(x["sl"])} + OCI {r0(x["akum_oci"])} = {r0(x["ek"])}; liabilitas + ekuitas = **{r0(x["liab"] + x["ek"])}**.')
w()
w('## 4. Pemeriksaan identitas')
w()
w('| bulan | butir | selisih |')
w('|---|---|---:|')
for t, n, v in periksa():
    w(f'| {t} | {n} | {r6(v)} |')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
