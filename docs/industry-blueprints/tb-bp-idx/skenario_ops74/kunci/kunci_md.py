# Membangkitkan KUNCI.md OPS-74 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops74/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def f0(x): return fmt(x, 0)
def f2(x): return fmt(x, 2)
def f4(x): return fmt(x, 4)
L = []
def w(s=''): L.append(s)
BLN = {T[0]: 'Januari', T[1]: 'Februari', T[2]: 'Maret'}

w('# KUNCI OPS-74: perusahaan perangkat lunak (langganan dan lisensi + jasa implementasi), data REKAAN')
w()
w('Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` OPS-74 dan `masukan/` yang sudah ditetapkan (tidak diubah). '
  'Skrip: `/home/claude/skenario_ops74/kunci/hitung.py` (pecahan penuh), `tulis.py`, `kunci_md.py`. '
  'Angka di dokumen ini dibulatkan untuk dibaca; `kunci.csv` dibulatkan ke rupiah penuh hanya di akhir. Format angka: titik ribuan, koma desimal.')
w()
w('## 1. Cerita bisnis rekaan')
w()
w('Sebuah perusahaan perangkat lunak rekaan menjual tiga paket: langganan perusahaan (prabayar 40%, perangkat gerbang dibundel, '
  'pemakaian kredit SLA), langganan usaha kecil dan menengah (prabayar 50%, tarif transaksi berjenjang 0–1.000 dan di atas 1.000, '
  'kompensasi tarif program digitalisasi, perangkat akses dibundel), dan lisensi perpetual dengan pemeliharaan 20% setahun. '
  'Engine implementasi (E8) menjual paket implementasi modul (60 jt per paket) dan dukungan per jam (450 rb per jam) dengan tiga peran '
  'konsultan, analis, dan manajer proyek; 20% paket implementasi adalah orientasi pelanggan perusahaan yang dibeli engine langganan '
  '(penjualan internal, dieliminasi). Biaya SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK dibagi 55% E10 / 45% E8. '
  'Maret: kluster server baru siap pakai, kendaraan operasional dijual, dividen 6 miliar, THR dibayar, rilis 60% perangkat lunak.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w(f'- Hari kalender {", ".join(str(DAYS[t]) for t in T)}; hari kerja {", ".join(str(HK[t]) for t in T)}. Inflasi bulanan 0,4% / 0,3% / 0,5% '
  f'(indeks {", ".join(f4(IINF[t]) for t in T)}); kenaikan upah 4% di Februari (indeks upah {", ".join(f4(IUPAH[t]) for t in T)}). Kurs Rp16.200/USD. Skenario kosong.')
w('- Orang: LANGSUNG 110 (gaji+tunjangan 20 jt, lembur 10%), TIDAK_LANGSUNG 20 (11,5 jt, lembur 5%), STAF_PABRIK 12 (31 jt), JUAL 34 (16 jt), UMUM 28 (19 jt). '
  'THR faktor 1 dibayar Maret; bonus faktor 1 (UMUM 2) dibayar Desember. BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). '
  'Pekerja harian 3 orang di peran konsultan, tarif Rp140.000/jam.')
w('- E8: porsi peran 0,28/0,11/0,06 (jumlah 0,45); jam per hari 8; tidak hadir 1,5/1/1 hari; lembur 300/60/40 jam. Permintaan implementasi 45/35/55 paket (ditolak 0/0/5, tanpa tagihan 2/1/2); '
  'dukungan 1.100/800/1.250 jam. Jam per paket 80/34/14; per jam dukungan 1 (konsultan) dan 0,05 (manajer proyek). Revisi 5%, mutu 8%/3%, tunggu 6% (implementasi). '
  'Lingkungan uji 40 jam per paket dan 0,2 jam per jam dukungan. Bahan: 1 lisensi alat bantu per paket, selisih 2%, harga USD 150/150/155, stok 15 hari. '
  'Dinas 3 × 2,5 jt per paket (ditagih ulang 60%), subkontraktor 4 jt per paket, biaya lain 40 jt di Februari. Uang muka kontrak 600 jt (Jan) dan 450 jt (Mar). '
  'Kapitalisasi pengembangan 10% (Feb, Mar), masa 36 bulan. Kapasitas normal 0,85.')
