# Membangkitkan KUNCI.md PRD-66 dari hitung.py.
import sys
sys.path.insert(0, '/home/claude/skenario_prd66/kunci')
from hitung import *

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def f0(x): return f(x, 0)
def pc(x): return f"{float(F(x)) * 100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
Ls = []
def w(s=''): Ls.append(s)

w('# KUNCI PRD-66: pabrik rokok rekaan (kretek mesin, kretek lintingan tangan, rokok putih mesin)')
w()
w('Disusun dengan hitung tangan dari `KEBIJAKAN.md` PRD-66, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, '
  '`AKUN-TB.csv`, dan `masukan/*.csv` apa adanya (masukan dibuat penyusun workbook, tidak diubah). Tidak ada registry, rumus, mesin, paket, '
  'atau `tertutup/` yang dibaca. Skrip: `/home/claude/skenario_prd66/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (dokumen ini).')
w()
w('Angka ditampilkan dua desimal (titik ribuan, koma desimal). Hitungan memakai pecahan presisi penuh (K-01); hanya `kunci.csv` dibulatkan ke rupiah, '
  '`kunci_rinci.csv` enam desimal.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik rokok rekaan menengah dengan tiga produk: **kretek mesin** (12 batang/pak), **kretek lintingan tangan** (12 batang/pak, dilinting '
  'pekerja borongan), dan **rokok putih mesin** (16 batang/pak, tanpa cengkeh). Rokok dijual ke **distributor wilayah** (potongan 2%, bayar 21 hari) '
  'dan **grosir dan pengecer besar** (potongan 1%, bayar 14 hari, komisi 0,5%, listing Rp15 jt/bulan). Pabrik punya tiga stasiun berurutan: racik dan saus '
  '→ linting → kemas dan pita. Daun tembakau disimpan 150 hari lalu dimatangkan 90 hari di gudang sewaan (PSAK 116, mulai Januari), sehingga persediaan daun '
  'sangat besar. Pita cukai ditebus di muka; sebagian cukai ditunda 60 hari dengan jaminan bank. PPN dihitung dari harga jual eceran dengan tarif efektif 9,9%.')
w()
w('Horizon Januari–Maret 2027, semua bulan BP. Februari permintaan memuncak sehingga stasiun kemas dan pita melampaui jam shift dasar dan membuka satu '
  'shift cadangan. Upah naik 6% di Januari; inflasi 0,3% per bulan. Harga daun naik dari Rp70.000 ke Rp72.000/kg mulai Februari; harga kretek mesin ke grosir '
  'naik ke Rp14.000 di Maret. Mesin kemas tambahan dibeli Februari (Rp500 jt) dan siap pakai Maret. Kredit investasi cair Rp400 jt di Februari. THR dibayar Maret, '
  'dividen Rp600 jt di Maret. Kas tetap di atas kas minimum Rp1 miliar sehingga rekening koran tidak ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f0(v("L1.1.HARI_LIBUR", t))} | {f0(HK[t])} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.2f} |')
w()
w('### Penjualan (K-10..K-16a)')
w('| Produk | Kanal | Volume Jan / Feb / Mar (pak) | Harga/pak Jan / Feb / Mar | Retur |')
w('|---|---|---|---|---|')
for p in P:
    for c in C:
        w(f'| {p} | {c} | {" / ".join(f0(VOL[(p, c, t)]) for t in T)} | {" / ".join(f0(REV[(p, c, t)]["h"]) for t in T)} | {pc(v("L3.PRD66.RETUR_PAK", p=p, c=c))} |')
w()
w('| Produk | Batang/pak | HJE/batang → HJE/pak | Tarif cukai/batang → per pak | Nilai pita/pak (× 1,1 pajak rokok) | Pita rusak | Porsi lunas keluar | Tunda | NRV/pak |')
w('|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f0(ISIPAK[p])} | {f0(HJE[p] / ISIPAK[p])} → {f0(HJE[p])} | {f0(TARIFP[p] / ISIPAK[p])} → {f0(TARIFP[p])} | {f0(NPITA[p])} | '
      f'{pc(v("L3.PRD66.PITA_RUSAK", p=p))} | {pc(PKEL[p])} | {pc(v("L3.PRD66.TUNDA_PCT", p=p))} | {f0(v("L3.PRD66.NRV_PAK", p=p))} |')
