"""Pembangun K1: engine E1 (arus persediaan) dan lapis 3 untuk OPS-27..32, OPS-34..36, PRD-13.
Tanpa angka bisnis. Menulis registry-L2-E1.csv, registry-L3-<KODE>.csv, akun-tambahan-K1.csv, dan PETA-<KODE>.csv.
Skrip tidak mengimpor berkas lain; fungsi R(), A(), ekspor_if(), dan daftar IFK disalin dari bangun_registry.py."""
import csv, json, os, re, sys

BP = "/home/claude/kerja/bp"
PETA_DIR = "/home/claude/kerja/peta"
SPEC = "/home/claude/kerja/spec56.json"

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}
AKUN_BARU = {}

for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"])

def A(kunci, nama, lapis, jenis):
    if kunci in AKUN: return
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
    AKUN_BARU[kunci] = AKUN[kunci]

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "",
        sumber_aktual=src, catatan=cat))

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

# ------------- penolong penulisan: @NAMA -> id engine, $NAMA -> id lapis 3 aktif -------------
E = "L2.E1"; ET = "L2-E1"
CUR = {"F": ""}
def ex(s): return re.sub(r'@([A-Z][A-Z0-9_]*)', lambda m: f"{E}.{m.group(1)}", s) if s else s
def l3x(s): return re.sub(r'\$([A-Z][A-Z0-9_]*)', lambda m: f"{CUR['F']}.{m.group(1)}", ex(s)) if s else s

