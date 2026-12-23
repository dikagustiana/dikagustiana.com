"""K4: engine E4 kohort biologis + lapis 3 PRD-06 dan PRD-07. Tanpa angka bisnis.
Keluaran: registry-L2-E4.csv, registry-L3-PRD-06.csv, registry-L3-PRD-07.csv, akun-tambahan-K4.csv, PETA-PRD-06/07.csv."""
import csv, json, os, re

BP = "/home/claude/kerja/bp"; PETA = "/home/claude/kerja/peta"; SPEC = "/home/claude/kerja/spec56.json"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = {}

def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
    BARU[kunci] = AKUN[kunci]

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

# akun yang sudah ada dibaca dari berkas usulan (tidak diubah); yang baru ditulis ke akun-tambahan-K4.csv
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = a
for k, n, j in [
    ("ASET_BIO_BIAYA", "Aset biologis – biaya perolehan dan akumulasi", "aset"),
    ("ASET_BIO_NW", "Aset biologis – penyesuaian nilai wajar", "aset"),
    ("PERS_PANEN", "Persediaan hasil ternak dan hasil panen", "aset"),
    ("UTANG_PLASMA", "Utang plasma kemitraan", "liabilitas"),
    ("UNTUNG_NW", "Keuntungan (kerugian) nilai wajar aset biologis", "pendapatan"),
    ("BEBAN_DEPLESI", "Beban pokok – kematian dan deplesi ternak", "beban"),
    ("SUSUT_PERS", "Beban pokok – susut persediaan hasil ternak", "beban"),
    ("OVH_T_LISTRIK", "Overhead peternakan – listrik dan air kandang", "beban"),
    ("OVH_T_PEML_KDG", "Overhead peternakan – pemeliharaan kandang dan peralatan", "beban"),
    ("OVH_T_SANITASI", "Overhead peternakan – sanitasi, biosekuriti, dan limbah", "beban"),
    ("OVH_T_RT_FARM", "Overhead peternakan – rumah tangga dan keamanan farm", "beban"),
    ("OVH_T_LAB_KESEHATAN", "Overhead peternakan – laboratorium dan diagnostik kesehatan hewan", "beban"),
    ("OVH_T_ASURANSI_TERNAK", "Overhead peternakan – asuransi ternak dan kandang", "beban")]:
    A(k, n, 2, j)

IFK = [("PDPT_NETO","Pendapatan bersih per kanal","Net revenue by channel","Rp","SUBTOTAL","c"),
    ("DASAR_PIUTANG","Dasar tagihan per kanal","Billing base by channel","Rp","SUBTOTAL","c"),
    ("PDPT_SAMPINGAN","Pendapatan produk sampingan tunai","Cash by-product revenue","Rp","SUBTOTAL","-"),
    ("VOL_JUAL","Unit terjual per kanal","Units sold by channel","unit","KUANTITAS","c"),
    ("HPP","Beban pokok penjualan total","Total cost of revenue","Rp","SUBTOTAL","-"),
    ("HPP_VAR","Bagian variabel beban pokok","Variable part of COGS","Rp","SUBTOTAL","-"),
    ("BELI","Pembelian bahan atau barang dagang","Material or merchandise purchases","Rp","SUBTOTAL","-"),
    ("SALDO_PERSEDIAAN","Saldo persediaan","Inventory balance","Rp","SUBTOTAL","-"),
    ("ASET_OPS_LAIN","Aset operasi lain dari engine","Other operating assets","Rp","SUBTOTAL","-"),
    ("LIAB_OPS_LAIN","Liabilitas operasi lain dari engine","Other operating liabilities","Rp","SUBTOTAL","-"),
    ("PL_LAIN","Laba rugi lain dari engine","Other engine profit or loss","Rp","SUBTOTAL","-"),
    ("UPAH_VARIABEL","Upah harian dan borongan dari operasi","Variable wages from operations","Rp","SUBTOTAL","-"),
    ("HC_BUTUH","Kebutuhan operator","Operator requirement","orang","KUANTITAS","-"),
    ("HC_HARIAN","Pekerja harian dan borongan","Daily and piece workers","orang","KUANTITAS","-"),
    ("OVH_TUNAI","Overhead tunai","Cash overhead","Rp","SUBTOTAL","-"),
    ("BEBAN_JUAL_ENGINE","Beban penjualan khusus engine","Engine-specific selling expenses","Rp","SUBTOTAL","-")]
def ekspor_if(T, E, peta):
    for k,n,e,sat,ars,dim in IFK:
        R(T,f"{E}.IF_{k}",0,"Ekspor: "+n.lower(),"Export: "+e.lower(),sat,"RUMUS",ars,peta[k],dim=dim,fsli=("Antarmuka" if sat=="Rp" else ""))

# ======================= ENGINE E4 =======================
T = "L2-E4"; E = "L2.E4"
POOLS = [("LISTRIK","Listrik dan air kandang","Barn electricity and water","SEMI","JAM_MESIN","EXP E-B"),
    ("PEML_KDG","Pemeliharaan kandang dan peralatan","Barn and equipment maintenance","TETAP","LUAS","FA FA-E"),
    ("SANITASI","Sanitasi, biosekuriti, dan limbah","Sanitation, biosecurity, and waste","SEMI","JAM_MESIN","PRD PR-F"),
    ("RT_FARM","Rumah tangga dan keamanan farm","Farm housekeeping and security","TETAP","JAM_ORANG","EXP E-E"),
    ("LAB_KESEHATAN","Laboratorium dan diagnostik kesehatan hewan","Animal health laboratory and diagnostics","TETAP","VOL_OUTPUT","PRD PR-F"),
    ("ASURANSI_TERNAK","Asuransi ternak dan kandang","Livestock and barn insurance","TETAP","JAM_MESIN","ACR A")]
pool_ids = ["SDM_TL","STAF","PENY"] + [k for k,*_ in POOLS]

ekspor_if(T, E, {
 "PDPT_NETO": f"JUMLAH_p({E}.PDPT_NETO[p,c])", "DASAR_PIUTANG": f"JUMLAH_p({E}.PDPT_NETO[p,c])",
 "PDPT_SAMPINGAN": f"JUMLAH_h({E}.PDPT_AFKIR[h])", "VOL_JUAL": f"JUMLAH_p({E}.VOL_JUAL_BP[p,c])",
 "HPP": f"JUMLAH_p({E}.HPP[p]) + {E}.IDLE + {E}.VARIANS + JUMLAH_h({E}.KEMATIAN_RP[h]) + JUMLAH_p({E}.SUSUT_RP[p])",
 "HPP_VAR": f"JUMLAH_p({E}.HPP_VAR[p])",
 "BELI": f"JUMLAH_m({E}.BELI_RP[m]) + JUMLAH_h({E}.BELI_MASUK[h])",
 "SALDO_PERSEDIAAN": f"JUMLAH_m({E}.SALDO_BAHAN[m]) + JUMLAH_p({E}.SALDO_HASIL[p])",
 "ASET_OPS_LAIN": f"JUMLAH_h({E}.BIO_BIAYA[h] + {E}.ADJ_NW[h])", "LIAB_OPS_LAIN": f"{E}.UTANG_PLASMA",
 "PL_LAIN": f"JUMLAH_h({E}.UBAH_NW[h])", "UPAH_VARIABEL": f"{E}.UPAH_VARIABEL",
 "HC_BUTUH": f"JUMLAH_s({E}.HC_KANDANG[s])", "HC_HARIAN": f"{E}.HC_HARIAN",
 "OVH_TUNAI": f"{E}.POOL_TUNAI", "BEBAN_JUAL_ENGINE": f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c])"})

# ---- bagian 2: kapasitas dan populasi
R(T,f"{E}.KOHORT",2,"Kohort biologis","Biological cohort","daftar","DIMENSI","TEKS",dim="h",langkah="PRD PR-A",cat="Tiap kohort adalah flok atau kelompok ternak yang masuk bersama dan dilacak sampai keluar; urutan anggota mengikuti urutan masuk")
R(T,f"{E}.KANDANG",2,"Kandang atau pen","Barn or pen","daftar","DIMENSI","TEKS",dim="s",langkah="PRD PR-G",cat="Kelas kandang menurut fase pemeliharaan")
R(T,f"{E}.KANDANG_H",2,"Kandang tempat kohort","Barn housing the cohort","teks","ASUMSI","TEKS",dim="h",langkah="PRD PR-G",cat="Anggota dimensi kandang; diubah pada bulan kohort pindah kandang")
R(T,f"{E}.JML_KANDANG",2,"Jumlah kandang atau pen","Number of barns or pens","unit","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-G")
R(T,f"{E}.KAP_EKOR",2,"Kapasitas ekor per kandang","Head capacity per barn","ekor/kandang","ASUMSI","TARIF",dim="s",langkah="PRD PR-G",src="Spesifikasi kandang")
R(T,f"{E}.HARI_KOSONG",2,"Hari kandang kosong dan sanitasi","Barn empty and sanitation days","hari","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-G",src="Jadwal istirahat kandang")
R(T,f"{E}.KAP_EKOR_HARI",2,"Kapasitas ekor-hari per bulan","Monthly head-day capacity","ekor-hari","RUMUS","KUANTITAS",f"{E}.JML_KANDANG[s] * {E}.KAP_EKOR[s] * (L1.1.HARI_KAL - {E}.HARI_KOSONG[s])",dim="s")
R(T,f"{E}.EKOR_HARI_S",2,"Ekor-hari terisi per kandang","Occupied head-days by barn","ekor-hari","RUMUS","KUANTITAS",f"JUMLAH_h({E}.EKOR_HARI[h: {E}.KANDANG_H=s])",dim="s")
R(T,f"{E}.UTILISASI",2,"Utilisasi kandang","Barn utilisation","%","RUMUS","TARIF",f"{E}.EKOR_HARI_S[s] / {E}.KAP_EKOR_HARI[s]",dim="s")
R(T,f"{E}.UTIL_RATA",2,"Utilisasi kandang rata-rata","Average barn utilisation","%","RUMUS","TARIF",f"JUMLAH_s({E}.EKOR_HARI_S[s]) / JUMLAH_s({E}.KAP_EKOR_HARI[s])")
R(T,f"{E}.CEK_KAP",2,"Cek kapasitas kandang","Barn capacity check","ekor-hari","CEK","MEMO",f"MIN(L1.0.NOL, {E}.KAP_EKOR_HARI[s] - {E}.EKOR_HARI_S[s])",dim="s",cat="Negatif berarti populasi melebihi kapasitas kandang")
R(T,f"{E}.ORANG_PER_KANDANG",2,"Anak kandang per kandang","Barn workers per barn","orang","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-A; PAY P-A")
R(T,f"{E}.HC_KANDANG",2,"Kebutuhan anak kandang","Barn worker requirement","orang","RUMUS","KUANTITAS",f"{E}.JML_KANDANG[s] * {E}.ORANG_PER_KANDANG[s]",dim="s")
R(T,f"{E}.HC_HARIAN",2,"Pekerja harian dan borongan","Daily and piece workers","orang","ASUMSI","KUANTITAS",langkah="PAY P-C")
R(T,f"{E}.JAM_ORANG_HARI",2,"Jam kerja per orang per hari","Working hours per person-day","jam","ASUMSI","KUANTITAS",dim="s",langkah="PAY P-B")
R(T,f"{E}.JAM_ORANG_EKOR_HARI",2,"Jam orang per ekor-hari","Labour hours per head-day","jam/ekor-hari","ASUMSI","TARIF",dim="h",langkah="PRD PR-H; PAY P-B")
R(T,f"{E}.JAM_ORANG_H",2,"Jam orang per kohort","Labour hours by cohort","jam","RUMUS","KUANTITAS",f"{E}.EKOR_HARI[h] * {E}.JAM_ORANG_EKOR_HARI[h]",dim="h")
R(T,f"{E}.JAM_ORANG_S",2,"Jam orang dibutuhkan per kandang","Labour hours required by barn","jam","RUMUS","KUANTITAS",f"JUMLAH_h({E}.JAM_ORANG_H[h: {E}.KANDANG_H=s])",dim="s")
R(T,f"{E}.JAM_ORANG_TERSEDIA",2,"Jam orang tersedia dari anak kandang bulanan","Labour hours available from monthly staff","jam","RUMUS","KUANTITAS",f"{E}.HC_KANDANG[s] * {E}.JAM_ORANG_HARI[s] * L1.1.HARI_KERJA",dim="s")
R(T,f"{E}.JAM_KURANG",2,"Jam orang kurang dibayar harian","Labour hours bought at daily rate","jam","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.JAM_ORANG_S[s] - {E}.JAM_ORANG_TERSEDIA[s])",dim="s",cat="Kekurangan jam karena hari libur ditutup pekerja harian")