w()
w('Tarif efektif PPN hasil tembakau 9,9% untuk ketiga produk; tarif PPN umum 11%; porsi kena PPN kedua kanal 100%. Hari tunda cukai 60, jaminan 1,5%/tahun, '
  'pengembalian pungutan barang musnah 50%. Hari pita 20/20/25. Ongkos kirim/pak: distributor 120, grosir 200. Promosi dasar Rp90 jt × indeks inflasi.')
w()
w('### Produksi (K-20..K-23)')
w('| Produk | Hari stok jadi | Afkir gudang | Susut racik | Reject linting | Reject kemas | Hari BDP | Luas |')
w('|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f0(HJADI[p])} | {pc(AFK[p])} | {pc(REJ[(p, S[0])])} | {pc(REJ[(p, S[1])])} | {pc(REJ[(p, S[2])])} | {f0(v("L3.PRD66.HARI_BDP", p=p))} | {f0(v("L2.E2.LUAS_PRODUK", p=p))} |')
w()
w('| Stasiun | Lini | Shift | Jam/shift | Henti | Basis upah | Shift cadangan |')
w('|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {f0(v("L3.PRD66.LINI_ST", s=s))} | {f0(v("L3.PRD66.SHIFT_ST", s=s))} | {f0(v("L3.PRD66.JAM_SHIFT_ST", s=s))} | {pc(v("L3.PRD66.HENTI_ST", s=s))} | '
      f'{txt("L3.PRD66.BASIS_UPAH_ST", s=s)} | {f0(v("L2.E2.SHIFT_CADANGAN", s=s))} |')
w()
w('Biaya shift cadangan kemas dasar Rp60 jt per shift per bulan. Kapasitas normal 85%. Tarif borongan linting tangan Rp55.000 per 1.000 batang. '
  'Jam mesin, jam orang, dan listrik per pak per stasiun mengikuti `isian.csv` (kretek lintingan tangan tanpa jam mesin dan listrik di linting).')
w()
w('### Resep dan bahan (K-24..K-27)')
w('| Produk | Daun kg/pak | Cengkeh kg/pak | Saus kg/pak | Kertas/pak | Kemasan/pak |')
w('|---|---|---|---|---|---|')
for p in P: w(f'| {p} | ' + ' | '.join(f'{float(RESEP[(p, m)]):.6g}' for m in M) + ' |')
w()
w('Daun = gram/batang × batang/pak × (1 − porsi cengkeh) ÷ 1.000; cengkeh = gram × batang × porsi ÷ 1.000. Basis pakai: daun, cengkeh, saus MASUK; '
  'kertas PROSES (unit keluar linting); kemasan BAGUS. Selisih pakai: daun 2,5%, cengkeh 1,5%.')
w()
w('| Bahan | Harga Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |')
w('|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {" / ".join(f0(BH[(m, t)]["h"]) for t in T)} | {f0(DIOB[m])} | {f(sa("L2.E2.STOK_UNIT", m=m))} | {f0(sa("L2.E2.SALDO_BAHAN", m=m))} |')
w()
w('### Lapis umum')
w('SDM (orang / gaji pokok + tunjangan dasar Des 2026): ' + '; '.join(
    f'{k} {f0(SD[(k, T[0])]["hc"])} orang × {f0(v("L1.9.GAJI_POKOK", k=k) + v("L1.9.TUNJANGAN", k=k))} (lembur {pc(v("L1.9.LEMBUR_PCT", k=k))})' for k in K) +
  '. THR bulan 3, bonus bulan 12 (faktor 1). BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Hari bayar gaji 5, BPJS 10, akrual 5.')