w('- E10: pelanggan awal 420 / 6.500 / 160 (pemeliharaan); pelanggan baru perusahaan 12/8/15, UKM 320/240/380; berhenti 0,8% / 2,8–3,2–2,6% / 0,5%; '
  'pelanggan baru ditagih setengah bulan. Harga paket 16 jt (Maret 16,5 jt) dan 450 rb. Lisensi baru 4/2/5 @450 jt. Kapasitas normal 0,75.')
w()
w('## 3. Langkah hitung per bulan')
for t in T:
    x = R[t]; c8 = CO8[t]['_']; c10 = CO10[t]; j = JM[t]
    w(); w(f'### {BLN[t]} {t}')
    w(); w('**E8 — tenaga dan jam (K-10, K-21, K-22)**'); w()
    for r in RR:
        n = TN[t][r]; jr = j['r'][r]
        w(f'- {r}: jam tersedia reguler = ({f2(n["orang"])} + {f0(n["harian"])}) × {f0(n["js"])} × {f2(n["hadir"])} = {f2(n["reg"])}; '
          f'kapasitas {f2(n["kap"])}; jam dibutuhkan = {f2(jr["tag"])} + {f2(jr["tt"])} + {f2(jr["rv"])} + {f2(jr["mt"])} + {f2(jr["tg"])} = {f2(jr["butuh"])}; '
          f'utilisasi {f4(jr["util"])}')
    w(f'- Peran penentu {j["penentu"]} ({f4(j["upen"])}); faktor serap = min(1; {f4(j["upen"])} ÷ 0,85) = {f4(c8["fs"])}; '
      f'porsi terserap = min(1; {f2(j["butuh_tot"])} ÷ {f2(j["kap_tot"])}) = {f4(j["serap"])}.')
    for p in P:
        w(f'- {p}: unit dikerjakan {f2(VP[t][p]["kerja"])} (ditagih {f2(VP[t][p]["tag"])}); jam orang {f2(j["jo"][p])}; jam alat {f2(j["ja"][p])}.')
    w(); w('**E8 — pendapatan, kontrak, tagihan (K-13..K-19)**'); w()
    for (p, c) in [(P1, C5), (P2, C6)]:
        rv = REV8[t][(p, c)]
        w(f'- {p}: kotor = {f2(rv["vols"])} × {f0(rv["hs"])} = {f0(rv["kot"])}; diskon {f0(rv["disk"])}; SLA = ({f0(rv["kot"])} − {f0(rv["disk"])}) × persen = {f0(rv["sla"])}; neto {f0(rv["neto"])}.')
    for c in CE8:
        k_ = KT[t][c]
        w(f'- Kanal {c}: aset kontrak = {f0(k_["neto"])} × hari ÷ {DAYS[t]} = {f0(k_["ak"])}; diakui dari uang muka = min({f0(k_["lk0"])} + {f0(k_["um"])}; {f0(k_["neto"])}) = {f0(k_["diakui"])}; '
          f'liabilitas kontrak {f0(k_["lk"])}; dasar tagihan = {f0(k_["neto"])} − ({f0(k_["ak"])} − {f0(k_["ak0"])}) − {f0(k_["diakui"])} = {f0(k_["tagihan"])}; '
          f'dasar piutang = {f0(k_["tagihan"])} × (1 − {f2(PINT8[t][c])}) = {f0(k_["dasar"])}; '
          f'dasar PPN = ({f0(k_["tagihan"])} + {f0(k_["um"])}) × (1 − {f2(PINT8[t][c])}) = {f0(k_["dasar_ppn"])}.')
    w(f'- Penagihan ulang dinas (hanya unit ditagih) = {f0(DL[t][P1]["dinas"])} × {f2(DL[t][P1]["ptag"])} × ({f2(VP[t][P1]["tag"])} ÷ {f2(VP[t][P1]["kerja"])}) = {f0(c8["tagih_dinas"])}; penjualan internal = {f0(NETO8_C[t][C5])} × 0,2 = {f0(c8["internal"])}.')
    w(); w('**E8 — bahan, SDM bagian E8, pool, beban pokok (K-23..K-37)**'); w()
    for m in M:
        n = INV8[t][m]
        w(f'- {m}: pakai {f4(n["pakai"])}; target stok = {f4(n["pakai_n"])} × 15 ÷ {DAYS[t]} = {f4(n["target"])}; dibeli = max(0; {f4(n["pakai"])} + {f4(n["target"])} − {f4(n["su"])}) = {f4(n["beli"])} '
          f'@ {f0(n["harga"])} = {f0(n["beli_rp"])}; harga rata-rata = ({f0(n["sv"])} + {f0(n["beli_rp"])}) ÷ ({f4(n["su"])} + {f4(n["beli"])}) = {f2(n["avg"])}; saldo {f0(n["ev"])}.')
    w(f'- Kapitalisasi pengembangan = ({f0(SD[t]["TIDAK_LANGSUNG"]["tot"])} + {f0(SD[t]["STAF_PABRIK"]["tot"])}) × 0,45 × {f2(DV[t]["pk"])} = {f0(DV[t]["kap"])}; amortisasi {f0(DV[t]["amort"])}; saldo {f0(DV[t]["saldo"])}.')
    w('- Pool E8 (nilai bagian dasar): ' + '; '.join(f'{g} {f0(c8["pool"][g])}' for g in G8_) + '.')
    w(f'- Bagian bertarif: ' + ', '.join(f'{g} {f0(v)}' for g, v in c8['gerak'].items()) + f'; beban kapasitas menganggur E8 {f0(c8["idle"])}.')
    w(f'- Upah langsung = {f0(SD[t]["LANGSUNG"]["tot"])} × 0,45 × {f4(j["serap"])} = {f0(c8["upah_serap"])}; tenaga menganggur {f0(c8["bench"])}.')
    for p in P:
        d = DL[t][p]; co = CO8[t][p]
        w(f'- Beban pokok {p} = bahan {f0(d["bahan"])} + upah {f0(co["upah"])} + dinas {f0(d["dinas"])} + subkon {f0(d["sub"])} + lain {f0(d["lain"])} + overhead {f0(co["ovh"])} = {f0(co["hpp"])}.')
    w(f'- Beban pokok E8 = lini {f0(sum(CO8[t][p]["hpp"] for p in P))} + menganggur {f0(c8["idle"])} + tenaga menganggur {f0(c8["bench"])} + amortisasi {f0(DV[t]["amort"])} = {f0(c8["hpp"])}.')
    w(); w('**E10 — pelanggan dan pendapatan (K-211..K-216)**'); w()
    for oc in OC:
        e = E[t][oc]
        if not (e['neto'] or e['pel0'] or e['tagihan']): continue
        w(f'- {oc[0]} / {oc[1]}: ditagih = {f2(e["pel0"])} − {f2(e["churn"])} + {f2(e["baru"])} × porsi = {f2(e["tagih"])}; '
          f'paket tetap {f0(e["tetap"])}; pemakaian = {f2(e["tagih"])} × {f0(e["tag_pel"])} = {f0(e["pakai"])}; diskon {f0(e["diskon"])}; kredit SLA = {f0(e["menit"])} × tarif × ditagih = {f0(e["sla"])}; '
          f'kompensasi {f0(e["komp"])}; lisensi {f0(e["pdpt_lis"])}; pemeliharaan = {f0(e["lis0"])} × {f0(e["hl"])} × porsi ÷ 12 = {f0(e["pemel"])}; '
          f'perangkat {f0(e["pdpt_pr"])}; aktivasi = {f0(e["a0"])} ÷ umur = {f0(e["akt_pdpt"])}; realisasi bundel {f0(e["realis"])}; kedaluwarsa {f0(e["kedal"])}; '
          f'**neto {f0(e["neto"])}**.')
        w(f'  - Prabayar: diakui = berulang {f0(e["berulang"])} × {f2(e["pp"])} = {f0(e["diakui_mk"])}; target {f0(e["target"])}; kas di muka {f0(e["kas_mk"])}; saldo {f0(e["muka"])}. '
          f'Belum ditagih = pascabayar {f0(e["pasca"])} × hari ÷ {DAYS[t]} = {f0(e["blm"])}. Tagihan terbit {f0(e["tagihan"])}. Aset bundel {f0(e["bundel"])}; aktivasi ditangguhkan {f0(e["akt"])}; '
          f'aset komisi {f0(e["kom"])} (dikapitalisasi {f0(e["kom_kap"])}, amortisasi {f0(e["kom_am"])}); komisi perpanjangan {f0(e["kom_perp"])}; pungutan {f0(e["pung"])}.')
    w(); w('**E10 — perangkat, tenaga teknologi, pool, beban pokok (K-228..K-237)**'); w()
    for v in VV:
        n = DEV[t][v]
        w(f'- {v}: kebutuhan {f2(n["keb"])}, terdiri atas dijual {f2(n["jual"])}, dipasang {f2(n["pasang"])}; target {f4(n["target"])}; dibeli {f4(n["beli"])} @ {f0(n["harga"])}; '
          f'harga rata-rata {f2(n["avg"])}; beban pokok {f0(n["hpp"])}; pengadaan dipasang {f0(n["peng"])}; penyusutan = {f0(n["nb0"])} ÷ umur = {f0(n["peny"])}; nilai buku {f0(n["nb"])}.')
    tk = TK[t]
    w(f'- Tenaga teknologi = {f0(SD[t]["LANGSUNG"]["tot"])} × 0,55 = {f0(tk["biaya"])}; per jam = ÷ ({f0(tk["jop"])} + {f0(sum(tk["jf"].values()))}) = {f2(tk["rate"])}; '
      f'dikapitalisasi {f0(tk["kap_t"])}; beban riset {f0(tk["rd_t"])}; pool 1 {f0(tk["ops"])}. Rilis {f0(tk["rilis"])}; amortisasi PL = {f0(tk["siap0"])} ÷ 36 = {f0(tk["amort"])}.')
    w(f'- Utilisasi segmen: ' + '; '.join(f'{wn} {f0(c10["beban_w"][wn])} ÷ {f0(c10["kap_w"][wn])} = {f4(c10["util_w"][wn])}' for wn in W)
      + f'; faktor serap = min(1; {f4(c10["upen"])} ÷ 0,75) = {f4(c10["fs"])}; beban menganggur E10 {f0(c10["idle"])}.')
    w('- Pool E10: ' + '; '.join(f'{g} {f0(c10["pool"][g])}' for g in G10_) + '; bertarif ' + ', '.join(f'{g} {f0(v)}' for g, v in c10['gerak'].items()) + '.')
    for o in O:
        w(f'- Beban pokok langsung {o} = pemakaian {f0(BP[t][o]["pakai"])} + dukungan {f0(BP[t][o]["dukung"])} + overhead {f0(c10["ovh"][o])} + pungutan {f0(c10["pung_o"][o])} + garansi {f0(GR[t]["beban_o"][o])} = {f0(c10["hppl"][o])}.')
    w(f'- Beban pokok E10 = langsung {f0(sum(c10["hppl"].values()))} + perangkat {f0(c10["hpp_pr"])} + pasokan {f0(PAS[t]["biaya"])} + amortisasi PL {f0(tk["amort"])} + penyusutan perangkat {f0(c10["peny_pr"])} '
      f'+ menganggur {f0(c10["idle"])} + provisi merugi {f0(GR[t]["tambah"])} = {f0(c10["hpp"])}.')
    w(); w('**Laporan (K-100..K-103)**'); w()
    w(f'- Pendapatan bersih = neto E10 {f0(x["neto10"])} + neto E8 {f0(x["neto8"])} + penagihan ulang {f0(x["tagih_dinas"])} − internal {f0(x["internal"])} = **{f0(x["pend"])}**.')
    w(f'- Beban pokok = {f0(x["hpp10"])} + {f0(x["hpp8"])} − {f0(x["internal"])} = **{f0(x["hpp"])}**; laba kotor {f0(x["pend"] - x["hpp"])}.')
    w(f'- Beban penjualan = promosi {f0(x["promosi"])} + SDM JUAL {f0(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f0(x["peny_jual"])} + kerugian piutang {f0(x["bck"])} + engine {f0(x["jual_e"])} = **{f0(x["bj"])}**.')
    w(f'- Beban umum = 14 pos {f0(x["ga_tot"])} + SDM UMUM {f0(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f0(x["peny_umum"])} + imbalan {f0(x["imbal"])} + prepaid {f0(PP[t]["amort"])} + alokasi {f0(x["bersama"])} = **{f0(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f0(x["laba_lepas"])} + lain {f0(x["lainin"])} − provisi {f0(x["prov_b"])} − riset E10 {f0(TK[t]["rd_t"])} = **{f0(x["lain"])}**; laba usaha **{f0(x["ebit"])}**; '
      f'penyusutan total {f0(x["peny_tot"])}; EBITDA {f0(x["ebitda"])}.')
    w(f'- Keuangan = bunga KI {f0(x["bunga_ki"])} + RK {f0(x["bunga_rk"])} + sewa {f0(LS[t]["bunga"])} − bunga diterima {f0(x["pbunga"])} = {f0(x["keu"])}; laba sebelum pajak **{f0(x["lsp"])}**.')
    w(f'- PPh: PKP kumulatif {f0(x["pkp"])} × 22% = {f0(x["pph_ytd"])}; beban bulan ini {f0(x["pph"])}; tangguhan {f0(x["b_pt"])}; laba bersih **{f0(x["lb"])}**; OCI {f0(x["oci"])}.')
    w(f'- PPN keluaran {f0(x["ppn_k"])}; dasar non-bahan {f0(x["dasar_lain"])}; PPN masukan = ({f0(x["beli_net"])} + {f0(x["dasar_lain"])} + {f0(x["capex"])} + {f0(c10["peng"])}) × 0,11 × 0,9 = {f0(x["ppn_m"])}; '
      f'setoran {f0(x["setor"])}; saldo PPN {f0(x["ppn_akhir"])}. Utang PPh = {f0(x["pph_awal"])} + {f0(x["pph"])} − {f0(x["pph25"])} − {f0(x["pph29"])} = {f0(x["pph_akhir"])}.')
    w(f'- Piutang per kanal: ' + '; '.join(f'{c} {f0(x["piut"][c])}' for c in C) + '.')
    w(f'- Aset modal kerja {f0(x["mka"])}; liabilitas modal kerja {f0(x["mkl"])}.')
    w(f'- Arus kas operasi {f0(x["op"])}; investasi {f0(x["inv"])}; pendanaan sebelum RK {f0(x["fin0"])}; RK {f0(x["rv"])}; kas akhir {f0(x["kas0"])} + {f0(x["op"] + x["inv"] + x["fin"])} = **{f0(x["kas"])}**.')
    w(f'- Jumlah aset {f0(x["aset"])} = liabilitas {f0(x["liab"])} + ekuitas {f0(x["ek"])}.')
w()
w('## 4. Pemeriksaan')
w()
bad = [z for z in periksa() if z[2] != 0]
w(f'{len(periksa())} identitas (neraca seimbang, kas, mutasi stok dan saldo bahan/perangkat, liabilitas kontrak, pelanggan, saldo prabayar, '
  f'mutasi PPN, PPh, saldo laba, dasar PPN E8 dari dua sisi, isi tagihan K-222, aset pengembangan, PL, provisi, kontrol pool E8/E10, upah, jam, porsi bersama, pasokan = internal) bernilai nol: {"ya" if not bad else bad}. '
  'Neraca saldo yang disusun dari baris `AKUN:` berjumlah nol tiap bulan (lihat `tulis.py`).')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