R(T,f"{E}.MASUK",2,"Ekor masuk kohort","Head placed into cohort","ekor","ASUMSI","KUANTITAS",dim="h",langkah="PRD PR-A",src="Dokumen penerimaan ternak")
R(T,f"{E}.MATI_TIBA_PCT",2,"Ekor mati saat tiba","Dead on arrival rate","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-F",src="Berita acara penerimaan")
R(T,f"{E}.MORT_PCT",2,"Mortalitas bulanan","Monthly mortality rate","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-F",src="Lembar mortalitas harian")
R(T,f"{E}.CULL_PCT",2,"Culling bulanan","Monthly culling rate","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-F",src="Lembar mortalitas harian")
R(T,f"{E}.PORSI_PANEN",2,"Porsi populasi hidup dipanen atau diafkir","Share of live head harvested or culled out","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-A",cat="Diisi per bulan menurut jadwal panen atau afkir; kosong pada bulan tanpa panen")
R(T,f"{E}.PORSI_BULAN",2,"Porsi bulan untuk ekor masuk atau keluar","Share of month for head entering or leaving","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-G",cat="Dari catatan harian; mendekati titik tengah bulan bila arus merata")
R(T,f"{E}.MASUK_BERSIH",2,"Ekor masuk hidup","Head placed alive","ekor","RUMUS","KUANTITAS",f"{E}.MASUK[h] * (L1.0.SATU - {E}.MATI_TIBA_PCT[h])",dim="h")
R(T,f"{E}.TERSEDIA",2,"Ekor tersedia awal bulan setelah masuk","Head available after placement","ekor","RUMUS","KUANTITAS",f"AWAL({E}.POP[h]) + {E}.MASUK_BERSIH[h]",dim="h")
R(T,f"{E}.MATI",2,"Ekor mati","Head dead","ekor","RUMUS","KUANTITAS",f"{E}.MASUK[h] * {E}.MATI_TIBA_PCT[h] + {E}.TERSEDIA[h] * {E}.MORT_PCT[h]",dim="h")
R(T,f"{E}.CULL",2,"Ekor di-culling","Head culled","ekor","RUMUS","KUANTITAS",f"{E}.TERSEDIA[h] * {E}.CULL_PCT[h]",dim="h")
R(T,f"{E}.SISA_HIDUP",2,"Ekor hidup sebelum panen","Live head before harvest","ekor","RUMUS","KUANTITAS",f"{E}.TERSEDIA[h] * (L1.0.SATU - {E}.MORT_PCT[h] - {E}.CULL_PCT[h])",dim="h")
R(T,f"{E}.PANEN",2,"Ekor dipanen atau diafkir","Head harvested or culled out","ekor","RUMUS","KUANTITAS",f"{E}.SISA_HIDUP[h] * {E}.PORSI_PANEN[h]",dim="h")
R(T,f"{E}.POP",2,"Populasi hidup akhir bulan","Closing live population","ekor","RUMUS","KUANTITAS",f"AWAL({E}.POP[h]) + {E}.MASUK[h] - {E}.MATI[h] - {E}.CULL[h] - {E}.PANEN[h]",dim="h")
R(T,f"{E}.EKOR_HARI",2,"Ekor-hari terisi","Occupied head-days","ekor-hari","RUMUS","KUANTITAS",f"(AWAL({E}.POP[h]) + ({E}.MASUK[h] - {E}.MATI[h] - {E}.CULL[h] - {E}.PANEN[h]) * {E}.PORSI_BULAN[h]) * L1.1.HARI_KAL",dim="h")
R(T,f"{E}.PORSI_PRODUKTIF",2,"Porsi ekor produktif","Productive share of head","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-G",cat="Porsi ekor yang sedang bertelur atau laktasi; kosong untuk kohort penggemukan")
R(T,f"{E}.EKOR_HARI_PROD",2,"Ekor-hari produktif","Productive head-days","ekor-hari","RUMUS","KUANTITAS",f"{E}.EKOR_HARI[h] * {E}.PORSI_PRODUKTIF[h]",dim="h")
R(T,f"{E}.MASUK_KUM",2,"Ekor masuk kumulatif","Cumulative head placed","ekor","RUMUS","KUANTITAS",f"AWAL({E}.MASUK_KUM[h]) + {E}.MASUK[h]",dim="h")
R(T,f"{E}.KELUAR_KUM",2,"Ekor mati dan culling kumulatif","Cumulative deaths and culls","ekor","RUMUS","KUANTITAS",f"AWAL({E}.KELUAR_KUM[h]) + {E}.MATI[h] + {E}.CULL[h]",dim="h")
R(T,f"{E}.DEPLESI_KUM",2,"Deplesi kumulatif","Cumulative depletion","%","RUMUS","TARIF",f"{E}.KELUAR_KUM[h] / {E}.MASUK_KUM[h]",dim="h")
R(T,f"{E}.UMUR_MASUK",2,"Umur saat masuk","Age at placement","hari","ASUMSI","KUANTITAS",dim="h",langkah="PRD PR-A")
R(T,f"{E}.UMUR",2,"Umur kohort akhir bulan","Cohort age at month end","hari","RUMUS","KUANTITAS",f"JIKA(SAMA({E}.MASUK[h], L1.0.NOL), AWAL({E}.UMUR[h]) + L1.1.HARI_KAL, {E}.UMUR_MASUK[h] + L1.1.HARI_KAL * {E}.PORSI_BULAN[h])",dim="h")
R(T,f"{E}.BOBOT_MASUK",2,"Bobot per ekor saat masuk","Weight per head at placement","kg/ekor","ASUMSI","TARIF",dim="h",langkah="PRD PR-A",src="Timbangan penerimaan")
R(T,f"{E}.ADG",2,"Pertambahan bobot harian","Average daily gain","kg/hari","ASUMSI","TARIF",dim="h",langkah="PRD PR-E",src="Timbang sampel dan standar strain")
R(T,f"{E}.BOBOT",2,"Bobot rata-rata per ekor akhir bulan","Average weight per head at month end","kg/ekor","RUMUS","TARIF",f"JIKA(SAMA({E}.MASUK[h], L1.0.NOL), AWAL({E}.BOBOT[h]) + {E}.ADG[h] * L1.1.HARI_KAL, {E}.BOBOT_MASUK[h] + {E}.ADG[h] * L1.1.HARI_KAL * {E}.PORSI_BULAN[h])",dim="h")
R(T,f"{E}.KG_HIDUP",2,"Bobot hidup populasi","Live weight of population","kg","RUMUS","KUANTITAS",f"{E}.POP[h] * {E}.BOBOT[h]",dim="h")
R(T,f"{E}.KG_MASUK",2,"Bobot hidup masuk","Live weight placed","kg","RUMUS","KUANTITAS",f"{E}.MASUK[h] * {E}.BOBOT_MASUK[h]",dim="h")
R(T,f"{E}.PANEN_KG",2,"Bobot hidup dipanen atau diafkir","Live weight harvested or culled out","kg","RUMUS","KUANTITAS",f"{E}.PANEN[h] * {E}.BOBOT[h]",dim="h")
R(T,f"{E}.PERTAMBAHAN_KG",2,"Pertambahan bobot kohort","Cohort weight gain","kg","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.KG_HIDUP[h] + {E}.PANEN_KG[h] - AWAL({E}.KG_HIDUP[h]) - {E}.KG_MASUK[h])",dim="h",cat="Bobot ekor mati tidak dikurangkan; dasar FCR bagi kohort tumbuh")
R(T,f"{E}.HASIL_EKOR_HARI",2,"Hasil per ekor produktif per hari","Yield per productive head-day","unit/ekor-hari","ASUMSI","TARIF",dim="h",langkah="PRD PR-E",src="Catatan produksi harian",cat="Butir telur atau liter susu; HDP bagi petelur")
R(T,f"{E}.BERAT_HASIL",2,"Berat per unit hasil","Weight per unit of yield","kg/unit","ASUMSI","TARIF",dim="h",langkah="PRD PR-E")
R(T,f"{E}.HASIL_UNIT",2,"Hasil berulang per bulan","Recurring yield per month","unit","RUMUS","KUANTITAS",f"{E}.EKOR_HARI_PROD[h] * {E}.HASIL_EKOR_HARI[h] * (L1.0.SATU + L1.17.SKEN_VOL)",dim="h")
R(T,f"{E}.HASIL_KG",2,"Hasil berulang dalam kg","Recurring yield in kg","kg","RUMUS","KUANTITAS",f"{E}.HASIL_UNIT[h] * {E}.BERAT_HASIL[h]",dim="h")
R(T,f"{E}.HASIL_KG_KUM",2,"Hasil berulang kumulatif","Cumulative recurring yield","kg","RUMUS","KUANTITAS",f"AWAL({E}.HASIL_KG_KUM[h]) + {E}.HASIL_KG[h]",dim="h")
R(T,f"{E}.KG_OUT",2,"Keluaran kohort dalam kg","Cohort output in kg","kg","RUMUS","KUANTITAS",f"{E}.HASIL_KG[h] + {E}.PANEN_KG[h]",dim="h")
R(T,f"{E}.LUAS_H",2,"Luas kandang per kohort","Barn floor area by cohort","m²","ASUMSI","KUANTITAS",dim="h",langkah="PRD PR-B")