w()
w('Aset tetap: ' + '; '.join(f'{a} ({FA[(a, T[0])]["tuj"]}, umur {f0(FA[(a, T[0])]["umur"])} bln, harga {f0(sa("L1.11.HARGA", a=a))}, akum {f0(sa("L1.11.AKUM", a=a))})' for a in A) +
  '. Sewa gudang pematangan daun Rp20 jt/bulan di muka, 36 bulan, diskonto 12%. Prepaid baru Rp48 jt Januari (12 bulan). Kredit investasi 11%, angsuran Rp60 jt/bulan, '
  'cair Rp400 jt Februari; rekening koran 13,5%, plafon Rp5 miliar, kas minimum Rp1 miliar. Beban umum dasar: sewa kantor 10 jt, jasa profesional 25 jt, ATK 3 jt. '
  'PPh 22%, koreksi fiskal Rp5 jt/bulan, PPh 25 Rp60 jt/bulan. Pendapatan bunga Rp0,8 jt/bulan; pendapatan lain Rp3 jt Februari. Pesangon Rp12 jt Februari. '
  'Uang muka pemasok 300/300/450 jt.')
w()
w('## 3. Langkah hitung per bulan')
for t in T:
    D = DAYS[t]; x = R[t]; cap = CAP[t]; Xg = CO[('_', t)]
    w()
    w(f'### 3.{ti(t) + 1} {NB[t]} 2027 ({D} hari, {f0(HK[t])} hari kerja)')
    w()
    w('**Rencana barang jadi (K-23) dan alur stasiun (K-21a)**')
    w()
    w('| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus = awal × afkir | Produksi | Stok akhir |')
    w('|---|---|---|---|---|---|---|')
    for p in P:
        r_ = PR[(p, t)]
        w(f'| {p} | {f(r_["awal"])} | {f(r_["jual"])} | {f0(JUAL[(p, nxt(t))])} × {f0(HJADI[p])} ÷ {D} = {f(r_["target"])} | {f(r_["hapus"])} | '
          f'{f(r_["jual"])} + {f(r_["target"])} + {f(r_["hapus"])} − {f(r_["awal"])} = **{f(r_["prod"])}** | {f(r_["akhir"])} |')
    w()
    w('| Produk | Masuk racik (= produksi ÷ faktor hilir) | Keluar racik | Masuk linting | Keluar linting | Masuk kemas | Keluar kemas |')
    w('|---|---|---|---|---|---|---|')
    for p in P:
        r_ = PR[(p, t)]
        w(f'| {p} | {f(r_["prod"])} ÷ {float(r_["fh"][S[0]]):.8f} = {f(r_["uin"][S[0]])} | {f(r_["uout"][S[0]])} | {f(r_["uin"][S[1]])} | {f(r_["uout"][S[1]])} | '
          f'{f(r_["uin"][S[2]])} | {f(r_["uout"][S[2]])} |')
    w()
    w('**Jam, utilisasi, shift (K-20, K-22, K-22a, K-31)**')
    w()
    w('| Stasiun | Jam tersedia shift dasar | Jam satu shift | Jam mesin dibutuhkan | Utilisasi | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {f(cap["avail"][s])} | {f(cap["satu"][s])} | {f(cap["jms"][s])} | {float(cap["util"][s]):.6f} | {f0(cap["shift"][s])} | {f(cap["bshift"][s])} |')
    w()
    w(f'Utilisasi penentu = {float(cap["umax"]):.6f} ({cap["spen"]}); faktor serap = min(1; {float(cap["umax"]):.6f} ÷ 0,85) = **{float(cap["fs"]):.6f}**. '
      + ('Kekurangan jam kemas = ' + f(cap["jms"][S[2]] - cap["avail"][S[2]]) + ' jam → ⌈÷ ' + f(cap["satu"][S[2]]) + '⌉ = 1 shift; biaya = 1 × 60.000.000 × 1,06 = '
         + f(cap["bshift"][S[2]]) + '.' if cap["shift"][S[2]] else 'Jam kemas cukup; tidak ada shift dibuka.'))
    w()
    w('| Produk | Jam mesin | Jam orang |')
    w('|---|---|---|')
    for p in P: w(f'| {p} | {f(cap["jm_p"][p], 4)} | {f(cap["jo_p"][p], 4)} |')
    w()
    w('**Bahan (K-25..K-27)**')
    w()
    w('| Bahan | Pakai | Pakai bln berikut | Target = × hari ÷ hari kal. | Stok awal | Beli (sat.) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[(m, t)]
        w(f'| {m} | {f(b["use"])} | {f(b["use_n"])} | {f(b["target"])} | {f(b["sq"])} | {f(b["beli"])} | {f0(b["h"])} | {f(b["beli_rp"])} | {f(b["avg"], 4)} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    w('**SDM (K-51..K-58)**')
    w()
    w('| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah borongan + shift | THR | Bonus | BPJS | Total biaya SDM | Utang gaji | Utang BPJS |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        d = SD[(k, t)]
        w(f'| {k} | {f(d["dasar"])} | {f(d["gaji"])} | {f(d["harian"])} + {f(d["shiftc"])} | {f(d["thr"])} | {f(d["bon"])} | {f(d["bpjs"])} | {f(d["tot"])} | {f(d["ug"])} | {f(d["ub"])} |')
    w()
    w(f'Upah borongan = keluar linting kretek lintingan tangan {f(UV[t]["outl"][P[1]])} × 660 × 1,06 = **{f(UV[t]["tot"])}**, seluruhnya ke kretek lintingan tangan (tarif kedua produk mesin nol). '
      f'Tampilan saja: tarif rata-rata stasiun linting = Σ(keluar linting × tarif/pak) ÷ Σ keluar linting = {f(UV[t]["outl"][P[1]])} × 660 ÷ {f(sum(UV[t]["outl"].values()))} = '
      f'**{f(UV[t]["tst"], 6)}**/pak.')
    w()
    w('**Pool overhead (K-29..K-32)**')
    w()
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |')
    w('|---|---|---|---|---|---|')
    for g in G:
        w(f'| {g} | {f(Xg["pool"][g])} | {f(Xg["var"][g])} | {f(Xg["tet"][g])} | {f(Xg["serap"][g])} | {f(Xg["keg"][g])} |')
    w()
    w(f'Penyusutan pabrik = aset tetap PABRIK + aset hak guna = {f(Xg["peny_pabrik"])}. Jumlah jam mesin semua produk {f(Xg["jm_tot"], 4)}. '
      f'Beban kapasitas menganggur = Σ(tetap − terserap) = **{f(Xg["idle"])}**. Harga listrik proses = 1.450 × indeks = {f(Xg["hl"], 4)}/kWh.')
    w()
    w('**Biaya produk, barang jadi, pita, cukai, NRV (K-33..K-35e)**')
    w()
    w('| Produk | Bahan | Upah b1 + b2 + b3 | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP awal → akhir | Selesai | Biaya/pak | HPP | Afkir | Saldo jadi |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c = CO[(p, t)]; u = c['upah']
        w(f'| {p} | {f(c["bahan"])} | {f(u["b1"])} + {f(u["b2"])} + {f(u["b3"])} = {f(u["tot"])} | {f(c["en"])} | {f(sum(c["alok"].values()))} + {f(c["kegp"])} | '
          f'{f(c["biaya"])} | {f(c["wip0"])} → {f(c["wip1"])} | {f(c["sel"])} | ({f(c["fg0"])} + {f(c["sel"])}) ÷ {f(c["den"])} = {f(c["cpp"], 4)} | {f(c["hpp"])} | {f(c["afk"])} | {f(c["fg1"])} |')
    w()
    w('| Produk | Pita terpakai | Target pita | Stok pita awal | Ditebus | Nilai ditebus | Rata pita | Nilai terpakai | Saldo pita | Rata pungutan melekat | Beban cukai jual / keluar / hapus | Cukai melekat akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c = CO[(p, t)]
        w(f'| {p} | {f(c["tp"])} | {f(c["tgt"])} | {f(c["pq0"])} | {f(c["tebus"])} | {f(c["ntebus"])} | {f(c["avgp"], 4)} | {f(c["ntp"])} | {f(c["pv1"])} | '
          f'({f(c["cj0"])} + {f(c["ntp"])}) ÷ {f(c["den"])} = {f(c["rata"], 4)} | {f(c["bc_jual"])} / {f(c["bc_kel"])} / {f(c["bc_hapus"])} | {f(c["cj1"])} |')
    w()
    w('| Produk | Cukai timbul = (ditebus + jual × porsi keluar) × tarif/pak | Utang cukai = × tunda × 60 ÷ hari | Utang pajak rokok | Kebutuhan NRV = stok akhir × max(0; biaya + rata − NRV) | Beban NRV |')
    w('|---|---|---|---|---|---|')
    for p in P:
        c = CO[(p, t)]
        w(f'| {p} | {f(c["timbul"])} | {f(c["ucuk"])} | {f(c["upr"])} | {f(PR[(p, t)]["akhir"])} × max(0; {f(c["cpp"] + c["rata"] - v("L3.PRD66.NRV_PAK", p=p), 4)}) = {f(c["keb"])} | {f(c["bnrv"])} |')
    w()
    w(f'Beban jaminan = Σ(utang cukai + pajak rokok akhir) {f(x["ucuk"] + x["upr"])} × 1,5% ÷ 12 = **{f(x["jaminan"])}**.')
    w()
    w('**Pendapatan dan PPN hasil tembakau (K-10..K-16a, K-80)**')
    w()
    w('| Produk | Kanal | Kotor | Potongan | Retur | Neto | Dasar setara = vol × HJE × 9,9% ÷ 11% | Selisih |')
    w('|---|---|---|---|---|---|---|---|')
    for p in P:
        for c in C:
            r_ = REV[(p, c, t)]
            w(f'| {p} | {c} | {f(r_["kot"])} | {f(r_["pot"])} | {f(r_["ret"])} | {f(r_["neto"])} | {f(r_["setara"])} | {f(r_["sel"])} |')
    w()
    w(f'Pendapatan bersih = **{f(x["pend"])}**. PPN keluaran = Σ(neto + selisih) × 11% = {f(x["dasar_k"])} × 11% = **{f(x["ppn_k"])}**.')
    w()
    w('**Laba rugi (K-37, K-44, K-45, K-100)**')
    w()
    w(f'- Beban pokok = HPP produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + afkir {f(x["afk"])} + cukai {f(x["bcuk"])} + NRV {f(x["bnrv"])} = **{f(x["hpp"])}**')
    w(f'- Laba kotor = {f(x["pend"])} − {f(x["hpp"])} = **{f(x["pend"] - x["hpp"])}**')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[("JUAL", t)]["tot"])} '
      f'+ penyusutan JUAL {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[("UMUM", t)]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} '
      f'+ amortisasi prepaid {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = **{f(x["lain"])}**; laba usaha = **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**')
    w(f'- Beban keuangan = bunga kredit investasi {f(x["bunga_f"][FAS[0]])} + bunga rekening koran {f(x["bunga_f"][FAS[1]])} + bunga sewa {f(x["bunga_sewa"])} '
      f'+ jaminan {f(x["jaminan"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak = **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])} → PPh tahun berjalan × 22% = {f(x["pph_ytd"])}; beban pajak kini = **{f(x["pph"])}**; '
      f'laba bersih = **{f(x["lb"])}**')
    w()
    w('**Pajak dan modal kerja (K-81..K-96)**')
    w()
    w(f'- Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead pabrik tunai (pool 4–10 + kegiatan + energi) {f(x["ovh_tunai"])} + kirim + promosi + listing = **{f(x["dasar_lain"])}**')
    w(f'- PPN masukan = (beli bahan {f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 90% = **{f(x["ppn_m"])}**; setoran = {f(x["setor"])}; '
      f'saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}** (bertanda)')
    w(f'- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × 1,11 × {f0(v("L1.14.DSO", c=c))} ÷ {D} = {f(x["piut"][c])}' for c in C) +
      f'; cadangan {f(sum(x["ckpn"].values()))}')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + BDP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + pita {f(x["pers_pita"])} + cukai melekat {f(x["pers_cj"])} − NRV {f(x["cad_nrv"])} = **{f(x["pers"])}**')
    w(f'- Aset modal kerja = **{f(x["mka"])}** (piutang neto + persediaan + uang muka pemasok {f(x["ump"])} + prepaid {f(x["prepaid"])})')
    w(f'- Liabilitas modal kerja = utang bahan {f(x["ub"])} + utang lain {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} '
      f'+ bonus {f(x["bon"])} + imbalan {f(x["imb"])} + PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} + utang cukai {f(x["ucuk"])} + utang pajak rokok {f(x["upr"])} = **{f(x["mkl"])}**')
    w()
    w('**Arus kas dan neraca (K-71, K-102, K-103)**')
    w()
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − kenaikan aset MK ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liab MK ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**')
    w(f'- Investasi = − capex {f(x["capex"])} = **{f(x["inv"])}**')
    w(f'- Pendanaan sebelum revolver = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(x["pokok_sewa"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])} (minimum {f0(x["kasmin"])}) → revolver {f(x["rv"])}; kas akhir **{f(x["kas"])}**')
    w(f'- Aset = kas + MK aset + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**; '
      f'liabilitas = MK liab + pinjaman {f(sum(x["pin"].values()))} + liab. sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**; '
      f'ekuitas = modal {f(x["modal"])} + saldo laba {f(x["sl"])} = **{f(x["ek"])}**; selisih {f(x["aset"] - x["liab"] - x["ek"])}')
    w(f'- Pemeriksaan kas metode langsung (termasuk suku PPN hasil tembakau yang tidak ditagih {f(x["ppn_ht_tak_tagih"])}): selisih {f(x["kas"] - x["kas_langsung"])}')
w()
w('## 4. Baris AKUN di kunci.csv')
w()
w('Akun neraca: saldo akhir; akun laba rugi: kumulatif sejak Januari; debit positif, kredit negatif. `PERS_JADI` = barang jadi tanpa cukai + cukai melekat '
  '(selaras `tb_awal.csv`); `K18_PERS_PITA` = saldo pita; `PENYISIHAN_PERS` = − cadangan NRV. `UTANG_PPN` dan `UTANG_PPH` bruto (lawan `PPN_MASUK` dan `PPH25` kumulatif), '
  'sesuai KONTRAK butir 9. Akun laba rugi mengikuti tabel O.2 (biaya pabrik dicatat menurut sifat, lalu bagian yang dibebankan ke produksi dikeluarkan lewat `BIAYA_DISERAP`). '
  '`KAPITALISASI_BIAYA` nol dan tidak diberi baris. '
  '`SALDO_LABA` tidak diberi baris AKUN (lihat CATATAN-PENYUSUN).')
w()
w('| Bulan | Upah langsung | Energi proses | Overhead per produk | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |')
w('|---|---|---|---|---|---|')
kum = F(0)
for t in T:
    u_, e_, o_ = (sum(CO[(p, t)]['upah']['tot'] for p in P), sum(CO[(p, t)]['en'] for p in P), sum(CO[(p, t)]['ovh'] for p in P))
    kum -= u_ + e_ + o_
    w(f'| {t} | {f(u_)} | {f(e_)} | {f(o_)} | {f(u_ + e_ + o_)} | {f(kum)} |')
w()
w('Hubungan kontrol (O.2), lulus tiap bulan dengan presisi penuh: jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(Ls) + '\n')
print('KUNCI.md', len(Ls), 'baris')
