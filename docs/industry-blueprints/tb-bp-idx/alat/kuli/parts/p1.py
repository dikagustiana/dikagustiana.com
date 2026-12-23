"""Kuli K3: engine E3 (konversi yield) dan lapis 3 untuk PRD-01, 02, 05, 11, 12, 14, 16, 19, 45.
Tanpa angka bisnis. Keluaran: registry-L2-E3.csv, registry-L3-<KODE>.csv, akun-tambahan-K3.csv, PETA-<KODE>.csv."""
import csv, json, os, re
BP = "/home/claude/kerja/bp"
PETA_IN = "/home/claude/alat/kuli/K3/peta_asli"
PETA_REF = "/home/claude/kerja/peta"
PETA_OUT = "/home/claude/kerja/peta"
SPEC = "/home/claude/kerja/spec56.json"

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}
BARU = {}

def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
    BARU[kunci] = AKUN[kunci]

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "",
        sumber_aktual=src, catatan=cat))

# akun yang sudah ada
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"])
# akun baru milik K3
A("PERS_IKUTAN", "Persediaan produk ikutan", 2, "aset")
A("HPP_IKUTAN", "Beban pokok – produk ikutan", 2, "beban")

POOLS_TUNAI=[("LISTRIK","Listrik pabrik","Factory electricity","SEMI","JAM_MESIN","EXP E-B"),
    ("AIR","Air dan utilitas pabrik","Factory water and utilities","SEMI","JAM_MESIN","EXP E-B"),
    ("PEML_MESIN","Pemeliharaan mesin","Machinery maintenance","SEMI","JAM_MESIN","FA FA-E"),
    ("PEML_BANG","Pemeliharaan bangunan pabrik","Factory building maintenance","TETAP","LUAS","FA FA-E"),
    ("RT_PABRIK","Rumah tangga pabrik","Factory housekeeping","TETAP","JAM_ORANG","EXP E-E"),
    ("MUTU","Mutu, laboratorium, sanitasi","Quality, lab, sanitation","TETAP","VOL_OUTPUT","PRD PR-F"),
    ("ASURANSI_PABRIK","Asuransi pabrik","Factory insurance","TETAP","JAM_MESIN","ACR A")]