def e(nama, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", **kw):
    kw = dict(kw)
    if "masuk" in kw: kw["masuk"] = ex(kw["masuk"])
    R(ET, f"{E}.{nama}", bag, lid, len_, sat, tipe, ars, ex(rumus), dim, **kw)

def t3(nama, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", **kw):
    kw = dict(kw)
    if "masuk" in kw: kw["masuk"] = l3x(kw["masuk"])
    R(CUR["T"], f"{CUR['F']}.{nama}", bag, lid, len_, sat, tipe, ars, l3x(rumus), dim, **kw)

# ------------- akun baru lapis 2 (engine E1) -------------
for k,n,l,j in [
 ("PERS_DAGANG","Persediaan barang dagang",2,"aset"),
 ("PENYISIHAN_PERS","Penyisihan penurunan nilai persediaan",2,"aset"),
 ("PIUTANG_PRINSIPAL","Piutang lain-lain – klaim dan rabat prinsipal",2,"aset"),
 ("UM_PRINSIPAL","Uang muka kepada prinsipal dan penangkar",2,"aset"),
 ("UTANG_PEMBIAYAAN","Utang pembiayaan persediaan",2,"liabilitas"),
 ("PENJ_DAGANG","Penjualan barang dagang – per kategori",2,"pendapatan"),
 ("PROMO_RAFAKSI","Promo dan rafaksi penjualan",2,"pendapatan"),
 ("PDPT_JASA","Pendapatan jasa pendukung",2,"pendapatan"),
 ("RUSAK_RETUR","Beban pokok – barang rusak dari retur",2,"beban"),
 ("SUSUT_SELISIH","Beban pokok – susut dan selisih persediaan",2,"beban"),
 ("BEBAN_NRV","Beban pokok – penurunan nilai persediaan",2,"beban"),
 ("BEBAN_KLAIM_TOLAK","Beban pokok – klaim dan rabat prinsipal ditolak",2,"beban"),
 ("PENGURANG_PRINSIPAL","Pengurang beban pokok – insentif dan klaim prinsipal",2,"beban"),
 ("HPP_JASA","Beban pokok – jasa pendukung",2,"beban"),
 ("GDG_LISTRIK","Biaya gudang dan toko – listrik",2,"beban"),
 ("GDG_AIR","Biaya gudang dan toko – air dan utilitas",2,"beban"),
 ("GDG_PEML_ALAT","Biaya gudang dan toko – pemeliharaan alat angkut dan rak",2,"beban"),
 ("GDG_PEML_BANG","Biaya gudang dan toko – pemeliharaan bangunan",2,"beban"),
 ("GDG_KEAMANAN","Biaya gudang dan toko – keamanan dan kebersihan",2,"beban"),
 ("GDG_MUTU","Biaya gudang dan toko – pengendalian mutu, tanggal kedaluwarsa, dan opname",2,"beban"),
 ("GDG_ASURANSI","Biaya gudang dan toko – asuransi persediaan",2,"beban"),
 ("KIRIM_BBM","Beban penjualan – BBM armada pengiriman",2,"beban"),
 ("KIRIM_PERAWATAN","Beban penjualan – perawatan armada pengiriman",2,"beban"),
 ("KIRIM_TOL","Beban penjualan – tol, parkir, dan retribusi",2,"beban"),
 ("KIRIM_JASA","Beban penjualan – jasa angkut pihak ketiga",2,"beban"),
 ("BIAYA_SALURAN","Beban penjualan – biaya saluran dan metode bayar",2,"beban"),
 ("BEBAN_GARANSI","Beban penjualan – garansi dan servis",2,"beban"),
 ("VARIANS_GUDANG","Beban pokok – varians biaya gudang dan layan",2,"beban"),
 ("BEBAN_BUNGA_STOK","Beban keuangan – bunga pembiayaan persediaan",2,"beban"),
 ("K1_PIUTANG_KARYAWAN","Piutang lain-lain – karyawan (setoran kurang)",3,"aset"),
]: A(k,n,l,j)

POOLS_E1=[("LISTRIK","Listrik gudang dan toko","Warehouse and store electricity","SEMI","JAM_MESIN","EXP E-B","GDG_LISTRIK"),
    ("AIR","Air dan utilitas gudang","Warehouse water and utilities","SEMI","JAM_MESIN","EXP E-B","GDG_AIR"),
    ("PEML_ALAT","Pemeliharaan alat angkut dan rak","Handling equipment and racking maintenance","SEMI","JAM_MESIN","FA FA-E","GDG_PEML_ALAT"),
    ("PEML_BANG","Pemeliharaan bangunan gudang dan toko","Warehouse and store building maintenance","TETAP","LUAS","FA FA-E","GDG_PEML_BANG"),
    ("KEAMANAN","Keamanan dan kebersihan","Security and housekeeping","TETAP","LUAS","EXP E-E","GDG_KEAMANAN"),
    ("MUTU","Pengendalian mutu, tanggal kedaluwarsa, dan opname","Quality, expiry control, and stock count","TETAP","VOL_OUTPUT","INV I-F","GDG_MUTU"),
    ("ASURANSI_STOK","Asuransi persediaan dan gudang","Inventory and warehouse insurance","TETAP","LUAS","ACR A","GDG_ASURANSI")]

# ======================= ENGINE E1: ARUS PERSEDIAAN =======================
ekspor_if(ET, E, {
 "PDPT_NETO":ex("JUMLAH_p(@PDPT_NETO[p,c])"), "DASAR_PIUTANG":ex("JUMLAH_p(@PDPT_NETO[p,c])"),
 "PDPT_SAMPINGAN":ex("JUMLAH_v(@PDPT_JASA[v])"), "VOL_JUAL":ex("JUMLAH_p(@VOL_JUAL_BP[p,c])"),
 "HPP":ex("JUMLAH_p(@HPP_BARANG[p]) + JUMLAH_p(@BIAYA_LAYAN[p]) + @IDLE + JUMLAH_p(@RUSAK_RETUR[p]) + JUMLAH_p(@SUSUT_RP[p]) + JUMLAH_p(@AFKIR[p]) + @PENYISIHAN_BEBAN + JUMLAH_r(@KLAIM_DITOLAK[r]) - JUMLAH_p(@INSENTIF_RP[p]) - JUMLAH_p(@KLAIM_BARANG[p]) + JUMLAH_v(@HPP_JASA[v]) + @VARIANS_GUDANG"),
 "HPP_VAR":ex("JUMLAH_p(@HPP_VAR[p]) + JUMLAH_c(@BIAYA_KIRIM[c] + @BIAYA_SALURAN[c])"), "BELI":ex("JUMLAH_p(@BELI_RP[p] + @PROSES_KAP[p])"),
 "SALDO_PERSEDIAAN":ex("JUMLAH_p(@SALDO_DAGANG[p]) - JUMLAH_p(@PENYISIHAN_SALDO[p])"),
 "ASET_OPS_LAIN":ex("JUMLAH_r(@PIUTANG_PRINSIPAL[r]) + JUMLAH_r(@UM_PRINSIPAL[r])"),
 "LIAB_OPS_LAIN":ex("@SALDO_PEMBIAYAAN"), "PL_LAIN":ex("L1.0.NOL"),
 "UPAH_VARIABEL":ex("@UPAH_VARIABEL"), "HC_BUTUH":ex("JUMLAH_s(@HC_AKTIVITAS[s])"), "HC_HARIAN":ex("@HC_HARIAN"),
 "OVH_TUNAI":ex("@POOL_TUNAI"),
 "BEBAN_JUAL_ENGINE":ex("JUMLAH_c(@BIAYA_KIRIM[c] + @BIAYA_SALURAN[c] + @BEBAN_JUAL_LAIN[c]) + JUMLAH_p(@BEBAN_GARANSI[p])")})

R(ET, f"{E}.IF_BEBAN_KEUANGAN", 0, "Ekspor: beban keuangan dari engine", "Export: engine finance cost", "Rp", "RUMUS", "SUBTOTAL", ex("@BUNGA_PEMBIAYAAN"), fsli="Antarmuka",
  cat="Bunga pembiayaan persediaan masuk beban keuangan, bukan IF_PL_LAIN dan bukan IF_HPP")

# ---- dimensi ----
e("AKTIVITAS",2,"Aktivitas gudang dan toko","Warehouse and store activity","daftar","DIMENSI","TEKS",dim="s",langkah="INV I-C",cat="terima; simpan; ambil dan kemas; muat dan kirim; retur. Urutan anggota = urutan arus barang")
e("PRODUK",3,"Produk, SKU, atau kategori barang dagang","Product, SKU, or merchandise category","daftar","DIMENSI","TEKS",dim="p",langkah="INV I-B")
e("KANAL",3,"Kanal atau pelanggan","Channel or customer","daftar","DIMENSI","TEKS",dim="c",langkah="R2C R-A")
e("PRINSIPAL",5,"Prinsipal atau pemasok","Principal or supplier","daftar","DIMENSI","TEKS",dim="r",langkah="P2P B")
e("LAYANAN",3,"Lini jasa pendukung","Support service line","daftar","DIMENSI","TEKS",dim="v",langkah="R2C R-B")
e("POOL",4,"Pool biaya gudang dan layan","Warehouse and service cost pool","daftar","DIMENSI","TEKS",dim="g",langkah="FA FA-D")

# ---- 2 kapasitas dan aktivitas ----
e("LINI",2,"Jumlah lini atau titik kerja per aktivitas","Lines or work points per activity","lini","ASUMSI","KUANTITAS",dim="s",langkah="INV I-C")
e("KAP_JAM",2,"Kapasitas per jam per lini","Rated capacity per line-hour","unit/jam","ASUMSI","TARIF",dim="s",langkah="INV I-C",src="Catatan produktivitas gudang")
e("JAM_SHIFT",2,"Jam efektif per shift","Effective hours per shift","jam","ASUMSI","KUANTITAS",dim="s",langkah="PAY P-B")
e("SHIFT",2,"Shift per hari","Shifts per day","shift","ASUMSI","KUANTITAS",dim="s",langkah="PAY P-B")
e("HENTI_PCT",2,"Waktu henti dan antrean","Downtime and queueing","%","ASUMSI","TARIF",dim="s",langkah="INV I-C")
e("JAM_TERSEDIA",2,"Jam kerja lini tersedia","Available line hours","jam","RUMUS","KUANTITAS","L1.1.HARI_KERJA * @SHIFT[s] * @JAM_SHIFT[s] * @LINI[s] * (L1.0.SATU - @HENTI_PCT[s])",dim="s")
e("KAP_BULAN",2,"Kapasitas aktivitas per bulan","Monthly activity capacity","unit","RUMUS","KUANTITAS","@JAM_TERSEDIA[s] * @KAP_JAM[s]",dim="s")
e("BOBOT_MASUK",2,"Porsi arus masuk yang melewati aktivitas","Inbound flow share through activity","%","ASUMSI","TARIF",dim="s",langkah="INV I-A",cat="Diisi pada aktivitas yang menangani barang masuk")
e("BOBOT_KELUAR",2,"Porsi arus keluar yang melewati aktivitas","Outbound flow share through activity","%","ASUMSI","TARIF",dim="s",langkah="INV I-D",cat="Diisi pada aktivitas yang menangani barang keluar")
e("BOBOT_RETUR",2,"Porsi arus retur yang melewati aktivitas","Return flow share through activity","%","ASUMSI","TARIF",dim="s",langkah="INV I-E",cat="Diisi pada aktivitas yang menangani retur")
e("UNIT_AKTIVITAS",2,"Unit ditangani per aktivitas","Units handled per activity","unit","RUMUS","KUANTITAS","@BELI_UNIT[p] * @BOBOT_MASUK[s] + @VOL_JUAL_P[p] * @BOBOT_KELUAR[s] + @UNIT_RETUR[p] * @BOBOT_RETUR[s]",dim="p,s",cat="Arus masuk, keluar, dan retur dibobot per aktivitas")
e("CEK_KAP_UNIT",2,"Cek kapasitas unit per aktivitas","Unit capacity check","unit","CEK","MEMO","MIN(L1.0.NOL, @KAP_BULAN[s] - JUMLAH_p(@UNIT_AKTIVITAS[p,s]))",dim="s",cat="Negatif berarti arus melebihi kapasitas aktivitas")
e("JAM_MESIN_UNIT",2,"Jam alat angkut dan peralatan per unit","Equipment hours per unit","jam/unit","ASUMSI","TARIF",dim="p,s",langkah="INV I-C")
e("JAM_MESIN",2,"Jam alat dibutuhkan","Equipment hours required","jam","RUMUS","KUANTITAS","JUMLAH_p(@UNIT_AKTIVITAS[p,s] * @JAM_MESIN_UNIT[p,s])",dim="s")
e("JAM_MESIN_P",2,"Jam alat per produk","Equipment hours by product","jam","RUMUS","KUANTITAS","JUMLAH_s(@UNIT_AKTIVITAS[p,s] * @JAM_MESIN_UNIT[p,s])",dim="p")
e("UTILISASI",2,"Utilisasi aktivitas (tertinggi dari jam alat, kapasitas unit, dan jam orang)","Activity utilisation (highest of equipment hours, unit capacity, and labour hours)","%","RUMUS","TARIF","MAKS(@JAM_MESIN[s] / @JAM_TERSEDIA[s], JUMLAH_p(@UNIT_AKTIVITAS[p,s]) / @KAP_BULAN[s], @JAM_ORANG[s] / @JAM_ORANG_TERSEDIA[s])",dim="s")
e("UTIL_PENENTU",2,"Utilisasi aktivitas penentu","Bottleneck utilisation","%","RUMUS","TARIF","MAKS_s(@UTILISASI[s])")
e("PENENTU",2,"Aktivitas penentu","Bottleneck activity","teks","RUMUS","TEKS","ARGMAKS_s(@UTILISASI[s])")
e("CEK_KAP",2,"Cek kapasitas jam alat","Equipment hours check","jam","CEK","MEMO","MIN(L1.0.NOL, @JAM_TERSEDIA[s] - @JAM_MESIN[s])",dim="s",cat="Negatif berarti arus melebihi jam tersedia")
e("ORANG_PER_LINI",2,"Operator per lini per shift","Operators per line-shift","orang","ASUMSI","KUANTITAS",dim="s",langkah="INV I-C; PAY P-A")
e("HC_AKTIVITAS",2,"Kebutuhan operator per aktivitas","Operator requirement per activity","orang","RUMUS","KUANTITAS","@ORANG_PER_LINI[s] * @LINI[s] * @SHIFT[s]",dim="s")
e("HC_HARIAN",2,"Pekerja harian dan borongan","Daily and piece workers","orang","ASUMSI","KUANTITAS",langkah="PAY P-C")
e("JAM_ORANG_UNIT",2,"Jam orang per unit ditangani","Labour hours per unit handled","jam/unit","ASUMSI","TARIF",dim="p,s",langkah="INV I-C; PAY P-B")
e("JAM_ORANG",2,"Jam orang dibutuhkan","Labour hours required","jam","RUMUS","KUANTITAS","JUMLAH_p(@UNIT_AKTIVITAS[p,s] * @JAM_ORANG_UNIT[p,s])",dim="s")
e("JAM_ORANG_P",2,"Jam orang per produk","Labour hours by product","jam","RUMUS","KUANTITAS","JUMLAH_s(@UNIT_AKTIVITAS[p,s] * @JAM_ORANG_UNIT[p,s])",dim="p")
e("JAM_ORANG_TERSEDIA",2,"Jam orang tersedia","Labour hours available","jam","RUMUS","KUANTITAS","@HC_AKTIVITAS[s] * @JAM_SHIFT[s] * L1.1.HARI_KERJA",dim="s")
e("CEK_JAM_ORANG",2,"Cek jam orang","Labour hours check","jam","CEK","MEMO","MIN(L1.0.NOL, @JAM_ORANG_TERSEDIA[s] - @JAM_ORANG[s])",dim="s")
e("RUANG_UNIT",2,"Ruang simpan per unit","Storage space per unit","ruang/unit","ASUMSI","TARIF",dim="p",langkah="INV I-C")
e("KAP_RUANG",2,"Kapasitas ruang simpan","Storage space capacity","ruang","ASUMSI","KUANTITAS",langkah="INV I-C",cat="Luas atau volume rak terpasang, dalam satuan yang sama dengan ruang per unit")
e("RUANG_PAKAI",2,"Ruang simpan terpakai","Storage space used","ruang","RUMUS","KUANTITAS","@STOK_UNIT[p] * @RUANG_UNIT[p]",dim="p")
e("UTIL_RUANG",2,"Utilisasi ruang simpan","Storage utilisation","%","RUMUS","TARIF","JUMLAH_p(@RUANG_PAKAI[p]) / @KAP_RUANG")
e("CEK_KAP_RUANG",2,"Cek kapasitas ruang simpan","Storage capacity check","ruang","CEK","MEMO","MIN(L1.0.NOL, @KAP_RUANG - JUMLAH_p(@RUANG_PAKAI[p]))",cat="Negatif berarti stok melebihi ruang simpan")

# ---- 3 volume, harga, pendapatan ----
e("VOL_PESAN",3,"Permintaan atau pesanan pelanggan","Customer demand or orders","unit","ASUMSI","KUANTITAS",dim="p,c",langkah="R2C R-C",src="Pesanan penjualan",cat="Rata-rata aktual dikali pola musiman; target pelanggan bila ada kontrak")
e("PEMENUHAN",3,"Tingkat pemenuhan pesanan","Order fill rate","%","ASUMSI","TARIF",dim="p,c",langkah="INV I-D")
e("VOL_JUAL",3,"Volume penjualan terpenuhi","Fulfilled sales volume","unit","RUMUS","KUANTITAS","@VOL_PESAN[p,c] * @PEMENUHAN[p,c]",dim="p,c")
e("VOL_JUAL_BP",3,"Volume penjualan setelah skenario","Sales volume after scenario","unit","RUMUS","KUANTITAS","@VOL_JUAL[p,c] * (L1.0.SATU + L1.17.SKEN_VOL)",dim="p,c")
e("HARGA",3,"Harga jual daftar","List price","Rp/unit","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B",src="Daftar harga")
e("HARGA_BP",3,"Harga setelah skenario","Price after scenario","Rp/unit","RUMUS","TARIF","@HARGA[p,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="p,c")
e("PDPT_KOTOR",3,"Pendapatan kotor","Gross revenue","Rp","RUMUS","ARUS","@VOL_JUAL_BP[p,c] * @HARGA_BP[p,c]",dim="p,c",fsli="Pendapatan – kotor",akun="PENJ_DAGANG")
e("DISKON_PCT",3,"Diskon pelanggan dan markdown","Customer discount and markdown","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B")
e("DISKON",3,"Potongan penjualan","Sales discounts","Rp","RUMUS","ARUS","@PDPT_KOTOR[p,c] * @DISKON_PCT[p,c]",dim="p,c",fsli="Pendapatan – potongan",akun="POTONGAN")
e("PROMO_PCT",3,"Promo dan rafaksi ditanggung peritel","Promotion and rebate borne by seller","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B")
e("PROMO",3,"Promo dan rafaksi","Promotions and rebates","Rp","RUMUS","ARUS","(@PDPT_KOTOR[p,c] - @DISKON[p,c]) * @PROMO_PCT[p,c]",dim="p,c",fsli="Pendapatan – promo dan rafaksi",akun="PROMO_RAFAKSI")
e("RETUR_PCT",3,"Retur penjualan","Sales return rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
e("RETUR",3,"Retur penjualan","Sales returns","Rp","RUMUS","ARUS","(@PDPT_KOTOR[p,c] - @DISKON[p,c] - @PROMO[p,c]) * @RETUR_PCT[p,c]",dim="p,c",fsli="Pendapatan – retur",akun="RETUR")
e("PDPT_NETO",3,"Pendapatan bersih","Net revenue","Rp","RUMUS","SUBTOTAL","@PDPT_KOTOR[p,c] - @DISKON[p,c] - @PROMO[p,c] - @RETUR[p,c]",dim="p,c",fsli="Pendapatan")
e("VOL_JUAL_P",3,"Unit terjual per produk","Units sold by product","unit","RUMUS","KUANTITAS","JUMLAH_c(@VOL_JUAL_BP[p,c])",dim="p")
e("HARGA_NETO",3,"Harga bersih per unit","Net price per unit","Rp/unit","RUMUS","TARIF","JUMLAH_c(@PDPT_NETO[p,c]) / @VOL_JUAL_P[p]",dim="p")
e("CEK_PEMENUHAN",3,"Cek penjualan tidak melebihi pesanan","Fulfilment check","unit","CEK","MEMO","MIN(L1.0.NOL, @VOL_PESAN[p,c] - @VOL_JUAL[p,c])",dim="p,c",cat="Negatif berarti penjualan melebihi pesanan")
e("PDPT_HILANG",3,"Penjualan hilang karena pesanan tak terpenuhi","Lost sales from unfilled orders","Rp","RUMUS","MEMO","JUMLAH_c((@VOL_PESAN[p,c] - @VOL_JUAL[p,c]) * @HARGA_BP[p,c])",dim="p",fsli="Analisis")
e("UNIT_RETUR",3,"Unit retur dari pelanggan","Units returned by customers","unit","RUMUS","KUANTITAS","JUMLAH_c(@VOL_JUAL_BP[p,c] * @RETUR_PCT[p,c])",dim="p")
e("LAYAK_PCT",3,"Porsi retur layak jual kembali","Resaleable share of returns","%","ASUMSI","TARIF",dim="p",langkah="INV I-E")
e("UNIT_RETUR_LAYAK",3,"Unit retur layak kembali ke stok","Returned units back to stock","unit","RUMUS","KUANTITAS","@UNIT_RETUR[p] * @LAYAK_PCT[p]",dim="p")
e("UNIT_RETUR_RUSAK",3,"Unit retur rusak","Damaged returned units","unit","RUMUS","KUANTITAS","@UNIT_RETUR[p] - @UNIT_RETUR_LAYAK[p]",dim="p")

# jasa pendukung
e("VOL_JASA",3,"Volume jasa pendukung","Support service volume","unit jasa","ASUMSI","KUANTITAS",dim="v",langkah="R2C R-C",cat="Jam servis, tiket, atau pemasangan; kosong bila tidak ada jasa")
e("TARIF_JASA",3,"Tarif jasa per unit jasa","Service rate per service unit","Rp/unit jasa","ASUMSI","TARIF",dim="v",langkah="R2C R-B")
e("PDPT_JASA",3,"Pendapatan jasa pendukung","Support service revenue","Rp","RUMUS","ARUS","@VOL_JASA[v] * @TARIF_JASA[v] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="v",fsli="Pendapatan – jasa pendukung",akun="PDPT_JASA")
e("BIAYA_JASA_UNIT",3,"Biaya langsung per unit jasa","Direct cost per service unit","Rp/unit jasa","ASUMSI","TARIF",dim="v",sifat="VAR",langkah="PAY P-D",cat="Upah teknisi dan bahan non-stok")
e("HPP_JASA",3,"Beban pokok jasa pendukung","Cost of support services","Rp","RUMUS","ARUS","@VOL_JASA[v] * @BIAYA_JASA_UNIT[v] * L1.1.IDX_INFL",dim="v",sifat="VAR",fsli="Beban pokok – jasa pendukung",akun="HPP_JASA")

# ---- biaya saluran, garansi, pengiriman ----
e("KOMISI_SALURAN_PCT",3,"Biaya saluran dan metode bayar","Channel and payment-method fee rate","%","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="R2C R-F",cat="Jalur tunggal: komisi marketplace, biaya kartu, dan komisi tenaga jual dihitung di engine ini; L1.8.KOMISI_PCT harus kosong agar tidak ganda. Biaya ini masuk analisis biaya variabel lewat IF_HPP_VAR")
e("BIAYA_SALURAN",3,"Beban biaya saluran","Channel fee expense","Rp","RUMUS","ARUS","JUMLAH_p(@PDPT_NETO[p,c]) * @KOMISI_SALURAN_PCT[c]",dim="c",sifat="VAR",fsli="Beban penjualan – biaya saluran",akun="BIAYA_SALURAN")
e("BEBAN_JUAL_LAIN",3,"Beban penjualan khusus","Engine-specific selling expense","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-E",fsli="Beban penjualan",akun="JUAL_KHUSUS",cat="Diisi lapis khusus bila ada; hanya sejenis uang per paket (bukan gaji, bukan listrik). Gaji orang lewat L1.9, listrik lewat pool gudang")
e("GARANSI_PCT",3,"Beban garansi dan servis terhadap pendapatan","Warranty and service cost rate","%","ASUMSI","TARIF",dim="p",sifat="VAR",langkah="ACR F")
e("BEBAN_GARANSI",3,"Beban garansi dan servis","Warranty and service expense","Rp","RUMUS","ARUS","JUMLAH_c(@PDPT_NETO[p,c]) * @GARANSI_PCT[p]",dim="p",sifat="VAR",fsli="Beban penjualan – garansi",akun="BEBAN_GARANSI")
e("UKURAN_DROP",3,"Unit per titik antar","Units per drop","unit/drop","ASUMSI","TARIF",dim="c",langkah="R2C R-E")
e("UNIT_KANAL",3,"Unit terkirim per kanal","Units delivered by channel","unit","RUMUS","KUANTITAS","JUMLAH_p(@VOL_JUAL_BP[p,c])",dim="c")
e("DROP",3,"Titik antar per bulan","Drops per month","drop","RUMUS","KUANTITAS","@UNIT_KANAL[c] / @UKURAN_DROP[c]",dim="c")
e("PORSI_SENDIRI",3,"Porsi pengiriman dengan armada sendiri","Share delivered by own fleet","%","ASUMSI","TARIF",dim="c",langkah="R2C R-E")
e("DROP_TRIP",3,"Titik antar per trip","Drops per trip","drop/trip","ASUMSI","TARIF",dim="c",langkah="R2C R-E")
e("TRIP",3,"Trip armada sendiri","Own-fleet trips","trip","RUMUS","KUANTITAS","MAKS(@DROP[c] * @PORSI_SENDIRI[c] / @DROP_TRIP[c], @UNIT_KANAL[c] * @PORSI_SENDIRI[c] / @KAP_MUAT[c])",dim="c",cat="Trip menurut titik antar atau menurut muatan, mana yang lebih banyak")
e("KM_TRIP",3,"Jarak per trip","Distance per trip","km/trip","ASUMSI","TARIF",dim="c",langkah="R2C R-E")
e("KM",3,"Jarak tempuh","Distance driven","km","RUMUS","KUANTITAS","@TRIP[c] * @KM_TRIP[c]",dim="c")
e("LITER_KM",3,"BBM per km","Fuel per km","liter/km","ASUMSI","TARIF",dim="c",langkah="R2C R-E",src="Log BBM kendaraan")
e("HARGA_BBM",3,"Harga BBM","Fuel price","Rp/liter","ASUMSI","TARIF",langkah="P2P C")
e("BIAYA_BBM",3,"Beban BBM armada","Fleet fuel expense","Rp","RUMUS","ARUS","@KM[c] * @LITER_KM[c] * @HARGA_BBM * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_ENERGI)",dim="c",sifat="VAR",fsli="Beban penjualan – pengiriman",akun="KIRIM_BBM")
e("PERAWATAN_KM",3,"Perawatan dan ban per km","Maintenance and tyres per km","Rp/km","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="FA FA-E")
e("BIAYA_PERAWATAN",3,"Beban perawatan armada","Fleet maintenance expense","Rp","RUMUS","ARUS","@KM[c] * @PERAWATAN_KM[c] * L1.1.IDX_INFL",dim="c",sifat="VAR",fsli="Beban penjualan – pengiriman",akun="KIRIM_PERAWATAN")
e("TOL_TRIP",3,"Biaya trip lain per trip (tol, parkir, retribusi)","Other trip cost per trip (tolls, parking, levies)","Rp/trip","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="EXP E-B")
e("BIAYA_TOL",3,"Beban biaya trip lain","Other trip cost expense","Rp","RUMUS","ARUS","@TRIP[c] * @TOL_TRIP[c]",dim="c",sifat="VAR",fsli="Beban penjualan – pengiriman",akun="KIRIM_TOL")
e("TARIF_ANGKUT",3,"Tarif jasa angkut per unit","Third-party freight rate per unit","Rp/unit","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="P2P C")
e("BIAYA_ANGKUT",3,"Beban jasa angkut pihak ketiga","Third-party freight expense","Rp","RUMUS","ARUS","@UNIT_KANAL[c] * (L1.0.SATU - @PORSI_SENDIRI[c]) * @TARIF_ANGKUT[c]",dim="c",sifat="VAR",fsli="Beban penjualan – jasa angkut",akun="KIRIM_JASA")
e("BIAYA_KIRIM",3,"Biaya pengiriman","Delivery cost","Rp","RUMUS","SUBTOTAL","@BIAYA_BBM[c] + @BIAYA_PERAWATAN[c] + @BIAYA_TOL[c] + @BIAYA_ANGKUT[c]",dim="c",fsli="Beban penjualan – pengiriman",cat="Jalur tunggal: biaya kirim dihitung di engine ini; L1.8.KIRIM_UNIT harus kosong agar tidak ganda. Biaya ini masuk analisis biaya variabel lewat IF_HPP_VAR. Gaji dan upah awak tidak di sini: lewat jam orang aktivitas muat dan kirim dengan tarif L1.9, atau headcount L1.9")
e("KIRIM_UNIT",3,"Biaya kirim per unit","Delivery cost per unit","Rp/unit","RUMUS","TARIF","@BIAYA_KIRIM[c] / @UNIT_KANAL[c]",dim="c")
e("KAP_MUAT",3,"Kapasitas muatan per trip","Load capacity per trip","unit/trip","ASUMSI","TARIF",dim="c",langkah="R2C R-E")
e("MUATAN_TRIP",3,"Muatan rata-rata per trip","Average load per trip","unit/trip","RUMUS","TARIF","@DROP_TRIP[c] * @UKURAN_DROP[c]",dim="c")
e("CEK_MUATAN",3,"Cek muatan tidak melebihi kapasitas kendaraan","Vehicle load check","unit/trip","CEK","MEMO","MIN(L1.0.NOL, @KAP_MUAT[c] - @MUATAN_TRIP[c])",dim="c",cat="Negatif berarti muatan rencana melebihi kapasitas")

# ---- 4 pool biaya gudang dan layan ----
e("POOL_SDM_TL",4,"Upah tidak langsung gudang","Indirect warehouse labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Biaya gudang dan layan")
e("POOL_STAF",4,"Gaji staf gudang dan toko","Warehouse and store staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Biaya gudang dan layan")
e("POOL_PENY",4,"Penyusutan gudang, toko, dan armada","Warehouse, store, and fleet depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="JAM_MESIN",langkah="FA FA-D",fsli="Biaya gudang dan layan")
for k,n,en,sf,bs,lk,ak in POOLS_E1:
    e(f"POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    f="@POOL_"+k+"_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="LISTRIK" else "")
    e(f"POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f,sifat=sf,basis=bs,langkah=lk,fsli="Biaya gudang dan layan",akun=ak)
pool_ids=["SDM_TL","STAF","PENY"]+[k for k,*_ in POOLS_E1]
e("POOL_NILAI",4,"Nilai pool","Pool value","Rp","RUMUS","SUBTOTAL","SUSUN_g("+", ".join("@POOL_"+k for k in pool_ids)+")",dim="g",fsli="Biaya gudang dan layan",cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
e("POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","RUMUS","SUBTOTAL"," + ".join("@POOL_"+k for k,*_ in POOLS_E1),fsli="Biaya gudang dan layan")
e("POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","ASUMSI","TARIF",dim="g",langkah="FA FA-D",cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap jam alat untuk SEMI")
e("POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","RUMUS","SUBTOTAL","@POOL_NILAI[g] * @POOL_VAR_PCT[g]",dim="g",fsli="Biaya gudang dan layan")
e("POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","RUMUS","SUBTOTAL","@POOL_NILAI[g] - @POOL_VAR[g]",dim="g",fsli="Biaya gudang dan layan")
e("KAP_NORMAL",4,"Utilisasi kapasitas normal","Normal capacity utilisation","%","ASUMSI","TARIF",langkah="INV I-C",cat="Dasar pembebanan biaya tetap gudang ke produk")
e("FAKTOR_SERAP",4,"Faktor serap biaya tetap","Fixed cost absorption factor","x","RUMUS","TARIF","MIN(L1.0.SATU, MAKS(@UTIL_PENENTU, @UTIL_RUANG) / @KAP_NORMAL)",cat="Utilisasi aktivitas atau ruang simpan, mana yang lebih tinggi")
e("TETAP_DISERAP",4,"Biaya tetap diserap produk","Fixed cost absorbed","Rp","RUMUS","SUBTOTAL","@POOL_TETAP[g] * @FAKTOR_SERAP",dim="g",fsli="Biaya gudang dan layan")
e("IDLE",4,"Beban kapasitas gudang menganggur","Idle warehouse capacity cost","Rp","RUMUS","ARUS","JUMLAH_g(@POOL_TETAP[g]) - JUMLAH_g(@TETAP_DISERAP[g])",sifat="TETAP",fsli="Beban pokok – kapasitas menganggur",akun="IDLE",cat="Langsung ke beban pokok, tidak dibebankan ke produk")
e("LUAS_PRODUK",4,"Luas area per produk","Floor area by product","m²","ASUMSI","KUANTITAS",dim="p",langkah="INV I-C")
e("DRIVER_PRODUK",4,"Driver alokasi per produk","Allocation driver by product","sesuai basis","RUMUS","KUANTITAS","PILIH_BASIS(@POOL_NILAI[g], @JAM_ORANG_P[p], @JAM_MESIN_P[p], @VOL_JUAL_P[p], @LUAS_PRODUK[p])",dim="g,p",cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
e("ALOKASI",4,"Alokasi pool ke produk","Pool allocated to product","Rp","RUMUS","SUBTOTAL","(@POOL_VAR[g] + @TETAP_DISERAP[g]) * @DRIVER_PRODUK[g,p] / JUMLAH_p(@DRIVER_PRODUK[g,p])",dim="g,p",fsli="Biaya gudang dan layan")
e("OVH_PRODUK",4,"Biaya gudang per produk","Warehouse cost by product","Rp","RUMUS","SUBTOTAL","JUMLAH_g(@ALOKASI[g,p])",dim="p",fsli="Biaya gudang dan layan")
e("OVH_VAR_PRODUK",4,"Biaya gudang variabel per produk","Variable warehouse cost by product","Rp","RUMUS","SUBTOTAL","JUMLAH_g(@POOL_VAR[g] * @DRIVER_PRODUK[g,p] / JUMLAH_p(@DRIVER_PRODUK[g,p]))",dim="p",fsli="Biaya gudang dan layan")
for k,n,en,sf,bs,lk,ak_ in POOLS_E1:
    e(f"GL_{k}",4,f"{n} menurut GL",f"{en} per GL","Rp","AKTUAL","ARUS",fsli="Biaya gudang dan layan",akun=ak_,src="Neraca saldo",cat="Pembanding aktual akun "+ak_+"; hanya bulan AKTUAL")
e("VARIANS_GUDANG",4,"Varians biaya gudang dan layan tunai","Cash warehouse and service cost variance","Rp","RUMUS","ARUS","JIKA(SAMA(L1.1.STATUS, AKTUAL), "+" + ".join("@GL_"+k for k,*_ in POOLS_E1)+" - @POOL_TUNAI, L1.0.NOL)",fsli="Beban pokok – varians biaya gudang",akun="VARIANS_GUDANG",cat="Hanya bulan AKTUAL; membandingkan akun GDG_* menurut GL dengan pool tunai model. SDM dan penyusutan dicatat di akun lapis umum")
e("CEK_ALOKASI",4,"Cek alokasi habis","Allocation check","Rp","CEK","MEMO","JUMLAH_g(@POOL_NILAI[g]) - JUMLAH_p(@OVH_PRODUK[p]) - @IDLE")
e("UPAH_PRODUK",4,"Upah layan langsung per produk","Direct handling labour by product","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=LANGSUNG] * @JAM_ORANG_P[p] / JUMLAH_p(@JAM_ORANG_P[p])",dim="p",fsli="Biaya gudang dan layan")
e("UPAH_VAR_PRODUK",4,"Upah variabel per produk","Variable labour by product","Rp","RUMUS","SUBTOTAL","L1.9.UPAH_HARIAN[k=LANGSUNG] * @JAM_ORANG_P[p] / JUMLAH_p(@JAM_ORANG_P[p])",dim="p",fsli="Biaya gudang dan layan")
e("BIAYA_LAYAN",4,"Biaya gudang dan layan per produk","Warehouse and service cost by product","Rp","RUMUS","SUBTOTAL","@UPAH_PRODUK[p] + @OVH_PRODUK[p]",dim="p",fsli="Beban pokok – biaya gudang dan layan",cat="Pembebanan fungsional ke beban pokok; tanpa akun sendiri karena akunnya sudah di pool (GDG_*) dan SDM (L1.9)")
e("BASIS_UPAH",4,"Basis upah aktivitas","Activity pay basis","teks","ASUMSI","TEKS",dim="s",langkah="PAY P-C",cat="JAM, BORONG, atau BULANAN")
e("TARIF_BORONG",4,"Tarif borongan per unit ditangani","Piece rate per unit handled","Rp/unit","ASUMSI","TARIF",dim="s",langkah="PAY P-C")
e("UPAH_VARIABEL",4,"Upah harian dan borongan","Daily and piece wages","Rp","RUMUS","SUBTOTAL",
  "(JUMLAH_s(@JAM_ORANG[s: @BASIS_UPAH=JAM]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s(JUMLAH_p(@UNIT_AKTIVITAS[p,s: @BASIS_UPAH=BORONG]) * @TARIF_BORONG[s])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",
  sifat="VAR",fsli="Gaji dan upah – upah harian",cat="Aktivitas BULANAN dibayar lewat L1.9.GAJI_BULANAN, tidak dihitung di sini")

# ---- 5 pembelian dan prinsipal ----
e("PORSI_PRINSIPAL",5,"Porsi pembelian produk dari prinsipal","Share of product purchased from principal","%","ASUMSI","TARIF",dim="p,r",langkah="P2P C")
e("LEAD_TIME",5,"Waktu tunggu pesanan","Order lead time","hari","ASUMSI","KUANTITAS",dim="p",langkah="P2P D")
e("SIKLUS_PESAN",5,"Siklus pemesanan","Order cycle","hari","ASUMSI","KUANTITAS",dim="p",langkah="P2P A")
e("PENGAMAN",5,"Hari stok pengaman","Safety stock days","hari","ASUMSI","KUANTITAS",dim="p",langkah="P2P A")
e("STOK_TARGET",5,"Stok target akhir bulan","Target closing stock","unit","RUMUS","KUANTITAS","BERIKUT(@VOL_JUAL_P[p]) * (@LEAD_TIME[p] + @SIKLUS_PESAN[p] + @PENGAMAN[p]) / L1.1.HARI_KAL",dim="p")
e("TITIK_PESAN",5,"Titik pesan ulang","Reorder point","unit","RUMUS","KUANTITAS","@VOL_JUAL_P[p] * (@LEAD_TIME[p] + @PENGAMAN[p]) / L1.1.HARI_KAL",dim="p")
e("SUSUT_PCT",6,"Susut dan selisih opname","Shrinkage and count variance","%","ASUMSI","TARIF",dim="p",langkah="INV I-F",src="Berita acara opname")
e("HAPUS_PCT",6,"Persediaan dihapus karena rusak atau kedaluwarsa","Stock written off as spoiled or expired","%","ASUMSI","TARIF",dim="p",langkah="INV I-H")
e("UNIT_SUSUT",6,"Unit susut","Shrinkage units","unit","RUMUS","KUANTITAS","AWAL(@STOK_UNIT[p]) * @SUSUT_PCT[p]",dim="p")
e("UNIT_HAPUS",6,"Unit dihapus","Units written off","unit","RUMUS","KUANTITAS","AWAL(@STOK_UNIT[p]) * @HAPUS_PCT[p]",dim="p")
e("SELISIH_TERIMA_PCT",5,"Barang kurang atau rusak saat terima","Shortage or damage at receipt","%","ASUMSI","TARIF",dim="p",langkah="P2P E")
e("SUSUT_PROSES_PCT",5,"Susut penanganan sebelum masuk stok","Handling loss before stock","%","ASUMSI","TARIF",dim="p",langkah="INV I-A",cat="Susut pengeringan, sortasi, atau pemotongan; nilainya tetap di biaya persediaan")
e("FAKTOR_TERIMA",5,"Faktor unit layak per unit dibeli","Usable units per unit bought","x","RUMUS","TARIF","(L1.0.SATU - @SELISIH_TERIMA_PCT[p]) * (L1.0.SATU - @SUSUT_PROSES_PCT[p])",dim="p")
e("KEBUTUHAN",5,"Kebutuhan unit layak","Usable unit requirement","unit","RUMUS","KUANTITAS","MAKS(L1.0.NOL, @VOL_JUAL_P[p] - @UNIT_RETUR_LAYAK[p] + @UNIT_HAPUS[p] + @UNIT_SUSUT[p] + @STOK_TARGET[p] - AWAL(@STOK_UNIT[p]))",dim="p")
e("BELI_UNIT",5,"Unit dibeli","Units purchased","unit","RUMUS","KUANTITAS","@KEBUTUHAN[p] / @FAKTOR_TERIMA[p]",dim="p")
e("TERIMA_LAYAK",5,"Unit layak masuk stok","Usable units into stock","unit","RUMUS","KUANTITAS","@BELI_UNIT[p] * @FAKTOR_TERIMA[p]",dim="p")
e("UNIT_KLAIM_TERIMA",5,"Unit diklaim ke prinsipal saat terima","Units claimed at receipt","unit","RUMUS","KUANTITAS","@BELI_UNIT[p] * @SELISIH_TERIMA_PCT[p]",dim="p")
e("HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/unit","ASUMSI","TARIF",dim="p",langkah="P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
e("HARGA_USD",5,"Harga beli USD","USD purchase price","USD/unit","ASUMSI","TARIF",dim="p",langkah="P2P G")
e("BEA_PCT",5,"Bea masuk dan pungutan impor","Import duty and levies","%","ASUMSI","TARIF",dim="p",langkah="P2P G")
e("ONGKOS_MASUK",5,"Ongkos angkut masuk per unit","Inbound freight per unit","Rp/unit","ASUMSI","TARIF",dim="p",langkah="P2P E")
e("BIAYA_MASUK_UNIT",5,"Biaya penanganan masuk per unit","Inbound handling cost per unit","Rp/unit","ASUMSI","TARIF",dim="p",langkah="INV I-A",cat="Pengeringan, perlakuan, atau penanganan yang dikapitalisasi ke harga perolehan")
e("BIAYA_PROSES_UNIT",5,"Biaya proses per unit dibeli (energi, perlakuan) yang dikapitalisasi","Processing cost per unit bought, capitalised","Rp/unit","ASUMSI","TARIF",dim="p",langkah="INV I-A",cat="Biaya proses tunai sebelum masuk stok; dibukukan ke persediaan barang dagang lewat PROSES_KAP, lalu ke beban pokok saat terjual")
e("HARGA_BELI",5,"Harga perolehan per unit dibeli","Landed cost per unit bought","Rp/unit","RUMUS","TARIF","((@HARGA_LOKAL[p] + @HARGA_USD[p] * L1.1.KURS * (L1.0.SATU + @BEA_PCT[p])) * (L1.0.SATU + L1.17.SKEN_BAHAN)) + @ONGKOS_MASUK[p] + @BIAYA_MASUK_UNIT[p] + @BIAYA_PROSES_UNIT[p]",dim="p")
e("BELI_RP",5,"Nilai pembelian barang dagang","Merchandise purchase value","Rp","RUMUS","ARUS","@BELI_UNIT[p] * (@HARGA_BELI[p] - @BIAYA_PROSES_UNIT[p])",dim="p",langkah="P2P D",fsli="Persediaan barang dagang",akun="PERS_DAGANG")
e("PROSES_KAP",5,"Biaya proses dikapitalisasi ke persediaan","Processing cost capitalised to inventory","Rp","RUMUS","ARUS","@BELI_UNIT[p] * @BIAYA_PROSES_UNIT[p]",dim="p",fsli="Persediaan barang dagang – biaya proses",akun="PERS_DAGANG")
e("RABAT_BELI_PCT",5,"Rabat atas pembelian","Purchase rebate rate","%","ASUMSI","TARIF",dim="r",langkah="P2P C")
e("RABAT_BELI_RP",5,"Rabat pembelian pengurang persediaan","Purchase rebate reducing inventory","Rp","RUMUS","ARUS","@BELI_RP[p] * JUMLAH_r(@PORSI_PRINSIPAL[p,r] * @RABAT_BELI_PCT[r])",dim="p",fsli="Persediaan barang dagang – rabat",akun="PERS_DAGANG")
e("KLAIM_TERIMA_RP",5,"Klaim barang kurang atau rusak saat terima","Receipt shortage claim","Rp","RUMUS","ARUS","@UNIT_KLAIM_TERIMA[p] * @HARGA_BELI[p]",dim="p",fsli="Persediaan barang dagang – klaim",akun="PERS_DAGANG")
e("PP_UNIT",5,"Kompensasi penurunan harga per unit stok","Price protection per stock unit","Rp/unit","ASUMSI","TARIF",dim="p",langkah="P2P I")
e("PP_RP",5,"Kompensasi penurunan harga dari prinsipal","Price protection from principal","Rp","RUMUS","ARUS","AWAL(@STOK_UNIT[p]) * @PP_UNIT[p]",dim="p",fsli="Persediaan barang dagang – kompensasi harga",akun="PERS_DAGANG")
e("INSENTIF_UNIT",5,"Insentif prinsipal per unit terjual","Principal incentive per unit sold","Rp/unit","ASUMSI","TARIF",dim="p",langkah="P2P I")
e("INSENTIF_RP",5,"Insentif prinsipal pengurang beban pokok","Principal incentive reducing COGS","Rp","RUMUS","ARUS","@VOL_JUAL_P[p] * @INSENTIF_UNIT[p]",dim="p",fsli="Pengurang beban pokok – insentif prinsipal",akun="PENGURANG_PRINSIPAL")
e("KLAIM_RUSAK_PCT",5,"Porsi barang rusak dari retur yang dapat diklaim","Claimable share of damaged returns","%","ASUMSI","TARIF",dim="p",langkah="P2P I")
e("KLAIM_BARANG",5,"Klaim barang rusak ke prinsipal","Damaged goods claim to principal","Rp","RUMUS","ARUS","@RUSAK_RETUR[p] * @KLAIM_RUSAK_PCT[p]",dim="p",fsli="Pengurang beban pokok – klaim barang rusak",akun="PENGURANG_PRINSIPAL")
e("KLAIM_PRINSIPAL_P",5,"Klaim dan rabat prinsipal per produk","Principal claims and rebates by product","Rp","RUMUS","SUBTOTAL","@KLAIM_TERIMA_RP[p] + @KLAIM_BARANG[p] + @RABAT_BELI_RP[p] + @INSENTIF_RP[p] + @PP_RP[p]",dim="p",fsli="Piutang lain-lain – klaim dan rabat prinsipal")
e("KLAIM_TERHITUNG",5,"Klaim dan rabat terhitung per prinsipal","Principal claims and rebates accrued","Rp","RUMUS","SUBTOTAL","JUMLAH_p((@KLAIM_PRINSIPAL_P[p] - @RABAT_BELI_RP[p]) * @PORSI_PRINSIPAL[p,r]) + JUMLAH_p(@BELI_RP[p] * @PORSI_PRINSIPAL[p,r]) * @RABAT_BELI_PCT[r]",dim="r",fsli="Piutang lain-lain – klaim dan rabat prinsipal",cat="Rabat pembelian dihitung dengan tarif rabat tiap prinsipal, sehingga prinsipal tanpa rabat tidak menerima porsi rabat; klaim dan insentif lain dibagi menurut porsi pembelian")
e("TOLAK_PCT",5,"Porsi klaim ditolak prinsipal","Share of claims rejected","%","ASUMSI","TARIF",dim="r",langkah="P2P I")
e("KLAIM_DITOLAK",5,"Klaim dan rabat ditolak","Claims and rebates rejected","Rp","RUMUS","ARUS","@KLAIM_TERHITUNG[r] * @TOLAK_PCT[r]",dim="r",fsli="Beban pokok – klaim ditolak",akun="BEBAN_KLAIM_TOLAK")
e("HARI_TAGIH_KLAIM",5,"Hari tagih klaim prinsipal","Principal claim collection days","hari","ASUMSI","KUANTITAS",dim="r",langkah="P2P I")
e("PIUTANG_PRINSIPAL",5,"Piutang klaim dan rabat prinsipal","Principal claims receivable","Rp","RUMUS","SALDO","(@KLAIM_TERHITUNG[r] - @KLAIM_DITOLAK[r]) * @HARI_TAGIH_KLAIM[r] / L1.1.HARI_KAL",dim="r",fsli="Piutang lain-lain – klaim dan rabat prinsipal",akun="PIUTANG_PRINSIPAL")
e("UM_PRINSIPAL",5,"Uang muka kepada prinsipal atau penangkar","Advances to principals or growers","Rp","ASUMSI","SALDO",dim="r",langkah="P2P J",fsli="Uang muka pembelian",akun="UM_PRINSIPAL")
e("CEK_KLAIM",5,"Cek klaim terhitung habis dibagi ke prinsipal","Claim allocation check","Rp","CEK","MEMO","JUMLAH_r(@KLAIM_TERHITUNG[r]) - JUMLAH_p(@KLAIM_PRINSIPAL_P[p])",cat="Selisih berarti porsi prinsipal per produk tidak utuh")
e("PO_TERBUKA",5,"Komitmen pembelian terbuka","Open purchase commitments","Rp","RUMUS","MEMO","JUMLAH_p(@BELI_RP[p] * @LEAD_TIME[p]) / L1.1.HARI_KAL",fsli="Komitmen pembelian (memo)",cat="Di luar neraca; hanya untuk analisis")

# ---- 6 mutasi persediaan, penyisihan, unit economics ----
e("HPP_UNIT",6,"Biaya rata-rata per unit persediaan","Weighted average cost per unit","Rp/unit","RUMUS","TARIF","(AWAL(@SALDO_DAGANG[p]) + @BELI_RP[p] + @PROSES_KAP[p] - @KLAIM_TERIMA_RP[p] - @RABAT_BELI_RP[p] - @PP_RP[p]) / (AWAL(@STOK_UNIT[p]) + @TERIMA_LAYAK[p])",dim="p")
e("STOK_UNIT",6,"Stok akhir dalam unit","Closing stock units","unit","RUMUS","KUANTITAS","AWAL(@STOK_UNIT[p]) + @TERIMA_LAYAK[p] - @VOL_JUAL_P[p] + @UNIT_RETUR_LAYAK[p] - @UNIT_SUSUT[p] - @UNIT_HAPUS[p]",dim="p")
e("HPP_BARANG",6,"Beban pokok barang terjual bersih retur","COGS of net units sold","Rp","RUMUS","ARUS","(@VOL_JUAL_P[p] - @UNIT_RETUR[p]) * @HPP_UNIT[p]",dim="p",fsli="Beban pokok penjualan",akun="HPP")
e("RUSAK_RETUR",6,"Beban barang rusak dari retur","Damaged returns expense","Rp","RUMUS","ARUS","@UNIT_RETUR_RUSAK[p] * @HPP_UNIT[p]",dim="p",fsli="Beban pokok – barang rusak",akun="RUSAK_RETUR")
e("SUSUT_RP",6,"Beban susut dan selisih persediaan","Shrinkage expense","Rp","RUMUS","ARUS","@UNIT_SUSUT[p] * @HPP_UNIT[p]",dim="p",fsli="Beban pokok – susut dan selisih",akun="SUSUT_SELISIH")
e("AFKIR",6,"Penghapusan persediaan rusak atau kedaluwarsa","Inventory write-off","Rp","RUMUS","ARUS","@UNIT_HAPUS[p] * @HPP_UNIT[p]",dim="p",fsli="Beban pokok – afkir dan kedaluwarsa",akun="AFKIR")
e("SALDO_DAGANG",6,"Saldo persediaan barang dagang","Merchandise inventory","Rp","RUMUS","SALDO","AWAL(@SALDO_DAGANG[p]) + @BELI_RP[p] + @PROSES_KAP[p] - @KLAIM_TERIMA_RP[p] - @RABAT_BELI_RP[p] - @PP_RP[p] - @HPP_BARANG[p] - @RUSAK_RETUR[p] - @SUSUT_RP[p] - @AFKIR[p]",dim="p",fsli="Persediaan barang dagang",akun="PERS_DAGANG")
e("CEK_MUTASI_DAGANG",6,"Cek saldo persediaan = unit × biaya rata-rata","Inventory roll-forward check","Rp","CEK","MEMO","@SALDO_DAGANG[p] - @STOK_UNIT[p] * @HPP_UNIT[p]",dim="p")
e("USANG_PCT",6,"Porsi nilai stok usang","Obsolete share of stock value","%","ASUMSI","TARIF",dim="p",langkah="INV I-G",cat="Dari laporan umur stok")
e("NRV_POTONG_PCT",6,"Selisih biaya terhadap nilai realisasi bersih","Cost above net realisable value","%","ASUMSI","TARIF",dim="p",langkah="INV I-G")
e("PENYISIHAN_SALDO",6,"Penyisihan penurunan nilai persediaan","Inventory allowance","Rp","RUMUS","SALDO","@SALDO_DAGANG[p] * @USANG_PCT[p] * @NRV_POTONG_PCT[p]",dim="p",fsli="Penyisihan penurunan nilai persediaan",akun="PENYISIHAN_PERS")
e("PENYISIHAN_BEBAN",6,"Beban penurunan nilai persediaan","Inventory write-down expense","Rp","RUMUS","ARUS","JUMLAH_p(@PENYISIHAN_SALDO[p]) - AWAL(JUMLAH_p(@PENYISIHAN_SALDO[p]))",fsli="Beban pokok – penurunan nilai persediaan",akun="BEBAN_NRV")
e("HARI_STOK",6,"Hari stok realisasi","Realised stock days","hari","RUMUS","KUANTITAS","@STOK_UNIT[p] / @VOL_JUAL_P[p] * L1.1.HARI_KAL",dim="p")
e("HPP_VAR",6,"Bagian variabel beban pokok","Variable COGS","Rp","RUMUS","SUBTOTAL","@HPP_BARANG[p] + @UPAH_VAR_PRODUK[p] + @OVH_VAR_PRODUK[p]",dim="p",fsli="Analisis")
e("BIAYA_LAYAN_UNIT",6,"Biaya gudang dan layan per unit terjual","Warehouse cost per unit sold","Rp/unit","RUMUS","TARIF","@BIAYA_LAYAN[p] / @VOL_JUAL_P[p]",dim="p")
e("MARGIN_UNIT",6,"Laba kotor per unit","Gross profit per unit","Rp/unit","RUMUS","TARIF","@HARGA_NETO[p] - @HPP_UNIT[p]",dim="p")
e("MARGIN_PCT",6,"Margin kotor","Gross margin","%","RUMUS","TARIF","@MARGIN_UNIT[p] / @HARGA_NETO[p]",dim="p")
e("KONTRIBUSI_UNIT",6,"Kontribusi per unit setelah biaya gudang","Contribution per unit after warehouse cost","Rp/unit","RUMUS","TARIF","@MARGIN_UNIT[p] - @BIAYA_LAYAN_UNIT[p]",dim="p")
e("STOK_AKTUAL_GL",6,"Saldo persediaan menurut GL","Inventory per GL","Rp","AKTUAL","SALDO",dim="p",fsli="Persediaan barang dagang",akun="PERS_DAGANG",src="Neraca saldo dan kartu stok")
e("CEK_PERS_GL",6,"Cek persediaan model vs GL","Inventory model vs GL check","Rp","CEK","MEMO","@SALDO_DAGANG[p] - @STOK_AKTUAL_GL[p]",dim="p",cat="Hanya bulan AKTUAL")

# ---- pembiayaan stok ----
e("PORSI_DIBIAYAI",6,"Porsi persediaan dibiayai pemberi pinjaman","Share of inventory financed","%","ASUMSI","TARIF",dim="p",langkah="TRS T-E")
e("SALDO_PEMBIAYAAN",6,"Saldo pembiayaan persediaan","Inventory financing balance","Rp","RUMUS","SALDO","JUMLAH_p(@SALDO_DAGANG[p] * @PORSI_DIBIAYAI[p])",fsli="Utang pembiayaan persediaan",akun="UTANG_PEMBIAYAAN")
e("BUNGA_STOK_PCT",6,"Suku bunga tahunan pembiayaan persediaan","Annual inventory financing rate","%","ASUMSI","TARIF",langkah="TRS T-F")
e("BUNGA_PEMBIAYAAN",6,"Beban bunga pembiayaan persediaan","Inventory financing interest","Rp","RUMUS","ARUS","AWAL(@SALDO_PEMBIAYAAN) * @BUNGA_STOK_PCT / L1.0.BULAN_PER_TAHUN",fsli="Beban keuangan – bunga pembiayaan persediaan",akun="BEBAN_BUNGA_STOK",cat="Dari saldo awal bulan agar tidak sirkular")

# ======================= PENOLONG LAPIS 3 =======================
L3_KODE = []
NONKEU = {}
BELUM = {}
def mulai(kode, pref):
    CUR["T"] = "L3-" + kode; CUR["F"] = "L3." + pref
    L3_KODE.append(kode); NONKEU.setdefault(kode, {}); BELUM.setdefault(kode, {})
def dimen(nama, bag, lid, len_, dim, masuk, anggota, langkah):
    t3(nama, bag, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=langkah, cat=anggota)
def a(nama, bag, lid, len_, sat, langkah, dim="-", masuk="", ars="TARIF", sifat="", ue="", fref="", cat="", src="", fsli="", akun=""):
    t3(nama, bag, lid, len_, sat, "ASUMSI", ars, dim=dim, masuk=masuk, langkah=langkah, sifat=sifat, ue=ue, fref=fref, cat=cat, src=src, fsli=fsli, akun=akun)
def ak(nama, bag, lid, len_, sat, langkah, src, dim="-", ars="KUANTITAS", cat="", fsli="", akun="", fref="", ue=""):
    t3(nama, bag, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=langkah, src=src, cat=cat, fsli=fsli, akun=akun, fref=fref, ue=ue)
def c(nama, bag, lid, len_, sat, rumus, langkah="", dim="-", masuk="", ars=None, ue="", fref="", fsli="", cat="", sifat=""):
    if ars is None: ars = ("MEMO" if sat == "Rp" else ("KUANTITAS" if sat in ("unit","hari","kg","orang","jam","trip","drop","km") else "TARIF"))
    if sat == "Rp" and not fsli: fsli = "Analisis"
    t3(nama, bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, masuk=masuk, langkah=langkah, ue=ue, fref=fref, fsli=fsli, cat=cat, sifat=sifat)
def k(nama, bag, lid, len_, sat, rumus, tie, langkah, dim="-", cat=""):
    t3(nama, bag, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=langkah, cat=cat)

# ======================= BLOK L3 YANG DIPAKAI BERSAMA =======================
def S_(S, key, alt=""): return S.get(key, alt)
def b_dim(S, produk, kanal, prinsipal=None, aktivitas=True, layanan=None):
    dimen("PRODUK",3,"Anggota produk","Product members","p","@PRODUK",produk,S["dim"])
    dimen("KANAL",3,"Anggota kanal","Channel members","c","@KANAL",kanal,S["dim"])
    if prinsipal: dimen("PRINSIPAL",5,"Anggota prinsipal","Principal members","r","@PRINSIPAL",prinsipal,S["dim"])
    if aktivitas: dimen("AKTIVITAS",2,"Anggota aktivitas","Activity members","s","@AKTIVITAS","terima; simpan; ambil dan kemas; muat dan kirim; retur",S["dim"])
    if layanan: dimen("LAYANAN",3,"Anggota lini jasa","Service line members","v","@LAYANAN",layanan,S["dim"])
def b_stok(S, U, Fm):
    if "stok" in S:
        c("LAJU_JUAL_HARI",3,"Penjualan rata-rata per hari","Average daily sales","unit/hari","@VOL_JUAL_P[p] / L1.1.HARI_KAL",S["stok"],dim="p",ars="KUANTITAS")
        c("HARI_STOK",6,"Hari stok = stok dibagi penjualan harian","Stock days = stock over daily sales","hari","@STOK_UNIT[p] / $LAJU_JUAL_HARI[p]",S["stok"],dim="p",ue=U.get("inv",""))
    if "usulan" in S:
        c("USULAN_BELI",5,"Usulan unit beli per produk","Proposed purchase units","unit","@BELI_UNIT[p]",S["usulan"],dim="p")
        c("TITIK_PESAN_SKU",5,"Titik pesan ulang dan stok pengaman","Reorder point and safety stock","unit","@TITIK_PESAN[p]",S.get("titik",S["usulan"]),dim="p")
        a("HARI_PENGAMAN_DASAR",5,"Hari stok pengaman dasar","Base safety stock days",  "hari",S["usulan"],dim="p",ars="KUANTITAS")
        a("HARI_STOK_TAMBAH",5,"Hari stok tambahan untuk mengejar target","Extra stock days to chase target","hari",S.get("target",S["usulan"]),dim="p",ars="KUANTITAS")
        c("PENGAMAN_TOTAL",5,"Hari pengaman termasuk tambahan target","Safety days including target build-up","hari","$HARI_PENGAMAN_DASAR[p] + $HARI_STOK_TAMBAH[p]",S["usulan"]+("; "+S["target"] if "target" in S else ""),dim="p",masuk="@PENGAMAN[p]",ars="KUANTITAS")
        a("LEAD_TIME_PRINSIPAL",5,"Waktu tunggu pesanan","Order lead time","hari",S["usulan"],dim="p",masuk="@LEAD_TIME[p]",ars="KUANTITAS")
        a("SIKLUS_PESAN_SKU",5,"Siklus pesan per produk","Order cycle per product","hari",S["usulan"],dim="p",masuk="@SIKLUS_PESAN[p]",ars="KUANTITAS")
    if "target" in S:
        c("NILAI_BERSIH_TARGET",5,"Rabat tambahan dikurangi biaya modal dan risiko stok per unit","Extra rebate less carrying cost and stock risk per unit","Rp/unit",
          "@HARGA_BELI[p] * JUMLAH_r(@PORSI_PRINSIPAL[p,r] * @RABAT_BELI_PCT[r]) - @HPP_UNIT[p] * (@BUNGA_STOK_PCT / L1.0.BULAN_PER_TAHUN * $HARI_STOK_TAMBAH[p] / L1.1.HARI_KAL + @HAPUS_PCT[p])",S["target"],dim="p",cat="Positif berarti mengejar target menguntungkan setelah biaya modal dan risiko usang")
    if "po" in S:
        c("KOMITMEN_PO",5,"Komitmen pembelian belum dicatat","Uncommitted purchase orders","Rp","@PO_TERBUKA",S["po"],fsli="Komitmen pembelian (memo)",cat="Memo di luar neraca")
def b_terima(S, U, Fm):
    if "terima" in S:
        a("RUSAK_TERIMA_PCT",5,"Unit rusak saat terima","Damaged units at receipt","%",S["terima"],dim="p")
        a("KURANG_TERIMA_PCT",5,"Unit kurang saat terima","Short units at receipt","%",S["terima"],dim="p")
        c("SELISIH_TERIMA",5,"Selisih terima gabungan","Combined receipt variance","%","$RUSAK_TERIMA_PCT[p] + $KURANG_TERIMA_PCT[p]",S["terima"],dim="p",masuk="@SELISIH_TERIMA_PCT[p]")
    if "klaim_terima" in S:
        c("UNIT_KLAIM",5,"Unit diklaim saat terima","Units claimed at receipt","unit","@UNIT_KLAIM_TERIMA[p]",S["klaim_terima"],dim="p")
        c("KLAIM_TERBUKA",5,"Klaim terbuka per prinsipal","Open claims by principal","Rp","@PIUTANG_PRINSIPAL[r]",S["klaim_terima"],dim="r",fsli="Piutang lain-lain – klaim dan rabat prinsipal",fref=Fm.get("klaim_terima",""))
    if "harga_beli" in S:
        c("RABAT_PER_UNIT",5,"Rabat prinsipal per unit dibeli","Principal rebate per unit bought","Rp/unit","@RABAT_BELI_RP[p] / @BELI_UNIT[p]",S["harga_beli"],dim="p",ue=U.get("rb",""))
        c("HARGA_BELI_NETO",5,"Harga beli neto setelah rabat","Net purchase price after rebate","Rp/unit","@HARGA_BELI[p] - $RABAT_PER_UNIT[p]",S["harga_beli"],dim="p",ue=U.get("pp",""))
        c("NILAI_MASUK",5,"Nilai unit masuk persediaan","Value of units received","Rp","@TERIMA_LAYAK[p] * @HARGA_BELI[p]",S["harga_beli"],dim="p",fsli="Persediaan barang dagang",fref=Fm.get("persediaan_masuk",""),ars="MEMO")
def b_umur(S, U, Fm):
    if "umur" in S:
        a("PORSI_UMUR_LAMA",6,"Porsi nilai stok melewati batas umur","Share of stock value past age limit","%",S["umur"],dim="p",masuk="@USANG_PCT[p]")
        c("NILAI_STOK_LAMA",6,"Nilai stok melewati batas umur","Value of aged stock","Rp","@SALDO_DAGANG[p] * $PORSI_UMUR_LAMA[p]",S["umur"],dim="p",fsli="Persediaan barang dagang – stok lama",ue=U.get("lama",""))
    if "opname" in S:
        ak("STOK_OPNAME",6,"Stok fisik hasil opname","Physical count stock","unit",S["opname"],"Lembar hitung fisik",dim="p")
        k("CEK_ARUS_STOK",16,"Cek keseimbangan stok buku dan opname","Stock balance check book vs count","unit","@STOK_UNIT[p] - $STOK_OPNAME[p]",Fm["tie_stok"],S["opname"],dim="p",cat="Saldo awal + terima − kirim + retur layak − susut − rusak = stok opname; selisih = barang hilang tak tercatat")
    if "susut" in S:
        a("SELISIH_OPNAME_PCT",6,"Selisih opname terhadap stok","Count variance rate","%",S["susut"],dim="p",masuk="@SUSUT_PCT[p]")
        c("SUSUT_RUSAK_UNIT",6,"Susut dan barang rusak per unit terjual","Shrinkage and damage per unit sold","Rp/unit","(@SUSUT_RP[p] + @RUSAK_RETUR[p]) / @VOL_JUAL_P[p]",S["susut"],dim="p",ue=U.get("sh",""))
        c("NILAI_SUSUT",6,"Nilai susut, rusak, dan penghapusan","Value of shrinkage, damage, and write-off","Rp","JUMLAH_p(@SUSUT_RP[p] + @RUSAK_RETUR[p] + @AFKIR[p])",S["susut"],fsli="Beban pokok penjualan – susut, rusak, penyesuaian persediaan",fref=Fm.get("susut",""))
    if "hapus" in S:
        a("HAPUS_KADALUWARSA",6,"Persediaan dihapus karena kedaluwarsa atau rusak","Stock written off as expired or spoiled","%",S["hapus"],dim="p",masuk="@HAPUS_PCT[p]")
    if "nrv" in S:
        a("NRV_POTONGAN",6,"Selisih biaya terhadap nilai realisasi bersih","Cost above net realisable value","%",S["nrv"],dim="p",masuk="@NRV_POTONG_PCT[p]")
        c("NILAI_USANG_BERSIH",6,"Penyisihan nilai persediaan","Inventory allowance","Rp","JUMLAH_p(@PENYISIHAN_SALDO[p])",S["nrv"],fsli="Penyisihan penurunan nilai persediaan",fref=Fm.get("penyisihan",""))
def b_jual(S, U, Fm):
    if "harga" in S:
        a("HARGA_DAFTAR",3,"Harga daftar per kanal","List price by channel","Rp/unit",S["harga"],dim="p,c",masuk="@HARGA[p,c]")
        if not S.get("diskon_custom"):
            a("DISKON_PELANGGAN",3,"Diskon pelanggan per kanal","Customer discount by channel","%",S["harga"],dim="p,c",masuk="@DISKON_PCT[p,c]")
        c("HARGA_NETO_UNIT",3,"Harga jual neto per unit","Net selling price per unit","Rp/unit","@HARGA_NETO[p]",S["harga"],dim="p",ue=U.get("sp",""))
        c("PORSI_KANAL",3,"Porsi pendapatan per kanal","Revenue share by channel","%","JUMLAH_p(@PDPT_NETO[p,c]) / JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))",S["harga"],dim="c",ue=U.get("mix",""))
        c("MARGIN_KOTOR_UNIT",3,"Margin kotor per unit","Gross margin per unit","Rp/unit","@MARGIN_UNIT[p]",S["harga"],dim="p",ue=U.get("gm",""))
    if "pesanan" in S:
        a("PESANAN_BULAN",3,"Pesanan per bulan","Orders per month","pesanan",S["pesanan"],dim="c",ars="KUANTITAS")
        c("UNIT_PER_PESANAN",3,"Unit per pesanan","Units per order","unit/pesanan","@UNIT_KANAL[c] / $PESANAN_BULAN[c]",S["pesanan"]+"; "+S.get("drop",S["pesanan"]),dim="c",masuk="@UKURAN_DROP[c]")
        c("NILAI_PER_PESANAN",3,"Nilai rata-rata per pesanan","Average value per order","Rp","JUMLAH_p(@PDPT_NETO[p,c]) / $PESANAN_BULAN[c]",S["pesanan"],dim="c")
    if "tahan" in S:
        a("PORSI_TAHAN_KREDIT",3,"Porsi pesanan ditahan","Share of orders held","%",S["tahan"],dim="c")
        a("PEMENUHAN_STOK",3,"Pemenuhan dari stok","Fill rate from stock","%",S.get("fill",S["tahan"]),dim="p")
        c("PEMENUHAN_GABUNG",3,"Pemenuhan setelah pesanan tertahan","Fill rate after held orders","%","$PEMENUHAN_STOK[p] * (L1.0.SATU - $PORSI_TAHAN_KREDIT[c])",S["tahan"]+("; "+S["fill"] if "fill" in S else ""),dim="p,c",masuk="@PEMENUHAN[p,c]")
        c("PENJUALAN_TERTAHAN",3,"Penjualan tertunda karena pesanan tertahan","Sales deferred by held orders","Rp","JUMLAH_c(JUMLAH_p(@VOL_PESAN[p,c] * @HARGA_BP[p,c]) * $PORSI_TAHAN_KREDIT[c])",S["tahan"])
        c("FILL_RATE",3,"Fill rate = unit dikirim dibagi unit dipesan","Fill rate = shipped over ordered","%","@VOL_JUAL_P[p] / JUMLAH_c(@VOL_PESAN[p,c])",S.get("fill",S["tahan"]),dim="p")
    if "gudang" in S:
        c("GUDANG_UNIT",4,"Biaya gudang per unit keluar","Warehouse cost per unit out","Rp/unit","@BIAYA_LAYAN_UNIT[p]",S["gudang"],dim="p",ue=U.get("wh",""))
def b_kirim(S, U, Fm):
    if "berat" in S:
        a("BERAT_UNIT",3,"Berat per unit","Weight per unit","kg/unit",S["berat"],dim="p",ars="KUANTITAS")
        c("BERAT_RATA",3,"Berat rata-rata per unit terkirim","Average weight per unit delivered","kg/unit","JUMLAH_p($BERAT_UNIT[p] * @VOL_JUAL_BP[p,c]) / @UNIT_KANAL[c]",S["berat"],dim="c",ars="KUANTITAS")
        a("KAP_KG_ARMADA",3,"Kapasitas muat kendaraan","Vehicle load capacity","kg",S.get("drop",S["berat"]),dim="c",ars="KUANTITAS")
        c("MUAT_UNIT",3,"Kapasitas muat dalam unit","Load capacity in units","unit/trip","$KAP_KG_ARMADA[c] / $BERAT_RATA[c]",S.get("drop",S["berat"]),dim="c",masuk="@KAP_MUAT[c]")
    if "drop" in S:
        a("DROP_RUTE",3,"Titik antar per rute","Drops per route","drop/trip",S["drop"],dim="c",masuk="@DROP_TRIP[c]")
        c("DROP_SIZE",3,"Drop size = unit per titik antar","Drop size = units per drop","unit/drop","@UKURAN_DROP[c]",S["drop"],dim="c",ue=U.get("ds",""))
        c("UTIL_MUATAN",3,"Utilisasi muatan kendaraan","Vehicle load utilisation","%","@MUATAN_TRIP[c] / @KAP_MUAT[c]",S["drop"],dim="c")
    if "sendiri" in S:
        a("PORSI_ARMADA_SENDIRI",3,"Porsi pengiriman armada sendiri","Share by own fleet","%",S["sendiri"],dim="c",masuk="@PORSI_SENDIRI[c]")
    if "kirimcost" in S:
        a("KM_RUTE",3,"Jarak per rute","Distance per route","km/trip",S["kirimcost"],dim="c",masuk="@KM_TRIP[c]")
        a("BBM_KM",3,"BBM per km","Fuel per km","liter/km",S["kirimcost"],dim="c",masuk="@LITER_KM[c]")
        a("JAM_TRIP",3,"Jam awak per trip","Crew hours per trip","jam",S["kirimcost"],dim="c",ars="KUANTITAS")
        c("JAM_AWAK_UNIT",3,"Jam awak per unit dikirim","Crew hours per unit delivered","jam/unit","JUMLAH_c(@TRIP[c] * $JAM_TRIP[c]) / JUMLAH_c(@UNIT_KANAL[c])",S["kirimcost"],masuk="@JAM_ORANG_UNIT[p,s=muat dan kirim]",ars="TARIF",cat="Upah awak dibayar lewat jam orang aktivitas muat dan kirim dengan tarif L1.9, bukan lewat beban tol")
        a("TOL_PER_TRIP",3,"Tol, parkir, dan retribusi per trip","Tolls, parking, and levies per trip","Rp/trip",S["kirimcost"],dim="c",sifat="VAR",masuk="@TOL_TRIP[c]")
        c("KIRIM_PER_DROP",3,"Biaya kirim per drop","Delivery cost per drop","Rp/drop","@BIAYA_KIRIM[c] / @DROP[c]",S["kirimcost"],dim="c")
        c("KIRIM_PER_UNIT",3,"Kirim per unit = biaya per drop dibagi drop size","Delivery per unit = cost per drop over drop size","Rp/unit","$KIRIM_PER_DROP[c] / $DROP_SIZE[c]",S["kirimcost"],dim="c",ue=U.get("dl",""))
        c("BIAYA_KIRIM_TOTAL",3,"Biaya pengiriman dan jasa angkut","Delivery and freight cost","Rp","JUMLAH_c(@BIAYA_KIRIM[c])",S["kirimcost"]+("; "+S["angkut"] if "angkut" in S else ""),fsli="Beban penjualan – pengiriman dan jasa angkut",fref=Fm.get("kirim",""))
    if "angkut" in S:
        a("TARIF_KG_ANGKUT",3,"Tarif jasa angkut per kg","Third-party freight per kg","Rp/kg",S["angkut"],dim="c",sifat="VAR")
        c("TARIF_ANGKUT_UNIT",3,"Tarif jasa angkut per unit","Third-party freight per unit","Rp/unit","$TARIF_KG_ANGKUT[c] * $BERAT_RATA[c]",S["angkut"],dim="c",masuk="@TARIF_ANGKUT[c]")
def b_pod(S, U, Fm):
    if "pod" in S:
        c("VOL_TEREALISASI",3,"Volume terealisasi menurut penerimaan pelanggan","Realised volume per customer receipt","unit","@UNIT_KANAL[c]",S["pod"],dim="c",ue=U.get("vol",""))
        c("PENDAPATAN_NETO",3,"Pendapatan usaha neto setelah diskon dan retur","Net revenue after discounts and returns","Rp","JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))",S["pod"],fsli="Pendapatan usaha – penjualan barang dagang (neto)",fref=Fm.get("pendapatan",""),ars="SUBTOTAL")
        c("HPP_BARANG_TOTAL",3,"Beban pokok barang dagang","Merchandise cost of sales","Rp","JUMLAH_p(@HPP_BARANG[p])",S["pod"],fsli="Beban pokok penjualan",fref=Fm.get("hpp",""),ars="SUBTOTAL")
        c("PIUTANG_USAHA",14,"Piutang usaha","Trade receivables","Rp","JUMLAH_c(L1.14.PIUTANG[c])",S["pod"],fsli="Piutang usaha",fref=Fm.get("piutang",""),ars="SUBTOTAL")
        c("PERSEDIAAN_RP",6,"Persediaan barang dagang","Merchandise inventory","Rp","JUMLAH_p(@SALDO_DAGANG[p])",S.get("persediaan",S["pod"]),fsli="Persediaan barang dagang",fref=Fm.get("persediaan",""),ars="SUBTOTAL")
        if "tie_pod" in Fm:
            ak("UNIT_FAKTUR",3,"Unit difaktur menurut laporan penagihan","Units invoiced per billing report","unit",S["pod"],"Laporan R2C",dim="c")
            k("CEK_KIRIM_FAKTUR",16,"Cek unit kirim sama dengan unit faktur","Delivered vs invoiced units check","unit","@UNIT_KANAL[c] - $UNIT_FAKTUR[c]",Fm["tie_pod"],S["pod"],dim="c",cat="Selisih = pengiriman tanpa faktur atau pendapatan tertunda")
def b_retur(S, U, Fm, alasan=("salah kirim","rusak","kelebihan stok pelanggan")):
    if "retur" in S:
        a("RETUR_ALASAN_1",3,"Retur karena "+alasan[0],"Returns for misdelivery","%",S["retur"],dim="p,c")
        a("RETUR_ALASAN_2",3,"Retur karena "+alasan[1],"Returns for damage","%",S["retur"],dim="p,c")
        a("RETUR_ALASAN_3",3,"Retur karena "+alasan[2],"Returns for customer overstock","%",S["retur"],dim="p,c")
        c("RETUR_TOTAL",3,"Retur total menurut alasan","Total returns by reason","%","$RETUR_ALASAN_1[p,c] + $RETUR_ALASAN_2[p,c] + $RETUR_ALASAN_3[p,c]",S["retur"],dim="p,c",masuk="@RETUR_PCT[p,c]")
    if "layak" in S:
        a("LAYAK_JUAL_PCT",3,"Retur layak jual kembali","Resaleable return share","%",S["layak"],dim="p",masuk="@LAYAK_PCT[p]")
    if "returrp" in S:
        c("RETUR_RP",3,"Retur penjualan pengurang pendapatan","Sales returns deducted from revenue","Rp","JUMLAH_c(JUMLAH_p(@RETUR[p,c]))",S["returrp"],fsli="Pendapatan – retur penjualan",ars="SUBTOTAL",fref=Fm.get("retur_f",""))
    if "klaim_rusak" in S:
        a("KLAIM_RUSAK_DITERIMA",5,"Porsi barang rusak yang diklaim","Claimable share of damaged goods","%",S["klaim_rusak"],dim="p",masuk="@KLAIM_RUSAK_PCT[p]")
        c("KERUGIAN_RUSAK",5,"Kerugian barang rusak setelah klaim","Damage loss after claims","Rp","JUMLAH_p(@RUSAK_RETUR[p] - @KLAIM_BARANG[p])",S["klaim_rusak"],fsli="Beban pokok – barang rusak",ue=U.get("rugi",""))
def b_rabat(S, U, Fm):
    if "rabat" in S:
        if not S.get("rabat_custom"):
            a("CAPAI_TARGET",5,"Pencapaian target beli prinsipal","Principal purchase target achievement","%",S["rabat"],dim="r")
            a("TARIF_RABAT_TARGET",5,"Tarif rabat atas pencapaian target","Rebate rate on target achievement","%",S["rabat"],dim="r")
            c("RABAT_PCT",5,"Rabat terhitung atas pembelian","Rebate accrued on purchases","%","$CAPAI_TARGET[r] * $TARIF_RABAT_TARGET[r]",S["rabat"],dim="r",masuk="@RABAT_BELI_PCT[r]")
            a("INSENTIF_TARGET_UNIT",5,"Insentif prinsipal per unit terjual","Principal incentive per unit sold","Rp/unit",S["rabat"],dim="p",masuk="@INSENTIF_UNIT[p]")
        c("SUPPLIER_INCOME_UNIT",5,"Pendapatan dari prinsipal per unit terjual","Supplier income per unit sold","Rp/unit","(@RABAT_BELI_RP[p] + @INSENTIF_RP[p]) / @VOL_JUAL_P[p]",S["rabat"],dim="p",ue=U.get("si",""))
        c("PIUTANG_RABAT",5,"Piutang rabat dan klaim prinsipal","Principal rebate and claim receivable","Rp","JUMLAH_r(@PIUTANG_PRINSIPAL[r])",S["rabat"],fsli="Piutang lain-lain – klaim dan rabat prinsipal",fref=Fm.get("klaim",""),ars="SUBTOTAL")
    if "nilai_klaim" in S:
        c("NILAI_KLAIM",5,"Nilai klaim diajukan","Claims submitted","Rp","@KLAIM_TERHITUNG[r]",S["nilai_klaim"],dim="r",fsli="Piutang lain-lain – klaim dan rabat prinsipal",ars="SUBTOTAL")
    if "tolak" in S:
        a("KLAIM_DITOLAK_PCT",5,"Porsi klaim ditolak prinsipal","Share of claims rejected","%",S["tolak"],dim="r",masuk="@TOLAK_PCT[r]")
        c("RABAT_HILANG",5,"Rabat hilang per periode","Rebate lost in period","Rp","@KLAIM_DITOLAK[r]",S["tolak"],dim="r",fsli="Beban pokok – klaim ditolak",ars="SUBTOTAL",ue=U.get("hilang",""))
    if "tagih" in S:
        a("HARI_TAGIH",5,"Hari tagih klaim prinsipal","Principal claim collection days","hari",S["tagih"],dim="r",masuk="@HARI_TAGIH_KLAIM[r]",ars="KUANTITAS",ue=U.get("hari_klaim",""))
        ak("RABAT_DITERIMA",5,"Rabat dan klaim diterima atau dipotong","Rebates and claims received or offset","Rp",S["tagih"],"Nota kredit prinsipal",dim="r",ars="ARUS",fsli="Piutang lain-lain – klaim dan rabat prinsipal",akun="PIUTANG_PRINSIPAL")
        k("CEK_RABAT",16,"Cek rabat terhitung sama dengan rabat diterima","Rebate accrued vs received check","Rp","@KLAIM_TERHITUNG[r] - $RABAT_DITERIMA[r]",Fm["tie_rabat"],S["tagih"],dim="r",cat="Selisih = rabat hilang atau masih terbuka")
def b_pohon(S, U, Fm):
    if "cts" in U:
        c("BIAYA_LAYAN_ALL",4,"Biaya layan per unit = gudang + kirim + susut dan rusak","Service cost per unit","Rp/unit","@BIAYA_LAYAN_UNIT[p] + JUMLAH_c(@BIAYA_KIRIM[c]) / JUMLAH_c(@UNIT_KANAL[c]) + (@SUSUT_RP[p] + @RUSAK_RETUR[p] + @AFKIR[p]) / @VOL_JUAL_P[p]",S.get("cts","OP-E4.4"),dim="p",ue=U["cts"])
    if "cm" in U:
        c("KONTRIBUSI_LAYAN",3,"Kontribusi per unit setelah biaya layan","Contribution per unit after service cost","Rp/unit","@MARGIN_UNIT[p] - $BIAYA_LAYAN_ALL[p]",S.get("cm",S.get("harga","OP-E4.1")),dim="p",ue=U["cm"])
    if "wc" in U:
        c("SIKLUS_KAS",14,"Modal kerja = hari stok + hari piutang dikurangi hari utang","Cash cycle = stock + receivable − payable days","hari","JUMLAH_p(@HARI_STOK[p] * @VOL_JUAL_P[p]) / JUMLAH_p(@VOL_JUAL_P[p]) + L1.14.DSO[c] - L1.14.DPO_BAHAN",S.get("wc",S.get("stok","OP-E1.1")),dim="c",ue=U["wc"])

# ======================= LAPIS 3: OPS-27 DISTRIBUSI =======================
mulai("OPS-27", "OPS27")
S = dict(dim="OP-E1.1", stok="OP-E1.1; OP-E3.1", usulan="OP-E1.2", target="OP-E1.4", po="OP-E1.5", terima="OP-E2.1", klaim_terima="OP-E2.3", harga_beli="OP-E2.4; OP-E7.1",
         umur="OP-E3.1", opname="OP-E3.2", susut="OP-E3.4; OP-E6.5", nrv="OP-E3.5", harga="OP-E4.1", pesanan="OP-E4.1", tahan="OP-E4.3", fill="OP-E4.4", gudang="OP-E4.4",
         berat="OP-E4.5", drop="OP-E5.1", sendiri="OP-E5.2", kirimcost="OP-E5.3", angkut="OP-E5.4", pod="OP-E5.5", persediaan="OP-E4.5", retur="OP-E6.1", layak="OP-E6.2",
         returrp="OP-E6.4", klaim_rusak="OP-E6.5", rabat="OP-E7.1", nilai_klaim="OP-E7.2", tolak="OP-E7.4", tagih="OP-E7.5", cts="OP-E4.4; OP-E5.3", cm="OP-E4.1", wc="OP-E1.1; OP-E5.5")
U = dict(inv="inv", rb="rb", pp="pp", sh="sh", sp="sp", mix="mix", gm="gm", wh="wh", ds="ds", dl="dl", cts="cts", cm="cm", wc="wc")
Fm = dict(klaim_terima="F8", persediaan_masuk="F5", susut="F3", penyisihan="F6", kirim="F4", pendapatan="F1", hpp="F2", piutang="F7", persediaan="F5", klaim="F8",
          tie_stok="T1", tie_pod="T2", tie_rabat="T3")
b_dim(S,"barang cepat laku; barang menengah; barang lambat; barang proyek","toko dan pengecer; proyek dan kontraktor; grosir","prinsipal utama; prinsipal pendukung")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_kirim(S,U,Fm); b_pod(S,U,Fm); b_retur(S,U,Fm); b_rabat(S,U,Fm); b_pohon(S,U,Fm)
NONKEU["OPS-27"]["OP-E2.5"] = "lokasi rak per SKU tidak mengubah uang atau kuantitas; hanya data induk gudang"

# ======================= LAPIS 3: OPS-28 DISTRIBUSI BARANG KONSUMSI =======================
mulai("OPS-28", "OPS28")
S = dict(dim="OP-E1.1", stok="OP-E1.1; OP-E3.1", usulan="OP-E1.2", target="OP-E1.4", po="OP-E1.5", terima="OP-E2.1", klaim_terima="OP-E2.3", harga_beli="OP-E2.4; OP-E7.1",
         umur="OP-E3.1", opname="OP-E3.2", susut="OP-E3.4", hapus="OP-E3.5", nrv="OP-E3.5", harga="OP-E4.2", berat="OP-E5.1", drop="OP-E5.1", sendiri="OP-E5.2",
         kirimcost="OP-E5.2", pod="OP-E5.3", persediaan="OP-E5.1", retur="OP-E6.1", layak="OP-E6.2", returrp="OP-E6.4", klaim_rusak="OP-E6.4; OP-E6.5",
         rabat="OP-E7.1", nilai_klaim="OP-E7.2", tolak="OP-E7.4", tagih="OP-E7.5", cts="OP-E4.1; OP-E5.2", cm="OP-E4.2", wc="OP-E7.5")
U = dict(sp="np", mix="ch", gm="gm", pp="bp", sh="ed", ds="ds", dl="dl", cts="cts", cm="cm", wc="wc")
Fm = dict(klaim_terima="F7", persediaan_masuk="F5", susut="F3", penyisihan="F3", kirim="F4", pendapatan="F1", hpp="F2", piutang="F6", persediaan="F5", klaim="F7",
          tie_stok="T1", tie_pod="T4", tie_rabat="T2")
b_dim(S,"barang cepat laku; barang menengah; barang lambat; barang promo","toko tradisional; modern trade; grosir dan sub-distributor","prinsipal utama; prinsipal pendukung")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_kirim(S,U,Fm); b_pod(S,U,Fm); b_retur(S,U,Fm); b_rabat(S,U,Fm); b_pohon(S,U,Fm)
# kunjungan salesman dan pesanan outlet
a("OUTLET_DIKUNJUNGI",3,"Outlet dikunjungi sesuai rencana kunjungan","Outlets visited per call plan","outlet",S["dim"].replace("E1.1","E4.1"),dim="c",ars="KUANTITAS")
a("OUTLET_BELANJA",3,"Outlet berbelanja dari yang dikunjungi","Outlets that bought","outlet","OP-E4.1",dim="c",ars="KUANTITAS")
a("KARTON_PER_CALL",3,"Unit per kunjungan efektif per produk","Units per effective call by product","unit","OP-E4.2",dim="p,c",ars="KUANTITAS")
c("EFFECTIVE_CALL",3,"Effective call = outlet berbelanja dibagi dikunjungi","Effective call rate","%","$OUTLET_BELANJA[c] / $OUTLET_DIKUNJUNGI[c]","OP-E4.1",dim="c",ue="ec")
c("PESANAN_DARI_CALL",3,"Pesanan = outlet dikunjungi dikali effective call dikali unit per kunjungan","Orders = visited outlets times call rate times units per call","unit","$OUTLET_DIKUNJUNGI[c] * $EFFECTIVE_CALL[c] * $KARTON_PER_CALL[p,c]","OP-E4.1; OP-E4.2",dim="p,c",masuk="@VOL_PESAN[p,c]",ars="KUANTITAS")
a("PROMO_OUTLET",3,"Promo dan rafaksi per produk dan kanal","Promotion and rebate by product and channel","%","OP-E4.2; OP-E4.5",dim="p,c",masuk="@PROMO_PCT[p,c]")
a("JUMLAH_SALESMAN",3,"Jumlah salesman per kanal","Salesmen per channel","orang","OP-E4.1; OP-E4.6",dim="c",ars="KUANTITAS")
c("HC_SALESMAN_TOTAL",3,"Salesman seluruh kanal sebagai headcount kelompok penjualan","Total salesmen as sales-group headcount","orang","JUMLAH_c($JUMLAH_SALESMAN[c])","OP-E4.1; OP-E4.6",masuk="L1.9.HC_KHUSUS[k=JUAL]",ars="KUANTITAS",cat="Gaji salesman dihitung di L1.9 (kelompok JUAL), bukan di beban penjualan khusus engine")
c("BIAYA_SALESMAN",3,"Biaya salesman per kanal (analisis, dari L1.9)","Salesman cost by channel (analysis, from L1.9)","Rp","L1.9.BIAYA_SDM[k=JUAL] * $JUMLAH_SALESMAN[c] / $HC_SALESMAN_TOTAL","OP-E4.1",dim="c",fsli="Beban penjualan – gaji salesman",fref="F4",cat="Pembagian biaya SDM kelompok JUAL menurut jumlah salesman; tidak menambah beban")
c("SALESMAN_PER_UNIT",3,"Biaya salesman per unit","Salesman cost per unit","Rp/unit","$BIAYA_SALESMAN[c] / @UNIT_KANAL[c]","OP-E4.1; OP-E4.6",dim="c",ue="sm")
c("UNIT_PER_SALESMAN_HARI",3,"Unit per salesman per hari","Units per salesman per day","unit/hari","@UNIT_KANAL[c] / $JUMLAH_SALESMAN[c] / L1.1.HARI_KAL","OP-E4.6",dim="c",ars="KUANTITAS")
# harga beli, tidak terkirim, tingkat klaim
a("HARGA_BELI_PRINSIPAL",5,"Harga beli per unit dari prinsipal","Purchase price per unit from principal","Rp/unit","OP-E1.5; OP-E2.4",dim="p",masuk="@HARGA_LOKAL[p]")
a("TIDAK_TERKIRIM_PCT",3,"Porsi unit kembali tidak terkirim","Share of units returned undelivered","%","OP-E5.6",dim="p,c")
c("PEMENUHAN_KIRIM",3,"Pemenuhan setelah barang kembali","Fill rate after undelivered returns","%","L1.0.SATU - $TIDAK_TERKIRIM_PCT[p,c]","OP-E5.6",dim="p,c",masuk="@PEMENUHAN[p,c]")
c("TINGKAT_KLAIM",5,"Tingkat klaim berhasil = klaim diterima dibagi promo diberikan","Claim success rate","%","(@KLAIM_TERHITUNG[r] - @KLAIM_DITOLAK[r]) / @KLAIM_TERHITUNG[r]","OP-E7.4; OP-E7.5",dim="r",ue="cl")
# setoran tunai
ak("SETORAN_TUNAI",5,"Setoran tunai salesman","Salesman cash remittance","Rp","OP-E5.5","Laporan setoran harian",dim="c",ars="ARUS",fsli="Kas dan bank – setoran salesman",akun="KAS",cat="Pembanding aktual penerimaan kas; mencerminkan akun kas dan bank")
ak("PIUTANG_KARYAWAN_BUKU",5,"Penambahan piutang karyawan bulan ini menurut buku","Employee receivable increase per ledger","Rp","OP-E5.5","Buku piutang karyawan",dim="c",ars="ARUS",fsli="Piutang lain-lain – karyawan",fref="F8",akun="K1_PIUTANG_KARYAWAN",cat="Pembanding aktual mutasi piutang karyawan akibat setoran kurang")
c("FAKTUR_TUNAI",3,"Faktur tunai terkirim per kanal","Cash invoices delivered by channel","Rp","JUMLAH_p(@PDPT_NETO[p,c])","OP-E5.3",dim="c",fsli="Analisis")
k("CEK_SETORAN",16,"Cek setoran ditambah piutang karyawan sama dengan faktur tunai","Remittance plus employee receivable vs cash invoices","Rp","$FAKTUR_TUNAI[c] - ($SETORAN_TUNAI[c] + $PIUTANG_KARYAWAN_BUKU[c])","T3","OP-E5.5",dim="c",cat="Selisih = setoran kurang yang belum dicatat sebagai piutang karyawan")

# ======================= LAPIS 3: OPS-29 DISTRIBUSI FARMASI =======================
mulai("OPS-29", "OPS29")
S = dict(dim="OP-E1.1", stok="OP-E1.1; OP-E3.2", usulan="OP-E1.2", target="OP-E1.4", po="OP-E1.5", terima="OP-E2.1; OP-E2.2", klaim_terima="OP-E2.4", harga_beli="OP-E2.5; OP-E6.5",
         umur="OP-E3.2", opname="OP-E3.6", susut="OP-E3.6", hapus="OP-E3.5", nrv="OP-E3.5", harga="OP-E4.1", tahan="OP-E4.2; OP-E4.4", fill="OP-E4.5", drop="OP-E5.2", sendiri="OP-E5.2",
         kirimcost="OP-E5.2", pod="OP-E5.3; OP-E5.4", persediaan="OP-E2.5; OP-E3.6", retur="OP-E6.1", layak="OP-E6.3", returrp="OP-E6.1", klaim_rusak="OP-E3.4; OP-E6.4",
         rabat="OP-E6.5", nilai_klaim="OP-E6.5", tagih="OP-E6.5", wc="OP-E5.4")
U = dict(gm="gm", sp="asp", mix="mix", pp="lc", si="si", sh="shr", dl="del", vol="vol", wc="wc")
Fm = dict(klaim_terima="F8", persediaan_masuk="F5", susut="F4", penyisihan="F6", kirim="F9", pendapatan="F1", hpp="F2", piutang="F7", persediaan="F5", klaim="F8", retur_f="F1",
          tie_stok="T1", tie_pod="T2", tie_rabat="T3")
b_dim(S,"obat keras; obat bebas; alat kesehatan; produk rantai dingin","apotek; rumah sakit dan klinik; toko obat dan e-katalog","prinsipal obat; prinsipal alat kesehatan")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_kirim(S,U,Fm); b_pod(S,U,Fm); b_retur(S,U,Fm); b_rabat(S,U,Fm); b_pohon(S,U,Fm)
a("UNIT_PESAN",3,"Unit dipesan pelanggan","Units ordered by customers","unit","OP-E4.1",dim="p,c",masuk="@VOL_PESAN[p,c]",ars="KUANTITAS")
a("HARGA_FAKTUR",5,"Harga faktur prinsipal per unit","Principal invoice price per unit","Rp/unit","OP-E2.5",dim="p",ars="TARIF")
a("DISKON_ONFAKTUR",5,"Diskon on-faktur dari prinsipal","On-invoice discount from principal","%","OP-E2.5",dim="p")
c("HARGA_FAKTUR_NETO",5,"Harga faktur setelah diskon on-faktur","Invoice price after on-invoice discount","Rp/unit","$HARGA_FAKTUR[p] * (L1.0.SATU - $DISKON_ONFAKTUR[p])","OP-E2.5",dim="p",masuk="@HARGA_LOKAL[p]")
a("ANGKUT_MASUK_UNIT",5,"Angkut masuk per unit","Inbound freight per unit","Rp/unit","OP-E2.5",dim="p",masuk="@ONGKOS_MASUK[p]")
a("LISTRIK_RANTAI_DINGIN",4,"Listrik ruang dan kulkas pendingin","Cold room and refrigerator electricity","Rp","OP-E3.1",masuk="@POOL_LISTRIK_DASAR",ars="MEMO")
a("PEMELIHARAAN_PENDINGIN",4,"Pemeliharaan alat pendingin dan logger suhu","Cooling equipment and logger maintenance","Rp","OP-E3.1",masuk="@POOL_PEML_ALAT_DASAR",ars="MEMO")
c("UNIT_DIAMBIL",3,"Unit diambil per batch","Units picked per batch","unit","@UNIT_KANAL[c]","OP-E5.1",dim="c")
c("HPP_PER_UNIT",6,"HPP per unit = landed cost dikurangi pendapatan prinsipal ditambah susut","Cost per unit = landed cost less principal income plus shrinkage","Rp/unit","JUMLAH_p(@HPP_BARANG[p]) / JUMLAH_p(@VOL_JUAL_P[p])","OP-E5.4",ue="hpp")
c("PENDAPATAN_PRINSIPAL_RP",5,"Pendapatan dari prinsipal pengurang beban pokok","Principal income reducing cost of sales","Rp","JUMLAH_p(@RABAT_BELI_RP[p] + @INSENTIF_RP[p])","OP-E6.5",fsli="Pengurang beban pokok penjualan – pendapatan dari prinsipal",fref="F3",ars="SUBTOTAL")
c("KONTRIBUSI_UNIT",3,"Margin kontribusi per unit = margin kotor dikurangi biaya kirim per unit","Contribution per unit = gross margin less delivery per unit","Rp/unit","@MARGIN_UNIT[p] - JUMLAH_c(@BIAYA_KIRIM[c]) / JUMLAH_c(@UNIT_KANAL[c])","OP-E4.1; OP-E5.2",dim="p",ue="cm")
c("PESANAN_PER_FAKTUR",3,"Unit per faktur","Units per invoice","unit/drop","@UKURAN_DROP[c]","OP-E5.2",dim="c")

# ======================= LAPIS 3: OPS-30 MINIMARKET DAN SWALAYAN =======================
mulai("OPS-30", "OPS30")
S = dict(dim="OP-E1.1", stok="OP-E1.1", usulan="OP-E1.2", po="OP-E1.4; OP-E1.5", terima="OP-E2.1; OP-E2.4", harga_beli="OP-E2.2; OP-E6.5",
         opname="OP-E6.1", susut="OP-E6.2", hapus="OP-E4.5", harga="OP-E3.1; OP-E4.4", drop="OP-E2.3", kirimcost="OP-E2.3", rabat="OP-E6.5", nilai_klaim="OP-E6.5",
         wc="OP-E1.1")
U = dict(sh="shr", wc="wc")
Fm = dict(persediaan_masuk="F5", susut="F4", tie_stok="T2")
b_dim(S,"barang kering; barang segar; barang berpendingin; barang dagang lain","minimarket; swalayan; gerai segar","pemasok utama; pemasok pendukung")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_kirim(S,U,Fm); b_rabat(S,U,Fm); b_pohon(S,U,Fm)
# traffic dan nilai per struk
a("JUMLAH_TOKO",5,"Jumlah toko per format","Stores per format","toko","OP-E5.5",dim="c",ars="KUANTITAS")
a("STRUK_HARI",5,"Struk per hari per toko","Receipts per day per store","struk/hari","OP-E5.1",dim="c",ars="KUANTITAS")
a("HARI_BUKA",5,"Hari buka per periode","Open days per period","hari","OP-E5.1",dim="c",ars="KUANTITAS")
a("UNIT_PER_STRUK",5,"Unit per struk per produk","Units per receipt by product","unit/struk","OP-E5.1",dim="p,c",ars="KUANTITAS")
c("PESANAN_DARI_STRUK",5,"Permintaan = toko × struk × hari buka × unit per struk","Demand = stores x receipts x open days x units per receipt","unit","$JUMLAH_TOKO[c] * $STRUK_HARI[c] * $HARI_BUKA[c] * $UNIT_PER_STRUK[p,c]","OP-E5.1",dim="p,c",masuk="@VOL_PESAN[p,c]",ars="KUANTITAS")
c("TRAFFIC",5,"Traffic = jumlah struk per periode","Traffic = receipts per period","struk","$JUMLAH_TOKO[c] * $STRUK_HARI[c] * $HARI_BUKA[c]","OP-E5.1",dim="c",ue="traf",ars="KUANTITAS")
c("NILAI_PER_STRUK",5,"Average transaction value = penjualan dibagi struk","Average transaction value","Rp/struk","JUMLAH_p(@PDPT_NETO[p,c]) / $TRAFFIC[c]","OP-E5.1",dim="c",ue="atv")
c("PENJUALAN_PER_TOKO",5,"Penjualan per toko","Sales per store","Rp/toko","JUMLAH_p(@PDPT_NETO[p,c]) / $JUMLAH_TOKO[c]","OP-E5.5",dim="c",ue="sales")
a("LUAS_JUAL_TOKO",5,"Luas area jual per toko","Selling area per store","ruang","OP-E5.5",dim="c",ars="KUANTITAS")
c("RUANG_JUAL_TOTAL",5,"Ruang jual seluruh toko","Total selling space","ruang","JUMLAH_c($JUMLAH_TOKO[c] * $LUAS_JUAL_TOKO[c])","OP-E5.5",masuk="@KAP_RUANG",ars="KUANTITAS")
a("LUAS_RAK_UNIT",3,"Ruang rak per unit","Shelf space per unit","ruang/unit","OP-E3.2",dim="p",masuk="@RUANG_UNIT[p]",ars="KUANTITAS")
a("PROMO_RAK",3,"Promo periode di rak","Shelf promotion for the period","%","OP-E3.1",dim="p,c",masuk="@PROMO_PCT[p,c]")
a("KOMPLIANSI_PLANOGRAM",3,"Kepatuhan planogram dan display berbayar","Planogram compliance and paid display","%","OP-E3.2",dim="c",ars="TARIF")
# barang segar
a("HARGA_PER_KG",5,"Harga beli per kg","Purchase price per kg","Rp/kg","OP-E4.1",dim="p",ars="TARIF")
a("KG_PER_UNIT",5,"Berat per unit","Weight per unit","kg/unit","OP-E4.1",dim="p",ars="KUANTITAS")
c("HARGA_BELI_KG",5,"Harga beli per unit dari harga per kg","Unit purchase price from price per kg","Rp/unit","$HARGA_PER_KG[p] * $KG_PER_UNIT[p]","OP-E4.1",dim="p",masuk="@HARGA_LOKAL[p]")
a("TRIMMING_PCT",5,"Susut trimming dan repack","Trimming and repack loss","%","OP-E4.2",dim="p",masuk="@SUSUT_PROSES_PCT[p]")
c("YIELD_REPACK",5,"Yield repack = bagian siap jual dari yang diterima","Repack yield","%","L1.0.SATU - $TRIMMING_PCT[p]","OP-E4.2",dim="p")
# pengisian DC, kekosongan rak, dan biaya toko
a("FILL_DC",3,"Fill rate DC terhadap order toko","DC fill rate against store orders","%","OP-E2.3",dim="p")
a("RAK_KOSONG_PCT",3,"Porsi waktu rak kosong","Share of time shelf is empty","%","OP-E2.3",dim="c")
c("PEMENUHAN_TOKO",3,"Pemenuhan = fill rate DC × ketersediaan rak × kepatuhan planogram","Fill = DC fill rate times shelf availability times planogram compliance","%","$FILL_DC[p] * (L1.0.SATU - $RAK_KOSONG_PCT[c]) * $KOMPLIANSI_PLANOGRAM[c]","OP-E2.3",dim="p,c",masuk="@PEMENUHAN[p,c]")
c("PENJUALAN_HILANG",3,"Penjualan hilang karena rak kosong","Lost sales from empty shelves","Rp","JUMLAH_c(JUMLAH_p(@PDPT_HILANG[p]))","OP-E2.3",ue="lost",fsli="Analisis")
a("LISTRIK_DC",4,"Listrik pusat distribusi","Distribution centre electricity","Rp","OP-E2.3",ars="MEMO")
a("KARYAWAN_TOKO",5,"Karyawan per toko","Staff per store","orang","OP-E5.5",dim="c",ars="KUANTITAS")
a("LISTRIK_TOKO",5,"Listrik per toko per periode","Electricity per store per period","Rp/toko","OP-E5.5",dim="c")
a("SELISIH_KAS",5,"Selisih kas kasir dibebankan","Cash shortage charged","Rp","OP-E5.2; OP-E5.4",dim="c",ars="ARUS",masuk="@BEBAN_JUAL_LAIN[c]",fsli="Beban penjualan – selisih kas kasir",akun="JUAL_KHUSUS",cat="Hanya selisih kas yang masuk beban penjualan khusus di paket ini")
c("HC_TOKO_TOTAL",5,"Karyawan seluruh toko sebagai headcount kelompok penjualan","Total store staff as sales-group headcount","orang","JUMLAH_c($JUMLAH_TOKO[c] * $KARYAWAN_TOKO[c])","OP-E5.5",masuk="L1.9.HC_KHUSUS[k=JUAL]",ars="KUANTITAS",cat="Gaji karyawan toko dihitung di L1.9 (kelompok JUAL), bukan di beban penjualan khusus engine")
c("LISTRIK_TOKO_TOTAL",4,"Listrik seluruh toko dan pusat distribusi","Total store and distribution centre electricity","Rp","JUMLAH_c($JUMLAH_TOKO[c] * $LISTRIK_TOKO[c]) + $LISTRIK_DC","OP-E5.5; OP-E2.3",masuk="@POOL_LISTRIK_DASAR",ars="MEMO",fsli="Biaya gudang dan layan",cat="Listrik masuk pool gudang dan toko (akun GDG_LISTRIK), bukan beban penjualan khusus")
c("BIAYA_TOKO",5,"Biaya toko = gaji dari L1.9 + listrik + selisih kas (analisis)","Store cost = L1.9 pay + electricity + cash differences (analysis)","Rp","L1.9.BIAYA_SDM[k=JUAL] * $JUMLAH_TOKO[c] * $KARYAWAN_TOKO[c] / $HC_TOKO_TOTAL + $JUMLAH_TOKO[c] * $LISTRIK_TOKO[c] + $SELISIH_KAS[c]","OP-E5.5; OP-E5.4",dim="c",cat="Hanya untuk unit economics per toko; tidak masuk beban karena tiap komponen sudah dibukukan di jalurnya (L1.9, pool listrik, beban penjualan khusus)")
c("BIAYA_PER_TOKO",5,"Biaya per toko","Cost per store","Rp/toko","$BIAYA_TOKO[c] / $JUMLAH_TOKO[c]","OP-E5.5",dim="c",ue="opex")
c("BIAYA_DC_PER_TOKO",5,"Biaya DC dan angkut per toko","DC and transport cost per store","Rp/toko","(JUMLAH_p(@BIAYA_LAYAN[p]) + JUMLAH_c(@BIAYA_KIRIM[c])) / JUMLAH_c($JUMLAH_TOKO[c])","OP-E2.4",ue="dc")
c("KONTRIBUSI_TOKO",5,"Kontribusi per toko = laba kotor toko dikurangi biaya toko dan alokasi DC","Contribution per store","Rp/toko","(JUMLAH_p(@MARGIN_UNIT[p] * @VOL_JUAL_BP[p,c]) - $BIAYA_TOKO[c]) / $JUMLAH_TOKO[c] - $BIAYA_DC_PER_TOKO","OP-E5.5",dim="c",ue="cs")
# margin depan dan belakang
c("FRONT_MARGIN",3,"Front margin per unit = harga neto dikurangi harga beli","Front margin per unit","Rp/unit","@HARGA_NETO[p] - @HARGA_BELI[p]","OP-E3.1",dim="p",ue="front")
c("BACK_MARGIN",6,"Back margin = pendapatan pemasok dibagi penjualan","Back margin = supplier income over sales","%","JUMLAH_p(@RABAT_BELI_RP[p] + @INSENTIF_RP[p]) / JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))","OP-E6.5",ue="back")
c("GROSS_MARGIN_PCT",3,"Gross margin = penjualan dikurangi HPP dibagi penjualan","Gross margin rate","%","(JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c])) - JUMLAH_p(@HPP_BARANG[p])) / JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))","OP-E5.5",ue="gm")
# angka laporan
c("PENDAPATAN_NETO",3,"Pendapatan usaha neto setelah markdown","Net revenue after markdown","Rp","JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))","OP-E5.5; OP-E4.4",fsli="Pendapatan usaha – penjualan toko (neto)",fref="F1",ars="SUBTOTAL")
c("HPP_TOTAL",3,"Beban pokok penjualan","Cost of sales","Rp","JUMLAH_p(@HPP_BARANG[p])","OP-E5.5",fsli="Beban pokok penjualan",fref="F2",ars="SUBTOTAL")
c("PENDAPATAN_PEMASOK_RP",6,"Pendapatan pemasok pengurang HPP","Supplier income reducing cost of sales","Rp","JUMLAH_p(@RABAT_BELI_RP[p] + @INSENTIF_RP[p])","OP-E3.2; OP-E6.5",fsli="Pengurang HPP – pendapatan dari pemasok",fref="F3",ars="SUBTOTAL")
c("UTANG_PEMASOK",14,"Utang usaha pemasok","Supplier payables","Rp","L1.14.UTANG_BAHAN","OP-E2.2",fsli="Utang usaha pemasok",fref="F6",ars="SUBTOTAL")
c("BEBAN_SEWA_TOKO",14,"Beban penyusutan aset hak guna toko","Store right-of-use depreciation","Rp","JUMLAH_l(L1.12.PENY_ROU[l])","OP-E5.5",fsli="Beban sewa dan penyusutan aset hak guna toko",fref="F7",ars="SUBTOTAL")
# tie T1 dan T3
ak("TUTUP_KASIR",5,"Penjualan menurut tutup kasir harian","Sales per daily POS close","Rp","OP-E5.5","Laporan tutup kasir",dim="c",ars="ARUS",fsli="Pendapatan – penjualan toko menurut tutup kasir",akun="PENJ_DAGANG",cat="Pembanding aktual penjualan. Asumsi: tutup kasir adalah uang diterima; diisi setelah PPN keluaran dikeluarkan, sebelum diskon dan retur; mencerminkan akun penjualan barang dagang")
k("CEK_POS_BUKU",16,"Cek penjualan POS (tanpa PPN) sama dengan pendapatan kotor buku","POS sales (excl. VAT) vs gross ledger revenue check","Rp","JUMLAH_p(@PDPT_KOTOR[p,c]) - $TUTUP_KASIR[c]","T1","OP-E5.5",dim="c",cat="Selisih = transaksi offline yang belum tersinkron")
a("PORSI_TUNAI",5,"Porsi penjualan tunai","Cash sales share","%","OP-E5.2",dim="c")
ak("SETORAN_BANK",5,"Setoran bank per toko","Bank deposit per store","Rp","OP-E5.2","Mutasi rekening",dim="c",ars="ARUS",fsli="Kas dan bank – setoran toko",akun="KAS",cat="Pembanding aktual penerimaan bank; mencerminkan akun kas dan bank")
k("CEK_SETORAN",16,"Cek setoran sama dengan penjualan tunai dikurangi selisih kas","Deposit vs cash sales less cash differences","Rp","JUMLAH_p(@PDPT_NETO[p,c]) * $PORSI_TUNAI[c] - $SELISIH_KAS[c] - $SETORAN_BANK[c]","T3","OP-E5.2",dim="c",cat="Selisih = kas belum disetor atau selisih belum dicatat")

# ======================= LAPIS 3: OPS-32 RITEL ELEKTRONIK =======================
mulai("OPS-32", "OPS32")
S = dict(dim="OP-E1.1", stok="OP-E1.1", usulan="OP-E1.3; OP-E1.4", po="OP-E1.5", terima="OP-E2.1; OP-E2.2", harga_beli="OP-E2.3",
         umur="OP-E6.2", opname="OP-E6.1", susut="OP-E6.1", harga="OP-E3.1; OP-E4.5", pod="OP-E4.5", persediaan="OP-E2.3",
         rabat="OP-E6.2", nilai_klaim="OP-E6.3", tagih="OP-E6.6")
U = dict(gm="mu", pp="lc", si="si")
Fm = dict(persediaan_masuk="F5", piutang="F7", pendapatan="F1", hpp="F3", persediaan="F5", klaim="F8", tie_stok="T1", tie_rabat="T3")
b_dim(S,"ponsel; televisi dan audio; peralatan rumah tangga; komputer dan aksesoris","tunai dan kartu; cicilan lewat pembiayaan; cicilan kartu bank","distributor utama; distributor pendukung")
dimen("LAYANAN",3,"Anggota lini jasa","Service line members","v","@LAYANAN","servis berbayar; garansi tambahan; pemasangan dan aksesoris","OP-E3.2")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_pod(S,U,Fm); b_rabat(S,U,Fm)
a("JUMLAH_TOKO",3,"Jumlah toko","Number of stores","toko","OP-E4.1",ars="KUANTITAS")
a("UNIT_PER_TOKO_MODEL",3,"Unit terjual per toko per model dan kanal","Units sold per store by model and channel","unit","OP-E4.1",dim="p,c",ars="KUANTITAS")
c("UNIT_PESAN_MODEL",3,"Permintaan = unit per toko × jumlah toko","Demand = units per store x stores","unit","$UNIT_PER_TOKO_MODEL[p,c] * $JUMLAH_TOKO","OP-E4.1",dim="p,c",masuk="@VOL_PESAN[p,c]",ars="KUANTITAS")
c("VOLUME_PER_TOKO",3,"Volume = unit terjual per toko","Volume = units sold per store","unit","@VOL_JUAL_P[p] / $JUMLAH_TOKO","OP-E4.5",dim="p",ue="vol",ars="KUANTITAS")
a("PP_DITERIMA_UNIT",5,"Price protection diterima per unit stok","Price protection received per stock unit","Rp/unit","OP-E1.3; OP-E3.4",dim="p",masuk="@PP_UNIT[p]")
a("PENURUNAN_HARGA_UNIT",5,"Penurunan harga model lama per unit","Old-model price drop per unit","Rp/unit","OP-E1.3",dim="p")
c("NRV_MODEL_LAMA",6,"Selisih biaya terhadap nilai realisasi dari penurunan harga","Cost over realisable value from price drop","%","MAKS(L1.0.NOL, $PENURUNAN_HARGA_UNIT[p] - $PP_DITERIMA_UNIT[p]) / @HARGA_BELI[p]","OP-E6.5",dim="p",masuk="@NRV_POTONG_PCT[p]")
c("EKSPOSUR_MODEL_LAMA",6,"Risiko stok model lama = stok × penurunan harga tanpa price protection","Old-model stock risk","Rp","JUMLAH_p(@STOK_UNIT[p] * MAKS(L1.0.NOL, $PENURUNAN_HARGA_UNIT[p] - $PP_DITERIMA_UNIT[p]))","OP-E1.3; OP-E6.5",ue="obs",fsli="Analisis")
c("PENYISIHAN_NILAI",6,"Penyisihan penurunan nilai persediaan","Inventory allowance","Rp","JUMLAH_p(@PENYISIHAN_SALDO[p])","OP-E6.5",fsli="Penyisihan penurunan nilai persediaan",fref="F6",ars="SUBTOTAL")
# jasa: servis berbayar, garansi tambahan, bundling
a("ATTACH_RATE",3,"Attach rate = transaksi dengan paket dibagi transaksi","Attach rate","%","OP-E3.2",dim="v")
c("VOL_PAKET",3,"Volume jasa = attach rate × unit terjual","Service volume = attach rate x units sold","unit jasa","$ATTACH_RATE[v] * JUMLAH_p(@VOL_JUAL_P[p])","OP-E3.2; OP-E5.4",dim="v",masuk="@VOL_JASA[v]",ars="KUANTITAS")
a("TARIF_PAKET",3,"Harga paket atau tarif servis","Package price or service rate","Rp/unit jasa","OP-E3.2; OP-E5.4",dim="v",masuk="@TARIF_JASA[v]")
a("JAM_TEKNISI",5,"Jam teknisi per unit jasa","Technician hours per service unit","jam","OP-E5.4",dim="v",ars="KUANTITAS")
a("JAM_TEKNISI_BULAN",5,"Jam kerja per teknisi per bulan","Working hours per technician per month","jam","OP-E5.4",ars="KUANTITAS")
a("SUKU_CADANG_UNIT",5,"Suku cadang per unit jasa","Spare parts per service unit","Rp/unit jasa","OP-E5.4",dim="v")
c("HC_TEKNISI",5,"Teknisi sebagai headcount kelompok penjualan","Technicians as sales-group headcount","orang","JUMLAH_v(@VOL_JASA[v] * $JAM_TEKNISI[v]) / $JAM_TEKNISI_BULAN","OP-E5.4",masuk="L1.9.HC_KHUSUS[k=JUAL]",ars="KUANTITAS",cat="Gaji teknisi dihitung di L1.9 (kelompok JUAL), bukan di biaya jasa engine")
c("BIAYA_PAKET",5,"Biaya bahan langsung per unit jasa (suku cadang)","Direct material cost per service unit (spare parts)","Rp/unit jasa","$SUKU_CADANG_UNIT[v]","OP-E5.4",dim="v",masuk="@BIAYA_JASA_UNIT[v]",cat="Hanya bahan; gaji teknisi lewat L1.9")
c("BIAYA_TEKNISI_JASA",5,"Biaya teknisi per lini jasa (analisis, dari L1.9)","Technician cost per service line (analysis, from L1.9)","Rp","L1.9.BIAYA_SDM[k=JUAL] * @VOL_JASA[v] * $JAM_TEKNISI[v] / JUMLAH_v(@VOL_JASA[v] * $JAM_TEKNISI[v])","OP-E5.4",dim="v",cat="Pembagian biaya SDM kelompok JUAL menurut jam teknisi; tidak menambah beban")
c("MARGIN_PAKET",3,"Margin aksesoris, garansi, dan servis","Accessory, warranty, and service margin","Rp","@PDPT_JASA[v] - @HPP_JASA[v] - $BIAYA_TEKNISI_JASA[v]","OP-E3.2; OP-E5.4",dim="v",ue="att")
c("PENDAPATAN_JASA",3,"Pendapatan jasa servis","Service revenue","Rp","JUMLAH_v(@PDPT_JASA[v])","OP-E5.4",fsli="Pendapatan jasa servis",fref="F2",ars="SUBTOTAL")
# garansi dan servis
a("UNIT_SERVIS_GARANSI",5,"Unit masuk servis garansi","Units entering warranty service","unit","OP-E5.1",dim="p",ars="KUANTITAS")
a("KIRIM_SERVIS_UNIT",5,"Biaya kirim ke service center per unit","Shipping to service centre per unit","Rp/unit","OP-E5.3",dim="p")
c("GARANSI_DARI_SERVIS",5,"Beban garansi terhadap pendapatan = unit servis × biaya kirim dibagi pendapatan","Warranty cost rate","%","$UNIT_SERVIS_GARANSI[p] * $KIRIM_SERVIS_UNIT[p] / JUMLAH_c(@PDPT_NETO[p,c])","OP-E5.1; OP-E5.3",dim="p",masuk="@GARANSI_PCT[p]")
c("BIAYA_GARANSI_UNIT",5,"Biaya garansi per unit terjual","Warranty cost per unit sold","Rp/unit","@BEBAN_GARANSI[p] / @VOL_JUAL_P[p]","OP-E5.5",dim="p",ue="war")
# metode bayar dan cicilan
a("MDR_PCT",3,"MDR kartu dan cicilan bank","Card and bank instalment MDR","%","OP-E4.4",dim="c",masuk="@KOMISI_SALURAN_PCT[c]")
a("SUBSIDI_CICILAN_UNIT",3,"Subsidi cicilan ditanggung toko per unit","Instalment subsidy borne by store per unit","Rp/unit","OP-E4.3",dim="c")
c("SUBSIDI_CICILAN",3,"Subsidi cicilan = unit × subsidi per unit","Instalment subsidy = units x subsidy per unit","Rp","@UNIT_KANAL[c] * $SUBSIDI_CICILAN_UNIT[c]","OP-E4.3",dim="c",masuk="@BEBAN_JUAL_LAIN[c]")
c("BIAYA_BAYAR_UNIT",3,"Biaya metode bayar per unit = MDR + subsidi cicilan","Payment cost per unit","Rp/unit","(@BIAYA_SALURAN[c] + @BEBAN_JUAL_LAIN[c]) / @UNIT_KANAL[c]","OP-E4.3; OP-E4.4",dim="c",ue="pay")
c("BEBAN_BAYAR",3,"Beban MDR, subsidi cicilan, dan garansi","MDR, instalment subsidy, and warranty expense","Rp","JUMLAH_c(@BIAYA_SALURAN[c] + @BEBAN_JUAL_LAIN[c]) + JUMLAH_p(@BEBAN_GARANSI[p])","OP-E4.3; OP-E4.4; OP-E5.3",fsli="Beban penjualan – MDR, subsidi cicilan, garansi",fref="F9",ars="SUBTOTAL")
a("UANG_MUKA_PCT",3,"Porsi uang muka dari pelanggan cicilan","Down payment share on instalment sales","%","OP-E4.3",dim="c")
c("TAGIHAN_LEASING",3,"Tagihan ke perusahaan pembiayaan = penjualan dikurangi uang muka","Financing company receivable","Rp","JUMLAH_p(@PDPT_NETO[p,c]) * (L1.0.SATU - $UANG_MUKA_PCT[c])","OP-E4.3",dim="c",fsli="Piutang usaha – perusahaan pembiayaan dan bank",fref="F7",ars="SUBTOTAL")
ak("TAGIHAN_LEASING_BUKU",3,"Tagihan pembiayaan bulan ini menurut buku pembantu","Financing receivable billed this month per subledger","Rp","OP-E4.3","Buku pembantu piutang pembiayaan",dim="c",ars="ARUS",fsli="Piutang usaha – perusahaan pembiayaan dan bank",akun="PIUTANG",cat="Pembanding aktual mutasi tagihan; mencerminkan akun piutang usaha")
k("CEK_TAGIHAN_LEASING",16,"Cek tagihan pembiayaan hitungan sama dengan buku","Financing receivable computed vs ledger","Rp","$TAGIHAN_LEASING[c] - $TAGIHAN_LEASING_BUKU[c]","","OP-E4.3",dim="c")
# income dari prinsipal
c("PENDAPATAN_PRINSIPAL_RP",6,"Pengurang HPP – insentif dan price protection prinsipal","Principal incentive and price protection reducing cost","Rp","JUMLAH_p(@RABAT_BELI_RP[p] + @INSENTIF_RP[p] + @KLAIM_BARANG[p])","OP-E3.4; OP-E6.3",fsli="Pengurang HPP – insentif dan price protection prinsipal",fref="F4",ars="SUBTOTAL")
c("MARGIN_TRANSAKSI",3,"Margin per unit = margin unit + insentif − beban bayar dan garansi + margin jasa","Margin per unit","Rp/unit","@MARGIN_UNIT[p] + (@RABAT_BELI_RP[p] + @INSENTIF_RP[p] - @BEBAN_GARANSI[p]) / @VOL_JUAL_P[p] + JUMLAH_v($MARGIN_PAKET[v]) / JUMLAH_p(@VOL_JUAL_P[p]) - JUMLAH_c(@BIAYA_SALURAN[c] + @BEBAN_JUAL_LAIN[c]) / JUMLAH_p(@VOL_JUAL_P[p])","OP-E4.5",dim="p",ue="m")
ak("HPP_SN_BUKU",3,"HPP spesifik per nomor seri menurut sistem","SN-specific cost per system","Rp","OP-E4.5","Daftar SN terjual",ars="ARUS",fsli="Beban pokok penjualan – HPP menurut nomor seri",akun="HPP",cat="Pembanding aktual beban pokok; mencerminkan akun beban pokok penjualan")
k("CEK_HPP_SN",16,"Cek HPP spesifik SN sama dengan beban pokok","SN cost vs cost of sales check","Rp","$HPP_BARANG_TOTAL - $HPP_SN_BUKU","T2","OP-E4.5")

# ======================= LAPIS 3: OPS-34 DILER KENDARAAN DAN ALAT BERAT =======================
mulai("OPS-34", "OPS34")
S = dict(dim="OP-E1.1", stok="OP-E1.1; OP-E2.4", usulan="OP-E1.2", target="OP-E1.4", po="OP-E1.5", terima="OP-E2.1", harga_beli="OP-E2.3",
         umur="OP-E2.4", opname="OP-E6.3", susut="OP-E6.3", nrv="OP-E6.5", harga="OP-E3.1", pod="OP-E3.5", persediaan="OP-E2.3; OP-E4.3; OP-E5.3",
         rabat="OP-E6.1", nilai_klaim="OP-E6.2", tagih="OP-E6.2")
U = dict(sp="asp", si="inc")
Fm = dict(persediaan_masuk="F6", penyisihan="", pendapatan="F1", hpp="F3", piutang="F7", persediaan="F6", klaim="F7", tie_stok="T1", tie_rabat="T3")
b_dim(S,"baru; bekas; part","tunai; leasing; korporasi","ATPM utama; ATPM pendukung")
dimen("LAYANAN",3,"Anggota lini jasa","Service line members","v","@LAYANAN","servis; garansi; refund","OP-E5.1")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_pod(S,U,Fm); b_rabat(S,U,Fm)
# volume dari SPK
a("SPK_TERBUKA",3,"SPK terbuka per tipe dan kanal","Open vehicle orders by type and channel","unit","OP-E1.1",dim="p,c",ars="KUANTITAS")
a("KONVERSI_SPK",3,"Konversi SPK menjadi faktur","Order to invoice conversion","%","OP-E3.1",dim="p,c")
c("VOLUME_FAKTUR",3,"Volume = SPK × konversi ke faktur","Volume = orders x invoice conversion","unit","$SPK_TERBUKA[p,c] * $KONVERSI_SPK[p,c]","OP-E3.1",dim="p,c",masuk="@VOL_PESAN[p,c]",ue="vol",ars="KUANTITAS")
# harga perolehan, PDI, BBN, rekondisi
a("HARGA_PEROLEHAN",5,"Harga faktur ATPM atau nilai appraisal unit bekas","Principal invoice price or trade-in appraisal","Rp/unit","OP-E2.3; OP-E4.3",dim="p",masuk="@HARGA_LOKAL[p]")
a("JAM_PDI",5,"Jam pre-delivery inspection per unit","Pre-delivery inspection hours per unit","jam/unit","OP-E2.2",dim="p",ars="KUANTITAS")
a("TARIF_PDI_JAM",5,"Biaya teknisi per jam PDI","Technician cost per PDI hour","Rp/jam","OP-E2.2",dim="p")
a("REKONDISI_UNIT",5,"Biaya rekondisi unit bekas per unit","Reconditioning cost per used unit","Rp/unit","OP-E4.3",dim="p")
a("BBN_AKTUAL_UNIT",5,"Biaya BBN aktual per unit","Actual registration cost per unit","Rp/unit","OP-E4.1",dim="p")
a("BBN_DALAM_OTR_UNIT",3,"Biaya BBN yang sudah termasuk harga OTR","Registration cost included in on-the-road price","Rp/unit","OP-E4.1",dim="p")
c("SELISIH_BBN_UNIT",5,"Selisih BBN per unit = aktual dikurangi dalam OTR","Registration cost difference per unit","Rp/unit","$BBN_AKTUAL_UNIT[p] - $BBN_DALAM_OTR_UNIT[p]","OP-E4.1",dim="p")
c("BIAYA_MASUK_TOTAL",5,"Biaya masuk per unit = PDI + rekondisi + selisih BBN","Handling cost per unit","Rp/unit","$JAM_PDI[p] * $TARIF_PDI_JAM[p] + $REKONDISI_UNIT[p] + $SELISIH_BBN_UNIT[p]","OP-E2.2; OP-E4.1; OP-E4.3",dim="p",masuk="@BIAYA_MASUK_UNIT[p]")
# bunga wholesale financing
a("PORSI_WHOLESALE",5,"Porsi stok dibiayai wholesale financing","Share of stock under wholesale financing","%","OP-E1.5",dim="p",masuk="@PORSI_DIBIAYAI[p]")
a("BUNGA_WHOLESALE",5,"Suku bunga tahunan wholesale financing","Annual wholesale financing rate","%","OP-E2.4",masuk="@BUNGA_STOK_PCT")
c("BUNGA_STOK_UNIT",5,"Bunga stok per unit = HPP × bunga × hari stok","Carrying interest per unit","Rp/unit","@HPP_UNIT[p] * @BUNGA_STOK_PCT / L1.0.BULAN_PER_TAHUN * $HARI_STOK[p] / L1.1.HARI_KAL","OP-E2.4",dim="p",ue="carry")
c("SALDO_WHOLESALE",14,"Pinjaman wholesale financing","Wholesale financing balance","Rp","@SALDO_PEMBIAYAAN","OP-E1.5",fsli="Pinjaman wholesale financing dan utang ATPM",fref="F8",ars="SUBTOTAL")
c("BEBAN_BUNGA_WHOLESALE",14,"Beban bunga wholesale financing","Wholesale financing interest expense","Rp","@BUNGA_PEMBIAYAAN","OP-E2.4",fsli="Beban bunga – wholesale financing",fref="F9",ars="SUBTOTAL")
# bengkel dan jasa
a("UNIT_ENTRY_HARI",5,"Unit masuk bengkel per hari","Units entering workshop per day","unit/hari","OP-E5.1",dim="v",ars="KUANTITAS")
a("JAM_PER_ENTRY",5,"Jam terjual per unit masuk","Billed hours per unit entry","jam/unit","OP-E5.2",dim="v",ars="KUANTITAS")
c("TERJUAL_JASA",5,"Jam atau unit jasa terjual","Service units sold","unit jasa","$UNIT_ENTRY_HARI[v] * L1.1.HARI_KAL * $JAM_PER_ENTRY[v]","OP-E5.1; OP-E5.2",dim="v",masuk="@VOL_JASA[v]",ars="KUANTITAS")
a("KAPASITAS_JASA",5,"Jam hadir mekanik atau kapasitas unit jasa","Mechanic attendance hours or service capacity","unit jasa","OP-E5.2",dim="v",ars="KUANTITAS")
c("UTIL_MEKANIK",5,"Utilisasi mekanik = jam terjual dibagi jam hadir","Mechanic utilisation","%","$TERJUAL_JASA[v] / $KAPASITAS_JASA[v]","OP-E5.2",dim="v",ue="util")
a("JAM_HADIR_MEKANIK_BULAN",5,"Jam hadir per mekanik per bulan","Attendance hours per mechanic per month","jam","OP-E5.2",ars="KUANTITAS")
c("HC_MEKANIK",5,"Mekanik sebagai headcount kelompok penjualan","Mechanics as sales-group headcount","orang","JUMLAH_v($KAPASITAS_JASA[v]) / $JAM_HADIR_MEKANIK_BULAN","OP-E5.2",masuk="L1.9.HC_KHUSUS[k=JUAL]",ars="KUANTITAS",cat="Gaji mekanik dihitung di L1.9 (kelompok JUAL), bukan di biaya jasa engine")
c("BIAYA_MEKANIK_UNIT",5,"Biaya mekanik per unit jasa terjual (analisis, dari L1.9)","Mechanic cost per service unit sold (analysis, from L1.9)","Rp/unit jasa","L1.9.BIAYA_SDM[k=JUAL] * $KAPASITAS_JASA[v] / JUMLAH_v($KAPASITAS_JASA[v]) / $TERJUAL_JASA[v]","OP-E5.2",dim="v",cat="Pembagian biaya SDM kelompok JUAL menurut jam hadir; tidak menambah beban")
a("TARIF_SERVIS",5,"Tarif jam servis ke pelanggan","Customer service hour rate","Rp/unit jasa","OP-E5.6",masuk="@TARIF_JASA[v=servis]")
a("TARIF_GARANSI_ATPM",5,"Tarif jam garansi yang ditagih ke ATPM","Warranty hour rate billed to principal","Rp/unit jasa","OP-E5.5",masuk="@TARIF_JASA[v=garansi]")
a("NILAI_PEMBIAYAAN_UNIT",3,"Nilai pembiayaan leasing per unit","Leasing financed amount per unit","Rp/unit","OP-E3.4")
a("REFUND_LEASING_PCT",3,"Refund leasing terhadap nilai pembiayaan","Leasing refund rate","%","OP-E3.4")
c("REFUND_PER_UNIT",3,"Refund leasing per unit = nilai pembiayaan × refund","Leasing refund per unit","Rp/unit jasa","$NILAI_PEMBIAYAAN_UNIT * $REFUND_LEASING_PCT","OP-E3.4",masuk="@TARIF_JASA[v=refund]",ue="ref")
c("PENDAPATAN_JASA",3,"Pendapatan jasa servis dan suku cadang bengkel","Workshop service and parts revenue","Rp","@PDPT_JASA[v=servis] + @PDPT_JASA[v=garansi]","OP-E5.6",fsli="Pendapatan usaha – jasa servis dan suku cadang",fref="F2",ars="SUBTOTAL")
c("PENDAPATAN_REFUND",3,"Pendapatan lain – insentif leasing","Other income - leasing incentive","Rp","@PDPT_JASA[v=refund]","OP-E3.4",fsli="Pendapatan lain – insentif leasing",fref="F5",ars="SUBTOTAL")
c("PENDAPATAN_PRINSIPAL_RP",6,"Pengurang HPP – insentif ATPM","Principal incentive reducing cost","Rp","JUMLAH_p(@RABAT_BELI_RP[p] + @INSENTIF_RP[p])","OP-E6.2",fsli="Pengurang HPP – insentif ATPM",fref="F4",ars="SUBTOTAL")
ak("JAM_DITAGIH",5,"Jam ditagih menurut faktur servis dan klaim garansi","Hours billed per invoices and warranty claims","unit jasa","OP-E5.6","Faktur servis dan klaim garansi",dim="v",ars="KUANTITAS")
k("CEK_JAM_TERJUAL",16,"Cek jam terjual sama dengan jam ditagih","Hours sold vs hours billed check","unit jasa","$TERJUAL_JASA[v] - $JAM_DITAGIH[v]","T2","OP-E5.6",dim="v",cat="Selisih = jam tidak tertagih")
# laba per bagian
c("MARGIN_UNIT_BARU",3,"Laba per unit baru = margin + insentif + refund − bunga stok","New unit profit","Rp/unit","@MARGIN_UNIT[p=baru] + (@RABAT_BELI_RP[p=baru] + @INSENTIF_RP[p=baru]) / @VOL_JUAL_P[p=baru] + $REFUND_PER_UNIT - $BUNGA_STOK_UNIT[p=baru] - $SELISIH_BBN_UNIT[p=baru]","OP-E3.5; OP-E6.1",ue="unit")
c("LABA_BEKAS",4,"Laba unit bekas = jual kembali − appraisal − rekondisi","Used unit profit","Rp","@MARGIN_UNIT[p=bekas] * @VOL_JUAL_P[p=bekas]","OP-E4.3",ue="used",fsli="Analisis")
c("LABA_PART",5,"Laba suku cadang = penjualan part × margin part","Parts profit","Rp","@MARGIN_UNIT[p=part] * @VOL_JUAL_P[p=part]","OP-E5.3",ue="part",fsli="Analisis")
c("LABA_BENGKEL",5,"Laba bengkel = jam terjual × tarif − biaya mekanik","Workshop profit","Rp","@PDPT_JASA[v=servis] + @PDPT_JASA[v=garansi] - @HPP_JASA[v=servis] - @HPP_JASA[v=garansi] - L1.9.BIAYA_SDM[k=JUAL]","OP-E5.6",ue="svc",fsli="Analisis")
c("LABA_KOTOR_DILER",3,"Laba kotor diler","Dealer gross profit","Rp","JUMLAH_p(@MARGIN_UNIT[p] * @VOL_JUAL_P[p]) + JUMLAH_v(@PDPT_JASA[v] - @HPP_JASA[v]) - L1.9.BIAYA_SDM[k=JUAL]","OP-E6.6",ue="gp",fsli="Analisis")
NONKEU["OPS-34"]["OP-E4.4"] = "berita acara serah terima menandai pengakuan pendapatan; tanggal serah bukan angka uang atau kuantitas"

# ======================= LAPIS 3: OPS-35 PERDAGANGAN BARANG INDUSTRI =======================
mulai("OPS-35", "OPS35")
S = dict(dim="OP-E1.1", stok="OP-E4.1", usulan="OP-E1.2", po="OP-E2.5", terima="OP-E3.2", harga_beli="OP-E3.3",
         umur="OP-E4.1", opname="OP-E4.2", susut="OP-E4.2", nrv="OP-E4.4", tahan="OP-E2.2", fill="OP-E2.4",
         drop="OP-E5.1", sendiri="OP-E5.1", kirimcost="OP-E5.1", pod="OP-E5.5; OP-E5.2", persediaan="OP-E3.3; OP-E4.2", returrp="OP-E5.4", wc="OP-E5.5")
U = dict(dl="del", si="si", wc="wc")
Fm = dict(persediaan_masuk="F3", susut="", penyisihan="F4", pendapatan="F1", hpp="F2", piutang="F5", persediaan="F3", tie_stok="", tie_pod="T3")
b_dim(S,"bearing dan perkakas; valve dan kabel; bahan kimia; alat safety dan suku cadang","pabrik; proyek; stockist dan reseller","pemasok impor; pemasok lokal")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_kirim(S,U,Fm); b_pod(S,U,Fm); b_retur(S,U,Fm); b_pohon(S,U,Fm)
# RFQ, hit rate, penawaran
a("UNIT_RFQ",3,"Unit dalam RFQ per produk dan kanal","Units in RFQ by product and channel","unit","OP-E1.1",dim="p,c",ars="KUANTITAS")
a("HIT_RATE",3,"Hit rate = penawaran menang dibagi penawaran terkirim","Quote hit rate","%","OP-E1.6",dim="c")
c("VOLUME_RFQ",3,"Volume = RFQ × hit rate","Volume = RFQ x hit rate","unit","$UNIT_RFQ[p,c] * $HIT_RATE[c]","OP-E1.1; OP-E1.6",dim="p,c",masuk="@VOL_PESAN[p,c]",ue="vol",ars="KUANTITAS")
# landed cost asumsi penawaran dan harga jual
a("HARGA_USD_PEMASOK",5,"Harga beli dalam USD per unit","Purchase price in USD per unit","USD/unit","OP-E1.2",dim="p",masuk="@HARGA_USD[p]")
a("KURS_PENAWARAN",5,"Kurs yang dipakai di penawaran","Exchange rate used in quotation","Rp/USD","OP-E1.3")
a("BEA_PUNGUTAN_PCT",5,"Bea masuk dan pungutan impor","Import duty and levies","%","OP-E3.1",dim="p",masuk="@BEA_PCT[p]")
a("FREIGHT_UNIT",5,"Freight dan asuransi per unit","Freight and insurance per unit","Rp/unit","OP-E1.3; OP-E3.3",dim="p",masuk="@ONGKOS_MASUK[p]")
a("PPJK_UNIT",5,"Biaya PPJK dan dokumen per unit","Customs agent and document cost per unit","Rp/unit","OP-E3.3",dim="p",masuk="@BIAYA_MASUK_UNIT[p]")
c("LANDED_ASUMSI",5,"Landed cost asumsi penawaran","Quotation landed cost","Rp/unit","$HARGA_USD_PEMASOK[p] * $KURS_PENAWARAN * (L1.0.SATU + @BEA_PCT[p]) + $FREIGHT_UNIT[p] + $PPJK_UNIT[p]","OP-E1.3",dim="p")
a("MARKUP_TARGET",3,"Markup target atas landed cost","Target markup on landed cost","%","OP-E1.3",dim="c")
c("HARGA_JUAL_PENAWARAN",3,"Harga jual = landed cost asumsi ditambah markup","Selling price from landed cost and markup","Rp/unit","$LANDED_ASUMSI[p] * (L1.0.SATU + $MARKUP_TARGET[c])","OP-E1.3; OP-E1.6; OP-E2.1",dim="p,c",masuk="@HARGA[p,c]",ue="p")
a("DISKON_PO",3,"Diskon yang disepakati di PO pelanggan","Discount agreed in customer order","%","OP-E2.1",dim="p,c",masuk="@DISKON_PCT[p,c]")
c("LANDED_AKTUAL",5,"Landed cost aktual per unit","Actual landed cost per unit","Rp/unit","@HARGA_BELI[p] + @BIAYA_MASUK_UNIT[p]","OP-E3.3",dim="p",ue="lc")
c("SELISIH_KURS_LANDED",5,"Selisih kurs dan bea terhadap penawaran per unit","Exchange and duty variance to quotation per unit","Rp/unit","@HARGA_USD[p] * (L1.1.KURS - $KURS_PENAWARAN) * (L1.0.SATU + @BEA_PCT[p])","OP-E3.5",dim="p",ue="fx")
c("LABA_RUGI_KURS",5,"Laba atau rugi selisih kurs atas pembelian","Exchange gain or loss on purchases","Rp","JUMLAH_p($SELISIH_KURS_LANDED[p] * @BELI_UNIT[p])","OP-E3.5",fsli="Laba/rugi selisih kurs",fref="F7",ars="SUBTOTAL")
c("GROSS_MARGIN_RP",3,"Gross margin = (harga jual − landed cost) × kuantitas + pendapatan prinsipal","Gross margin","Rp","JUMLAH_p(@MARGIN_UNIT[p] * @VOL_JUAL_P[p])","OP-E5.5",ue="gm",fsli="Analisis")
c("SUPPLIER_INCOME_UNIT_P",6,"Rabat prinsipal per unit terjual","Principal rebate per unit sold","Rp/unit","(@RABAT_BELI_RP[p] + @INSENTIF_RP[p]) / @VOL_JUAL_P[p]","OP-E1.3",dim="p",ue="si")
a("RABAT_PRINSIPAL_PCT",5,"Rabat dari prinsipal atas pembelian","Principal rebate on purchases","%","OP-E1.3",dim="r",masuk="@RABAT_BELI_PCT[r]")
# uang muka dan pajak impor
a("UANG_MUKA_PEMASOK",5,"Uang muka atau LC kepada pemasok","Advance or LC to suppliers","Rp","OP-E2.5",dim="r",masuk="@UM_PRINSIPAL[r]",ars="MEMO")
c("UANG_MUKA_TOTAL",5,"Uang muka pembelian dan pajak dibayar di muka impor","Purchase advances and import prepaid taxes","Rp","JUMLAH_r(@UM_PRINSIPAL[r])","OP-E2.5; OP-E3.1",fsli="Uang muka pembelian; Pajak dibayar di muka – impor",fref="F6",ars="SUBTOTAL")
# modal kerja dan margin per order
a("PORSI_STOK_DIBIAYAI",5,"Porsi stok yang dibiayai pinjaman modal kerja","Share of stock financed by working-capital loan","%","OP-E4.1",dim="p",masuk="@PORSI_DIBIAYAI[p]")
a("BUNGA_MODAL_KERJA",5,"Suku bunga tahunan modal kerja","Annual working-capital rate","%","OP-E5.5",masuk="@BUNGA_STOK_PCT")
c("MARGIN_PER_ORDER",3,"Margin = gross margin dikurangi biaya kirim dan biaya modal","Margin after delivery and capital cost","Rp","$GROSS_MARGIN_RP - JUMLAH_c(@BIAYA_KIRIM[c]) - @BUNGA_PEMBIAYAAN","OP-E5.5",ue="m",fsli="Analisis")
# tie T1 dan T2
ak("PO_PEMASOK_UNIT",5,"Kuantitas PO pemasok back-to-back","Back-to-back supplier order quantity","unit","OP-E2.5","PO pemasok",dim="p",ars="KUANTITAS")
k("CEK_BACK_TO_BACK",16,"Cek PO pemasok sama dengan PO pelanggan","Supplier vs customer order quantity check","unit","JUMLAH_c(@VOL_JUAL[p,c]) - $PO_PEMASOK_UNIT[p]","T1","OP-E2.5",dim="p",cat="Kelebihan menjadi stok tanpa pembeli")
ak("BIAYA_IMPOR_DIBAYAR",5,"Biaya impor dibayar: PIB, freight, PPJK","Import cost paid","Rp","OP-E3.3","Dokumen PIB dan faktur forwarder",ars="ARUS",fsli="Persediaan barang dagang – biaya impor dikapitalisasi",akun="PERS_DAGANG",cat="Pembanding aktual biaya impor yang dikapitalisasi; mencerminkan akun persediaan barang dagang")
c("BIAYA_IMPOR_ALOKASI",5,"Biaya impor yang dialokasikan ke item","Import cost allocated to items","Rp","JUMLAH_p(@BELI_UNIT[p] * (@ONGKOS_MASUK[p] + @BIAYA_MASUK_UNIT[p]))","OP-E3.3",fsli="Analisis")
k("CEK_LANDED_ALOKASI",16,"Cek alokasi biaya impor sama dengan biaya dibayar","Allocated vs paid import cost check","Rp","$BIAYA_IMPOR_ALOKASI - $BIAYA_IMPOR_DIBAYAR","T2","OP-E3.3")

# ======================= LAPIS 3: OPS-36 DISTRIBUSI PERANGKAT IT =======================
mulai("OPS-36", "OPS36")
S = dict(dim="OP-E1.1", stok="OP-E1.2; OP-E3.1", usulan="OP-E1.2", target="OP-E1.4", po="OP-E1.5", terima="OP-E2.1", klaim_terima="OP-E2.3", harga_beli="OP-E2.4",
         umur="OP-E3.1", opname="OP-E3.5", susut="OP-E3.5", nrv="OP-E3.4", harga="OP-E4.1", tahan="OP-E4.4", fill="OP-E4.5", drop="OP-E5.1; OP-E5.2", sendiri="OP-E5.2",
         kirimcost="OP-E5.2", pod="OP-E5.3", persediaan="OP-E2.4; OP-E3.1", klaim_rusak="OP-E6.3; OP-E6.4", rabat="OP-E7.2", rabat_custom=1, nilai_klaim="OP-E7.2",
         tolak="OP-E7.4", tagih="OP-E7.5", wc="OP-E7.5")
U = dict(pp="land", sp="asp", mix="mix", gm="gp", si="bm", wc="cash")
Fm = dict(klaim_terima="F6", persediaan_masuk="F3", penyisihan="F4", pendapatan="F1", hpp="F2", piutang="F5", persediaan="F3", klaim="F6", tie_stok="T1", tie_rabat="T2")
b_dim(S,"laptop dan desktop; server dan penyimpanan; komponen; perangkat jaringan","reseller; proyek special bid; system integrator","prinsipal perangkat; prinsipal jaringan")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_kirim(S,U,Fm); b_pod(S,U,Fm); b_retur(S,U,Fm); b_rabat(S,U,Fm); b_pohon(S,U,Fm)
# program prinsipal dan rebate
a("TARGET_SELLIN",5,"Target sell-in menurut program prinsipal","Principal program sell-in target","unit","OP-E1.1",dim="r",ars="KUANTITAS")
a("TARIF_REBATE_TARGET",5,"Tarif rebate atas pencapaian target","Rebate rate on target achievement","%","OP-E1.1",dim="r")
c("PENCAPAIAN_TARGET",5,"Pencapaian target rebate = sell-in dibagi target","Rebate target achievement","%","JUMLAH_p(@BELI_UNIT[p] * @PORSI_PRINSIPAL[p,r]) / $TARGET_SELLIN[r]","OP-E1.1",dim="r",ue="rb")
c("REBATE_RATE",5,"Rebate rate = pencapaian × tarif","Rebate rate","%","$PENCAPAIAN_TARGET[r] * $TARIF_REBATE_TARGET[r]","OP-E1.1",dim="r",masuk="@RABAT_BELI_PCT[r]")
a("MDF_UNIT",5,"Dana pemasaran (MDF) per unit terjual","Marketing development fund per unit sold","Rp/unit","OP-E7.2",dim="p")
a("BACKEND_BID_UNIT",5,"Backend special bid per unit terjual","Special-bid backend per unit sold","Rp/unit","OP-E4.3; OP-E7.2",dim="p")
c("INSENTIF_TOTAL",5,"Insentif prinsipal per unit = MDF + backend bid","Principal incentive per unit","Rp/unit","$MDF_UNIT[p] + $BACKEND_BID_UNIT[p]","OP-E7.2",dim="p",masuk="@INSENTIF_UNIT[p]")
# harga beli USD, kurs
a("HARGA_USD_PO",5,"Harga beli per unit dalam USD","Purchase price per unit in USD","USD/unit","OP-E1.5",dim="p",masuk="@HARGA_USD[p]")
a("KURS_ACUAN_PO",5,"Kurs acuan di PO","Reference rate on purchase order","Rp/USD","OP-E1.5")
a("BEA_IMPOR_PCT",5,"Bea masuk dan pungutan impor","Import duty and levies","%","OP-E2.4",dim="p",masuk="@BEA_PCT[p]")
a("ANGKUT_IMPOR_UNIT",5,"Angkut impor per unit","Import freight per unit","Rp/unit","OP-E2.4",dim="p",masuk="@ONGKOS_MASUK[p]")
c("HARGA_BELI_PO_RP",5,"Harga beli per unit dalam rupiah = USD × kurs acuan","Purchase price per unit in rupiah at reference rate","Rp/unit","$HARGA_USD_PO[p] * $KURS_ACUAN_PO","OP-E1.5",dim="p")
c("LANDED_PO",5,"Landed cost per unit = harga beli + bea + angkut","Landed cost per unit","Rp/unit","$HARGA_BELI_PO_RP[p] * (L1.0.SATU + @BEA_PCT[p]) + $ANGKUT_IMPOR_UNIT[p]","OP-E2.4",dim="p")
c("SELISIH_KURS_BAYAR",5,"Selisih kurs saat bayar terhadap kurs PO per unit","Payment rate variance to PO rate per unit","Rp/unit","@HARGA_USD[p] * (L1.1.KURS - $KURS_ACUAN_PO)","OP-E2.4",dim="p",ue="fx")
ak("NILAI_FAKTUR_PRINSIPAL",5,"Nilai faktur prinsipal dalam rupiah","Principal invoice value in rupiah","Rp","OP-E2.4","Faktur prinsipal",ars="ARUS",fsli="Persediaan barang dagang – pembelian menurut faktur prinsipal",akun="PERS_DAGANG",cat="Pembanding aktual pembelian; mencerminkan akun persediaan barang dagang")
k("CEK_PO_FAKTUR",16,"Cek nilai PO pada kurs acuan sama dengan faktur","PO at reference rate vs invoice check","Rp","JUMLAH_p(@BELI_UNIT[p] * $HARGA_BELI_PO_RP[p]) - $NILAI_FAKTUR_PRINSIPAL","","OP-E2.4")
c("UTANG_USAHA_PRINSIPAL",14,"Utang usaha prinsipal","Principal trade payables","Rp","L1.14.UTANG_BAHAN","OP-E1.5; OP-E2.4",fsli="Utang usaha",fref="F7",ars="SUBTOTAL")
# price protection
a("SELISIH_HARGA_PRINSIPAL",5,"Selisih harga lama dan baru per unit","Old minus new price per unit","Rp/unit","OP-E3.2",dim="p")
a("PORSI_BERHAK_PP",5,"Porsi stok yang berhak price protection","Share of stock eligible for price protection","%","OP-E3.2",dim="p")
c("PP_PER_UNIT",5,"Price protection per unit stok = selisih × porsi berhak","Price protection per stock unit","Rp/unit","$SELISIH_HARGA_PRINSIPAL[p] * $PORSI_BERHAK_PP[p]","OP-E3.2",dim="p",masuk="@PP_UNIT[p]")
a("RMA_PCT",5,"Tingkat retur RMA","RMA return rate","%","OP-E6.1; OP-E6.5",dim="p,c",masuk="@RETUR_PCT[p,c]")
a("LAYAK_RMA_PCT",5,"Porsi retur RMA yang layak jual kembali","Resaleable share of RMA returns","%","OP-E6.3",dim="p",masuk="@LAYAK_PCT[p]")
a("GARANSI_PCT_SERVIS",5,"Biaya garansi di luar penggantian prinsipal","Warranty cost not reimbursed","%","OP-E6.4",dim="p",masuk="@GARANSI_PCT[p]")
c("BEBAN_KIRIM_GARANSI",5,"Beban pengiriman dan garansi","Delivery and warranty expense","Rp","JUMLAH_c(@BIAYA_KIRIM[c]) + JUMLAH_p(@BEBAN_GARANSI[p])","OP-E5.2; OP-E6.4",fsli="Beban garansi dan beban pengiriman",fref="F8",ars="SUBTOTAL")
# sell-out
ak("SELL_OUT_SERI",5,"Sell-out per nomor seri menurut laporan prinsipal","Sell-out per serial per principal report","unit","OP-E7.1","Laporan sell-out",dim="p",ars="KUANTITAS")
k("CEK_SELL_OUT",16,"Cek penjualan sama dengan sell-out dilaporkan","Sales vs reported sell-out check","unit","@VOL_JUAL_P[p] - $SELL_OUT_SERI[p]","","OP-E7.1",dim="p")
# node ue
c("VOLUME_JUAL",3,"Volume jual = sales_volume","Sales volume","unit","@VOL_JUAL_P[p]","OP-E5.3",dim="p",ue="vol",ars="KUANTITAS")
c("LANDED_UNIT",5,"Landed cost aktual per unit","Actual landed cost per unit","Rp/unit","@HARGA_BELI[p] + @BIAYA_MASUK_UNIT[p]","OP-E2.4",dim="p",ue="land")
c("BPP_BERSIH_UNIT",6,"BPP bersih per unit","Net cost per unit","Rp/unit","@HPP_UNIT[p]","OP-E5.3",dim="p",ue="cost")
c("KEBOCORAN_UNIT",6,"Kebocoran per unit = susut, usang, garansi, klaim ditolak","Leakage per unit","Rp/unit","(@SUSUT_RP[p] + @RUSAK_RETUR[p] + @AFKIR[p] + @PENYISIHAN_SALDO[p] + JUMLAH_r(@KLAIM_DITOLAK[r] * @PORSI_PRINSIPAL[p,r]) + @BEBAN_GARANSI[p]) / @VOL_JUAL_P[p]","OP-E3.4; OP-E6.5",dim="p",ue="leak")
ak("HPP_KOTOR_SERI",3,"BPP kotor menurut kartu seri terkirim","Gross cost per delivered serial card","Rp","OP-E5.3","Kartu nomor seri",ars="ARUS",fsli="Beban pokok penjualan – BPP menurut kartu seri",akun="HPP",cat="Pembanding aktual beban pokok; mencerminkan akun beban pokok penjualan")
k("CEK_BPP_KOTOR",16,"Cek unit jual × landed cost sama dengan BPP","Units x landed cost vs cost of sales check","Rp","$HPP_BARANG_TOTAL - $HPP_KOTOR_SERI","T3","OP-E5.3")

# ======================= LAPIS 3: PRD-13 BENIH DAN PERDAGANGAN HASIL TANI =======================
mulai("PRD-13", "PRD13")
S = dict(dim="PR-E1.1", stok="PR-E4.5", usulan="PR-E1.6", titik="PR-E4.5", terima="PR-E2.1; PR-E2.2", harga_beli="PR-E2.3; PR-E3.4; PR-E5.4",
         opname="PR-E2.6; PR-E4.1", susut="PR-E4.1", hapus="PR-E6.5", nrv="PR-E4.5", harga="PR-E5.4", returrp="PR-E6.1", wc="PR-E4.5")
U = dict(inv="age", sp="p", gm="m", wc="wc")
Fm = dict(persediaan_masuk="F2", susut="F7", penyisihan="F5", retur_f="F6", tie_stok="T1")
b_dim(S,"benih padi dan jagung; benih kedelai dan hortikultura; komoditas kering asalan; produk kemasan eceran","kios tani; distributor cabang; pabrik pakan dan industri","penangkar kontrak; petani dan pengepul",aktivitas=True)
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_retur(S,U,Fm); b_pohon(S,U,Fm)
# kontrak penangkar dan sertifikasi
a("LUAS_KONTRAK",5,"Luas tanam kontrak","Contracted planted area","ha","PR-E1.1",dim="p",ars="KUANTITAS")
a("YIELD_RENCANA",5,"Hasil rencana per hektar","Planned yield per hectare","kg/ha","PR-E1.1",dim="p",ars="KUANTITAS")
a("LUAS_LOLOS",5,"Luas lolos pemeriksaan pertanaman dan sertifikasi","Area passing field inspection and certification","ha","PR-E1.2; PR-E1.3",dim="p",ars="KUANTITAS")
c("TARGET_PRODUKSI",5,"Target produksi = luas kontrak × hasil rencana","Production target = area x planned yield","kg","$LUAS_KONTRAK[p] * $YIELD_RENCANA[p]","PR-E1.1",dim="p",ars="KUANTITAS")
c("LOLOS_SERT",5,"Lolos sertifikasi = luas lolos dibagi luas kontrak","Certification pass rate","%","$LUAS_LOLOS[p] / $LUAS_KONTRAK[p]","PR-E1.6",dim="p",ue="cert")
c("KG_CALON_BENIH",5,"Kg calon benih = target produksi × lolos sertifikasi","Seed candidate kg","kg","$TARGET_PRODUKSI[p] * $LOLOS_SERT[p]","PR-E1.6",dim="p",ars="KUANTITAS")
a("HARGA_KONTRAK_KG",5,"Harga kontrak per kg calon benih","Contract price per kg of seed candidate","Rp/kg","PR-E1.6",dim="p")
a("HARGA_HARIAN_KG",5,"Harga harian per kg netto","Daily price per net kg","Rp/kg","PR-E2.3",dim="p")
a("KADAR_AIR_TERIMA",5,"Kadar air saat diterima","Moisture at receipt","%","PR-E2.2",dim="p")
a("KADAR_AIR_STANDAR",5,"Kadar air standar jual","Standard moisture for sale","%","PR-E2.2",dim="p")
c("FAKTOR_KERING",5,"Faktor setara kering = bahan kering terima dibagi standar","Dry-equivalent factor","x","(L1.0.SATU - $KADAR_AIR_TERIMA[p]) / (L1.0.SATU - $KADAR_AIR_STANDAR[p])","PR-E2.3",dim="p",ars="TARIF")
c("PORSI_KONTRAK",5,"Porsi pembelian dari kontrak penangkar","Share bought under grower contract","%","MIN(L1.0.SATU, $KG_CALON_BENIH[p] / @BELI_UNIT[p])","PR-E1.6",dim="p")
c("HARGA_BELI_KERING",5,"Harga beli per kg kering = nilai bayar dibagi kg setara kering","Purchase price per dry kg","Rp/kg","$PORSI_KONTRAK[p] * $HARGA_KONTRAK_KG[p] + (L1.0.SATU - $PORSI_KONTRAK[p]) * $HARGA_HARIAN_KG[p] / $FAKTOR_KERING[p]","PR-E2.3",dim="p",masuk="@HARGA_LOKAL[p]",ue="buy")
# uang muka penangkar dan utang
a("UANG_MUKA_KONTRAK",5,"Uang muka kontrak kepada penangkar","Contract advance to growers","Rp","PR-E1.1",dim="r",ars="MEMO")
a("BENIH_SUMBER_KG",5,"Benih sumber yang diserahkan","Source seed supplied","kg","PR-E1.1",dim="r",ars="KUANTITAS")
a("HARGA_BENIH_SUMBER",5,"Nilai benih sumber per kg","Value of source seed per kg","Rp/kg","PR-E1.1",dim="r")
c("UANG_MUKA_PENANGKAR",5,"Uang muka penangkar = uang muka kontrak + nilai benih sumber","Grower advance","Rp","$UANG_MUKA_KONTRAK[r] + $BENIH_SUMBER_KG[r] * $HARGA_BENIH_SUMBER[r]","PR-E1.1",dim="r",masuk="@UM_PRINSIPAL[r]",fsli="Uang muka kepada penangkar",fref="F1")
c("UTANG_PEMASOK",14,"Utang usaha pemasok dan penangkar","Supplier and grower payables","Rp","L1.14.UTANG_BAHAN","PR-E1.6; PR-E2.3",fsli="Utang usaha pemasok dan penangkar",fref="F3",ars="SUBTOTAL")
# pengeringan, sortasi, perlakuan
a("KADAR_AIR_AWAL",5,"Kadar air awal pengeringan","Moisture before drying","%","PR-E3.1",dim="p")
a("KADAR_AIR_AKHIR",5,"Kadar air akhir pengeringan","Moisture after drying","%","PR-E3.1",dim="p")
c("SUSUT_KERING",5,"Susut kering = kg masuk dikurangi kg keluar dibagi kg masuk","Drying loss","%","L1.0.SATU - (L1.0.SATU - $KADAR_AIR_AWAL[p]) / (L1.0.SATU - $KADAR_AIR_AKHIR[p])","PR-E3.1",dim="p")
a("RENDEMEN_SORTASI",5,"Rendemen sortasi = kg bersih dibagi kg kering","Sorting yield","%","PR-E3.2",dim="p")
c("RENDEMEN_PROSES",5,"Rendemen proses = kg bersih dibagi kg beli","Process yield","%","(L1.0.SATU - $SUSUT_KERING[p]) * $RENDEMEN_SORTASI[p]","PR-E3.1; PR-E3.2",dim="p",ue="ren")
c("SUSUT_PROSES_HITUNG",5,"Susut proses = kebalikan rendemen proses","Process loss","%","L1.0.SATU - $RENDEMEN_PROSES[p]","PR-E3.2",dim="p",masuk="@SUSUT_PROSES_PCT[p]")
a("ENERGI_KG",5,"Energi dan bahan bakar pengeringan per kg","Drying energy and fuel per kg","Rp/kg","PR-E3.1",dim="p")
a("PERLAKUAN_KG",5,"Bahan perlakuan benih per kg","Seed treatment material per kg","Rp/kg","PR-E3.3",dim="p")
c("BIAYA_PROSES_KG",5,"Biaya proses per kg = energi + perlakuan","Process cost per kg","Rp/kg","$ENERGI_KG[p] + $PERLAKUAN_KG[p]","PR-E3.1; PR-E3.3",dim="p",ue="proc",masuk="@BIAYA_PROSES_UNIT[p]",cat="Dikapitalisasi ke persediaan barang dagang sebelum masuk stok (PROSES_KAP), sesuai langkah pengeringan dan perlakuan benih; masuk beban pokok saat terjual")
a("KEMASAN_KG",5,"Kemasan per kg","Packaging per kg","Rp/kg","PR-E5.1",dim="p")
a("ANGKUT_PINDAH_KG",5,"Ongkos pindah antar-gudang per kg","Inter-warehouse transfer cost per kg","Rp/kg","PR-E5.4",dim="p")
c("KEMASAN_ANGKUT_KG",5,"Kemasan dan angkut per kg","Packaging and transport per kg","Rp/kg","$KEMASAN_KG[p] + $ANGKUT_PINDAH_KG[p]","PR-E5.1; PR-E5.4",dim="p",ue="pk")
c("BIAYA_MASUK_KG",5,"Biaya yang dikapitalisasi ke persediaan per kg","Capitalised cost per kg","Rp/kg","$KEMASAN_ANGKUT_KG[p]","PR-E3.4",dim="p",masuk="@BIAYA_MASUK_UNIT[p]")
c("BIAYA_LANDED_CABANG",5,"Biaya landed per kg di cabang","Landed cost per kg at branch","Rp/kg","@HARGA_BELI[p]","PR-E5.4",dim="p",ue="c")
c("BIAYA_PROSES_RP",5,"Biaya proses dikapitalisasi ke persediaan, dibebankan ke beban pokok saat terjual","Processing cost capitalised to inventory, charged to cost of sales when sold","Rp","JUMLAH_p(@PROSES_KAP[p])","PR-E3.1; PR-E3.3",fsli="Beban pokok – biaya proses",fref="F4",ars="SUBTOTAL")
# umur stok dan daya kecambah
a("PORSI_LEWAT_UMUR",6,"Porsi stok melewati tanggal kedaluwarsa atau batas umur","Share of stock past expiry or age limit","%","PR-E4.1",dim="p")
a("DAYA_KECAMBAH_PCT",6,"Daya kecambah hasil uji ulang","Retest germination","%","PR-E4.2",dim="p")
a("DAYA_MINIMUM_PCT",6,"Daya kecambah minimum untuk dijual","Minimum germination for sale","%","PR-E4.2",dim="p")
c("PORSI_GAGAL_UJI",6,"Porsi stok gagal uji daya kecambah","Share failing germination test","%","MAKS(L1.0.NOL, $DAYA_MINIMUM_PCT[p] - $DAYA_KECAMBAH_PCT[p]) / $DAYA_MINIMUM_PCT[p]","PR-E4.2",dim="p")
c("PORSI_BERISIKO",6,"Porsi stok berisiko","Share of stock at risk","%","MIN(L1.0.SATU, $PORSI_LEWAT_UMUR[p] + $PORSI_GAGAL_UJI[p])","PR-E4.5",dim="p",masuk="@USANG_PCT[p]")
c("NILAI_STOK_BERISIKO",6,"Nilai stok berisiko kedaluwarsa","Value of stock at risk","Rp","JUMLAH_p(@SALDO_DAGANG[p] * $PORSI_BERISIKO[p])","PR-E4.5",fsli="Persediaan – stok berisiko")
# retur dan pemusnahan
a("TINGKAT_RETUR",3,"Tingkat retur = kg retur dibagi kg terjual","Return rate","%","PR-E6.1; PR-E6.6",dim="p,c",masuk="@RETUR_PCT[p,c]")
a("DAYA_KECAMBAH_RETUR",3,"Porsi retur lolos uji daya kecambah sampel","Returns passing sample germination test","%","PR-E6.2",dim="p",masuk="@LAYAK_PCT[p]")
c("KERUGIAN_RETUR_KG",6,"Kerugian retur dan kedaluwarsa per kg terjual","Return and expiry loss per kg sold","Rp/kg","(@RUSAK_RETUR[p] + @AFKIR[p]) / @VOL_JUAL_P[p]","PR-E6.5; PR-E6.6",dim="p",ue="ret")
# permintaan dan harga
a("PERMINTAAN_KG",3,"Permintaan per produk dan kanal","Demand by product and channel","kg","PR-E5.2",dim="p,c",masuk="@VOL_PESAN[p,c]",ars="KUANTITAS")
# mutasi antar gudang dan retur: tie T2, T3
a("KG_KIRIM_CABANG",5,"Kg dikirim pusat ke cabang menurut surat jalan","Kg shipped to branches per delivery note","kg","PR-E5.2",dim="c",ars="KUANTITAS")
ak("TERIMA_CABANG",5,"Kg diterima cabang","Kg received by branches","kg","PR-E5.3","Penerimaan cabang",dim="c",ars="KUANTITAS")
ak("DALAM_PERJALANAN",5,"Kg dalam perjalanan","Kg in transit","kg","PR-E5.3","Surat jalan terbuka",dim="c",ars="KUANTITAS")
k("CEK_MUTASI_GUDANG",16,"Cek kirim pusat sama dengan terima cabang ditambah dalam perjalanan","Shipped vs received plus in transit check","kg","$KG_KIRIM_CABANG[c] - ($TERIMA_CABANG[c] + $DALAM_PERJALANAN[c])","T2","PR-E5.3",dim="c")
ak("KG_RETUR_AKTUAL",3,"Kg retur menurut kartu retur","Return kg per return card","kg","PR-E6.1","Kartu retur kios",dim="p",ars="KUANTITAS")
k("CEK_RETUR_PEMUSNAHAN",16,"Cek retur sama dengan relabel, turun kelas, dan musnah","Returns vs relabel, downgrade, and destruction check","kg","@UNIT_RETUR[p] - $KG_RETUR_AKTUAL[p]","T3","PR-E6.1",dim="p")

# ======================= LAPIS 3: OPS-31 RITEL FESYEN =======================
mulai("OPS-31", "OPS31")
S = dict(dim="OP-E1.1", stok="OP-E1.1; OP-E3.2", usulan="OP-E1.2", target="OP-E1.4", po="OP-E1.5", terima="OP-E2.1", harga_beli="OP-E2.2",
         opname="OP-E6.3", susut="OP-E6.3", nrv="OP-E6.5", harga="OP-E1.2; OP-E3.1", diskon_custom=1, pod="OP-E3.5; OP-E4.5; OP-E5.4", persediaan="OP-E2.2; OP-E4.5",
         wc="OP-E3.2")
U = dict(pp="lc", sp="p", mix="mix", gm="m", wc="wc")
Fm = dict(persediaan_masuk="F4", penyisihan="F5", pendapatan="F1", hpp="F3", piutang="F6", persediaan="F4", tie_stok="T1")
b_dim(S,"atasan; bawahan; aksesoris dan sepatu","toko; konsinyasi; online; outlet dan bazar","vendor utama; maklon")
b_stok(S,U,Fm); b_terima(S,U,Fm); b_umur(S,U,Fm); b_jual(S,U,Fm); b_pod(S,U,Fm); b_pohon(S,U,Fm)
# permintaan, markdown, konsinyasi
a("PERMINTAAN_PCS",3,"Permintaan pcs per produk dan kanal","Demand in pieces by product and channel","unit","OP-E3.1; OP-E4.1; OP-E5.1; OP-E6.2",dim="p,c",masuk="@VOL_PESAN[p,c]",ars="KUANTITAS")
a("MARKDOWN_RATE",3,"Markdown rate = nilai markdown dibagi penjualan harga penuh","Markdown rate","%","OP-E6.1",dim="p,c",ue="md")
a("MARGIN_DS_PCT",3,"Margin department store atas penjualan konsinyasi","Department store margin on consignment sales","%","OP-E4.2",dim="c")
c("POTONGAN_GABUNGAN",3,"Potongan = markdown ditambah margin department store","Combined markdown and store margin","%","$MARKDOWN_RATE[p,c] + $MARGIN_DS_PCT[c]","OP-E4.2; OP-E6.1",dim="p,c",masuk="@DISKON_PCT[p,c]")
a("RETUR_ONLINE_PCT",3,"Tingkat retur online","Online return rate","%","OP-E5.3",dim="p,c",masuk="@RETUR_PCT[p,c]")
a("LAYAK_RETUR_ONLINE",3,"Porsi retur online layak jual kembali","Resaleable share of online returns","%","OP-E5.3",dim="p",masuk="@LAYAK_PCT[p]")
a("ALOKASI_TEPAT_PCT",3,"Porsi alokasi ukuran sesuai permintaan toko","Share of size allocation matching demand","%","OP-E2.3; OP-E2.4",dim="p,c",masuk="@PEMENUHAN[p,c]")
c("SELL_THROUGH",3,"Sell-through = pcs terjual dibagi pcs diterima","Sell-through","%","@VOL_JUAL_P[p] / @BELI_UNIT[p]","OP-E1.1; OP-E3.2",dim="p",ue="st")
# biaya masuk dan transfer
a("ONGKOS_KIRIM_MASUK",5,"Ongkos kirim masuk per pcs","Inbound freight per piece","Rp/unit","OP-E2.2",dim="p",masuk="@ONGKOS_MASUK[p]")
a("HARGA_BELI_VENDOR",5,"Harga beli per pcs dari vendor","Purchase price per piece from vendor","Rp/unit","OP-E1.5; OP-E2.2",dim="p",masuk="@HARGA_LOKAL[p]")
a("PORSI_TRANSFER",3,"Porsi stok yang dipindah antartoko","Share of stock transferred between stores","%","OP-E3.4",dim="p")
a("ONGKOS_TRANSFER",3,"Biaya kirim transfer per pcs dipindah","Transfer shipping per piece moved","Rp/unit","OP-E3.4",dim="p")
c("BIAYA_TRANSFER_UNIT",3,"Biaya transfer per pcs rata-rata","Average transfer cost per piece","Rp/unit","$PORSI_TRANSFER[p] * $ONGKOS_TRANSFER[p]","OP-E3.4",dim="p",masuk="@BIAYA_MASUK_UNIT[p]")
a("UANG_MUKA_VENDOR",5,"Uang muka pembelian kepada vendor","Purchase advance to vendors","Rp","OP-E1.5",dim="r",masuk="@UM_PRINSIPAL[r]",ars="MEMO")
# biaya saluran
a("KOMISI_MARKETPLACE",3,"Komisi marketplace dan biaya platform","Marketplace commission and platform fees","%","OP-E5.4",dim="c",masuk="@KOMISI_SALURAN_PCT[c]")
a("JUMLAH_COUNTER",3,"Jumlah counter konsinyasi","Number of consignment counters","counter","OP-E4.5",dim="c",ars="KUANTITAS")
a("SPG_PER_COUNTER",3,"SPG per counter","Counter staff per counter","orang/counter","OP-E4.5",dim="c",ars="KUANTITAS")
a("ONGKIR_SUBSIDI_UNIT",3,"Subsidi ongkir dan kemasan per pcs online","Shipping subsidy and packaging per online piece","Rp/unit","OP-E5.2; OP-E5.4",dim="c")
c("HC_SPG_TOTAL",3,"SPG seluruh counter sebagai headcount kelompok penjualan","Total counter staff as sales-group headcount","orang","JUMLAH_c($JUMLAH_COUNTER[c] * $SPG_PER_COUNTER[c])","OP-E4.5",masuk="L1.9.HC_KHUSUS[k=JUAL]",ars="KUANTITAS",cat="Gaji SPG dihitung di L1.9 (kelompok JUAL), bukan di beban penjualan khusus engine")
c("BEBAN_SALURAN_LAIN",3,"Subsidi ongkir dan kemasan online","Shipping subsidy and packaging for online","Rp","@UNIT_KANAL[c] * $ONGKIR_SUBSIDI_UNIT[c]","OP-E5.2",dim="c",masuk="@BEBAN_JUAL_LAIN[c]",cat="Hanya subsidi ongkir dan kemasan yang masuk beban penjualan khusus di paket ini")
c("BIAYA_SALURAN_PCS",3,"Biaya saluran per pcs","Channel cost per piece","Rp/unit","(@BIAYA_SALURAN[c] + @BEBAN_JUAL_LAIN[c]) / @UNIT_KANAL[c]","OP-E4.5",dim="c",ue="ch")
c("HPP_PER_PCS",6,"HPP per pcs = landed cost + susut + penurunan nilai","Cost per piece","Rp/unit","@HPP_UNIT[p]","OP-E3.5",dim="p",ue="hpp")
c("NRV_PER_PCS",6,"Susut dan stok lama per pcs","Shrinkage and aged stock per piece","Rp/unit","(@PENYISIHAN_SALDO[p] + @SUSUT_RP[p]) / @VOL_JUAL_P[p]","OP-E6.3; OP-E6.5",dim="p",ue="nrv")
# angka laporan
c("POTONGAN_HARGA",3,"Pengurang pendapatan – potongan harga","Revenue deduction - markdown","Rp","JUMLAH_c(JUMLAH_p(@DISKON[p,c]))","OP-E6.1",fsli="Pengurang pendapatan – potongan harga",fref="F2",ars="SUBTOTAL")
c("BEBAN_KOMISI_SPG",3,"Beban penjualan – komisi marketplace dan gaji SPG","Selling expense - marketplace commission and counter staff","Rp","JUMLAH_c(@BIAYA_SALURAN[c] + @BEBAN_JUAL_LAIN[c]) + L1.9.BIAYA_SDM[k=JUAL]","OP-E4.2; OP-E5.4",fsli="Beban penjualan – komisi marketplace, gaji SPG",fref="F7",ars="SUBTOTAL")
# tie T2 dan T3
ak("LAPORAN_JUAL_DS",3,"Penjualan menurut laporan bulanan department store","Sales per department store monthly report","Rp","OP-E4.2","Laporan department store",dim="c",ars="ARUS",fsli="Pendapatan – penjualan konsinyasi menurut laporan department store",akun="PENJ_DAGANG",cat="Pembanding aktual penjualan kotor; mencerminkan akun penjualan barang dagang")
k("CEK_KONSINYASI",16,"Cek laporan SPG sama dengan laporan department store","Counter staff report vs store report check","Rp","JUMLAH_p(@PDPT_KOTOR[p,c]) - $LAPORAN_JUAL_DS[c]","T2","OP-E4.2",dim="c",cat="Selisih biasanya diskon tambahan department store")
ak("DANA_CAIR",3,"Dana pencairan marketplace diterima","Marketplace settlement received","Rp","OP-E5.4","Mutasi rekening",dim="c",ars="ARUS",fsli="Kas dan bank – pencairan marketplace",akun="KAS",cat="Pembanding aktual penerimaan bank; mencerminkan akun kas dan bank")
k("CEK_PENCAIRAN",16,"Cek pencairan sama dengan pesanan dikurangi potongan","Settlement vs orders less deductions check","Rp","JUMLAH_p(@PDPT_NETO[p,c]) - @BIAYA_SALURAN[c] - $DANA_CAIR[c]","T3","OP-E5.4",dim="c")
c("MARGIN_REALISASI_MUSIM",6,"Margin realisasi musim = penjualan bersih dikurangi HPP dibagi penjualan bersih","Season realised margin","%","@MARGIN_PCT[p]","OP-E6.6",dim="p")

# ======================= KELUARAN =======================
BAGIAN_NAMA = {0:"antarmuka",2:"kapasitas",3:"volume, harga, dan pendapatan",4:"biaya dan pool",5:"pembelian dan bahan",
               6:"persediaan dan susut",8:"penjualan",9:"SDM dan upah",11:"aset tetap",14:"modal kerja",15:"laporan",16:"cek dan rekonsiliasi"}
ASAL = "/home/claude/alat/kuli/peta_asli_K1"
os.makedirs(ASAL, exist_ok=True)
for kode in L3_KODE:
    src = os.path.join(PETA_DIR, f"PETA-{kode}.csv"); dst = os.path.join(ASAL, f"PETA-{kode}.csv")
    if not os.path.exists(dst):
        import shutil; shutil.copy(src, dst)

for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows))
with open(os.path.join(BP, "akun-tambahan-K1.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader(); w.writerows(AKUN_BARU.values())
print("akun baru", len(AKUN_BARU))

def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
ringkas = []
for kode in L3_KODE:
    tab = "L3-" + kode
    rows = ROWS[tab]
    orig = list(csv.DictReader(open(os.path.join(ASAL, f"PETA-{kode}.csv"), encoding="utf-8")))
    out = []; n_ok = n_non = n_bel = 0
    for r in orig:
        key = r["langkah"]
        if key.startswith("ue:"):
            m = [x for x in rows if key[3:] in toks(x["ue_node"])]
        elif re.fullmatch(r"F\d+", key):
            m = [x for x in rows if key in toks(x["fsli_ref"])]
        else:
            m = [x for x in rows if key in toks(x["langkah"])]
        if m:
            r["baris_bp"] = "; ".join(x["id"] for x in m)
            bag = int(m[0]["bagian"]); r["bagian_bp"] = bag; r["nama_bagian"] = BAGIAN_NAMA.get(bag, "")
            r["status"] = "TERPETAKAN"; r["catatan"] = ""; n_ok += 1
        elif key in NONKEU.get(kode, {}):
            r["baris_bp"] = ""; r["bagian_bp"] = ""; r["nama_bagian"] = ""
            r["status"] = "NONKEUANGAN"; r["catatan"] = NONKEU[kode][key]; n_non += 1
        elif key in BELUM.get(kode, {}):
            r["baris_bp"] = ""; r["status"] = "BELUM"; r["catatan"] = BELUM[kode][key]; n_bel += 1
        else:
            r["baris_bp"] = ""; r["status"] = "BELUM"; r["catatan"] = "belum ada baris BP untuk langkah ini"; n_bel += 1
        out.append(r)
    with open(os.path.join(PETA_DIR, f"PETA-{kode}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(orig[0].keys())); w.writeheader(); w.writerows(out)
    asum = sum(1 for x in rows if x["tipe"] == "ASUMSI")
    ringkas.append((kode, len(rows), asum, n_ok, n_non, n_bel))
print("kode, baris L3, ASUMSI, TERPETAKAN, NONKEUANGAN, BELUM")
for x in ringkas: print(*x)
print("ASUMSI engine E1:", sum(1 for x in ROWS[ET] if x["tipe"] == "ASUMSI"), "baris engine:", len(ROWS[ET]))
