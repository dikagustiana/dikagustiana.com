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
A("K3_ASET_ENGINE", "Aset tetap yang dikelola engine", 2, "aset")
A("K3_DEPLESI", "Beban pokok – deplesi dan amortisasi aset engine", 2, "beban")
A("K3_BEBAN_PROVISI", "Beban pokok – penambahan provisi engine", 2, "beban")
A("K3_AKRESI", "Beban keuangan – akresi provisi engine", 2, "beban")
A("K3_PROVISI_ENGINE", "Provisi yang dikelola engine", 2, "liabilitas")
A("K3_ROYALTI", "Beban pokok – royalti dan iuran atas penjualan", 2, "beban")
A("K3_ASET_KONTRAK", "Aset kontrak", 2, "aset")
A("K3_PDPT_PROGRES", "Pendapatan – kontrak menurut progres", 2, "pendapatan")
A("K3_LIAB_KONTRAK", "Liabilitas kontrak", 2, "liabilitas")
A("K3_UTANG_ROYALTI", "Utang royalti dan iuran", 2, "liabilitas")
A("K3_OVH_GL", "Overhead pabrik – total menurut buku besar (kontrol)", 2, "beban")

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
ekspor_if(T,E,{"PDPT_NETO":f"JUMLAH_p({E}.PDPT_NETO[p,c]) + {E}.PDPT_PROGRES[c]","DASAR_PIUTANG":f"JUMLAH_p({E}.PDPT_NETO[p,c])",
  "PDPT_SAMPINGAN":f"JUMLAH_b({E}.PDPT_IKUTAN[b])","VOL_JUAL":f"JUMLAH_p({E}.VOL_JUAL_BP[p,c])",
  "HPP":f"JUMLAH_p({E}.HPP[p]) + {E}.IDLE + {E}.VARIANS + JUMLAH_p({E}.AFKIR[p]) + JUMLAH_b({E}.HPP_IKUTAN[b]) + {E}.DEPLESI_ASET_LAIN + {E}.BEBAN_PROVISI + {E}.BEBAN_ROYALTI",
  "HPP_VAR":f"JUMLAH_p({E}.HPP_VAR[p]) + JUMLAH_b({E}.HPP_IKUTAN[b]) + {E}.BEBAN_ROYALTI","BELI":f"JUMLAH_m({E}.BELI_RP[m])",
  "SALDO_PERSEDIAAN":f"JUMLAH_m({E}.SALDO_BAHAN[m]) + JUMLAH_p({E}.SALDO_WIP[p]) + JUMLAH_p({E}.SALDO_JADI[p]) + JUMLAH_b({E}.SALDO_IKUTAN[b])",
  "ASET_OPS_LAIN":f"JUMLAH_c({E}.SALDO_ASET_KONTRAK[c])","LIAB_OPS_LAIN":f"{E}.SALDO_PROVISI_LAIN + JUMLAH_c({E}.SALDO_LIAB_KONTRAK[c]) + {E}.SALDO_UTANG_ROYALTI","PL_LAIN":"L1.0.NOL",
  "UPAH_VARIABEL":f"{E}.UPAH_VARIABEL","HC_BUTUH":f"JUMLAH_s({E}.HC_STASIUN[s])","HC_HARIAN":f"{E}.HC_HARIAN",
  "OVH_TUNAI":f"{E}.POOL_TUNAI + JUMLAH_p({E}.ENERGI[p])",
  "BEBAN_JUAL_ENGINE":f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c]) + JUMLAH_b({E}.BEBAN_JUAL_IKUTAN[b])"})

# antarmuka yang diisi sendiri oleh engine (tambal tidak menimpa)
for k,n,e,rm in [("ASET_TETAP_LAIN","Saldo aset tetap yang dikelola engine","Engine-managed fixed asset balance",f"{E}.SALDO_ASET_LAIN"),
    ("CAPEX_LAIN","Pengeluaran aset tetap engine","Engine capital expenditure",f"{E}.CAPEX_ASET_LAIN"),
    ("PENY_LAIN","Deplesi dan amortisasi aset engine","Engine depletion and amortisation",f"{E}.DEPLESI_ASET_LAIN"),
    ("BEBAN_KEUANGAN","Akresi provisi engine","Engine provision accretion",f"{E}.AKRESI_LAIN")]:
    R(T,f"{E}.IF_{k}",0,"Ekspor: "+n.lower(),"Export: "+e.lower(),"Rp","RUMUS","SUBTOTAL",rm,fsli="Antarmuka")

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
R(T,f"{E}.SUSUT_UKUR",6,"Susut terukur per tahap","Measured loss by stage","unit","AKTUAL","KUANTITAS",dim="p,s",src="Timbangan antar tahap, opname, dan lembar batch",cat="Selisih timbang masuk dan keluar tahap setelah produk ikutan; hanya bulan AKTUAL")
R(T,f"{E}.CEK_MASSA",6,"Cek neraca massa per tahap terhadap susut terukur","Stage mass balance against measured loss","unit","CEK","MEMO",f"{E}.INPUT_STASIUN[p,s] - {E}.OUTPUT_STASIUN[p,s] - JUMLAH_b({E}.IKUTAN_STASIUN[p,b,s]) - {E}.SUSUT_UKUR[p,s]",dim="p,s",cat="Masuk model dikurangi keluar bagus dan produk ikutan model lawan susut terukur; selisih berarti rendemen atau susut model menyimpang dari timbangan")
R(T,f"{E}.CEK_SUSUT_UKUR",6,"Cek susut model lawan susut terukur","Modelled loss against measured loss","unit","CEK","MEMO",f"{E}.SUSUT_UNIT[p,s] - {E}.SUSUT_UKUR[p,s]",dim="p,s",cat="Hanya bulan AKTUAL")
R(T,f"{E}.INPUT_UNIT",6,"Input produksi pada tahap pertama","Input at first stage","unit","RUMUS","KUANTITAS",f"PERTAMA_s({E}.INPUT_STASIUN[p,s])",dim="p")
R(T,f"{E}.CEK_MASSA_RANTAI",6,"Cek neraca massa sepanjang rantai terhadap susut terukur","Chain mass balance against measured loss","unit","CEK","MEMO",f"{E}.INPUT_UNIT[p] - {E}.VOL_PROD[p] - JUMLAH_s(JUMLAH_b({E}.IKUTAN_STASIUN[p,b,s]) + {E}.SUSUT_UKUR[p,s])",dim="p",cat="Bahan masuk tahap pertama lawan barang jadi, produk ikutan model, dan susut terukur semua tahap")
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

# ---- bagian 11-12 dan 3: aset, provisi, beban atas penjualan, dan kontrak yang dikelola engine (diisi lapis khusus) ----
R(T,f"{E}.CAPEX_ASET_LAIN",11,"Pengeluaran aset tetap yang dikelola engine","Engine-managed fixed asset expenditure","Rp","ASUMSI","ARUS",langkah="FA FA-C",fsli="Aset tetap yang dikelola engine",akun="K3_ASET_ENGINE",cat="Diisi lapis khusus (mis. properti pertambangan); selain itu kosong")
R(T,f"{E}.DEPLESI_ASET_LAIN",11,"Deplesi dan amortisasi aset yang dikelola engine","Depletion and amortisation of engine-managed assets","Rp","ASUMSI","ARUS",langkah="FA FA-D",fsli="Beban pokok penjualan – deplesi dan amortisasi",akun="K3_DEPLESI",cat="Diisi lapis khusus; masuk beban pokok dan menambah EBITDA lewat IF_PENY_LAIN")
R(T,f"{E}.SALDO_ASET_LAIN",11,"Saldo aset tetap yang dikelola engine","Engine-managed fixed asset balance","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_ASET_LAIN) + {E}.CAPEX_ASET_LAIN - {E}.DEPLESI_ASET_LAIN",fsli="Aset tetap yang dikelola engine",akun="K3_ASET_ENGINE")
R(T,f"{E}.BEBAN_PROVISI",12,"Penambahan provisi ke beban pokok","Provision charge to cost of revenue","Rp","ASUMSI","ARUS",langkah="ACR A",fsli="Beban pokok penjualan – penambahan provisi",akun="K3_BEBAN_PROVISI",cat="Diisi lapis khusus (mis. reklamasi per ton); selain itu kosong")
R(T,f"{E}.AKRESI_LAIN",12,"Akresi provisi","Provision accretion","Rp","ASUMSI","ARUS",langkah="ACR A",fsli="Beban keuangan – akresi provisi",akun="K3_AKRESI",cat="Diisi lapis khusus; masuk beban keuangan, bukan beban pokok")
R(T,f"{E}.REALISASI_PROVISI",12,"Pencairan provisi untuk kegiatan yang dijanjikan","Provision utilised","Rp","ASUMSI","ARUS",langkah="ACR A",fsli="Provisi",akun="K3_PROVISI_ENGINE",cat="Mengurangi saldo provisi; kasnya keluar lewat perubahan liabilitas modal kerja")
R(T,f"{E}.SALDO_PROVISI_LAIN",12,"Saldo provisi yang dikelola engine","Engine-managed provision balance","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_PROVISI_LAIN) + {E}.BEBAN_PROVISI + {E}.AKRESI_LAIN - {E}.REALISASI_PROVISI",fsli="Provisi",akun="K3_PROVISI_ENGINE")
R(T,f"{E}.BEBAN_ROYALTI",3,"Royalti dan iuran atas penjualan","Royalty and levies on sales","Rp","ASUMSI","ARUS",langkah="R2C R-E",fsli="Beban pokok penjualan – royalti dan iuran",akun="K3_ROYALTI",sifat="VAR",cat="Beban pokok sebesar tarif kali dasar pendapatan; bukan bahan, tanpa persediaan dan tanpa skenario bahan; diisi lapis khusus")
R(T,f"{E}.HARI_BAYAR_ROYALTI",3,"Hari antara beban royalti dan setoran","Days between royalty expense and payment","hari","ASUMSI","KUANTITAS",langkah="R2C R-E",src="Ketentuan royalti dan jadwal setor",cat="Diisi lapis khusus; kosong berarti royalti dibayar pada bulan yang sama")
R(T,f"{E}.SALDO_UTANG_ROYALTI",3,"Saldo utang royalti dan iuran","Royalty and levy payable","Rp","RUMUS","SALDO",f"{E}.BEBAN_ROYALTI * {E}.HARI_BAYAR_ROYALTI / L1.1.HARI_KAL",fsli="Utang royalti dan iuran",akun="K3_UTANG_ROYALTI",cat="Beban royalti bulan berjalan kali hari bayar dibagi hari kalender; masuk liabilitas modal kerja lewat IF_LIAB_OPS_LAIN; PPN atas royalti tidak dimodelkan")
R(T,f"{E}.NILAI_KONTRAK",3,"Nilai kontrak diakui menurut progres per kanal","Contract value recognised over time by channel","Rp","ASUMSI","MEMO",dim="c",langkah="R2C R-C",src="Kontrak proyek",cat="Diisi lapis khusus untuk kanal proyek; kosong untuk kanal lain, dan kanal yang kosong tidak ikut pengakuan menurut progres")
R(T,f"{E}.PCT_SELESAI",3,"Kemajuan kontrak bulan berjalan per kanal","Contract progress in the month by channel","%","ASUMSI","TARIF",dim="c",langkah="R2C R-C",src="Laporan kemajuan proyek",cat="Selisih persentase selesai kumulatif bulan ini terhadap bulan lalu")
R(T,f"{E}.TERMIN_BULAN",3,"Penagihan bulan berjalan yang sudah tercatat sebagai penjualan","Billings in the month already booked as sales","Rp","RUMUS","MEMO",f"JIKA(KOSONG({E}.NILAI_KONTRAK[c]), L1.0.NOL, JUMLAH_p({E}.PDPT_NETO[p,c]))",dim="c",fsli="Analisis",cat="Sama dengan penjualan kanal kontrak bulan ini di PDPT_NETO (dasar tagihan); kanal tanpa nilai kontrak tidak punya tagihan kontrak; tidak ada isian bebas, sehingga pendapatan kontrak tidak ganda dan tidak kurang")
R(T,f"{E}.PDPT_PROGRES",3,"Pendapatan kontrak menurut progres di luar penagihan","Over-time revenue beyond billings","Rp","RUMUS","ARUS",f"JIKA(KOSONG({E}.NILAI_KONTRAK[c]), L1.0.NOL, {E}.PCT_SELESAI[c] * {E}.NILAI_KONTRAK[c] - {E}.TERMIN_BULAN[c])",dim="c",fsli="Pendapatan – kontrak menurut progres",akun="K3_PDPT_PROGRES",cat="Lawan perubahan posisi kontrak, yaitu aset atau liabilitas kontrak; bisa negatif bila penagihan melebihi progres; masuk IF_PDPT_NETO tetapi tidak ke dasar piutang dan PPN; biaya kontrak mengikuti pengiriman (belum menurut progres). Keputusan komisi: komisi penjualan di lapis umum mengambil IF_PDPT_NETO sehingga ikut pendapatan progres; dasar yang tepat untuk kanal proyek adalah tagihan (IF_DASAR_PIUTANG); karena itu perubahan di lapis umum, dicatat sebagai kandidat naik lapis")
R(T,f"{E}.SALDO_ASET_KONTRAK",3,"Saldo aset kontrak per kanal","Contract asset balance by channel","Rp","RUMUS","SALDO",f"MAKS(L1.0.NOL, AWAL({E}.SALDO_ASET_KONTRAK[c]) - AWAL({E}.SALDO_LIAB_KONTRAK[c]) + {E}.PDPT_PROGRES[c])",dim="c",fsli="Aset kontrak",akun="K3_ASET_KONTRAK",cat="Bagian positif posisi neto kontrak (saldo awal aset dikurangi saldo awal liabilitas ditambah pendapatan progres); saldo awal dari neraca saldo pembuka; masuk IF_ASET_OPS_LAIN")
R(T,f"{E}.SALDO_LIAB_KONTRAK",3,"Saldo liabilitas kontrak per kanal","Contract liability balance by channel","Rp","RUMUS","SALDO",f"L1.0.NOL - MIN(L1.0.NOL, AWAL({E}.SALDO_ASET_KONTRAK[c]) - AWAL({E}.SALDO_LIAB_KONTRAK[c]) + {E}.PDPT_PROGRES[c])",dim="c",fsli="Liabilitas kontrak",akun="K3_LIAB_KONTRAK",cat="Bagian negatif posisi neto kontrak (penagihan di atas progres) dibalik tandanya dan disajikan sebagai liabilitas; masuk IF_LIAB_OPS_LAIN")


# ======================= pembantu lapis 3 =======================
T3 = None; F = None; KODE = None
LEWAT = {}   # kunci PETA -> (baris, status, catatan) manual per kode
def mulai(kode):
    global T3, F, KODE
    KODE = kode; F = "L3." + kode.replace("-", ""); T3 = "L3-" + kode
    LEWAT[kode] = {}
def sub(t):
    return t.replace("@", E + ".").replace("$", F + ".")
def d_(key, lid, len_, dim, eng, lk, members, bag=3):
    R(T3, f"{F}.{key}", bag, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=f"{E}.{eng}", langkah=lk, cat=members)
def x_(key, lid, len_, sat, dim, masuk, lk, ue="", fref="", src="", ars="TARIF", bag=5, cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "ASUMSI", ars, dim=dim, masuk=sub(masuk), ue=ue, fref=fref, langkah=lk, src=src, cat=cat)
def q_(key, lid, len_, sat, rumus, dim, lk, masuk="", ue="", fref="", ars="TARIF", bag=6, fsli="", cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "RUMUS", ars, sub(rumus), dim=dim, masuk=sub(masuk), ue=ue, fref=fref, langkah=lk, fsli=fsli, cat=cat)
def a_(key, lid, len_, sat, dim, lk, src, ars="KUANTITAS", bag=6, ue="", fref="", cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fref, cat=cat)
def c_(key, lid, len_, sat, rumus, dim, tie, lk, bag=16, cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "CEK", "MEMO", sub(rumus), dim=dim, tie=tie, langkah=lk, cat=cat)
def f_(k, fsli, rumus, lk, cat="", bag=15, en=""):
    R(T3, f"{F}.FSLI_{k}", bag, "Peta FSLI: " + fsli, "FSLI map: " + (en or fsli), "Rp", "RUMUS", "SUBTOTAL", sub(rumus), langkah=lk, fsli=fsli, fref=(f"F{k}" if isinstance(k, int) else ""), cat=cat)

# rumus baku untuk peta FSLI
P_PDPT = "JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))"
P_BAHAN_BS = "JUMLAH_m(@SALDO_BAHAN[m])"
P_WIP = "JUMLAH_p(@SALDO_WIP[p])"
P_JADI = "JUMLAH_p(@SALDO_JADI[p])"
P_IKT_BS = "JUMLAH_b(@SALDO_IKUTAN[b])"
P_BHN = "JUMLAH_p(JUMLAH_m(@BIAYA_BAHAN[p,m]))"
P_UPAH = "JUMLAH_p(@UPAH_PRODUK[p])"
P_OVH = "JUMLAH_p(@OVH_PRODUK[p]) + JUMLAH_p(@ENERGI[p])"
P_ENERGI = "JUMLAH_p(@ENERGI[p])"
P_AFKIR = "JUMLAH_p(@AFKIR[p])"
P_IKT_PL = "JUMLAH_b(@PDPT_IKUTAN[b])"
P_UTANG = "L1.14.UTANG_BAHAN"

# peta kunci PETA
def lewat(key, baris, status, cat):
    LEWAT[KODE][key] = (baris, status, cat)

# pembanding nyata: model lawan data aktual terukur atau buku besar (bukan definisi satu sama lain)
TIE_PINDAH = "JUMLAH_p(@BIAYA_SELESAI[p]) - $PINDAH_GL"
TIE_PERS = "AWAL(JUMLAH_p(@SALDO_JADI[p])) + JUMLAH_p(@BIAYA_SELESAI[p]) - JUMLAH_p(@SALDO_JADI[p]) - JUMLAH_p(@AFKIR[p]) - $HPP_GL"
TIE_BIAYA = "JUMLAH_p(@BIAYA_PROD[p]) - JUMLAH_p(@COGM_KARTU[p])"
TIE_OVH = "JUMLAH_p(@OVH_PRODUK[p]) + @IDLE - $OVH_GL"
TIE_PDPT = "$TON_JUAL_AKT[p] * @HARGA_NETO[p] - JUMLAH_c(@PDPT_NETO[p,c])"

def ak_(key, lid, len_, ars, akun, lk, src, dim="-", bag=16, ue="", fref="", cat=""):
    """input Rp aktual berakun: pembanding buku besar yang mencerminkan akun penampungnya"""
    R(T3, f"{F}.{key}", bag, lid, len_, "Rp", "AKTUAL", ars, dim=dim, langkah=lk, src=src, akun=akun, ue=ue, fref=fref, cat=cat)

def gl_umum(pindah="", hpp="", ovh="", jual="", lk="PR-E6.6"):
    """baris aktual buku besar yang dipakai CEK pembanding; lk = langkah flowchart"""
    if pindah: ak_("PINDAH_GL", "Biaya pindah ke barang jadi menurut buku besar", "Cost transferred to finished goods per ledger", "ARUS", "PERS_JADI", pindah, "Neraca saldo dan kartu biaya", cat="Hanya bulan AKTUAL")
    if hpp: ak_("HPP_GL", "Beban pokok penjualan produk menurut buku besar", "Cost of sales per ledger", "ARUS", "HPP", hpp, "Neraca saldo", cat="Hanya bulan AKTUAL")
    if ovh: ak_("OVH_GL", "Overhead pabrik total menurut buku besar", "Factory overhead total per ledger", "ARUS", "K3_OVH_GL", ovh, "Neraca saldo", cat="Hanya bulan AKTUAL; akun kontrol, bukan akun beban tambahan")
    if jual: a_("TON_JUAL_AKT", "Ton terjual menurut faktur penjualan", "Tonnes sold per sales invoices", "ton", "p", jual, "Faktur penjualan", cat="Hanya bulan AKTUAL")