# ---- bagian 5: pakan, OVK, dan bahan
R(T,f"{E}.BAHAN",5,"Pakan, OVK, dan bahan pemeliharaan","Feed, medicines, and husbandry materials","daftar","DIMENSI","TEKS",dim="m",langkah="PRD PR-B")
R(T,f"{E}.KONS_EKOR_HARI",5,"Pemakaian per ekor-hari","Usage per head-day","satuan/ekor-hari","ASUMSI","TARIF",dim="h,m",langkah="PRD PR-B",src="Lembar harian kandang")
R(T,f"{E}.DOSIS_MASUK",5,"Pemakaian sekali per ekor masuk","Single-dose usage per head placed","satuan/ekor","ASUMSI","TARIF",dim="h,m",langkah="PRD PR-B",src="Catatan vaksinasi dan karantina")
R(T,f"{E}.SELISIH_PAKAI",5,"Selisih pemakaian (tumpah, sisa)","Usage variance (spill, leftovers)","%","ASUMSI","TARIF",dim="m",langkah="PRD PR-D",src="Kartu stok")
R(T,f"{E}.PAKAI_STD",5,"Pemakaian standar","Standard usage","satuan","RUMUS","KUANTITAS",f"{E}.EKOR_HARI[h] * {E}.KONS_EKOR_HARI[h,m] + {E}.MASUK[h] * {E}.DOSIS_MASUK[h,m]",dim="h,m")
R(T,f"{E}.PAKAI",5,"Pemakaian rencana","Planned usage","satuan","RUMUS","KUANTITAS",f"{E}.PAKAI_STD[h,m] * (L1.0.SATU + {E}.SELISIH_PAKAI[m])",dim="h,m")
R(T,f"{E}.PAKAI_M",5,"Pemakaian per bahan","Usage by material","satuan","RUMUS","KUANTITAS",f"JUMLAH_h({E}.PAKAI[h,m])",dim="m")
R(T,f"{E}.HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/satuan","ASUMSI","TARIF",dim="m",langkah="P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
R(T,f"{E}.HARGA_USD",5,"Harga beli USD","USD purchase price","USD/satuan","ASUMSI","TARIF",dim="m",langkah="P2P G")
R(T,f"{E}.HARGA_BAHAN",5,"Harga bahan setelah kurs dan skenario","Material price","Rp/satuan","RUMUS","TARIF",f"({E}.HARGA_LOKAL[m] + {E}.HARGA_USD[m] * L1.1.KURS) * (L1.0.SATU + L1.17.SKEN_BAHAN)",dim="m")
R(T,f"{E}.DIO_BAHAN",5,"Hari stok bahan","Material stock days","hari","ASUMSI","KUANTITAS",dim="m",langkah="P2P A; INV I-C")
R(T,f"{E}.STOK_TARGET",5,"Stok bahan target akhir bulan","Target closing material stock","satuan","RUMUS","KUANTITAS",f"BERIKUT({E}.PAKAI_M[m]) * {E}.DIO_BAHAN[m] / L1.1.HARI_KAL",dim="m")
R(T,f"{E}.BELI_UNIT",5,"Pembelian bahan","Material purchases","satuan","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.PAKAI_M[m] + {E}.STOK_TARGET[m] - AWAL({E}.STOK_UNIT[m]))",dim="m")
R(T,f"{E}.STOK_UNIT",5,"Stok bahan akhir","Closing material stock","satuan","RUMUS","KUANTITAS",f"AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {E}.PAKAI_M[m]",dim="m")
R(T,f"{E}.BELI_RP",5,"Nilai pembelian bahan","Purchase value","Rp","RUMUS","ARUS",f"{E}.BELI_UNIT[m] * {E}.HARGA_BAHAN[m]",dim="m",langkah="P2P D",fsli="Persediaan bahan",akun="PERS_BAHAN")
R(T,f"{E}.HARGA_RATA",5,"Harga rata-rata tertimbang","Weighted average cost","Rp/satuan","RUMUS","TARIF",f"(AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m]) / (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m])",dim="m")
R(T,f"{E}.PAKAI_RP",5,"Nilai bahan dipakai","Material consumed","Rp","RUMUS","ARUS",f"{E}.PAKAI_M[m] * {E}.HARGA_RATA[m]",dim="m",fsli="Persediaan bahan ke aset biologis dan biaya hasil",akun="PERS_BAHAN")
R(T,f"{E}.SALDO_BAHAN",5,"Saldo persediaan bahan","Material inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m] - {E}.PAKAI_RP[m]",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN")
R(T,f"{E}.CEK_MUTASI_BAHAN",5,"Cek saldo bahan = unit × harga rata-rata","Material roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_BAHAN[m] - {E}.STOK_UNIT[m] * {E}.HARGA_RATA[m]",dim="m")
R(T,f"{E}.PAKAI_GL",5,"Pemakaian bahan menurut GL","Material usage per GL","Rp","AKTUAL","ARUS",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN",src="Kartu stok dan GL")
R(T,f"{E}.CEK_PAKAI_GL",5,"Cek pemakaian kartu vs GL per bahan","Usage card vs GL check","Rp","CEK","MEMO",f"{E}.PAKAI_RP[m] - {E}.PAKAI_GL[m]",dim="m",cat="Hanya bulan AKTUAL")
R(T,f"{E}.BIAYA_BAHAN",5,"Biaya bahan per kohort","Material cost by cohort","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI[h,m] * {E}.HARGA_RATA[m]",dim="h,m",sifat="VAR",fsli="Biaya kohort – pakan dan OVK")

# ---- bagian 4: pool overhead peternakan dan alokasi
R(T,f"{E}.POOL",4,"Pool biaya peternakan","Farm cost pool","daftar","DIMENSI","TEKS",dim="g",langkah="PRD PR-H")
R(T,f"{E}.POOL_SDM_TL",4,"Upah tidak langsung","Indirect labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead peternakan")
R(T,f"{E}.POOL_STAF",4,"Gaji staf farm","Farm staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead peternakan")
R(T,f"{E}.POOL_PENY",4,"Penyusutan kandang dan peralatan","Barn and equipment depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="LUAS",langkah="FA FA-D",fsli="Overhead peternakan")
for k,n,en,sf,bs,lk in POOLS:
    A_ = "OVH_T_" + k
    R(T,f"{E}.POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    R(T,f"{E}.POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="LISTRIK" else ""),sifat=sf,basis=bs,langkah=lk,fsli="Overhead peternakan",akun=A_)
R(T,f"{E}.POOL_NILAI",4,"Nilai pool","Pool value","Rp","RUMUS","SUBTOTAL","SUSUN_g("+", ".join(f"{E}.POOL_{k}" for k in pool_ids)+")",dim="g",fsli="Overhead peternakan",cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya. Basis JAM_MESIN dibaca sebagai ekor-hari terisi")
R(T,f"{E}.POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","RUMUS","SUBTOTAL"," + ".join(f"{E}.POOL_{k}" for k,*_ in POOLS),fsli="Overhead peternakan")
R(T,f"{E}.POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","ASUMSI","TARIF",dim="g",langkah="PRD PR-H",cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap ekor-hari untuk SEMI")
R(T,f"{E}.POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]",dim="g",fsli="Overhead peternakan")
R(T,f"{E}.POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]",dim="g",fsli="Overhead peternakan")
R(T,f"{E}.KAP_NORMAL",4,"Utilisasi kandang normal","Normal barn utilisation","%","ASUMSI","TARIF",langkah="PRD PR-G",cat="Dasar pembebanan overhead tetap ke kohort")
R(T,f"{E}.FAKTOR_SERAP",4,"Faktor serap overhead tetap","Fixed overhead absorption factor","x","RUMUS","TARIF",f"MIN(L1.0.SATU, {E}.UTIL_RATA / {E}.KAP_NORMAL)")
R(T,f"{E}.TETAP_DISERAP",4,"Overhead tetap diserap kohort","Fixed overhead absorbed","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP",dim="g",fsli="Overhead peternakan")
R(T,f"{E}.IDLE",4,"Beban kapasitas menganggur","Idle capacity cost","Rp","RUMUS","ARUS",f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])",sifat="TETAP",fsli="Beban pokok – kapasitas menganggur",akun="IDLE",cat="Langsung ke beban pokok, tidak ke aset biologis")
R(T,f"{E}.DRIVER_KOHORT",4,"Driver alokasi per kohort","Allocation driver by cohort","sesuai basis","RUMUS","KUANTITAS",f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.JAM_ORANG_H[h], {E}.EKOR_HARI[h], {E}.KG_OUT[h], {E}.LUAS_H[h])",dim="g,h",cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber; JAM_MESIN diwakili ekor-hari terisi")
R(T,f"{E}.ALOKASI",4,"Alokasi pool ke kohort","Pool allocated to cohort","Rp","RUMUS","SUBTOTAL",f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_KOHORT[g,h] / JUMLAH_h({E}.DRIVER_KOHORT[g,h])",dim="g,h",fsli="Overhead peternakan")
R(T,f"{E}.OVH_H",4,"Overhead per kohort","Overhead by cohort","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.ALOKASI[g,h])",dim="h",fsli="Overhead peternakan")
R(T,f"{E}.OVH_VAR_H",4,"Overhead variabel per kohort","Variable overhead by cohort","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_KOHORT[g,h] / JUMLAH_h({E}.DRIVER_KOHORT[g,h]))",dim="h",fsli="Overhead peternakan")
R(T,f"{E}.CEK_ALOKASI",4,"Cek alokasi habis","Allocation check","Rp","CEK","MEMO",f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_h({E}.OVH_H[h]) - {E}.IDLE")

# ---- upah kandang
R(T,f"{E}.TARIF_UPAH_EKOR",9,"Upah borongan per ekor-hari","Piece wage per head-day","Rp/ekor-hari","ASUMSI","TARIF",dim="s",sifat="VAR",langkah="PAY P-C",cat="Hanya pekerja harian dan borongan; gaji bulanan lewat lapis umum")
R(T,f"{E}.UPAH_VARIABEL",9,"Upah harian dan borongan","Daily and piece wages","Rp","RUMUS","SUBTOTAL",f"(JUMLAH_s({E}.JAM_KURANG[s]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s({E}.EKOR_HARI_S[s] * {E}.TARIF_UPAH_EKOR[s])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",sifat="VAR",fsli="Gaji dan upah – upah harian")
R(T,f"{E}.UPAH_H",9,"Upah langsung per kohort","Direct labour by cohort","Rp","RUMUS","SUBTOTAL",f"L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.JAM_ORANG_H[h] / JUMLAH_h({E}.JAM_ORANG_H[h])",dim="h",fsli="Biaya kohort – upah langsung")

# ---- bagian 6: aset biologis, biaya kohort, nilai wajar
R(T,f"{E}.HARGA_MASUK",6,"Harga per ekor masuk","Purchase price per head placed","Rp/ekor","ASUMSI","TARIF",dim="h",langkah="P2P C",src="Faktur pembelian DOC, pullet, atau bakalan")
R(T,f"{E}.BELI_MASUK",6,"Pembelian ternak masuk","Livestock purchases placed","Rp","RUMUS","ARUS",f"{E}.MASUK[h] * {E}.HARGA_MASUK[h]",dim="h",fsli="Aset biologis",akun="ASET_BIO_BIAYA",cat="Langsung dikapitalisasi ke aset biologis, tidak lewat persediaan")
R(T,f"{E}.PAKAI_RP_H",6,"Pakan dan OVK per kohort","Feed and medicines by cohort","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN[h,m])",dim="h",fsli="Biaya kohort – pakan dan OVK")
R(T,f"{E}.BIAYA_KOTOR",6,"Biaya kohort sebelum varians","Cohort cost before variance","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI_RP_H[h] + {E}.UPAH_H[h] + {E}.OVH_H[h]",dim="h",fsli="Biaya kohort")
R(T,f"{E}.COGM_KARTU",6,"Biaya kohort menurut kartu biaya","Cohort cost per cost card","Rp","AKTUAL","ARUS",dim="h",fsli="Biaya kohort",akun="ASET_BIO_BIAYA",src="Kartu biaya kohort")
R(T,f"{E}.COGM_GL",6,"Biaya kohort menurut GL","Cohort cost per GL","Rp","AKTUAL","ARUS",fsli="Biaya kohort",akun="ASET_BIO_BIAYA",src="Neraca saldo")
R(T,f"{E}.VARIANS",6,"Varians biaya kohort","Cohort cost variance","Rp","RUMUS","ARUS",f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.COGM_GL - JUMLAH_h({E}.COGM_KARTU[h]), L1.0.NOL)",fsli="Beban pokok – varians",akun="VARIANS")
R(T,f"{E}.VARIANS_H",6,"Varians per kohort","Variance by cohort","Rp","RUMUS","SUBTOTAL",f"{E}.VARIANS * {E}.BIAYA_KOTOR[h] / JUMLAH_h({E}.BIAYA_KOTOR[h])",dim="h",fsli="Beban pokok – varians",cat="Lawan varians: biaya yang masuk aset biologis dan hasil berkurang sebesar varians")
R(T,f"{E}.BIAYA_PERIODE",6,"Biaya kohort bulan ini","Cohort cost for the month","Rp","RUMUS","SUBTOTAL",f"{E}.BIAYA_KOTOR[h] - {E}.VARIANS_H[h]",dim="h",fsli="Biaya kohort")
R(T,f"{E}.PORSI_KAPITAL",6,"Porsi biaya dikapitalisasi ke aset biologis","Share of cost capitalised","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-I",cat="Penuh pada fase tumbuh; kosong pada fase menghasilkan, ketika biaya langsung menjadi biaya hasil")
R(T,f"{E}.KAPITAL",6,"Biaya dikapitalisasi","Cost capitalised","Rp","RUMUS","ARUS",f"{E}.BIAYA_PERIODE[h] * {E}.PORSI_KAPITAL[h]",dim="h",fsli="Aset biologis",akun="ASET_BIO_BIAYA")
R(T,f"{E}.BIAYA_LANGSUNG",6,"Biaya langsung menjadi biaya hasil","Cost flowing directly to yield","Rp","RUMUS","SUBTOTAL",f"{E}.BIAYA_PERIODE[h] * (L1.0.SATU - {E}.PORSI_KAPITAL[h])",dim="h",fsli="Biaya produksi hasil ternak")
R(T,f"{E}.BIAYA_SUMBER",6,"Biaya tersedia untuk kohort","Cost available to cohort","Rp","RUMUS","SUBTOTAL",f"AWAL({E}.BIO_BIAYA[h]) + {E}.BELI_MASUK[h] + {E}.KAPITAL[h]",dim="h",fsli="Aset biologis")
R(T,f"{E}.BIAYA_EKOR",6,"Biaya akumulasi per ekor","Accumulated cost per head","Rp/ekor","RUMUS","TARIF",f"{E}.BIAYA_SUMBER[h] / (AWAL({E}.POP[h]) + {E}.MASUK[h])",dim="h")
R(T,f"{E}.KEMATIAN_RP",6,"Beban kematian dan culling","Mortality and culling cost","Rp","RUMUS","ARUS",f"({E}.MATI[h] + {E}.CULL[h]) * {E}.BIAYA_EKOR[h]",dim="h",fsli="Beban pokok – kematian dan deplesi ternak",akun="BEBAN_DEPLESI")
R(T,f"{E}.PANEN_RP",6,"Biaya akumulasi ternak dipanen","Accumulated cost of head harvested","Rp","RUMUS","ARUS",f"{E}.PANEN[h] * {E}.BIAYA_EKOR[h]",dim="h",fsli="Aset biologis ke persediaan hasil",akun="ASET_BIO_BIAYA")
R(T,f"{E}.UMUR_AFKIR",6,"Umur afkir kohort","Cohort culling age","hari","ASUMSI","KUANTITAS",dim="h",langkah="FA FA-B",cat="Umur manfaat biologis; dasar amortisasi garis lurus selama sisa masa produksi")
R(T,f"{E}.SISA_HARI_PRODUKSI",6,"Sisa hari produksi termasuk bulan ini","Remaining productive days incl. this month","hari","RUMUS","KUANTITAS",f"MAKS(L1.1.HARI_KAL, {E}.UMUR_AFKIR[h] - {E}.UMUR[h] + L1.1.HARI_KAL)",dim="h")
R(T,f"{E}.AMORT_PCT",6,"Porsi amortisasi aset biologis per bulan","Monthly amortisation share of biological asset","%","RUMUS","TARIF",f"{E}.PORSI_PRODUKTIF[h] * L1.1.HARI_KAL / {E}.SISA_HARI_PRODUKSI[h]",dim="h",cat="Kosong di luar fase produksi; selebihnya garis lurus atas sisa umur")
R(T,f"{E}.AMORT",6,"Amortisasi aset biologis ke biaya hasil","Biological asset amortisation to yield cost","Rp","RUMUS","ARUS",f"({E}.BIAYA_SUMBER[h] - {E}.KEMATIAN_RP[h] - {E}.PANEN_RP[h]) * {E}.AMORT_PCT[h]",dim="h",fsli="Aset biologis ke biaya hasil",akun="ASET_BIO_BIAYA")
R(T,f"{E}.BIO_BIAYA",6,"Aset biologis menurut biaya akumulasi","Biological assets at accumulated cost","Rp","RUMUS","SALDO",f"AWAL({E}.BIO_BIAYA[h]) + {E}.BELI_MASUK[h] + {E}.KAPITAL[h] - {E}.KEMATIAN_RP[h] - {E}.PANEN_RP[h] - {E}.AMORT[h]",dim="h",fsli="Aset biologis",akun="ASET_BIO_BIAYA")
R(T,f"{E}.HARGA_WAJAR",6,"Harga wajar per kg hidup","Fair price per kg live","Rp/kg","ASUMSI","TARIF",dim="h",langkah="INV I-H",src="Harga pasar ternak atau telur di pasar acuan")
R(T,f"{E}.BIAYA_JUAL_NW",6,"Biaya untuk menjual","Costs to sell","%","ASUMSI","TARIF",dim="h",langkah="INV I-H")
R(T,f"{E}.PORSI_NW",6,"Porsi kohort diukur dengan nilai wajar","Share of cohort measured at fair value","%","ASUMSI","TARIF",dim="h",langkah="INV I-H",cat="Pilihan kebijakan; kosong berarti seluruhnya memakai biaya akumulasi")
R(T,f"{E}.NW_UKUR",6,"Pengukuran nilai wajar dikurangi biaya menjual","Fair value less costs to sell measurement","Rp","RUMUS","MEMO",f"{E}.KG_HIDUP[h] * {E}.HARGA_WAJAR[h] * (L1.0.SATU - {E}.BIAYA_JUAL_NW[h])",dim="h",fsli="Analisis",cat="Pengukuran pasar, bukan saldo; yang dibukukan hanya selisihnya terhadap biaya akumulasi lewat ADJ_NW")
R(T,f"{E}.NW",6,"Nilai tercatat bagian kohort bernilai wajar","Carrying amount of fair-valued cohort share","Rp","RUMUS","SUBTOTAL",f"{E}.PORSI_NW[h] * ({E}.BIO_BIAYA[h] + {E}.ADJ_NW[h])",dim="h",fsli="Aset biologis – nilai wajar",cat="Bersumber dari saldo berakun biaya akumulasi dan penyesuaian nilai wajar")
R(T,f"{E}.ADJ_TARGET",6,"Penyesuaian nilai wajar yang dituju","Target fair value adjustment","Rp","RUMUS","SUBTOTAL",f"{E}.PORSI_NW[h] * ({E}.NW_UKUR[h] - {E}.BIO_BIAYA[h])",dim="h",fsli="Aset biologis – penyesuaian nilai wajar")
R(T,f"{E}.RASIO_PANEN",6,"Porsi ekor dipanen terhadap ekor tersedia","Share of available head harvested","%","RUMUS","TARIF",f"{E}.PANEN[h] / (AWAL({E}.POP[h]) + {E}.MASUK[h])",dim="h")
R(T,f"{E}.ADJ_LEPAS",6,"Penyesuaian nilai wajar dilepas saat panen","Fair value adjustment released at harvest","Rp","RUMUS","ARUS",f"{E}.PORSI_NW[h] * ({E}.PANEN_KG[h] * {E}.HARGA_WAJAR[h] * (L1.0.SATU - {E}.BIAYA_JUAL_NW[h]) - {E}.PANEN_RP[h])",dim="h",fsli="Aset biologis ke persediaan hasil",akun="ASET_BIO_NW",cat="Nilai wajar dikurangi biaya menjual pada saat panen dikurangi biaya akumulasi ternak dipanen; hasil panen masuk persediaan pada nilai wajar itu")
R(T,f"{E}.UBAH_NW",6,"Keuntungan (kerugian) nilai wajar bulan ini","Fair value gain (loss) for the month","Rp","RUMUS","ARUS",f"{E}.ADJ_TARGET[h] - (AWAL({E}.ADJ_NW[h]) - {E}.ADJ_LEPAS[h])",dim="h",fsli="Pendapatan (beban) lain-lain – nilai wajar aset biologis",akun="UNTUNG_NW")
R(T,f"{E}.ADJ_NW",6,"Penyesuaian nilai wajar aset biologis","Biological asset fair value adjustment","Rp","RUMUS","SALDO",f"AWAL({E}.ADJ_NW[h]) - {E}.ADJ_LEPAS[h] + {E}.UBAH_NW[h]",dim="h",fsli="Aset biologis – penyesuaian nilai wajar",akun="ASET_BIO_NW")
R(T,f"{E}.BIO_TOTAL",6,"Aset biologis tercatat","Biological assets carrying amount","Rp","RUMUS","SUBTOTAL",f"{E}.BIO_BIAYA[h] + {E}.ADJ_NW[h]",dim="h",fsli="Aset biologis")
R(T,f"{E}.BIO_BELUM",6,"Aset biologis belum menghasilkan","Immature biological assets","Rp","RUMUS","MEMO",f"{E}.BIO_TOTAL[h] * (L1.0.SATU - {E}.PORSI_PRODUKTIF[h])",dim="h",fsli="Aset biologis – belum menghasilkan",cat="Dipisah menurut porsi ekor produktif")
R(T,f"{E}.BIO_HASIL",6,"Aset biologis menghasilkan","Mature biological assets","Rp","RUMUS","MEMO",f"{E}.BIO_TOTAL[h] * {E}.PORSI_PRODUKTIF[h]",dim="h",fsli="Aset biologis – menghasilkan")
R(T,f"{E}.BIAYA_HASIL",6,"Biaya hasil berulang","Cost of recurring yield","Rp","RUMUS","SUBTOTAL",f"{E}.BIAYA_LANGSUNG[h] + {E}.AMORT[h]",dim="h",fsli="Biaya produksi hasil ternak")
R(T,f"{E}.BIAYA_PANEN_T",6,"Biaya ternak dipanen pindah ke persediaan","Harvested stock cost transferred","Rp","RUMUS","SUBTOTAL",f"{E}.PANEN_RP[h] + {E}.ADJ_LEPAS[h] + {E}.BIAYA_PLASMA[h]",dim="h",fsli="Biaya produksi hasil ternak",cat="Biaya akumulasi ternak, penyesuaian nilai wajar saat panen, dan biaya kemitraan plasma")
R(T,f"{E}.BIO_GL",6,"Aset biologis biaya akumulasi menurut GL","Biological assets at cost per GL","Rp","AKTUAL","SALDO",fsli="Aset biologis",akun="ASET_BIO_BIAYA",src="Neraca saldo")
R(T,f"{E}.CEK_BIAYA_KOHORT",6,"Cek biaya akumulasi kohort model vs GL","Cohort accumulated cost model vs GL check","Rp","CEK","MEMO",f"JUMLAH_h({E}.BIO_BIAYA[h]) - {E}.BIO_GL",cat="Hanya bulan AKTUAL; selisih berarti ada biaya kohort yang belum atau salah dikapitalisasi")

# ---- bagian 6: produk keluaran dan persediaan hasil
R(T,f"{E}.PRODUK",3,"Produk keluaran","Output product","daftar","DIMENSI","TEKS",dim="p",langkah="PRD PR-B",cat="Telur menurut grade, ternak hidup, afkir, daging, atau susu")
R(T,f"{E}.BAURAN_HASIL",6,"Bauran produk dari hasil berulang","Product mix of recurring yield","%","ASUMSI","TARIF",dim="h,p",langkah="PRD PR-F",cat="Jumlah per kohort menutup seluruh hasil berulang kohort itu")
R(T,f"{E}.BAURAN_PANEN",6,"Bauran produk dari ternak dipanen","Product mix of harvested stock","%","ASUMSI","TARIF",dim="h,p",langkah="PRD PR-F",cat="Jumlah per kohort menutup seluruh ternak dipanen kohort itu")
R(T,f"{E}.SUSUT_PROSES",6,"Susut pengolahan menjadi produk","Processing loss into product","%","ASUMSI","TARIF",dim="p",langkah="PRD PR-F",cat="Mis. selisih bobot hidup dan karkas; kosong bila produk sama dengan bahan masuk")
R(T,f"{E}.PROD_KG",6,"Produk jadi dari kohort","Product output from cohort","kg","RUMUS","KUANTITAS",f"({E}.HASIL_KG[h] * {E}.BAURAN_HASIL[h,p] + {E}.PANEN_KG[h] * {E}.BAURAN_PANEN[h,p]) * (L1.0.SATU - {E}.SUSUT_PROSES[p])",dim="h,p")
R(T,f"{E}.PROD_KG_P",6,"Produk jadi per produk","Product output by product","kg","RUMUS","KUANTITAS",f"JUMLAH_h({E}.PROD_KG[h,p])",dim="p")
R(T,f"{E}.BIAYA_MASUK",6,"Biaya kohort masuk ke persediaan produk","Cohort cost entering product inventory","Rp","RUMUS","ARUS",f"{E}.BIAYA_HASIL[h] * {E}.BAURAN_HASIL[h,p] + {E}.BIAYA_PANEN_T[h] * {E}.BAURAN_PANEN[h,p]",dim="h,p",fsli="Persediaan hasil ternak",akun="PERS_PANEN",cat="Biaya gabungan dibagi menurut porsi bobot masuk; produk gabungan tidak dibagi menurut nilai jual")
R(T,f"{E}.BIAYA_MASUK_P",6,"Biaya masuk per produk","Cost entering by product","Rp","RUMUS","SUBTOTAL",f"JUMLAH_h({E}.BIAYA_MASUK[h,p])",dim="p",fsli="Persediaan hasil ternak")
R(T,f"{E}.CEK_BAURAN",6,"Cek bauran menutup seluruh biaya","Product mix closure check","Rp","CEK","MEMO",f"JUMLAH_h({E}.BIAYA_HASIL[h] + {E}.BIAYA_PANEN_T[h]) - JUMLAH_p({E}.BIAYA_MASUK_P[p])")
R(T,f"{E}.DIO_STOK",6,"Hari stok produk","Product stock days","hari","ASUMSI","KUANTITAS",dim="p",langkah="INV I-C")
R(T,f"{E}.SUSUT_PCT",6,"Susut persediaan produk","Product inventory shrink","%","ASUMSI","TARIF",dim="p",langkah="INV I-H",src="Opname stok")
R(T,f"{E}.STOK_TARGET_P",6,"Stok produk target akhir bulan","Target closing product stock","kg","RUMUS","KUANTITAS",f"{E}.PROD_KG_P[p] * {E}.DIO_STOK[p] / L1.1.HARI_KAL",dim="p")
R(T,f"{E}.SUSUT_KG",6,"Susut persediaan produk","Product shrink","kg","RUMUS","KUANTITAS",f"AWAL({E}.STOK_KG[p]) * {E}.SUSUT_PCT[p]",dim="p")
R(T,f"{E}.JUAL_P",3,"Volume penjualan per produk","Sales volume by product","kg","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, AWAL({E}.STOK_KG[p]) + {E}.PROD_KG_P[p] - {E}.STOK_TARGET_P[p] - {E}.SUSUT_KG[p])",dim="p",cat="Keluaran biologis tidak ditentukan penjualan; yang dijual adalah pasokan di atas stok target")
R(T,f"{E}.STOK_KG",6,"Stok produk akhir","Closing product stock","kg","RUMUS","KUANTITAS",f"AWAL({E}.STOK_KG[p]) + {E}.PROD_KG_P[p] - {E}.JUAL_P[p] - {E}.SUSUT_KG[p]",dim="p")
R(T,f"{E}.HPP_KG",6,"Biaya rata-rata per kg produk","Average cost per kg of product","Rp/kg","RUMUS","TARIF",f"(AWAL({E}.SALDO_HASIL[p]) + {E}.BIAYA_MASUK_P[p]) / (AWAL({E}.STOK_KG[p]) + {E}.PROD_KG_P[p])",dim="p")
R(T,f"{E}.HPP",6,"Beban pokok penjualan per produk","COGS by product","Rp","RUMUS","ARUS",f"{E}.JUAL_P[p] * {E}.HPP_KG[p]",dim="p",fsli="Beban pokok penjualan",akun="HPP")
R(T,f"{E}.SUSUT_RP",6,"Beban susut persediaan produk","Product shrink expense","Rp","RUMUS","ARUS",f"{E}.SUSUT_KG[p] * {E}.HPP_KG[p]",dim="p",fsli="Beban pokok – susut persediaan hasil ternak",akun="SUSUT_PERS")
R(T,f"{E}.SALDO_HASIL",6,"Saldo persediaan produk","Product inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_HASIL[p]) + {E}.BIAYA_MASUK_P[p] - {E}.HPP[p] - {E}.SUSUT_RP[p]",dim="p",fsli="Persediaan hasil ternak",akun="PERS_PANEN")
R(T,f"{E}.CEK_MUTASI_HASIL",6,"Cek saldo produk = kg × biaya rata-rata","Product roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_HASIL[p] - {E}.STOK_KG[p] * {E}.HPP_KG[p]",dim="p")
R(T,f"{E}.HPP_VAR_RASIO",6,"Rasio biaya variabel terhadap biaya kohort","Variable cost ratio of cohort cost","%","RUMUS","TARIF",f"(JUMLAH_h({E}.PAKAI_RP_H[h]) + JUMLAH_h({E}.BELI_MASUK[h]) + JUMLAH_h({E}.BIAYA_PLASMA[h]) + {E}.UPAH_VARIABEL + JUMLAH_g({E}.POOL_VAR[g])) / (JUMLAH_h({E}.BIAYA_PERIODE[h]) + JUMLAH_h({E}.BELI_MASUK[h]) + JUMLAH_h({E}.BIAYA_PLASMA[h]))",cat="Perkiraan sebuah rasio untuk semua produk; pemisahan per produk belum ada")
R(T,f"{E}.HPP_VAR",6,"Bagian variabel beban pokok per produk","Variable COGS by product","Rp","RUMUS","SUBTOTAL",f"{E}.HPP[p] * {E}.HPP_VAR_RASIO",dim="p",fsli="Analisis")

# ---- kemitraan (plasma)
R(T,f"{E}.TARIF_PLASMA",6,"Tarif kemitraan per kg hidup","Partnership fee per kg live","Rp/kg","ASUMSI","TARIF",dim="h",sifat="VAR",langkah="P2P C",cat="Hanya kohort kemitraan")
R(T,f"{E}.BIAYA_PLASMA",6,"Biaya kemitraan plasma masuk persediaan hasil","Partnership plasma cost into harvest inventory","Rp","RUMUS","SUBTOTAL",f"{E}.PANEN_KG[h] * {E}.TARIF_PLASMA[h]",dim="h",sifat="VAR",fsli="Biaya produksi hasil ternak",cat="Dikapitalisasi ke persediaan hasil lewat BIAYA_PANEN_T; menjadi beban pokok saat terjual")
R(T,f"{E}.HARI_BAYAR_PLASMA",6,"Hari pembayaran plasma","Plasma payment days","hari","ASUMSI","KUANTITAS",langkah="P2P K")
R(T,f"{E}.UTANG_PLASMA",6,"Utang plasma","Plasma payable","Rp","RUMUS","SALDO",f"JUMLAH_h({E}.BIAYA_PLASMA[h]) * {E}.HARI_BAYAR_PLASMA / L1.1.HARI_KAL",fsli="Utang plasma",akun="UTANG_PLASMA")

# ---- afkir dijual (culling) dan FCR
R(T,f"{E}.PORSI_AFKIR_JUAL",3,"Porsi ekor culling yang dijual","Share of culled head sold","%","ASUMSI","TARIF",dim="h",langkah="PRD PR-F",src="Catatan penjualan afkir",cat="Kosong bila ekor culling dimusnahkan; biaya ekor culling tetap lewat beban kematian dan culling")
R(T,f"{E}.HARGA_AFKIR",3,"Harga jual afkir per kg hidup","Culled head selling price per kg live","Rp/kg","ASUMSI","TARIF",dim="h",langkah="R2C R-B",src="Nota penjualan afkir")
R(T,f"{E}.PDPT_AFKIR",3,"Hasil penjualan ekor culling","Proceeds from culled head","Rp","RUMUS","ARUS",f"{E}.CULL[h] * {E}.BOBOT[h] * {E}.PORSI_AFKIR_JUAL[h] * {E}.HARGA_AFKIR[h] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="h",fsli="Pendapatan – produk sampingan",akun="PDPT_SAMPINGAN",cat="Diekspor lewat IF_PDPT_SAMPINGAN; dianggap terjual pada bulan yang sama")
R(T,f"{E}.TANDA_PAKAN",5,"Penanda bahan yang berupa pakan","Feed material flag","%","ASUMSI","TARIF",dim="m",langkah="PRD PR-B",cat="Diisi penuh untuk bahan pakan dalam kg, kosong untuk OVK dan bahan lain; hanya penanda untuk FCR, tidak menggerakkan uang")
R(T,f"{E}.PAKAI_PAKAN",5,"Pakan dipakai per kohort","Feed used by cohort","kg","RUMUS","KUANTITAS",f"JUMLAH_m({E}.PAKAI[h,m] * {E}.TANDA_PAKAN[m])",dim="h")
R(T,f"{E}.FCR",5,"Konversi pakan","Feed conversion ratio","kg/kg","RUMUS","TARIF",f"{E}.PAKAI_PAKAN[h] / ({E}.PERTAMBAHAN_KG[h] + {E}.HASIL_KG[h])",dim="h",cat="Kg pakan dibagi kg pertambahan bobot ditambah kg hasil berulang")
R(T,f"{E}.FCR_AKTUAL",5,"Konversi pakan menurut rekap performa kandang","Feed conversion per barn performance report","kg/kg","AKTUAL","TARIF",dim="h",src="Rekap performa kandang")
R(T,f"{E}.CEK_FCR",5,"Cek konversi pakan model vs rekap performa","Feed conversion model vs performance report check","kg/kg","CEK","MEMO",f"{E}.FCR[h] - {E}.FCR_AKTUAL[h]",dim="h",cat="Hanya bulan AKTUAL; penanda pakan tidak menggerakkan uang, hanya membentuk FCR")

# ---- bagian 3: penjualan
R(T,f"{E}.KANAL",3,"Kanal atau pelanggan","Channel or customer","daftar","DIMENSI","TEKS",dim="c",langkah="R2C R-A")
R(T,f"{E}.PORSI_KANAL",3,"Porsi volume per kanal","Volume share by channel","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-C",src="Faktur penjualan",cat="Jumlah per produk menutup seluruh volume produk itu")
R(T,f"{E}.VOL_JUAL_BP",3,"Volume penjualan per kanal","Sales volume by channel","kg","RUMUS","KUANTITAS",f"{E}.JUAL_P[p] * {E}.PORSI_KANAL[p,c]",dim="p,c")
R(T,f"{E}.HARGA",3,"Harga jual daftar per kg","List price per kg","Rp/kg","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B",src="Daftar harga")
R(T,f"{E}.HARGA_BP",3,"Harga setelah skenario","Price after scenario","Rp/kg","RUMUS","TARIF",f"{E}.HARGA[p,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="p,c")
R(T,f"{E}.PDPT_KOTOR",3,"Pendapatan kotor","Gross revenue","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_BP[p,c] * {E}.HARGA_BP[p,c]",dim="p,c",fsli="Pendapatan – kotor",akun="PENJUALAN")
R(T,f"{E}.DISKON_PCT",3,"Potongan dan program dagang","Discounts and trade spend","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B")
R(T,f"{E}.DISKON",3,"Potongan penjualan","Sales discounts","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[p,c] * {E}.DISKON_PCT[p,c]",dim="p,c",fsli="Pendapatan – potongan",akun="POTONGAN")
R(T,f"{E}.KLAIM_PCT",3,"Klaim pelanggan","Customer claims rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
R(T,f"{E}.KLAIM",3,"Klaim pelanggan","Customer claims","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[p,c] * {E}.KLAIM_PCT[p,c]",dim="p,c",fsli="Pendapatan – klaim",akun="KLAIM")
R(T,f"{E}.RETUR_PCT",3,"Retur penjualan","Sales return rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
R(T,f"{E}.RETUR",3,"Retur penjualan","Sales returns","Rp","RUMUS","ARUS",f"({E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c]) * {E}.RETUR_PCT[p,c]",dim="p,c",fsli="Pendapatan – retur",akun="RETUR",cat="Barang retur dianggap rusak dan tidak kembali ke persediaan")
R(T,f"{E}.PDPT_NETO",3,"Pendapatan bersih","Net revenue","Rp","RUMUS","SUBTOTAL",f"{E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c] - {E}.KLAIM[p,c] - {E}.RETUR[p,c]",dim="p,c",fsli="Pendapatan")
R(T,f"{E}.HARGA_NETO",3,"Harga bersih per kg","Net price per kg","Rp/kg","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[p,c]) / {E}.JUAL_P[p]",dim="p")
R(T,f"{E}.BEBAN_JUAL_LAIN",3,"Beban penjualan khusus","Engine-specific selling expense","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-E",fsli="Beban penjualan",akun="JUAL_KHUSUS",cat="Diisi lapis khusus bila ada; selain itu kosong")

# ======================= LAPIS 3 =======================
def feed_sum(ref, mem, idx="h"):
    return " + ".join(f"{ref}[{idx},m={x}]" for x in mem)
def psum(ref, mem):
    return " + ".join(f"{ref}[p={x}]" for x in mem)

# ---------------- PRD-06 unggas dan telur ----------------
T3 = "L3-PRD-06"; F = "L3.PRD06"
KO = ["flok layer berjalan","flok layer pengganti","flok broiler mandiri","flok broiler kemitraan"]
PA = ["pakan pullet","pakan layer","pakan broiler"]; OV = ["vaksin","obat dan vitamin","desinfektan dan sanitasi"]
TELUR = ["telur grade besar","telur grade sedang","telur grade kecil","telur retak dan reject"]
R(T3,f"{F}.KOHORT",2,"Anggota kohort","Cohort members","daftar","DIMENSI","TEKS",dim="h",masuk=f"{E}.KOHORT",langkah="PR-E1.1",cat="; ".join(KO))
R(T3,f"{F}.KANDANG",2,"Anggota kandang","Barn members","daftar","DIMENSI","TEKS",dim="s",masuk=f"{E}.KANDANG",langkah="PR-E6.1",cat="kandang pullet; kandang layer; kandang broiler")
R(T3,f"{F}.PRODUK",3,"Anggota produk","Product members","daftar","DIMENSI","TEKS",dim="p",masuk=f"{E}.PRODUK",langkah="PR-E4.1",cat="; ".join(TELUR+["ayam hidup broiler","ayam afkir layer"]))
R(T3,f"{F}.KANAL",3,"Anggota kanal","Channel members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="PR-E4.1",cat="agen dan pedagang telur; ritel modern; industri dan horeka; pengepul dan rumah potong ayam")
R(T3,f"{F}.BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="PR-E2.1",cat="; ".join(PA+OV+["sekam dan litter"]))

R(T3,f"{F}.EKOR_DITERIMA",2,"Ekor DOC atau pullet diterima","DOC or pullets received","ekor","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.MASUK",langkah="PR-E1.1",src="Surat jalan dan berita acara penerimaan")
R(T3,f"{F}.MATI_TIBA",2,"Ekor mati saat tiba","Dead on arrival","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.MATI_TIBA_PCT",langkah="PR-E1.1",src="Berita acara penerimaan")
R(T3,f"{F}.BOBOT_DOC_G",2,"Bobot DOC saat tiba","DOC weight on arrival","g/ekor","ASUMSI","TARIF",dim="h",langkah="PR-E1.1",src="Timbang sampel penerimaan")
R(T3,f"{F}.BOBOT_DOC",2,"Bobot DOC dalam kg","DOC weight in kg","kg/ekor","RUMUS","TARIF",f"{F}.BOBOT_DOC_G[h] / L1.0.GRAM_PER_KG",dim="h",masuk=f"{E}.BOBOT_MASUK",langkah="PR-E1.1")
R(T3,f"{F}.UMUR_MASUK_HARI",2,"Umur saat chick-in","Age at chick-in","hari","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.UMUR_MASUK",langkah="PR-E1.2",cat="Kosong untuk DOC; umur pullet untuk flok pengganti")
R(T3,f"{F}.HARGA_DOC",6,"Harga DOC atau pullet per ekor","DOC or pullet price per head","Rp/ekor","ASUMSI","TARIF",dim="h",masuk=f"{E}.HARGA_MASUK",langkah="PR-E1.2",src="Faktur pembelian DOC")
R(T3,f"{F}.ADG_G",2,"Pertambahan bobot harian menurut kurva standar","Daily gain per standard curve","g/hari","ASUMSI","TARIF",dim="h",langkah="PR-E1.3",src="Tabel standar strain pada umur bulan berjalan")
R(T3,f"{F}.ADG_KG",2,"Pertambahan bobot harian dalam kg","Daily gain in kg","kg/hari","RUMUS","TARIF",f"{F}.ADG_G[h] / L1.0.GRAM_PER_KG",dim="h",masuk=f"{E}.ADG",langkah="PR-E1.3")
R(T3,f"{F}.PAKAN_G_EKOR_HARI",5,"Pakan per ekor per hari","Feed per head per day","g/ekor-hari","ASUMSI","TARIF",dim="h,m",langkah="PR-E2.1",src="Lembar harian kandang",cat="Isi untuk anggota bahan pakan; kosong untuk OVK")
R(T3,f"{F}.OVK_EKOR_HARI",5,"OVK per ekor per hari","Medicine per head per day","satuan/ekor-hari","ASUMSI","TARIF",dim="h,m",langkah="PR-E2.3",src="Lembar vaksinasi dan pengobatan",cat="Isi untuk anggota OVK; kosong untuk pakan")
R(T3,f"{F}.KONS_BAHAN",5,"Pemakaian bahan per ekor-hari","Material use per head-day","satuan/ekor-hari","RUMUS","TARIF",f"{F}.PAKAN_G_EKOR_HARI[h,m] / L1.0.GRAM_PER_KG + {F}.OVK_EKOR_HARI[h,m]",dim="h,m",masuk=f"{E}.KONS_EKOR_HARI",langkah="PR-E2.1; PR-E2.3",cat="Pakan dalam kg per ekor-hari; OVK dalam satuan belinya")
R(T3,f"{F}.DOSIS_VAKSIN_MASUK",5,"Vaksin atau obat sekali pada chick-in","Single-dose vaccine or medicine at chick-in","satuan/ekor","ASUMSI","TARIF",dim="h,m",masuk=f"{E}.DOSIS_MASUK",langkah="PR-E2.3",src="Catatan vaksinasi")
R(T3,f"{F}.MORT_BULANAN",2,"Mortalitas bulanan","Monthly mortality","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.MORT_PCT",langkah="PR-E2.2",src="Lembar mortalitas harian")
R(T3,f"{F}.CULL_BULANAN",2,"Culling bulanan","Monthly culling","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.CULL_PCT",langkah="PR-E2.2",src="Lembar mortalitas harian")
R(T3,f"{F}.BOBOT_AKTUAL_G",2,"Bobot rata-rata timbang sampel","Sample average weight","g/ekor","AKTUAL","TARIF",dim="h",langkah="PR-E2.3",src="Lembar timbang sampel mingguan")
R(T3,f"{F}.CEK_BOBOT",2,"Cek bobot model vs timbang sampel","Weight vs sample check","kg/ekor","CEK","MEMO",f"{E}.BOBOT[h] - {F}.BOBOT_AKTUAL_G[h] / L1.0.GRAM_PER_KG",dim="h",langkah="PR-E2.3",cat="Hanya bulan AKTUAL")
R(T3,f"{F}.PORSI_KAPITAL_FASE",6,"Porsi biaya dikapitalisasi menurut fase","Capitalised cost share by phase","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.PORSI_KAPITAL",langkah="PR-E2.6; PR-E6.2",cat="Penuh pada rearing pullet dan broiler; kosong pada layer yang berproduksi")
R(T3,f"{F}.BIAYA_EKOR_HIDUP",6,"Biaya akumulasi per ekor hidup","Accumulated cost per live head","Rp/ekor","RUMUS","TARIF",f"{E}.BIO_BIAYA[h] / {E}.POP[h]",dim="h",langkah="PR-E2.6")
R(T3,f"{F}.HDP",2,"HDP (butir per ekor hidup per hari)","Hen-day production","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.HASIL_EKOR_HARI",ue="hdp",langkah="PR-E3.1",src="Catatan produksi telur harian",cat="Butir telur per ekor hidup per hari")
R(T3,f"{F}.BERAT_TELUR_G",2,"Berat rata-rata butir telur","Average egg weight","g/butir","ASUMSI","TARIF",dim="h",langkah="PR-E3.1",src="Timbang sampel telur")
R(T3,f"{F}.BERAT_TELUR",2,"Berat telur dalam kg","Egg weight in kg","kg/butir","RUMUS","TARIF",f"{F}.BERAT_TELUR_G[h] / L1.0.GRAM_PER_KG",dim="h",masuk=f"{E}.BERAT_HASIL",langkah="PR-E3.1")
R(T3,f"{F}.FASE_PRODUKSI",2,"Porsi ekor dalam fase produksi telur","Share of head in laying phase","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.PORSI_PRODUKTIF",langkah="PR-E3.1",cat="Kosong untuk broiler dan pullet")
R(T3,f"{F}.KG_PER_EKOR",2,"Kg keluaran per ekor masuk","Output kg per head placed","kg/ekor","RUMUS","TARIF",f"{E}.KG_OUT[h] / {E}.MASUK_KUM[h]",dim="h",ue="vol",langkah="PR-E3.1",cat="Egg mass bagi layer; bobot panen setelah deplesi bagi broiler")
R(T3,f"{F}.HDP_STD",2,"HDP menurut kurva standar","Standard HDP curve","%","ASUMSI","TARIF",dim="h",langkah="PR-E3.2",src="Tabel standar strain pada umur bulan berjalan")
R(T3,f"{F}.SELISIH_HDP",2,"Selisih HDP terhadap standar dalam butir","HDP gap to standard in eggs","unit","RUMUS","KUANTITAS",f"({E}.HASIL_EKOR_HARI[h] - {F}.HDP_STD[h]) * {E}.EKOR_HARI_PROD[h]",dim="h",langkah="PR-E3.2")
R(T3,f"{F}.CEK_HDP_STD",2,"Cek HDP tidak di bawah standar","HDP vs standard check","%","CEK","MEMO",f"MIN(L1.0.NOL, {E}.HASIL_EKOR_HARI[h] - {F}.HDP_STD[h])",dim="h",langkah="PR-E3.2",cat="Negatif berarti di bawah standar strain")
R(T3,f"{F}.FCR_TELUR",5,"FCR telur","Egg FCR","kg/kg","RUMUS","TARIF",f"({feed_sum(E+'.PAKAI','' if False else PA)}) / {E}.HASIL_KG[h]",dim="h",ue="fcr",langkah="PR-E3.3",cat="Kg pakan dibagi kg telur")
R(T3,f"{F}.BAURAN_GRADE",6,"Bauran grade telur","Egg grade mix","%","ASUMSI","TARIF",dim="h,p",masuk=f"{E}.BAURAN_HASIL",langkah="PR-E4.1",src="Laporan grading",cat="Termasuk porsi telur retak dan reject")
R(T3,f"{F}.HARGA_GRADE",3,"Harga per kg menurut grade","Price per kg by grade","Rp/kg","ASUMSI","TARIF",dim="p,c",masuk=f"{E}.HARGA",langkah="PR-E4.1; PR-E5.1",src="Daftar harga")
R(T3,f"{F}.HARGA_RATA_KG",3,"Harga bersih rata-rata per kg","Average net price per kg","Rp/kg","RUMUS","TARIF",f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c])) / JUMLAH_p({E}.JUAL_P[p])",ue="p",langkah="PR-E4.1",cat="Rata-rata tertimbang seluruh produk; per produk lewat harga bersih engine")
R(T3,f"{F}.UMUR_AFKIR_HARI",6,"Umur afkir layer","Layer culling age","hari","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.UMUR_AFKIR",langkah="PR-E4.2",src="Kebijakan afkir dan tabel standar strain",cat="Dasar amortisasi pullet selama sisa masa produksi")
R(T3,f"{F}.BIAYA_KG_PRODUK",6,"Biaya per kg produk","Cost per kg of product","Rp/kg","RUMUS","TARIF",f"{E}.HPP_KG[p]",dim="p",langkah="PR-E4.2; PR-E5.5")
R(T3,f"{F}.PERSEDIAAN_TELUR",6,"Persediaan telur","Egg inventory","Rp","RUMUS","SUBTOTAL",psum(E+".SALDO_HASIL",TELUR),fref="F4",langkah="PR-E4.2",fsli="Persediaan telur")
R(T3,f"{F}.UMUR_STOK_HARI",6,"Umur stok telur","Egg stock age","hari","ASUMSI","KUANTITAS",dim="p",masuk=f"{E}.DIO_STOK",langkah="PR-E4.3",src="Kartu stok gudang telur")
R(T3,f"{F}.SUSUT_STOK_PCT",6,"Susut stok telur","Egg stock shrink","%","ASUMSI","TARIF",dim="p",masuk=f"{E}.SUSUT_PCT",langkah="PR-E4.3",src="Opname gudang telur")
R(T3,f"{F}.BEBAN_SUSUT_TELUR",6,"Beban susut persediaan telur","Egg inventory shrink expense","Rp","RUMUS","SUBTOTAL",psum(E+".SUSUT_RP",TELUR),fref="F7",langkah="PR-E4.3",fsli="Beban pokok – susut persediaan telur")
R(T3,f"{F}.PORSI_PANEN_AFKIR",2,"Porsi ekor dipanen atau diafkir","Share harvested or culled out","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.PORSI_PANEN",langkah="PR-E5.1",cat="Panen broiler pada umur target; afkir layer setelah masa produksi")
R(T3,f"{F}.BAURAN_PANEN_PRODUK",6,"Bauran produk dari panen dan afkir","Product mix of harvest and culls","%","ASUMSI","TARIF",dim="h,p",masuk=f"{E}.BAURAN_PANEN",langkah="PR-E5.1",cat="Broiler ke ayam hidup; layer ke ayam afkir")
R(T3,f"{F}.BOBOT_PANEN",2,"Berat panen rata-rata","Average harvest weight","kg/ekor","RUMUS","TARIF",f"{E}.BOBOT[h]",dim="h",langkah="PR-E5.1")
R(T3,f"{F}.FCR_HIDUP",5,"FCR bobot hidup","Live weight FCR","kg/kg","RUMUS","TARIF",f"({feed_sum(E+'.PAKAI',PA)}) / {E}.PERTAMBAHAN_KG[h]",dim="h",ue="fcr",langkah="PR-E5.2",cat="Kg pakan dibagi pertambahan kg hidup")
R(T3,f"{F}.IP",2,"Indeks performa","Performance index","indeks","RUMUS","TARIF",f"(L1.0.SATU - {E}.DEPLESI_KUM[h]) * {E}.BOBOT[h] / ({F}.FCR_HIDUP[h] * {E}.UMUR[h])",dim="h",langkah="PR-E5.2",cat="Skala pecahan, tanpa pengali penskalaan")
R(T3,f"{F}.TARIF_PLASMA_KG",6,"Tarif kemitraan per kg hidup","Partnership fee per kg live","Rp/kg","ASUMSI","TARIF",dim="h",sifat="VAR",masuk=f"{E}.TARIF_PLASMA",langkah="PR-E5.4",src="Perjanjian kemitraan")
R(T3,f"{F}.HARI_BAYAR_PLASMA",6,"Hari pembayaran plasma","Plasma payment days","hari","ASUMSI","KUANTITAS",masuk=f"{E}.HARI_BAYAR_PLASMA",langkah="PR-E5.4",src="Perjanjian kemitraan")
R(T3,f"{F}.BEBAN_KEMITRAAN",6,"Beban kemitraan plasma","Partnership plasma expense","Rp","RUMUS","SUBTOTAL",f"JUMLAH_h({E}.BIAYA_PLASMA[h])",fref="F6",langkah="PR-E5.4",fsli="Biaya kemitraan masuk persediaan hasil",cat="Dikapitalisasi ke persediaan hasil dan menjadi beban pokok saat terjual")
R(T3,f"{F}.NILAI_AFKIR_EKOR",6,"Nilai afkir per ekor","Spent hen value per head","Rp/ekor","RUMUS","TARIF",f"{E}.HARGA_NETO[p=ayam afkir layer] * {E}.BOBOT[h]",dim="h",langkah="PR-E5.5")
R(T3,f"{F}.BIAYA_KG_FLOK",6,"Biaya flok per kg keluaran","Flock cost per kg output","Rp/kg","RUMUS","TARIF",f"({E}.BIAYA_HASIL[h] + {E}.BIAYA_PANEN_T[h]) / {E}.KG_OUT[h]",dim="h",ue="c",langkah="PR-E5.5")
R(T3,f"{F}.HPP_TOTAL",6,"Beban pokok penjualan telur dan ayam","Cost of eggs and chickens sold","Rp","RUMUS","SUBTOTAL",f"JUMLAH_p({E}.HPP[p])",fref="F5",langkah="PR-E5.5",fsli="Beban pokok penjualan – telur dan ayam")
R(T3,f"{F}.AFKIR_PER_KG_TELUR",6,"Nilai afkir per kg telur seumur flok","Spent hen value per lifetime egg kg","Rp/kg","RUMUS","TARIF",f"{F}.NILAI_AFKIR_EKOR[h] * {E}.MASUK_KUM[h] / {E}.HASIL_KG_KUM[h]",dim="h",ue="afk",langkah="PR-E5.5")
R(T3,f"{F}.KAP_KANDANG",2,"Kapasitas ekor per kandang","Head capacity per barn","ekor/kandang","ASUMSI","TARIF",dim="s",masuk=f"{E}.KAP_EKOR",langkah="PR-E6.1",src="Spesifikasi kandang")
R(T3,f"{F}.JML_KANDANG",2,"Jumlah kandang","Number of barns","unit","ASUMSI","KUANTITAS",dim="s",masuk=f"{E}.JML_KANDANG",langkah="PR-E6.1")
R(T3,f"{F}.HARI_KOSONG_KDG",2,"Hari kandang kosong","Barn empty days","hari","ASUMSI","KUANTITAS",dim="s",masuk=f"{E}.HARI_KOSONG",langkah="PR-E6.1",src="Jadwal istirahat kandang")
R(T3,f"{F}.KANDANG_FLOK",2,"Kandang tempat flok","Barn housing the flock","teks","ASUMSI","TEKS",dim="h",masuk=f"{E}.KANDANG_H",langkah="PR-E6.1",cat="kandang pullet; kandang layer; kandang broiler")
R(T3,f"{F}.UTIL_KANDANG",2,"Utilisasi kandang","Barn utilisation","%","RUMUS","TARIF",f"{E}.UTILISASI[s]",dim="s",langkah="PR-E6.1",cat="Ekor-hari terisi dibagi kapasitas ekor-hari")
R(T3,f"{F}.UPAH_EKOR_HARI_TARIF",9,"Upah borongan kandang per ekor-hari","Barn piece wage per head-day","Rp/ekor-hari","ASUMSI","TARIF",dim="s",sifat="VAR",masuk=f"{E}.TARIF_UPAH_EKOR",langkah="PR-E6.2",src="Daftar upah borongan")
R(T3,f"{F}.JAM_ORANG_EKOR_HARI_L3",9,"Jam orang kandang per ekor-hari","Barn labour hours per head-day","jam/ekor-hari","ASUMSI","TARIF",dim="h",masuk=f"{E}.JAM_ORANG_EKOR_HARI",langkah="PR-E6.2",src="Lembar kerja kandang")
R(T3,f"{F}.UPAH_PER_EKOR_HARI",9,"Upah per ekor-hari","Labour per head-day","Rp/ekor-hari","RUMUS","TARIF",f"{E}.UPAH_H[h] / {E}.EKOR_HARI[h]",dim="h",langkah="PR-E6.2")
R(T3,f"{F}.LUAS_KANDANG_FLOK",4,"Luas kandang per flok","Barn area per flock","m²","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.LUAS_H",langkah="PR-E6.3",src="Denah kandang")
R(T3,f"{F}.OVH_PER_EKOR_HARI",4,"Overhead per ekor-hari","Overhead per head-day","Rp/ekor-hari","RUMUS","TARIF",f"{E}.OVH_H[h] / {E}.EKOR_HARI[h]",dim="h",langkah="PR-E6.3")
R(T3,f"{F}.UPAH_OVH_PER_KG",4,"Upah dan overhead per kg","Labour and overhead per kg","Rp/kg","RUMUS","TARIF",f"({E}.UPAH_H[h] + {E}.OVH_H[h]) / {E}.KG_OUT[h]",dim="h",ue="lab",langkah="PR-E6.2; PR-E6.3")
R(T3,f"{F}.ASET_BIOLOGIS",6,"Aset biologis flok","Flock biological assets","Rp","RUMUS","SUBTOTAL",f"JUMLAH_h({E}.BIO_TOTAL[h])",fref="F2",langkah="PR-E2.6; PR-E6.3",fsli="Aset biologis (flok belum menghasilkan dan menghasilkan)")
R(T3,f"{F}.PERSEDIAAN_PAKAN_OVK",5,"Persediaan pakan dan OVK","Feed and medicine inventory","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.SALDO_BAHAN[m])",fref="F3",langkah="PR-E2.1; PR-E2.3",fsli="Persediaan pakan dan OVK")
R(T3,f"{F}.PENDAPATAN_TELUR_AYAM",3,"Pendapatan telur dan ayam","Egg and chicken revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c]))",fref="F1",langkah="PR-E4.1; PR-E5.1",fsli="Pendapatan usaha – telur dan ayam")
R(T3,f"{F}.PAKAN_PER_KG",5,"Biaya pakan per kg keluaran","Feed cost per kg output","Rp/kg","RUMUS","TARIF",f"({feed_sum(E+'.BIAYA_BAHAN',PA)}) / {E}.KG_OUT[h]",dim="h",ue="fd",langkah="PR-E2.1")
R(T3,f"{F}.OVK_PER_KG",5,"Biaya OVK per kg keluaran","Medicine cost per kg output","Rp/kg","RUMUS","TARIF",f"({feed_sum(E+'.BIAYA_BAHAN',OV)}) / {E}.KG_OUT[h]",dim="h",ue="ovk",langkah="PR-E2.3")
R(T3,f"{F}.DOC_PER_KG",6,"Biaya DOC atau pullet per kg keluaran","DOC or pullet cost per kg output","Rp/kg","RUMUS","TARIF",f"({E}.BELI_MASUK[h] + {E}.AMORT[h]) / {E}.KG_OUT[h]",dim="h",ue="doc",langkah="PR-E1.2; PR-E4.2")
R(T3,f"{F}.DEPLESI_KOHORT",2,"Deplesi kumulatif kohort","Cumulative cohort depletion","%","RUMUS","TARIF",f"{E}.DEPLESI_KUM[h]",dim="h",ue="dep",langkah="PR-E2.2")
R(T3,f"{F}.MARGIN_KG",6,"Margin per kg produk","Margin per kg of product","Rp/kg","RUMUS","TARIF",f"{E}.HARGA_NETO[p] - {E}.HPP_KG[p]",dim="p",ue="m",langkah="PR-E5.5")
R(T3,f"{F}.POP_FISIK_FLOK",2,"Populasi hidup tercatat","Recorded live population","ekor","AKTUAL","KUANTITAS",dim="h",langkah="PR-E2.2",src="Hitung fisik populasi kandang")
R(T3,f"{F}.CEK_POPULASI",2,"Cek keseimbangan populasi flok","Flock population balance check","ekor","CEK","MEMO",f"{E}.POP[h] - {F}.POP_FISIK_FLOK[h]",dim="h",tie="T1",langkah="PR-E2.2",cat="Awal tambah masuk dikurangi mati, culling, dan panen dibanding populasi tercatat; hanya bulan AKTUAL")
R(T3,f"{F}.PAKAN_GUDANG",5,"Pakan keluar gudang","Feed issued from store","satuan","AKTUAL","KUANTITAS",dim="m",langkah="PR-E2.1",src="Kartu stok gudang pakan")
R(T3,f"{F}.CEK_PAKAN",5,"Cek pakan keluar gudang vs pemberian per flok","Feed issue vs flock feeding check","satuan","CEK","MEMO",f"{E}.PAKAI_M[m] - {F}.PAKAN_GUDANG[m]",dim="m",tie="T2",langkah="PR-E2.1",cat="Hanya bulan AKTUAL")
R(T3,f"{F}.LAP_TUTUP_FLOK",6,"Biaya flok dipindah ke persediaan menurut laporan penutupan flok","Flock cost transferred per closing report","Rp","AKTUAL","ARUS",dim="h",fsli="Persediaan hasil ternak",akun="PERS_PANEN",langkah="PR-E4.2; PR-E5.5",src="Laporan penutupan flok")
R(T3,f"{F}.CEK_BIAYA_FLOK",6,"Cek biaya flok model vs laporan penutupan","Flock cost model vs closing report check","Rp","CEK","MEMO",f"JUMLAH_p({E}.BIAYA_MASUK[h,p]) - {F}.LAP_TUTUP_FLOK[h]",dim="h",tie="T3",langkah="PR-E4.2; PR-E5.5",cat="Biaya flok menurut model terhadap laporan penutupan flok; hanya bulan AKTUAL")

# ---------------- PRD-07 peternakan ----------------
T3 = "L3-PRD-07"; F = "L3.PRD07"
KO7 = ["kelompok penggemukan sapi","kelompok induk perah","kelompok kambing dan domba"]
PK7 = ["hijauan","konsentrat","silase","mineral dan premiks"]; OB7 = ["obat dan vitamin","vaksin"]
R(T3,f"{F}.KOHORT",2,"Anggota kelompok ternak","Livestock group members","daftar","DIMENSI","TEKS",dim="h",masuk=f"{E}.KOHORT",langkah="PR-E1.1",cat="; ".join(KO7))
R(T3,f"{F}.KANDANG",2,"Anggota pen","Pen members","daftar","DIMENSI","TEKS",dim="s",masuk=f"{E}.KANDANG",langkah="PR-E6.1",cat="pen penggemukan; kandang induk perah; kandang kambing dan domba")
R(T3,f"{F}.PRODUK",3,"Anggota produk","Product members","daftar","DIMENSI","TEKS",dim="p",masuk=f"{E}.PRODUK",langkah="PR-E5.1",cat="ternak hidup jual; karkas dan daging; susu segar mutu baik; susu segar mutu standar")
R(T3,f"{F}.KANAL",3,"Anggota kanal","Channel members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="PR-E5.1",cat="pedagang ternak dan jagal; rumah potong dan pengolah daging; pengolah susu dan koperasi; ritel dan horeka")
R(T3,f"{F}.BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="PR-E2.1",cat="; ".join(PK7+OB7+["alas kandang"]))

R(T3,f"{F}.EKOR_MASUK",2,"Ekor bakalan atau induk masuk","Head placed","ekor","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.MASUK",langkah="PR-E1.1",src="Surat jalan dan nomor eartag")
R(T3,f"{F}.BOBOT_KIRIM",2,"Bobot hidup per ekor saat dikirim","Live weight per head shipped","kg/ekor","ASUMSI","TARIF",dim="h",langkah="PR-E1.1",src="Timbangan asal")
R(T3,f"{F}.SUSUT_PERJALANAN",2,"Susut perjalanan","Transit shrink","%","ASUMSI","TARIF",dim="h",langkah="PR-E1.4",src="Selisih timbang asal dan tiba",cat="Selisih relatif bobot kirim dan bobot tiba")
R(T3,f"{F}.BOBOT_TIBA",2,"Bobot hidup per ekor saat tiba","Live weight per head on arrival","kg/ekor","RUMUS","TARIF",f"{F}.BOBOT_KIRIM[h] * (L1.0.SATU - {F}.SUSUT_PERJALANAN[h])",dim="h",masuk=f"{E}.BOBOT_MASUK",ue="kg",langkah="PR-E1.1; PR-E1.4")
R(T3,f"{F}.UMUR_MASUK_HARI",2,"Umur saat masuk","Age at placement","hari","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.UMUR_MASUK",langkah="PR-E1.1")
R(T3,f"{F}.DOSIS_KARANTINA",5,"Obat dan vaksin karantina per ekor","Quarantine medicine per head","satuan/ekor","ASUMSI","TARIF",dim="h,m",masuk=f"{E}.DOSIS_MASUK",langkah="PR-E1.2",src="Catatan karantina")
R(T3,f"{F}.HARGA_BAKALAN_KG",6,"Harga bakalan per kg hidup kirim","Feeder price per kg live shipped","Rp/kg","ASUMSI","TARIF",dim="h",langkah="PR-E1.3",src="Faktur pembelian bakalan")
R(T3,f"{F}.HARGA_BAKALAN_EKOR",6,"Harga bakalan per ekor","Feeder price per head","Rp/ekor","RUMUS","TARIF",f"{F}.HARGA_BAKALAN_KG[h] * {F}.BOBOT_KIRIM[h]",dim="h",masuk=f"{E}.HARGA_MASUK",ue="bk",langkah="PR-E1.3")
R(T3,f"{F}.BIAYA_BAKALAN_KG_MASUK",6,"Biaya bakalan per kg hidup masuk","Feeder cost per kg live placed","Rp/kg","RUMUS","TARIF",f"{F}.HARGA_BAKALAN_EKOR[h] / {F}.BOBOT_TIBA[h]",dim="h",langkah="PR-E1.3; PR-E1.4")
R(T3,f"{F}.BK_EKOR_HARI",5,"Konsumsi bahan kering per ekor per hari","Dry matter intake per head per day","kg/ekor-hari","ASUMSI","TARIF",dim="h",langkah="PR-E2.1",src="Formula ransum")
R(T3,f"{F}.PORSI_RANSUM",5,"Porsi bahan dalam ransum bahan kering","Ration share on dry matter","%","ASUMSI","TARIF",dim="h,m",langkah="PR-E2.1",src="Formula ransum")
R(T3,f"{F}.FAKTOR_SEGAR",5,"Kg segar per kg bahan kering","Fresh kg per dry matter kg","kg/kg","ASUMSI","TARIF",dim="m",langkah="PR-E2.1",src="Analisis proksimat bahan")
R(T3,f"{F}.OBAT_EKOR_HARI",5,"Obat dan vitamin per ekor per hari","Medicine per head per day","satuan/ekor-hari","ASUMSI","TARIF",dim="h,m",langkah="PR-E3.2",src="Catatan pengobatan",cat="Isi untuk anggota obat; kosong untuk ransum")
R(T3,f"{F}.KONS_BAHAN",5,"Pemakaian bahan per ekor-hari","Material use per head-day","satuan/ekor-hari","RUMUS","TARIF",f"{F}.BK_EKOR_HARI[h] * {F}.PORSI_RANSUM[h,m] * {F}.FAKTOR_SEGAR[m] + {F}.OBAT_EKOR_HARI[h,m]",dim="h,m",masuk=f"{E}.KONS_EKOR_HARI",ue="fcr",langkah="PR-E2.1; PR-E2.2",cat="Ransum dalam kg segar per ekor-hari; obat dalam satuan belinya")
R(T3,f"{F}.PAKAN_GUDANG",5,"Ransum dikirim ke pen","Ration issued to pens","satuan","AKTUAL","KUANTITAS",dim="m",langkah="PR-E2.2",src="Lembar pemberian pakan dan kartu stok")
R(T3,f"{F}.BIAYA_PAKAN_EKOR",5,"Biaya pakan per ekor","Feed cost per head","Rp/ekor","RUMUS","TARIF",f"({feed_sum(E+'.BIAYA_BAHAN',PK7)}) / ({E}.MASUK_KUM[h])",dim="h",ue="fd",langkah="PR-E2.3",cat="Biaya pakan bulan ini dibagi ekor masuk kumulatif")
R(T3,f"{F}.BIAYA_RANSUM_KG_BK",5,"Biaya ransum per kg bahan kering","Ration cost per dry matter kg","Rp/kg","RUMUS","TARIF",f"({feed_sum(E+'.BIAYA_BAHAN',PK7)}) / ({E}.EKOR_HARI[h] * {F}.BK_EKOR_HARI[h])",dim="h",langkah="PR-E2.1")
R(T3,f"{F}.BIAYA_PAKAN_EKOR_HARI",5,"Biaya pakan per ekor-hari","Feed cost per head-day","Rp/ekor-hari","RUMUS","TARIF",f"({feed_sum(E+'.BIAYA_BAHAN',PK7)}) / {E}.EKOR_HARI[h]",dim="h",langkah="PR-E2.3")
R(T3,f"{F}.ADG_KG",2,"Pertambahan bobot harian","Average daily gain","kg/hari","ASUMSI","TARIF",dim="h",masuk=f"{E}.ADG",langkah="PR-E3.1",src="Timbang periodik per pen")
R(T3,f"{F}.FCR_HIDUP",5,"Konversi pakan bahan kering","Dry matter feed conversion","kg/kg","RUMUS","TARIF",f"({E}.EKOR_HARI[h] * {F}.BK_EKOR_HARI[h]) / {E}.PERTAMBAHAN_KG[h]",dim="h",ue="fcr",langkah="PR-E3.1",cat="Kg bahan kering dibagi pertambahan kg hidup")
R(T3,f"{F}.MORT_BULANAN",2,"Mortalitas bulanan","Monthly mortality","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.MORT_PCT",ue="mort",langkah="PR-E3.2",src="Catatan kesehatan ternak")
R(T3,f"{F}.CULL_SAKIT",2,"Ekor sakit disingkirkan","Sick head culled","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.CULL_PCT",langkah="PR-E3.2",src="Catatan kesehatan ternak")
R(T3,f"{F}.BEBAN_KEMATIAN",6,"Beban kematian ternak","Livestock mortality expense","Rp","RUMUS","SUBTOTAL",f"JUMLAH_h({E}.KEMATIAN_RP[h])",fref="F5",langkah="PR-E3.2",fsli="Beban pokok – kematian ternak")
R(T3,f"{F}.PORSI_KAPITAL_FASE",6,"Porsi biaya dikapitalisasi menurut fase","Capitalised cost share by phase","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.PORSI_KAPITAL",langkah="PR-E3.5; PR-E6.2",cat="Penuh pada penggemukan; kosong pada induk yang sedang laktasi")
R(T3,f"{F}.BIAYA_KG_HIDUP",6,"Biaya akumulasi per kg hidup","Accumulated cost per kg live","Rp/kg","RUMUS","TARIF",f"{E}.BIO_BIAYA[h] / {E}.KG_HIDUP[h]",dim="h",langkah="PR-E3.5")
R(T3,f"{F}.ASET_BIOLOGIS",6,"Aset biologis ternak","Livestock biological assets","Rp","RUMUS","SUBTOTAL",f"JUMLAH_h({E}.BIO_TOTAL[h])",fref="F2",langkah="PR-E1.3; PR-E3.5; PR-E6.3",fsli="Aset biologis – ternak")
R(T3,f"{F}.PERSEDIAAN_PAKAN_OBAT",5,"Persediaan pakan dan obat","Feed and medicine inventory","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.SALDO_BAHAN[m])",fref="F3",langkah="PR-E2.2; PR-E3.2",fsli="Persediaan pakan dan obat")
R(T3,f"{F}.LITER_EKOR_LAKTASI",2,"Susu per ekor laktasi per hari","Milk per lactating head per day","liter/ekor-hari","ASUMSI","TARIF",dim="h",masuk=f"{E}.HASIL_EKOR_HARI",langkah="PR-E4.1",src="Catatan pemerahan harian")
R(T3,f"{F}.BERAT_LITER",2,"Berat per liter susu","Weight per litre of milk","kg/liter","ASUMSI","TARIF",dim="h",masuk=f"{E}.BERAT_HASIL",langkah="PR-E4.1",src="Uji berat jenis susu")
R(T3,f"{F}.PORSI_LAKTASI",2,"Porsi ekor laktasi terhadap total induk","Lactating share of total dams","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.PORSI_PRODUKTIF",langkah="PR-E4.3",src="Daftar status reproduksi")
R(T3,f"{F}.BAURAN_MUTU",6,"Bauran produk menurut mutu susu","Product mix by milk quality","%","ASUMSI","TARIF",dim="h,p",masuk=f"{E}.BAURAN_HASIL",langkah="PR-E4.2",src="Hasil uji lemak, SNF, dan TPC",cat="Mutu susu menentukan harga; kohort penggemukan kosong")
R(T3,f"{F}.HARGA_LITER_MUTU",3,"Harga susu per liter menurut mutu","Milk price per litre by quality","Rp/liter","ASUMSI","TARIF",dim="p,c",langkah="PR-E4.2",src="Perjanjian harga mutu dengan pengolah",cat="Hanya anggota produk susu")
R(T3,f"{F}.HARGA_KG_TERNAK",3,"Harga ternak hidup dan karkas per kg","Live and carcass price per kg","Rp/kg","ASUMSI","TARIF",dim="p,c",langkah="PR-E5.1",src="Harga pasar hewan dan karkas",cat="Hanya anggota produk ternak hidup dan karkas")
R(T3,f"{F}.HARGA_JUAL",3,"Harga jual per kg","Selling price per kg","Rp/kg","RUMUS","TARIF",f"{F}.HARGA_KG_TERNAK[p,c] + {F}.HARGA_LITER_MUTU[p,c] / {F}.BERAT_LITER[h=kelompok induk perah]",dim="p,c",masuk=f"{E}.HARGA",ue="pr",langkah="PR-E4.2; PR-E5.1",cat="Harga susu per liter dibagi berat per liter")
R(T3,f"{F}.BIAYA_PER_LITER",6,"Biaya per liter susu","Cost per litre of milk","Rp/liter","RUMUS","TARIF",f"{E}.BIAYA_HASIL[h=kelompok induk perah] / {E}.HASIL_UNIT[h=kelompok induk perah]",langkah="PR-E4.3")
R(T3,f"{F}.UMUR_AFKIR_INDUK",6,"Umur afkir induk","Dam culling age","hari","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.UMUR_AFKIR",langkah="PR-E4.3",src="Kebijakan afkir induk",cat="Dasar amortisasi induk selama sisa masa laktasi")
R(T3,f"{F}.PERSEDIAAN_SUSU",6,"Persediaan susu","Milk inventory","Rp","RUMUS","SUBTOTAL",f"{E}.SALDO_HASIL[p=susu segar mutu baik] + {E}.SALDO_HASIL[p=susu segar mutu standar]",fref="F6",langkah="PR-E4.3",fsli="Persediaan susu dan beban pokok susu")
R(T3,f"{F}.PORSI_JUAL",2,"Porsi ekor dijual atau dipotong","Share sold or slaughtered","%","ASUMSI","TARIF",dim="h",masuk=f"{E}.PORSI_PANEN",langkah="PR-E5.1")
R(T3,f"{F}.BAURAN_JUAL",6,"Bauran hidup dan karkas dari ternak dijual","Live and carcass mix of head sold","%","ASUMSI","TARIF",dim="h,p",masuk=f"{E}.BAURAN_PANEN",langkah="PR-E5.1; PR-E5.3")
R(T3,f"{F}.PERSEN_KARKAS",6,"Persentase karkas","Carcass yield","%","ASUMSI","TARIF",langkah="PR-E5.3",src="Timbang karkas rumah potong")
R(T3,f"{F}.SUSUT_POTONG",6,"Susut pemotongan","Slaughter loss","%","RUMUS","TARIF",f"L1.0.SATU - {F}.PERSEN_KARKAS",masuk=f"{E}.SUSUT_PROSES[p=karkas dan daging]",langkah="PR-E5.3",cat="Selisih relatif kg hidup dan kg karkas")
R(T3,f"{F}.BOBOT_JUAL",2,"Berat jual rata-rata","Average selling weight","kg/ekor","RUMUS","TARIF",f"{E}.BOBOT[h]",dim="h",ue="kg",langkah="PR-E5.1")
R(T3,f"{F}.HARI_PELIHARA",2,"Hari pelihara","Days on feed","hari","RUMUS","KUANTITAS",f"{E}.UMUR[h] - {E}.UMUR_MASUK[h]",dim="h",ue="day",langkah="PR-E5.1")
R(T3,f"{F}.NILAI_JUAL_EKOR",3,"Nilai jual per ekor","Sale value per head","Rp/ekor","RUMUS","TARIF",f"{E}.BOBOT[h] * {E}.HARGA_NETO[p=ternak hidup jual]",dim="h",ue="rev",langkah="PR-E5.1; PR-E5.3")
R(T3,f"{F}.BIAYA_EKOR_HIDUP",6,"Biaya akumulasi per ekor","Accumulated cost per head","Rp/ekor","RUMUS","TARIF",f"{E}.BIAYA_EKOR[h]",dim="h",ue="c",langkah="PR-E5.4")
R(T3,f"{F}.BIAYA_KG_JUAL",6,"Biaya per kg jual","Cost per kg sold","Rp/kg","RUMUS","TARIF",f"{E}.BIAYA_EKOR[h] / {E}.BOBOT[h]",dim="h",langkah="PR-E5.4")
R(T3,f"{F}.MARGIN_EKOR",6,"Margin per ekor","Margin per head","Rp/ekor","RUMUS","TARIF",f"{F}.NILAI_JUAL_EKOR[h] - {F}.BIAYA_EKOR_HIDUP[h]",dim="h",ue="m",langkah="PR-E5.4")
R(T3,f"{F}.HPP_TERNAK",6,"Beban pokok penjualan ternak","Livestock cost of sales","Rp","RUMUS","SUBTOTAL",f"{E}.HPP[p=ternak hidup jual] + {E}.HPP[p=karkas dan daging]",fref="F4",langkah="PR-E5.4",fsli="Beban pokok penjualan – ternak")
R(T3,f"{F}.PENDAPATAN_TERNAK_SUSU",3,"Pendapatan ternak dan susu","Livestock and milk revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c]))",fref="F1",langkah="PR-E4.2; PR-E5.1",fsli="Pendapatan usaha – ternak dan susu")
R(T3,f"{F}.KAP_PEN",2,"Kapasitas ekor per pen","Head capacity per pen","ekor/kandang","ASUMSI","TARIF",dim="s",masuk=f"{E}.KAP_EKOR",langkah="PR-E6.1",src="Spesifikasi pen")
R(T3,f"{F}.JML_PEN",2,"Jumlah pen","Number of pens","unit","ASUMSI","KUANTITAS",dim="s",masuk=f"{E}.JML_KANDANG",langkah="PR-E6.1")
R(T3,f"{F}.HARI_KOSONG_PEN",2,"Hari pen kosong","Pen empty days","hari","ASUMSI","KUANTITAS",dim="s",masuk=f"{E}.HARI_KOSONG",langkah="PR-E6.1",src="Jadwal istirahat pen")
R(T3,f"{F}.PEN_KELOMPOK",2,"Pen tempat kelompok","Pen housing the group","teks","ASUMSI","TEKS",dim="h",masuk=f"{E}.KANDANG_H",langkah="PR-E6.1",cat="pen penggemukan; kandang induk perah; kandang kambing dan domba")
R(T3,f"{F}.UTIL_PEN",2,"Utilisasi pen","Pen utilisation","%","RUMUS","TARIF",f"{E}.UTILISASI[s]",dim="s",langkah="PR-E6.1",cat="Ekor-hari terisi dibagi kapasitas ekor-hari")
R(T3,f"{F}.UPAH_EKOR_HARI_TARIF",9,"Upah borongan pen per ekor-hari","Pen piece wage per head-day","Rp/ekor-hari","ASUMSI","TARIF",dim="s",sifat="VAR",masuk=f"{E}.TARIF_UPAH_EKOR",langkah="PR-E6.2",src="Daftar upah borongan")
R(T3,f"{F}.JAM_ORANG_EKOR_HARI_L3",9,"Jam orang pen per ekor-hari","Pen labour hours per head-day","jam/ekor-hari","ASUMSI","TARIF",dim="h",masuk=f"{E}.JAM_ORANG_EKOR_HARI",langkah="PR-E6.2",src="Lembar kerja pen")
R(T3,f"{F}.UPAH_PER_EKOR_HARI",9,"Upah per ekor-hari","Labour per head-day","Rp/ekor-hari","RUMUS","TARIF",f"{E}.UPAH_H[h] / {E}.EKOR_HARI[h]",dim="h",langkah="PR-E6.2")
R(T3,f"{F}.LUAS_PEN_KELOMPOK",4,"Luas pen per kelompok","Pen area per group","m²","ASUMSI","KUANTITAS",dim="h",masuk=f"{E}.LUAS_H",langkah="PR-E6.3",src="Denah pen")
R(T3,f"{F}.OVH_PER_EKOR_HARI",4,"Overhead per ekor-hari","Overhead per head-day","Rp/ekor-hari","RUMUS","TARIF",f"{E}.OVH_H[h] / {E}.EKOR_HARI[h]",dim="h",langkah="PR-E6.3")
R(T3,f"{F}.UPAH_OVH_EKOR",4,"Upah dan overhead per ekor","Labour and overhead per head","Rp/ekor","RUMUS","TARIF",f"({E}.UPAH_H[h] + {E}.OVH_H[h]) / {E}.MASUK_KUM[h]",dim="h",ue="oh",langkah="PR-E6.2; PR-E6.3")
R(T3,f"{F}.EKOR_FISIK",2,"Ekor hitung fisik per pen","Physical head count","ekor","AKTUAL","KUANTITAS",dim="h",langkah="PR-E3.2",src="Hitung fisik ternak per pen")
R(T3,f"{F}.CEK_EKOR",2,"Cek keseimbangan ekor","Head balance check","ekor","CEK","MEMO",f"{E}.POP[h] - {F}.EKOR_FISIK[h]",dim="h",tie="T1",langkah="PR-E3.2",cat="Awal tambah masuk dan lahir dikurangi mati, culling, dan jual dibanding hitung fisik; hanya bulan AKTUAL")
R(T3,f"{F}.CEK_PAKAN",5,"Cek ransum keluar gudang vs pemberian per pen","Ration issue vs pen feeding check","satuan","CEK","MEMO",f"{E}.PAKAI_M[m] - {F}.PAKAN_GUDANG[m]",dim="m",tie="T2",langkah="PR-E2.2",cat="Hanya bulan AKTUAL")
R(T3,f"{F}.REG_BIO_KELOMPOK",6,"Biaya akumulasi menurut register kelompok","Accumulated cost per group register","Rp","AKTUAL","SALDO",dim="h",fsli="Aset biologis",akun="ASET_BIO_BIAYA",langkah="PR-E4.3; PR-E5.4",src="Register kelompok ternak")
R(T3,f"{F}.CEK_BIAYA_KELOMPOK",6,"Cek biaya akumulasi kelompok model vs register","Group accumulated cost model vs register check","Rp","CEK","MEMO",f"{E}.BIO_BIAYA[h] - {F}.REG_BIO_KELOMPOK[h]",dim="h",tie="T3",langkah="PR-E4.3; PR-E5.4",cat="Saldo biaya akumulasi kelompok menurut model terhadap register kelompok; hanya bulan AKTUAL")

# ======================= tulis berkas =======================
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows))
with open(os.path.join(BP, "akun-tambahan-K4.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader(); w.writerows(BARU.values())
print("akun baru", len(BARU))

# ======================= PETA tinjauan =======================
NAMA_BAG = {2:"kapasitas dan populasi",3:"harga dan pendapatan",4:"biaya dan pool",5:"bahan dan pemakaian",6:"aset biologis, biaya kohort, dan persediaan",9:"SDM dan upah",15:"laporan"}
EXTRA = {  # langkah -> baris engine pendukung
 "PR-E1.2":["BELI_MASUK","BIO_BIAYA"],"PR-E1.3":["BIO_BIAYA"],"PR-E2.1":["PAKAI","BIAYA_BAHAN","SALDO_BAHAN"],
 "PR-E2.2":["MATI","CULL","POP","DEPLESI_KUM","PDPT_AFKIR"],"PR-E2.3":["PAKAI_RP","KAPITAL"],"PR-E2.6":["BIO_BIAYA","BIAYA_EKOR"],
 "PR-E3.1":["HASIL_UNIT","HASIL_KG"],"PR-E3.2":["HASIL_UNIT"],"PR-E3.3":["PAKAI_M","HASIL_KG"],
 "PR-E4.1":["PROD_KG","BIAYA_MASUK","PDPT_KOTOR"],"PR-E4.2":["AMORT","HPP_KG","SALDO_HASIL"],"PR-E4.3":["SUSUT_KG","SUSUT_RP"],
 "PR-E5.1":["PANEN","PANEN_KG","PDPT_NETO"],"PR-E5.2":["PERTAMBAHAN_KG","FCR"],"PR-E5.4":["BIAYA_PLASMA","UTANG_PLASMA"],
 "PR-E5.5":["PANEN_RP","HPP","ADJ_LEPAS","NW_UKUR","NW","UBAH_NW","ADJ_NW"],"PR-E6.1":["KAP_EKOR_HARI","EKOR_HARI_S","UTILISASI","CEK_KAP"],
 "PR-E6.2":["UPAH_H","UPAH_VARIABEL"],"PR-E6.3":["OVH_H","ALOKASI","POOL_NILAI"],
 "PR-E3.5":["BIO_BIAYA"],"PR-E5.3":["PROD_KG"],"PR-E5.4b":[],"PR-E1.4":[],"PR-E1.1":["MASUK","POP"]}
spec = json.load(open(SPEC, encoding="utf-8"))
SUBS = {"PRD-06": "PRD-06-poultry-and-eggs", "PRD-07": "PRD-07-livestock"}
CATATAN = {
 ("PRD-06","PR-E2.3"): "Keseragaman (%) adalah indikator mutu dan tidak menggerakkan uang; tidak dimodelkan. Bobot dan OVK terpetakan",
 ("PRD-07","PR-E4.2"): "Lemak, SNF, dan TPC tidak menjadi baris; efek uangnya masuk lewat bauran mutu dan harga per liter menurut mutu",
 ("PRD-07","PR-E1.2"): "Ekor dipisah tidak menggerakkan uang sendiri; efeknya lewat kematian dan culling (E3.2); obat karantina terpetakan",
 ("PRD-07","PR-E3.2"): "Ekor sakit dimodelkan sebagai culling; obat terpakai lewat OBAT_EKOR_HARI",
}
for kode, key in SUBS.items():
    regs = list(csv.DictReader(open(os.path.join(BP, f"registry-L3-{kode}.csv"), encoding="utf-8")))
    eng = {r["id"] for r in ROWS["L2-E4"]}
    byid = {r["id"]: r for r in regs}
    peta = list(csv.DictReader(open(os.path.join(PETA, f"PETA-{kode}.csv"), encoding="utf-8")))
    out = []
    for r in peta:
        lang = r["langkah"]; ids = []
        if re.fullmatch(r"PR-E\d+\.\d+", lang):
            ids = [x["id"] for x in regs if lang in [t.strip() for t in x["langkah"].split(";")] and x["tipe"] != "DIMENSI"]
        elif lang.startswith("ue:"):
            ids = [x["id"] for x in regs if lang[3:] in [t.strip() for t in x["ue_node"].split(";")]]
        elif re.fullmatch(r"F\d+", lang):
            ids = [x["id"] for x in regs if lang in [t.strip() for t in x["fsli_ref"].split(";")]]
        ex = [f"{E}.{s}" for s in EXTRA.get(lang, []) if f"{E}.{s}" in eng] if re.fullmatch(r"PR-E\d+\.\d+", lang) else []
        allids = ids + ex
        if ids:
            r["status"] = "TERPETAKAN"; r["baris_bp"] = "; ".join(allids)
            bag = int(byid[ids[0]]["bagian"]) if ids[0] in byid else 6
            if lang.startswith("F"): bag = 15
            r["bagian_bp"] = bag; r["nama_bagian"] = NAMA_BAG.get(bag, r["nama_bagian"])
        else:
            r["status"] = "BELUM"; r["baris_bp"] = ""
            r["catatan"] = "Tidak ada baris lapis 3 untuk langkah ini"
        c = CATATAN.get((kode, lang))
        if c: r["catatan"] = c
        out.append(r)
    with open(os.path.join(PETA, f"PETA-{kode}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(peta[0].keys())); w.writeheader(); w.writerows(out)
    from collections import Counter
    print("PETA", kode, dict(Counter(r["status"] for r in out)))
