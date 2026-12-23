"""K12: lapis 3 multi-engine OPS-33 (E2+E5+E1), OPS-39 (E6+E1), OPS-42 (E1+E6) dan PETA. Tanpa angka bisnis.
Menulis registry-L3-OPS-33/39/42.csv, akun-tambahan-K12.csv, PETA-OPS-33/39/42.csv.
Pakai: python3 -I bangun_K12.py"""
import csv, os, re

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = []

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
ENG = {"E1":"engine persediaan","E2":"engine BOM","E5":"engine kapasitas","E6":"engine armada"}
def TX(t):
    for k, v in ENG.items(): t = re.sub(r"\b" + k + r"\b", v, t)
    return t
def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    lid, len_, src, cat = TX(lid), TX(len_), TX(src), TX(cat)
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=id.split(".")[0][1], bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

for f in [os.path.join(BP, "akun-tb-usulan.csv")] + [os.path.join(BP, f"akun-tambahan-K{i}.csv") for i in range(1, 9)]:
    for a in csv.DictReader(open(f, encoding="utf-8")): A(a["kunci"], a["nama"], a["lapis"], a["jenis"])
def AB(kunci, nama, jenis): A(kunci, nama, 2, jenis); BARU.append(kunci)

class L3:
    def __init__(s, kode):
        s.kd = kode; s.T = "L3-" + kode; s.P = "L3." + kode.replace("-", "")
    def id(s, nm): return f"{s.P}.{nm}"
    def d(s, nm, lid, len_, dim, masuk, lk, cat):
        R(s.T, s.id(nm), 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat.replace(". Milik", "; Milik"))
    def a(s, nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", fr="", sifat="", cat="", akun="", fsli="", bag=3):
        R(s.T, s.id(nm), bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, sifat=sifat, cat=cat, akun=akun, fsli=fsli)
    def f(s, nm, lid, len_, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", fsli="", cat="", akun="", bag=3):
        R(s.T, s.id(nm), bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, fsli=fsli, cat=cat, akun=akun)
    def k(s, nm, lid, len_, sat, ars, dim, lk, src, ue="", fr="", cat="", akun="", fsli=""):
        R(s.T, s.id(nm), 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fr, cat=cat, akun=akun, fsli=fsli)
    def c(s, nm, lid, len_, rumus, dim, lk, tie="", cat=""):
        R(s.T, s.id(nm), 16, lid, len_, "Rp", "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=lk, cat=cat)

# =====================================================================================
# OPS-33 restoran dan kafe: E2 menu, E5 kursi dan meja, E1 bahan
# =====================================================================================
X = L3("OPS-33"); P = X.P
X.d("PRODUK", "Menu (kelompok menu)", "Menu groups", "p", "L2.E2.PRODUK", "OP-E3.1",
    "menu makanan utama; menu minuman; camilan dan dessert. Milik E2: pendapatan menu, biaya konversi, barang dalam proses")
X.d("KANAL", "Saluran penjualan menu", "Menu sales channels", "c", "L2.E2.KANAL", "OP-E5.1",
    "dine-in; take-away; delivery online. Milik E2: seluruh pendapatan menu semua saluran")
X.d("STASIUN", "Stasiun dapur", "Kitchen stations", "s", "L2.E2.STASIUN", "OP-E2.1",
    "persiapan dapur sentral; masak dapur outlet; rakit dan kemas. Milik E2")
X.d("BAHAN", "Bahan resep", "Recipe ingredients", "m", "L2.E2.BAHAN", "OP-E3.1",
    "protein; sayur dan buah; bahan kering dan bumbu; susu dan minuman dasar; kemasan. E2 membeli bahan dari gudang E1 sebagai transfer internal dengan harga transfer; pembelian dan penjualan internal dieliminasi di lapis umum")
X.d("ENERGI", "Jenis energi dapur", "Kitchen energy types", "j", "L2.E2.JENIS_ENERGI", "OP-E3.2", "gas dapur; listrik dapur. Milik E2")
X.d("UNIT_TIPE", "Zona kursi", "Seating zones", "t", "L2.E5.UNIT_TIPE", "OP-E4.1",
    "area duduk utama; teras dan area luar. Milik E5: kapasitas kursi, putaran, biaya ruang makan; tanpa pendapatan menu")
X.d("KANAL_E5", "Segmen tamu kursi", "Seating guest segment", "c", "L2.E5.KANAL", "OP-E4.1", "dine-in. Hanya tamu dine-in memakai kursi")
X.d("BAHAN_E5", "Perlengkapan meja", "Table supplies", "m", "L2.E5.BAHAN", "OP-E4.1", "perlengkapan meja dan kebersihan. Milik E5")
X.d("ENERGI_E5", "Energi ruang makan", "Dining energy", "j", "L2.E5.JENIS_ENERGI", "OP-E4.1", "listrik ruang makan. Milik E5")
X.d("PRODUK_E1", "Kelompok bahan di gudang", "Ingredient stock groups", "p", "L2.E1.PRODUK", "OP-E1.1",
    "protein; sayur dan buah; bahan kering dan bumbu; susu dan minuman dasar; kemasan. Milik E1: belanja, stok, susut, dan beban pokok bahan; padanan dengan anggota bahan E2 menurut nama")
X.d("KANAL_E1", "Titik keluar bahan", "Ingredient issue point", "c", "L2.E1.KANAL", "OP-E1.1", "dapur outlet; bahan keluar ke dapur tanpa pendapatan")
X.d("PRINSIPAL_E1", "Pemasok bahan", "Ingredient suppliers", "r", "L2.E1.PRINSIPAL", "OP-E1.2", "pemasok bahan segar; pemasok bahan kering")
X.d("AKTIVITAS_E1", "Aktivitas gudang bahan", "Stockroom activities", "s", "L2.E1.AKTIVITAS", "OP-E1.1", "terima dan periksa; simpan dan opname; keluarkan ke dapur")

# --- porsi biaya bersama per engine (SDM langsung, SDM pabrik, penyusutan di lapis umum)
X.a("PORSI_BERSAMA_DAPUR","Porsi biaya bersama dapur outlet","Share of shared cost borne by the kitchen","%","TARIF","-","OP-E2.3",
    masuk="L2.E2.PORSI_BERSAMA",cat="Basis: jam kru dapur untuk SDM dan luas dapur untuk penyusutan; jumlah porsi semua engine paket harus utuh (L1.9.CEK_SDM_BERSAMA)")
X.a("PORSI_BERSAMA_RUANG_MAKAN","Porsi biaya bersama ruang makan","Share of shared cost borne by the dining room","%","TARIF","-","OP-E4.4",
    masuk="L2.E5.PORSI_BERSAMA",cat="Basis: jam pramusaji dan kasir untuk SDM dan luas ruang makan untuk penyusutan; jumlah porsi semua engine paket harus utuh")
X.a("PORSI_BERSAMA_GUDANG","Porsi biaya bersama gudang bahan","Share of shared cost borne by the ingredient stockroom","%","TARIF","-","OP-E1.3",
    masuk="L2.E1.PORSI_BERSAMA",cat="Basis: jam penerimaan dan penyimpanan untuk SDM dan luas gudang untuk penyusutan; jumlah porsi semua engine paket harus utuh")

# --- E1: belanja dan penerimaan bahan (OP-E1) dan opname (OP-E6)
X.a("HARGA_BELI_KG","Harga beli efektif per kg","Effective purchase price per kg","Rp/unit","TARIF","p","OP-E1.2",f"L2.E1.HARGA_LOKAL[p]",sifat="VAR",cat="Harga beli bersih dari bahan ditolak dan potongan faktur")
X.a("TOLAK_TERIMA_PCT","Porsi bahan ditolak saat terima","Share of goods rejected at receipt","%","TARIF","p","OP-E1.2","L2.E1.SELISIH_TERIMA_PCT[p]",sifat="VAR")
X.a("PORSI_PEMASOK","Porsi pembelian per pemasok","Purchase share by supplier","%","TARIF","p,r","OP-E1.2","L2.E1.PORSI_PRINSIPAL[p,r]")
X.a("LEAD_TIME_BAHAN","Waktu tunggu pesanan bahan","Ingredient order lead time","hari","KUANTITAS","p","OP-E1.1","L2.E1.LEAD_TIME[p]")
X.a("SIKLUS_PESAN_BAHAN","Siklus pemesanan bahan","Ingredient order cycle","hari","KUANTITAS","p","OP-E1.1","L2.E1.SIKLUS_PESAN[p]")
X.a("HARI_PAR_LEVEL","Hari par level (stok pengaman)","Par level days","hari","KUANTITAS","p","OP-E1.1","L2.E1.PENGAMAN[p]",cat="Par level = pemakaian harian dikali hari tutup")
X.a("HAPUS_UMUR_PCT","Bahan dibuang karena lewat umur simpan","Share discarded past shelf life","%","TARIF","p","OP-E1.4","L2.E1.HAPUS_PCT[p]",sifat="VAR")
X.a("WASTE_PCT","Waste dan selisih opname bahan","Ingredient waste and count variance","%","TARIF","p","OP-E6.1","L2.E1.SUSUT_PCT[p]",ue="var",sifat="VAR")
X.a("PEMENUHAN_DAPUR","Tingkat pemenuhan permintaan dapur","Kitchen fill rate","%","TARIF","p","OP-E1.1","L2.E1.PEMENUHAN[p,c=dapur outlet]")
X.a("ASAL_BAHAN","Asal bahan dapur: gudang sendiri atau beli luar","Ingredient origin: own stockroom or outside purchase","teks","TEKS","m","OP-E1.1; OP-E2.2",cat="Atribut anggota bahan E2: INTERNAL untuk bahan yang dipasok gudang E1 sendiri sebagai transfer; BELI untuk bahan yang dibeli langsung dari luar; hanya anggota INTERNAL masuk kuantitas keluar gudang dan cek transfer")
X.f("KIRIM_KE_DAPUR","Bahan keluar dari gudang sama dengan pembelian bahan dapur E2","Ingredients issued equal E2 ingredient purchases","unit","KUANTITAS","L2.E2.BELI_UNIT[m: L3.OPS33.ASAL_BAHAN=INTERNAL] / (L1.0.SATU + L1.17.SKEN_VOL)","p","OP-E1.1; OP-E2.2",
    masuk="L2.E1.VOL_PESAN[p,c=dapur outlet]",cat="Gudang E1 melayani dapur E2 sebagai kanal transfer internal; kuantitas keluar E1 sama dengan kuantitas beli E2. Pesanan dasar dibagi faktor skenario volume agar skenario volume tidak berlaku ganda")
X.a("PORSI_TRANSFER_DAPUR","Porsi penjualan gudang ke dapur sebagai transfer internal","Share of stockroom sales that are internal transfers to kitchen","%","TARIF","-","OP-E1.1; OP-E2.2",
    masuk="L2.E1.PORSI_INTERNAL[c=dapur outlet]",cat="Kanal dapur outlet seluruhnya transfer antar-engine; lapis umum mengeliminasi pendapatan, beban pokok, piutang, PPN, dan pembelian internal")
X.f("HARGA_JUAL_TRANSFER","Harga jual transfer gudang ke dapur","Stockroom transfer selling price to kitchen","Rp/unit","TARIF","L2.E1.HPP_UNIT[p] / (L1.0.SATU + L1.17.SKEN_HARGA)","p","OP-E1.1; OP-E3.2",
    masuk="L2.E1.HARGA[p,c=dapur outlet]",cat="Harga transfer = biaya rata-rata E1 dibagi faktor skenario harga, sehingga harga jual setelah faktor skenario harga sama dengan biaya per unit dan tidak ada laba antar-engine dalam persediaan")
X.a("LISTRIK_RUANG_DINGIN","Listrik ruang dingin dan gudang bahan","Cold room and stockroom power","Rp","MEMO","-","OP-E1.3","L2.E1.POOL_LISTRIK_DASAR",sifat="SEMI")
X.a("PEML_PENDINGIN","Pemeliharaan pendingin dan rak","Chiller and rack upkeep","Rp","MEMO","-","OP-E1.3","L2.E1.POOL_PEML_ALAT_DASAR",sifat="SEMI")
X.a("KEAMANAN_GUDANG","Keamanan dan kebersihan gudang bahan","Stockroom security and cleaning","Rp","MEMO","-","OP-E1.3","L2.E1.POOL_KEAMANAN_DASAR",sifat="TETAP")
X.a("MUTU_OPNAME","Mutu, kedaluwarsa, dan opname","Quality, expiry, and count cost","Rp","MEMO","-","OP-E6.2","L2.E1.POOL_MUTU_DASAR",sifat="TETAP")
X.a("ASURANSI_STOK","Asuransi persediaan bahan","Ingredient stock insurance","Rp","MEMO","-","OP-E1.3","L2.E1.POOL_ASURANSI_STOK_DASAR",sifat="TETAP")
X.a("UTIL_NORMAL_GUDANG","Utilisasi normal gudang bahan","Normal stockroom utilisation","%","TARIF","-","OP-E1.3","L2.E1.KAP_NORMAL")
X.k("STOK_FISIK","Stok fisik hasil opname","Physical stock from count","unit","KUANTITAS","p","OP-E6.2","Berita acara opname bahan")
X.c("CEK_STOK_FISIK","Cek stok buku sama dengan stok fisik","Book stock vs physical count check","L2.E1.STOK_UNIT[p] - L3.OPS33.STOK_FISIK[p]","p","OP-E6.2",cat="Selisih = waste dan kebocoran yang belum tercatat")
X.c("CEK_TRANSFER_RP","Cek nilai transfer: pendapatan internal E1 sama dengan pembelian bahan E2 dari gudang","Transfer value: E1 internal revenue vs E2 purchases from stockroom","L2.E1.IF_PDPT_INTERNAL - JUMLAH_m(L2.E2.BELI_RP[m: L3.OPS33.ASAL_BAHAN=INTERNAL])","-","OP-E1.1; OP-E2.2; OP-E3.2",
    cat="Hanya pembelian E2 dari gudang sendiri (anggota ASAL_BAHAN = INTERNAL), bukan seluruh pembelian E2. Harga jual transfer dan harga bahan di E2 diisi rumus dari biaya per unit E1 dengan faktor skenario harga dan skenario bahan dinetralkan, sehingga cek ini tanpa selisih juga saat skenario dipakai; syaratnya kanal dapur tanpa diskon, promo, dan retur")
X.c("CEK_BAHAN_KELUAR_MASUK","Cek bahan keluar E1 sama dengan bahan dibeli E2","Ingredients out of E1 vs bought by E2","JUMLAH_p(L2.E1.VOL_JUAL_P[p]) - JUMLAH_m(L2.E2.BELI_UNIT[m: L3.OPS33.ASAL_BAHAN=INTERNAL])","-","OP-E1.1; OP-E2.2",cat="Kuantitas keluar E1 sama dengan kuantitas masuk E2")

# --- E2: prep, resep, harga, penjualan
X.a("KAP_PREP_JAM","Kapasitas stasiun per jam (batch)","Station capacity per hour (batch)","unit","KUANTITAS","s","OP-E2.1","L2.E2.KAP_JAM[s]")
X.a("LINI_STASIUN","Jumlah lini per stasiun","Lines per station","unit","KUANTITAS","s","OP-E2.1","L2.E2.LINI[s]")
X.a("JAM_SHIFT_DAPUR","Jam efektif per shift","Effective hours per shift","jam","KUANTITAS","s","OP-E2.1","L2.E2.JAM_SHIFT[s]")
X.a("SHIFT_DAPUR","Shift per hari","Shifts per day","unit","KUANTITAS","s","OP-E2.1","L2.E2.SHIFT[s]")
X.a("HENTI_STASIUN","Waktu henti stasiun","Station downtime","%","TARIF","s","OP-E2.1","L2.E2.HENTI_PCT[s]")
X.a("KRU_PER_LINI","Kru per lini per shift","Crew per line per shift","orang","KUANTITAS","s","OP-E2.1","L2.E2.ORANG_PER_LINI[s]")
X.a("LOSS_PREP_PCT","Susut prep (kg masuk dikurangi kg hasil)","Prep loss share","%","TARIF","p","OP-E2.2","L2.E2.REJECT_PCT[p,s=persiapan dapur sentral]",sifat="VAR")
X.f("YIELD_PREP","Yield prep","Prep yield","%","TARIF","L1.0.SATU - L3.OPS33.LOSS_PREP_PCT[p]","p","OP-E2.2",ue="yl",cat="Yield = kg hasil dibagi kg masuk")
X.a("HARI_WIP_PREP","Hari bahan prep tersimpan","Prep holding days","hari","KUANTITAS","p","OP-E2.5","L2.E2.HARI_WIP[p]")
X.f("BIAYA_PER_KG_PREP","Biaya per kg hasil prep","Cost per kg of prep output","Rp/unit","TARIF","L2.E2.BIAYA_PROD[p] / L2.E2.OUTPUT_STASIUN[p,s=persiapan dapur sentral]","p","OP-E2.5")
X.f("PERSEDIAAN_PREP","Persediaan barang dalam proses dapur sentral","Prep work in process inventory","Rp","MEMO","JUMLAH_p(L2.E2.SALDO_WIP[p])","-","OP-E2.5",fr="F4",fsli="Persediaan barang dalam proses (dapur sentral)",cat="Memo; akun mengikuti baris engine")
X.a("GRAMASI","Gramasi bahan per porsi","Ingredient grams per portion","unit","KUANTITAS","p,m","OP-E3.1","L2.E2.RESEP[p,m]",cat="Dalam satuan stok bahan per porsi")
X.a("JAM_KRU_PORSI","Jam kru per porsi per stasiun","Crew hours per portion per station","jam","TARIF","p,s","OP-E3.1","L2.E2.JAM_ORANG_UNIT[p,s]",sifat="VAR")
X.a("ENERGI_PORSI","Energi per porsi per stasiun","Energy per portion per station","unit","TARIF","p,s,j","OP-E2.3","L2.E2.ENERGI_UNIT[p,s,j]",sifat="VAR")
X.a("HARGA_ENERGI_DAPUR","Harga energi dapur","Kitchen energy price","Rp/unit","TARIF","j","OP-E2.3","L2.E2.HARGA_ENERGI[j]")
X.a("PEML_ALAT_DAPUR","Pemeliharaan alat dapur","Kitchen equipment upkeep","Rp","MEMO","-","OP-E2.3","L2.E2.POOL_PEML_MESIN_DASAR",sifat="SEMI")
X.a("MUTU_HIGIENE","Higiene dan sanitasi dapur","Kitchen hygiene and sanitation","Rp","MEMO","-","OP-E2.3","L2.E2.POOL_MUTU_DASAR",sifat="TETAP")
X.a("AIR_DAPUR","Air dapur","Kitchen water","Rp","MEMO","-","OP-E2.3","L2.E2.POOL_AIR_DASAR",sifat="SEMI")
X.a("UTIL_NORMAL_DAPUR","Utilisasi normal dapur","Normal kitchen utilisation","%","TARIF","-","OP-E2.1","L2.E2.KAP_NORMAL")
X.a("OVERPORSI_PCT","Porsi berlebih terhadap resep","Over-portioning vs recipe","%","TARIF","m","OP-E6.1","L2.E2.SELISIH_PAKAI[m]",ue="var",sifat="VAR")
X.a("HARGA_MENU","Harga menu per saluran","Menu price by channel","Rp/unit","TARIF","p,c","OP-E3.5","L2.E2.HARGA[p,c]",cat="Harga tercatat bruto; komisi platform menjadi beban")
X.a("DISKON_PROMO_PCT","Diskon dan promo per saluran","Discount and promo by channel","%","TARIF","p,c","OP-E5.3","L2.E2.DISKON_PCT[p,c]")
X.a("VOID_PCT","Porsi void","Void share","%","TARIF","p,c","OP-E5.2","L2.E2.RETUR_PCT[p,c]")
X.a("TRANSAKSI_DINE_IN","Transaksi dine-in per zona","Dine-in transactions by zone","unit","KUANTITAS","t","OP-E5.1")
X.a("COVER_PER_TX","Cover per transaksi dine-in","Covers per dine-in transaction","orang","TARIF","t","OP-E4.1")
X.f("PERMINTAAN_COVER","Permintaan cover dine-in","Dine-in cover demand","orang","KUANTITAS","L3.OPS33.TRANSAKSI_DINE_IN[t] * L3.OPS33.COVER_PER_TX[t]","t","OP-E4.1",masuk="L2.E5.PERMINTAAN[t,c=dine-in]",ue="cap")
X.a("PORSI_PER_COVER","Porsi menu per cover dine-in","Portions per dine-in cover","unit","TARIF","p","OP-E5.1")
X.f("VOL_DINE_IN","Porsi dine-in dari cover yang terlayani","Dine-in portions from served covers","unit","KUANTITAS","JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c])) * L3.OPS33.PORSI_PER_COVER[p]","p","OP-E5.1; OP-E5.4",masuk="L2.E2.VOL_JUAL[p,c=dine-in]",cat="E5 membatasi cover lewat kapasitas; E2 menjual porsinya")
X.a("TRANSAKSI_TAKE_AWAY","Transaksi take-away","Take-away transactions","unit","KUANTITAS","-","OP-E5.1")
X.a("PORSI_TX_TA","Porsi per transaksi take-away","Portions per take-away transaction","unit","TARIF","p","OP-E5.1")
X.f("VOL_TAKE_AWAY","Porsi take-away","Take-away portions","unit","KUANTITAS","L3.OPS33.TRANSAKSI_TAKE_AWAY * L3.OPS33.PORSI_TX_TA[p]","p","OP-E5.4",masuk="L2.E2.VOL_JUAL[p,c=take-away]")
X.a("TRANSAKSI_DELIVERY","Transaksi delivery online","Online delivery transactions","unit","KUANTITAS","-","OP-E5.1")
X.a("PORSI_TX_DLV","Porsi per transaksi delivery","Portions per delivery transaction","unit","TARIF","p","OP-E5.1")
X.f("VOL_DELIVERY","Porsi delivery online","Online delivery portions","unit","KUANTITAS","L3.OPS33.TRANSAKSI_DELIVERY * L3.OPS33.PORSI_TX_DLV[p]","p","OP-E5.4",masuk="L2.E2.VOL_JUAL[p,c=delivery online]")
X.a("KOMISI_PLATFORM_PCT","Komisi platform delivery","Delivery platform commission rate","%","TARIF","-","OP-E5.3",sifat="VAR")
X.f("KOMISI_PLATFORM","Komisi platform atas penjualan delivery","Platform commission on delivery sales","Rp","SUBTOTAL","JUMLAH_p(L2.E2.PDPT_NETO[p,c=delivery online]) * L3.OPS33.KOMISI_PLATFORM_PCT","-","OP-E5.3; OP-E5.4",
    masuk="L2.E2.BEBAN_JUAL_LAIN[c=delivery online]",ue="com",fr="F5",fsli="Antarmuka",cat="Delivery dicatat bruto. Jalur yang dipilih: komisi platform masuk BEBAN_JUAL_LAIN engine persediaan BOM; L1.8.KOMISI_PCT untuk kanal delivery online harus dibiarkan kosong agar komisi tidak terhitung ganda")

# --- E5: kursi dan meja
X.a("KURSI","Kursi per zona","Seats per zone","unit","KUANTITAS","t","OP-E4.1","L2.E5.UNIT_FISIK[t]",ue="cap")
X.a("KURSI_TUTUP","Kursi tidak dapat dipakai","Seats out of service","unit","KUANTITAS","t","OP-E4.4","L2.E5.UNIT_TUTUP[t]")
X.a("HARI_TUTUP_OUTLET","Hari tutup dalam bulan","Closed days in month","hari","KUANTITAS","t","OP-E4.4","L2.E5.HARI_TUTUP[t]")
X.a("JAM_BUKA","Jam buka efektif per hari","Effective open hours per day","jam","KUANTITAS","t","OP-E4.1")
X.a("JAM_DUDUK","Jam duduk per cover","Seating hours per cover","jam","KUANTITAS","t","OP-E4.1")
X.f("PUTARAN_KURSI","Putaran kursi per hari","Seat turns per day","x","TARIF","L3.OPS33.JAM_BUKA[t] / L3.OPS33.JAM_DUDUK[t]","t","OP-E4.1; OP-E4.4",masuk="L2.E5.PUTARAN[t]")
X.a("BIAYA_LAYANAN_COVER","Biaya layanan per cover","Service charge per cover","Rp/unit","TARIF","t","OP-E4.1","L2.E5.TARIF[t,c=dine-in]",cat="Kosong bila tidak ada biaya layanan; pendapatan menu tetap milik E2")
X.a("PAKAI_PERLENGKAPAN","Perlengkapan meja per cover","Table supplies per cover","unit","TARIF","t","OP-E4.1","L2.E5.RESEP_UNIT[t,m=perlengkapan meja dan kebersihan]",sifat="VAR")
X.a("HARGA_PERLENGKAPAN","Harga perlengkapan meja","Table supplies price","Rp/unit","TARIF","-","OP-E4.1","L2.E5.HARGA_LOKAL[m=perlengkapan meja dan kebersihan]")
X.a("LISTRIK_RUANG_MAKAN","Listrik ruang makan","Dining room power","Rp","MEMO","-","OP-E4.4","L2.E5.POOL_LISTRIK_DASAR",sifat="SEMI")
X.a("AIR_RUANG_MAKAN","Air dan utilitas ruang makan","Dining room water and utilities","Rp","MEMO","-","OP-E4.4","L2.E5.POOL_AIR_DASAR",sifat="SEMI")
X.a("PEML_RUANG_MAKAN","Pemeliharaan bangunan dan furnitur","Dining area upkeep","Rp","MEMO","-","OP-E4.4","L2.E5.POOL_PEML_BANG_DASAR",sifat="SEMI")
X.a("KEBERSIHAN_RUANG","Kebersihan dan keamanan ruang makan","Dining cleaning and security","Rp","MEMO","-","OP-E4.4","L2.E5.POOL_KEBERSIHAN_DASAR",sifat="TETAP")
X.a("OKUPANSI_NORMAL_KURSI","Okupansi kursi normal","Normal seat occupancy","%","TARIF","-","OP-E4.4","L2.E5.OKUPANSI_NORMAL")
X.f("TAMU_PERGI","Tamu pergi karena kapasitas penuh","Guests turned away at capacity","orang","KUANTITAS","JUMLAH_t(JUMLAH_c(L2.E5.DITOLAK[t,c]))","-","OP-E4.3",ue="cap")
X.f("SEAT_TURNOVER","Seat turnover","Seat turns per period","x","TARIF","JUMLAH_c(L2.E5.TERJUAL[t,c]) / L2.E5.UNIT_TERSEDIA[t]","t","OP-E4.4")
X.f("REVPASH","Pendapatan per kursi tersedia","Revenue per available seat","Rp/unit","TARIF","(JUMLAH_p(L2.E2.PDPT_NETO[p,c=dine-in]) + JUMLAH_t(JUMLAH_c(L2.E5.PDPT_NETO[t,c]))) / JUMLAH_t(L2.E5.KAP_BULAN[t])","-","OP-E4.4",cat="Pembagi kapasitas kursi-putaran dari E5")
X.f("OKUPANSI_KURSI","Okupansi kursi","Seat occupancy","%","TARIF","L2.E5.OKUPANSI_TOTAL","-","OP-E4.4")
X.k("COVER_POS","Cover terlayani menurut POS per zona","Served covers per POS by zone","orang","KUANTITAS","t","OP-E4.1; OP-E4.3","Tutup harian POS (jumlah cover per zona)",
    cat="Pembanding aktual: cover yang benar-benar dilayani menurut POS")
X.c("CEK_KURSI_POS","Cek cover terlayani model sama dengan cover menurut POS","Modelled served covers vs POS covers check","JUMLAH_c(L2.E5.TERJUAL[t,c]) - L3.OPS33.COVER_POS[t]","t","OP-E4.1; OP-E4.3",
    cat="Selisih = tamu dihitung ganda, meja gabung, atau cover tidak tercatat di POS; kapasitas kursi sendiri dijaga E5 lewat pro rata permintaan")

# --- gabungan, unit economics, peta FSLI
X.f("TRANSAKSI_TOTAL","Transaksi per outlet","Transactions per outlet","unit","KUANTITAS","JUMLAH_t(L3.OPS33.TRANSAKSI_DINE_IN[t]) + L3.OPS33.TRANSAKSI_TAKE_AWAY + L3.OPS33.TRANSAKSI_DELIVERY","-","OP-E5.1",ue="tx")
X.f("PENDAPATAN_USAHA","Pendapatan usaha semua saluran","Revenue across channels","Rp","SUBTOTAL","JUMLAH_p(JUMLAH_c(L2.E2.PDPT_NETO[p,c])) + JUMLAH_t(JUMLAH_c(L2.E5.PDPT_NETO[t,c]))","-","OP-E5.4",fr="F1",fsli="Pendapatan usaha",cat="Memo gabungan E2 dan E5")
X.f("AVG_CHEQUE","Average cheque","Mean bill value","Rp/unit","TARIF","L3.OPS33.PENDAPATAN_USAHA / L3.OPS33.TRANSAKSI_TOTAL","-","OP-E5.1; OP-E5.4",ue="ch")
X.f("HARGA_TRANSFER","Harga transfer bahan dari E1 ke dapur","Transfer price of ingredients from E1","Rp/unit","TARIF","L2.E1.HPP_UNIT[p] / (L1.0.SATU + L1.17.SKEN_BAHAN)","m","OP-E3.2",masuk="L2.E2.HARGA_LOKAL[m: L3.OPS33.ASAL_BAHAN=INTERNAL]",cat="Harga dasar bahan E2 = biaya per unit E1 dibagi faktor skenario bahan; setelah dikali skenario bahan di E2, harga beli sama dengan harga jual transfer E1; padanan p di E1 dengan m di E2 menurut nama")
X.f("BIAYA_RESEP_PORSI","Biaya resep per porsi","Recipe cost per portion","Rp/unit","TARIF","JUMLAH_m(L2.E2.RESEP[p,m] * L3.OPS33.HARGA_TRANSFER[m] * (L1.0.SATU + L1.17.SKEN_BAHAN))","p","OP-E3.2")
X.f("FOOD_COST_PCT_TEORETIS","Food cost teoretis terhadap harga jual","Theoretical food cost share of price","%","TARIF","L3.OPS33.BIAYA_RESEP_PORSI[p] / L2.E2.HARGA_NETO[p]","p","OP-E3.4")
X.f("FOOD_COST_TEORETIS","Food cost teoretis","Theoretical food cost","Rp","MEMO","JUMLAH_p(L2.E2.VOL_JUAL_P[p] * L3.OPS33.BIAYA_RESEP_PORSI[p])","-","OP-E3.2",ue="th",fsli="Analisis")
X.f("FOOD_COST_AKTUAL","Food cost aktual (bahan terpakai dan susut)","Actual food cost","Rp","SUBTOTAL","JUMLAH_p(L2.E1.HPP_BARANG[p] + L2.E1.SUSUT_RP[p] + L2.E1.AFKIR[p])","-","OP-E6.3",fr="F2",fsli="Beban pokok penjualan",cat="Milik E1")
X.f("FOOD_COST_PCT_AKTUAL","Food cost aktual terhadap penjualan","Actual food cost share of sales","%","TARIF","L3.OPS33.FOOD_COST_AKTUAL / L3.OPS33.PENDAPATAN_USAHA","-","OP-E6.3")
X.f("FOOD_COST_PER_TX","Food cost per transaksi","Food cost per transaction","Rp/unit","TARIF","L3.OPS33.FOOD_COST_AKTUAL / L3.OPS33.TRANSAKSI_TOTAL","-","OP-E6.3",ue="fc")
X.f("SELISIH_FOOD_COST","Selisih food cost aktual dan teoretis","Actual vs theoretical food cost gap","Rp","MEMO","L3.OPS33.FOOD_COST_AKTUAL - L3.OPS33.FOOD_COST_TEORETIS","-","OP-E6.1; OP-E6.3",fsli="Analisis",cat="Selisih = waste, porsi berlebih, dan kebocoran")
X.f("PERSEDIAAN_BAHAN","Persediaan bahan makanan dan minuman","Food and beverage inventory","Rp","MEMO","JUMLAH_p(L2.E1.SALDO_DAGANG[p])","-","OP-E1.3; OP-E6.2",fr="F3",fsli="Persediaan bahan makanan dan minuman")
X.f("PRIME_COST_PCT","Prime cost terhadap penjualan","Prime cost share of sales","%","TARIF","(L3.OPS33.FOOD_COST_AKTUAL + L1.9.BIAYA_SDM[k=LANGSUNG]) / L3.OPS33.PENDAPATAN_USAHA","-","OP-E6.6")
X.f("BEBAN_KRU","Beban gaji kru","Crew payroll cost","Rp","MEMO","L1.9.BIAYA_SDM[k=LANGSUNG]","-","OP-E6.6",fr="F6",fsli="Beban gaji kru")
X.f("LABOUR_PER_TX","Labour per transaksi","Labour per transaction","Rp/unit","TARIF","L3.OPS33.BEBAN_KRU / L3.OPS33.TRANSAKSI_TOTAL","-","OP-E6.6",ue="lab")
X.f("BEBAN_SEWA","Beban sewa dan penyusutan hak guna outlet","Outlet lease and right-of-use cost","Rp","MEMO","L1.8.PENY_JUAL","-","OP-E6.6",fr="F7",fsli="Beban penjualan – penyusutan")
X.f("HUNIAN_RASIO","Hunian terhadap penjualan","Occupancy cost to sales","%","TARIF","L3.OPS33.BEBAN_SEWA / L3.OPS33.PENDAPATAN_USAHA","-","OP-E6.6",ue="occ")
X.f("KONTRIBUSI_OUTLET","Kontribusi outlet per bulan","Outlet monthly contribution","Rp","MEMO","L1.7.KONTRIBUSI - L3.OPS33.BEBAN_SEWA","-","OP-E5.4",ue="c",fsli="Analisis")
# tie
X.k("PAKAI_OPNAME_RP","Pemakaian bahan menurut opname","Ingredient usage from stock count","Rp","ARUS","-","OP-E6.3","Opname bahan dan faktur pembelian",akun="HPP",fsli="Beban pokok penjualan")
X.c("CEK_FOOD_COST","Cek food cost teoretis sama dengan pemakaian opname","Theoretical food cost vs count usage check","L3.OPS33.FOOD_COST_TEORETIS - L3.OPS33.PAKAI_OPNAME_RP","-","OP-E6.1; OP-E6.3","T1","Selisih struktural = waste, porsi, kebocoran")
X.k("TUTUP_HARIAN_POS","Penjualan menurut tutup harian POS semua saluran","POS daily close sales all channels","Rp","ARUS","-","OP-E5.4","Tutup harian POS",akun="PENJUALAN",fsli="Pendapatan usaha")
X.c("CEK_POS_GL","Cek penjualan POS sama dengan pendapatan buku besar","POS sales vs ledger revenue check","L3.OPS33.TUTUP_HARIAN_POS - L3.OPS33.PENDAPATAN_USAHA","-","OP-E5.4","T2","Delivery dicatat bruto, komisi di beban")
X.k("KG_TERIMA_OUTLET","Hasil prep diterima outlet","Prep output received by outlets","unit","KUANTITAS","p","OP-E2.2","Surat jalan dapur sentral dan penerimaan outlet")
X.c("CEK_DAPUR_SENTRAL","Cek kirim dapur sentral sama dengan terima outlet","Central kitchen dispatch vs outlet receipt","L2.E2.OUTPUT_STASIUN[p,s=persiapan dapur sentral] - L3.OPS33.KG_TERIMA_OUTLET[p]","p","OP-E2.2; OP-E2.5","T3")

# =====================================================================================
# OPS-42 distribusi BBM dan gas: E1 produk, E6 armada dan tabung
# =====================================================================================
Y = L3("OPS-42")
Y.d("PRODUK","Produk energi","Energy products","p","L2.E1.PRODUK","OP-E4.1","BBM industri; LPG tabung; gas curah. Milik E1: pembelian, stok, susut, pendapatan penjualan")
Y.d("KANAL","Segmen pelanggan","Customer segments","c","L2.E1.KANAL","OP-E4.1","pelanggan industri; agen dan pangkalan. Milik E1 untuk pendapatan")
Y.d("PRINSIPAL","Pemasok produk","Product suppliers","r","L2.E1.PRINSIPAL","OP-E1.2","pemasok utama; pemasok pendukung")
Y.d("ARMADA","Kelas armada","Fleet classes","v","L2.E6.ARMADA","OP-E5.1",
    "truk tangki BBM; truk dan skid gas; tabung beredar. Milik E6: biaya angkut, awak, BBM truk, servis, dan register tabung; tanpa pendapatan produk")
Y.d("KANAL_E6","Tujuan pengiriman armada","Fleet delivery destination","c","L2.E6.KANAL","OP-E5.1","pelanggan industri; agen dan pangkalan")
Y.d("BAHAN_OPS","Input operasi armada","Fleet operating inputs","m","L2.E6.BAHAN_OPS","OP-E5.2","solar; ban; pelumas")
Y.a("KELOMPOK_INPUT","Kelompok input operasi","Operating input groups","teks","TEKS","m","OP-E5.2","L2.E6.JENIS_INPUT",cat="Solar masuk BBM; ban dan pelumas masuk PERAWATAN")

# porsi biaya bersama per engine
Y.a("PORSI_BERSAMA_DEPOT","Porsi biaya bersama depot dan penjualan","Share of shared cost borne by depot and sales","%","TARIF","-","OP-E3.1",
    masuk="L2.E1.PORSI_BERSAMA",cat="Basis: jam kerja operator depot dan luas depot; jumlah porsi semua engine paket harus utuh (L1.9.CEK_SDM_BERSAMA)")
Y.a("PORSI_BERSAMA_ARMADA","Porsi biaya bersama armada dan tabung","Share of shared cost borne by fleet and cylinders","%","TARIF","-","OP-E5.2",
    masuk="L2.E6.PORSI_BERSAMA",cat="Basis: jam awak truk dan luas pool; jumlah porsi semua engine paket harus utuh")
# E1
Y.a("VOLUME_DIBUTUHKAN","Volume dipesan pelanggan","Customer ordered volume","unit","KUANTITAS","p,c","OP-E4.1; OP-E1.1","L2.E1.VOL_PESAN[p,c]",cat="Liter atau kg menurut produk")
Y.a("ALOKASI_PEMASOK","Alokasi volume dari pemasok","Supplier volume allocation","unit","KUANTITAS","p","OP-E1.3",ue="vol",cat="Batas volume jual")
Y.f("PEMENUHAN_ALOKASI","Tingkat pemenuhan menurut alokasi","Fill rate by allocation","%","TARIF","MIN(L1.0.SATU, L3.OPS42.ALOKASI_PEMASOK[p] / JUMLAH_c(L3.OPS42.VOLUME_DIBUTUHKAN[p,c]))","p,c","OP-E1.3",masuk="L2.E1.PEMENUHAN[p,c]")
Y.a("HARGA_BELI","Harga beli per unit","Purchase price per unit","Rp/unit","TARIF","p","OP-E1.2","L2.E1.HARGA_LOKAL[p]",sifat="VAR")
Y.a("PORSI_PEMASOK","Porsi pembelian per pemasok","Purchase share by supplier","%","TARIF","p,r","OP-E1.2","L2.E1.PORSI_PRINSIPAL[p,r]")
Y.a("UANG_MUKA_TEBUSAN","Uang muka tebusan dibayar belum diterima","Redemption advance paid not yet received","Rp","MEMO","r","OP-E1.2","L2.E1.UM_PRINSIPAL[r]",fr="F6",fsli="Uang muka pembelian")
Y.a("HARGA_JUAL","Harga jual per unit","Selling price per unit","Rp/unit","TARIF","p,c","OP-E4.2","L2.E1.HARGA[p,c]",sifat="VAR")
Y.f("SPREAD","Spread: harga jual neto dikurangi harga beli","Spread: net price less purchase price","Rp/unit","TARIF","L2.E1.HARGA_NETO[p] - L2.E1.HARGA_BELI[p]","p","OP-E4.2",ue="sp")
Y.f("MARGIN_UNIT_NET","Margin per unit setelah susut dan angkut","Margin per unit after loss and freight","Rp/unit","TARIF","L2.E1.MARGIN_UNIT[p] - L3.OPS42.ANGKUT_PER_UNIT[p]","p","OP-E4.2; OP-E5.6",ue="m",cat="Susut sudah di beban pokok; angkut dari E6")
Y.f("PENYESUAIAN_HARGA_HARI","Jeda penyesuaian harga","Price adjustment lag","hari","KUANTITAS","L2.E1.HARI_STOK[p]","p","OP-E3.5; OP-E4.2",ue="lag",cat="Stok lama dijual dengan harga beli lama sepanjang hari stok")
Y.f("HARI_PIUTANG","Hari piutang per segmen","Receivable days by segment","hari","KUANTITAS","L1.14.PIUTANG[c] / JUMLAH_p(L2.E1.PDPT_NETO[p,c]) * L1.1.HARI_KAL","c","OP-E4.3")
Y.a("SUSUT_TERIMA_PCT","Susut terima (liter DO dikurangi liter terima)","Receipt loss share","%","TARIF","p","OP-E2.1","L2.E1.SELISIH_TERIMA_PCT[p]",sifat="VAR")
Y.a("KLAIM_DITOLAK_PCT","Porsi klaim ditolak pemasok","Share of claims rejected by supplier","%","TARIF","r","OP-E2.3","L2.E1.TOLAK_PCT[r]")
Y.a("HARI_TAGIH_KLAIM","Hari tagih klaim pemasok","Supplier claim collection days","hari","KUANTITAS","r","OP-E2.3","L2.E1.HARI_TAGIH_KLAIM[r]")
Y.a("SUSUT_TANGKI_PCT","Susut tangki terhadap throughput","Tank loss share of throughput","%","TARIF","p","OP-E3.2",ue="loss",cat="Susut = susut dibagi throughput")
Y.a("SUSUT_ANGKUT_PCT","Susut angkut (liter isi dikurangi liter diterima)","Transport loss share","%","TARIF","p","OP-E5.3; OP-E5.5",ue="loss")
Y.f("SUSUT_PCT_GABUNG","Susut tangki dan angkut terhadap stok awal","Tank and transport loss over opening stock","%","TARIF","(L3.OPS42.SUSUT_TANGKI_PCT[p] + L3.OPS42.SUSUT_ANGKUT_PCT[p]) * L2.E1.VOL_JUAL_P[p] / AWAL(L2.E1.STOK_UNIT[p])","p","OP-E3.2; OP-E5.5",masuk="L2.E1.SUSUT_PCT[p]",cat="Susut terima, tangki, dan angkut masuk beban susut persediaan")
Y.f("SUSUT_PER_UNIT","Susut per unit jual","Loss per unit sold","%","TARIF","L2.E1.UNIT_SUSUT[p] / L2.E1.VOL_JUAL_P[p]","p","OP-E3.2")
Y.a("HARI_PENGAMAN","Hari stok pengaman","Safety stock days","hari","KUANTITAS","p","OP-E3.5","L2.E1.PENGAMAN[p]")
Y.a("LEAD_TIME_TEBUS","Waktu tunggu tebusan","Redemption lead time","hari","KUANTITAS","p","OP-E1.1","L2.E1.LEAD_TIME[p]")
Y.a("SIKLUS_TEBUS","Siklus pemesanan ke pemasok","Supplier order cycle","hari","KUANTITAS","p","OP-E1.1","L2.E1.SIKLUS_PESAN[p]")
Y.a("KAP_TANGKI","Kapasitas tangki dan ruang simpan","Tank and storage capacity","unit","KUANTITAS","-","OP-E3.1","L2.E1.KAP_RUANG")
Y.a("RUANG_PER_UNIT","Ruang simpan per unit produk","Storage space per product unit","unit","TARIF","p","OP-E3.1","L2.E1.RUANG_UNIT[p]")
Y.a("LISTRIK_DEPOT","Listrik pompa dan depot","Depot pump power","Rp","MEMO","-","OP-E3.1","L2.E1.POOL_LISTRIK_DASAR",sifat="SEMI")
Y.a("PEML_POMPA","Pemeliharaan pompa dan alat ukur","Pump and meter upkeep","Rp","MEMO","-","OP-E3.1","L2.E1.POOL_PEML_ALAT_DASAR",sifat="SEMI")
Y.a("PEML_TANGKI","Pemeliharaan tangki dan bangunan depot","Tank and depot upkeep","Rp","MEMO","-","OP-E3.1","L2.E1.POOL_PEML_BANG_DASAR",sifat="SEMI")
Y.a("KEAMANAN_DEPOT","Keamanan depot","Depot security","Rp","MEMO","-","OP-E3.1","L2.E1.POOL_KEAMANAN_DASAR",sifat="TETAP")
Y.a("TERA_DIPPING","Tera, dipping, dan opname","Calibration, dipping, and count","Rp","MEMO","-","OP-E3.5","L2.E1.POOL_MUTU_DASAR",sifat="TETAP")
Y.a("ASURANSI_DEPOT","Asuransi stok dan depot","Stock and depot insurance","Rp","MEMO","-","OP-E3.1","L2.E1.POOL_ASURANSI_STOK_DASAR",sifat="TETAP")
Y.a("UTIL_NORMAL_DEPOT","Utilisasi normal depot","Normal depot utilisation","%","TARIF","-","OP-E3.1","L2.E1.KAP_NORMAL")

# E6
Y.a("UNIT_MASUK","Unit masuk armada dan tabung","Units added to fleet","unit","KUANTITAS","v","OP-E6.5","L2.E6.UNIT_BELI[v]")
Y.a("UNIT_KELUAR","Unit keluar armada dan tabung","Units removed from fleet","unit","KUANTITAS","v","OP-E6.5","L2.E6.UNIT_LEPAS[v]")
Y.a("AWAK_PER_UNIT","Awak per truk","Crew per truck","orang","KUANTITAS","v","OP-E5.1","L2.E6.AWAK_UNIT[v]")
Y.a("TRIP_PER_HARI","Trip per truk per hari siap","Trips per truck per ready day","unit","TARIF","v","OP-E5.1","L2.E6.LAYANAN_HARI[v]")
Y.a("HARI_SERVIS","Hari truk tidak siap","Truck off days","hari","KUANTITAS","v","OP-E5.2","L2.E6.HARI_OFF[v]")
Y.a("HARI_LIBUR_OPERASI","Hari libur yang tetap beroperasi","Holiday days still operating","hari","KUANTITAS","v","OP-E5.1","L2.E6.HARI_LIBUR_JALAN[v]")
Y.a("KAP_ISI","Kapasitas isi per trip (tangki atau skid)","Fill capacity per trip","unit","KUANTITAS","v","OP-E5.1","L2.E6.KAP_MUATAN[v]",ue="drop")
Y.a("ISI_PER_TRIP","Liter atau kg isi per trip","Fill per trip","unit","TARIF","v,c","OP-E5.1","L2.E6.MUATAN_LAYANAN[v,c]")
Y.f("VOLUME_PER_TRIP","Volume per trip terhadap kapasitas","Volume per trip against capacity","%","TARIF","L2.E6.MUATAN_EFEKTIF[v,c] / L2.E6.KAP_MUATAN[v]","v,c","OP-E5.1",ue="drop")
Y.f("TRIP_BBM","Trip truk tangki BBM dari volume terkirim","BBM tanker trips from delivered volume","unit","KUANTITAS",
    "L2.E1.VOL_JUAL_BP[p=BBM industri,c] / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=BBM industri]) / L2.E6.MUATAN_EFEKTIF[v=truk tangki BBM,c]","c","OP-E5.1",
    masuk="L2.E6.VOL_LAYANAN[v=truk tangki BBM,c]",cat="Liter isi = liter diterima dibagi sisa setelah susut angkut")
Y.f("TRIP_GAS","Trip truk dan skid gas dari volume terkirim","Gas truck trips from delivered volume","unit","KUANTITAS",
    "(L2.E1.VOL_JUAL_BP[p=LPG tabung,c] / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=LPG tabung]) + L2.E1.VOL_JUAL_BP[p=gas curah,c] / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=gas curah])) / L2.E6.MUATAN_EFEKTIF[v=truk dan skid gas,c]","c","OP-E5.1",
    masuk="L2.E6.VOL_LAYANAN[v=truk dan skid gas,c]")
Y.a("KM_TRIP","Jarak per trip","Distance per trip","unit","TARIF","v,c","OP-E5.2","L2.E6.JARAK_LAYANAN[v,c]")
Y.a("KOSONG_BALIK","Porsi jarak kosong","Empty distance share","%","TARIF","v","OP-E5.2","L2.E6.KOSONG_PCT[v]")
Y.a("KONSUMSI_SOLAR","Solar truk per km","Truck diesel per km","unit","TARIF","v","OP-E5.2","L2.E6.STANDAR[v,m=solar]",sifat="VAR",cat="Km dan liter solar truk")
Y.a("HARGA_SOLAR","Harga solar truk","Truck diesel price","Rp/unit","TARIF","-","OP-E5.2","L2.E6.HARGA_LOKAL[m=solar]")
Y.a("BAN_PER_KM","Pemakaian ban per km","Tyre use per km","unit","TARIF","v","OP-E5.2","L2.E6.STANDAR[v,m=ban]")
Y.a("HARGA_BAN","Harga ban","Tyre price","Rp/unit","TARIF","-","OP-E5.2","L2.E6.HARGA_LOKAL[m=ban]")
Y.a("SERVIS_KM","Servis dan suku cadang per km","Service and parts per km","Rp/unit","TARIF","v","OP-E5.2","L2.E6.SERVIS_KM[v]")
Y.a("UJ_TRIP","Uang jalan per trip","Trip allowance","Rp/unit","TARIF","v,c","OP-E5.2","L2.E6.UJ_LAYANAN[v,c]")
Y.a("PREMI_TRIP","Premi awak per trip","Crew premium per trip","Rp/unit","TARIF","v,c","OP-E5.2","L2.E6.PREMI_LAYANAN[v,c]")
Y.a("PREMI_ASURANSI","Premi asuransi per unit per tahun","Insurance premium per unit per year","Rp/unit","TARIF","v","OP-E5.2","L2.E6.PREMI_UNIT_TAHUN[v]")
Y.a("IZIN_KIR","Izin, uji berkala, dan pajak kendaraan","Permits, inspection, and vehicle tax","Rp","MEMO","-","OP-E5.2","L2.E6.POOL_IZIN_DASAR",sifat="TETAP")
Y.a("BENGKEL_POOL","Pemeliharaan pool dan bengkel","Garage and workshop upkeep","Rp","MEMO","-","OP-E5.2","L2.E6.POOL_BENGKEL_DASAR",sifat="SEMI")
Y.a("TELEMATIKA","Telematika dan pelacakan","Telematics and tracking","Rp","MEMO","-","OP-E5.2","L2.E6.POOL_TELEMATIKA_DASAR",sifat="TETAP")
Y.a("UTILITAS_POOL","Utilitas pool","Garage utilities","Rp","MEMO","-","OP-E5.2","L2.E6.POOL_UTILITAS_DASAR",sifat="SEMI")
Y.a("UTIL_NORMAL_ARMADA","Utilisasi normal armada","Normal fleet utilisation","%","TARIF","-","OP-E5.1","L2.E6.KAP_NORMAL")
Y.f("ANGKUT_PER_UNIT","Angkut per unit terkirim","Freight per delivered unit","Rp/unit","TARIF","JUMLAH_v(L2.E6.HPP[v]) / JUMLAH_p(L2.E1.VOL_JUAL_P[p])","p","OP-E5.2",ue="fr",cat="Biaya trip dibagi volume terkirim")
Y.f("BIAYA_ANGKUTAN","Beban pokok angkutan","Freight cost of sales","Rp","MEMO","JUMLAH_v(L2.E6.HPP[v])","-","OP-E5.2",fr="F4",fsli="Beban pokok – angkutan")
# tabung dan deposit
Y.a("TABUNG_KELUAR","Tabung keluar ke pelanggan","Cylinders issued to customers","unit","KUANTITAS","c","OP-E6.1")
Y.a("TABUNG_KEMBALI","Tabung kembali dari pelanggan","Cylinders returned","unit","KUANTITAS","c","OP-E6.2")
Y.k("TABUNG_GUDANG","Tabung di gudang","Cylinders in warehouse","unit","KUANTITAS","-","OP-E6.3","Register tabung")
Y.k("TABUNG_BENGKEL","Tabung di bengkel","Cylinders in workshop","unit","KUANTITAS","-","OP-E6.3","Register tabung")
Y.f("TABUNG_DI_PELANGGAN","Tabung di tangan pelanggan","Cylinders at customers","unit","MEMO","AWAL(L3.OPS42.TABUNG_DI_PELANGGAN) + JUMLAH_c(L3.OPS42.TABUNG_KELUAR[c]) - JUMLAH_c(L3.OPS42.TABUNG_KEMBALI[c])","-","OP-E6.3",fsli="Analisis")
Y.f("PUTARAN_TABUNG","Perputaran tabung","Cylinder turnover","x","TARIF","JUMLAH_c(L3.OPS42.TABUNG_KEMBALI[c]) / L2.E6.UNIT_AKHIR[v=tabung beredar]","-","OP-E6.5")
Y.k("DEPOSIT_TABUNG_GL","Saldo deposit tabung pelanggan","Cylinder deposit balance","Rp","SALDO","-","OP-E6.4","Buku besar deposit tabung",fr="F8",akun="K5_JAMINAN",fsli="Uang jaminan pelanggan")
Y.f("ASET_TABUNG_TRUK","Nilai buku aset tabung, skid, dan truk","Net book value of cylinders, skids, and trucks","Rp","MEMO","JUMLAH_a(L1.11.NILAI_BUKU[a])","-","OP-E6.5",fr="F7",fsli="Aset tetap")
Y.f("MODAL_TERTANAM","Modal tertanam: persediaan, uang muka, dan aset beredar","Capital employed","Rp","MEMO","JUMLAH_p(L2.E1.SALDO_DAGANG[p]) + JUMLAH_r(L2.E1.UM_PRINSIPAL[r]) + L3.OPS42.ASET_TABUNG_TRUK","-","OP-E6.5",ue="cap",fsli="Analisis")
Y.f("PENDAPATAN_BBM_GAS","Pendapatan penjualan BBM dan gas","Fuel and gas sales revenue","Rp","SUBTOTAL","JUMLAH_p(JUMLAH_c(L2.E1.PDPT_NETO[p,c]))","-","OP-E5.6",fr="F1",fsli="Pendapatan usaha – penjualan BBM dan gas")
Y.f("HPP_PEMBELIAN","Beban pokok pembelian produk","Product purchase cost of sales","Rp","SUBTOTAL","JUMLAH_p(L2.E1.HPP_BARANG[p])","-","OP-E1.2; OP-E5.6",fr="F2",fsli="Beban pokok penjualan")
Y.f("NILAI_SUSUT","Beban susut persediaan","Inventory loss expense","Rp","SUBTOTAL","JUMLAH_p(L2.E1.SUSUT_RP[p])","-","OP-E2.1; OP-E3.2",fr="F3",fsli="Beban pokok – susut persediaan")
Y.f("PERSEDIAAN_ENERGI","Persediaan BBM dan gas","Fuel and gas inventory","Rp","SUBTOTAL","JUMLAH_p(L2.E1.SALDO_DAGANG[p])","-","OP-E2.4",fr="F5",fsli="Persediaan BBM dan gas")
Y.f("PIUTANG_KLAIM","Piutang klaim kurang terima","Short-receipt claims receivable","Rp","MEMO","JUMLAH_r(L2.E1.PIUTANG_PRINSIPAL[r])","-","OP-E2.3",fsli="Piutang klaim")
# tie
Y.k("STOK_DIPPING","Stok akhir menurut dipping","Closing stock by dipping","unit","KUANTITAS","p","OP-E3.1","Berita acara dipping tangki")
Y.c("CEK_KESEIMBANGAN_LITER","Cek keseimbangan liter: stok awal tambah terima kurang jual kurang susut","Volume balance check","L2.E1.STOK_UNIT[p] - L3.OPS42.STOK_DIPPING[p]","p","OP-E3.1; OP-E3.2","T1")
Y.k("LITER_DO","Liter DO pemasok","Supplier delivery order volume","unit","KUANTITAS","p","OP-E2.1","Delivery order pemasok")
Y.c("CEK_DO_TERIMA","Cek liter DO sama dengan terima tambah susut terima","DO volume vs receipt plus receipt loss","L3.OPS42.LITER_DO[p] - L2.E1.BELI_UNIT[p]","p","OP-E2.1; OP-E2.3","T2")
Y.c("CEK_TABUNG","Cek tabung gudang, pelanggan, dan bengkel sama dengan register","Cylinder location vs register check","L2.E6.UNIT_AKHIR[v=tabung beredar] - L3.OPS42.TABUNG_GUDANG - L3.OPS42.TABUNG_BENGKEL - L3.OPS42.TABUNG_DI_PELANGGAN","-","OP-E6.3","T3","Selisih = tabung hilang")
Y.c("CEK_VOLUME_E1_E6_BBM","Cek volume BBM keluar E1 sama dengan muatan E6","BBM volume out of E1 vs E6 load","JUMLAH_c(L2.E1.VOL_JUAL_BP[p=BBM industri,c]) / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=BBM industri]) - JUMLAH_c(L2.E6.VOL_BP[v=truk tangki BBM,c] * L2.E6.MUATAN_EFEKTIF[v=truk tangki BBM,c])","-","OP-E5.1; OP-E5.3",cat="Kuantitas keluar E1 sama dengan kuantitas masuk E6")
Y.c("CEK_VOLUME_E1_E6_GAS","Cek volume gas keluar E1 sama dengan muatan E6","Gas volume out of E1 vs E6 load","JUMLAH_c(L2.E1.VOL_JUAL_BP[p=LPG tabung,c] / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=LPG tabung]) + L2.E1.VOL_JUAL_BP[p=gas curah,c] / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=gas curah])) - JUMLAH_c(L2.E6.VOL_BP[v=truk dan skid gas,c] * L2.E6.MUATAN_EFEKTIF[v=truk dan skid gas,c])","-","OP-E5.1; OP-E5.3",cat="Kuantitas keluar E1 sama dengan kuantitas masuk E6")

# =====================================================================================
# OPS-39 kargo dan forwarding: E6 moda dan carrier, E1 gudang konsolidasi dan jasa
# =====================================================================================
Z = L3("OPS-39")
Z.d("ARMADA","Moda layanan (kelas layanan carrier)","Service modes","v","L2.E6.ARMADA","OP-E2.1",
    "laut FCL; laut LCL konsolidasi; udara; darat dan domestik; pickup dan trucking lokal. Milik E6: pendapatan dan biaya freight carrier serta trucking pihak ketiga; aset sendiri kosong")
Z.d("KANAL","Pelanggan","Customers","c","L2.E6.KANAL","OP-E1.1","pelanggan kontrak; pelanggan spot")
Z.d("KANAL_E1","Pelanggan gudang konsolidasi","Consolidation customers","c","L2.E1.KANAL","OP-E3.1","pelanggan kontrak; pelanggan spot")
Z.d("PRODUK_E1","Kargo konsolidasi","Consolidated cargo","p","L2.E1.PRODUK","OP-E3.1",
    "kargo konsolidasi. Milik E1: kapasitas, jam handling, dan pool gudang; kargo milik pelanggan sehingga harga beli dan harga jual dikosongkan")
Z.d("AKTIVITAS_E1","Aktivitas gudang konsolidasi","Consolidation warehouse activities","s","L2.E1.AKTIVITAS","OP-E3.1","terima dan cek; simpan dan konsolidasi; stuffing dan muat")
Z.d("LAYANAN_E1","Jasa pendukung","Support services","v","L2.E1.LAYANAN","OP-E4.1",
    "jasa kepabeanan dan dokumen; jasa agen tujuan; jasa handling konsolidasi. Milik E1: pendapatan dan biaya jasa; tarif freight tetap di E6")
# porsi biaya bersama per engine
Z.a("PORSI_BERSAMA_FREIGHT","Porsi biaya bersama operasi freight","Share of shared cost borne by freight operations","%","TARIF","-","OP-E6.1",
    masuk="L2.E6.PORSI_BERSAMA",cat="Basis: jam staf operasi dan dokumen freight; jumlah porsi semua engine paket harus utuh (L1.9.CEK_SDM_BERSAMA)")
Z.a("PORSI_BERSAMA_GUDANG_KONSOL","Porsi biaya bersama gudang konsolidasi dan jasa","Share of shared cost borne by consolidation warehouse and services","%","TARIF","-","OP-E3.3",
    masuk="L2.E1.PORSI_BERSAMA",cat="Basis: jam kru gudang dan luas gudang; jumlah porsi semua engine paket harus utuh")
# E6
Z.a("BERAT_AKTUAL","Berat aktual per shipment","Actual weight per shipment","unit","KUANTITAS","v,c","OP-E1.1")
Z.a("VOLUME_M3","Volume per shipment","Cargo volume per shipment","unit","KUANTITAS","v,c","OP-E1.1")
Z.a("FAKTOR_VOLUMETRIK","Faktor berat volumetrik","Volumetric weight factor","unit","TARIF","v","OP-E1.2")
Z.f("CW_SHIPMENT","Chargeable weight per shipment","Chargeable weight of each shipment","unit","KUANTITAS","MAKS(L3.OPS39.BERAT_AKTUAL[v,c], L3.OPS39.VOLUME_M3[v,c] * L3.OPS39.FAKTOR_VOLUMETRIK[v])","v,c","OP-E1.2",masuk="L2.E6.MUATAN_LAYANAN[v,c]",ue="cw",cat="Maksimum dari berat aktual dan berat volumetrik")
Z.a("VOL_SHIPMENT","Shipment per moda dan pelanggan","Shipments by mode and customer","unit","KUANTITAS","v,c","OP-E1.1","L2.E6.VOL_LAYANAN[v,c]")
Z.a("KAP_RUANG","Kapasitas kontainer atau ruang dipesan","Booked container or space capacity","unit","KUANTITAS","v","OP-E2.1","L2.E6.KAP_MUATAN[v]")
Z.a("PORSI_CARRIER","Porsi diangkut carrier atau vendor","Share carried by carriers or vendors","%","TARIF","v,c","OP-E2.1","L2.E6.SUBKON_PCT[v,c]",cat="Forwarder tanpa armada sendiri mengisi seluruh porsi")
Z.f("LOAD_FACTOR","Isi kontainer terhadap kapasitas","Container load factor","%","TARIF","L2.E6.MUATAN_EFEKTIF[v,c] / L2.E6.KAP_MUATAN[v]","v,c","OP-E2.3",ue="lf")
Z.a("TARIF_JUAL_KG","Sell rate per kg chargeable","Sell rate per chargeable kg","Rp/unit","TARIF","v,c","OP-E1.3",sifat="VAR")
Z.a("TARIF_BELI_KG","Buy rate per kg chargeable","Buy rate per chargeable kg","Rp/unit","TARIF","v,c","OP-E1.3",sifat="VAR")
Z.f("HARGA_SHIPMENT","Sell rate per shipment","Selling rate for each shipment","Rp/unit","TARIF","L3.OPS39.TARIF_JUAL_KG[v,c] * L2.E6.MUATAN_EFEKTIF[v,c]","v,c","OP-E1.3; OP-E5.3",masuk="L2.E6.HARGA[v,c]",ue="rev",fr="F1",cat="Pendapatan dicatat bruto; margin dihitung lewat beban carrier")
Z.f("BUY_SHIPMENT","Buy rate per shipment","Buying rate for each shipment","Rp/unit","TARIF","L3.OPS39.TARIF_BELI_KG[v,c] * L2.E6.MUATAN_EFEKTIF[v,c]","v,c","OP-E1.3; OP-E6.1",masuk="L2.E6.TARIF_VENDOR[v,c]",ue="buy",fr="F2")
Z.a("BIAYA_TAMBAHAN","Biaya tambahan ditagih per shipment","Surcharge billed per shipment","Rp/unit","TARIF","v,c","OP-E1.4","L2.E6.TAMBAHAN_UNIT[v,c]")
Z.f("GP_SHIPMENT","GP per shipment","Gross profit of each shipment","Rp/unit","TARIF","L2.E6.MARGIN_LAYANAN[v]","v","OP-E5.3",ue="gp")
Z.f("GP_PER_KG","GP per kg chargeable","GP per chargeable kg","Rp/unit","TARIF","L2.E6.MARGIN_LAYANAN[v] / JUMLAH_c(L2.E6.MUATAN_EFEKTIF[v,c])","v","OP-E5.3")
# E1 gudang konsolidasi
Z.f("M3_KONSOL","Volume konsolidasi dari shipment LCL","Consolidated volume from LCL shipments","unit","KUANTITAS","L2.E6.VOL_BP[v=laut LCL konsolidasi,c] * L3.OPS39.VOLUME_M3[v=laut LCL konsolidasi,c]","c","OP-E3.2",
    masuk="L2.E1.VOL_PESAN[p,c]",cat="Kuantitas keluar E6 menjadi kuantitas masuk gudang E1. Kargo milik pelanggan: hanya pool gudang E1 yang dipakai; harga beli, harga jual, saldo persediaan, dan pendapatan penjualan barang E1 untuk produk ini harus kosong")
Z.a("PEMENUHAN_KONSOL","Porsi kargo konsolidasi yang ditangani","Share of consolidated cargo handled","%","TARIF","c","OP-E3.2","L2.E1.PEMENUHAN[p,c]")
Z.a("JAM_HANDLING","Jam handling per unit konsolidasi per aktivitas","Handling hours per unit by activity","jam","TARIF","p,s","OP-E3.3","L2.E1.JAM_ORANG_UNIT[p,s]",ue="loc",sifat="VAR",cat="Kru langsung seluruhnya di E1; E6 tidak mengisi awak")
Z.a("BOBOT_MASUK_GUDANG","Porsi arus masuk per aktivitas","Inbound flow share by activity","%","TARIF","s","OP-E3.2","L2.E1.BOBOT_MASUK[s]")
Z.a("BOBOT_KELUAR_GUDANG","Porsi arus keluar per aktivitas","Outbound flow share by activity","%","TARIF","s","OP-E3.2","L2.E1.BOBOT_KELUAR[s]")
Z.a("LINI_GUDANG","Titik kerja per aktivitas","Work points per activity","unit","KUANTITAS","s","OP-E3.3","L2.E1.LINI[s]")
Z.a("KAP_JAM_GUDANG","Kapasitas per jam per titik kerja","Capacity per hour per work point","unit","KUANTITAS","s","OP-E3.3","L2.E1.KAP_JAM[s]")
Z.a("JAM_SHIFT_GUDANG","Jam efektif per shift","Effective hours per shift","jam","KUANTITAS","s","OP-E3.3","L2.E1.JAM_SHIFT[s]")
Z.a("SHIFT_GUDANG","Shift per hari","Shifts per day","unit","KUANTITAS","s","OP-E3.3","L2.E1.SHIFT[s]")
Z.a("ORANG_PER_TITIK","Operator per titik kerja","Operators per work point","orang","KUANTITAS","s","OP-E3.3","L2.E1.ORANG_PER_LINI[s]")
Z.a("LISTRIK_GUDANG","Listrik gudang konsolidasi","Consolidation warehouse power","Rp","MEMO","-","OP-E3.3","L2.E1.POOL_LISTRIK_DASAR",sifat="SEMI")
Z.a("PEML_GUDANG","Pemeliharaan gudang","Warehouse upkeep","Rp","MEMO","-","OP-E3.3","L2.E1.POOL_PEML_BANG_DASAR",sifat="SEMI")
Z.a("KEAMANAN_GUDANG","Keamanan dan kebersihan gudang","Warehouse security and cleaning","Rp","MEMO","-","OP-E3.3","L2.E1.POOL_KEAMANAN_DASAR",sifat="TETAP")
Z.a("ASURANSI_GUDANG","Asuransi gudang dan kargo","Warehouse and cargo insurance","Rp","MEMO","-","OP-E3.3","L2.E1.POOL_ASURANSI_STOK_DASAR",sifat="TETAP")
Z.a("UTIL_NORMAL_GUDANG","Utilisasi normal gudang","Normal warehouse utilisation","%","TARIF","-","OP-E3.3","L2.E1.KAP_NORMAL")
Z.a("PORSI_KEPABEANAN","Porsi shipment yang memakai jasa kepabeanan","Share of shipments using customs service","%","TARIF","-","OP-E4.1")
Z.f("VOL_KEPABEANAN","Volume jasa kepabeanan dan dokumen","Customs and documentation service volume","unit","KUANTITAS",
    "L3.OPS39.PORSI_KEPABEANAN * JUMLAH_c(L2.E6.VOL_BP[v=laut FCL,c] + L2.E6.VOL_BP[v=laut LCL konsolidasi,c] + L2.E6.VOL_BP[v=udara,c])","-","OP-E4.1",masuk="L2.E1.VOL_JASA[v=jasa kepabeanan dan dokumen]")
Z.a("PORSI_AGEN","Porsi shipment yang memakai agen tujuan","Share of shipments using destination agent","%","TARIF","-","OP-E5.2")
Z.f("VOL_AGEN","Volume jasa agen tujuan","Destination agent service volume","unit","KUANTITAS",
    "L3.OPS39.PORSI_AGEN * JUMLAH_c(L2.E6.VOL_BP[v=laut FCL,c] + L2.E6.VOL_BP[v=laut LCL konsolidasi,c] + L2.E6.VOL_BP[v=udara,c] + L2.E6.VOL_BP[v=darat dan domestik,c])","-","OP-E5.2",masuk="L2.E1.VOL_JASA[v=jasa agen tujuan]")
Z.f("VOL_HANDLING","Volume jasa handling konsolidasi","Consolidation handling service volume","unit","KUANTITAS","JUMLAH_p(L2.E1.VOL_JUAL_P[p])","-","OP-E3.3",masuk="L2.E1.VOL_JASA[v=jasa handling konsolidasi]")
Z.a("TARIF_JASA","Tarif jasa pendukung","Support service rate","Rp/unit","TARIF","v","OP-E4.2","L2.E1.TARIF_JASA[v]",sifat="VAR")
Z.a("BIAYA_JASA","Biaya langsung jasa: behandle, pelabuhan, agen","Direct service cost: inspection, port, agent","Rp/unit","TARIF","v","OP-E4.3","L2.E1.BIAYA_JASA_UNIT[v]",sifat="VAR",cat="Biaya pelabuhan yang tidak ditagih ke pelanggan")
# peta FSLI dan UE
Z.f("PENDAPATAN_FORWARDING","Pendapatan usaha jasa forwarding","Forwarding service revenue","Rp","SUBTOTAL","JUMLAH_v(JUMLAH_c(L2.E6.PDPT_NETO[v,c])) + JUMLAH_v(L2.E1.PDPT_JASA[v])","-","OP-E6.3; OP-E6.4",fsli="Pendapatan usaha – jasa forwarding",cat="Bruto bila forwarder menetapkan harga; neto dilihat dari GP")
Z.f("BIAYA_PIHAK_KETIGA","Biaya pihak ketiga","Third-party cost","Rp","SUBTOTAL","JUMLAH_v(L2.E6.SEWA_VENDOR[v]) + JUMLAH_v(L2.E1.HPP_JASA[v])","-","OP-E6.1; OP-E5.3",ue="cost",fsli="Beban pokok pendapatan")
Z.f("BEBAN_CARRIER","Beban pokok freight carrier","Freight carrier cost of revenue","Rp","SUBTOTAL","JUMLAH_v(L2.E6.SEWA_VENDOR[v])","-","OP-E6.1",fr="F2",fsli="Beban pokok – freight carrier")
Z.f("BEBAN_TRUCKING_HANDLING","Beban trucking, handling, dan pelabuhan","Trucking, handling, and port cost","Rp","SUBTOTAL","L2.E6.SEWA_VENDOR[v=pickup dan trucking lokal] + JUMLAH_v(L2.E1.HPP_JASA[v]) + JUMLAH_p(L2.E1.BIAYA_LAYAN[p])","-","OP-E3.1; OP-E3.3",ue="loc",fr="F3",fsli="Beban pokok – trucking dan handling")
Z.f("PENDAPATAN_F1","Pendapatan forwarding bruto","Gross forwarding revenue","Rp","MEMO","L3.OPS39.PENDAPATAN_FORWARDING","-","OP-E5.3",fr="F1",fsli="Pendapatan usaha – jasa forwarding")
Z.f("PIUTANG_USAHA","Piutang usaha shipment ditutup belum tertagih","Trade receivables of closed shipments","Rp","MEMO","JUMLAH_c(L1.14.PIUTANG[c])","-","OP-E5.3",fr="F5",fsli="Piutang usaha")
Z.a("TALANGAN_BULAN","Bea dan pajak dibayar atas nama pelanggan per bulan","Duties paid on behalf of customers","Rp/bulan","MEMO","-","OP-E4.4",masuk="L1.14.TALANGAN",cat="Bukan pendapatan dan bukan beban; masuk ke piutang dana talangan di lapis umum")
Z.a("HARI_TAGIH_TALANGAN","Hari tagih talangan","Disbursement collection days","hari","KUANTITAS","-","OP-E4.4",masuk="L1.14.HARI_TAGIH_TALANGAN")
Z.f("TALANGAN_MODEL","Piutang talangan menurut model","Modelled disbursement receivable","Rp","MEMO","L3.OPS39.TALANGAN_BULAN * L3.OPS39.HARI_TAGIH_TALANGAN / L1.1.HARI_KAL","-","OP-E4.4; OP-E6.4",ue="wc",fsli="Piutang talangan pelanggan")
Z.k("TALANGAN_GL","Saldo piutang talangan menurut GL","Disbursement receivable per GL","Rp","SALDO","-","OP-E6.4","Buku besar piutang talangan",fr="F4",akun="PIUTANG_TALANGAN",fsli="Piutang talangan pelanggan")
Z.c("CEK_TALANGAN","Cek talangan model sama dengan saldo piutang talangan","Disbursement model vs receivable balance","L3.OPS39.TALANGAN_MODEL - L3.OPS39.TALANGAN_GL","-","OP-E4.4; OP-E6.4","T2","Talangan tidak masuk pendapatan")
Z.k("BIAYA_PER_SHIPMENT","Biaya carrier per nomor shipment","Carrier cost by shipment number","Rp","ARUS","v","OP-E6.1","Sistem operasi per nomor shipment",akun="ARM_SEWA_VENDOR",fsli="Beban pokok – freight carrier")
Z.c("CEK_BIAYA_YATIM","Cek biaya carrier per shipment sama dengan beban pokok","Shipment cost vs carrier cost of revenue","L2.E6.SEWA_VENDOR[v] - L3.OPS39.BIAYA_PER_SHIPMENT[v]","v","OP-E6.1","T1","Tidak ada biaya yatim")
Z.f("GP_PENAWARAN","GP menurut penawaran","GP at quotation","Rp","MEMO","JUMLAH_c(L3.OPS39.VOL_SHIPMENT[v,c] * (L3.OPS39.TARIF_JUAL_KG[v,c] - L3.OPS39.TARIF_BELI_KG[v,c]) * L2.E6.MUATAN_EFEKTIF[v,c])","v","OP-E1.3",fsli="Analisis")
Z.c("CEK_GP_FINAL","Cek GP final sama dengan GP penawaran","Final GP vs quoted GP","JUMLAH_c(L2.E6.VOL_BP[v,c]) * L2.E6.MARGIN_LAYANAN[v] - L3.OPS39.GP_PENAWARAN[v]","v","OP-E5.3; OP-E6.5","T3","Selisih ditelusuri per shipment")
Z.k("BIAYA_AKTUAL_CARRIER","Biaya aktual carrier belum ditagih","Actual carrier cost not yet billed","Rp","ARUS","-","OP-E6.5","Tagihan carrier dan nota debit",akun="ARM_SEWA_VENDOR",fsli="Beban pokok – freight carrier")
Z.f("BIAYA_TAK_TERTAGIH","Biaya aktual dikurangi biaya dibebankan","Actual cost less cost charged","Rp","MEMO","L3.OPS39.BIAYA_AKTUAL_CARRIER - JUMLAH_v(L2.E6.SEWA_VENDOR[v])","-","OP-E6.5",ue="leak",fsli="Analisis")
Z.a("PORSI_BELUM_TAGIH","Porsi biaya carrier ditutup tanpa tagihan","Share of carrier cost closed without invoice","%","TARIF","-","OP-E6.5")
Z.f("AKRUAL_CARRIER","Akrual biaya carrier menurut model","Modelled carrier cost accrual","Rp","MEMO","L3.OPS39.PORSI_BELUM_TAGIH * JUMLAH_v(L2.E6.SEWA_VENDOR[v])","-","OP-E6.5",fr="F6",fsli="Akrual biaya carrier")
Z.k("AKRUAL_CARRIER_GL","Saldo akrual biaya carrier menurut GL","Carrier accrual per GL","Rp","SALDO","-","OP-E6.5","Buku besar akrual",akun="AKRUAL",fsli="Akrual biaya carrier")
Z.c("CEK_AKRUAL_CARRIER","Cek akrual model sama dengan GL","Accrual model vs GL","L3.OPS39.AKRUAL_CARRIER - L3.OPS39.AKRUAL_CARRIER_GL","-","OP-E6.5")
Z.k("M3_GUDANG_TERIMA","Volume diterima gudang konsolidasi","Volume received at consolidation warehouse","unit","KUANTITAS","c","OP-E3.2","Tanda terima gudang")
Z.c("CEK_KARGO_BUKAN_MILIK","Cek kargo pelanggan tidak menjadi pendapatan atau persediaan barang dagang","Customer cargo is not merchandise revenue or inventory check","JUMLAH_p(JUMLAH_c(L2.E1.PDPT_NETO[p,c])) + JUMLAH_p(L2.E1.SALDO_DAGANG[p]) + JUMLAH_p(L2.E1.HPP_BARANG[p])","-","OP-E3.1; OP-E3.2",
    cat="Harus kosong: gudang konsolidasi hanya jasa tanpa kepemilikan barang. Bila terisi, harga jual atau harga beli E1 terisi")
Z.c("CEK_KONSOL_KELUAR_MASUK","Cek volume LCL keluar E6 sama dengan terima gudang E1","LCL volume out of E6 vs E1 receipt","L2.E1.VOL_JUAL_BP[p,c] - L3.OPS39.M3_GUDANG_TERIMA[c]","c","OP-E3.2",cat="Kuantitas keluar sama dengan kuantitas masuk")

# =====================================================================================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K12.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for k in BARU: w.writerow(AKUN[k])

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil, reject, dan susut",
        "8":"penjualan","9":"SDM dan upah","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
NONKEU = {
 "OPS-39": {"OP-E5.1": "hari transit adalah data jadwal operasi; tidak menggerakkan uang atau kuantitas pada templat ini"},
 "OPS-33": {},
 "OPS-42": {},
}
BELUM_MAN = {}
for kode, tab in (("OPS-33","L3-OPS-33"),("OPS-39","L3-OPS-39"),("OPS-42","L3-OPS-42")):
    rows = ROWS[tab]; idx = {}
    for r in rows:
        for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
        for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
        for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
    fp = os.path.join(PETA, f"PETA-{kode}.csv")
    rin = list(csv.DictReader(open(fp, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
    for p in rin:
        rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
        if p["langkah"] in BELUM_MAN.get(kode, {}):
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[kode][p["langkah"]]
        elif rs:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
            bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
            p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
        elif p["langkah"] in NONKEU[kode]:
            p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[kode][p["langkah"]]
        else:
            p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
    with open(fp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
    print("PETA", kode, len(rin), "belum:", belum)