def ue_std(m, fak="", per="unit", ket=""):
    """simpul unit economics baku; m: peran -> (node, langkah, fref); fak mengalikan baris Rp per unit (mis. ke per pak)"""
    def g(r):
        return m.get(r, ("", "", ""))
    def fx(r):
        return f"({r}) {fak}" if fak else r
    P = per
    if "harga" in m:
        n, lk, fr = g("harga"); q_("HARGA_JUAL", f"Harga jual bersih per {P}", f"Net selling price per {P}", f"Rp/{P}", fx("@HARGA_NETO[p]"), "p", lk, ue=n, fref=fr)
    if "biaya" in m:
        n, lk, fr = g("biaya"); q_("BIAYA_UNIT", f"Biaya per {P} barang jadi", f"Cost per finished {P}", f"Rp/{P}", fx("@HPP_UNIT[p]"), "p", lk, ue=n, fref=fr)
    if "margin" in m:
        n, lk, fr = g("margin"); q_("MARGIN_UNIT", f"Margin kotor per {P}", f"Gross margin per {P}", f"Rp/{P}", "$HARGA_JUAL[p] - $BIAYA_UNIT[p]", "p", lk, ue=n, fref=fr)
    if "bahan" in m:
        n, lk, fr = g("bahan"); q_("BAHAN_UNIT", f"Biaya bahan per {P} barang jadi", f"Material cost per finished {P}", f"Rp/{P}", fx("JUMLAH_m(@BIAYA_BAHAN[p,m]) / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "rend" in m:
        n, lk, fr = g("rend"); q_("REND_KUM", "Rendemen kumulatif", "Cumulative yield", "%", "@VOL_PROD[p] / @INPUT_UNIT[p]", "p", lk, ue=n, fref=fr)
    if "energi" in m:
        n, lk, fr = g("energi"); q_("ENERGI_UNIT_RP", f"Biaya energi per {P} barang jadi", f"Energy cost per finished {P}", f"Rp/{P}", fx("@ENERGI[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "upah" in m:
        n, lk, fr = g("upah"); q_("UPAH_UNIT", f"Upah langsung per {P} barang jadi", f"Direct labour per finished {P}", f"Rp/{P}", fx("@UPAH_PRODUK[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "ovh" in m:
        n, lk, fr = g("ovh"); q_("OVH_UNIT", f"Overhead per {P} barang jadi", f"Overhead per finished {P}", f"Rp/{P}", fx("@OVH_PRODUK[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "util" in m:
        n, lk, fr = g("util"); q_("UTIL_PENENTU", "Utilisasi tahap penentu", "Bottleneck stage utilisation", "%", "@UTIL_PENENTU", "-", lk, ue=n, fref=fr)
    if "kredit" in m:
        n, lk, fr = g("kredit"); q_("KREDIT_UNIT", f"Kredit produk ikutan per {P} barang jadi", f"By-product credit per finished {P}", f"Rp/{P}", fx("@KREDIT_IKUTAN[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)


# ======================= PRD-01 pabrik pengolahan =======================
def prd01():
    mulai("PRD-01")
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E4.3","produk pati; produk gula kelapa; produk minyak nabati; produk karet olahan; produk kopra olahan")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.2; PR-E3.1; PR-E4.1; PR-E4.2","persiapan bahan; proses utama; pengeringan; kemas",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.1; PR-E4.2","bahan baku utama; bahan penolong; kemasan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E4.3","industri pengguna; distributor; ekspor")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E3.2","listrik; gas; biomassa; solar",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E3.3; PR-E2.5","ampas dan bungkil; limbah persiapan",bag=6)
    # penerimaan dan penilaian mutu
    a_("TERIMA_AKTUAL","Bahan diterima netto aktual","Actual net material received","kg","m","PR-E1.1","Tiket timbang",bag=5)
    x_("KADAR_ZAT","Kadar zat utama bahan","Main substance content of material","%","p","","PR-E1.2",src="Lembar uji mutu bahan",cat="Dasar rendemen teoretis; kadar air dan kotoran tercermin lewat loss standar")
    x_("LOSS_STANDAR","Loss standar proses utama","Standard main-process loss","%","p","","PR-E1.2",src="Standar pabrik")
    q_("REND_TEORETIS","Rendemen teoretis proses utama","Theoretical main-process yield","%","$KADAR_ZAT[p] * (L1.0.SATU - $LOSS_STANDAR[p])","p","PR-E1.2",masuk="@REND_PCT[p,s=proses utama]",ue="y",bag=6)
    x_("REFAKSI","Refaksi mutu bahan","Quality deduction on material","%","-","@REFAKSI_PCT[m=bahan baku utama]","PR-E1.4",ue="px",src="Berita acara refaksi")
    x_("HARGA_KIRIMAN","Harga bahan per kg bayar","Material price per paid kg","Rp/unit","-","@HARGA_LOKAL[m=bahan baku utama]","PR-E1.5",ue="px",src="Tiket timbang dan faktur")
    q_("HARGA_BERSIH","Harga bahan bersih per kg","Net material price per kg","Rp/unit","@HARGA_BAHAN[m=bahan baku utama]","-","PR-E1.4; PR-E1.5",ue="px",bag=5)
    x_("RESEP_UTAMA","Bahan baku utama per kg masuk proses","Main material per input kg","kg/kg","p","@RESEP_MASUK[p,m=bahan baku utama]","PR-E2.1",src="Bon keluar bahan")
    # persiapan
    x_("REND_PERSIAPAN","Rendemen persiapan","Preparation yield","%","p","@REND_PCT[p,s=persiapan bahan]","PR-E2.2",ue="y",src="Lembar hasil persiapan",bag=6)
    x_("KOEF_LIMBAH","Porsi limbah persiapan bernilai jual","Saleable preparation waste share","%","p","@KOEF_IKUTAN[p,b=limbah persiapan,s=persiapan bahan]","PR-E2.2; PR-E2.5",src="Lembar hasil persiapan",bag=6)
    x_("JAM_PERSIAPAN","Jam mesin persiapan per kg masuk","Preparation machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=persiapan bahan]","PR-E2.2",bag=2)
    # proses utama
    x_("JAM_PROSES","Jam mesin proses utama per kg masuk","Main-process machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=proses utama]","PR-E3.1",bag=2)
    x_("KOEF_AMPAS","Porsi ampas dan bungkil dari input proses utama","Residue share of main-process input","%","p","@KOEF_IKUTAN[p,b=ampas dan bungkil,s=proses utama]","PR-E3.3",bag=6)
    x_("LISTRIK_KG","Listrik proses utama per kg masuk","Main-process electricity per input kg","kWh/unit","p","@ENERGI_UNIT[p,s=proses utama,j=listrik]","PR-E3.2",ue="en",src="Lembar energi",bag=6)
    x_("GAS_KG","Gas proses utama per kg masuk","Main-process gas per input kg","m³/unit","p","@ENERGI_UNIT[p,s=proses utama,j=gas]","PR-E3.2",ue="en",src="Lembar energi",bag=6)
    x_("BIOMASSA_KG","Biomassa pengering per kg masuk","Dryer biomass per input kg","kg/unit","p","@ENERGI_UNIT[p,s=pengeringan,j=biomassa]","PR-E3.2; PR-E4.1",ue="en",src="Lembar pengeringan",bag=6)
    x_("HARGA_ENERGI_L3","Harga energi per jenis","Energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E3.2",ue="en",bag=6)
    x_("HARGA_IKUTAN_L3","Harga jual produk ikutan","By-product selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E3.4",ue="co",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual produk ikutan","By-product handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E3.4",ue="co",bag=3)
    # pengeringan dan kemas
    x_("SUSUT_KERING","Susut pengeringan","Drying loss","%","p","","PR-E4.1",src="Lembar pengeringan",bag=6)
    q_("REND_KERING","Rendemen pengeringan","Drying yield","%","L1.0.SATU - $SUSUT_KERING[p]","p","PR-E4.1",masuk="@REND_PCT[p,s=pengeringan]",ue="y")
    x_("REND_KEMAS","Rendemen kemas","Packing yield","%","p","@REND_PCT[p,s=kemas]","PR-E4.2",ue="y",src="Lembar kemas",bag=6)
    x_("KEMASAN_KG","Kemasan per kg terkemas","Packaging per packed kg","satuan/unit","p","@RESEP_KELUAR[p,m=kemasan]","PR-E4.2",ue="pk",src="Lembar kemas")
    # mutu akhir
    x_("HARGA_GRADE_ATAS","Harga jual kelas mutu atas","Upper grade selling price","Rp/unit","p,c","","PR-E4.3",src="Daftar harga",bag=3)
    x_("HARGA_GRADE_BAWAH","Harga jual kelas mutu bawah","Lower grade selling price","Rp/unit","p,c","","PR-E4.3",src="Daftar harga",bag=3)
    x_("PORSI_GRADE_ATAS","Porsi kelas mutu atas","Upper grade share","%","p","","PR-E4.3",src="Sertifikat mutu",bag=3)
    q_("HARGA_RATA_GRADE","Harga jual rata-rata menurut bauran kelas mutu","Average selling price by grade mix","Rp/unit","$HARGA_GRADE_ATAS[p,c] * $PORSI_GRADE_ATAS[p] + $HARGA_GRADE_BAWAH[p,c] * (L1.0.SATU - $PORSI_GRADE_ATAS[p])","p,c","PR-E4.3",masuk="@HARGA",ue="asp",bag=3)
    x_("PROSES_ULANG","Porsi proses ulang atau penurunan kelas","Reprocess or downgrade share","%","p","@REWORK_PCT","PR-E4.5",src="Catatan proses ulang",bag=5,cat="Biaya proses ulang ikut biaya tahap yang dilalui ulang")
    # kapasitas, upah, overhead
    x_("HENTI_TAHAP","Waktu henti per tahap","Downtime by stage","%","s","@HENTI_PCT","PR-E5.1",src="Lembar waktu henti",bag=2)
    x_("JAM_ORANG_TAHAP","Jam orang per kg masuk per tahap","Labour hours per input kg by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E5.2",src="Rekap absensi",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E5.3",ue="oh",bag=4)
    a_("JAM_JALAN_AKTUAL","Jam jalan aktual per tahap","Actual running hours by stage","jam","s","PR-E5.1","Lembar waktu henti",bag=2)
    c_("CEK_JAM_JALAN","Cek jam jalan aktual tidak melebihi jam tersedia","Running hours vs available hours check","jam","$JAM_JALAN_AKTUAL[s] - @JAM_TERSEDIA[s]","s","","PR-E5.1",bag=2)
    # aktual dan neraca massa
    a_("MASUK_AKTUAL","Bahan masuk proses aktual","Actual process input","kg","p","PR-E3.1; PR-E2.1","Lembar batch")
    a_("HASIL_AKTUAL","Produk utama diterima gudang aktual","Actual main product received","kg","p","PR-E3.3; PR-E6.1","Bukti serah terima produksi")
    a_("IKUTAN_AKTUAL","Produk ikutan aktual","Actual by-product","kg","p","PR-E3.3","Lembar hasil batch")
    a_("LOSS_AKTUAL","Loss tercatat aktual","Actual recorded loss","kg","p","PR-E2.5","Lembar hasil persiapan")
    a_("BDP_AKTUAL","Barang dalam proses akhir aktual","Actual closing work in process","kg","p","PR-E6.2","Lembar hitung fisik")
    c_("CEK_MASSA_AKTUAL","Cek keseimbangan kg per tahap","Mass balance check against records","kg","$MASUK_AKTUAL[p] - $HASIL_AKTUAL[p] - $IKUTAN_AKTUAL[p] - $LOSS_AKTUAL[p] - $BDP_AKTUAL[p]","p","T1","PR-E6.3")
    q_("LOSS_TAK_JELAS","Loss tak terjelaskan terhadap bahan masuk","Unexplained loss ratio","%","($MASUK_AKTUAL[p] - $HASIL_AKTUAL[p] - $IKUTAN_AKTUAL[p] - $LOSS_AKTUAL[p] - $BDP_AKTUAL[p]) / $MASUK_AKTUAL[p]","p","PR-E6.3")
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","kg","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.1",bag=5,cat="Hanya bulan AKTUAL")
    gl_umum(pindah="PR-E4.6", hpp="PR-E6.6")
    c_("CEK_PINDAH_BDP","Cek biaya pindah ke barang jadi lawan buku besar","Cost transfer against ledger","Rp",TIE_PINDAH,"-","T2","PR-E4.6")
    c_("CEK_PERS_HPP","Cek beban pokok menurut mutasi persediaan lawan buku besar","COGS from inventory movement against ledger","Rp",TIE_PERS,"-","T3","PR-E6.6")
    # unit economics
    ue_std({"harga":("asp","PR-E4.3","") ,"biaya":("c","PR-E6.6","") ,"margin":("m","PR-E4.6; PR-E6.6","") ,"bahan":("rm","PR-E1.5","") ,"rend":("y","PR-E2.2; PR-E3.3; PR-E4.1","") ,
            "energi":("en","PR-E3.2","") ,"upah":("lab","PR-E5.2","") ,"ovh":("oh","PR-E5.3","") ,"util":("ut","PR-E5.1","") ,"kredit":("co","PR-E3.4","")})
    q_("KEMAS_UNIT","Biaya kemasan per unit barang jadi","Packaging cost per finished unit","Rp/unit","@BIAYA_BAHAN[p,m=kemasan] / @VOL_PROD[p]","p","PR-E4.2",ue="pk")
    q_("VARIANS_BIAYA","Varians produksi menurut kartu biaya","Production variance per cost card","Rp","@VARIANS","-","PR-E5.4",ars="SUBTOTAL",fsli="Beban pokok – varians")
    # peta FSLI
    f_(1,"Pendapatan usaha",P_PDPT,"PR-E4.3")
    f_(2,"Persediaan bahan baku",P_BAHAN_BS,"PR-E1.5; PR-E2.1")
    f_(3,"Barang dalam proses",P_WIP,"PR-E2.5; PR-E3.4; PR-E6.2")
    f_(4,"Persediaan barang jadi",P_JADI,"PR-E4.6; PR-E6.1")
    f_(5,"Beban pokok – bahan baku",P_BHN,"PR-E1.5")
    f_(6,"Beban pokok – upah langsung",P_UPAH,"PR-E5.2")
    f_(7,"Beban pokok – overhead pabrik (energi, penyusutan, perawatan)",P_OVH,"PR-E3.2; PR-E5.3")
    f_(8,"Beban kapasitas tidak terpakai","@IDLE","PR-E5.3")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E3.4")
    lewat("PR-E2.4","","BELUM","dimensi pemasok belum ada di engine E3; kandidat naik lapis")

# ======================= PRD-02 makanan olahan berantai dingin =======================
def prd02():
    mulai("PRD-02")
    PAK = "$BERAT_PAK[p] / L1.0.GRAM_PER_KG"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E5.5","produk daging olahan beku; produk ikan olahan beku; produk siap saji beku")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.2; PR-E2.3; PR-E4.1; PR-E4.2; PR-E5.1; PR-E5.2","thawing; penggilingan; pembentukan; pemasakan; pembekuan; pengemasan",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.1; PR-E3.2; PR-E5.2","protein bahan baku; bahan pengisi dan bumbu; minyak goreng; kemasan primer; karton kemasan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E5.5","ritel modern; horeka dan institusi; distributor beku; daring")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E4.2; PR-E5.1","gas; listrik pembekuan; uap",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E2.3; PR-E5.4","trimming dan potongan; produk turun kelas",bag=6)
    x_("BERAT_PAK","Berat standar per pak","Standard pack weight","gram/pak","p","","PR-E5.2",src="Spesifikasi produk",cat="Konversi dari kg ke pak untuk unit economics")
    # penerimaan
    a_("TERIMA_AKTUAL","Bahan protein diterima netto aktual","Actual net protein received","kg","m","PR-E1.1","Tiket timbang",bag=5)
    x_("GLAZING","Glazing atau kadar air tambahan bahan beku","Glazing share of frozen material","%","-","@REFAKSI_PCT[m=protein bahan baku]","PR-E1.2; PR-E1.4",ue="pr",src="Lembar uji mutu",cat="kg bersih = netto dikurangi glazing")
    x_("HARGA_PROTEIN","Harga protein per kg netto","Protein price per net kg","Rp/unit","-","@HARGA_LOKAL[m=protein bahan baku]","PR-E1.5",ue="pr",src="Faktur pemasok")
    q_("HARGA_PROTEIN_BERSIH","Harga protein bersih per kg","Net protein price per kg","Rp/unit","@HARGA_BAHAN[m=protein bahan baku]","-","PR-E1.4; PR-E1.5",ue="pr",bag=5)
    x_("RESEP_PROTEIN","Protein per kg masuk tahap pertama","Protein per first-stage input kg","kg/kg","p","@RESEP_MASUK[p,m=protein bahan baku]","PR-E2.1",src="Bon keluar bahan",cat="Mengikuti massa masuk thawing")
    a_("KELUAR_AKTUAL","Bahan keluar gudang aktual","Actual material issued","kg","p","PR-E2.1","Bon keluar bahan")
    # thawing dan giling
    x_("DRIP","Drip loss thawing","Thawing drip loss","%","p","","PR-E2.2",src="Lembar thawing",bag=6)
    q_("REND_THAWING","Rendemen thawing","Thawing yield","%","L1.0.SATU - $DRIP[p]","p","PR-E2.2",masuk="@REND_PCT[p,s=thawing]",ue="y")
    x_("REND_GILING","Rendemen penggilingan","Grinding yield","%","p","@REND_PCT[p,s=penggilingan]","PR-E2.3",ue="y",src="Lembar giling",bag=6)
    x_("KOEF_TRIMMING","Porsi trimming dari input giling","Trimming share of grinding input","%","p","@KOEF_IKUTAN[p,b=trimming dan potongan,s=penggilingan]","PR-E2.3",src="Lembar giling",bag=6)
    x_("JAM_GILING","Jam mesin giling per kg masuk","Grinding machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=penggilingan]","PR-E2.3",bag=2)
    a_("DRIP_AKTUAL","Drip loss aktual","Actual drip loss","kg","p","PR-E2.2","Lembar thawing")
    a_("TRIMMING_AKTUAL","Trimming aktual","Actual trimming","kg","p","PR-E2.3","Lembar giling")
    # formula
    x_("PORSI_PENGISI","Bahan pengisi dan bumbu per kg barang jadi","Filler and seasoning per finished kg","kg/kg","p","@RESEP_KELUAR[p,m=bahan pengisi dan bumbu]","PR-E3.1",ue="f",src="Formula aktif",bag=5)
    q_("PORSI_PROTEIN_FORMULA","Porsi protein terhadap pengisi dalam formula","Protein share against filler in formula","%","L1.0.SATU - $PORSI_PENGISI[p]","p","PR-E3.1",ue="f",bag=5)
    a_("TIMBANG_AKTUAL","Bahan ditimbang aktual per batch","Actual weighed material","satuan","m","PR-E3.2","Lembar timbang batch",bag=5)
    x_("SELISIH_TAKARAN","Penyimpangan takaran bahan","Dosing deviation","%","m","@SELISIH_PAKAI","PR-E3.2",src="Lembar timbang batch",bag=5)
    q_("SELISIH_FORMULA_RP","Selisih biaya formula terhadap aktual","Formula cost variance","Rp","JUMLAH_m($TIMBANG_AKTUAL[m] * @HARGA_RATA[m]) - JUMLAH_m(@PAKAI_RP[m])","-","PR-E3.5",ars="SUBTOTAL",fsli="Barang dalam proses – adonan",bag=5)
    c_("CEK_FORMULA","Cek biaya formula vs biaya timbang aktual","Formula vs weighed cost check","Rp","JUMLAH_m(@PAKAI_RP[m]) - JUMLAH_m($TIMBANG_AKTUAL[m] * @HARGA_RATA[m])","-","T2","PR-E3.2; PR-E3.5",bag=5,cat="Hanya bulan AKTUAL; selisih dijelaskan per batch")
    # pembentukan dan pemasakan
    x_("REND_BENTUK","Rendemen pembentukan","Forming yield","%","p","@REND_PCT[p,s=pembentukan]","PR-E4.1",src="Lembar bentuk",bag=6)
    x_("REWORK_BENTUK","Porsi reject bentuk kembali ke adonan","Forming reject returned to dough","%","p","@REWORK_PCT","PR-E4.1",src="Lembar bentuk",bag=5)
    x_("LOSS_MASAK","Susut pemasakan","Cooking loss","%","p","","PR-E4.2",ue="y",src="Lembar masak",bag=6)
    q_("REND_MASAK","Rendemen masak","Cooking yield","%","L1.0.SATU - $LOSS_MASAK[p]","p","PR-E4.2; PR-E4.4",masuk="@REND_PCT[p,s=pemasakan]",ue="y")
    x_("GAS_KG","Gas pemasakan per kg masuk","Cooking gas per input kg","m³/unit","p","@ENERGI_UNIT[p,s=pemasakan,j=gas]","PR-E4.2",ue="en",src="Meter gas",bag=6)
    x_("MINYAK_KG","Minyak goreng per kg barang jadi","Frying oil per finished kg","kg/kg","p","@RESEP_KELUAR[p,m=minyak goreng]","PR-E4.2",ue="en",src="Lembar masak",bag=5)
    x_("HARGA_ENERGI_L3","Harga energi per jenis","Energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E4.2; PR-E5.1",ue="en",bag=6)
    a_("LOSS_MASAK_AKTUAL","Susut masak aktual","Actual cooking loss","kg","p","PR-E4.2","Lembar masak")
    # pembekuan dan kemas
    x_("LISTRIK_BEKU","Listrik pembekuan per kg masuk","Freezing electricity per input kg","kWh/unit","p","@ENERGI_UNIT[p,s=pembekuan,j=listrik pembekuan]","PR-E5.1",ue="en",src="Meter listrik freezer",bag=6)
    x_("JAM_BEKU","Jam freezer per kg masuk","Freezer hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=pembekuan]","PR-E5.1",bag=2)
    x_("REND_BEKU","Rendemen pembekuan","Freezing yield","%","p","@REND_PCT[p,s=pembekuan]","PR-E5.1",src="Lembar pembekuan",bag=6)
    x_("REJECT_KEMAS","Reject kemas dan metal detector","Packing and metal detector reject","%","p","","PR-E5.2",ue="y",src="Catatan reject",bag=6)
    q_("REND_KEMAS","Rendemen kemas","Packing yield","%","L1.0.SATU - $REJECT_KEMAS[p]","p","PR-E5.2",masuk="@REND_PCT[p,s=pengemasan]",ue="y")
    x_("KOEF_TURUN_KELAS","Porsi reject kemas dijual turun kelas","Packing reject sold downgraded","%","p","@KOEF_IKUTAN[p,b=produk turun kelas,s=pengemasan]","PR-E5.2; PR-E5.4",bag=6)
    x_("KEMASAN_PAK","Kemasan primer per pak","Primary packaging per pack","satuan/pak","p","","PR-E5.2",ue="pk",src="Lembar kemas")
    q_("KEMASAN_KG","Kemasan primer per kg barang jadi","Primary packaging per finished kg","satuan/unit","$KEMASAN_PAK[p] / ($BERAT_PAK[p] / L1.0.GRAM_PER_KG)","p","PR-E5.2",masuk="@RESEP_KELUAR[p,m=kemasan primer]",ue="pk",bag=5)
    x_("KARTON_PAK","Karton per pak","Carton per pack","satuan/pak","p","","PR-E5.2",ue="pk",src="Lembar kemas")
    q_("KARTON_KG","Karton per kg barang jadi","Carton per finished kg","satuan/unit","$KARTON_PAK[p] / ($BERAT_PAK[p] / L1.0.GRAM_PER_KG)","p","PR-E5.2",masuk="@RESEP_KELUAR[p,m=karton kemasan]",ue="pk",bag=5)
    x_("HARGA_IKUTAN_L3","Harga jual produk ikutan","By-product selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E5.4",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual produk ikutan","By-product handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E5.4",bag=3)
    a_("PAK_AKTUAL","Pak bagus aktual","Actual good packs","pak","p","PR-E5.2; PR-E7.1","Lembar kemas")
    a_("REJECT_AKTUAL","Reject kemas aktual","Actual packing reject","kg","p","PR-E5.2","Catatan reject")
    c_("CEK_PAK","Cek produksi model vs pak bagus aktual","Model output vs actual packs check","kg","@VOL_PROD[p] - $PAK_AKTUAL[p] * $BERAT_PAK[p] / L1.0.GRAM_PER_KG","p","","PR-E7.1",cat="Hanya bulan AKTUAL")
    # kapasitas, upah, overhead
    x_("HENTI_TAHAP","Waktu henti per tahap","Downtime by stage","%","s","@HENTI_PCT","PR-E6.1",src="Lembar waktu henti",bag=2)
    x_("JAM_ORANG_TAHAP","Jam orang per kg masuk per tahap","Labour hours per input kg by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E6.2",src="Rekap orang dan jam",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E6.3",ue="oh",bag=4)
    a_("JAM_JALAN_AKTUAL","Jam jalan aktual per tahap","Actual running hours by stage","jam","s","PR-E6.1","Lembar waktu henti",bag=2)
    c_("CEK_JAM_JALAN","Cek jam jalan aktual tidak melebihi jam tersedia","Running hours vs available hours check","jam","$JAM_JALAN_AKTUAL[s] - @JAM_TERSEDIA[s]","s","","PR-E6.1",bag=2)
    # gudang
    x_("HARI_STOK_JADI","Hari stok barang jadi beku","Frozen finished goods days","hari","p","@DIO_JADI","PR-E7.2",src="Hitung fisik bulanan",bag=6)
    x_("KEDALUWARSA","Barang jadi kedaluwarsa dimusnahkan","Expired finished goods destroyed","%","p","@PENGHAPUSAN_PCT","PR-E5.4; PR-E7.2",ue="st",src="Daftar stok mendekati kedaluwarsa",bag=6)
    x_("UMUR_SIMPAN","Umur simpan","Shelf life","hari","p","","PR-E7.2",bag=6)
    c_("CEK_UMUR","Cek hari stok tidak melebihi umur simpan","Stock days vs shelf life check","hari","MIN(L1.0.NOL, $UMUR_SIMPAN[p] - @DIO_JADI[p])","p","","PR-E7.2")
    a_("JADI_AKTUAL","Barang jadi diterima gudang aktual","Actual finished goods received","kg","p","PR-E7.1","Bukti serah terima produksi")
    c_("CEK_MASSA_AKTUAL","Cek keseimbangan kg protein","Protein mass balance check","kg","$KELUAR_AKTUAL[p] - $DRIP_AKTUAL[p] - $TRIMMING_AKTUAL[p] - $LOSS_MASAK_AKTUAL[p] - $REJECT_AKTUAL[p] - $JADI_AKTUAL[p]","p","T1","PR-E7.3")
    q_("LOSS_TAK_JELAS","Loss tak terjelaskan terhadap bahan keluar","Unexplained loss ratio","%","($KELUAR_AKTUAL[p] - $DRIP_AKTUAL[p] - $TRIMMING_AKTUAL[p] - $LOSS_MASAK_AKTUAL[p] - $REJECT_AKTUAL[p] - $JADI_AKTUAL[p]) / $KELUAR_AKTUAL[p]","p","PR-E7.3")
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","kg","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.1",bag=5,cat="Hanya bulan AKTUAL")
    gl_umum(hpp="PR-E7.4")
    c_("CEK_PERS_JADI","Cek beban pokok menurut mutasi persediaan lawan buku besar","COGS from inventory movement against ledger","Rp",TIE_PERS,"-","T3","PR-E7.4")
    # unit economics per pak
    ue_std({"harga":("p","PR-E5.5","F1"),"biaya":("c","PR-E5.5","F4"),"margin":("m","PR-E5.5",""),"bahan":("rm","PR-E3.5","F2;F5"),"rend":("y","PR-E4.4","") ,
            "energi":("en","PR-E4.2","F7"),"upah":("lab","PR-E6.2","F6"),"ovh":("oh","PR-E6.3","")}, fak="* "+PAK, per="pak")
    q_("KEMAS_UNIT","Biaya kemasan per pak","Packaging cost per pack","Rp/pak","(@BIAYA_BAHAN[p,m=kemasan primer] + @BIAYA_BAHAN[p,m=karton kemasan]) / @VOL_PROD[p] * "+PAK,"p","PR-E5.2",ue="pk")
    q_("AFKIR_UNIT","Afkir kedaluwarsa per pak terjual","Expired write-off per pack sold","Rp/pak","@AFKIR[p] / @VOL_JUAL_P[p] * "+PAK,"p","PR-E5.4",ue="st",fref="F8")
    q_("DAYA_ENERGI","Biaya energi dan minyak per pak","Energy and oil cost per pack","Rp/pak","(@ENERGI[p] + @BIAYA_BAHAN[p,m=minyak goreng]) / @VOL_PROD[p] * "+PAK,"p","PR-E4.2",ue="en")
    q_("UTIL_PENENTU","Utilisasi tahap penentu","Bottleneck stage utilisation","%","@UTIL_PENENTU","-","PR-E6.1",ue="oh")
    q_("REND_PROTEIN_KUM","Rendemen kumulatif dari protein masuk","Cumulative yield from protein input","%","@VOL_PROD[p] / @INPUT_UNIT[p]","p","PR-E4.4",ue="y")
    # peta FSLI
    f_(1,"Pendapatan usaha",P_PDPT,"PR-E5.5")
    f_(2,"Persediaan bahan baku dan kemasan",P_BAHAN_BS,"PR-E1.5")
    f_(3,"Barang dalam proses",P_WIP,"PR-E2.4; PR-E3.5; PR-E4.4; PR-E5.2")
    f_(4,"Persediaan barang jadi",P_JADI,"PR-E7.1")
    f_(5,"Beban pokok – bahan baku",P_BHN,"PR-E3.5")
    f_(6,"Beban pokok – upah langsung",P_UPAH,"PR-E6.2")
    f_(7,"Beban pokok – overhead (energi, pendingin, penyusutan)",P_OVH,"PR-E4.2; PR-E5.1; PR-E6.3")
    f_(8,"Beban pokok – afkir",P_AFKIR,"PR-E5.4; PR-E7.2")
    f_("HPP","Beban pokok penjualan","JUMLAH_p(@HPP[p])","PR-E7.4")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E5.4")
    f_("IDLE","Beban kapasitas tidak terpakai","@IDLE","PR-E6.3")
    lewat("PR-E2.4","","BELUM","dimensi pemasok belum ada di engine E3; kandidat naik lapis")
    lewat("PR-E4.3","","NONKEUANGAN","suhu inti produk adalah data mutu pangan, tidak membentuk uang atau kuantitas BP")

# ======================= PRD-05 pakan ternak =======================
def prd05():
    mulai("PRD-05")
    S_P = "pelet dan pendinginan"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E5.3","pakan unggas; pakan ruminansia; pakan akuakultur")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E3.1; PR-E3.2; PR-E4.1; PR-E5.1","penggilingan; pencampuran; pelet dan pendinginan; pengemasan",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.1; PR-E2.1; PR-E5.2","jagung dan bahan kasar; bungkil dan sumber protein; premix dan aditif; karung",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E5.3","peternak mitra; distributor dan toko pakan; peternak mandiri")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E3.1; PR-E4.1","listrik; uap",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E3.1","debu dan sisa giling",bag=6)
    # penerimaan dan pengeringan
    a_("TERIMA_AKTUAL","Bahan diterima netto aktual","Actual net material received","kg","m","PR-E1.1","Tiket timbang",bag=5)
    x_("KA_BAHAN","Kadar air bahan basah","Moisture content of wet material","%","-","@REFAKSI_PCT[m=jagung dan bahan kasar]","PR-E1.2",ue="kc",src="Hasil uji mutu bahan",cat="kg bahan kering = netto × sisa setelah kadar air; protein dan aflatoksin dinilai di luar BP")
    x_("REFAKSI_RP","Potongan harga refaksi kadar air","Moisture refaction price cut","Rp/unit","-","","PR-E1.4",ue="kc",src="Berita acara refaksi")
    x_("HARGA_JAGUNG","Harga jagung basah per kg","Wet corn price per kg","Rp/unit","-","","PR-E1.4; PR-E2.1",ue="kc",src="Faktur pemasok")
    x_("BBM_DRYER","Bahan bakar pengering per kg basah","Dryer fuel per wet kg","kg/unit","-","","PR-E1.5",ue="kc",src="Lembar pengeringan",bag=6)
    x_("HARGA_BBM_DRYER","Harga bahan bakar pengering","Dryer fuel price","Rp/satuan","-","","PR-E1.5",ue="kc",bag=6)
    q_("HARGA_JAGUNG_ALL_IN","Harga jagung masuk persediaan sebelum susut air","Corn price into stock before moisture","Rp/unit","$HARGA_JAGUNG - $REFAKSI_RP + $BBM_DRYER * $HARGA_BBM_DRYER","-","PR-E1.5",masuk="@HARGA_LOKAL[m=jagung dan bahan kasar]",ue="kc",bag=5,cat="Biaya pengering ikut nilai persediaan bahan; ditagihkan ke beban pokok saat dipakai")
    q_("HARGA_KERING","Biaya per kg bahan kering","Cost per dry material kg","Rp/unit","@HARGA_BAHAN[m=jagung dan bahan kasar]","-","PR-E1.6",ue="kc",bag=5)
    a_("BASAH_AKTUAL","Bahan basah masuk dryer aktual","Actual wet input to dryer","kg","m","PR-E1.5","Lembar pengeringan")
    a_("KERING_AKTUAL","Bahan kering keluar dryer aktual","Actual dry output from dryer","kg","m","PR-E1.5","Lembar pengeringan")
    c_("CEK_SUSUT_KERING","Cek susut pengeringan model vs aktual","Drying loss model vs actual check","kg","$BASAH_AKTUAL[m] * (L1.0.SATU - @REFAKSI_PCT[m]) - $KERING_AKTUAL[m]","m","","PR-E1.5",bag=5,cat="Hanya bulan AKTUAL")
    # harga dan formula
    x_("HARGA_BUNGKIL","Harga bungkil dan sumber protein","Protein meal price","Rp/unit","-","@HARGA_LOKAL[m=bungkil dan sumber protein]","PR-E2.1",ue="f",src="Daftar harga bahan",bag=5)
    x_("HARGA_PREMIX","Harga premix dan aditif","Premix and additive price","Rp/unit","-","@HARGA_LOKAL[m=premix dan aditif]","PR-E2.1",ue="f",src="Daftar harga bahan",bag=5)
    x_("HARGA_KARUNG","Harga karung","Sack price","Rp/unit","-","@HARGA_LOKAL[m=karung]","PR-E5.2",ue="pk",src="Faktur pemasok",bag=5)
    x_("PORSI_FORMULA","Porsi bahan per kg campuran formula","Formula portion per mash kg","kg/kg","p,m","@RESEP_MASUK","PR-E2.1; PR-E2.2",ue="f",src="Formula aktif",cat="Hasil formulasi biaya terendah dengan batas gizi; batas gizi dipegang program formulasi")
    q_("BIAYA_FORMULA","Biaya formula per ton campuran","Formula cost per mash ton","Rp/unit","JUMLAH_m($PORSI_FORMULA[p,m] * @HARGA_BAHAN[m])","p","PR-E2.2",ue="f",bag=5)
    q_("SPREAD_RENCANA","Spread rencana harga jual terhadap biaya formula","Planned spread of price over formula cost","Rp/unit","@HARGA_NETO[p] - $BIAYA_FORMULA[p]","p","PR-E2.5",ars="TARIF",bag=5)
    # penggilingan dan pencampuran
    x_("LISTRIK_GILING","Listrik giling per ton masuk","Grinding electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=penggilingan,j=listrik]","PR-E3.1",ue="en",src="Meter listrik",bag=6)
    x_("LOSS_GILING","Loss penggilingan dan pencampuran","Grinding and mixing loss","%","p","","PR-E3.1; PR-E3.2",src="Lembar giling",bag=6)
    q_("REND_GILING","Rendemen penggilingan","Grinding yield","%","L1.0.SATU - $LOSS_GILING[p] - $KOEF_DEBU[p]","p","PR-E3.1",masuk="@REND_PCT[p,s=penggilingan]",ue="sh")
    x_("KOEF_DEBU","Porsi debu dan sisa giling","Dust and grinding residue share","%","p","@KOEF_IKUTAN[p,b=debu dan sisa giling,s=penggilingan]","PR-E3.1",src="Lembar giling",bag=6)
    x_("HARGA_DEBU","Harga jual debu dan sisa giling","Dust and residue selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E3.1",bag=3)
    x_("JAM_GILING","Jam mesin giling per ton masuk","Grinding machine hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=penggilingan]","PR-E3.1",bag=2)
    x_("REND_CAMPUR","Rendemen pencampuran","Mixing yield","%","p","@REND_PCT[p,s=pencampuran]","PR-E3.2",src="Lembar dosing",bag=6)
    a_("DOSING_AKTUAL","Dosing aktual per bahan","Actual dosing by material","satuan","m","PR-E3.2","Catatan dosing per batch",bag=5)
    x_("SELISIH_DOSING","Selisih dosing terhadap formula","Dosing deviation from formula","%","m","@SELISIH_PAKAI","PR-E3.2",src="Catatan dosing per batch",bag=5)
    c_("CEK_FORMULA","Cek biaya formula vs biaya dosing aktual","Formula vs actual dosing cost check","Rp","JUMLAH_m(@PAKAI_RP[m]) - JUMLAH_m($DOSING_AKTUAL[m] * @HARGA_RATA[m])","-","T2","PR-E3.2; PR-E3.3",bag=5,cat="Hanya bulan AKTUAL; selisih dosing dijelaskan per batch")
    q_("SELISIH_FORMULA_RP","Selisih biaya formula terhadap aktual per ton","Formula cost variance per ton","Rp","JUMLAH_m($DOSING_AKTUAL[m] * @HARGA_RATA[m]) - JUMLAH_m(@PAKAI_RP[m])","-","PR-E3.3",ars="SUBTOTAL",fsli="Barang dalam proses",bag=5)
    # pelet dan pendinginan
    x_("UAP_TON","Uap pelet per ton masuk","Pellet steam per input ton","satuan energi/unit","p","@ENERGI_UNIT[p,s=pelet dan pendinginan,j=uap]","PR-E4.1",ue="en",src="Lembar pelet",bag=6)
    x_("LISTRIK_PELET","Listrik pelet per ton masuk","Pellet electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=pelet dan pendinginan,j=listrik]","PR-E4.1",ue="en",src="Lembar pelet",bag=6)
    x_("HARGA_ENERGI_L3","Harga energi per jenis","Energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E3.1; PR-E4.1",ue="en",bag=6)
    x_("LAJU_PELET","Laju pellet mill per jam per lini","Pellet mill rate per line-hour","unit/jam","-","@KAP_JAM[s=pelet dan pendinginan]","PR-E4.1",bag=2)
    x_("FINES","Fines kembali ke pellet mill","Fines returned to pellet mill","%","p","@REWORK_PCT","PR-E4.2",ue="sh",src="Hasil uji mutu pelet",bag=5,cat="Durabilitas pelet dan kadar air akhir dinilai di luar BP")
    x_("SHRINK","Shrink pelet dan pendinginan","Pellet and cooling shrink","%","p","","PR-E4.3",ue="sh",src="Timbang setelah cooler",bag=6)
    q_("REND_PELET","Rendemen pelet dan pendinginan","Pellet and cooling yield","%","L1.0.SATU - $SHRINK[p]","p","PR-E4.3",masuk="@REND_PCT[p,s=pelet dan pendinginan]",ue="sh")
    a_("MASH_AKTUAL","Campuran masuk pelet aktual","Actual mash into pellet","ton","p","PR-E4.3","Catatan produksi")
    a_("JADI_AKTUAL","Pakan jadi aktual setelah cooler","Actual finished feed after cooler","ton","p","PR-E4.3","Catatan produksi")
    c_("CEK_SHRINK","Cek ton jadi vs ton campuran","Finished vs mash tonnage check","ton","$MASH_AKTUAL[p] * @REND_PCT[p,s=pelet dan pendinginan] - $JADI_AKTUAL[p]","p","T3","PR-E4.3")
    q_("SELISIH_SHRINK_RP","Selisih shrink terhadap standar","Shrink variance against standard","Rp","JUMLAH_p(($MASH_AKTUAL[p] * @REND_PCT[p,s=pelet dan pendinginan] - $JADI_AKTUAL[p]) * @HPP_UNIT[p])","-","PR-E4.4",ars="SUBTOTAL",fsli="Beban pokok – varians",bag=6)
    # pengemasan
    x_("REJECT_KARUNG","Reject kemas dan karung rusak","Packing reject and damaged sacks","%","p","","PR-E5.2",src="Catatan karung",bag=6)
    x_("OVERWEIGHT","Kelebihan berat per karung","Overweight per sack","%","p","","PR-E5.1",ue="sh",src="Sampel timbang karung",bag=6)
    q_("REND_KEMAS","Rendemen kemas setelah reject dan kelebihan berat","Packing yield after reject and overweight","%","(L1.0.SATU - $REJECT_KARUNG[p]) / (L1.0.SATU + $OVERWEIGHT[p])","p","PR-E5.1; PR-E5.2",masuk="@REND_PCT[p,s=pengemasan]",ue="sh")
    x_("KARUNG_TON","Karung per ton barang jadi","Sacks per finished ton","satuan/unit","p","@RESEP_KELUAR[p,m=karung]","PR-E5.2",ue="pk",src="Catatan karung")
    a_("KARUNG_AKTUAL","Karung terisi aktual","Actual filled sacks","karung","p","PR-E5.1","Catatan kemas")
    # kapasitas, upah, overhead
    x_("HENTI_TAHAP","Waktu henti dan ganti formula per tahap","Downtime and formula changeover by stage","%","s","@HENTI_PCT","PR-E6.1",src="Lembar waktu henti",bag=2)
    x_("JAM_ORANG_TAHAP","Jam orang per ton masuk per tahap","Labour hours per input ton by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E6.2",src="Rekap orang dan jam",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E6.3",ue="oh",bag=4)
    a_("JAM_JALAN_AKTUAL","Jam jalan aktual per tahap","Actual running hours by stage","jam","s","PR-E6.1","Lembar waktu henti",bag=2)
    c_("CEK_JAM_JALAN","Cek jam jalan aktual tidak melebihi jam tersedia","Running hours vs available hours check","jam","$JAM_JALAN_AKTUAL[s] - @JAM_TERSEDIA[s]","s","","PR-E6.1",bag=2)
    # stok dan keseimbangan
    x_("HARI_STOK_BAHAN","Hari stok bahan di silo","Silo material stock days","hari","m","@DIO_BAHAN","PR-E6.4",src="Survei silo",bag=5)
    x_("HARI_STOK_JADI","Hari stok barang jadi","Finished goods stock days","hari","p","@DIO_JADI","PR-E6.4",src="Hitung karung",bag=6)
    a_("STOK_SILO_AKTUAL","Stok silo akhir aktual","Actual closing silo stock","ton","m","PR-E6.4","Survei silo",bag=5)
    c_("CEK_SILO","Cek keseimbangan ton bahan","Material ton balance check","ton","AWAL(@STOK_UNIT[m]) + $BASAH_AKTUAL[m] - ($BASAH_AKTUAL[m] - $KERING_AKTUAL[m]) - @PAKAI_M[m] - $STOK_SILO_AKTUAL[m]","m","T1","PR-E6.4",bag=5)
    gl_umum(pindah="PR-E5.3", hpp="PR-E6.4")
    c_("CEK_PERS_JADI","Cek beban pokok menurut mutasi persediaan lawan buku besar","COGS from inventory movement against ledger","Rp",TIE_PERS,"-","","PR-E5.3; PR-E6.4")
    c_("CEK_PINDAH_BDP","Cek biaya pindah ke barang jadi lawan buku besar","Cost transfer against ledger","Rp",TIE_PINDAH,"-","","PR-E5.3")
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","kg","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.1",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_KARUNG","Cek karung terisi vs produksi","Filled sacks vs output check","ton","@VOL_PROD[p] - $KARUNG_AKTUAL[p] / $KARUNG_TON[p]","p","","PR-E5.1; PR-E5.2",cat="Hanya bulan AKTUAL")
    # unit economics per ton
    ue_std({"harga":("p","PR-E5.3","F1"),"biaya":("c","PR-E5.3","F4"),"margin":("m","PR-E5.3",""),"bahan":("rm","PR-E3.3","F5"),"energi":("en","PR-E4.1","F7"),
            "upah":("lab","PR-E6.2","F6"),"ovh":("oh","PR-E6.3","")}, per="ton")
    q_("REND_KUM","Rendemen kumulatif campuran ke barang jadi","Cumulative mash-to-finished yield","%","@VOL_PROD[p] / @INPUT_UNIT[p]","p","PR-E4.3",ue="sh")
    q_("KEMAS_UNIT","Biaya karung per ton barang jadi","Sack cost per finished ton","Rp/ton","@BIAYA_BAHAN[p,m=karung] / @VOL_PROD[p]","p","PR-E5.2",ue="pk")
    # peta FSLI
    f_(1,"Pendapatan usaha",P_PDPT,"PR-E5.3")
    f_(2,"Persediaan bahan baku (jagung, protein, premix)",P_BAHAN_BS,"PR-E1.6",en="Raw material inventory (corn, protein, premix)")
    f_(3,"Barang dalam proses",P_WIP,"PR-E3.3")
    f_(4,"Persediaan barang jadi",P_JADI,"PR-E5.3")
    f_(5,"Beban pokok – bahan baku",P_BHN,"PR-E3.3")
    f_(6,"Beban pokok – upah langsung",P_UPAH,"PR-E6.2")
    f_(7,"Beban pokok – overhead (uap, listrik, penyusutan)",P_OVH,"PR-E1.5; PR-E4.1; PR-E6.3")
    f_("IDLE","Beban kapasitas tidak terpakai","@IDLE","PR-E6.3")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E3.1")

# ======================= PRD-11 penggilingan beras dan tepung =======================
def prd11():
    mulai("PRD-11")
    S1="pembersihan dan pengeringan"; S2="pecah kulit atau tempering"; S3="penyosohan atau penggilingan roller"; S4="sortasi dan grading"; S5="pengemasan"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E4.4; PR-E5.5","beras sosoh kemasan; tepung terigu kemasan")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.1; PR-E3.1; PR-E3.2; PR-E4.1; PR-E4.2; PR-E5.1; PR-E5.2; PR-E5.3","pembersihan dan pengeringan; pecah kulit atau tempering; penyosohan atau penggilingan roller; sortasi dan grading; pengemasan",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.1; PR-E1.3; PR-E4.2","gabah; gandum; kemasan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E4.4; PR-E6.2","distributor dan grosir; industri pengguna; ritel modern")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E2.1; PR-E3.3","listrik; bahan bakar pengering",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E3.2; PR-E4.1; PR-E5.3","menir; dedak; sekam; beras patah; bran dan pollard",bag=6)
    # penerimaan
    a_("TERIMA_AKTUAL","Bahan diterima netto aktual","Actual net material received","kg","m","PR-E1.1","Tiket timbang",bag=5)
    a_("DIBAYAR_AKTUAL","Kg dibayar setelah refraksi aktual","Actual paid kg after deduction","kg","m","PR-E1.3","Tabel harga dan tiket timbang",bag=5)
    x_("REFRAKSI_GABAH","Refraksi mutu gabah","Paddy quality deduction","%","-","@REFAKSI_PCT[m=gabah]","PR-E1.2; PR-E1.3",ue="in",src="Hasil uji mutu bahan",cat="Kadar air, hampa, butir hijau dan kapur diuji di luar BP; efeknya masuk lewat refraksi")
    x_("REFRAKSI_GANDUM","Refraksi mutu gandum","Wheat quality deduction","%","-","@REFAKSI_PCT[m=gandum]","PR-E1.2; PR-E1.3",ue="in",src="Hasil uji mutu bahan",cat="Protein, kadar air, dan test weight diuji di luar BP")
    x_("HARGA_GABAH","Harga gabah per kg bayar","Paddy price per paid kg","Rp/unit","-","@HARGA_LOKAL[m=gabah]","PR-E1.3; PR-E1.5",ue="in",src="Tabel harga pemilik",bag=5)
    x_("HARGA_GANDUM","Harga gandum per kg bayar","Wheat price per paid kg","Rp/unit","-","@HARGA_LOKAL[m=gandum]","PR-E1.3; PR-E1.5",ue="in",src="Faktur pemasok",bag=5)
    x_("HARGA_KARUNG","Harga kemasan","Packaging price","Rp/unit","-","@HARGA_LOKAL[m=kemasan]","PR-E4.2; PR-E6.1",src="Faktur pemasok",bag=5)
    q_("HARGA_BERSIH_GABAH","Harga gabah bersih per kg","Net paddy price per kg","Rp/unit","@HARGA_BAHAN[m=gabah]","-","PR-E1.3",ue="in",bag=5)
    q_("HARGA_BERSIH_GANDUM","Harga gandum bersih per kg","Net wheat price per kg","Rp/unit","@HARGA_BAHAN[m=gandum]","-","PR-E1.3",ue="in",bag=5)
    x_("RESEP_GABAH","Gabah per kg masuk tahap pertama","Paddy per first-stage input kg","kg/kg","-","@RESEP_MASUK[p=beras sosoh kemasan,m=gabah]","PR-E1.6; PR-E2.1",bag=5)
    x_("RESEP_GANDUM","Gandum per kg masuk tahap pertama","Wheat per first-stage input kg","kg/kg","-","@RESEP_MASUK[p=tepung terigu kemasan,m=gandum]","PR-E5.1",bag=5)
    a_("STOK_SILO_AKTUAL","Stok bahan per lot dan silo aktual","Actual material stock by lot and silo","kg","m","PR-E1.6","Label lot dan silo",bag=5)
    c_("CEK_SILO","Cek stok bahan model vs silo","Material stock model vs silo check","kg","@STOK_UNIT[m] - $STOK_SILO_AKTUAL[m]","m","","PR-E1.6",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","kg","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.1",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_DIBAYAR","Cek kg dibayar vs diterima setelah refraksi","Paid kg vs received after deduction check","kg","$TERIMA_AKTUAL[m] * (L1.0.SATU - @REFAKSI_PCT[m]) - $DIBAYAR_AKTUAL[m]","m","","PR-E1.3",bag=5,cat="Hanya bulan AKTUAL")
    # pengeringan
    x_("SUSUT_KERING","Susut pengeringan gabah","Paddy drying loss","%","p","","PR-E2.1",ue="dry",src="Lembar pengeringan",bag=6)
    q_("REND_KERING","Rendemen pengeringan","Drying yield","%","L1.0.SATU - $SUSUT_KERING[p]","p","PR-E2.1",masuk="@REND_PCT[p,s=pembersihan dan pengeringan]",ue="dry")
    x_("BBM_KERING","Bahan bakar pengering per kg masuk","Dryer fuel per input kg","satuan energi/unit","p","@ENERGI_UNIT[p,s=pembersihan dan pengeringan,j=bahan bakar pengering]","PR-E2.1",ue="en",src="Lembar pengeringan",bag=6)
    x_("JAM_KERING","Jam mesin pengering per kg masuk","Dryer machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=pembersihan dan pengeringan]","PR-E2.1",bag=2)
    a_("BASAH_AKTUAL","Gabah basah masuk pengering aktual","Actual wet paddy into dryer","kg","p","PR-E2.1","Lembar pengeringan")
    a_("GKG_AKTUAL","Gabah kering giling aktual masuk lini","Actual dried paddy into mill line","kg","p","PR-E2.5; PR-E3.1","Kartu stok GKG")
    c_("CEK_KERING","Cek gabah kering model vs aktual","Dried paddy model vs actual check","kg","$BASAH_AKTUAL[p] * @REND_PCT[p,s=pembersihan dan pengeringan] - $GKG_AKTUAL[p]","p","","PR-E2.1; PR-E2.5",cat="Hanya bulan AKTUAL")
    q_("BIAYA_GKG","Biaya per kg gabah kering giling","Cost per dried paddy kg","Rp/unit","(@BIAYA_BAHAN[p,m=gabah] + @ENERGI[p]) / @OUTPUT_STASIUN[p,s=pembersihan dan pengeringan]","p","PR-E2.2")
    # pecah kulit dan penyosohan
    x_("REND_PECAH","Rendemen pecah kulit atau tempering","Husking or tempering yield","%","p","@REND_PCT[p,s=pecah kulit atau tempering]","PR-E3.1; PR-E5.1",src="Lembar batch",bag=6)
    x_("KOEF_SEKAM","Porsi sekam dari input pecah kulit","Husk share of husking input","%","p","@KOEF_IKUTAN[p,b=sekam,s=pecah kulit atau tempering]","PR-E3.2",src="Lembar hasil shift",bag=6)
    x_("JAM_PECAH","Jam mesin pecah kulit atau tempering per kg masuk","Husking or tempering machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=pecah kulit atau tempering]","PR-E3.1; PR-E5.1",bag=2)
    x_("REND_GILING","Rendemen giling atau extraction rate","Milling yield or extraction rate","%","p","@REND_PCT[p,s=penyosohan atau penggilingan roller]","PR-E3.2; PR-E5.3",ue="ren",src="Lembar hasil shift",bag=6)
    x_("KOEF_MENIR","Porsi menir dari input penyosohan","Broken-grain share of polishing input","%","p","@KOEF_IKUTAN[p,b=menir,s=penyosohan atau penggilingan roller]","PR-E3.2",src="Lembar hasil shift",bag=6)
    x_("KOEF_DEDAK","Porsi dedak dari input penyosohan","Bran share of polishing input","%","p","@KOEF_IKUTAN[p,b=dedak,s=penyosohan atau penggilingan roller]","PR-E3.2",src="Lembar hasil shift",bag=6)
    x_("KOEF_BRAN","Porsi bran dan pollard dari input roller","Bran and pollard share of roller input","%","p","@KOEF_IKUTAN[p,b=bran dan pollard,s=penyosohan atau penggilingan roller]","PR-E5.3",src="Lembar hasil shift",bag=6)
    x_("JAM_GILING","Jam mesin giling per kg masuk","Milling machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=penyosohan atau penggilingan roller]","PR-E3.1; PR-E5.2",bag=2)
    x_("LISTRIK_GILING","Listrik giling per kg masuk","Milling electricity per input kg","kWh/unit","p","@ENERGI_UNIT[p,s=penyosohan atau penggilingan roller,j=listrik]","PR-E3.3; PR-E5.5",ue="en",src="Meter listrik lini giling",bag=6)
    x_("HARGA_ENERGI_L3","Harga energi per jenis","Energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E2.1; PR-E3.3",ue="en",bag=6)
    x_("HARGA_IKUTAN_L3","Harga jual produk samping","By-product selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E3.4; PR-E5.5",ue="by",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual produk samping","By-product handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E3.4",ue="by",bag=3)
    a_("BERAS_AKTUAL","Beras sosoh atau tepung dihasilkan aktual","Actual polished rice or flour produced","kg","p","PR-E3.2; PR-E3.7; PR-E5.8","Lembar hasil shift")
    a_("MENIR_AKTUAL","Menir aktual","Actual broken grain","kg","p","PR-E3.2","Lembar hasil shift")
    a_("DEDAK_AKTUAL","Dedak, bran, dan pollard aktual","Actual bran and pollard","kg","p","PR-E3.2; PR-E5.3","Lembar hasil shift")
    a_("SEKAM_AKTUAL","Sekam aktual","Actual husk","kg","p","PR-E3.2","Lembar hasil shift")
    a_("LOSS_AKTUAL","Loss giling tercatat aktual","Actual recorded milling loss","kg","p","PR-E3.2","Lembar hasil shift")
    c_("CEK_MASSA_GILING","Cek keseimbangan kg giling","Milling mass balance check","kg","$GKG_AKTUAL[p] - $BERAS_AKTUAL[p] - $MENIR_AKTUAL[p] - $DEDAK_AKTUAL[p] - $SEKAM_AKTUAL[p] - $LOSS_AKTUAL[p]","p","T1","PR-E3.2; PR-E6.3")
    a_("GANDUM_AKTUAL","Gandum masuk aktual","Actual wheat input","kg","-","PR-E5.1","Lembar tempering")
    a_("AIR_AKTUAL","Air conditioning aktual","Actual conditioning water","kg","-","PR-E5.1","Lembar tempering")
    a_("TEPUNG_AKTUAL","Tepung dihasilkan aktual","Actual flour produced","kg","-","PR-E5.3","Lembar hasil shift")
    a_("BRAN_AKTUAL","Bran dan pollard aktual","Actual bran and pollard","kg","-","PR-E5.3","Lembar hasil shift")
    a_("LOSS_GANDUM_AKTUAL","Loss gandum tercatat aktual","Actual recorded wheat loss","kg","-","PR-E5.3","Lembar hasil shift")
    c_("CEK_MASSA_TEPUNG","Cek keseimbangan kg milling","Wheat milling mass balance check","kg","$GANDUM_AKTUAL + $AIR_AKTUAL - $TEPUNG_AKTUAL - $BRAN_AKTUAL - $LOSS_GANDUM_AKTUAL","-","T2","PR-E5.3; PR-E5.8")
    q_("LOSS_TAK_JELAS","Loss tak terjelaskan terhadap gabah kering","Unexplained loss ratio","%","($GKG_AKTUAL[p] - $BERAS_AKTUAL[p] - $MENIR_AKTUAL[p] - $DEDAK_AKTUAL[p] - $SEKAM_AKTUAL[p] - $LOSS_AKTUAL[p]) / $GKG_AKTUAL[p]","p","PR-E3.2")
    q_("SPREAD_GILING","Spread harga jual terhadap harga bahan per rendemen","Price spread over material cost per yield","Rp/unit","@HARGA_NETO[p] - JUMLAH_m(@RESEP_MASUK[p,m] * @HARGA_BAHAN[m]) / @REND_PCT[p,s=penyosohan atau penggilingan roller]","p","PR-E5.5")
    q_("BIAYA_BERAS","Biaya beras atau tepung setelah kredit produk samping","Rice or flour cost after by-product credit","Rp/unit","@BIAYA_PROD[p] / @VOL_PROD[p]","p","PR-E3.4; PR-E5.5")
    c_("CEK_BIAYA_TRANSFER","Cek biaya produksi model lawan kartu biaya","Production cost against cost card","Rp",TIE_BIAYA,"-","T3","PR-E3.4; PR-E4.4")
    # sortasi dan kemas
    x_("PORSI_KEPALA","Porsi beras kepala dari input sortasi","Head rice share of sorting input","%","p","@REND_PCT[p,s=sortasi dan grading]","PR-E4.1",ue="head",src="Lembar sortasi",bag=6)
    x_("KOEF_PATAH","Porsi beras patah dari input sortasi","Broken rice share of sorting input","%","p","@KOEF_IKUTAN[p,b=beras patah,s=sortasi dan grading]","PR-E4.1",src="Lembar sortasi",bag=6)
    x_("JAM_SORTASI","Jam mesin sortasi per kg masuk","Sorting machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=sortasi dan grading]","PR-E4.1",bag=2)
    a_("KEPALA_AKTUAL","Beras kepala atau tepung grade utama aktual","Actual head rice or main grade flour","kg","p","PR-E4.1","Lembar sortasi")
    a_("PATAH_AKTUAL","Beras patah aktual","Actual broken rice","kg","p","PR-E4.1","Lembar sortasi")
    a_("REJECT_SORTASI_AKTUAL","Reject sortasi aktual","Actual sorting reject","kg","p","PR-E4.1","Lembar sortasi")
    c_("CEK_SORTASI","Cek keseimbangan kg sortasi","Sorting mass balance check","kg","$BERAS_AKTUAL[p] - $KEPALA_AKTUAL[p] - $PATAH_AKTUAL[p] - $REJECT_SORTASI_AKTUAL[p]","p","","PR-E4.1")
    x_("ISI_SAK","Isi bersih per sak","Net content per sack","kg/sak","p","","PR-E4.2; PR-E6.1",src="Spesifikasi SKU",bag=5)
    x_("SAK_RUSAK","Sak rusak dan kemasan terbuang","Damaged and wasted sacks","%","p","","PR-E4.2; PR-E6.3",src="Catatan kemas",bag=5)
    q_("KEMASAN_KG","Kemasan per kg barang jadi termasuk rusak","Packaging per finished kg incl. waste","satuan/unit","(L1.0.SATU + $SAK_RUSAK[p]) / $ISI_SAK[p]","p","PR-E4.2; PR-E6.1",masuk="@RESEP_KELUAR[p,m=kemasan]",ue="pk",bag=5)
    x_("SELISIH_ISI","Kelebihan berat isi terhadap label","Fill overweight against label","%","p","","PR-E4.3",src="Cek berat isi",bag=6)
    x_("REJECT_KEMAS","Reject kemas","Packing reject","%","p","","PR-E4.2",src="Catatan kemas",bag=6)
    q_("REND_KEMAS","Rendemen kemas setelah reject dan kelebihan isi","Packing yield after reject and overfill","%","(L1.0.SATU - $REJECT_KEMAS[p]) / (L1.0.SATU + $SELISIH_ISI[p])","p","PR-E4.2; PR-E4.3",masuk="@REND_PCT[p,s=pengemasan]")
    a_("SAK_AKTUAL","Sak terisi aktual per SKU","Actual filled sacks by SKU","sak","p","PR-E4.2; PR-E6.1","Lembar kemas")
    c_("CEK_SAK","Cek produksi model vs sak terisi","Model output vs filled sacks check","kg","@VOL_PROD[p] - $SAK_AKTUAL[p] * $ISI_SAK[p]","p","","PR-E6.1",cat="Hanya bulan AKTUAL")
    # kapasitas, upah, gudang
    x_("HENTI_TAHAP","Waktu henti per tahap","Downtime by stage","%","s","@HENTI_PCT","PR-E3.1; PR-E5.2",src="Lembar waktu henti",bag=2)
    x_("JAM_ORANG_TAHAP","Jam orang per kg masuk per tahap","Labour hours per input kg by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E4.2; PR-E6.1",ue="pk",src="Rekap absensi",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E5.5",bag=4)
    x_("HARI_STOK_JADI","Hari stok barang jadi","Finished goods stock days","hari","p","@DIO_JADI","PR-E6.2; PR-E6.3",src="Opname bulanan",bag=6)
    x_("SUSUT_OPNAME","Susut persediaan jadi dari opname","Stock shrinkage from count","%","p","@PENGHAPUSAN_PCT","PR-E6.3",src="Opname bulanan",fref="F8",bag=6)
    a_("OPNAME_AKTUAL","Stok barang jadi hasil opname","Counted finished goods stock","kg","p","PR-E6.2; PR-E6.3","Opname bulanan")
    c_("CEK_OPNAME","Cek stok jadi model vs opname","Finished goods model vs count check","kg","@STOK_JADI_UNIT[p] - $OPNAME_AKTUAL[p]","p","","PR-E6.3",cat="Hanya bulan AKTUAL; selisih dicatat sebagai susut persediaan")
    q_("MODAL_KERJA","Modal kerja persediaan jadi","Finished goods working capital","Rp","@DIO_JADI[p] * @HPP_UNIT[p] * @VOL_JUAL_P[p] / L1.1.HARI_KAL","p","PR-E6.3; PR-E6.4",ue="wc",ars="SUBTOTAL",fsli="Persediaan barang jadi",bag=14)
    # unit economics per kg
    ue_std({"harga":("p","PR-E4.4","") ,"biaya":("c","PR-E4.4","F6"),"margin":("m","PR-E4.4",""),"bahan":("raw","PR-E3.4",""),"upah":("pk","PR-E4.2",""),"util":("util","PR-E3.1",""),"kredit":("by","PR-E3.4","F5")}, per="kg")
    q_("REND_KUM","Rendemen kumulatif bahan ke barang jadi","Cumulative material-to-finished yield","%","@VOL_PROD[p] / @INPUT_UNIT[p]","p","PR-E3.2; PR-E5.3",ue="ren")
    # peta FSLI
    f_(1,"Persediaan bahan baku (gabah, gandum)",P_BAHAN_BS,"PR-E1.3; PR-E2.2")
    f_(2,"Utang usaha pemasok",P_UTANG,"PR-E1.3")
    f_(3,"Beban pokok – energi (pengering, listrik)",P_ENERGI,"PR-E2.1; PR-E3.3")
    f_(4,"Persediaan BDP",P_WIP,"PR-E3.4; PR-E5.5")
    f_(5,"Persediaan produk samping",P_IKT_BS,"PR-E3.4; PR-E6.4")
    f_(6,"Persediaan barang jadi",P_JADI,"PR-E4.4; PR-E6.4")
    f_(7,"Beban pokok – upah langsung dan kemasan","JUMLAH_p(@UPAH_PRODUK[p]) + JUMLAH_p(@BIAYA_BAHAN[p,m=kemasan])","PR-E4.2; PR-E6.1")
    f_(8,"Beban pokok – susut persediaan",P_AFKIR,"PR-E6.3")
    f_("PDPT","Pendapatan usaha",P_PDPT,"PR-E4.4")
    f_("OVH","Beban pokok – overhead pabrik",P_OVH,"PR-E5.5")
    lewat("PR-E5.4","","NONKEUANGAN","uji abu dan protein tepung adalah data mutu lot, tidak membentuk uang atau kuantitas BP")

# ======================= PRD-12 pengolahan hasil pertanian =======================
def prd12():
    mulai("PRD-12")
    S1="persiapan bahan"; S2="ekstraksi atau pengepresan"; S3="pengeringan"; S4="sortasi dan kemas"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E5.4","produk pati; produk minyak kasar; produk jagung olahan; produk kacang olahan")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.1; PR-E3.1; PR-E4.1; PR-E5.1; PR-E5.2","persiapan bahan; ekstraksi atau pengepresan; pengeringan; sortasi dan kemas",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.1; PR-E5.2","bahan segar; kemasan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E5.4","pabrik pengguna; distributor; ekspor")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E2.2; PR-E4.1","bahan bakar pengering; listrik; air proses",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E3.2; PR-E6.1; PR-E2.1","ampas dan onggok; bungkil; kulit dan kotoran; grade bawah",bag=6)
    # penerimaan
    a_("TERIMA_AKTUAL","Bahan diterima netto aktual","Actual net material received","kg","m","PR-E1.1","Tiket timbang",bag=5)
    a_("DIBAYAR_AKTUAL","Kg dibayar setelah rafaksi aktual","Actual paid kg after deduction","kg","m","PR-E1.3","Tabel harga dan tiket timbang",bag=5)
    x_("KADAR_UTAMA","Kadar zat utama bahan segar","Main substance content of fresh material","%","p","","PR-E1.2",src="Hasil uji sampel",cat="Kadar air dan kotoran diuji di luar BP; efeknya lewat rafaksi")
    x_("RAFAKSI","Rafaksi mutu bahan","Quality deduction on material","%","-","@REFAKSI_PCT[m=bahan segar]","PR-E1.2; PR-E1.3",ue="in",src="Tabel harga pemilik")
    x_("HARGA_BAHAN_L3","Harga bahan segar per kg bayar","Fresh material price per paid kg","Rp/unit","-","@HARGA_LOKAL[m=bahan segar]","PR-E1.3; PR-E1.5",ue="in",src="Tabel harga pemilik",bag=5)
    x_("HARGA_KEMASAN","Harga kemasan","Packaging price","Rp/unit","-","@HARGA_LOKAL[m=kemasan]","PR-E5.2",src="Faktur pemasok",bag=5)
    q_("HARGA_BERSIH","Harga bahan bersih per kg","Net material price per kg","Rp/unit","@HARGA_BAHAN[m=bahan segar]","-","PR-E1.3",ue="in",bag=5)
    x_("RESEP_BAHAN","Bahan segar per kg masuk tahap pertama","Fresh material per first-stage input kg","kg/kg","p","@RESEP_MASUK[p,m=bahan segar]","PR-E1.6; PR-E2.1",bag=5)
    a_("LOT_AKTUAL","Bahan per lot menunggu aktual","Actual material per waiting lot","kg","m","PR-E1.6","Catatan lot dan jam tiba",bag=5)
    c_("CEK_LOT","Cek stok bahan model vs lot menunggu","Material stock model vs lots check","kg","@STOK_UNIT[m] - $LOT_AKTUAL[m]","m","","PR-E1.6",bag=5,cat="Hanya bulan AKTUAL; bahan segar harus diolah sebelum rusak")
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","kg","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.1",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_DIBAYAR","Cek kg dibayar vs diterima setelah rafaksi","Paid kg vs received after deduction check","kg","$TERIMA_AKTUAL[m] * (L1.0.SATU - @REFAKSI_PCT[m]) - $DIBAYAR_AKTUAL[m]","m","","PR-E1.3",bag=5,cat="Hanya bulan AKTUAL")
    # persiapan
    x_("REND_PERSIAPAN","Rendemen persiapan","Preparation yield","%","p","@REND_PCT[p,s=persiapan bahan]","PR-E2.1",ue="yp",src="Lembar hasil persiapan",bag=6)
    x_("KOEF_KULIT","Porsi kulit dan kotoran dari input persiapan","Peel and dirt share of preparation input","%","p","@KOEF_IKUTAN[p,b=kulit dan kotoran,s=persiapan bahan]","PR-E2.1",src="Lembar hasil persiapan",bag=6)
    x_("JAM_PERSIAPAN","Jam mesin persiapan per kg masuk","Preparation machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=persiapan bahan]","PR-E2.2",bag=2)
    x_("AIR_PROSES_KG","Air proses per kg masuk persiapan","Process water per preparation input kg","m³/unit","p","@ENERGI_UNIT[p,s=persiapan bahan,j=air proses]","PR-E2.2",src="Meter air",bag=6)
    x_("JAM_ORANG_TAHAP","Hari kerja dan jam orang per kg masuk per tahap","Labour days and hours per input kg by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E2.2",ue="lab",src="Rekap hari kerja",bag=2)
    a_("RESTAN_AKTUAL","Restan bahan menunggu aktual","Actual waiting material","kg","p","PR-E2.3","Catatan lot dan jam tunggu")
    # ekstraksi
    x_("KOEF_AMPAS","Porsi ampas dan bungkil dari input ekstraksi","Residue share of extraction input","%","p","@KOEF_IKUTAN[p,b=ampas dan onggok,s=ekstraksi atau pengepresan]","PR-E3.2; PR-E3.3",src="Lembar hasil batch",bag=6)
    x_("KOEF_BUNGKIL","Porsi bungkil dari input ekstraksi","Oil cake share of extraction input","%","p","@KOEF_IKUTAN[p,b=bungkil,s=ekstraksi atau pengepresan]","PR-E3.2",src="Lembar hasil batch",bag=6)
    x_("JAM_EKSTRAKSI","Jam mesin ekstraksi per kg masuk","Extraction machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=ekstraksi atau pengepresan]","PR-E3.1",bag=2)
    x_("SISA_AMPAS","Zat utama tersisa di ampas","Main substance left in residue","%","p","","PR-E3.3",src="Uji ampas",cat="Menjadi dasar loss ekstraksi")
    q_("LOSS_EKSTRAKSI","Loss ekstraksi terhadap zat utama","Extraction loss on main substance","%","$SISA_AMPAS[p] * $KOEF_AMPAS[p] / $KADAR_UTAMA[p]","p","PR-E3.3")
    q_("REND_EKSTRAKSI","Rendemen ekstraksi atau pengepresan","Extraction or pressing yield","%","$KADAR_UTAMA[p] * (L1.0.SATU - $LOSS_EKSTRAKSI[p])","p","PR-E3.2; PR-E3.3",masuk="@REND_PCT[p,s=ekstraksi atau pengepresan]",ue="ye")
    # pengeringan
    x_("SUSUT_AIR","Susut air pengeringan","Drying water loss","%","p","","PR-E4.1",ue="yd",src="Lembar pengeringan",bag=6)
    q_("REND_KERING","Rendemen pengeringan","Drying yield","%","L1.0.SATU - $SUSUT_AIR[p]","p","PR-E4.1",masuk="@REND_PCT[p,s=pengeringan]",ue="yd")
    x_("BBM_KERING","Bahan bakar pengering per kg masuk","Dryer fuel per input kg","satuan energi/unit","p","@ENERGI_UNIT[p,s=pengeringan,j=bahan bakar pengering]","PR-E4.1",ue="en",src="Lembar pengeringan",bag=6)
    x_("LISTRIK_PROSES","Listrik proses per kg masuk ekstraksi","Process electricity per extraction input kg","kWh/unit","p","@ENERGI_UNIT[p,s=ekstraksi atau pengepresan,j=listrik]","PR-E3.1; PR-E4.1",ue="en",src="Meter listrik",bag=6)
    x_("HARGA_ENERGI_L3","Harga energi per jenis","Energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E2.2; PR-E4.1",ue="en",bag=6)
    x_("JAM_KERING","Jam mesin pengering per kg masuk","Dryer machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=pengeringan]","PR-E4.1",bag=2)
    x_("HARGA_IKUTAN_L3","Harga jual produk samping","By-product selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E3.6; PR-E6.1",ue="by",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual produk samping","By-product handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E3.6; PR-E6.1",ue="by",bag=3)
    # sortasi dan kemas
    x_("PORSI_GRADE_UTAMA","Porsi grade utama dari input sortasi","Main grade share of sorting input","%","p","@REND_PCT[p,s=sortasi dan kemas]","PR-E5.1",src="Lembar sortasi",bag=6)
    x_("KOEF_GRADE_BAWAH","Porsi grade bawah dari input sortasi","Lower grade share of sorting input","%","p","@KOEF_IKUTAN[p,b=grade bawah,s=sortasi dan kemas]","PR-E5.1",src="Lembar sortasi",bag=6)
    x_("JAM_KEMAS","Jam mesin sortasi dan kemas per kg masuk","Sorting and packing machine hours per input kg","jam/unit","p","@JAM_MESIN_UNIT[p,s=sortasi dan kemas]","PR-E5.1",bag=2)
    x_("ISI_SAK","Isi bersih per sak","Net content per sack","kg/sak","p","","PR-E5.2; PR-E6.2",src="Spesifikasi SKU",bag=5)
    x_("SAK_RUSAK","Sak rusak dan kemasan terbuang","Damaged and wasted sacks","%","p","","PR-E5.2",src="Catatan kemas",bag=5)
    q_("KEMASAN_KG","Kemasan per kg barang jadi termasuk rusak","Packaging per finished kg incl. waste","satuan/unit","(L1.0.SATU + $SAK_RUSAK[p]) / $ISI_SAK[p]","p","PR-E5.2",masuk="@RESEP_KELUAR[p,m=kemasan]",ue="lab",bag=5)
    a_("SAK_AKTUAL","Sak terisi aktual per SKU","Actual filled sacks by SKU","sak","p","PR-E5.2; PR-E6.2","Lembar kemas")
    c_("CEK_SAK","Cek produksi model vs sak terisi","Model output vs filled sacks check","kg","@VOL_PROD[p] - $SAK_AKTUAL[p] * $ISI_SAK[p]","p","","PR-E5.2; PR-E6.2",cat="Hanya bulan AKTUAL")
    # neraca massa dan ties
    a_("BAHAN_AKTUAL","Bahan olah per lot aktual","Actual material processed per lot","kg","p","PR-E2.1; PR-E3.1","Lembar hasil persiapan")
    a_("UTAMA_AKTUAL","Produk utama aktual","Actual main product","kg","p","PR-E3.2; PR-E5.1","Lembar hasil batch")
    a_("SAMPING_AKTUAL","Produk samping aktual","Actual by-product","kg","p","PR-E3.2; PR-E6.1","Lembar hasil batch")
    a_("KULIT_AKTUAL","Kulit dan kotoran aktual","Actual peel and dirt","kg","p","PR-E2.1","Lembar hasil persiapan")
    a_("AIR_AKTUAL","Air menguap aktual","Actual evaporated water","kg","p","PR-E4.1","Lembar pengeringan")
    a_("LOSS_AKTUAL","Loss tercatat aktual","Actual recorded loss","kg","p","PR-E3.3","Lembar hasil batch")
    c_("CEK_MASSA_LOT","Cek keseimbangan kg per lot","Lot mass balance check","kg","$BAHAN_AKTUAL[p] - $UTAMA_AKTUAL[p] - $SAMPING_AKTUAL[p] - $KULIT_AKTUAL[p] - $AIR_AKTUAL[p] - $LOSS_AKTUAL[p] - $RESTAN_AKTUAL[p]","p","T1","PR-E2.3; PR-E3.2")
    c_("CEK_KADAR","Cek rendemen tidak melebihi kadar zat utama masuk","Yield not above input content check","kg","MIN(L1.0.NOL, $BAHAN_AKTUAL[p] * $KADAR_UTAMA[p] - $UTAMA_AKTUAL[p])","p","T2","PR-E1.2; PR-E3.2")
    c_("CEK_BIAYA_TRANSFER","Cek biaya produksi model lawan kartu biaya","Production cost against cost card","Rp",TIE_BIAYA,"-","T3","PR-E3.6; PR-E4.5; PR-E5.4")
    q_("LOSS_TAK_JELAS","Loss tak terjelaskan terhadap bahan olah","Unexplained loss ratio","%","($BAHAN_AKTUAL[p] - $UTAMA_AKTUAL[p] - $SAMPING_AKTUAL[p] - $KULIT_AKTUAL[p] - $AIR_AKTUAL[p] - $LOSS_AKTUAL[p] - $RESTAN_AKTUAL[p]) / $BAHAN_AKTUAL[p]","p","PR-E2.3")
    # kapasitas dan gudang
    x_("HENTI_TAHAP","Waktu henti per tahap","Downtime by stage","%","s","@HENTI_PCT","PR-E3.1",src="Lembar waktu henti",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E3.1",ue="util",bag=4)
    x_("HARI_STOK_JADI","Hari stok barang jadi","Finished goods stock days","hari","p","@DIO_JADI","PR-E6.3",src="Opname bulanan",bag=6)
    x_("SUSUT_OPNAME","Susut persediaan jadi dari opname","Stock shrinkage from count","%","p","@PENGHAPUSAN_PCT","PR-E6.3",src="Opname bulanan",fref="F7",bag=6)
    a_("OPNAME_AKTUAL","Stok barang jadi hasil opname","Counted finished goods stock","kg","p","PR-E6.3","Opname bulanan")
    c_("CEK_OPNAME","Cek stok jadi model vs opname","Finished goods model vs count check","kg","@STOK_JADI_UNIT[p] - $OPNAME_AKTUAL[p]","p","","PR-E6.3",cat="Hanya bulan AKTUAL")
    q_("MODAL_KERJA","Modal kerja persediaan jadi","Finished goods working capital","Rp","@DIO_JADI[p] * @HPP_UNIT[p] * @VOL_JUAL_P[p] / L1.1.HARI_KAL","p","PR-E6.3; PR-E6.4",ue="wc",ars="SUBTOTAL",fsli="Persediaan barang jadi",bag=14)
    q_("BIAYA_KERING","Biaya per kg produk kering","Cost per dried product kg","Rp/unit","(JUMLAH_m(@BIAYA_BAHAN[p,m]) + @ENERGI[p]) / @OUTPUT_STASIUN[p,s=pengeringan]","p","PR-E4.5")
    q_("BIAYA_GRADE","Biaya per kg per grade","Cost per kg by grade","Rp/unit","@HPP_UNIT[p]","p","PR-E5.4")
    q_("KREDIT_SAMPING_KG","Kredit produk samping per kg produk utama","By-product credit per main product kg","Rp/unit","@KREDIT_IKUTAN[p] / @VOL_PROD[p]","p","PR-E6.1; PR-E3.6",ue="by")
    # unit economics
    ue_std({"harga":("p","PR-E5.1; PR-E5.4","") ,"biaya":("c","PR-E5.4","F5"),"margin":("m","PR-E5.4",""),"bahan":("raw","PR-E1.3","")}, per="kg")
    q_("UPAH_KEMAS_KG","Upah dan kemasan per kg barang jadi","Labour and packaging per finished kg","Rp/unit","(@UPAH_PRODUK[p] + @BIAYA_BAHAN[p,m=kemasan]) / @VOL_PROD[p]","p","PR-E2.2; PR-E5.2",ue="lab",fref="F2")
    q_("ENERGI_KG","Biaya energi per kg barang jadi","Energy cost per finished kg","Rp/unit","@ENERGI[p] / @VOL_PROD[p]","p","PR-E4.1",ue="en",fref="F4")
    q_("REND_KUM","Rendemen kumulatif bahan ke barang jadi","Cumulative material-to-finished yield","%","@VOL_PROD[p] / @INPUT_UNIT[p]","p","PR-E2.1; PR-E3.2; PR-E4.1",ue="yp; ye")
    # peta FSLI
    f_(1,"Persediaan bahan baku dan utang usaha pemasok",P_BAHAN_BS + " - " + P_UTANG,"PR-E1.3",en="Raw material inventory net of supplier payables")
    f_(2,"Beban pokok – upah langsung","JUMLAH_p(@UPAH_PRODUK[p])","PR-E2.2")
    f_(3,"Persediaan BDP",P_WIP,"PR-E2.3; PR-E3.6; PR-E4.5")
    f_(4,"Beban pokok – energi pengering",P_ENERGI,"PR-E4.1")
    f_(5,"Persediaan barang jadi",P_JADI,"PR-E5.4; PR-E6.4")
    f_(6,"Persediaan produk samping dan pendapatan lain",P_IKT_BS + " + " + P_IKT_PL,"PR-E3.6; PR-E6.1",en="By-product inventory and other income")
    f_(7,"Beban pokok – susut persediaan",P_AFKIR,"PR-E6.3")
    f_("PDPT","Pendapatan usaha",P_PDPT,"PR-E5.1")
    f_("OVH","Beban pokok – overhead pabrik",P_OVH,"PR-E5.4")
    lewat("PR-E5.3","","NONKEUANGAN","uji whiteness, viskositas, asam lemak bebas, dan aflatoksin adalah data mutu lot, tidak membentuk uang atau kuantitas BP")

# ======================= PRD-14 semen dan bahan bangunan =======================
def prd14():
    mulai("PRD-14")
    SR="penggilingan bahan baku"; SK="pembakaran klinker"; SF="penggilingan semen"; SB="pengantongan atau curah"; SC="pencetakan bata ringan"; SA="autoklaf"; SM="pencampuran mortar"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E5.3; PR-E6.5","semen kantong; semen curah; bata ringan AAC; mortar instan")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.1; PR-E3.1; PR-E4.1; PR-E5.1; PR-E6.1; PR-E6.3; PR-E6.4","penggilingan bahan baku; pembakaran klinker; penggilingan semen; pengantongan atau curah; pencetakan bata ringan; autoklaf; pencampuran mortar",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.1; PR-E1.2; PR-E4.1; PR-E5.1; PR-E6.1","batu kapur dan tanah liat; klinker beli; gypsum; aditif dan fly ash; pasir dan kapur; semen untuk bata ringan; kantong dan kemasan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E5.3","toko bangunan dan distributor; proyek dan kontraktor; pabrik beton")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E2.2; PR-E3.1; PR-E4.2; PR-E6.3","batubara; listrik; bahan bakar boiler",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E6.2","reject bata ringan dan sisa produk",bag=6)
    # penyiapan bahan dan penerimaan
    a_("TERIMA_AKTUAL","Bahan diterima per bahan aktual","Actual material received","ton","m","PR-E1.2","Timbangan dan draft survey",bag=5)
    x_("BIAYA_QUARRY","Biaya penambangan batu kapur per ton","Limestone quarry cost per ton","Rp/unit","-","@HARGA_LOKAL[m=batu kapur dan tanah liat]","PR-E1.1",ue="rm",src="Biaya alat dan BBM per front",bag=5,cat="Biaya penambangan sendiri dihitung per ton bahan dan masuk persediaan bahan")
    a_("DIGALI_AKTUAL","Ton digali per front aktual","Actual tons quarried by front","ton","-","PR-E1.1","Rencana peledakan dan pengambilan",bag=5)
    c_("CEK_QUARRY","Cek pembelian bahan tambang rencana vs ton digali","Planned quarry purchases vs tons quarried check","ton","@BELI_UNIT[m=batu kapur dan tanah liat] - $DIGALI_AKTUAL","-","","PR-E1.1",bag=5,cat="Hanya bulan AKTUAL")
    x_("HARGA_KLINKER_BELI","Harga klinker beli per ton","Purchased clinker price per ton","Rp/unit","-","@HARGA_LOKAL[m=klinker beli]","PR-E1.2",ue="ck",src="Faktur pemasok",bag=5)
    x_("HARGA_GYPSUM","Harga gypsum per ton","Gypsum price per ton","Rp/unit","-","@HARGA_LOKAL[m=gypsum]","PR-E1.2",ue="add",src="Faktur pemasok",bag=5)
    x_("HARGA_ADITIF","Harga aditif dan fly ash per ton","Additive and fly ash price per ton","Rp/unit","-","@HARGA_LOKAL[m=aditif dan fly ash]","PR-E1.2",ue="add",src="Faktur pemasok",bag=5)
    x_("HARGA_PASIR","Harga pasir dan kapur per ton","Sand and lime price per ton","Rp/unit","-","@HARGA_LOKAL[m=pasir dan kapur]","PR-E1.2",src="Faktur pemasok",bag=5)
    x_("HARGA_SEMEN_BATA","Harga semen untuk bata ringan per ton","Cement price for AAC per ton","Rp/unit","-","@HARGA_LOKAL[m=semen untuk bata ringan]","PR-E1.2; PR-E6.1",src="Transfer harga atau faktur",bag=5)
    x_("HARGA_KANTONG","Harga kantong per lembar","Bag price per sheet","Rp/unit","-","@HARGA_LOKAL[m=kantong dan kemasan]","PR-E5.1",ue="bag",src="Faktur pemasok",bag=5)
    x_("REFAKSI_BAHAN","Potongan mutu bahan beli","Quality deduction on purchased material","%","m","@REFAKSI_PCT","PR-E1.3",src="Hasil uji kimia dan kadar air",bag=5,cat="Komposisi kimia diuji di luar BP; hanya potongan hasilnya masuk BP")
    x_("HARI_STOK_BAHAN","Hari stok bahan di stockpile","Material stockpile days","hari","m","@DIO_BAHAN","PR-E1.6",src="Survei stockpile",bag=5)
    a_("STOK_PILE_AKTUAL","Stok bahan per bahan hasil survei","Surveyed material stock","ton","m","PR-E1.6","Survei stockpile",bag=5)
    c_("CEK_STOK_PILE","Cek stok bahan model vs survei","Material stock model vs survey check","ton","@STOK_UNIT[m] - $STOK_PILE_AKTUAL[m]","m","","PR-E1.6",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","ton","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.2",bag=5,cat="Hanya bulan AKTUAL")
    # resep per ton
    x_("RESEP_RAW","Batu kapur dan tanah liat per ton masuk","Limestone and clay per input ton","ton/ton","p","@RESEP_MASUK[p,m=batu kapur dan tanah liat]","PR-E2.1",ue="rm",bag=5)
    x_("PORSI_GYPSUM","Gypsum per ton semen","Gypsum per cement ton","ton/ton","p","@RESEP_KELUAR[p,m=gypsum]","PR-E4.1",ue="add",src="Resep tipe semen",bag=5)
    x_("PORSI_ADITIF","Aditif per ton semen","Additive per cement ton","ton/ton","p","@RESEP_KELUAR[p,m=aditif dan fly ash]","PR-E4.1",ue="add",src="Resep tipe semen",bag=5)
    x_("PORSI_KLINKER_BELI","Porsi klinker dibeli terhadap kebutuhan klinker","Share of clinker requirement purchased","%","p","","PR-E1.2; PR-E4.1",ue="ck",bag=5)
    q_("FAKTOR_KLINKER","Faktor klinker per ton semen","Clinker factor per cement ton","ton/ton","L1.0.SATU - $PORSI_GYPSUM[p] - $PORSI_ADITIF[p]","p","PR-E4.1",ue="cf",bag=5)
    q_("KLINKER_BELI_TON","Klinker beli per ton semen","Purchased clinker per cement ton","ton/ton","$FAKTOR_KLINKER[p] * $PORSI_KLINKER_BELI[p]","p","PR-E4.1",masuk="@RESEP_KELUAR[p,m=klinker beli]",ue="ck",bag=5)
    x_("SEMEN_M3","Semen per m³ bata ringan","Cement per AAC cubic metre","ton/unit","p","@RESEP_MASUK[p,m=semen untuk bata ringan]","PR-E6.1",src="Resep per batch",bag=5)
    x_("PASIR_M3","Pasir dan kapur per m³ bata ringan atau ton mortar","Sand and lime per AAC m³ or mortar ton","ton/unit","p","@RESEP_MASUK[p,m=pasir dan kapur]","PR-E6.1; PR-E6.4",src="Resep per batch",bag=5)
    # raw mill
    x_("LOSS_RAW","Loss penggilingan bahan baku","Raw milling loss","%","p","","PR-E2.1",src="Lembar raw mill",bag=6)
    q_("REND_RAW","Rendemen raw meal","Raw meal yield","%","L1.0.SATU - $LOSS_RAW[p]","p","PR-E2.1",masuk="@REND_PCT[p,s=penggilingan bahan baku]",ue="rm")
    x_("JAM_RAW","Jam raw mill per ton masuk","Raw mill hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=penggilingan bahan baku]","PR-E2.1",bag=2)
    x_("LISTRIK_RAW","Listrik raw mill per ton masuk","Raw mill electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=penggilingan bahan baku,j=listrik]","PR-E2.2",ue="el",src="Meter kWh raw mill",bag=6)
    # kiln
    x_("REND_KLINKER_FISIK","Ton klinker per ton umpan kiln","Clinker tons per kiln feed ton","%","p","","PR-E3.1; PR-E3.3",ue="ck",src="Neraca umpan dan klinker",bag=6)
    q_("REND_KILN","Rendemen kiln terhadap kebutuhan klinker semen","Kiln yield against cement clinker need","%","$REND_KLINKER_FISIK[p] / ($FAKTOR_KLINKER[p] * (L1.0.SATU - $PORSI_KLINKER_BELI[p]))","p","PR-E3.3",masuk="@REND_PCT[p,s=pembakaran klinker]",ue="ck",cat="Faktor klinker dan klinker beli diserap ke rendemen supaya rantai sama dengan ton semen")
    x_("PANAS_SPESIFIK","Panas spesifik kiln per ton klinker","Kiln specific heat per clinker ton","kkal/unit","p","","PR-E3.3",ue="heat",src="Neraca panas kiln",bag=6)
    x_("NILAI_KALOR","Nilai kalor batubara","Coal calorific value","kkal/unit","-","","PR-E3.2; PR-E3.3",ue="heat",src="Uji nilai kalor",bag=6)
    q_("BATUBARA_KLINKER","Batubara per ton klinker","Coal per clinker ton","ton/ton","$PANAS_SPESIFIK[p] / $NILAI_KALOR","p","PR-E3.3",ue="heat",bag=6)
    q_("BATUBARA_UMPAN","Batubara per ton umpan kiln","Coal per kiln feed ton","ton/unit","$BATUBARA_KLINKER[p] * $REND_KLINKER_FISIK[p]","p","PR-E3.1; PR-E3.3",masuk="@ENERGI_UNIT[p,s=pembakaran klinker,j=batubara]",ue="heat",bag=6)
    x_("HARGA_BATUBARA","Harga batubara per ton","Coal price per ton","Rp/satuan","-","@HARGA_ENERGI[j=batubara]","PR-E3.1",ue="heat",src="Faktur pemasok",bag=6)
    x_("HARGA_LISTRIK","Tarif listrik per kWh","Electricity tariff per kWh","Rp/satuan","-","@HARGA_ENERGI[j=listrik]","PR-E2.2; PR-E4.2",ue="el",src="Tagihan listrik",bag=6)
    x_("HARGA_BBM_BOILER","Harga bahan bakar boiler","Boiler fuel price","Rp/satuan","-","@HARGA_ENERGI[j=bahan bakar boiler]","PR-E6.3",src="Faktur pemasok",bag=6)
    x_("JAM_KILN","Jam kiln per ton umpan","Kiln hours per feed ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=pembakaran klinker]","PR-E3.1",ue="ku",bag=2)
    x_("HENTI_KILN","Waktu henti kiln","Kiln downtime","%","-","@HENTI_PCT[s=pembakaran klinker]","PR-E3.1",ue="ku",src="Log jam operasi dan henti",bag=2)
    q_("KILN_UTIL","Utilisasi kiln","Kiln utilisation","%","@UTILISASI[s=pembakaran klinker]","-","PR-E3.1",ue="ku")
    # finish mill dan kemas
    x_("LOSS_FINISH","Loss penggilingan semen","Cement milling loss","%","p","@REND_PCT[p,s=penggilingan semen]","PR-E4.1",src="Lembar finish mill",bag=6)
    x_("LISTRIK_FINISH","Listrik finish mill per ton masuk","Finish mill electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=penggilingan semen,j=listrik]","PR-E4.2",ue="el",src="Meter kWh finish mill",bag=6)
    x_("JAM_FINISH","Jam finish mill per ton masuk","Finish mill hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=penggilingan semen]","PR-E4.1",bag=2)
    q_("KANTONG_TON","Kantong per ton semen","Bags per cement ton","lembar/unit","L1.0.SATU / $ISI_SAK[p]","p","PR-E5.1",ue="bag",bag=5)
    x_("PECAH_PCT","Kantong pecah","Burst bags","%","p","","PR-E5.1",ue="bag",src="Catatan pengantongan",bag=5)
    q_("KANTONG_RESEP","Kantong per ton termasuk pecah","Bags per ton incl. burst","lembar/unit","$KANTONG_TON[p] * (L1.0.SATU + $PECAH_PCT[p])","p","PR-E5.1",masuk="@RESEP_KELUAR[p,m=kantong dan kemasan]",ue="bag",bag=5)
    x_("REND_PACK","Rendemen pengantongan atau curah","Bagging or bulk yield","%","p","@REND_PCT[p,s=pengantongan atau curah]","PR-E5.1; PR-E5.2",src="Timbang curah dan sak",bag=6)
    a_("CURAH_AKTUAL","Semen curah ditimbang aktual","Actual bulk cement weighed","ton","-","PR-E5.2","Timbangan truk curah")
    c_("CEK_CURAH","Cek produksi curah model vs timbangan truk","Bulk output model vs truck scale check","ton","@VOL_PROD[p=semen curah] - $CURAH_AKTUAL","-","","PR-E5.2",cat="Hanya bulan AKTUAL")
    a_("SAK_AKTUAL","Sak terisi aktual","Actual filled bags","sak","p","PR-E5.1","Catatan pengantongan")
    x_("ISI_SAK","Isi bersih per sak","Net content per bag","ton/sak","p","","PR-E5.1",src="Spesifikasi produk",bag=5)
    c_("CEK_SAK","Cek produksi kantong model vs sak terisi","Model bagged output vs filled bags check","ton","@VOL_PROD[p] - $SAK_AKTUAL[p] * $ISI_SAK[p]","p","","PR-E5.1",cat="Hanya bulan AKTUAL")
    a_("SEMEN_AKTUAL","Semen diproduksi aktual","Actual cement produced","ton","-","PR-E4.1","Catatan produksi")
    a_("PAKAI_FINISH_AKTUAL","Klinker dipakai finish mill aktual","Actual clinker used by finish mill","ton","-","PR-E4.1","Catatan produksi")
    a_("KLINKER_AWAL_AKTUAL","Stok klinker awal aktual","Actual opening clinker stock","ton","-","PR-E3.3","Survei silo")
    a_("KLINKER_PROD_AKTUAL","Produksi klinker aktual","Actual clinker production","ton","-","PR-E3.3","Catatan kiln")
    a_("KLINKER_BELI_AKTUAL","Klinker beli aktual","Actual purchased clinker","ton","-","PR-E1.2","Timbangan dan draft survey")
    a_("KLINKER_AKHIR_AKTUAL","Stok klinker akhir aktual","Actual closing clinker stock","ton","-","PR-E3.3","Survei silo")
    c_("CEK_KLINKER","Cek keseimbangan klinker","Clinker balance check","ton","$KLINKER_AWAL_AKTUAL + $KLINKER_PROD_AKTUAL + $KLINKER_BELI_AKTUAL - $PAKAI_FINISH_AKTUAL - $KLINKER_AKHIR_AKTUAL","-","T1","PR-E3.3; PR-E5.4")
    c_("CEK_FAKTOR_KLINKER","Cek faktor klinker terhadap resep","Clinker factor vs recipe check","ton","$PAKAI_FINISH_AKTUAL - $FAKTOR_KLINKER[p=semen kantong] * $SEMEN_AKTUAL","-","T2","PR-E4.1; PR-E4.6")
    gl_umum(pindah="PR-E4.6; PR-E6.5")
    c_("CEK_BIAYA_TRANSFER","Cek biaya pindah ke barang jadi lawan buku besar","Cost transfer against ledger","Rp",TIE_PINDAH,"-","T3","PR-E4.6; PR-E6.5")
    # bata ringan dan mortar
    x_("REJECT_AAC","Reject bata ringan setelah potong","AAC reject after cutting","%","p","","PR-E6.2",src="Catatan potong",bag=6)
    q_("REND_CETAK","Rendemen pencetakan bata ringan","AAC casting yield","%","L1.0.SATU - $REJECT_AAC[p] - $KOEF_REJECT[p]","p","PR-E6.2",masuk="@REND_PCT[p,s=pencetakan bata ringan]")
    x_("KOEF_REJECT","Porsi reject bata ringan dijual sebagai ikutan","AAC reject sold as by-product","%","p","@KOEF_IKUTAN[p,b=reject bata ringan dan sisa produk,s=pencetakan bata ringan]","PR-E6.2",bag=6)
    x_("HARGA_IKUTAN_L3","Harga jual reject dan sisa produk","Reject and residue selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E6.2",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual reject","Reject handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E6.2",bag=3)
    x_("JAM_CETAK","Jam mesin cetak per unit masuk","Casting machine hours per input unit","jam/unit","p","@JAM_MESIN_UNIT[p,s=pencetakan bata ringan]","PR-E6.1",bag=2)
    x_("BOILER_M3","Bahan bakar boiler autoklaf per unit masuk","Autoclave boiler fuel per input unit","satuan energi/unit","p","@ENERGI_UNIT[p,s=autoklaf,j=bahan bakar boiler]","PR-E6.3",src="Lembar autoklaf",bag=6)
    x_("SIKLUS_UNIT","Siklus autoklaf per unit masuk","Autoclave cycles per input unit","siklus/unit","p","","PR-E6.3",src="Lembar autoklaf",bag=2)
    x_("JAM_SIKLUS","Jam per siklus autoklaf","Hours per autoclave cycle","jam/siklus","-","","PR-E6.3",src="Lembar autoklaf",bag=2)
    q_("JAM_AUTOKLAF","Jam autoklaf per unit masuk","Autoclave hours per input unit","jam/unit","$SIKLUS_UNIT[p] * $JAM_SIKLUS","p","PR-E6.3",masuk="@JAM_MESIN_UNIT[p,s=autoklaf]",bag=2)
    a_("MORTAR_AKTUAL","Sak mortar per jenis aktual","Actual mortar bags by type","sak","p","PR-E6.4","Lembar kemas mortar")
    x_("LOSS_MORTAR","Loss pencampuran mortar","Mortar mixing loss","%","p","@REND_PCT[p,s=pencampuran mortar]","PR-E6.4",bag=6)
    x_("ISI_SAK_MORTAR","Isi bersih sak mortar","Net content per mortar bag","ton/sak","p","","PR-E6.4",src="Spesifikasi produk",bag=5)
    c_("CEK_MORTAR","Cek produksi mortar model vs sak aktual","Mortar output model vs actual bags check","ton","@VOL_PROD[p=mortar instan] - $MORTAR_AKTUAL[p=mortar instan] * $ISI_SAK_MORTAR[p=mortar instan]","-","","PR-E6.4",cat="Hanya bulan AKTUAL")
    # kapasitas, stok
    x_("HENTI_RAW","Waktu henti raw mill","Raw mill downtime","%","-","@HENTI_PCT[s=penggilingan bahan baku]","PR-E2.1",src="Lembar waktu henti",bag=2)
    x_("HENTI_FINISH","Waktu henti finish mill","Finish mill downtime","%","-","@HENTI_PCT[s=penggilingan semen]","PR-E4.1",src="Lembar waktu henti",bag=2)
    x_("JAM_ORANG_TAHAP","Jam orang per unit masuk per tahap","Labour hours per input unit by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E6.1",src="Rekap absensi",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E3.6",ue="da",bag=4)
    x_("HARI_STOK_JADI","Hari stok barang jadi","Finished goods stock days","hari","p","@DIO_JADI","PR-E5.4",src="Opname bulanan",bag=6)
    x_("SUSUT_OPNAME","Susut persediaan jadi dari opname","Stock shrinkage from count","%","p","@PENGHAPUSAN_PCT","PR-E5.4",src="Opname bulanan",fref="F7",bag=6)
    a_("OPNAME_AKTUAL","Stok barang jadi hasil opname","Counted finished goods stock","ton","p","PR-E5.4","Survei silo dan gudang kantong")
    c_("CEK_OPNAME","Cek stok jadi model vs opname","Finished goods model vs count check","ton","@STOK_JADI_UNIT[p] - $OPNAME_AKTUAL[p]","p","","PR-E5.4",cat="Hanya bulan AKTUAL; selisih dicatat sebagai susut")
    # unit economics
    q_("BAURAN_KANTONG","Bauran semen kantong terhadap total semen","Bagged share of total cement","%","@VOL_JUAL_P[p=semen kantong] / (@VOL_JUAL_P[p=semen kantong] + @VOL_JUAL_P[p=semen curah])","-","PR-E5.3",ue="asp")
    ue_std({"harga":("asp","PR-E5.3","") ,"biaya":("c","PR-E4.6; PR-E6.5","F6"),"margin":("m","PR-E4.6","")}, per="ton")
    q_("BIAYA_KLINKER","Biaya per ton klinker","Cost per clinker ton","Rp/unit","(@BIAYA_BAHAN[p,m=batu kapur dan tanah liat] + @ENERGI[p]) / @OUTPUT_STASIUN[p,s=pembakaran klinker]","p","PR-E3.6",ue="ck",fref="F5")
    q_("RAW_PER_KLINKER","Biaya raw meal per ton klinker","Raw meal cost per clinker ton","Rp/unit","@BIAYA_BAHAN[p,m=batu kapur dan tanah liat] / @OUTPUT_STASIUN[p,s=pembakaran klinker]","p","PR-E2.4",ue="rm",fref="F5")
    q_("BIAYA_RAW_MEAL","Biaya per ton raw meal","Cost per raw meal ton","Rp/unit","@BIAYA_BAHAN[p,m=batu kapur dan tanah liat] / @OUTPUT_STASIUN[p,s=penggilingan bahan baku]","p","PR-E2.4",fref="F5")
    q_("ADITIF_TON","Biaya aditif dan gypsum per ton semen","Additive and gypsum cost per cement ton","Rp/unit","(@BIAYA_BAHAN[p,m=gypsum] + @BIAYA_BAHAN[p,m=aditif dan fly ash]) / @VOL_PROD[p]","p","PR-E4.1",ue="add")
    q_("LISTRIK_TON","Biaya listrik raw mill dan finish mill per ton semen","Raw and finish mill electricity cost per cement ton","Rp/unit","(@INPUT_STASIUN[p,s=penggilingan bahan baku] * $LISTRIK_RAW[p] + @INPUT_STASIUN[p,s=penggilingan semen] * $LISTRIK_FINISH[p]) * @HARGA_ENERGI[j=listrik] / @VOL_PROD[p]","p","PR-E2.2; PR-E4.2",ue="el",fref="F4")
    q_("KANTONG_RP","Biaya kantong per ton termasuk pecah","Bag cost per ton incl. burst","Rp/unit","@BIAYA_BAHAN[p,m=kantong dan kemasan] / @VOL_PROD[p]","p","PR-E5.1",ue="bag",fref="F7")
    q_("DA_TON","Penyusutan pabrik per ton produk","Factory depreciation per product ton","Rp/unit","@POOL_PENY / JUMLAH_p(@VOL_PROD[p])","-","PR-E3.6",ue="da")
    q_("ENERGI_M3","Biaya energi per unit bata ringan","Energy cost per AAC unit","Rp/unit","@ENERGI[p=bata ringan AAC] / @VOL_PROD[p=bata ringan AAC]","-","PR-E6.3")
    q_("BIAYA_AAC","Biaya per m³ bata ringan","Cost per AAC cubic metre","Rp/unit","@HPP_UNIT[p=bata ringan AAC]","-","PR-E6.5")
    # peta FSLI
    f_(1,"Persediaan bahan baku (batu kapur, klinker, gypsum, batubara, pasir)",P_BAHAN_BS,"PR-E1.2; PR-E1.6",en="Raw material inventory (limestone, clinker, gypsum, coal, sand)")
    f_(2,"Beban pokok – biaya penambangan bahan","JUMLAH_p(@BIAYA_BAHAN[p,m=batu kapur dan tanah liat])","PR-E1.1")
    f_(3,"Beban pokok – bahan bakar",P_ENERGI,"PR-E3.3")
    f_(4,"Beban pokok – listrik",P_ENERGI,"PR-E2.2; PR-E4.2")
    f_(5,"Persediaan BDP (raw meal, klinker, semen curah)",P_WIP,"PR-E2.4; PR-E3.6; PR-E4.6")
    f_(6,"Persediaan barang jadi (semen, AAC, mortar)",P_JADI,"PR-E5.3; PR-E6.5")
    f_(7,"Beban pokok – kemasan dan susut","JUMLAH_p(@BIAYA_BAHAN[p,m=kantong dan kemasan]) + JUMLAH_p(@AFKIR[p])","PR-E5.1; PR-E5.4")
    f_("PDPT","Pendapatan usaha",P_PDPT,"PR-E5.3")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E6.2")
    lewat("PR-E4.3","","NONKEUANGAN","uji kehalusan dan kuat tekan adalah data mutu semen, tidak membentuk uang atau kuantitas BP")
    lewat("PR-E2.3","","NONKEUANGAN","uji LSF, SM, dan AM raw meal adalah data mutu, tidak membentuk uang atau kuantitas BP")

# ======================= PRD-16 baja dan logam =======================
def prd16():
    mulai("PRD-16")
    SF="pemanasan ulang billet"; SM="rolling mill"; SS="slitting dan shearing"; SB="fabrikasi struktur"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E6.2; PR-E7.4","baja batang dan profil; lembaran slitting; baja struktur fabrikasi")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.1; PR-E3.1; PR-E4.1; PR-E5.1","pemanasan ulang billet; rolling mill; slitting dan shearing; fabrikasi struktur",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.2; PR-E1.6; PR-E5.2","billet; hot rolled coil; plat dan profil baja; kawat las dan cat; kemasan dan pengikat",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E6.6","distributor dan toko besi; proyek dan kontraktor")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E2.2; PR-E3.6","gas furnace; listrik",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E3.2; PR-E6.5","scrap mill dan afal",bag=6)
    # penerimaan
    a_("TERIMA_AKTUAL","Bahan diterima per bahan aktual","Actual material received","ton","m","PR-E1.2","Timbangan jembatan",bag=5)
    a_("SURAT_JALAN_AKTUAL","Bahan menurut surat jalan per bahan","Material per delivery note","ton","m","PR-E1.1; PR-E1.2","Surat jalan pemasok",bag=5)
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","ton","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.2",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_SUSUT_TERIMA","Cek susut terima surat jalan vs timbang","Receiving shrink delivery note vs weighed check","ton","$SURAT_JALAN_AKTUAL[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.2",bag=5,cat="Hanya bulan AKTUAL; selisih dicatat sebagai klaim ke pemasok")
    x_("HARGA_BILLET","Harga billet landed per ton","Billet landed price per ton","Rp/unit","-","@HARGA_LOKAL[m=billet]","PR-E1.6",ue="mat",src="Faktur pemasok dan ongkos angkut",bag=5,cat="Ongkos angkut sudah ada di harga landed")
    x_("HARGA_COIL","Harga hot rolled coil landed per ton","Hot rolled coil landed price per ton","Rp/unit","-","@HARGA_LOKAL[m=hot rolled coil]","PR-E1.6",ue="mat",src="Faktur pemasok dan ongkos angkut",bag=5)
    x_("HARGA_PLAT","Harga plat dan profil baja per ton","Plate and section steel price per ton","Rp/unit","-","@HARGA_LOKAL[m=plat dan profil baja]","PR-E1.6",ue="mat",src="Faktur pemasok",bag=5)
    x_("HARGA_KAWAT","Harga kawat las dan cat per ton","Welding wire and paint price per ton","Rp/unit","-","@HARGA_LOKAL[m=kawat las dan cat]","PR-E5.2",src="Faktur pemasok",bag=5)
    x_("HARGA_KEMASAN","Harga kemasan dan pengikat per ton","Packaging and binding price per ton","Rp/unit","-","@HARGA_LOKAL[m=kemasan dan pengikat]","PR-E6.6",src="Faktur pemasok",bag=5)
    x_("POTONGAN_LOT","Potongan harga lot terima bersyarat","Conditional acceptance price deduction","%","m","@REFAKSI_PCT","PR-E1.3; PR-E1.5",src="Keputusan terima bersyarat",bag=5,cat="Hasil uji komposisi diuji di luar BP; hanya potongan hasilnya masuk BP")
    x_("HARI_STOK_BAHAN","Hari stok bahan","Material stock days","hari","m","@DIO_BAHAN","PR-E1.7",src="Stock opname bulanan",bag=5)
    a_("STOK_AKTUAL","Stok bahan hasil opname","Counted material stock","ton","m","PR-E1.7","Stock opname bulanan",bag=5)
    c_("CEK_STOK","Cek stok bahan model vs opname","Material stock model vs count check","ton","@STOK_UNIT[m] - $STOK_AKTUAL[m]","m","","PR-E1.7",bag=5,cat="Hanya bulan AKTUAL; selisih dicatat ke beban pokok")
    # resep
    x_("RESEP_BILLET","Billet per ton masuk furnace","Billet per furnace input ton","ton/ton","p","@RESEP_MASUK[p,m=billet]","PR-E2.1",ue="mat",bag=5)
    x_("RESEP_COIL","Coil per ton masuk slitting","Coil per slitting input ton","ton/ton","p","@RESEP_MASUK[p,m=hot rolled coil]","PR-E4.1",ue="mat",bag=5)
    x_("RESEP_PLAT","Plat dan profil per ton masuk fabrikasi","Plate and sections per fabrication input ton","ton/ton","p","@RESEP_MASUK[p,m=plat dan profil baja]","PR-E5.1",ue="mat",src="BOM dari gambar kerja",bag=5)
    x_("KAWAT_TON","Kawat las dan cat per ton barang jadi","Welding wire and paint per finished ton","ton/ton","p","@RESEP_KELUAR[p,m=kawat las dan cat]","PR-E5.2",src="Catatan pengeluaran kawat",bag=5)
    x_("KEMASAN_TON","Kemasan dan pengikat per ton barang jadi","Packaging and binding per finished ton","ton/ton","p","@RESEP_KELUAR[p,m=kemasan dan pengikat]","PR-E6.6",bag=5)
    # furnace
    x_("SCALE_LOSS","Scale loss furnace","Furnace scale loss","%","p","","PR-E2.4",ue="yl",src="Timbang masuk dan keluar furnace",bag=6)
    q_("REND_FURNACE","Rendemen furnace","Furnace yield","%","L1.0.SATU - $SCALE_LOSS[p]","p","PR-E2.4",masuk="@REND_PCT[p,s=pemanasan ulang billet]",ue="yl")
    x_("GAS_TON","Gas furnace per ton billet masuk","Furnace gas per billet input ton","satuan energi/unit","p","","PR-E2.2",ue="en",src="Meter gas furnace",bag=6)
    x_("TUNDA_PCT","Tambahan gas karena billet tertahan saat mill berhenti","Extra gas from billets held during mill stops","%","p","","PR-E2.3",src="Log menit tunda",bag=6)
    q_("GAS_EFEKTIF","Gas furnace termasuk pemanasan terbuang","Furnace gas incl. wasted heating","satuan energi/unit","$GAS_TON[p] * (L1.0.SATU + $TUNDA_PCT[p])","p","PR-E2.2; PR-E2.3",masuk="@ENERGI_UNIT[p,s=pemanasan ulang billet,j=gas furnace]",ue="en",bag=6)
    x_("HARGA_GAS","Harga gas furnace","Furnace gas price","Rp/satuan","-","@HARGA_ENERGI[j=gas furnace]","PR-E2.2",ue="en",src="Tagihan gas",bag=6)
    x_("HARGA_LISTRIK","Tarif listrik per kWh","Electricity tariff per kWh","Rp/satuan","-","@HARGA_ENERGI[j=listrik]","PR-E3.6",ue="en",src="Tagihan listrik",bag=6)
    x_("JAM_FURNACE","Jam furnace per ton masuk","Furnace hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=pemanasan ulang billet]","PR-E2.1",bag=2)
    # mill
    x_("REND_MILL","Rendemen mill terhadap billet masuk","Mill yield on billet input","%","p","@REND_PCT[p,s=rolling mill]","PR-E3.2",ue="yl",src="Timbangan hasil mill",bag=6)
    x_("KOEF_SCRAP_MILL","Porsi miss roll dan crop dijual sebagai scrap","Miss roll and crop share sold as scrap","%","p","@KOEF_IKUTAN[p,b=scrap mill dan afal,s=rolling mill]","PR-E3.2",src="Timbangan miss roll dan crop",bag=6)
    x_("LISTRIK_MILL","Listrik mill per ton masuk","Mill electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=rolling mill,j=listrik]","PR-E3.6",ue="en",src="Meter kWh mill",bag=6)
    x_("JAM_MILL","Jam mill per ton masuk","Mill hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=rolling mill]","PR-E3.1",ue="util",bag=2)
    a_("JAM_JALAN_AKTUAL","Jam jalan aktual per tahap","Actual running hours by stage","jam","s","PR-E3.1","Log jam jalan dan henti",bag=2)
    c_("CEK_JAM","Cek jam mesin model vs jam jalan","Machine hours model vs running hours check","jam","@JAM_MESIN[s] - $JAM_JALAN_AKTUAL[s]","s","","PR-E3.1",bag=2,cat="Hanya bulan AKTUAL")
    x_("HENTI_FURNACE","Waktu henti furnace","Furnace downtime","%","-","@HENTI_PCT[s=pemanasan ulang billet]","PR-E3.1",src="Log jam jalan dan henti",bag=2)
    x_("HENTI_MILL","Waktu henti mill termasuk ganti ukuran","Mill downtime incl. size changes","%","-","@HENTI_PCT[s=rolling mill]","PR-E3.1",ue="util",src="Log jam jalan dan henti",bag=2)
    x_("HENTI_SLIT","Waktu henti slitting","Slitting downtime","%","-","@HENTI_PCT[s=slitting dan shearing]","PR-E4.1",src="Log jam jalan dan henti",bag=2)
    x_("HENTI_FAB","Waktu henti fabrikasi","Fabrication downtime","%","-","@HENTI_PCT[s=fabrikasi struktur]","PR-E5.1",src="Log jam jalan dan henti",bag=2)
    x_("PORSI_PENDEK","Porsi potongan pendek dari output mill","Short piece share of mill output","%","p","","PR-E3.3",ue="pend",src="Timbangan potongan pendek",bag=3)
    x_("DISKON_PENDEK","Potongan harga potongan pendek","Short piece price discount","%","p","","PR-E3.3",ue="pend",src="Daftar harga",bag=3)
    # slitting
    x_("REND_SLIT","Rendemen coil menjadi lembaran","Coil to sheet yield","%","p","@REND_PCT[p,s=slitting dan shearing]","PR-E4.2",src="Timbangan coil dan hasil",bag=6)
    x_("KOEF_SCRAP_SLIT","Porsi sisa lebar dan ujung dijual sebagai scrap","Width remainder and ends share sold as scrap","%","p","@KOEF_IKUTAN[p,b=scrap mill dan afal,s=slitting dan shearing]","PR-E4.1; PR-E4.2",src="Rencana potong dan timbangan sisa",bag=6)
    x_("LISTRIK_SLIT","Listrik slitting per ton masuk","Slitting electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=slitting dan shearing,j=listrik]","PR-E4.3",ue="en",src="Meter kWh slitting",bag=6)
    x_("JAM_SLIT","Jam slitting per ton masuk","Slitting hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=slitting dan shearing]","PR-E4.3",bag=2)
    q_("SPREAD_COIL","Spread lembaran terhadap coil per rendemen","Sheet spread over coil cost per yield","Rp/unit","@HARGA_NETO[p=lembaran slitting] - @HARGA_BAHAN[m=hot rolled coil] / @REND_PCT[p=lembaran slitting,s=slitting dan shearing]","-","PR-E4.3")
    # fabrikasi
    x_("REND_FAB","Rendemen fabrikasi","Fabrication yield","%","p","@REND_PCT[p,s=fabrikasi struktur]","PR-E5.1",src="Ton dikeluarkan dan ton terpasang",bag=6)
    x_("KOEF_SCRAP_FAB","Porsi sisa potong fabrikasi dijual sebagai scrap","Fabrication cut-off share sold as scrap","%","p","@KOEF_IKUTAN[p,b=scrap mill dan afal,s=fabrikasi struktur]","PR-E5.2",src="Catatan sisa potong",bag=6)
    x_("JAM_LAS","Jam las per ton masuk","Welding hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=fabrikasi struktur]","PR-E5.2",bag=2)
    x_("LISTRIK_FAB","Listrik fabrikasi per ton masuk","Fabrication electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=fabrikasi struktur,j=listrik]","PR-E5.2",ue="en",bag=6)
    x_("ULANG_FAB","Porsi pekerjaan ulang dan reject didaur ulang","Rework and recycled reject share","%","p","@REWORK_PCT","PR-E5.4; PR-E6.4",src="Catatan sebab pekerjaan ulang",bag=5,cat="Sebab salah potong dan revisi gambar; ditagihkan ke pelanggan atau ditanggung")
    q_("MARGIN_PESANAN","Margin per ton pesanan fabrikasi","Margin per fabrication order ton","Rp/unit","@HARGA_NETO[p=baja struktur fabrikasi] - (JUMLAH_m(@BIAYA_BAHAN[p=baja struktur fabrikasi,m]) + @UPAH_PRODUK[p=baja struktur fabrikasi]) / @VOL_PROD[p=baja struktur fabrikasi]","-","PR-E5.5")
    x_("NILAI_KONTRAK","Nilai kontrak proyek fabrikasi","Fabrication project contract value","Rp","-","@NILAI_KONTRAK[c=proyek dan kontraktor]","PR-E5.5",src="Kontrak proyek",ars="MEMO",bag=5)
    x_("PCT_SELESAI","Kemajuan kontrak proyek bulan berjalan","Contract progress in the month","%","-","@PCT_SELESAI[c=proyek dan kontraktor]","PR-E5.5",src="Laporan kemajuan proyek",bag=5)
    ak_("TERMIN_AKT","Termin ditagih bulan berjalan menurut faktur termin","Progress billings of the month per billing invoices","ARUS","PENJUALAN","PR-E5.5","Faktur termin",bag=5,cat="Hanya bulan AKTUAL; pembanding penjualan kanal proyek di engine, yang kini menjadi dasar tagihan (TERMIN_BULAN diturunkan dari PDPT_NETO)")
    c_("CEK_TERMIN","Cek penjualan kanal proyek di engine lawan faktur termin","Project channel sales in engine against billing invoices","Rp","JUMLAH_p(@PDPT_NETO[p,c=proyek dan kontraktor]) - $TERMIN_AKT","-","","PR-E5.5",bag=5,cat="Hanya bulan AKTUAL")
    q_("ASET_KONTRAK","Aset kontrak proyek fabrikasi","Fabrication contract asset","Rp","JUMLAH_c(@SALDO_ASET_KONTRAK[c])","-","PR-E5.5",ars="SUBTOTAL",fsli="Aset kontrak",bag=14,cat="Saldo berakun di engine; lawannya pendapatan menurut progres di atas penagihan (PDPT_PROGRES); biaya pesanan tetap mengikuti pengiriman, belum menurut progres")
    ak_("ASET_KONTRAK_AKT","Aset kontrak menurut buku besar","Contract asset per ledger","SALDO","K3_ASET_KONTRAK","PR-E5.5","Buku besar dan laporan kemajuan proyek",bag=14,cat="Hanya bulan AKTUAL")
    c_("CEK_ASET_KONTRAK","Cek aset kontrak model vs buku besar","Contract asset model vs ledger check","Rp","$ASET_KONTRAK - $ASET_KONTRAK_AKT","-","","PR-E5.5",bag=14,cat="Hanya bulan AKTUAL")
    q_("LIAB_KONTRAK","Liabilitas kontrak proyek fabrikasi","Fabrication contract liability","Rp","JUMLAH_c(@SALDO_LIAB_KONTRAK[c])","-","PR-E5.5",ars="SUBTOTAL",fsli="Liabilitas kontrak",bag=14,cat="Penagihan di atas progres; saldo berakun di engine dan masuk liabilitas modal kerja lewat IF_LIAB_OPS_LAIN; saldo aset dan liabilitas kontrak tidak muncul bersamaan pada kanal yang sama")
    ak_("LIAB_KONTRAK_AKT","Liabilitas kontrak menurut buku besar","Contract liability per ledger","SALDO","K3_LIAB_KONTRAK","PR-E5.5","Buku besar dan laporan kemajuan proyek",bag=14,cat="Hanya bulan AKTUAL")
    c_("CEK_LIAB_KONTRAK","Cek liabilitas kontrak model vs buku besar","Contract liability model vs ledger check","Rp","$LIAB_KONTRAK - $LIAB_KONTRAK_AKT","-","","PR-E5.5",bag=14,cat="Hanya bulan AKTUAL")
    # harga dan bauran mutu
    x_("HARGA_ACUAN","Harga acuan billet atau coil per ton","Billet or coil reference price per ton","Rp/unit","p","","R2C R-B",ue="idx",src="Harga acuan pasar",bag=3)
    x_("PREMI_HARGA","Premi atas harga acuan per kanal","Premium over reference price by channel","Rp/unit","p,c","","R2C R-B",ue="idx",src="Daftar harga",bag=3)
    x_("PORSI_GRADE_A","Porsi output grade utama","Main grade share of output","%","p","","PR-E6.2",ue="asp",src="Hasil uji batch",bag=3)
    x_("DISKON_GRADE_B","Potongan harga grade kedua","Second grade price discount","%","p","","PR-E6.2",ue="asp",src="Daftar harga",bag=3)
    q_("HARGA_DAFTAR","Harga jual daftar menurut acuan, premi, dan bauran","List price from reference, premium, and mix","Rp/unit","($HARGA_ACUAN[p] + $PREMI_HARGA[p,c]) * (L1.0.SATU - $PORSI_PENDEK[p] * $DISKON_PENDEK[p] - (L1.0.SATU - $PORSI_GRADE_A[p]) * $DISKON_GRADE_B[p])","p,c","R2C R-B; PR-E3.3",masuk="@HARGA",ue="asp",bag=3)
    q_("VOL_JUAL_TOT","Volume jual total","Total sales volume","ton","JUMLAH_p(@VOL_JUAL_P[p])","-","R2C R-C",ue="vol",bag=3)
    q_("KAP_TERPAKAI","Jam mill terpakai","Mill hours used","jam","@JAM_MESIN[s=rolling mill]","-","PR-E3.1",ue="cap",bag=2)
    # afal dan stok jadi
    x_("HARGA_IKUTAN_L3","Harga jual scrap dan afal","Scrap and offcut selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E6.5",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual scrap","Scrap handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E6.5",bag=3)
    q_("KREDIT_AFAL_TON","Kredit scrap per ton barang jadi","Scrap credit per finished ton","Rp/unit","@KREDIT_IKUTAN[p] / @VOL_PROD[p]","p","PR-E6.5")
    x_("HARI_STOK_JADI","Hari stok barang jadi","Finished goods stock days","hari","p","@DIO_JADI","PR-E6.6",src="Opname bulanan",bag=6)
    x_("SUSUT_OPNAME","Susut persediaan jadi dari opname","Stock shrinkage from count","%","p","@PENGHAPUSAN_PCT","PR-E6.6",src="Opname bulanan",bag=6)
    a_("OPNAME_AKTUAL","Stok barang jadi hasil opname","Counted finished goods stock","ton","p","PR-E6.6","Opname bulanan")
    c_("CEK_OPNAME","Cek stok jadi model vs opname","Finished goods model vs count check","ton","@STOK_JADI_UNIT[p] - $OPNAME_AKTUAL[p]","p","","PR-E6.6",cat="Hanya bulan AKTUAL")
    # biaya
    x_("JAM_ORANG_TAHAP","Jam orang per ton masuk per tahap","Labour hours per input ton by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E7.1",ue="conv",src="Rekap absensi",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E7.3",ue="util",bag=4)
    q_("VARIANS_TOTAL","Selisih biaya produksi total","Total production cost variance","Rp","JUMLAH_p(@VARIANS_P[p])","-","PR-E7.6",ars="SUBTOTAL",fsli="Selisih biaya produksi")
    # aktual massa dan tie
    a_("BILLET_MASUK_AKT","Billet masuk furnace aktual","Actual billet into furnace","ton","-","PR-E2.2","Timbangan billet masuk")
    a_("SCALE_AKT","Scale loss tercatat aktual","Actual recorded scale loss","ton","-","PR-E2.4","Timbang masuk dan keluar furnace")
    a_("PRODUK_MILL_AKT","Produk mill aktual","Actual mill product","ton","-","PR-E3.2","Timbangan hasil mill")
    a_("SCRAP_MILL_AKT","Scrap mill aktual","Actual mill scrap","ton","-","PR-E3.2","Timbangan miss roll dan crop")
    a_("MASUK_AKT","Input tahap aktual","Actual stage input","ton","p","PR-E6.2","Timbangan per tahap")
    a_("BAIK_AKT","Output baik aktual","Actual good output","ton","p","PR-E6.2","Hasil uji batch")
    a_("REJECT_AKT","Reject aktual","Actual reject","ton","p","PR-E6.2","Hasil uji batch")
    a_("SUSUT_AKT","Susut tercatat aktual","Actual recorded loss","ton","p","PR-E6.2","Timbangan per tahap")
    gl_umum(pindah="PR-E7.4; PR-E6.6", hpp="PR-E7.7", ovh="PR-E7.3", jual="R2C R-C")
    c_("CEK_PINDAH","Cek biaya pindah ke barang jadi lawan buku besar","Cost transfer against ledger","Rp",TIE_PINDAH,"-","T1","PR-E7.4; PR-E6.6")
    c_("CEK_MASSA_TAHAP","Cek keseimbangan ton per tahap","Stage tonnage balance check","ton","$MASUK_AKT[p] - $BAIK_AKT[p] - $REJECT_AKT[p] - $SUSUT_AKT[p]","p","T2","PR-E6.2")
    c_("CEK_PDPT","Cek ton terjual menurut faktur kali harga lawan pendapatan model","Invoiced tonnes times price against modelled revenue","Rp",TIE_PDPT,"p","T3","R2C R-C")
    c_("CEK_OVH","Cek overhead terbebankan dan menganggur lawan overhead buku besar","Absorbed plus idle overhead against ledger","Rp",TIE_OVH,"-","T4","PR-E7.3")
    c_("CEK_SCRAP_SCALE","Cek scrap dan scale sama dengan selisih billet dan produk","Scrap and scale vs billet minus product check","ton","$BILLET_MASUK_AKT - $SCALE_AKT - $PRODUK_MILL_AKT - $SCRAP_MILL_AKT","-","T5","PR-E2.4; PR-E3.2")
    c_("CEK_PERS_JADI","Cek beban pokok menurut mutasi persediaan lawan buku besar","COGS from inventory movement against ledger","Rp",TIE_PERS,"-","","PR-E7.7")
    # unit economics
    ue_std({"harga":("asp","R2C R-B",""),"biaya":("cogs","PR-E7.4",""),"margin":("gm","PR-E7.4",""),"bahan":("mat","PR-E1.6; PR-E7.4",""),"rend":("yl","PR-E2.4; PR-E3.2",""),"energi":("en","PR-E7.2",""),"upah":("conv","PR-E7.1",""),"ovh":("conv","PR-E7.3",""),"util":("util","PR-E3.1","")}, per="ton")
    # peta FSLI
    f_(1,"Pendapatan usaha",P_PDPT,"R2C R-C")
    f_(2,"Beban pokok penjualan – bahan baku",P_BHN,"PR-E1.6")
    f_(3,"Beban pokok penjualan – upah langsung",P_UPAH,"PR-E7.1")
    f_(4,"Beban pokok penjualan – overhead pabrik (energi, perawatan, penyusutan)",P_OVH,"PR-E7.2")
    f_(5,"Beban pokok – biaya kapasitas menganggur","@IDLE","PR-E7.3")
    f_(6,"Persediaan bahan baku, BDP, dan barang jadi",P_BAHAN_BS + " + " + P_WIP + " + " + P_JADI,"PR-E1.7; PR-E7.4")
    f_(7,"Pendapatan lain-lain – penjualan afal",P_IKT_PL,"PR-E6.5")
    f_(8,"Aset kontrak (fabrikasi berbasis proyek)","$ASET_KONTRAK","PR-E5.5")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E6.5")
    lewat("PR-E6.1","","NONKEUANGAN","hasil uji mutu per batch adalah data mutu, tidak membentuk uang atau kuantitas BP")
    lewat("PR-E5.5","","TERPETAKAN","aset kontrak, liabilitas kontrak, dan pendapatan menurut progres terpetakan; tagihan = penjualan kanal proyek di engine; BELUM: biaya kontrak menurut progres (biaya mengikuti pengiriman); kandidat naik lapis: dasar komisi penjualan kanal proyek di lapis umum memakai tagihan, bukan pendapatan progres")

# ======================= PRD-19 kertas dan pulp =======================
def prd19():
    mulai("PRD-19")
    SP="pulping dan pembersihan stock"; SM="mesin kertas"; SR="rewinding dan potong"; SC="converting karton gelombang"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E5.3; PR-E7.2; PR-E8.4","kertas kemasan; karton gelombang")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E2.1; PR-E3.1; PR-E5.1; PR-E6.1","pulping dan pembersihan stock; mesin kertas; rewinding dan potong; converting karton gelombang",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E1.2; PR-E1.6; PR-E4.1; PR-E6.1","kertas bekas OCC; pulp beli; pati dan bahan kimia; bahan bakar boiler; kertas roll untuk converting; lem tinta dan kemasan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E7.6","pabrik karton dan konverter; pabrik pengguna kemasan")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E3.4; PR-E8.2","listrik",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E5.2; PR-E7.5","afal kertas dan trim",bag=6)
    # penerimaan
    a_("TERIMA_AKTUAL","Bahan diterima per bahan aktual","Actual material received","ton","m","PR-E1.2","Timbangan jembatan",bag=5)
    a_("SURAT_JALAN_AKTUAL","Bahan menurut surat jalan per bahan","Material per delivery note","ton","m","PR-E1.1; PR-E1.2","Surat jalan pemasok",bag=5)
    c_("CEK_TERIMA","Cek pembelian rencana vs bahan diterima","Planned purchases vs received check","ton","@BELI_UNIT[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.2",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_SUSUT_TERIMA","Cek susut terima surat jalan vs timbang","Receiving shrink delivery note vs weighed check","ton","$SURAT_JALAN_AKTUAL[m] - $TERIMA_AKTUAL[m]","m","","PR-E1.2",bag=5,cat="Hanya bulan AKTUAL; selisih dicatat sebagai klaim ke pemasok")
    x_("HARGA_OCC","Harga kertas bekas OCC landed per ton","OCC landed price per ton","Rp/unit","-","@HARGA_LOKAL[m=kertas bekas OCC]","PR-E1.6",ue="fib",src="Faktur pemasok dan ongkos angkut",bag=5,cat="Ongkos angkut sudah ada di harga landed")
    x_("HARGA_PULP","Harga pulp beli per ton","Purchased pulp price per ton","Rp/unit","-","@HARGA_LOKAL[m=pulp beli]","PR-E1.6",ue="fib",src="Faktur pemasok",bag=5)
    x_("HARGA_KIMIA","Harga pati dan bahan kimia per ton","Starch and chemicals price per ton","Rp/unit","-","@HARGA_LOKAL[m=pati dan bahan kimia]","PR-E1.6",ue="chem",src="Faktur pemasok",bag=5)
    x_("HARGA_BBM","Harga bahan bakar boiler per ton","Boiler fuel price per ton","Rp/unit","-","@HARGA_LOKAL[m=bahan bakar boiler]","PR-E4.1",ue="en",src="Faktur pemasok",bag=5)
    x_("HARGA_ROLL","Harga kertas roll untuk converting per ton","Paper roll price for converting per ton","Rp/unit","-","@HARGA_LOKAL[m=kertas roll untuk converting]","PR-E5.3",src="Harga transfer atau faktur",bag=5,cat="Kertas roll dari mesin sendiri dihargai pada harga transfer; kandidat naik lapis")
    x_("HARGA_LEM","Harga lem tinta dan kemasan per ton","Glue, ink, and packaging price per ton","Rp/unit","-","@HARGA_LOKAL[m=lem tinta dan kemasan]","PR-E6.2",src="Faktur pemasok",bag=5)
    x_("POTONGAN_LOT","Potongan harga lot kadar sampah tinggi","Price deduction for high contamination lots","%","m","@REFAKSI_PCT","PR-E1.3; PR-E1.5; PR-E2.5",ue="rej",src="Hasil uji sampel dan keputusan terima bersyarat",bag=5,cat="Hasil uji kadar air dan sampah diuji di luar BP; hanya potongan hasilnya masuk BP")
    x_("HARI_STOK_BAHAN","Hari stok bahan","Material stock days","hari","m","@DIO_BAHAN","PR-E1.7",src="Stock opname bulanan",bag=5)
    a_("STOK_AKTUAL","Stok bahan hasil opname","Counted material stock","ton","m","PR-E1.7","Stock opname bulanan",bag=5)
    c_("CEK_STOK","Cek stok bahan model vs opname","Material stock model vs count check","ton","@STOK_UNIT[m] - $STOK_AKTUAL[m]","m","","PR-E1.7",bag=5,cat="Hanya bulan AKTUAL; selisih dicatat ke beban pokok")
    # pulping
    x_("RESEP_OCC","OCC basah per ton masuk pulping","Wet OCC per pulping input ton","ton/ton","p","@RESEP_MASUK[p,m=kertas bekas OCC]","PR-E2.1",ue="fib",src="Resep campuran per grade",bag=5)
    x_("PULP_TON","Pulp beli per ton barang jadi","Purchased pulp per finished ton","ton/ton","p","@RESEP_KELUAR[p,m=pulp beli]","PR-E2.1",ue="fib",src="Resep campuran per grade",bag=5)
    x_("KIMIA_TON","Pati dan bahan kimia per ton barang jadi","Starch and chemicals per finished ton","ton/ton","p","@RESEP_KELUAR[p,m=pati dan bahan kimia]","PR-E3.1",ue="chem",src="Resep kimia mesin kertas",bag=5)
    x_("KADAR_AIR","Kadar air OCC masuk","Incoming OCC moisture","%","p","","PR-E2.2",ue="fib",src="Uji sampel bal",bag=6)
    x_("SAMPAH_PCT","Kadar sampah OCC (plastik, pasir, logam, sludge)","OCC contaminant content","%","p","","PR-E2.3",ue="rej",src="Timbangan reject dan sludge",bag=6)
    q_("REND_STOCK","Rendemen stock terhadap OCC basah","Stock yield on wet OCC","%","(L1.0.SATU - $KADAR_AIR[p]) * (L1.0.SATU - $SAMPAH_PCT[p])","p","PR-E2.2; PR-E2.3; PR-E2.6",masuk="@REND_PCT[p,s=pulping dan pembersihan stock]",ue="fib")
    a_("OCC_BASAH_AKT","OCC basah masuk aktual","Actual wet OCC in","ton","-","PR-E2.2","Timbangan bal")
    a_("OCC_KERING_AKT","OCC kering aktual","Actual dry OCC","ton","-","PR-E2.2","Uji kadar air sampel")
    a_("REJECT_PULPER_AKT","Reject pulper aktual","Actual pulper reject","ton","-","PR-E2.3","Timbangan reject")
    a_("SLUDGE_AKT","Sludge aktual","Actual sludge","ton","-","PR-E2.3","Timbangan sludge")
    a_("SERAT_BERSIH_AKT","Serat bersih aktual","Actual clean fibre","ton","-","PR-E2.6","Timbangan serat")
    c_("CEK_STOCK","Cek keseimbangan serat pulping","Pulping fibre balance check","ton","$OCC_KERING_AKT - $REJECT_PULPER_AKT - $SLUDGE_AKT - $SERAT_BERSIH_AKT","-","","PR-E2.3; PR-E2.6")
    c_("CEK_KERING","Cek OCC kering vs basah dan kadar air","Dry OCC vs wet and moisture check","ton","$OCC_BASAH_AKT * (L1.0.SATU - $KADAR_AIR[p=kertas kemasan]) - $OCC_KERING_AKT","-","","PR-E2.2")
    x_("LISTRIK_PULP","Listrik pulping per ton masuk","Pulping electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=pulping dan pembersihan stock,j=listrik]","PR-E8.2",ue="en",src="Meter kWh pulping",bag=6)
    x_("JAM_PULP","Jam pulping per ton masuk","Pulping hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=pulping dan pembersihan stock]","PR-E2.1",bag=2)
    # mesin kertas
    x_("KECEPATAN","Kecepatan mesin kertas","Paper machine speed","m/menit","p","","PR-E3.1",ue="cap",src="Log mesin kertas",bag=2)
    x_("LEBAR","Lebar jumbo roll","Jumbo roll width","m","p","","PR-E3.1",ue="cap",src="Log mesin kertas",bag=2)
    x_("GSM","Gramatur kertas","Paper basis weight","gsm","p","","PR-E3.1",ue="gr",src="Log mesin kertas",bag=3)
    x_("FAKTOR_KAP","Faktor konversi kecepatan, lebar, gramatur ke ton per jam","Speed, width, weight to tonnes per hour factor","x","p","","PR-E3.1",ue="cap",src="Spesifikasi mesin",bag=2)
    q_("TON_JAM","Kapasitas mesin kertas per jam","Paper machine capacity per hour","ton/jam","$KECEPATAN[p] * $LEBAR[p] * $GSM[p] * $FAKTOR_KAP[p]","p","PR-E3.1",ue="cap",bag=2)
    q_("JAM_MESIN_KERTAS","Jam mesin kertas per ton masuk","Paper machine hours per input ton","jam/unit","L1.0.SATU / $TON_JAM[p]","p","PR-E3.1; PR-E3.4",masuk="@JAM_MESIN_UNIT[p,s=mesin kertas]",ue="cap",bag=2,cat="Kapasitas jam dianggap sama untuk ton serat masuk dan ton roll")
    x_("REND_MESIN","Rendemen mesin terhadap serat masuk","Machine yield on fibre input","%","p","@REND_PCT[p,s=mesin kertas]","PR-E3.3",ue="fib",src="Timbangan jumbo roll",bag=6)
    x_("BROKE_PCT","Porsi broke dan reject dikembalikan ke pulper","Broke and reject share returned to pulper","%","p","@REWORK_PCT","PR-E3.2; PR-E7.4",ue="brk",src="Catatan break dan reject",bag=5)
    x_("LISTRIK_MESIN","Listrik mesin kertas per ton masuk","Paper machine electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=mesin kertas,j=listrik]","PR-E3.4",ue="en",src="Meter kWh mesin kertas",bag=6)
    x_("HARGA_LISTRIK","Tarif listrik per kWh","Electricity tariff per kWh","Rp/satuan","-","@HARGA_ENERGI[j=listrik]","PR-E3.4",ue="en",src="Tagihan listrik",bag=6)
    x_("HENTI_PULP","Waktu henti pulping","Pulping downtime","%","-","@HENTI_PCT[s=pulping dan pembersihan stock]","PR-E2.1",src="Log waktu henti",bag=2)
    x_("HENTI_MESIN","Waktu henti mesin kertas dari break","Paper machine downtime from breaks","%","-","@HENTI_PCT[s=mesin kertas]","PR-E3.2",ue="brk",src="Log break dan menit hilang",bag=2)
    x_("HENTI_REWIND","Waktu henti rewinding","Rewinding downtime","%","-","@HENTI_PCT[s=rewinding dan potong]","PR-E5.1",src="Log waktu henti",bag=2)
    x_("HENTI_CONV","Waktu henti converting","Converting downtime","%","-","@HENTI_PCT[s=converting karton gelombang]","PR-E6.2",src="Log waktu henti",bag=2)
    a_("JAM_JALAN_AKTUAL","Jam jalan aktual per tahap","Actual running hours by stage","jam","s","PR-E3.1; PR-E3.2","Log jam jalan dan henti",bag=2)
    c_("CEK_JAM","Cek jam mesin model vs jam jalan","Machine hours model vs running hours check","jam","@JAM_MESIN[s] - $JAM_JALAN_AKTUAL[s]","s","","PR-E3.1",bag=2,cat="Hanya bulan AKTUAL")
    a_("JUMBO_AKT","Ton jumbo roll aktual","Actual jumbo roll tonnes","ton","p","PR-E3.3","Timbangan jumbo roll")
    c_("CEK_JUMBO","Cek ton jumbo roll model vs timbangan","Jumbo roll model vs weighed check","ton","@OUTPUT_STASIUN[p,s=mesin kertas] - $JUMBO_AKT[p]","p","","PR-E3.3",cat="Hanya bulan AKTUAL")
    # uap dan boiler
    x_("UAP_TON","Uap mesin kertas per ton kertas","Steam per paper ton","ton/ton","p","","PR-E3.4",ue="en",src="Meter uap",bag=6)
    x_("RASIO_UAP","Rasio uap per ton bahan bakar","Steam per fuel ton ratio","ton/ton","-","","PR-E4.1",ue="en",src="Meter uap dan timbang bahan bakar",bag=6)
    x_("SUSUT_UAP","Susut distribusi uap","Steam distribution loss","%","-","","PR-E4.4",ue="en",src="Meter uap boiler dan mesin",bag=6)
    q_("BBM_TON","Bahan bakar boiler per ton kertas","Boiler fuel per paper ton","ton/ton","$UAP_TON[p] / ($RASIO_UAP * (L1.0.SATU - $SUSUT_UAP))","p","PR-E3.4; PR-E4.1; PR-E4.4",masuk="@RESEP_KELUAR[p,m=bahan bakar boiler]",ue="en",bag=6)
    q_("HARGA_UAP","Biaya bahan bakar per ton uap","Fuel cost per steam ton","Rp/unit","@HARGA_BAHAN[m=bahan bakar boiler] / ($RASIO_UAP * (L1.0.SATU - $SUSUT_UAP))","-","PR-E4.4",ue="en",bag=6)
    q_("ENERGI_TON","Energi per ton kertas dari uap dan listrik","Energy per paper ton from steam and electricity","Rp/unit","$UAP_TON[p] * $HARGA_UAP + @ENERGI[p] / @VOL_PROD[p]","p","PR-E3.4; PR-E4.4",ue="en",bag=6)
    a_("BBM_AKT","Bahan bakar masuk boiler aktual","Actual boiler fuel in","ton","-","PR-E4.1","Timbangan bahan bakar")
    a_("UAP_BOILER_AKT","Uap dihasilkan boiler aktual","Actual boiler steam produced","ton","-","PR-E4.1","Meter uap boiler")
    a_("UAP_MESIN_AKT","Uap dibebankan ke mesin aktual","Actual steam charged to machine","ton","-","PR-E3.4","Meter uap mesin")
    a_("UAP_SUSUT_AKT","Susut distribusi uap aktual","Actual steam distribution loss","ton","-","PR-E4.4","Meter uap")
    c_("CEK_UAP","Cek uap dibebankan sama dengan uap dihasilkan dikurangi susut","Steam charged vs produced minus loss check","ton","$UAP_BOILER_AKT - $UAP_MESIN_AKT - $UAP_SUSUT_AKT","-","T5","PR-E3.4; PR-E4.1")
    c_("CEK_RASIO_UAP","Cek rasio uap terhadap bahan bakar aktual","Steam ratio vs actual fuel check","ton","$BBM_AKT * $RASIO_UAP - $UAP_BOILER_AKT","-","","PR-E4.1")
    # rewinding
    x_("REND_REWIND","Rendemen rewinding terhadap jumbo","Rewinding yield on jumbo roll","%","p","@REND_PCT[p,s=rewinding dan potong]","PR-E5.2",ue="fib",src="Timbangan roll hasil",bag=6)
    x_("TRIM_REWIND","Porsi trim rewinding dijual sebagai afal","Rewinding trim share sold as offcut","%","p","@KOEF_IKUTAN[p,b=afal kertas dan trim,s=rewinding dan potong]","PR-E5.1; PR-E5.2",src="Timbangan trim dan deckle plan",bag=6)
    x_("LISTRIK_REWIND","Listrik rewinding per ton masuk","Rewinding electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=rewinding dan potong,j=listrik]","PR-E8.2",ue="en",bag=6)
    x_("JAM_REWIND","Jam rewinding per ton masuk","Rewinding hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=rewinding dan potong]","PR-E5.1",bag=2)
    # converting
    x_("M2_PCS","Luas per pcs karton","Area per carton piece","luas/pcs","p","","PR-E6.1",src="Desain karton",bag=5)
    x_("GSM_LAPIS","Gramatur seluruh lapis","Total ply basis weight","gsm","p","","PR-E6.1",src="Desain karton",bag=5)
    x_("TAKE_UP","Faktor take-up flute","Flute take-up factor","x","p","","PR-E6.1",src="Spesifikasi corrugator",bag=5)
    x_("PCS_PER_UNIT","Pcs karton per satuan volume produk","Carton pieces per product volume unit","pcs/unit","p","","PR-E6.1",src="Spesifikasi produk",bag=5)
    x_("KG_PER_UNIT","Kilogram per satuan volume produk","Kilograms per product volume unit","kg/unit","-","","PR-E6.1",src="Satuan volume produk",bag=5)
    q_("KG_KERTAS_PCS","Kertas per pcs karton","Paper per carton piece","kg/pcs","$M2_PCS[p] * $GSM_LAPIS[p] * $TAKE_UP[p] / L1.0.GRAM_PER_KG","p","PR-E6.1",bag=5)
    q_("RESEP_KERTAS","Kertas roll per ton masuk converting","Paper roll per converting input ton","ton/ton","$KG_KERTAS_PCS[p] * $PCS_PER_UNIT[p] / $KG_PER_UNIT","p","PR-E6.1",masuk="@RESEP_MASUK[p,m=kertas roll untuk converting]",bag=5)
    x_("LEM_TON","Lem tinta dan kemasan per ton karton jadi","Glue, ink, and packaging per finished carton ton","ton/ton","p","@RESEP_KELUAR[p,m=lem tinta dan kemasan]","PR-E6.2",src="Catatan lem dan tinta",bag=5)
    x_("REND_CONV","Rendemen converting karton baik","Converting good carton yield","%","p","@REND_PCT[p,s=converting karton gelombang]","PR-E6.3",src="Catatan pcs baik dan rusak",bag=6)
    x_("TRIM_CONV","Porsi trim corrugator dijual sebagai afal","Corrugator trim share sold as offcut","%","p","@KOEF_IKUTAN[p,b=afal kertas dan trim,s=converting karton gelombang]","PR-E6.2",src="Timbangan trim",bag=6)
    x_("LISTRIK_CONV","Listrik converting per ton masuk","Converting electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=converting karton gelombang,j=listrik]","PR-E8.2",ue="en",bag=6)
    x_("JAM_CONV","Jam converting per ton masuk","Converting hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=converting karton gelombang]","PR-E6.2",bag=2)
    a_("PCS_BAIK_AKT","Pcs karton baik aktual","Actual good carton pieces","pcs","p","PR-E6.3","Catatan produksi converting")
    c_("CEK_PCS","Cek produksi karton model vs pcs aktual","Carton output model vs actual pieces check","ton","@VOL_PROD[p] - $PCS_BAIK_AKT[p] / $PCS_PER_UNIT[p]","p","","PR-E6.3",cat="Hanya bulan AKTUAL")
    # harga, bauran mutu
    x_("HARGA_DASAR","Harga jual dasar per kanal","Base selling price by channel","Rp/unit","p,c","","R2C R-B",ue="asp",src="Daftar harga",bag=3)
    x_("PORSI_GRADE_A","Porsi output grade utama","Main grade share of output","%","p","","PR-E7.2",ue="gr",src="Hasil uji batch",bag=3)
    x_("DISKON_GRADE_B","Potongan harga grade kedua","Second grade price discount","%","p","","PR-E7.2",ue="gr",src="Daftar harga",bag=3)
    q_("HARGA_DAFTAR","Harga jual daftar menurut harga dasar dan bauran mutu","List price from base price and grade mix","Rp/unit","$HARGA_DASAR[p,c] * (L1.0.SATU - (L1.0.SATU - $PORSI_GRADE_A[p]) * $DISKON_GRADE_B[p])","p,c","R2C R-B; PR-E7.2",masuk="@HARGA",ue="asp",bag=3)
    q_("VOL_JUAL_TOT","Volume jual total","Total sales volume","ton","JUMLAH_p(@VOL_JUAL_P[p])","-","R2C R-C",ue="vol",bag=3)
    q_("KAP_TERPAKAI","Jam mesin kertas terpakai","Paper machine hours used","jam","@JAM_MESIN[s=mesin kertas]","-","PR-E3.2",ue="cap",bag=2)
    # afal dan stok jadi
    x_("HARGA_IKUTAN_L3","Harga jual afal dan trim","Offcut and trim selling price","Rp/unit","b","@HARGA_IKUTAN","PR-E7.5",src="Daftar harga",bag=3)
    x_("BIAYA_OLAH_IKUTAN","Biaya olah dan jual afal","Offcut handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E7.5",bag=3)
    q_("KREDIT_AFAL_TON","Kredit afal per ton barang jadi","Offcut credit per finished ton","Rp/unit","@KREDIT_IKUTAN[p] / @VOL_PROD[p]","p","PR-E7.5")
    x_("HARI_STOK_JADI","Hari stok barang jadi","Finished goods stock days","hari","p","@DIO_JADI","PR-E7.6",src="Opname bulanan",bag=6)
    x_("SUSUT_OPNAME","Susut persediaan jadi dari opname","Stock shrinkage from count","%","p","@PENGHAPUSAN_PCT","PR-E7.6",src="Opname bulanan",bag=6)
    a_("OPNAME_AKTUAL","Stok barang jadi hasil opname","Counted finished goods stock","ton","p","PR-E7.6","Opname bulanan")
    c_("CEK_OPNAME","Cek stok jadi model vs opname","Finished goods model vs count check","ton","@STOK_JADI_UNIT[p] - $OPNAME_AKTUAL[p]","p","","PR-E7.6",cat="Hanya bulan AKTUAL")
    # biaya
    x_("JAM_ORANG_TAHAP","Jam orang per ton masuk per tahap","Labour hours per input ton by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E8.1",src="Rekap absensi",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E8.3",ue="fix",bag=4)
    q_("VARIANS_TOTAL","Selisih biaya produksi total","Total production cost variance","Rp","JUMLAH_p(@VARIANS_P[p])","-","PR-E8.6",ars="SUBTOTAL",fsli="Selisih biaya produksi")
    a_("MASUK_AKT","Input tahap aktual","Actual stage input","ton","p","PR-E7.2","Timbangan per tahap")
    a_("BAIK_AKT","Output baik aktual","Actual good output","ton","p","PR-E7.2","Hasil uji batch")
    a_("REJECT_AKT","Reject aktual","Actual reject","ton","p","PR-E7.2","Hasil uji batch")
    a_("SUSUT_AKT","Susut tercatat aktual","Actual recorded loss","ton","p","PR-E7.2","Timbangan per tahap")
    gl_umum(pindah="PR-E8.4; PR-E7.6", hpp="PR-E8.7", ovh="PR-E8.3", jual="R2C R-C")
    c_("CEK_PINDAH","Cek biaya pindah ke barang jadi lawan buku besar","Cost transfer against ledger","Rp",TIE_PINDAH,"-","T1","PR-E8.4; PR-E7.6")
    c_("CEK_MASSA_TAHAP","Cek keseimbangan ton per tahap","Stage tonnage balance check","ton","$MASUK_AKT[p] - $BAIK_AKT[p] - $REJECT_AKT[p] - $SUSUT_AKT[p]","p","T2","PR-E7.2")
    c_("CEK_PDPT","Cek ton terjual menurut faktur kali harga lawan pendapatan model","Invoiced tonnes times price against modelled revenue","Rp",TIE_PDPT,"p","T3","R2C R-C")
    c_("CEK_OVH","Cek overhead terbebankan dan menganggur lawan overhead buku besar","Absorbed plus idle overhead against ledger","Rp",TIE_OVH,"-","T4","PR-E8.3")
    c_("CEK_PERS_JADI","Cek beban pokok menurut mutasi persediaan lawan buku besar","COGS from inventory movement against ledger","Rp",TIE_PERS,"-","","PR-E8.7")
    # unit economics
    ue_std({"harga":("asp","R2C R-B",""),"biaya":("cogs","PR-E8.4",""),"margin":("gm","PR-E6.4; PR-E8.4",""),"bahan":("fib","PR-E2.6; PR-E3.3",""),"rend":("fib","PR-E5.3; PR-E3.3",""),"energi":("en","PR-E8.2",""),"upah":("fix","PR-E8.1",""),"ovh":("fix","PR-E8.3",""),"util":("brk","PR-E3.2","")}, per="ton")
    # peta FSLI
    f_(1,"Pendapatan usaha",P_PDPT,"R2C R-C")
    f_(2,"Beban pokok penjualan – bahan baku",P_BHN,"PR-E1.6")
    f_(3,"Beban pokok penjualan – upah langsung",P_UPAH,"PR-E8.1")
    f_(4,"Beban pokok penjualan – overhead pabrik (energi, perawatan, penyusutan)",P_OVH,"PR-E8.2")
    f_(5,"Beban pokok – biaya kapasitas menganggur","@IDLE","PR-E8.3")
    f_(6,"Persediaan bahan baku, BDP, dan barang jadi",P_BAHAN_BS + " + " + P_WIP + " + " + P_JADI,"PR-E1.7; PR-E8.4")
    f_(7,"Pendapatan lain-lain – penjualan afal",P_IKT_PL,"PR-E7.5")
    f_(8,"Persediaan bahan bakar (batubara atau biomassa)","JUMLAH_m(@SALDO_BAHAN[m=bahan bakar boiler])","PR-E4.1")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E7.5")
    lewat("PR-E4.3","","NONKEUANGAN","pemeriksaan kadar air bahan bakar dan kebocoran uap adalah tindakan perawatan, tidak membentuk uang atau kuantitas BP")
    lewat("PR-E7.1","","NONKEUANGAN","hasil uji mutu per batch adalah data mutu, tidak membentuk uang atau kuantitas BP")

# ======================= PRD-45 pertambangan =======================
def prd45():
    mulai("PRD-45")
    SG="penggalian dan grade control"; SC="crushing screening dan blending"; SH="hauling dan stockpile pelabuhan"; SL="pemuatan dan tonase final"
    d_("PRODUK","Anggota produk","Product members","p","PRODUK","PR-E3.3; PR-E4.1; PR-E6.2","produk kualitas utama; produk blending kualitas rendah")
    d_("STASIUN","Anggota tahap","Stage members","s","STASIUN","PR-E3.2; PR-E4.2; PR-E5.1; PR-E6.1","penggalian dan grade control; crushing screening dan blending; hauling dan stockpile pelabuhan; pemuatan dan tonase final",bag=2)
    d_("BAHAN","Anggota bahan","Material members","m","BAHAN","PR-E2.6; PR-E5.2","jasa penambangan dan pengupasan; jasa angkutan",bag=5)
    d_("KANAL","Anggota kanal","Channel members","c","KANAL","PR-E6.2","kontrak pembeli utama; pembeli spot")
    d_("JENIS_ENERGI","Anggota energi","Energy members","j","JENIS_ENERGI","PR-E4.2","solar dan genset; listrik",bag=6)
    d_("IKUTAN","Anggota produk ikutan","By-product members","b","IKUTAN","PR-E3.5; PR-E4.3","low grade dan fines terjual",bag=6)
    # rencana, kuota, cadangan
    x_("CADANGAN_TON","Cadangan tersisa","Remaining reserve","ton","-","","PR-E1.1",ue="cap",src="Model cadangan per blok",bag=5)
    x_("KUOTA_RKAB","Kuota produksi dalam RKAB","Production quota in mining plan","ton","-","","PR-E1.2; PR-E1.5",ue="cap",src="Dokumen RKAB",bag=5)
    x_("KAP_ANGKUT","Kapasitas angkut bulanan","Monthly haulage capacity","ton","-","","PR-E5.2",ue="cap",src="Rencana angkut",bag=5)
    q_("BATAS_VOLUME","Batas volume menurut kuota, kapasitas angkut, dan cadangan","Volume limit from quota, haulage, and reserve","ton","MIN(MIN($KUOTA_RKAB, $KAP_ANGKUT), $CADANGAN_TON)","-","PR-E1.2",ue="cap",bag=5)
    c_("CEK_KUOTA","Cek volume jual tidak melebihi batas volume","Sales volume within limit check","ton","MIN(L1.0.NOL, $BATAS_VOLUME - $VOL_JUAL_TOT)","-","","PR-E1.2; PR-E1.5",bag=5)
    q_("UMUR_CADANGAN","Umur cadangan","Reserve life","tahun","$CADANGAN_TON / ($VOL_JUAL_TOT * L1.0.BULAN_PER_TAHUN)","-","PR-E1.1",bag=5)
    x_("TARGET_JUAL","Target penjualan bulanan per kontrak","Monthly sales target by contract","ton","p,c","@VOL_JUAL","PR-E1.5",ue="v",src="Kontrak dan rencana bulanan",bag=3)
    x_("STRIP_RATIO","Rasio pengupasan","Strip ratio","bcm/unit","-","","PR-E1.2; PR-E3.6",ue="sr",src="Survei dan timbang ROM",bag=5)
    # pengupasan
    x_("TARIF_OB","Tarif kontraktor per bcm","Contractor rate per bcm","Rp/unit","-","","PR-E2.6",ue="ob",src="Kontrak kontraktor",bag=5)
    x_("ESKALASI_BBM","Eskalasi BBM pada tarif kontraktor","Fuel escalation on contractor rate","%","-","","PR-E2.6",ue="ob",src="Formula kontrak",bag=5)
    x_("TARIF_GALI","Tarif penggalian dan muat per ton","Digging and loading rate per ton","Rp/unit","-","","PR-E3.2",src="Kontrak kontraktor",bag=5)
    q_("OB_TON","Biaya pengupasan per ton ROM","Overburden cost per ROM ton","Rp/unit","$STRIP_RATIO * $TARIF_OB * (L1.0.SATU + $ESKALASI_BBM)","-","PR-E2.6",ue="ob; sr",bag=5)
    q_("HARGA_JASA","Harga jasa penambangan per ton masuk","Mining service price per input ton","Rp/unit","$OB_TON + $TARIF_GALI","-","PR-E2.6; PR-E3.2",masuk="@HARGA_LOKAL[m=jasa penambangan dan pengupasan]",ue="ob",bag=5,cat="Jasa tidak disimpan: hari stok bahan anggota jasa dikosongkan sehingga seluruh jasa menjadi biaya produksi bulan itu")
    x_("RESEP_JASA","Jasa penambangan per ton masuk penggalian","Mining service per digging input ton","ton/ton","p","@RESEP_MASUK[p,m=jasa penambangan dan pengupasan]","PR-E2.2",src="Ritase dan jam alat kontraktor",bag=5)
    a_("BCM_ESTIMASI_AKT","Bcm estimasi ritase aktual","Actual haul-estimated bcm","bcm","-","PR-E2.2","Ritase dan jam alat kontraktor",bag=5)
    a_("BCM_SURVEI_AKT","Bcm survei aktual","Actual surveyed bcm","bcm","-","PR-E2.3","Survei volume bulanan",bag=5)
    c_("CEK_BCM_SURVEI","Cek bcm estimasi vs survei","Estimated vs surveyed bcm check","bcm","$BCM_ESTIMASI_AKT - $BCM_SURVEI_AKT","-","","PR-E2.3; PR-E2.5",bag=5,cat="Hanya bulan AKTUAL; yang dibayar memakai angka survei")
    c_("CEK_BCM_MODEL","Cek bcm survei vs strip ratio kali ton ROM","Surveyed bcm vs strip ratio times ROM check","bcm","JUMLAH_p(@OUTPUT_STASIUN[p,s=penggalian dan grade control]) * $STRIP_RATIO - $BCM_SURVEI_AKT","-","","PR-E2.3; PR-E3.6",bag=5,cat="Hanya bulan AKTUAL")
    # penggalian dan mutu
    x_("REND_GALI","Rendemen cadangan menjadi ROM","Reserve to ROM yield","%","p","@REND_PCT[p,s=penggalian dan grade control]","PR-E3.6",ue="y",src="Rekonsiliasi cadangan dan ROM",bag=6)
    x_("KOEF_LOWGRADE","Porsi low grade dari penggalian dijual","Low grade share from digging sold","%","p","@KOEF_IKUTAN[p,b=low grade dan fines terjual,s=penggalian dan grade control]","PR-E3.5",src="Catatan stockpile kualitas rendah",bag=6)
    x_("KUALITAS_RENCANA","Kualitas rencana per produk","Planned quality by product","kal/unit","p","","PR-E3.1; PR-E3.3; PR-E4.1",ue="q",src="Model cadangan dan resep blending",bag=3)
    x_("KUALITAS_JUAL","Kualitas jual per produk","Selling quality by product","kal/unit","p","","PR-E3.3; PR-E6.2",ue="q",src="Sertifikat kualitas",bag=3)
    x_("KUALITAS_ACUAN","Kualitas harga acuan","Reference price quality","kal/unit","-","","R2C R-B",ue="q",src="Dokumen harga acuan",bag=3)
    q_("DILUSI","Dilusi kualitas aktual terhadap rencana","Quality dilution against plan","%","$KUALITAS_JUAL[p] / $KUALITAS_RENCANA[p] - L1.0.SATU","p","PR-E3.3",ue="q",bag=3)
    a_("KUALITAS_FINAL_AKT","Kualitas final menurut sertifikat","Final quality per certificate","kal/unit","p","PR-E6.2","Sertifikat kualitas",bag=3)
    c_("CEK_KUALITAS","Cek kualitas jual vs sertifikat","Selling quality vs certificate check","kal/unit","$KUALITAS_JUAL[p] - $KUALITAS_FINAL_AKT[p]","p","","PR-E6.2",bag=3,cat="Hanya bulan AKTUAL")
    c_("CEK_DILUSI","Cek kualitas rencana vs kualitas jual","Planned vs selling quality check","kal/unit","$KUALITAS_RENCANA[p] - $KUALITAS_JUAL[p]","p","","PR-E3.3",bag=3,cat="Selisih adalah dilusi; dibaca di DILUSI")
    a_("ROM_TIKET_AKT","Ton ROM per tiket truk aktual","Actual ROM tonnes per truck ticket","ton","p","PR-E3.2","Tiket timbang truk",bag=5)
    c_("CEK_ROM","Cek ton ROM model vs tiket","ROM model vs tickets check","ton","@OUTPUT_STASIUN[p,s=penggalian dan grade control] - $ROM_TIKET_AKT[p]","p","","PR-E3.2; PR-E3.6",bag=5,cat="Hanya bulan AKTUAL")
    # pengolahan
    x_("REND_CRUSH","Rendemen pengolahan terhadap ROM masuk","Processing yield on ROM input","%","p","@REND_PCT[p,s=crushing screening dan blending]","PR-E4.3",ue="y",src="Timbangan produk dan reject",bag=6)
    x_("KOEF_FINES","Porsi fines dan oversize dijual","Fines and oversize share sold","%","p","@KOEF_IKUTAN[p,b=low grade dan fines terjual,s=crushing screening dan blending]","PR-E4.3",src="Timbangan reject",bag=6)
    x_("SOLAR_CRUSH","Solar dan genset per ton masuk pengolahan","Diesel and genset per processing input ton","liter/unit","p","@ENERGI_UNIT[p,s=crushing screening dan blending,j=solar dan genset]","PR-E4.2",ue="pr",src="Catatan solar dan genset",bag=6)
    x_("LISTRIK_CRUSH","Listrik pengolahan per ton masuk","Processing electricity per input ton","kWh/unit","p","@ENERGI_UNIT[p,s=crushing screening dan blending,j=listrik]","PR-E4.2",ue="pr",src="Meter kWh",bag=6)
    x_("HARGA_SOLAR","Harga solar per liter","Diesel price per litre","Rp/satuan","-","@HARGA_ENERGI[j=solar dan genset]","PR-E4.2",ue="pr",src="Faktur pemasok",bag=6)
    x_("HARGA_LISTRIK","Tarif listrik per kWh","Electricity tariff per kWh","Rp/satuan","-","@HARGA_ENERGI[j=listrik]","PR-E4.2",ue="pr",src="Tagihan listrik",bag=6)
    x_("JAM_CRUSH","Jam mesin pengolahan per ton masuk","Processing machine hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=crushing screening dan blending]","PR-E4.2",bag=2)
    x_("HARI_ROM","Hari stok ROM dan produk di area olah","ROM and product stock days at plant","hari","p","@HARI_WIP","PR-E4.4",src="Survei stockpile",bag=6)
    a_("ROM_MASUK_AKT","ROM masuk pengolahan aktual","Actual ROM into processing","ton","-","PR-E4.2","Timbangan masuk")
    a_("PRODUK_OLAH_AKT","Produk pengolahan aktual","Actual processing product","ton","-","PR-E4.3","Timbangan produk")
    a_("REJECT_OLAH_AKT","Reject pengolahan aktual","Actual processing reject","ton","-","PR-E4.3","Timbangan reject")
    a_("DELTA_STOK_ROM_AKT","Perubahan stok ROM aktual","Actual change in ROM stock","ton","-","PR-E4.4","Survei stockpile")
    c_("CEK_MASSA_ROM","Cek ROM sama dengan produk, reject, dan perubahan stok","ROM equals product, reject and stock change check","ton","$ROM_MASUK_AKT - $PRODUK_OLAH_AKT - $REJECT_OLAH_AKT - $DELTA_STOK_ROM_AKT","-","T1","PR-E3.6; PR-E4.4")
    q_("PENGOLAHAN_TON","Biaya pengolahan per ton produk","Processing cost per product ton","Rp/unit","(@ENERGI[p] + @OVH_PRODUK[p]) / @VOL_PROD[p]","p","PR-E4.2",ue="pr")
    # hauling dan pemuatan
    x_("REND_HAUL","Rendemen angkut terhadap ton berangkat","Haulage yield on departed tonnes","%","p","@REND_PCT[p,s=hauling dan stockpile pelabuhan]","PR-E5.1",ue="y",src="Timbangan berangkat dan tiba",bag=6)
    x_("REND_LOAD","Rendemen pemuatan terhadap stok pelabuhan","Loading yield on port stock","%","p","@REND_PCT[p,s=pemuatan dan tonase final]","PR-E6.1",ue="y",src="Belt scale dan draft survey",bag=6)
    x_("TARIF_ANGKUT","Tarif angkut per ton tiba","Haulage rate per arrived ton","Rp/unit","-","@HARGA_LOKAL[m=jasa angkutan]","PR-E5.2",ue="h",src="Kontrak angkutan",bag=5)
    x_("ANGKUT_TON","Jasa angkut per ton jual","Haulage service per sold ton","ton/ton","p","@RESEP_KELUAR[p,m=jasa angkutan]","PR-E5.2",ue="h",src="Tagihan angkutan",bag=5)
    x_("JAM_LOAD","Jam pemuatan per ton masuk","Loading hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=pemuatan dan tonase final]","PR-E6.1",bag=2)
    x_("JAM_HAUL","Jam stockpile dan hauling per ton masuk","Stockpile and haulage hours per input ton","jam/unit","p","@JAM_MESIN_UNIT[p,s=hauling dan stockpile pelabuhan]","PR-E5.1",bag=2)
    a_("TON_BERANGKAT_AKT","Ton berangkat aktual","Actual departed tonnes","ton","-","PR-E5.1","Timbangan berangkat")
    a_("TON_TIBA_AKT","Ton tiba aktual","Actual arrived tonnes","ton","-","PR-E5.1","Timbangan tiba")
    c_("CEK_SUSUT_ANGKUT","Cek susut angkut model vs timbangan","Haulage loss model vs weighed check","ton","JUMLAH_p(@INPUT_STASIUN[p,s=hauling dan stockpile pelabuhan] * @SUSUT_PCT[p,s=hauling dan stockpile pelabuhan]) - ($TON_BERANGKAT_AKT - $TON_TIBA_AKT)","-","","PR-E5.1",cat="Hanya bulan AKTUAL")
    q_("ANGKUT_RP_TON","Biaya angkut per ton produk","Haulage cost per product ton","Rp/unit","@BIAYA_BAHAN[p,m=jasa angkutan] / @VOL_PROD[p]","p","PR-E5.2",ue="h")
    x_("HARI_STOK_JADI","Hari stok produk di pelabuhan","Port product stock days","hari","p","@DIO_JADI","PR-E5.3",src="Survei stockpile pelabuhan",bag=6)
    x_("SUSUT_OPNAME","Susut persediaan jadi dari survei","Stock shrinkage from survey","%","p","@PENGHAPUSAN_PCT","PR-E5.3",src="Survei stockpile pelabuhan",bag=6)
    a_("OPNAME_AKTUAL","Stok pelabuhan hasil survei","Surveyed port stock","ton","p","PR-E5.3","Survei stockpile pelabuhan")
    c_("CEK_OPNAME","Cek stok jadi model vs survei","Finished stock model vs survey check","ton","@STOK_JADI_UNIT[p] - $OPNAME_AKTUAL[p]","p","","PR-E5.3",cat="Hanya bulan AKTUAL")
    a_("BELT_AKT","Ton belt scale aktual","Actual belt scale tonnes","ton","p","PR-E6.1","Belt scale")
    a_("DRAFT_AKT","Ton draft survey aktual","Actual draft survey tonnes","ton","p","PR-E6.2","Draft survey")
    c_("CEK_BELT","Cek belt scale vs draft survey","Belt scale vs draft survey check","ton","$BELT_AKT[p] - $DRAFT_AKT[p]","p","","PR-E6.1; PR-E6.2",cat="Hanya bulan AKTUAL; selisih menjadi koreksi stok")
    # harga, royalti
    x_("HARGA_ACUAN","Harga acuan per ton","Reference price per ton","Rp/unit","-","","R2C R-B",ue="asp",src="Dokumen harga acuan",bag=3)
    x_("PREMI_KANAL","Penyesuaian harga per kanal","Channel price adjustment","%","p,c","","R2C R-B",ue="asp",src="Kontrak penjualan",bag=3)
    q_("HARGA_DAFTAR","Harga jual daftar menurut acuan, kualitas, dan kanal","List price from reference, quality, and channel","Rp/unit","$HARGA_ACUAN * ($KUALITAS_JUAL[p] / $KUALITAS_ACUAN) * (L1.0.SATU + $PREMI_KANAL[p,c])","p,c","R2C R-B; PR-E6.2",masuk="@HARGA",ue="asp",bag=3)
    x_("TARIF_ROYALTI","Tarif royalti terhadap harga acuan","Royalty rate on reference price","%","-","","PR-E6.5",ue="roy",src="Ketentuan royalti",bag=5)
    q_("ROYALTI_BULAN","Beban royalti dan iuran bulan berjalan","Royalty and levies for the month","Rp","$TARIF_ROYALTI * $HARGA_ACUAN * (L1.0.SATU + L1.17.SKEN_HARGA) * $VOL_JUAL_TOT","-","PR-E6.5",masuk="@BEBAN_ROYALTI",ue="roy",ars="SUBTOTAL",fsli="Beban pokok penjualan – royalti",bag=5,cat="Beban pokok sebesar tarif kali harga acuan kali ton terjual; bukan bahan, tanpa persediaan dan tanpa skenario bahan; ikut skenario harga")
    x_("HARI_BAYAR_ROYALTI","Hari antara beban royalti dan setoran","Days between royalty expense and remittance","hari","-","@HARI_BAYAR_ROYALTI","PR-E6.5",src="Ketentuan royalti dan jadwal setor",ars="KUANTITAS",bag=5,cat="Utang royalti = beban royalti bulan berjalan kali hari ini dibagi hari kalender; saldo berakun di engine")
    q_("UTANG_ROYALTI","Utang royalti dan iuran","Royalty and levy payable","Rp","@SALDO_UTANG_ROYALTI","-","PR-E6.5",ars="SUBTOTAL",fsli="Utang royalti dan iuran",bag=14,cat="Saldo berakun di engine; masuk liabilitas modal kerja lewat IF_LIAB_OPS_LAIN")
    q_("ROYALTI_RP_TON","Royalti per ton jual","Royalty per sold ton","Rp/unit","@BEBAN_ROYALTI / $VOL_JUAL_TOT","-","PR-E6.5",ue="roy")
    q_("VOL_JUAL_TOT","Volume jual total","Total sales volume","ton","JUMLAH_p(@VOL_JUAL_P[p])","-","R2C R-C",ue="v",bag=3)
    q_("KAP_TERPAKAI","Jam pengolahan terpakai","Processing hours used","jam","@JAM_MESIN[s=crushing screening dan blending]","-","PR-E4.2",ue="cap",bag=2)
    # kapasitas dan upah
    x_("HENTI_GALI","Waktu henti penggalian","Digging downtime","%","-","@HENTI_PCT[s=penggalian dan grade control]","PR-E3.2",src="Log jam jalan dan henti",bag=2)
    x_("HENTI_CRUSH","Waktu henti pengolahan","Processing downtime","%","-","@HENTI_PCT[s=crushing screening dan blending]","PR-E4.2",src="Log jam jalan dan henti",bag=2)
    x_("HENTI_HAUL","Waktu henti hauling dan stockpile","Haulage and stockpile downtime","%","-","@HENTI_PCT[s=hauling dan stockpile pelabuhan]","PR-E5.1",src="Log jam jalan dan henti",bag=2)
    x_("HENTI_LOAD","Waktu henti pemuatan","Loading downtime","%","-","@HENTI_PCT[s=pemuatan dan tonase final]","PR-E6.1",src="Log jam jalan dan henti",bag=2)
    x_("JAM_ORANG_TAHAP","Jam orang per ton masuk per tahap","Labour hours per input ton by stage","jam/unit","p,s","@JAM_ORANG_UNIT","PR-E4.2",src="Rekap absensi",bag=2)
    x_("KAP_NORMAL_L3","Utilisasi kapasitas normal pembebanan","Normal utilisation for absorption","%","-","@KAP_NORMAL","PR-E4.2",ue="da",bag=4)
    # deplesi dan reklamasi
    x_("CAPEX_TAMBANG","Pengeluaran properti dan pengembangan tambang","Mining property and development expenditure","Rp","-","@CAPEX_ASET_LAIN","PR-E1.1; PR-E7.2",src="Daftar aset dan realisasi pengembangan",ars="MEMO",bag=11,cat="Saldo awal properti berasal dari neraca saldo pembuka")
    q_("TARIF_DEPLESI","Tarif deplesi per ton","Depletion rate per ton","Rp/unit","(AWAL(@SALDO_ASET_LAIN) + @CAPEX_ASET_LAIN) / $CADANGAN_TON","-","PR-E7.2",ue="da",bag=11,cat="Unit produksi; cadangan tersisa diisi per bulan")
    q_("DEPLESI_BULAN","Deplesi bulan berjalan","Depletion for the month","Rp","$TARIF_DEPLESI * JUMLAH_p(@OUTPUT_STASIUN[p,s=penggalian dan grade control])","-","PR-E7.2",masuk="@DEPLESI_ASET_LAIN",ars="SUBTOTAL",fsli="Beban pokok penjualan – deplesi",bag=11,cat="Mengurangi saldo properti; masuk beban pokok dan IF_PENY_LAIN")
    ak_("DEPLESI_BUKU_AKT","Deplesi menurut buku besar","Depletion per ledger","ARUS","K3_DEPLESI","PR-E7.2","Buku besar",bag=11,cat="Hanya bulan AKTUAL")
    c_("CEK_DEPLESI","Cek deplesi model vs buku besar","Depletion model vs ledger check","Rp","$DEPLESI_BULAN - $DEPLESI_BUKU_AKT","-","","PR-E7.2",bag=11,cat="Hanya bulan AKTUAL")
    q_("DA_TON","Deplesi dan penyusutan per ton jual","Depletion and depreciation per sold ton","Rp/unit","($DEPLESI_BULAN + @POOL_PENY) / $VOL_JUAL_TOT","-","PR-E7.2",ue="da",bag=11)
    x_("ESTIMASI_TUTUP","Estimasi biaya reklamasi dan penutupan","Estimated reclamation and closure cost","Rp","-","","PR-E7.1",src="Rencana reklamasi dan pascatambang",ars="MEMO",bag=12)
    x_("LUAS_LAHAN","Luas lahan terganggu","Disturbed land area","hektare","-","","PR-E7.1",src="Survei lahan",bag=12)
    a_("LUAS_AKT","Luas lahan terganggu hasil survei","Surveyed disturbed land area","hektare","-","PR-E7.1","Survei lahan",bag=12)
    c_("CEK_LUAS","Cek luas lahan rencana vs survei","Planned vs surveyed land area check","hektare","$LUAS_LAHAN - $LUAS_AKT","-","","PR-E7.1",bag=12,cat="Hanya bulan AKTUAL")
    q_("TUTUP_TON","Beban reklamasi per ton digali","Reclamation charge per tonne dug","Rp/unit","MAKS(L1.0.NOL, $ESTIMASI_TUTUP - AWAL(@SALDO_PROVISI_LAIN)) / $CADANGAN_TON","-","PR-E7.1",bag=12,cat="Sisa estimasi yang belum diprovisikan dibagi cadangan tersisa")
    q_("RECL_BULAN","Penambahan provisi reklamasi bulan berjalan","Reclamation provision charge for the month","Rp","$TUTUP_TON * JUMLAH_p(@OUTPUT_STASIUN[p,s=penggalian dan grade control])","-","PR-E7.1",masuk="@BEBAN_PROVISI",ars="SUBTOTAL",fsli="Beban pokok penjualan – penambahan provisi reklamasi",bag=12,cat="Beban pokok dan menambah saldo provisi liabilitas")
    x_("REALISASI_RECL","Pencairan provisi untuk kegiatan reklamasi","Reclamation spend against provision","Rp","-","@REALISASI_PROVISI","PR-E7.1",src="Realisasi biaya reklamasi",ars="MEMO",bag=12,cat="Mengurangi saldo provisi")
    ak_("PROVISI_AKT","Provisi reklamasi menurut buku besar","Reclamation provision per ledger","SALDO","K3_PROVISI_ENGINE","PR-E7.1","Buku besar",bag=12,cat="Hanya bulan AKTUAL")
    c_("CEK_PROVISI","Cek saldo provisi model vs buku besar","Provision balance model vs ledger check","Rp","@SALDO_PROVISI_LAIN - $PROVISI_AKT","-","","PR-E7.1",bag=12,cat="Hanya bulan AKTUAL")
    x_("TARIF_AKRESI","Tarif akresi provisi bulanan","Monthly provision accretion rate","%","-","","PR-E7.3",src="Perhitungan aktuaria provisi",bag=12)
    q_("AKRESI_BULAN","Akresi provisi bulan berjalan","Provision accretion for the month","Rp","AWAL(@SALDO_PROVISI_LAIN) * $TARIF_AKRESI","-","PR-E7.3",masuk="@AKRESI_LAIN",ars="SUBTOTAL",fsli="Beban keuangan – akresi provisi",bag=12,cat="Beban keuangan lewat IF_BEBAN_KEUANGAN, bukan beban pokok")
    ak_("AKRESI_BUKU_AKT","Akresi menurut buku besar","Accretion per ledger","ARUS","K3_AKRESI","PR-E7.3","Buku besar",bag=12,cat="Hanya bulan AKTUAL")
    c_("CEK_AKRESI","Cek akresi model vs buku besar","Accretion model vs ledger check","Rp","$AKRESI_BULAN - $AKRESI_BUKU_AKT","-","","PR-E7.3",bag=12,cat="Hanya bulan AKTUAL")
    q_("VARIANS_TOTAL","Selisih biaya produksi total","Total production cost variance","Rp","JUMLAH_p(@VARIANS_P[p])","-","PR-E7.3",ars="SUBTOTAL",fsli="Selisih biaya produksi")
    # tie
    gl_umum(hpp="PR-E4.4; PR-E5.3")
    c_("CEK_BIAYA_PERS","Cek beban pokok menurut mutasi persediaan lawan buku besar","COGS from inventory movement against ledger","Rp",TIE_PERS,"-","T2","PR-E4.4; PR-E5.3")
    c_("CEK_PDPT","Cek ton draft survey kali harga sama dengan pendapatan","Draft survey tonnes times price equals revenue check","Rp","$DRAFT_AKT[p] * @HARGA_NETO[p] - JUMLAH_c(@PDPT_NETO[p,c])","p","T3","PR-E6.2; R2C R-C")
    # unit economics
    ue_std({"harga":("asp","R2C R-B",""),"rend":("y","PR-E4.3; PR-E4.4",""),"energi":("pr","PR-E4.2","")}, per="ton")
    q_("BIAYA_UNIT","Biaya per ton termasuk royalti, deplesi, dan reklamasi","Cost per tonne incl. royalty, depletion and reclamation","Rp/ton","@HPP_UNIT[p] + ($ROYALTI_BULAN + $DEPLESI_BULAN + $RECL_BULAN) / $VOL_JUAL_TOT","p","PR-E7.2",ue="c")
    q_("MARGIN_UNIT","Margin kotor per ton","Gross margin per tonne","Rp/ton","$HARGA_JUAL[p] - $BIAYA_UNIT[p]","p","PR-E6.2; PR-E7.2",ue="gp")
    # peta FSLI
    f_(1,"Pendapatan usaha – penjualan batubara atau bijih",P_PDPT,"PR-E6.2; R2C R-C")
    f_(2,"Beban pokok penjualan – jasa penambangan","JUMLAH_p(@BIAYA_BAHAN[p,m=jasa penambangan dan pengupasan])","PR-E2.6")
    f_(3,"Beban pokok penjualan – biaya pengolahan",P_OVH,"PR-E4.2")
    f_(4,"Beban pokok penjualan – jasa angkutan","JUMLAH_p(@BIAYA_BAHAN[p,m=jasa angkutan])","PR-E5.2")
    f_(5,"Beban pokok penjualan – royalti","@BEBAN_ROYALTI","PR-E6.5")
    f_(6,"Beban pokok penjualan – deplesi dan penyusutan","@DEPLESI_ASET_LAIN + @POOL_PENY","PR-E7.2")
    f_(7,"Persediaan batubara atau bijih (ROM dan produk)",P_WIP + " + " + P_JADI,"PR-E4.4; PR-E5.3")
    f_(8,"Provisi reklamasi dan jaminan reklamasi","@SALDO_PROVISI_LAIN","PR-E7.1")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E3.5; PR-E4.3")
    f_("PL","Pendapatan produk ikutan",P_IKT_PL,"PR-E3.5; PR-E4.3")
    lewat("PR-E1.4","","NONKEUANGAN","keputusan menunda pit adalah keputusan rencana; dampaknya masuk lewat strip ratio dan kualitas rencana")
    lewat("PR-E2.1","","NONKEUANGAN","perintah kerja harian tidak membentuk uang atau kuantitas BP")
    lewat("PR-E2.5","","NONKEUANGAN","penyelesaian selisih bcm adalah tindakan; angka survei sudah dipakai di CEK_BCM_SURVEI")
    lewat("PR-E6.4","","NONKEUANGAN","penyelidikan koreksi stok adalah tindakan; selisih tampil di CEK_BELT")

# ======================= penulisan =======================
INDUSTRI = [(k, v) for k, v in list(globals().items()) if re.fullmatch(r"prd\d\d", k) and callable(v)]
INDUSTRI.sort()
for _, fn in INDUSTRI: fn()

def tulis(path, fieldnames, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames); w.writeheader(); w.writerows(rows)
for tab, rows in ROWS.items():
    tulis(os.path.join(BP, f"registry-{tab}.csv"), KOL, rows)
    print(tab, len(rows), "baris;", sum(1 for r in rows if r["tipe"] == "ASUMSI"), "ASUMSI;", sum(1 for r in rows if r["tipe"] == "CEK"), "CEK")
tulis(os.path.join(BP, "akun-tambahan-K3.csv"), ["kunci", "nama", "lapis", "jenis"], list(BARU.values()))
print("akun baru", len(BARU))

# ---- PETA ----
bagnama = {}
for f in os.listdir(PETA_REF):
    if f.startswith("PETA-PRD-") or f.startswith("PETA-OPS-"):
        for r in csv.DictReader(open(os.path.join(PETA_REF, f), encoding="utf-8")):
            if r["bagian_bp"] and r["nama_bagian"]: bagnama[r["bagian_bp"]] = r["nama_bagian"]
bagnama.update({"15": "laporan", "16": "cek dan rekonsiliasi", "3": "volume, harga, pendapatan", "2": "kapasitas", "4": "pool biaya dan alokasi", "5": "bahan dan pemakaian", "6": "hasil, reject, dan susut", "8": "penjualan", "9": "SDM"})
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
LAPORAN = {}
for tab, rows in ROWS.items():
    if not tab.startswith("L3-"): continue
    kode = tab[3:]
    pf = os.path.join(PETA_IN, f"PETA-{kode}.csv")
    inp = list(csv.DictReader(open(pf, encoding="utf-8")))
    kol = list(inp[0].keys())
    out = []; hit = {"TERPETAKAN": 0, "NONKEUANGAN": 0, "BELUM": 0}
    for r in inp:
        lk = r["langkah"]
        if lk.startswith("ue:"):
            ids = [x["id"] for x in rows if lk[3:] in toks(x["ue_node"])]
        elif re.fullmatch(r"F\d+", lk):
            ids = [x["id"] for x in rows if lk in toks(x["fsli_ref"])]
        else:
            ids = [x["id"] for x in rows if lk in toks(x["langkah"])]
        ov = LEWAT.get(kode, {}).get(lk)
        cat = ""
        if ov:
            ob, ostat, ocat = ov
            ids = ids + [i for i in toks(ob) if i not in ids]
            cat = ocat
            status = ostat if (ostat != "TERPETAKAN" or ids) else "BELUM"
            if ostat == "TERPETAKAN" and ids: status = "TERPETAKAN"
        else:
            status = "TERPETAKAN" if ids else ("NONKEUANGAN" if r["status"] == "NONKEUANGAN" else "BELUM")
            if not ids and status == "NONKEUANGAN": cat = "langkah mutu atau kontrol tanpa data uang atau kuantitas BP"
            elif not ids: cat = "belum ada baris BP untuk langkah ini"
        r = dict(r); r["baris_bp"] = "; ".join(ids); r["status"] = status; r["catatan"] = cat
        if ids:
            bag = {x["id"]: x["bagian"] for x in rows}.get(ids[0], "")
            if str(bag) in bagnama: r["bagian_bp"] = str(bag); r["nama_bagian"] = bagnama[str(bag)]
        hit[status] = hit.get(status, 0) + 1
        out.append(r)
    tulis(os.path.join(PETA_OUT, f"PETA-{kode}.csv"), kol, out)
    LAPORAN[kode] = hit
    for r in out:
        if r["status"] == "BELUM": print("  PETA BELUM", kode, r["langkah"], "|", r["data"][:40], "|", r["ue"][:40])
print(LAPORAN)