IFK=[("PDPT_NETO","Pendapatan bersih per kanal","Net revenue by channel","Rp","SUBTOTAL","c"),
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

# ======================= ENGINE E3 (konversi yield) =======================
T="L2-E3"; E="L2.E3"
ekspor_if(T,E,{"PDPT_NETO":f"JUMLAH_p({E}.PDPT_NETO[p,c])","DASAR_PIUTANG":f"JUMLAH_p({E}.PDPT_NETO[p,c])",
  "PDPT_SAMPINGAN":f"JUMLAH_b({E}.PDPT_IKUTAN[b])","VOL_JUAL":f"JUMLAH_p({E}.VOL_JUAL_BP[p,c])",
  "HPP":f"JUMLAH_p({E}.HPP[p]) + {E}.IDLE + {E}.VARIANS + JUMLAH_p({E}.AFKIR[p]) + JUMLAH_b({E}.HPP_IKUTAN[b])",
  "HPP_VAR":f"JUMLAH_p({E}.HPP_VAR[p])","BELI":f"JUMLAH_m({E}.BELI_RP[m])",
  "SALDO_PERSEDIAAN":f"JUMLAH_m({E}.SALDO_BAHAN[m]) + JUMLAH_p({E}.SALDO_WIP[p]) + JUMLAH_p({E}.SALDO_JADI[p]) + JUMLAH_b({E}.SALDO_IKUTAN[b])",
  "ASET_OPS_LAIN":"L1.0.NOL","LIAB_OPS_LAIN":"L1.0.NOL","PL_LAIN":"L1.0.NOL",
  "UPAH_VARIABEL":f"{E}.UPAH_VARIABEL","HC_BUTUH":f"JUMLAH_s({E}.HC_STASIUN[s])","HC_HARIAN":f"{E}.HC_HARIAN",
  "OVH_TUNAI":f"{E}.POOL_TUNAI + JUMLAH_p({E}.ENERGI[p])",
  "BEBAN_JUAL_ENGINE":f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c]) + JUMLAH_b({E}.BEBAN_JUAL_IKUTAN[b])"})

# ---- bagian 2: kapasitas, rendemen per tahap, neraca massa ----
R(T,f"{E}.STASIUN",2,"Tahap proses","Process stage","daftar","DIMENSI","TEKS",dim="s",langkah="PRD PR-E",cat="Urutan anggota = urutan proses dari bahan masuk ke barang jadi")
R(T,f"{E}.LINI",2,"Jumlah lini per tahap","Lines per stage","lini","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-G")
R(T,f"{E}.KAP_JAM",2,"Kapasitas input per jam per lini","Rated input capacity per line-hour","unit/jam","ASUMSI","TARIF",dim="s",langkah="PRD PR-G",src="Spesifikasi mesin",cat="Dalam satuan input tahap itu, bukan output")
R(T,f"{E}.JAM_SHIFT",2,"Jam efektif per shift","Effective hours per shift","jam","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-G")
R(T,f"{E}.SHIFT",2,"Shift per hari","Shifts per day","shift","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-A")
R(T,f"{E}.HENTI_PCT",2,"Waktu henti dan ganti jenis","Downtime and changeover","%","ASUMSI","TARIF",dim="s",langkah="PRD PR-G",src="Lembar waktu henti")
R(T,f"{E}.JAM_TERSEDIA",2,"Jam mesin tersedia","Available machine hours","jam","RUMUS","KUANTITAS",f"L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.LINI[s] * (L1.0.SATU - {E}.HENTI_PCT[s])",dim="s")
R(T,f"{E}.KAP_BULAN",2,"Kapasitas input per bulan","Monthly input capacity","unit","RUMUS","KUANTITAS",f"{E}.JAM_TERSEDIA[s] * {E}.KAP_JAM[s]",dim="s")
R(T,f"{E}.CEK_KAP_UNIT",2,"Cek kapasitas input per bulan","Input capacity check","unit","CEK","MEMO",f"MIN(L1.0.NOL, {E}.KAP_BULAN[s] - JUMLAH_p({E}.INPUT_STASIUN[p,s]))",dim="s",cat="Negatif berarti beban input melebihi kapasitas tahap")
R(T,f"{E}.REND_PCT",6,"Rendemen produk utama per tahap","Main product yield by stage","%","ASUMSI","TARIF",dim="p,s",langkah="PRD PR-E; PRD PR-F",src="Lembar hasil batch",cat="Unit keluar bagus ÷ unit masuk tahap; kosong berarti tahap tidak dilalui produk itu dan dianggap rendemen penuh")
R(T,f"{E}.IKUTAN",3,"Produk ikutan dan limbah bernilai","By-product and valuable waste","daftar","DIMENSI","TEKS",dim="b",langkah="PRD PR-F",cat="Diisi lapis khusus; dinilai pada nilai realisasi neto")
R(T,f"{E}.KOEF_IKUTAN",6,"Porsi produk ikutan dari input tahap","By-product share of stage input","%","ASUMSI","TARIF",dim="p,b,s",langkah="PRD PR-F",src="Lembar hasil batch",cat="Kosong bila tahap tidak menghasilkan produk ikutan")
R(T,f"{E}.SUSUT_PCT",6,"Susut tak terpakai per tahap","Unrecovered loss by stage","%","RUMUS","TARIF",f"L1.0.SATU - {E}.REND_PCT[p,s] - JUMLAH_b({E}.KOEF_IKUTAN[p,b,s])",dim="p,s",cat="Sisa input setelah produk utama dan produk ikutan")
R(T,f"{E}.CEK_REND",6,"Cek rendemen dan produk ikutan tidak melebihi input","Yield plus by-product within input check","%","CEK","MEMO",f"MIN(L1.0.NOL, L1.0.SATU - {E}.REND_PCT[p,s] - JUMLAH_b({E}.KOEF_IKUTAN[p,b,s]))",dim="p,s",cat="Negatif berarti jumlah porsi melebihi input")
R(T,f"{E}.INPUT_STASIUN",2,"Unit masuk tahap","Units entering stage","unit","RUMUS","KUANTITAS",f"{E}.VOL_PROD[p] / PRODUK_HILIR_s({E}.REND_PCT[p,s])",dim="p,s",cat="Output bagus dibagi perkalian rendemen dari tahap ini ke hilir")
R(T,f"{E}.OUTPUT_STASIUN",2,"Unit keluar tahap","Units leaving stage","unit","RUMUS","KUANTITAS",f"{E}.INPUT_STASIUN[p,s] * {E}.REND_PCT[p,s]",dim="p,s")
R(T,f"{E}.IKUTAN_STASIUN",6,"Produk ikutan terbentuk per tahap","By-product formed by stage","unit","RUMUS","KUANTITAS",f"{E}.INPUT_STASIUN[p,s] * {E}.KOEF_IKUTAN[p,b,s]",dim="p,b,s")
R(T,f"{E}.SUSUT_UNIT",6,"Susut tak terpakai per tahap","Unrecovered loss units by stage","unit","RUMUS","KUANTITAS",f"{E}.INPUT_STASIUN[p,s] * {E}.SUSUT_PCT[p,s]",dim="p,s")
R(T,f"{E}.CEK_MASSA",6,"Cek neraca massa per tahap","Stage mass balance check","unit","CEK","MEMO",f"{E}.INPUT_STASIUN[p,s] - {E}.OUTPUT_STASIUN[p,s] - JUMLAH_b({E}.IKUTAN_STASIUN[p,b,s]) - {E}.SUSUT_UNIT[p,s]",dim="p,s",cat="Masuk sama dengan keluar bagus, produk ikutan, dan susut")
R(T,f"{E}.INPUT_UNIT",6,"Input produksi pada tahap pertama","Input at first stage","unit","RUMUS","KUANTITAS",f"PERTAMA_s({E}.INPUT_STASIUN[p,s])",dim="p")
R(T,f"{E}.CEK_MASSA_RANTAI",6,"Cek neraca massa sepanjang rantai","Chain mass balance check","unit","CEK","MEMO",f"{E}.INPUT_UNIT[p] - {E}.VOL_PROD[p] - JUMLAH_s(JUMLAH_b({E}.IKUTAN_STASIUN[p,b,s]) + {E}.SUSUT_UNIT[p,s])",dim="p",cat="Bahan masuk tahap pertama sama dengan barang jadi, produk ikutan, dan susut semua tahap")
R(T,f"{E}.JAM_MESIN_UNIT",2,"Jam mesin per unit masuk","Machine hours per input unit","jam/unit","ASUMSI","TARIF",dim="p,s",langkah="PRD PR-B")
R(T,f"{E}.JAM_MESIN",2,"Jam mesin dibutuhkan","Machine hours required","jam","RUMUS","KUANTITAS",f"JUMLAH_p({E}.INPUT_STASIUN[p,s] * {E}.JAM_MESIN_UNIT[p,s])",dim="s")
R(T,f"{E}.JAM_MESIN_P",2,"Jam mesin per produk","Machine hours by product","jam","RUMUS","KUANTITAS",f"JUMLAH_s({E}.INPUT_STASIUN[p,s] * {E}.JAM_MESIN_UNIT[p,s])",dim="p")
R(T,f"{E}.UTILISASI",2,"Utilisasi tahap","Stage utilisation","%","RUMUS","TARIF",f"{E}.JAM_MESIN[s] / {E}.JAM_TERSEDIA[s]",dim="s")
R(T,f"{E}.UTIL_PENENTU",2,"Utilisasi tahap penentu","Bottleneck utilisation","%","RUMUS","TARIF",f"MAKS_s({E}.UTILISASI[s])")
R(T,f"{E}.PENENTU",2,"Tahap penentu kapasitas","Bottleneck stage","teks","RUMUS","TEKS",f"ARGMAKS_s({E}.UTILISASI[s])")
R(T,f"{E}.CEK_KAP",2,"Cek kapasitas mesin","Machine capacity check","jam","CEK","MEMO",f"MIN(L1.0.NOL, {E}.JAM_TERSEDIA[s] - {E}.JAM_MESIN[s])",dim="s",cat="Negatif berarti target melebihi kapasitas")
R(T,f"{E}.ORANG_PER_LINI",2,"Operator per lini per shift","Operators per line-shift","orang","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-A; PAY P-A")
R(T,f"{E}.HC_STASIUN",2,"Kebutuhan operator","Operator requirement","orang","RUMUS","KUANTITAS",f"{E}.ORANG_PER_LINI[s] * {E}.LINI[s] * {E}.SHIFT[s]",dim="s")
R(T,f"{E}.HC_HARIAN",2,"Pekerja harian dan borongan","Daily and piece workers","orang","ASUMSI","KUANTITAS",langkah="PAY P-C")
R(T,f"{E}.JAM_ORANG_UNIT",2,"Jam orang per unit masuk","Labour hours per input unit","jam/unit","ASUMSI","TARIF",dim="p,s",langkah="PRD PR-H; PAY P-B")
R(T,f"{E}.JAM_ORANG",2,"Jam orang dibutuhkan","Labour hours required","jam","RUMUS","KUANTITAS",f"JUMLAH_p({E}.INPUT_STASIUN[p,s] * {E}.JAM_ORANG_UNIT[p,s])",dim="s")
R(T,f"{E}.JAM_ORANG_P",2,"Jam orang per produk","Labour hours by product","jam","RUMUS","KUANTITAS",f"JUMLAH_s({E}.INPUT_STASIUN[p,s] * {E}.JAM_ORANG_UNIT[p,s])",dim="p")
R(T,f"{E}.JAM_ORANG_TERSEDIA",2,"Jam orang tersedia","Labour hours available","jam","RUMUS","KUANTITAS",f"{E}.HC_STASIUN[s] * {E}.JAM_SHIFT[s] * L1.1.HARI_KERJA",dim="s")
R(T,f"{E}.CEK_JAM_ORANG",2,"Cek jam orang","Labour hours check","jam","CEK","MEMO",f"MIN(L1.0.NOL, {E}.JAM_ORANG_TERSEDIA[s] - {E}.JAM_ORANG[s])",dim="s")

# ---- bagian 3: volume, harga, pendapatan ----
R(T,f"{E}.PRODUK",3,"Produk","Product","daftar","DIMENSI","TEKS",dim="p",langkah="PRD PR-B")
R(T,f"{E}.KANAL",3,"Kanal atau pelanggan","Channel or customer","daftar","DIMENSI","TEKS",dim="c",langkah="R2C R-A")
R(T,f"{E}.VOL_JUAL",3,"Volume penjualan","Sales volume","unit","ASUMSI","KUANTITAS",dim="p,c",langkah="R2C R-C",src="Faktur penjualan",cat="Rata-rata aktual × pola musiman; target pelanggan bila ada kontrak")
R(T,f"{E}.VOL_JUAL_BP",3,"Volume penjualan setelah skenario","Sales volume after scenario","unit","RUMUS","KUANTITAS",f"{E}.VOL_JUAL[p,c] * (L1.0.SATU + L1.17.SKEN_VOL)",dim="p,c")
R(T,f"{E}.HARGA",3,"Harga jual daftar","List price","Rp/unit","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B",src="Daftar harga")
R(T,f"{E}.HARGA_BP",3,"Harga setelah skenario","Price after scenario","Rp/unit","RUMUS","TARIF",f"{E}.HARGA[p,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="p,c")
R(T,f"{E}.PDPT_KOTOR",3,"Pendapatan kotor","Gross revenue","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_BP[p,c] * {E}.HARGA_BP[p,c]",dim="p,c",fsli="Pendapatan – kotor",akun="PENJUALAN")
R(T,f"{E}.DISKON_PCT",3,"Potongan dan program dagang","Discounts and trade spend","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B")
R(T,f"{E}.DISKON",3,"Potongan penjualan","Sales discounts","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[p,c] * {E}.DISKON_PCT[p,c]",dim="p,c",fsli="Pendapatan – potongan",akun="POTONGAN")
R(T,f"{E}.KLAIM_PCT",3,"Klaim pelanggan","Customer claims rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
R(T,f"{E}.KLAIM",3,"Klaim pelanggan","Customer claims","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[p,c] * {E}.KLAIM_PCT[p,c]",dim="p,c",fsli="Pendapatan – klaim",akun="KLAIM")
R(T,f"{E}.RETUR_PCT",3,"Retur penjualan","Sales return rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
R(T,f"{E}.RETUR",3,"Retur penjualan","Sales returns","Rp","RUMUS","ARUS",f"({E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c]) * {E}.RETUR_PCT[p,c]",dim="p,c",fsli="Pendapatan – retur",akun="RETUR",cat="Barang retur dianggap rusak dan tidak kembali ke persediaan")
R(T,f"{E}.PDPT_NETO",3,"Pendapatan bersih","Net revenue","Rp","RUMUS","SUBTOTAL",f"{E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c] - {E}.KLAIM[p,c] - {E}.RETUR[p,c]",dim="p,c",fsli="Pendapatan")
R(T,f"{E}.VOL_JUAL_P",3,"Unit terjual per produk","Units sold by product","unit","RUMUS","KUANTITAS",f"JUMLAH_c({E}.VOL_JUAL_BP[p,c])",dim="p")
R(T,f"{E}.HARGA_NETO",3,"Harga bersih per unit","Net price per unit","Rp/unit","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[p,c]) / {E}.VOL_JUAL_P[p]",dim="p")
R(T,f"{E}.BEBAN_JUAL_LAIN",3,"Beban penjualan khusus","Engine-specific selling expense","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-E",fsli="Beban penjualan",akun="JUAL_KHUSUS",cat="Diisi lapis khusus bila ada; selain itu kosong")

# ---- produk ikutan: nilai realisasi neto, persediaan, penjualan ----
R(T,f"{E}.HARGA_IKUTAN",3,"Harga jual produk ikutan","By-product selling price","Rp/unit","ASUMSI","TARIF",dim="b",langkah="R2C R-B",src="Daftar harga")
R(T,f"{E}.BIAYA_IKUTAN_PCT",3,"Biaya olah dan jual produk ikutan","By-product selling and handling cost","%","ASUMSI","TARIF",dim="b",langkah="PRD PR-F",cat="Porsi dari harga jual; pengurang menuju nilai realisasi neto")
R(T,f"{E}.NRV_IKUTAN",3,"Nilai realisasi neto produk ikutan","By-product net realisable value","Rp/unit","RUMUS","TARIF",f"{E}.HARGA_IKUTAN[b] * (L1.0.SATU + L1.17.SKEN_HARGA) * (L1.0.SATU - {E}.BIAYA_IKUTAN_PCT[b])",dim="b",cat="Dasar kredit biaya bersama ke produk utama")
R(T,f"{E}.IKUTAN_UNIT",6,"Produk ikutan terbentuk per produk","By-product formed by product","unit","RUMUS","KUANTITAS",f"JUMLAH_s({E}.IKUTAN_STASIUN[p,b,s])",dim="p,b")
R(T,f"{E}.VOL_IKUTAN",6,"Produk ikutan terbentuk","By-product formed","unit","RUMUS","KUANTITAS",f"JUMLAH_p({E}.IKUTAN_UNIT[p,b])",dim="b")
R(T,f"{E}.KREDIT_IKUTAN",6,"Kredit produk ikutan ke biaya produk utama","By-product credit to main product cost","Rp","RUMUS","SUBTOTAL",f"JUMLAH_b({E}.IKUTAN_UNIT[p,b] * {E}.NRV_IKUTAN[b])",dim="p",fsli="Biaya produksi")
R(T,f"{E}.NILAI_IKUTAN",6,"Nilai produk ikutan masuk persediaan","By-product value into inventory","Rp","RUMUS","ARUS",f"{E}.VOL_IKUTAN[b] * {E}.NRV_IKUTAN[b]",dim="b",fsli="Persediaan produk ikutan",akun="PERS_IKUTAN")
R(T,f"{E}.CEK_KREDIT_IKUTAN",6,"Cek kredit produk ikutan = nilai persediaan ikutan","By-product credit check","Rp","CEK","MEMO",f"JUMLAH_b({E}.NILAI_IKUTAN[b]) - JUMLAH_p({E}.KREDIT_IKUTAN[p])")
R(T,f"{E}.DIO_IKUTAN",6,"Hari stok produk ikutan","By-product stock days","hari","ASUMSI","KUANTITAS",dim="b",langkah="INV I-C")
R(T,f"{E}.STOK_IKUTAN_TARGET",6,"Stok produk ikutan target","Target by-product stock","unit","RUMUS","KUANTITAS",f"BERIKUT({E}.VOL_IKUTAN[b]) * {E}.DIO_IKUTAN[b] / L1.1.HARI_KAL",dim="b")
R(T,f"{E}.VOL_JUAL_IKUTAN",6,"Produk ikutan terjual","By-product sold","unit","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, AWAL({E}.STOK_IKUTAN_UNIT[b]) + {E}.VOL_IKUTAN[b] - {E}.STOK_IKUTAN_TARGET[b])",dim="b")
R(T,f"{E}.STOK_IKUTAN_UNIT",6,"Stok produk ikutan akhir","Closing by-product stock","unit","RUMUS","KUANTITAS",f"AWAL({E}.STOK_IKUTAN_UNIT[b]) + {E}.VOL_IKUTAN[b] - {E}.VOL_JUAL_IKUTAN[b]",dim="b")
R(T,f"{E}.PDPT_IKUTAN",3,"Penjualan produk ikutan","By-product sales","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_IKUTAN[b] * {E}.HARGA_IKUTAN[b] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="b",fsli="Pendapatan – produk sampingan",akun="PDPT_SAMPINGAN")
R(T,f"{E}.BEBAN_JUAL_IKUTAN",3,"Beban olah dan jual produk ikutan","By-product selling and handling expense","Rp","RUMUS","ARUS",f"{E}.PDPT_IKUTAN[b] * {E}.BIAYA_IKUTAN_PCT[b]",dim="b",sifat="VAR",fsli="Beban penjualan",akun="JUAL_KHUSUS")
R(T,f"{E}.HARGA_RATA_IKUTAN",6,"Nilai rata-rata per unit produk ikutan","Average value per by-product unit","Rp/unit","RUMUS","TARIF",f"(AWAL({E}.SALDO_IKUTAN[b]) + {E}.NILAI_IKUTAN[b]) / (AWAL({E}.STOK_IKUTAN_UNIT[b]) + {E}.VOL_IKUTAN[b])",dim="b")
R(T,f"{E}.HPP_IKUTAN",6,"Beban pokok produk ikutan terjual","Cost of by-product sold","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_IKUTAN[b] * {E}.HARGA_RATA_IKUTAN[b]",dim="b",fsli="Beban pokok penjualan – produk ikutan",akun="HPP_IKUTAN")
R(T,f"{E}.SALDO_IKUTAN",6,"Saldo persediaan produk ikutan","By-product inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_IKUTAN[b]) + {E}.NILAI_IKUTAN[b] - {E}.HPP_IKUTAN[b]",dim="b",fsli="Persediaan produk ikutan",akun="PERS_IKUTAN")
R(T,f"{E}.CEK_MUTASI_IKUTAN",6,"Cek saldo ikutan = unit × nilai rata-rata","By-product roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_IKUTAN[b] - {E}.STOK_IKUTAN_UNIT[b] * {E}.HARGA_RATA_IKUTAN[b]",dim="b")

# ---- bagian 4: pool overhead dan alokasi ----
R(T,f"{E}.POOL",4,"Pool biaya pabrik","Factory cost pool","daftar","DIMENSI","TEKS",dim="g",langkah="PRD PR-H")
R(T,f"{E}.POOL_SDM_TL",4,"Upah tidak langsung","Indirect labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead pabrik")
R(T,f"{E}.POOL_STAF",4,"Gaji staf pabrik","Factory staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead pabrik")
R(T,f"{E}.POOL_PENY",4,"Penyusutan pabrik","Factory depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="JAM_MESIN",langkah="FA FA-D",fsli="Overhead pabrik")
for k,n,en,sf,bs,lk in POOLS_TUNAI:
    R(T,f"{E}.POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    f=f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="LISTRIK" else "")
    R(T,f"{E}.POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f,sifat=sf,basis=bs,langkah=lk,fsli="Overhead pabrik",akun="OVH_"+k)
pool_ids=["SDM_TL","STAF","PENY"]+[k for k,*_ in POOLS_TUNAI]
R(T,f"{E}.POOL_NILAI",4,"Nilai pool","Pool value","Rp","RUMUS","SUBTOTAL","SUSUN_g("+", ".join(f"{E}.POOL_{k}" for k in pool_ids)+")",dim="g",fsli="Overhead pabrik",cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
R(T,f"{E}.POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","RUMUS","SUBTOTAL"," + ".join(f"{E}.POOL_{k}" for k,*_ in POOLS_TUNAI),fsli="Overhead pabrik")
R(T,f"{E}.POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","ASUMSI","TARIF",dim="g",langkah="PRD PR-H",cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap jam mesin untuk SEMI")
R(T,f"{E}.POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]",dim="g",fsli="Overhead pabrik")
R(T,f"{E}.POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]",dim="g",fsli="Overhead pabrik")
R(T,f"{E}.KAP_NORMAL",4,"Utilisasi kapasitas normal","Normal capacity utilisation","%","ASUMSI","TARIF",langkah="PRD PR-G",cat="Dasar pembebanan overhead tetap ke persediaan")
R(T,f"{E}.FAKTOR_SERAP",4,"Faktor serap overhead tetap","Fixed overhead absorption factor","x","RUMUS","TARIF",f"MIN(L1.0.SATU, {E}.UTIL_PENENTU / {E}.KAP_NORMAL)")
R(T,f"{E}.TETAP_DISERAP",4,"Overhead tetap diserap produk","Fixed overhead absorbed","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP",dim="g",fsli="Overhead pabrik")
R(T,f"{E}.IDLE",4,"Beban kapasitas menganggur","Idle capacity cost","Rp","RUMUS","ARUS",f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])",sifat="TETAP",fsli="Beban pokok – kapasitas menganggur",akun="IDLE",cat="Langsung ke beban pokok, tidak ke persediaan")
R(T,f"{E}.LUAS_PRODUK",4,"Luas area per produk","Floor area by product","m²","ASUMSI","KUANTITAS",dim="p",langkah="PRD PR-B")
R(T,f"{E}.DRIVER_PRODUK",4,"Driver alokasi per produk","Allocation driver by product","sesuai basis","RUMUS","KUANTITAS",f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.JAM_ORANG_P[p], {E}.JAM_MESIN_P[p], {E}.VOL_PROD[p], {E}.LUAS_PRODUK[p])",dim="g,p",cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
R(T,f"{E}.ALOKASI",4,"Alokasi pool ke produk","Pool allocated to product","Rp","RUMUS","SUBTOTAL",f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_PRODUK[g,p] / JUMLAH_p({E}.DRIVER_PRODUK[g,p])",dim="g,p",fsli="Overhead pabrik")
R(T,f"{E}.OVH_PRODUK",4,"Overhead per produk","Overhead by product","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.ALOKASI[g,p])",dim="p",fsli="Overhead pabrik")
R(T,f"{E}.OVH_VAR_PRODUK",4,"Overhead variabel per produk","Variable overhead by product","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_PRODUK[g,p] / JUMLAH_p({E}.DRIVER_PRODUK[g,p]))",dim="p",fsli="Overhead pabrik")
R(T,f"{E}.CEK_ALOKASI",4,"Cek alokasi habis","Allocation check","Rp","CEK","MEMO",f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_p({E}.OVH_PRODUK[p]) - {E}.IDLE")

# ---- bagian 5: bahan masuk ----
R(T,f"{E}.BAHAN",5,"Bahan masuk dan kemasan","Input materials and packaging","daftar","DIMENSI","TEKS",dim="m",langkah="PRD PR-B")
R(T,f"{E}.RESEP_MASUK",5,"Pemakaian per unit masuk tahap pertama","Usage per first-stage input unit","satuan/unit","ASUMSI","TARIF",dim="p,m",langkah="PRD PR-B",src="Resep atau neraca bahan",cat="Bahan baku utama dan bahan penolong yang mengikuti massa masuk")
R(T,f"{E}.RESEP_KELUAR",5,"Pemakaian per unit barang jadi","Usage per finished unit","satuan/unit","ASUMSI","TARIF",dim="p,m",langkah="PRD PR-B",src="Resep atau neraca bahan",cat="Kemasan dan bahan yang mengikuti barang jadi")
R(T,f"{E}.REWORK_PCT",5,"Porsi proses ulang menggantikan bahan baru","Rework reuse share","%","ASUMSI","TARIF",dim="p",langkah="PRD PR-D")
R(T,f"{E}.SELISIH_PAKAI",5,"Selisih pemakaian","Usage variance","%","ASUMSI","TARIF",dim="m",langkah="PRD PR-D",src="Kartu produksi")
R(T,f"{E}.PAKAI_STD",5,"Pemakaian standar","Standard usage","satuan","RUMUS","KUANTITAS",f"{E}.INPUT_UNIT[p] * {E}.RESEP_MASUK[p,m] * (L1.0.SATU - {E}.REWORK_PCT[p]) + {E}.VOL_PROD[p] * {E}.RESEP_KELUAR[p,m]",dim="p,m")
R(T,f"{E}.PAKAI",5,"Pemakaian rencana","Planned usage","satuan","RUMUS","KUANTITAS",f"{E}.PAKAI_STD[p,m] * (L1.0.SATU + {E}.SELISIH_PAKAI[m])",dim="p,m")
R(T,f"{E}.PAKAI_M",5,"Pemakaian per bahan","Usage by material","satuan","RUMUS","KUANTITAS",f"JUMLAH_p({E}.PAKAI[p,m])",dim="m")
R(T,f"{E}.HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/satuan","ASUMSI","TARIF",dim="m",langkah="P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
R(T,f"{E}.HARGA_USD",5,"Harga beli USD","USD purchase price","USD/satuan","ASUMSI","TARIF",dim="m",langkah="P2P G")
R(T,f"{E}.REFAKSI_PCT",5,"Potongan berat atau refaksi mutu bahan","Weight deduction for quality","%","ASUMSI","TARIF",dim="m",langkah="PRD PR-D",src="Berita acara refaksi",cat="Harga efektif per unit bayar naik sebesar pembagi sisa berat")
R(T,f"{E}.HARGA_BAHAN",5,"Harga bahan setelah refaksi, kurs, dan skenario","Material price","Rp/satuan","RUMUS","TARIF",f"({E}.HARGA_LOKAL[m] + {E}.HARGA_USD[m] * L1.1.KURS) / (L1.0.SATU - {E}.REFAKSI_PCT[m]) * (L1.0.SATU + L1.17.SKEN_BAHAN)",dim="m")
R(T,f"{E}.DIO_BAHAN",5,"Hari stok bahan","Material stock days","hari","ASUMSI","KUANTITAS",dim="m",langkah="P2P A; INV I-C")
R(T,f"{E}.STOK_TARGET",5,"Stok bahan target akhir bulan","Target closing material stock","satuan","RUMUS","KUANTITAS",f"BERIKUT({E}.PAKAI_M[m]) * {E}.DIO_BAHAN[m] / L1.1.HARI_KAL",dim="m")
R(T,f"{E}.BELI_UNIT",5,"Pembelian bahan","Material purchases","satuan","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.PAKAI_M[m] + {E}.STOK_TARGET[m] - AWAL({E}.STOK_UNIT[m]))",dim="m")
R(T,f"{E}.STOK_UNIT",5,"Stok bahan akhir","Closing material stock","satuan","RUMUS","KUANTITAS",f"AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {E}.PAKAI_M[m]",dim="m")
R(T,f"{E}.BELI_RP",5,"Nilai pembelian bahan","Purchase value","Rp","RUMUS","ARUS",f"{E}.BELI_UNIT[m] * {E}.HARGA_BAHAN[m]",dim="m",langkah="P2P D",fsli="Persediaan bahan",akun="PERS_BAHAN")
R(T,f"{E}.HARGA_RATA",5,"Harga rata-rata tertimbang","Weighted average cost","Rp/satuan","RUMUS","TARIF",f"(AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m]) / (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m])",dim="m")
R(T,f"{E}.PAKAI_RP",5,"Nilai bahan dipakai","Material consumed","Rp","RUMUS","ARUS",f"{E}.PAKAI_M[m] * {E}.HARGA_RATA[m]",dim="m",fsli="Persediaan bahan ke barang dalam proses",akun="PERS_BAHAN")
R(T,f"{E}.SALDO_BAHAN",5,"Saldo persediaan bahan","Material inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m] - {E}.PAKAI_RP[m]",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN")
R(T,f"{E}.CEK_MUTASI_BAHAN",5,"Cek saldo bahan = unit × harga rata-rata","Material roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_BAHAN[m] - {E}.STOK_UNIT[m] * {E}.HARGA_RATA[m]",dim="m")
R(T,f"{E}.PAKAI_GL",5,"Pemakaian bahan menurut GL","Material usage per GL","Rp","AKTUAL","ARUS",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN",src="Kartu stok dan GL")
R(T,f"{E}.CEK_PAKAI_GL",5,"Cek pemakaian kartu vs GL per bahan","Usage card vs GL check","Rp","CEK","MEMO",f"{E}.PAKAI_RP[m] - {E}.PAKAI_GL[m]",dim="m",cat="Hanya bulan AKTUAL")
R(T,f"{E}.BIAYA_BAHAN",5,"Biaya bahan per produk","Material cost by product","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI[p,m] * {E}.HARGA_RATA[m]",dim="p,m",sifat="VAR",fsli="Beban pokok – bahan baku")

# ---- bagian 6: barang jadi, upah, energi, biaya produksi ----
R(T,f"{E}.DIO_JADI",6,"Hari stok barang jadi","Finished goods days","hari","ASUMSI","KUANTITAS",dim="p",langkah="INV I-C")
R(T,f"{E}.STOK_JADI_TARGET",6,"Stok barang jadi target","Target finished goods stock","unit","RUMUS","KUANTITAS",f"BERIKUT({E}.VOL_JUAL_P[p]) * {E}.DIO_JADI[p] / L1.1.HARI_KAL",dim="p")
R(T,f"{E}.PENGHAPUSAN_PCT",6,"Persediaan jadi dihapus","Finished goods write-off rate","%","ASUMSI","TARIF",dim="p",langkah="INV I-H")
R(T,f"{E}.UNIT_HAPUS",6,"Unit barang jadi dihapus","Units written off","unit","RUMUS","KUANTITAS",f"AWAL({E}.STOK_JADI_UNIT[p]) * {E}.PENGHAPUSAN_PCT[p]",dim="p")
R(T,f"{E}.VOL_PROD",6,"Produksi barang bagus","Good output","unit","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.VOL_JUAL_P[p] + {E}.STOK_JADI_TARGET[p] + {E}.UNIT_HAPUS[p] - AWAL({E}.STOK_JADI_UNIT[p]))",dim="p",langkah="PRD PR-A")
R(T,f"{E}.STOK_JADI_UNIT",6,"Stok barang jadi akhir","Closing finished goods units","unit","RUMUS","KUANTITAS",f"AWAL({E}.STOK_JADI_UNIT[p]) + {E}.VOL_PROD[p] - {E}.VOL_JUAL_P[p] - {E}.UNIT_HAPUS[p]",dim="p")
R(T,f"{E}.BASIS_UPAH",6,"Basis upah tahap","Stage pay basis","teks","ASUMSI","TEKS",dim="s",langkah="PAY P-C",cat="JAM, BORONG, atau BULANAN")
R(T,f"{E}.TARIF_BORONG",6,"Tarif borongan per unit keluar","Piece rate per output unit","Rp/unit","ASUMSI","TARIF",dim="s",langkah="PAY P-C")
R(T,f"{E}.UPAH_VARIABEL",6,"Upah harian dan borongan","Daily and piece wages","Rp","RUMUS","SUBTOTAL",
  f"(JUMLAH_s({E}.JAM_ORANG[s: {E}.BASIS_UPAH=JAM]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s(JUMLAH_p({E}.OUTPUT_STASIUN[p,s: {E}.BASIS_UPAH=BORONG]) * {E}.TARIF_BORONG[s])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",
  sifat="VAR",fsli="Gaji dan upah – upah harian",cat="Tahap BULANAN dibayar lewat L1.9.GAJI_BULANAN, tidak dihitung di sini")
R(T,f"{E}.UPAH_PRODUK",6,"Upah langsung per produk","Direct labour by product","Rp","RUMUS","SUBTOTAL",f"L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.JAM_ORANG_P[p] / JUMLAH_p({E}.JAM_ORANG_P[p])",dim="p",fsli="Beban pokok – upah langsung")
R(T,f"{E}.UPAH_VAR_PRODUK",6,"Upah variabel per produk","Variable labour by product","Rp","RUMUS","SUBTOTAL",f"L1.9.UPAH_HARIAN[k=LANGSUNG] * {E}.JAM_ORANG_P[p] / JUMLAH_p({E}.JAM_ORANG_P[p])",dim="p",fsli="Beban pokok – upah langsung")
R(T,f"{E}.JENIS_ENERGI",6,"Jenis energi proses","Process energy type","daftar","DIMENSI","TEKS",dim="j",langkah="PRD PR-E")
R(T,f"{E}.ENERGI_UNIT",6,"Energi per unit masuk tahap","Energy per stage input unit","satuan energi/unit","ASUMSI","TARIF",dim="p,s,j",langkah="PRD PR-E",src="Meter energi")
R(T,f"{E}.HARGA_ENERGI",6,"Harga energi","Energy price","Rp/satuan","ASUMSI","TARIF",dim="j",langkah="P2P C")
R(T,f"{E}.ENERGI",6,"Biaya energi proses per produk","Process energy by product","Rp","RUMUS","ARUS",f"JUMLAH_s(JUMLAH_j({E}.INPUT_STASIUN[p,s] * {E}.ENERGI_UNIT[p,s,j] * {E}.HARGA_ENERGI[j])) * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_ENERGI)",dim="p",sifat="VAR",fsli="Beban pokok – energi",akun="ENERGI")
R(T,f"{E}.BIAYA_PROD",6,"Biaya produksi setelah kredit produk ikutan","Cost of production net of by-product credit","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN[p,m]) + {E}.UPAH_PRODUK[p] + {E}.ENERGI[p] + {E}.OVH_PRODUK[p] - {E}.KREDIT_IKUTAN[p]",dim="p",fsli="Biaya produksi")
R(T,f"{E}.HARI_WIP",6,"Hari barang dalam proses","WIP days","hari","ASUMSI","KUANTITAS",dim="p",langkah="PRD PR-I")
R(T,f"{E}.SALDO_WIP",6,"Saldo barang dalam proses","Work in process","Rp","RUMUS","SALDO",f"{E}.BIAYA_PROD[p] * {E}.HARI_WIP[p] / L1.1.HARI_KAL",dim="p",fsli="Persediaan barang dalam proses",akun="PERS_WIP")
R(T,f"{E}.VARIANS_P",6,"Varians produksi per produk","Production variance by product","Rp","RUMUS","SUBTOTAL",f"{E}.VARIANS * {E}.BIAYA_PROD[p] / JUMLAH_p({E}.BIAYA_PROD[p])",dim="p",fsli="Beban pokok – varians",cat="Lawan varians: biaya yang masuk barang jadi berkurang sebesar varians")
R(T,f"{E}.BIAYA_SELESAI",6,"Biaya produk selesai","Cost of goods manufactured","Rp","RUMUS","ARUS",f"{E}.BIAYA_PROD[p] + AWAL({E}.SALDO_WIP[p]) - {E}.SALDO_WIP[p] - {E}.VARIANS_P[p]",dim="p",fsli="Persediaan barang jadi",akun="PERS_JADI")
R(T,f"{E}.HPP_UNIT",6,"Biaya rata-rata per unit barang jadi","Average cost per finished unit","Rp/unit","RUMUS","TARIF",f"(AWAL({E}.SALDO_JADI[p]) + {E}.BIAYA_SELESAI[p]) / (AWAL({E}.STOK_JADI_UNIT[p]) + {E}.VOL_PROD[p])",dim="p")
R(T,f"{E}.HPP",6,"Beban pokok penjualan per produk","COGS by product","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_P[p] * {E}.HPP_UNIT[p]",dim="p",fsli="Beban pokok penjualan",akun="HPP")
R(T,f"{E}.AFKIR",6,"Penghapusan barang jadi","Finished goods write-off","Rp","RUMUS","ARUS",f"{E}.UNIT_HAPUS[p] * {E}.HPP_UNIT[p]",dim="p",fsli="Beban pokok – afkir dan kedaluwarsa",akun="AFKIR")
R(T,f"{E}.SALDO_JADI",6,"Saldo barang jadi","Finished goods","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_JADI[p]) + {E}.BIAYA_SELESAI[p] - {E}.HPP[p] - {E}.AFKIR[p]",dim="p",fsli="Persediaan barang jadi",akun="PERS_JADI")
R(T,f"{E}.CEK_MUTASI_JADI",6,"Cek saldo jadi = unit × biaya rata-rata","Finished goods roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_JADI[p] - {E}.STOK_JADI_UNIT[p] * {E}.HPP_UNIT[p]",dim="p")
R(T,f"{E}.HPP_VAR",6,"Bagian variabel beban pokok","Variable COGS","Rp","RUMUS","SUBTOTAL",f"{E}.VOL_JUAL_P[p] * (JUMLAH_m({E}.BIAYA_BAHAN[p,m]) + {E}.UPAH_VAR_PRODUK[p] + {E}.ENERGI[p] + {E}.OVH_VAR_PRODUK[p] - {E}.KREDIT_IKUTAN[p]) / {E}.VOL_PROD[p]",dim="p",fsli="Analisis")
R(T,f"{E}.MARGIN_UNIT",6,"Laba kotor per unit","Gross profit per unit","Rp/unit","RUMUS","TARIF",f"{E}.HARGA_NETO[p] - {E}.HPP_UNIT[p]",dim="p")
R(T,f"{E}.MARGIN_PCT",6,"Margin kotor","Gross margin","%","RUMUS","TARIF",f"{E}.MARGIN_UNIT[p] / {E}.HARGA_NETO[p]",dim="p")
R(T,f"{E}.COGM_KARTU",6,"Biaya produksi menurut kartu biaya","COGM per cost card","Rp","AKTUAL","ARUS",dim="p",fsli="Biaya produksi",akun="PERS_WIP",src="Kartu biaya produksi")
R(T,f"{E}.COGM_GL",6,"Biaya produksi menurut GL","COGM per GL","Rp","AKTUAL","ARUS",fsli="Biaya produksi",akun="PERS_WIP",src="Neraca saldo")
R(T,f"{E}.VARIANS",6,"Varians produksi","Production variance","Rp","RUMUS","ARUS",f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.COGM_GL - JUMLAH_p({E}.COGM_KARTU[p]), L1.0.NOL)",fsli="Beban pokok – varians",akun="VARIANS")

