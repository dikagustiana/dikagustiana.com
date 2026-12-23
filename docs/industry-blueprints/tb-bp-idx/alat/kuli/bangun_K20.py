"""K20: lapis 3 PRD-61 (perakitan kendaraan dan mesin, engine konversi BOM), PRD-71 (farmasi, engine konversi BOM),
PRD-60 (kedirgantaraan dan pertahanan, engine proyek POC) dan OPS-63 (konsultan dan jasa TI, engine jam tertagih dan engine proyek POC), beserta PETA.
Blok engine (royalti, rabat dan retur, hak pengembalian, PPnBM, cadangan usang, kapitalisasi pengembangan) ada di alat/tambal_k20_blok.py;
garansi dan kapitalisasi E2 ada di alat/tambal_e2e3_blok.py. Skrip ini hanya mengisinya dari lapis 3.
Menulis registry-L3-PRD-61.csv, registry-L3-PRD-71.csv, registry-L3-PRD-60.csv, registry-L3-OPS-63.csv, akun-tambahan-K20.csv dan keempat PETA. Tanpa angka bisnis.
Pakai: python3 -I bangun_K20.py [folder bp] [folder peta]"""
import csv, os, re, sys

BP = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/kerja/bp"
PETA = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/kerja/peta"
exec(open("/home/claude/alat/kuli/K18_bersama.py", encoding="utf-8").read())
exec(open("/home/claude/alat/kuli/K20_bersama.py", encoding="utf-8").read())
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
ENG = {"E2": "engine konversi BOM", "E7": "engine proyek", "E8": "engine jam tertagih"}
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

for f in [os.path.join(BP, "akun-tb-usulan.csv")] + sorted(os.path.join(BP, x) for x in os.listdir(BP) if re.fullmatch(r"akun-tambahan-K\d+\.csv", x) and x != "akun-tambahan-K20.csv"):
    for a in csv.DictReader(open(f, encoding="utf-8")): A(a["kunci"], a["nama"], a["lapis"], a["jenis"])
for k, n, l, j in AKUN_K18 + AKUN_K20: A(k, n, l, j)

class L3:
    def __init__(s, kode):
        s.kd = kode; s.T = "L3-" + kode; s.P = "L3." + kode.replace("-", "")
    def id(s, nm): return f"{s.P}.{nm}"
    def d(s, nm, lid, len_, dim, masuk, lk, cat):
        R(s.T, s.id(nm), 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)
    def a(s, nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", fr="", sifat="", cat="", akun="", fsli="", bag=3):
        R(s.T, s.id(nm), bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, sifat=sifat, cat=cat, akun=akun, fsli=fsli)
    def f(s, nm, lid, len_, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", fsli="", cat="", akun="", bag=3):
        R(s.T, s.id(nm), bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, fsli=fsli, cat=cat, akun=akun)
    def k(s, nm, lid, len_, sat, ars, dim, lk, src, ue="", fr="", cat="", akun="", fsli=""):
        R(s.T, s.id(nm), 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fr, cat=cat, akun=akun, fsli=fsli)
    def c(s, nm, lid, len_, rumus, dim, lk, tie="", cat=""):
        R(s.T, s.id(nm), 16, lid, len_, "Rp", "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=lk, cat=cat)
    def z(s, nm, cell, lid, len_, sat, ars, dim, lk, ue="", sifat="", cat="", bag=3):
        """Isian lapis 3 langsung ke sel ASUMSI engine (rumus tunggal tanpa transformasi); dimensi ikut sel."""
        s.a(nm, lid, len_, sat, ars, dim, lk, masuk=cell, ue=ue, sifat=sifat, cat=cat, bag=bag)

def fsli_rows(X, FS, memo_ids, extra=None):
    """Baris peta FSLI: F<n> -> rumus; SUBTOTAL bila bukan memo."""
    extra = extra or {}
    for n, (rm, lk, fs) in FS.items():
        X.f(f"FSLI_{n}", fs + " (peta)", fs + " (map)", "Rp", "MEMO" if n in memo_ids else "SUBTOTAL", rm, "-", lk, fr=f"F{n}", fsli=fs, **extra.get(n, {}))

# =====================================================================================
# PRD-61 perakitan kendaraan dan mesin: engine konversi BOM (E2)
# =====================================================================================
X = L3("PRD-61"); P = X.P; E = "L2.E2"; U = "unit rakitan"; SP = "suku cadang purna jual"; KIT = "kit terurai impor"
X.d("PRODUK", "Produk perakitan", "Assembly products", "p", E + ".PRODUK", "PR-E1.1",
    "unit rakitan; suku cadang purna jual; milik engine konversi BOM. Suku cadang adalah varian produk: dibeli jadi atau dibuat, dijual lewat jaringan dealer, bukan engine terpisah")
X.d("STASIUN", "Pusat kerja pabrik", "Plant work centres", "s", E + ".STASIUN", "PR-E3.1", "press dan las; cat; rakit dan uji akhir; milik engine konversi BOM")
X.d("KANAL", "Saluran penjualan", "Sales channels", "c", E + ".KANAL", "PR-E6.1", "dealer resmi; penjualan armada; milik engine konversi BOM")
X.d("BAHAN", "Komponen dan bahan", "Components and materials", "m", E + ".BAHAN", "PR-E1.3",
    "komponen lokal; kit terurai impor; suku cadang beli jadi; cat dan bahan habis; milik engine konversi BOM. Kit terurai impor dikenai bea masuk yang masuk harga pokok persediaan")
X.d("ENERGI", "Jenis energi pabrik", "Plant energy types", "j", E + ".JENIS_ENERGI", "PR-E3.4", "listrik pabrik; milik engine konversi BOM")

# --- kapasitas dan lini
X.z("LINI_PUSAT", E + ".LINI", "Lini atau mesin per pusat kerja", "Lines or machines per work centre", "unit", "KUANTITAS", "s", "PR-E1.2")
X.z("KAP_JAM_PUSAT", E + ".KAP_JAM", "Kapasitas pusat kerja per jam", "Work centre capacity per hour", "unit", "KUANTITAS", "s", "PR-E1.2")
X.z("JAM_SHIFT_PUSAT", E + ".JAM_SHIFT", "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", "PR-E3.1")
X.z("SHIFT_PUSAT", E + ".SHIFT", "Shift per hari", "Shifts per day", "unit", "KUANTITAS", "s", "PR-E3.1")
X.z("HENTI_PUSAT", E + ".HENTI_PCT", "Waktu henti pusat kerja", "Work centre downtime", "%", "TARIF", "s", "PR-E4.4")
X.z("ORANG_PUSAT", E + ".ORANG_PER_LINI", "Operator per lini per shift", "Operators per line per shift", "orang", "KUANTITAS", "s", "PR-E4.1")
X.z("KAP_NORMAL_PABRIK", E + ".KAP_NORMAL", "Utilisasi normal pabrik", "Normal plant utilisation", "%", "TARIF", "-", "PR-E1.2", ue="util")
X.z("JAM_MESIN_UNIT_PS", E + ".JAM_MESIN_UNIT", "Jam mesin per unit menurut pusat kerja", "Machine hours per unit by work centre", "jam", "TARIF", "p,s", "PR-E3.4", sifat="VAR",
    cat="Kosong untuk suku cadang beli jadi, yang tidak melewati pusat kerja")
X.z("JAM_ORANG_UNIT_PS", E + ".JAM_ORANG_UNIT", "Jam orang per unit menurut pusat kerja", "Labour hours per unit by work centre", "jam", "TARIF", "p,s", "PR-E4.1", ue="hrs", sifat="VAR")
X.z("REJECT_PS", E + ".REJECT_PCT", "Reject dan rework menurut pusat kerja", "Reject and rework by work centre", "%", "TARIF", "p,s", "PR-E3.2; PR-E4.3", ue="rej", sifat="VAR",
    cat="Reject di atas normal menjadi beban kerugian produksi abnormal lewat afkir dan selisih, bukan biaya persediaan")
X.z("REWORK_PRODUK", E + ".REWORK_PCT", "Porsi pemakaian bahan untuk rework", "Material share used in rework", "%", "TARIF", "p", "PR-E3.3; PR-E5.4", sifat="VAR")
X.z("ENERGI_PS", E + ".ENERGI_UNIT", "Listrik per unit menurut pusat kerja", "Power per unit by work centre", "unit", "TARIF", "p,s,j", "PR-E3.4", sifat="VAR")
X.z("HARGA_LISTRIK", E + ".HARGA_ENERGI", "Harga listrik pabrik", "Plant power price", "Rp/unit", "TARIF", "j", "PR-E3.4", sifat="VAR")
X.z("LISTRIK_POOL", E + ".POOL_LISTRIK_DASAR", "Listrik dan utilitas pabrik tetap", "Fixed plant power and utilities", "Rp", "MEMO", "-", "PR-E3.4", sifat="SEMI")
X.z("PEML_MESIN_POOL", E + ".POOL_PEML_MESIN_DASAR", "Pemeliharaan mesin press, las, dan lini rakit", "Press, welding, and assembly line upkeep", "Rp", "MEMO", "-", "PR-E4.4", sifat="SEMI")
X.z("PEML_BANGUNAN_POOL", E + ".POOL_PEML_BANG_DASAR", "Pemeliharaan bangunan pabrik", "Plant building upkeep", "Rp", "MEMO", "-", "PR-E4.4", sifat="TETAP")
X.z("MUTU_POOL", E + ".POOL_MUTU_DASAR", "Mutu, uji tipe, dan fasilitas uji", "Quality, type test, and test facilities", "Rp", "MEMO", "-", "PR-E5.1", sifat="TETAP")
X.z("ASURANSI_POOL", E + ".POOL_ASURANSI_PABRIK_DASAR", "Asuransi pabrik", "Plant insurance", "Rp", "MEMO", "-", "PR-E4.4", sifat="TETAP")
X.z("PORSI_BERSAMA_PABRIK", E + ".PORSI_BERSAMA", "Porsi biaya bersama pabrik", "Plant share of shared cost", "%", "TARIF", "-", "PR-E4.5",
    cat="Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang ditanggung engine; paket berengine tunggal memakai seluruhnya")

# --- komponen, kit impor, bea masuk
X.a("RESEP_UNIT_LOKAL", "Komponen lokal per unit rakitan", "Local components per assembled unit", "unit", "KUANTITAS", "-", "PR-E1.3", masuk=E + ".RESEP[p=" + U + ",m=komponen lokal]",
    cat="Hasil ledakan BOM: jumlah komponen per unit dalam satuan beli; susut standar lewat reject dan rework")
X.a("RESEP_UNIT_KIT", "Kit terurai impor per unit rakitan", "Imported knocked-down kits per assembled unit", "unit", "KUANTITAS", "-", "PR-E1.3", masuk=E + ".RESEP[p=" + U + ",m=" + KIT + "]")
X.a("RESEP_UNIT_CAT", "Cat dan bahan habis per unit rakitan", "Paint and consumables per assembled unit", "unit", "KUANTITAS", "-", "PR-E3.4", masuk=E + ".RESEP[p=" + U + ",m=cat dan bahan habis]")
X.a("RESEP_SUKU_CADANG", "Suku cadang beli jadi per unit suku cadang dijual", "Bought-in part per part sold", "unit", "KUANTITAS", "-", "PR-E7.4", masuk=E + ".RESEP[p=" + SP + ",m=suku cadang beli jadi]",
    cat="Suku cadang beli jadi dijual kembali tanpa pengolahan: koefisien resep sama dengan satuan jual")
X.z("SELISIH_PAKAI_M", E + ".SELISIH_PAKAI", "Selisih pakai terhadap BOM", "Usage variance against BOM", "%", "TARIF", "m", "PR-E1.3", sifat="VAR")
X.a("HARGA_KOMPONEN", "Harga komponen lokal per satuan", "Local component price per unit", "Rp/unit", "TARIF", "-", "PR-E2.1", masuk=E + ".HARGA_LOKAL[m=komponen lokal]", sifat="VAR")
X.a("HARGA_CAT", "Harga cat dan bahan habis per satuan", "Paint and consumable price per unit", "Rp/unit", "TARIF", "-", "PR-E2.1", masuk=E + ".HARGA_LOKAL[m=cat dan bahan habis]", sifat="VAR")
X.a("HARGA_SUKU_CADANG_BELI", "Harga suku cadang beli jadi per satuan", "Bought-in part price per unit", "Rp/unit", "TARIF", "-", "PR-E2.1", masuk=E + ".HARGA_LOKAL[m=suku cadang beli jadi]", sifat="VAR")
X.a("HARGA_PABEAN_KIT", "Nilai pabean kit per satuan dalam dolar", "Customs value of kit per unit in USD", "USD/unit", "TARIF", "-", "PR-E2.2", sifat="VAR", cat="Dasar bea masuk; kurs dari lapis umum")
X.a("TARIF_BEA_KIT", "Tarif bea masuk atas kit terurai impor", "Import duty rate on knocked-down kits", "%", "TARIF", "-", "PR-E2.2", ue="duty",
    cat="Bea masuk ikut harga pokok persediaan; tarif menurut klasifikasi tarif kit dan fasilitas kepabeanan, perlu dikonfirmasi ke aturan berlaku")
X.f("HARGA_KIT_DARAT", "Harga kit termasuk bea masuk dalam dolar", "Landed kit price including duty in USD", "USD/unit", "TARIF", "L3.PRD61.HARGA_PABEAN_KIT * (L1.0.SATU + L3.PRD61.TARIF_BEA_KIT)", "-", "PR-E2.2; PR-E2.3",
    masuk=E + ".HARGA_USD[m=" + KIT + "]", ue="mat", cat="Harga pendaratan = nilai pabean ditambah bea masuk; PPN impor mengikuti pembelian lapis umum (PPN masukan), bukan dimodelkan terpisah")
X.z("DIO_BAHAN_M", E + ".DIO_BAHAN", "Hari persediaan komponen dan bahan", "Component and material stock days", "hari", "KUANTITAS", "m", "PR-E1.3",
    cat="Kit terurai impor ditimbun lebih lama dari komponen lokal; hari menurut bahan")
X.z("USANG_BAHAN", E + ".USANG_BAHAN_PCT", "Porsi komponen berlebih yang diperkirakan usang", "Share of excess components expected obsolete", "%", "TARIF", "m", "PR-E1.4",
    cat="Model berhenti atau pesanan batal membuat komponen usang; cadangan dibukukan sebagai beban pokok")
X.z("DIO_JADI_PRODUK", E + ".DIO_JADI", "Hari persediaan unit jadi dan suku cadang", "Finished unit and spare part stock days", "hari", "KUANTITAS", "p", "PR-E5.5", ue="wc")
X.z("HARI_WIP_PRODUK", E + ".HARI_WIP", "Hari barang dalam proses", "Work in process days", "hari", "KUANTITAS", "p", "PR-E3.5")
X.z("USANG_JADI", E + ".USANG_JADI_PCT", "Porsi unit jadi dan suku cadang yang diperkirakan usang", "Share of finished units and parts expected obsolete", "%", "TARIF", "p", "PR-E7.4", ue="obs",
    cat="Suku cadang lambat bergerak atau model dihentikan; nilai buku dikurangi nilai bersih terealisasi dibebankan")
X.z("AFKIR_PRODUK", E + ".PENGHAPUSAN_PCT", "Porsi persediaan jadi dihapus per bulan", "Share of finished stock written off per month", "%", "TARIF", "p", "PR-E5.2", sifat="VAR")

# --- penjualan, insentif dealer, PPnBM
X.z("VOL_JUAL_PC", E + ".VOL_JUAL", "Unit diserahkan ke saluran", "Units delivered by channel", "unit", "KUANTITAS", "p,c", "PR-E6.2", ue="mix",
    cat="Pendapatan diakui saat kendali beralih ke dealer, sesuai berita acara serah")
X.z("HARGA_DAFTAR", E + ".HARGA", "Harga daftar per unit menurut saluran", "List price per unit by channel", "Rp/unit", "TARIF", "p,c", "PR-E6.1", sifat="VAR")
X.z("INSENTIF_DEALER", E + ".DISKON_PCT", "Diskon volume dan insentif dealer", "Volume discount and dealer incentive", "%", "TARIF", "p,c", "PR-E6.3", ue="inc", sifat="VAR",
    cat="Mengurangi harga transaksi; saldo terutang ke dealer ada di blok rabat dan retur engine")
X.z("HARI_INSENTIF", E + ".HARI_LIAB_DISKON", "Hari insentif dealer terutang sebelum dikreditkan", "Days dealer incentives stay accrued", "hari", "KUANTITAS", "p", "PR-E6.3")
X.z("RETUR_DEALER", E + ".RETUR_PCT", "Unit dikembalikan dealer", "Units returned by dealers", "%", "TARIF", "p,c", "PR-E6.3", sifat="VAR")
X.z("PORSI_INTERNAL_PC", E + ".PORSI_INTERNAL", "Porsi penjualan ke pihak berelasi dalam grup", "Share of sales to related parties in the group", "%", "TARIF", "c", "PR-E6.1")
X.z("PPNBM_TARIF_PRODUK", E + ".PPNBM_TARIF", "Tarif PPnBM atas harga neto unit kena", "Luxury-goods tax rate on net price of taxable units", "%", "TARIF", "p", "PR-E6.7", ue="ppnbm",
    cat="PPnBM dipungut pabrikan dari pembeli dan disetor: pungutan, bukan pendapatan dan bukan biaya. Tarif dan dasar perlu dikonfirmasi ke aturan berlaku")
X.z("HARI_SETOR_PPNBM_PRODUK", E + ".HARI_SETOR_PPNBM", "Hari antara pemungutan dan penyetoran PPnBM", "Days between collection and remittance of luxury-goods tax", "hari", "KUANTITAS", "p", "PR-E6.7")

# --- garansi dan recall
X.a("GARANSI_PER_UNIT", "Estimasi biaya garansi per unit terjual", "Estimated warranty cost per unit sold", "Rp/unit", "TARIF", "p", "PR-E7.3", sifat="VAR",
    cat="Dari riwayat klaim: tingkat klaim dikali biaya per klaim; beban saat unit terjual, bukan biaya persediaan")
X.a("PELUANG_RECALL", "Peluang unit terjual terkena kampanye recall", "Probability that a unit sold is covered by a recall campaign", "%", "TARIF", "p", "PR-E7.2", sifat="VAR")
X.a("BIAYA_RECALL_UNIT", "Biaya perbaikan recall per unit terdampak", "Recall repair cost per affected unit", "Rp/unit", "TARIF", "p", "PR-E7.2", sifat="VAR")
X.f("GARANSI_RECALL_UNIT", "Provisi garansi dan recall per unit terjual", "Warranty and recall provision per unit sold", "Rp/unit", "TARIF",
    "L3.PRD61.GARANSI_PER_UNIT[p] + L3.PRD61.PELUANG_RECALL[p] * L3.PRD61.BIAYA_RECALL_UNIT[p]", "p", "PR-E7.2; PR-E7.3", masuk=E + ".GARANSI_UNIT", ue="war",
    cat="Garansi dan recall berbagi provisi yang sama: peluang recall dikali biaya per unit terdampak ditambahkan ke garansi per unit")
X.z("GARANSI_PAKAI_PRODUK", E + ".GARANSI_PAKAI_PCT", "Porsi saldo provisi garansi dan recall yang dipakai per bulan", "Share of warranty and recall provision used per month", "%", "TARIF", "p", "PR-E7.3")

# --- peta unit economics
X.f("MARGIN_UNIT_MEMO", "Laba kotor per unit", "Gross profit per unit", "Rp/unit", "TARIF", "L2.E2.MARGIN_UNIT[p=" + U + "]", "-", "PR-E6.4; PR-E6.5", ue="gm")
X.f("HARGA_NETO_MEMO", "Harga neto per unit rakitan", "Net price per assembled unit", "Rp/unit", "TARIF", "L2.E2.HARGA_NETO[p=" + U + "]", "-", "PR-E6.1; PR-E6.3", ue="asp")
X.f("BIAYA_UNIT_MEMO", "Biaya unit persediaan per unit rakitan", "Inventory cost per assembled unit", "Rp/unit", "TARIF", "L2.E2.HPP_UNIT[p=" + U + "]", "-", "PR-E1.5; PR-E5.5; PR-E6.5", ue="cu",
    cat="Bahan, konversi, dan overhead; garansi tidak ikut karena beban saat jual")
X.f("MARGIN_SUKU_CADANG", "Laba kotor per suku cadang", "Gross profit per spare part", "Rp/unit", "TARIF", "L2.E2.MARGIN_UNIT[p=" + SP + "]", "-", "PR-E7.4; PR-E7.5", ue="sp")
X.f("BIAYA_SUKU_CADANG", "Beban pokok per suku cadang", "Cost of sales per spare part", "Rp/unit", "TARIF", "L2.E2.HPP_UNIT[p=" + SP + "]", "-", "PR-E7.6", ue="sc")
X.f("MIX_UNIT", "Porsi unit rakitan dalam unit terjual", "Share of assembled units in units sold", "%", "TARIF",
    "L2.E2.VOL_JUAL_P[p=" + U + "] / JUMLAH_p(L2.E2.VOL_JUAL_P[p])", "-", "PR-E1.1", ue="mix")
X.f("BAHAN_UNIT", "Bahan dan komponen per unit rakitan", "Materials and components per assembled unit", "Rp/unit", "TARIF",
    "JUMLAH_m(L2.E2.BIAYA_BAHAN[p=" + U + ",m]) / L2.E2.VOL_PROD[p=" + U + "]", "-", "PR-E2.3; PR-E1.3", ue="mat")
X.f("BEA_UNIT", "Bea masuk kit per unit rakitan", "Import duty on kits per assembled unit", "Rp/unit", "TARIF",
    "L3.PRD61.RESEP_UNIT_KIT * L3.PRD61.HARGA_PABEAN_KIT * L3.PRD61.TARIF_BEA_KIT * L1.1.KURS", "-", "PR-E2.2", ue="duty")
X.f("JAM_ORANG_UNIT_MEMO", "Jam orang per unit rakitan", "Labour hours per assembled unit", "jam", "KUANTITAS",
    "L2.E2.JAM_ORANG_P[p=" + U + "] / L2.E2.VOL_PROD[p=" + U + "]", "-", "PR-E4.1; PR-E4.5", ue="hrs")
X.f("UTIL_MEMO", "Utilisasi pusat kerja penentu", "Bottleneck work centre utilisation", "%", "TARIF", "L2.E2.UTIL_PENENTU", "-", "PR-E1.2; PR-E4.4", ue="util")
X.f("KURS_BEDA_MEMO", "Efek kurs atas kit impor terhadap kurs catat", "FX effect on imported kits against booking rate", "Rp", "MEMO",
    "L2.E2.HARGA_USD[m=" + KIT + "] * L2.E2.BELI_UNIT[m=" + KIT + "] * (L1.1.KURS - L3.PRD61.KURS_CATAT)", "-", "PR-E2.5", ue="fx", fsli="Beban (pendapatan) selisih kurs",
    cat="Memo di luar beban pokok; arus laba rugi kurs ada di lapis umum")
X.a("KURS_CATAT", "Kurs pencatatan kit impor", "Booking exchange rate of imported kits", "Rp/unit", "TARIF", "-", "PR-E2.5", cat="Kurs saat kit dicatat; kurs bayar dari lapis umum")
X.f("PERKAKAS_PENY_UNIT", "Penyusutan pabrik per unit sebagai pendekatan amortisasi perkakas", "Plant depreciation per unit as proxy for tooling amortisation", "Rp/unit", "TARIF",
    "(L1.11.PENY_TUJUAN[u=PABRIK] * L2.E2.PORSI_BERSAMA) / JUMLAH_p(L2.E2.VOL_PROD[p])", "-", "PR-E8.3", ue="tool",
    cat="Perkakas khusus model dicatat sebagai aset berlabel kelas di L1.11 dan disusutkan lewat pool penyusutan pabrik; amortisasi per unit menurut volume umur model belum ada di engine (kandidat naik lapis)")

FS = {  # nomor: (rumus, langkah, fsli)
 1: ("JUMLAH_c(L2.E2.PDPT_NETO[p=" + U + ",c])", "PR-E6.4", "Pendapatan penjualan unit"),
 2: ("JUMLAH_c(L2.E2.PDPT_NETO[p=" + SP + ",c])", "PR-E7.5", "Pendapatan suku cadang dan servis"),
 3: ("L2.E2.HPP[p=" + U + "]", "PR-E6.5", "Beban pokok penjualan unit"),
 4: ("JUMLAH_m(L2.E2.SALDO_BAHAN[m]) - L2.E2.SALDO_BAHAN[m=suku cadang beli jadi]", "PR-E2.4", "Persediaan komponen dan bahan baku"),
 5: ("JUMLAH_p(L2.E2.SALDO_WIP[p])", "PR-E3.5; PR-E4.5", "Persediaan barang dalam proses"),
 6: ("L2.E2.SALDO_JADI[p=" + U + "]", "PR-E5.5", "Persediaan unit jadi"),
 7: ("L2.E2.SALDO_BAHAN[m=suku cadang beli jadi] + L2.E2.SALDO_JADI[p=" + SP + "]", "PR-E7.4", "Persediaan suku cadang"),
 8: ("L2.E2.BELI_RP[m=" + KIT + "] * L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN", "PR-E2.2", "Pajak dibayar di muka (PPN, PPh impor)"),
 9: ("JUMLAH_c(L1.14.PIUTANG[c])", "PR-E6.6", "Piutang usaha – dealer"),
 10: ("JUMLAH_p(L2.E2.LIAB_DISKON[p])", "PR-E6.3", "Liabilitas insentif dan diskon dealer"),
 11: ("JUMLAH_p(L2.E2.SALDO_GARANSI[p])", "PR-E7.3", "Provisi garansi dan recall"),
 12: ("JUMLAH_a(L1.11.ADP[a])", "PR-E8.2", "Perkakas dan cetakan dalam pengerjaan"),
 13: ("JUMLAH_a(L1.11.NILAI_BUKU[a])", "PR-E8.3", "Perkakas dan cetakan (neto)"),
 14: ("L2.E2.POOL_PENY", "PR-E8.4", "Beban amortisasi perkakas dalam beban pokok"),
 15: ("JUMLAH_p(L2.E2.AFKIR[p]) + L2.E2.IDLE + L2.E2.VARIANS", "PR-E3.6", "Beban kerugian produksi abnormal"),
 16: ("L3.PRD61.KURS_BEDA_MEMO", "PR-E2.5", "Beban (pendapatan) selisih kurs"),
 17: ("JUMLAH_p(L2.E2.BEBAN_GARANSI[p])", "PR-E7.3", "Beban garansi dan recall"),
 18: ("L2.E2.HPP[p=" + SP + "]", "PR-E7.6", "Beban pokok suku cadang"),
 19: ("L2.E2.BEBAN_USANG", "PR-E1.4; PR-E7.4", "Beban penurunan nilai persediaan usang"),
 20: ("MAKS(L1.0.NOL, L3.PRD61.FSLI_13 - L3.PRD61.TERPULIH_AKT)", "PR-E8.5", "Beban penurunan nilai perkakas"),
 21: ("JUMLAH_p(L2.E2.UTANG_PPNBM[p])", "PR-E6.7", "Utang PPnBM dan pajak keluaran"),
}
CAT61 = {
 8: "Memo arus PPN impor bulan ini atas kit; PPN masukan kit ikut pembelian lapis umum, bukan saldo terpisah",
 12: "Jumlah seluruh aset dalam penyelesaian di register; perkakas belum dibedakan dari aset pabrik lain, jadi batas atas",
 13: "Jumlah nilai buku seluruh aset di register; perkakas belum dibedakan dari aset pabrik lain, jadi batas atas",
 14: "Penyusutan pabrik dalam overhead sebagai pendekatan; amortisasi per unit belum ada",
 16: "Memo selisih kurs atas kit impor; arus laba rugi kurs ada di lapis umum",
 20: "Nilai buku dikurangi nilai terpulihkan hasil uji penurunan nilai; belum dibukukan engine, hanya dibandingkan",
}
fsli_rows(X, FS, {7, 8, 12, 13, 14, 16, 20}, {n: dict(cat=c) for n, c in CAT61.items()})

# --- aktual dan cek (T1..T5)
X.k("UNIT_KIRIM_AKT", "Unit terkirim menurut surat jalan dan berita acara serah", "Units shipped per delivery notes", "unit", "KUANTITAS", "p", "PR-E6.2", "Surat jalan dan berita acara serah ke dealer")
X.c("CEK_UNIT_KIRIM", "Cek unit terjual model sama dengan surat jalan", "Modelled units sold vs delivery notes", "L2.E2.VOL_JUAL_P[p] - L3.PRD61.UNIT_KIRIM_AKT[p]", "p", "PR-E5.5; PR-E6.2", "T1",
    "Selisih = unit hilang, belum dicatat, atau dibuat tanpa nomor rangka")
X.k("PDPT_GL", "Pendapatan penjualan menurut buku besar", "Sales revenue per ledger", "Rp", "ARUS", "-", "PR-E6.4", "Akun pendapatan penjualan di buku besar", akun="PENJUALAN")
X.c("CEK_PDPT", "Cek pendapatan model sama dengan buku besar", "Modelled revenue vs ledger", "L3.PRD61.FSLI_1 + L3.PRD61.FSLI_2 - L3.PRD61.PDPT_GL", "-", "PR-E6.4; PR-E7.5", "T2",
    "Hanya bulan AKTUAL; selisih = faktur tidak berpasangan dengan pengiriman")
X.k("STOK_KOMPONEN_FISIK", "Komponen menurut hitung fisik gudang", "Components per physical count", "unit", "KUANTITAS", "m", "PR-E2.4", "Berita acara opname fisik gudang")
X.c("CEK_STOK_KOMPONEN", "Cek komponen model sama dengan hitung fisik", "Modelled components vs physical count", "L2.E2.STOK_UNIT[m] - L3.PRD61.STOK_KOMPONEN_FISIK[m]", "m", "PR-E2.4", "T3",
    "Selisih = pemakaian di luar BOM atau scrap tak tercatat")
X.k("KLAIM_GARANSI_GL", "Realisasi klaim garansi menurut buku besar dan nota klaim dealer", "Warranty claims per ledger and dealer claim notes", "Rp", "ARUS", "p", "PR-E7.1", "Buku besar provisi garansi dan nota klaim dealer",
    akun="K18_PROVISI_GARANSI")
X.c("CEK_KLAIM_GARANSI", "Cek pemakaian provisi model sama dengan klaim terukur", "Modelled provision use vs measured claims", "L2.E2.GARANSI_PAKAI[p] - L3.PRD61.KLAIM_GARANSI_GL[p]", "p", "PR-E7.1; PR-E7.3", "T4",
    "Selisih = estimasi provisi terlalu tinggi atau rendah; hanya bulan AKTUAL")
X.f("BEA_MODEL", "Bea masuk kit bulan ini menurut model", "Import duty on kits this month per model", "Rp", "MEMO",
    "L2.E2.BELI_UNIT[m=" + KIT + "] * L3.PRD61.HARGA_PABEAN_KIT * L1.1.KURS * L3.PRD61.TARIF_BEA_KIT", "-", "PR-E2.2", fsli="Pajak dibayar di muka (PPN, PPh impor)")
X.k("BEA_DOKUMEN", "Bea masuk menurut dokumen pemberitahuan impor dan bukti bayar", "Import duty per customs documents and payment proof", "Rp", "ARUS", "-", "PR-E2.2", "Dokumen pemberitahuan impor dan bukti bayar",
    akun="PERS_BAHAN")
X.c("CEK_BEA", "Cek bea masuk model sama dengan dokumen pabean", "Modelled duty vs customs documents", "L3.PRD61.BEA_MODEL - L3.PRD61.BEA_DOKUMEN", "-", "PR-E2.2", "T5",
    "Selisih = nilai pabean atau tarif salah; hanya bulan AKTUAL")
X.k("TERPULIH_AKT", "Nilai terpulihkan perkakas menurut uji penurunan nilai", "Recoverable amount of tooling per impairment test", "Rp", "SALDO", "-", "PR-E8.5", "Uji penurunan nilai perkakas oleh akuntan",
    akun="ASET_TETAP")
X.c("CEK_PERKAKAS_TERPULIH", "Cek nilai buku perkakas tidak melebihi nilai terpulihkan", "Tooling book value vs recoverable amount", "L3.PRD61.FSLI_13 - L3.PRD61.TERPULIH_AKT", "-", "PR-E8.5",
    cat="Selisih positif = penurunan nilai; nilai buku memakai seluruh register sehingga hanya batas atas")
X.k("KURS_GL", "Selisih kurs kit impor menurut buku besar", "FX difference on imported kits per ledger", "Rp", "ARUS", "-", "PR-E2.5", "Buku besar selisih kurs pembayaran kit impor", akun="SELISIH_KURS")
X.c("CEK_KURS", "Cek selisih kurs model sama dengan buku besar", "Modelled FX difference vs ledger", "L3.PRD61.FSLI_16 - L3.PRD61.KURS_GL", "-", "PR-E2.5", cat="Hanya bulan AKTUAL")

# =====================================================================================
# PRD-71 farmasi: engine konversi BOM (E2); maklon sebagai kanal
# =====================================================================================
X = L3("PRD-71"); P = X.P; E = "L2.E2"
SD = "obat produksi sendiri"; LS = "obat lisensi prinsipal"; MK = "jasa produksi maklon"
API = "bahan aktif impor"; EKS = "eksipien dan bahan pembantu"; KMS = "kemasan primer dan sekunder"
X.d("PRODUK", "Produk farmasi", "Pharmaceutical products", "p", E + ".PRODUK", "PR-E1.2",
    "obat produksi sendiri; obat lisensi prinsipal; jasa produksi maklon; milik engine konversi BOM. Obat lisensi menanggung royalti; jasa maklon memakai bahan dan formula milik pemberi maklon")
X.d("STASIUN", "Tahap produksi", "Production stages", "s", E + ".STASIUN", "PR-E3.3", "granulasi dan pencampuran; kompresi dan pengisian; kemas; milik engine konversi BOM")
X.d("KANAL", "Saluran penjualan", "Sales channels", "c", E + ".KANAL", "PR-E6.1",
    "distributor; rumah sakit dan program jaminan; apotek dan klinik; pemberi maklon; milik engine konversi BOM. Maklon adalah kanal pendapatan jasa produksi, bukan engine terpisah")
X.d("BAHAN", "Bahan aktif, eksipien, dan kemasan", "Active ingredients, excipients, and packaging", "m", E + ".BAHAN", "PR-E1.3",
    "bahan aktif impor; eksipien dan bahan pembantu; kemasan primer dan sekunder; milik engine konversi BOM")
X.d("ENERGI", "Jenis energi pabrik", "Plant energy types", "j", E + ".JENIS_ENERGI", "PR-E3.3", "listrik dan gas ruang bersih; milik engine konversi BOM")

# --- kapasitas dan tahap
X.z("LINI_TAHAP", E + ".LINI", "Lini atau mesin per tahap", "Lines or machines per stage", "unit", "KUANTITAS", "s", "PR-E1.2")
X.z("KAP_JAM_TAHAP", E + ".KAP_JAM", "Kapasitas tahap per jam", "Stage capacity per hour", "unit", "KUANTITAS", "s", "PR-E1.2")
X.z("JAM_SHIFT_TAHAP", E + ".JAM_SHIFT", "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", "PR-E3.1")
X.z("SHIFT_TAHAP", E + ".SHIFT", "Shift per hari", "Shifts per day", "unit", "KUANTITAS", "s", "PR-E3.1")
X.z("HENTI_TAHAP", E + ".HENTI_PCT", "Waktu henti tahap, termasuk pembersihan antar batch", "Stage downtime incl. cleaning between batches", "%", "TARIF", "s", "PR-E3.1")
X.z("ORANG_TAHAP", E + ".ORANG_PER_LINI", "Operator per lini per shift", "Operators per line per shift", "orang", "KUANTITAS", "s", "PR-E3.2")
X.z("KAP_NORMAL_PABRIK", E + ".KAP_NORMAL", "Utilisasi normal pabrik", "Normal plant utilisation", "%", "TARIF", "-", "PR-E1.2")
X.z("JAM_MESIN_UNIT_PS", E + ".JAM_MESIN_UNIT", "Jam mesin per unit menurut tahap", "Machine hours per unit by stage", "jam", "TARIF", "p,s", "PR-E3.3", sifat="VAR")
X.z("JAM_ORANG_UNIT_PS", E + ".JAM_ORANG_UNIT", "Jam orang per unit menurut tahap", "Labour hours per unit by stage", "jam", "TARIF", "p,s", "PR-E3.2", sifat="VAR")
X.z("REJECT_PS", E + ".REJECT_PCT", "Reject dan susut menurut tahap", "Reject and loss by stage", "%", "TARIF", "p,s", "PR-E3.3; PR-E4.2", ue="rej", sifat="VAR",
    cat="Yield di bawah standar menjadi beban kerugian produksi abnormal lewat afkir dan selisih")
X.z("REWORK_PRODUK", E + ".REWORK_PCT", "Porsi olah ulang batch gagal", "Share of failed batches reworked", "%", "TARIF", "p", "PR-E5.4", sifat="VAR", ue="qa")
X.z("ENERGI_PS", E + ".ENERGI_UNIT", "Energi ruang bersih per unit menurut tahap", "Clean room energy per unit by stage", "unit", "TARIF", "p,s,j", "PR-E3.6", sifat="VAR")
X.z("HARGA_ENERGI_J", E + ".HARGA_ENERGI", "Harga energi pabrik", "Plant energy price", "Rp/unit", "TARIF", "j", "PR-E3.6", sifat="VAR")
X.z("ENERGI_POOL", E + ".POOL_LISTRIK_DASAR", "Listrik dan utilitas ruang bersih tetap", "Fixed clean room power and utilities", "Rp", "MEMO", "-", "PR-E3.6", sifat="SEMI")
X.z("PEML_MESIN_POOL", E + ".POOL_PEML_MESIN_DASAR", "Pemeliharaan dan kualifikasi mesin", "Machine upkeep and qualification", "Rp", "MEMO", "-", "PR-E3.6", sifat="SEMI")
X.z("MUTU_POOL", E + ".POOL_MUTU_DASAR", "Laboratorium mutu, QC, dan uji stabilitas", "Quality laboratory, QC, and stability testing", "Rp", "MEMO", "-", "PR-E5.1; PR-E5.2", ue="qa", sifat="TETAP")
X.z("ASURANSI_POOL", E + ".POOL_ASURANSI_PABRIK_DASAR", "Asuransi pabrik", "Plant insurance", "Rp", "MEMO", "-", "PR-E3.6", sifat="TETAP")
X.z("PORSI_BERSAMA_PABRIK", E + ".PORSI_BERSAMA", "Porsi biaya bersama pabrik", "Plant share of shared cost", "%", "TARIF", "-", "PR-E3.6",
    cat="Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang ditanggung engine; paket berengine tunggal memakai seluruhnya")

# --- bahan: formula, bahan aktif impor, kedaluwarsa bahan
X.a("RESEP_SENDIRI_API", "Bahan aktif per unit obat produksi sendiri", "Active ingredient per unit of own-made product", "unit", "KUANTITAS", "-", "PR-E1.3", masuk=E + ".RESEP[p=" + SD + ",m=" + API + "]", ue="api",
    cat="Koefisien formula per unit dalam satuan beli, setelah faktor susut")
X.a("RESEP_SENDIRI_EKS", "Eksipien per unit obat produksi sendiri", "Excipient per unit of own-made product", "unit", "KUANTITAS", "-", "PR-E1.3", masuk=E + ".RESEP[p=" + SD + ",m=" + EKS + "]", ue="exc")
X.a("RESEP_SENDIRI_KMS", "Kemasan per unit obat produksi sendiri", "Packaging per unit of own-made product", "unit", "KUANTITAS", "-", "PR-E4.2", masuk=E + ".RESEP[p=" + SD + ",m=" + KMS + "]", ue="exc")
X.a("RESEP_LISENSI_API", "Bahan aktif per unit obat lisensi", "Active ingredient per unit of licensed product", "unit", "KUANTITAS", "-", "PR-E1.3", masuk=E + ".RESEP[p=" + LS + ",m=" + API + "]", ue="api")
X.a("RESEP_LISENSI_EKS", "Eksipien per unit obat lisensi", "Excipient per unit of licensed product", "unit", "KUANTITAS", "-", "PR-E1.3", masuk=E + ".RESEP[p=" + LS + ",m=" + EKS + "]", ue="exc")
X.a("RESEP_LISENSI_KMS", "Kemasan per unit obat lisensi", "Packaging per unit of licensed product", "unit", "KUANTITAS", "-", "PR-E4.2", masuk=E + ".RESEP[p=" + LS + ",m=" + KMS + "]", ue="exc")
X.a("RESEP_MAKLON_KMS", "Kemasan tambahan per unit jasa maklon", "Added packaging per unit of contract manufacturing", "unit", "KUANTITAS", "-", "PR-E4.2", masuk=E + ".RESEP[p=" + MK + ",m=" + KMS + "]",
    cat="Bahan aktif dan eksipien milik pemberi maklon, jadi tidak ada beban pokok bahan; hanya kemasan yang dibeli pabrik, bila ada")
X.z("SELISIH_PAKAI_M", E + ".SELISIH_PAKAI", "Selisih pakai terhadap formula", "Usage variance against formula", "%", "TARIF", "m", "PR-E3.2", sifat="VAR")
X.a("HARGA_PABEAN_API", "Nilai pabean bahan aktif per satuan dalam dolar", "Customs value of active ingredient per unit in USD", "USD/unit", "TARIF", "-", "PR-E2.1", sifat="VAR")
X.a("TARIF_BEA_API", "Tarif bea masuk atas bahan aktif impor", "Import duty rate on imported active ingredient", "%", "TARIF", "-", "PR-E2.2",
    cat="Bea masuk ikut harga pokok bahan; tarif menurut klasifikasi tarif dan fasilitas, perlu dikonfirmasi ke aturan berlaku")
X.f("HARGA_API_DARAT", "Harga bahan aktif termasuk bea masuk dalam dolar", "Landed active ingredient price incl. duty in USD", "USD/unit", "TARIF",
    "L3.PRD71.HARGA_PABEAN_API * (L1.0.SATU + L3.PRD71.TARIF_BEA_API)", "-", "PR-E2.1; PR-E2.2", masuk=E + ".HARGA_USD[m=" + API + "]", ue="api")
X.a("HARGA_EKSIPIEN", "Harga eksipien per satuan", "Excipient price per unit", "Rp/unit", "TARIF", "-", "PR-E2.1", masuk=E + ".HARGA_LOKAL[m=" + EKS + "]", sifat="VAR")
X.a("HARGA_KEMASAN", "Harga kemasan per satuan", "Packaging price per unit", "Rp/unit", "TARIF", "-", "PR-E2.1", masuk=E + ".HARGA_LOKAL[m=" + KMS + "]", sifat="VAR")
X.z("DIO_BAHAN_M", E + ".DIO_BAHAN", "Hari persediaan bahan termasuk karantina", "Material stock days incl. quarantine", "hari", "KUANTITAS", "m", "PR-E2.2; PR-E2.6", ue="wc")
X.z("USANG_BAHAN", E + ".USANG_BAHAN_PCT", "Porsi bahan yang diperkirakan kedaluwarsa atau ditolak", "Share of materials expected expired or rejected", "%", "TARIF", "m", "PR-E2.6",
    cat="Bahan melewati tanggal uji ulang atau ditolak uji mutu; cadangan dibukukan sebagai beban pokok")
X.z("DIO_JADI_PRODUK", E + ".DIO_JADI", "Hari persediaan barang jadi", "Finished goods days", "hari", "KUANTITAS", "p", "PR-E5.5", ue="wc")
X.z("HARI_WIP_PRODUK", E + ".HARI_WIP", "Hari barang dalam proses per batch", "Work in process days per batch", "hari", "KUANTITAS", "p", "PR-E3.6")
X.z("USANG_JADI", E + ".USANG_JADI_PCT", "Porsi barang jadi mendekati kedaluwarsa yang tidak terjual", "Share of near-expiry finished goods not sold", "%", "TARIF", "p", "PR-E7.4",
    cat="Cadangan = nilai buku dikali peluang tidak terjual; ke beban pokok")
X.z("KEDALUWARSA_PRODUK", E + ".PENGHAPUSAN_PCT", "Porsi persediaan jadi dimusnahkan karena kedaluwarsa per bulan", "Share of finished stock destroyed on expiry per month", "%", "TARIF", "p", "PR-E7.3", sifat="VAR")

# --- penjualan, rabat, retur, hak pengembalian
X.z("VOL_JUAL_PC", E + ".VOL_JUAL", "Unit terkirim menurut saluran", "Units shipped by channel", "unit", "KUANTITAS", "p,c", "PR-E6.2",
    cat="Batch lulus rilis QA dipilih menurut kedaluwarsa terdekat; unit jasa maklon adalah unit diproduksi untuk pemberi maklon")
X.z("HARGA_SALURAN", E + ".HARGA", "Harga daftar menurut saluran", "List price by channel", "Rp/unit", "TARIF", "p,c", "PR-E6.1", ue="asp", sifat="VAR",
    cat="Harga jasa maklon adalah tarif jasa per unit diproduksi")
X.z("RABAT_SALURAN", E + ".DISKON_PCT", "Rabat dan bonus volume menurut saluran", "Rebate and volume bonus by channel", "%", "TARIF", "p,c", "PR-E6.3", sifat="VAR", ue="ch")
X.z("HARI_RABAT", E + ".HARI_LIAB_DISKON", "Hari rabat terutang sebelum dikreditkan", "Days rebates stay accrued", "hari", "KUANTITAS", "p", "PR-E6.3")
X.z("RETUR_SALURAN", E + ".RETUR_PCT", "Retur dan kedaluwarsa dari pembeli", "Returns and expiry claims from buyers", "%", "TARIF", "p,c", "PR-E7.2; PR-E7.5", ue="ret", sifat="VAR")
X.z("HARI_RETUR", E + ".HARI_LIAB_RETUR", "Hari retur terutang sebelum diselesaikan", "Days returns stay accrued", "hari", "KUANTITAS", "p", "PR-E7.2")
X.z("HAK_KEMBALI", E + ".HAK_KEMBALI_PCT", "Porsi barang retur yang dipulihkan pada biaya pokok", "Share of returned goods recovered at cost", "%", "TARIF", "p", "PR-E7.6", ue="rt",
    cat="Barang retur kedaluwarsa dimusnahkan sehingga porsi ini kecil; kosong berarti seluruhnya dimusnahkan")
X.z("PORSI_INTERNAL_C", E + ".PORSI_INTERNAL", "Porsi penjualan ke pihak berelasi dalam grup", "Share of sales to related parties in the group", "%", "TARIF", "c", "PR-E6.1")

# --- royalti produk lisensi
X.a("ROYALTI_LISENSI", "Royalti atas penjualan neto obat lisensi", "Royalty on net sales of licensed products", "%", "TARIF", "-", "PR-E1.4", masuk=E + ".ROYALTI_PCT[p=" + LS + "]", ue="roy", sifat="VAR",
    cat="Dibebankan saat produk lisensi terjual dan menjadi beban pokok; persentase menurut perjanjian dengan prinsipal")
X.a("ROYALTI_MINIMUM", "Royalti minimum bulanan obat lisensi", "Monthly minimum royalty on licensed products", "Rp", "MEMO", "-", "PR-E1.4", masuk=E + ".ROYALTI_MIN[p=" + LS + "]", sifat="TETAP")
X.a("HARI_BAYAR_ROYALTI_LS", "Hari antara royalti terutang dan pembayaran", "Days between royalty accrual and payment", "hari", "KUANTITAS", "-", "PR-E1.4", masuk=E + ".HARI_BAYAR_ROYALTI[p=" + LS + "]")

# --- pengembangan produk (kapitalisasi) dan riset
X.z("PORSI_KAPITAL_PENG", E + ".PORSI_KAPITAL", "Porsi pool SDM tidak langsung dan staf yang dikapitalisasi sebagai pengembangan", "Share of indirect and staff pool capitalised as development", "%", "TARIF", "-", "PR-E8.2", ue="rd",
    cat="Hanya biaya fase pengembangan yang memenuhi kriteria pengakuan; biaya fase riset tetap beban. Pool SDM engine hanya mencakup staf tidak langsung dan staf pabrik")
X.z("MASA_AMORT_PENG", E + ".MASA_AMORT_PENGEMBANGAN", "Masa amortisasi biaya pengembangan setelah izin edar, dalam bulan", "Development cost amortisation period in months", "bulan", "KUANTITAS", "-", "PR-E8.3")

# --- peta unit economics
X.f("MARGIN_UNIT_MEMO", "Laba kotor per unit obat produksi sendiri", "Gross profit per own-made unit", "Rp/unit", "TARIF", "L2.E2.MARGIN_UNIT[p=" + SD + "]", "-", "PR-E6.4", ue="gm")
X.f("HARGA_NETO_MEMO", "Harga neto per unit obat produksi sendiri", "Net price per own-made unit", "Rp/unit", "TARIF", "L2.E2.HARGA_NETO[p=" + SD + "]", "-", "PR-E6.1; PR-E6.3", ue="asp")
X.f("BIAYA_UNIT_MEMO", "Biaya per unit obat produksi sendiri", "Cost per own-made unit", "Rp/unit", "TARIF", "L2.E2.HPP_UNIT[p=" + SD + "]", "-", "PR-E1.5; PR-E4.4", ue="cu")
X.f("API_UNIT", "Bahan aktif per unit obat produksi sendiri", "Active ingredient cost per own-made unit", "Rp/unit", "TARIF", "L2.E2.BIAYA_BAHAN[p=" + SD + ",m=" + API + "] / L2.E2.VOL_PROD[p=" + SD + "]", "-", "PR-E2.1", ue="api")
X.f("EKSIPIEN_UNIT", "Eksipien dan kemasan per unit obat produksi sendiri", "Excipient and packaging cost per own-made unit", "Rp/unit", "TARIF",
    "(L2.E2.BIAYA_BAHAN[p=" + SD + ",m=" + EKS + "] + L2.E2.BIAYA_BAHAN[p=" + SD + ",m=" + KMS + "]) / L2.E2.VOL_PROD[p=" + SD + "]", "-", "PR-E4.2", ue="exc")
X.f("YIELD_UNIT", "Yield batch obat produksi sendiri", "Batch yield of own-made product", "%", "TARIF", "L2.E2.VOL_PROD[p=" + SD + "] / L2.E2.INPUT_UNIT[p=" + SD + "]", "-", "PR-E3.3; PR-E3.5", ue="y")
X.f("KONVERSI_UNIT", "Konversi per unit obat produksi sendiri", "Conversion per own-made unit", "Rp/unit", "TARIF",
    "(L2.E2.OVH_PRODUK[p=" + SD + "] + L2.E2.UPAH_PRODUK[p=" + SD + "] + L2.E2.ENERGI[p=" + SD + "]) / L2.E2.VOL_PROD[p=" + SD + "]", "-", "PR-E3.6", ue="conv")
X.f("TARIF_MAKLON_MEMO", "Pendapatan neto per unit jasa maklon", "Net revenue per contract manufacturing unit", "Rp/unit", "TARIF", "L2.E2.HARGA_NETO[p=" + MK + "]", "-", "PR-E6.6", ue="mk")
X.f("PEMASARAN_MEMO", "Pemasaran dan detailing", "Marketing and detailing", "Rp", "MEMO", "L1.8.PROMOSI + L1.8.SDM_JUAL", "-", "PR-E6.7", ue="mkt", fsli="Beban pemasaran dan detailing",
    cat="Beban penjualan lapis umum, di bawah laba kotor, bukan biaya persediaan; sampel gratis belum dipisah dari promosi")
X.a("KURS_CATAT", "Kurs pencatatan bahan aktif impor", "Booking exchange rate of imported active ingredient", "Rp/unit", "TARIF", "-", "PR-E2.5", cat="Kurs saat bahan dicatat; kurs bayar dari lapis umum")
X.f("KURS_BEDA_MEMO", "Efek kurs atas bahan aktif impor terhadap kurs catat", "FX effect on imported active ingredient against booking rate", "Rp", "MEMO",
    "L2.E2.HARGA_USD[m=" + API + "] * L2.E2.BELI_UNIT[m=" + API + "] * (L1.1.KURS - L3.PRD71.KURS_CATAT)", "-", "PR-E2.5", ue="fx", fsli="Beban (pendapatan) selisih kurs")
X.a("HARI_RILIS_QA", "Hari barang jadi menunggu rilis QA", "Days finished goods await QA release", "hari", "KUANTITAS", "p", "PR-E5.3",
    cat="Menentukan porsi persediaan barang jadi yang masih menunggu rilis; hanya penyajian")
X.f("PORSI_KARANTINA", "Porsi saldo barang jadi yang menunggu rilis", "Share of finished stock awaiting release", "%", "TARIF",
    "JIKA(KOSONG(L3.PRD71.HARI_RILIS_QA[p]), L1.0.NOL, MIN(L1.0.SATU, L3.PRD71.HARI_RILIS_QA[p] / L3.PRD71.DIO_JADI_PRODUK[p]))", "p", "PR-E4.5; PR-E5.5")

FS = {
 1: ("JUMLAH_p(JUMLAH_c(L2.E2.PDPT_NETO[p,c])) - JUMLAH_c(L2.E2.PDPT_NETO[p=" + MK + ",c])", "PR-E6.4", "Pendapatan penjualan"),
 2: ("L2.E2.HPP[p=" + SD + "] + L2.E2.HPP[p=" + LS + "]", "PR-E6.4", "Beban pokok penjualan – bahan dan konversi"),
 3: ("JUMLAH_m(L2.E2.SALDO_BAHAN[m])", "PR-E2.3", "Persediaan bahan baku (termasuk karantina)"),
 4: ("JUMLAH_p(L2.E2.SALDO_WIP[p])", "PR-E3.6", "Persediaan barang dalam proses"),
 5: ("JUMLAH_p(L2.E2.SALDO_JADI[p] * L3.PRD71.PORSI_KARANTINA[p])", "PR-E4.5", "Persediaan barang jadi (menunggu rilis)"),
 6: ("JUMLAH_p(L2.E2.SALDO_JADI[p] * (L1.0.SATU - L3.PRD71.PORSI_KARANTINA[p]))", "PR-E5.5", "Persediaan barang jadi"),
 7: ("JUMLAH_m(L2.E2.CAD_USANG_BAHAN[m]) + JUMLAH_p(L2.E2.CAD_USANG_JADI[p])", "PR-E7.4", "Cadangan penurunan nilai persediaan"),
 8: ("JUMLAH_c(L1.14.PIUTANG[c])", "PR-E6.5", "Piutang usaha"),
 9: ("JUMLAH_p(L2.E2.LIAB_DISKON[p])", "PR-E6.3", "Liabilitas rabat dan diskon"),
 10: ("JUMLAH_p(L2.E2.LIAB_RETUR[p])", "PR-E7.2", "Liabilitas retur"),
 11: ("JUMLAH_p(L2.E2.SALDO_UTANG_ROYALTI[p])", "PR-E1.4", "Utang royalti dan lisensi"),
 12: ("L2.E2.SALDO_PENGEMBANGAN", "PR-E8.2", "Biaya pengembangan dikapitalisasi"),
 13: ("L2.E2.AMORT_PENGEMBANGAN", "PR-E8.3; PR-E8.5", "Beban riset dan pengembangan"),
 14: ("JUMLAH_p(L2.E2.AFKIR[p]) + L2.E2.IDLE + L2.E2.VARIANS", "PR-E3.5; PR-E5.4", "Beban kerugian produksi abnormal"),
 15: ("L3.PRD71.KURS_BEDA_MEMO", "PR-E2.5", "Beban (pendapatan) selisih kurs"),
 16: ("JUMLAH_p(L2.E2.BEBAN_ROYALTI[p])", "PR-E1.4", "Beban royalti dan lisensi"),
 17: ("JUMLAH_p(L2.E2.ASET_HAK[p])", "PR-E7.6", "Aset hak pengembalian"),
 18: ("JUMLAH_c(L2.E2.PDPT_NETO[p=" + MK + ",c])", "PR-E6.6", "Pendapatan jasa maklon"),
 19: ("L3.PRD71.PEMASARAN_MEMO", "PR-E6.7", "Beban pemasaran dan detailing"),
 20: ("MAKS(L1.0.NOL, L2.E2.SALDO_PENGEMBANGAN - L3.PRD71.TERPULIH_AKT)", "PR-E8.4", "Rugi penurunan nilai biaya pengembangan"),
}
CAT71 = {
 5: "Saldo barang jadi dipecah menurut porsi hari menunggu rilis; engine memegang saldo tunggal",
 6: "Sisa saldo barang jadi setelah porsi menunggu rilis",
 13: "Hanya amortisasi biaya pengembangan; biaya fase riset yang tidak dikapitalisasi tetap di pool biaya produksi, belum menjadi beban riset di bawah laba kotor",
 15: "Memo selisih kurs atas bahan aktif impor; arus laba rugi kurs ada di lapis umum",
 18: "Pendapatan jasa produksi kanal maklon dari tarif jasa; dicatat di akun penjualan engine karena engine tidak memisahkan akun pendapatan per produk",
 19: "Beban penjualan lapis umum; sampel gratis dan detailing belum dipisah",
 20: "Nilai buku biaya pengembangan dikurangi nilai terpulihkan hasil uji; belum dibukukan engine, hanya dibandingkan",
}
fsli_rows(X, FS, {5, 6, 13, 15, 18, 19, 20}, {n: dict(cat=c) for n, c in CAT71.items()})

# --- aktual dan cek (T1..T5)
X.k("UNIT_GUDANG_AKT", "Unit diterima gudang barang jadi menurut dokumen penerimaan", "Units received into finished goods per receiving documents", "unit", "KUANTITAS", "p", "PR-E5.5", "Dokumen penerimaan gudang barang jadi")
X.c("CEK_RILIS_GUDANG", "Cek unit dirilis sama dengan unit diterima gudang", "Released units vs units received", "L2.E2.VOL_PROD[p] - L3.PRD71.UNIT_GUDANG_AKT[p]", "p", "PR-E5.3; PR-E5.5", "T1",
    "Selisih = unit hilang setelah rilis atau batch tertahan")
X.k("UNIT_REJECT_AKT", "Unit reject dan musnah menurut rekap catatan batch", "Rejected and destroyed units per batch record summary", "unit", "KUANTITAS", "p", "PR-E4.2", "Rekap catatan batch dan berita acara pemusnahan")
X.c("CEK_KESEIMBANGAN_UNIT", "Cek unit reject model sama dengan rekap batch", "Modelled rejects vs batch record summary", "(L2.E2.INPUT_UNIT[p] - L2.E2.VOL_PROD[p]) - L3.PRD71.UNIT_REJECT_AKT[p]", "p", "PR-E3.3; PR-E4.2", "T2",
    "Selisih = unit tidak tercatat")
X.k("STOK_BAHAN_FISIK", "Bahan menurut hitung fisik gudang bahan", "Materials per physical count", "unit", "KUANTITAS", "m", "PR-E2.3", "Berita acara opname fisik gudang bahan")
X.c("CEK_STOK_BAHAN", "Cek bahan model sama dengan hitung fisik", "Modelled materials vs physical count", "L2.E2.STOK_UNIT[m] - L3.PRD71.STOK_BAHAN_FISIK[m]", "m", "PR-E2.3", "T3",
    "Selisih = pemakaian di luar formula atau susut")
X.k("PDPT_GL", "Pendapatan penjualan menurut buku besar", "Sales revenue per ledger", "Rp", "ARUS", "-", "PR-E6.4", "Akun pendapatan penjualan di buku besar", akun="PENJUALAN")
X.c("CEK_PDPT", "Cek pendapatan model sama dengan buku besar", "Modelled revenue vs ledger", "L3.PRD71.FSLI_1 + L3.PRD71.FSLI_18 - L3.PRD71.PDPT_GL", "-", "PR-E6.4", "T4",
    "Hanya bulan AKTUAL; selisih = faktur tanpa pengiriman atau retur tak tercatat")
X.k("LIAB_RETUR_NOTA", "Liabilitas retur menurut nota retur dan retur setelah periode", "Return liability per return notes and post-period returns", "Rp", "SALDO", "-", "PR-E7.1", "Nota retur diterima dan retur setelah periode di gudang karantina",
    akun="K20_LIAB_RETUR")
X.c("CEK_LIAB_RETUR", "Cek liabilitas retur model sama dengan nota retur", "Modelled return liability vs return notes", "L3.PRD71.FSLI_10 - L3.PRD71.LIAB_RETUR_NOTA", "-", "PR-E7.2", "T5",
    "Selisih = estimasi retur terlalu tinggi atau rendah; hanya bulan AKTUAL")
X.k("KURS_GL", "Selisih kurs bahan impor menurut buku besar", "FX difference on imported materials per ledger", "Rp", "ARUS", "-", "PR-E2.5", "Buku besar selisih kurs pembayaran bahan impor", akun="SELISIH_KURS")
X.c("CEK_KURS", "Cek selisih kurs model sama dengan buku besar", "Modelled FX difference vs ledger", "L3.PRD71.FSLI_15 - L3.PRD71.KURS_GL", "-", "PR-E2.5", cat="Hanya bulan AKTUAL")
X.k("TERPULIH_AKT", "Nilai terpulihkan biaya pengembangan menurut uji penurunan nilai", "Recoverable amount of development cost per impairment test", "Rp", "SALDO", "-", "PR-E8.4", "Uji penurunan nilai biaya pengembangan oleh akuntan",
    akun="K18_ASET_PENGEMBANGAN")
X.c("CEK_PENG_TERPULIH", "Cek nilai buku biaya pengembangan tidak melebihi nilai terpulihkan", "Development cost book value vs recoverable amount", "L2.E2.SALDO_PENGEMBANGAN - L3.PRD71.TERPULIH_AKT", "-", "PR-E8.4",
    cat="Selisih positif = penurunan nilai")
X.k("TUNGGU_RILIS_GL", "Persediaan barang jadi menunggu rilis menurut catatan karantina", "Finished goods awaiting release per quarantine records", "Rp", "SALDO", "-", "PR-E4.5", "Catatan gudang karantina barang jadi",
    akun="PERS_JADI")
X.c("CEK_TUNGGU_RILIS", "Cek persediaan menunggu rilis model sama dengan catatan karantina", "Modelled stock awaiting release vs quarantine records", "L3.PRD71.FSLI_5 - L3.PRD71.TUNGGU_RILIS_GL", "-", "PR-E4.5", cat="Hanya bulan AKTUAL")

# =====================================================================================
# PRD-60 kedirgantaraan dan pertahanan: engine proyek POC (E7); kontrak sepanjang waktu
# =====================================================================================
X = L3("PRD-60"); P = X.P; E = "L2.E7"
R1 = "kontrak produksi serial"; R2 = "kontrak sistem pertahanan"; R3 = "kontrak purna jual dan perawatan"
I1 = "rekayasa kontrak"; I2 = "produksi dan integrasi"; I3 = "uji penerimaan"
M1 = "bahan baku dan komponen long-lead"; M2 = "elektronik dan avionik"; M3 = "suku cadang dan komponen purna jual"
X.d("KONTRAK", "Kontrak", "Contracts", "r", E + ".PROYEK", "PR-E1.5",
    "kontrak produksi serial; kontrak sistem pertahanan; kontrak purna jual dan perawatan; milik engine proyek. Suku cadang dan perawatan (MRO) dimodelkan sebagai kontrak pendek; produk seri titik waktu bukan engine terpisah")
X.d("ITEM", "Item pekerjaan kontrak", "Contract work items", "i", E + ".ITEM", "PR-E1.3", "rekayasa kontrak; produksi dan integrasi; uji penerimaan; milik engine proyek")
X.d("PEMILIK", "Kelompok pelanggan", "Customer groups", "c", E + ".KANAL", "PR-E1.5", "pelanggan pemerintah; pelanggan komersial dan ekspor; milik engine proyek")
X.d("BAHAN", "Bahan dan komponen", "Materials and components", "m", E + ".BAHAN", "PR-E3.1", "bahan baku dan komponen long-lead; elektronik dan avionik; suku cadang dan komponen purna jual; milik engine proyek")
X.d("SUMBER", "Sumber daya produksi", "Production resources", "s", E + ".SUMBER", "PR-E4.1", "mesin perkakas dan oven komposit; fasilitas uji; milik engine proyek")

# --- kontrak, harga, imbalan variabel (denda), termin
X.a("PEMILIK_R1", "Kelompok pelanggan kontrak produksi serial", "Customer group of serial production contract", "teks", "TEKS", "-", "PR-E1.5", masuk=E + ".PEMILIK[r=" + R1 + "]")
X.a("PEMILIK_R2", "Kelompok pelanggan kontrak sistem pertahanan", "Customer group of defence system contract", "teks", "TEKS", "-", "PR-E1.5", masuk=E + ".PEMILIK[r=" + R2 + "]")
X.a("PEMILIK_R3", "Kelompok pelanggan kontrak purna jual dan perawatan", "Customer group of aftermarket and maintenance contract", "teks", "TEKS", "-", "PR-E1.5", masuk=E + ".PEMILIK[r=" + R3 + "]")
X.z("BULAN_TTD", E + ".BULAN_KONTRAK", "Bulan penandatanganan kontrak", "Contract signing month", "bulan", "TEKS", "r", "PR-E1.5")
X.z("BULAN_SERAH", E + ".BULAN_FHO", "Bulan serah terima akhir", "Final handover month", "bulan", "TEKS", "r", "PR-E6.3")
X.a("HARGA_NOMINAL", "Harga kontrak nominal sebelum denda", "Nominal contract price before penalties", "Rp", "MEMO", "r", "PR-E1.1; PR-E1.4; PR-E8.1", sifat="TETAP",
    cat="Jumlah unit dikali harga ditambah pekerjaan rekayasa; sebelum imbalan variabel")
X.a("HARI_TERLAMBAT", "Hari keterlambatan serah yang diperkirakan", "Estimated days of delivery delay", "hari", "KUANTITAS", "r", "PR-E6.4", ue="ld",
    cat="Estimasi paling mungkin dari jadwal uji dan perbaikan; diperbarui tiap periode")
X.a("TARIF_DENDA_HARI", "Denda per hari keterlambatan sebagai persen harga kontrak", "Daily delay penalty as share of contract price", "%", "TARIF", "r", "PR-E1.5")
X.a("BATAS_DENDA", "Batas maksimum denda sebagai persen harga kontrak", "Penalty cap as share of contract price", "%", "TARIF", "r", "PR-E1.5")
X.f("DENDA_ESTIMASI", "Estimasi denda keterlambatan sebagai pengurang harga", "Estimated delay penalty as price reduction", "Rp", "MEMO",
    "MIN(L3.PRD60.BATAS_DENDA[r], L3.PRD60.HARI_TERLAMBAT[r] * L3.PRD60.TARIF_DENDA_HARI[r]) * L3.PRD60.HARGA_NOMINAL[r]", "r", "PR-E6.4", ue="ld", fsli="Liabilitas denda keterlambatan (imbalan variabel)",
    cat="Denda adalah imbalan variabel yang mengurangi harga transaksi, bukan provisi dan bukan beban")
X.f("HARGA_KONTRAK_NETO", "Harga kontrak neto denda", "Contract price net of penalties", "Rp", "MEMO", "L3.PRD60.HARGA_NOMINAL[r] - L3.PRD60.DENDA_ESTIMASI[r]", "r", "PR-E1.1; PR-E6.4",
    masuk=E + ".NILAI_KONTRAK_LANGSUNG", ue="price", fsli="Pendapatan kontrak", cat="Dasar pendapatan sepanjang waktu: harga neto estimasi denda mengurangi pendapatan kumulatif pada persentase penyelesaian")
X.z("TERMIN_KONTRAK", E + ".TERMIN_PCT", "Porsi harga kontrak ditagih per bulan menurut tonggak", "Share of contract price billed per month by milestone", "%", "TARIF", "r", "PR-E1.5; PR-E7.1")
X.z("UM_KONTRAK", E + ".UM_PCT", "Uang muka sebagai persen harga kontrak", "Advance as share of contract price", "%", "TARIF", "r", "PR-E1.5", ue="wc")
X.z("RETENSI_KONTRAK", E + ".RETENSI_PCT", "Retensi sebagai persen tagihan", "Retention as share of billings", "%", "TARIF", "r", "PR-E7.4")
X.z("GARANSI_KONTRAK", E + ".GARANSI_PCT", "Garansi sebagai persen pendapatan kontrak", "Warranty as share of contract revenue", "%", "TARIF", "r", "PR-E7.5", ue="war", sifat="VAR")
X.a("BIAYA_PERBAIKAN_GARANSI", "Biaya perbaikan garansi dipakai per bulan", "Warranty repair cost used per month", "Rp", "ARUS", "r", "PR-E7.5", masuk=E + ".BIAYA_PERBAIKAN", akun="K18_PROVISI_GARANSI",
    cat="Pemakaian provisi garansi; garansi diakui sebagai beban pokok saat pendapatan diakui")
X.z("OVERRUN_KONTRAK", E + ".OVERRUN_SISA", "Perkiraan kelebihan biaya sisa pekerjaan", "Expected cost overrun on remaining work", "%", "TARIF", "r", "PR-E1.6; PR-E5.4", ue="q", sifat="VAR",
    cat="Rework, ketidaksesuaian, dan penyelesaian item terbuka; mendorong estimasi biaya total dan kontrak merugi")

# --- anggaran biaya kontrak (RAP) dan kurva penyelesaian
X.z("VOL_ITEM", E + ".VOL_RAP", "Volume item kontrak", "Contract item volume", "satuan item", "KUANTITAS", "r,i", "PR-E1.3")
X.z("KOEF_BAHAN", E + ".KOEF", "Kebutuhan bahan per satuan item", "Material needed per item unit", "satuan/unit", "TARIF", "i,m", "PR-E2.4", ue="mat")
X.z("HARGA_ANGGARAN_BAHAN", E + ".HARGA_RAP_BAHAN", "Harga anggaran bahan", "Budget material price", "Rp/satuan", "TARIF", "m", "PR-E1.3", sifat="VAR")
X.z("JAM_ANGGARAN_UNIT", E + ".RAP_UPAH_UNIT", "Biaya jam orang anggaran per satuan item", "Budget labour cost per item unit", "Rp/unit", "TARIF", "r,i", "PR-E2.1; PR-E5.1", ue="hrs", sifat="VAR")
X.z("ALAT_ANGGARAN_UNIT", E + ".RAP_ALAT_UNIT", "Biaya alat dan fasilitas anggaran per satuan item", "Budget equipment cost per item unit", "Rp/unit", "TARIF", "r,i", "PR-E1.3", sifat="VAR")
X.z("OVERHEAD_ANGGARAN", E + ".RAP_OVH", "Overhead anggaran kontrak", "Budget contract overhead", "Rp", "MEMO", "r", "PR-E1.3", sifat="TETAP")
X.z("KURVA_PENYELESAIAN", E + ".KURVA_S_BULAN", "Porsi penyelesaian item per bulan", "Item completion share per month", "%", "TARIF", "r,i", "PR-E5.1; PR-E5.5", ue="pct")

# --- bahan, subkontrak, uji
X.z("HARGA_LOKAL_M", E + ".HARGA_LOKAL", "Harga bahan lokal per satuan", "Local material price per unit", "Rp/unit", "TARIF", "m", "PR-E3.1", sifat="VAR")
X.z("HARGA_USD_M", E + ".HARGA_USD", "Harga bahan impor per satuan dalam dolar", "Imported material price per unit in USD", "USD/unit", "TARIF", "m", "PR-E3.1", sifat="VAR")
X.z("SELISIH_PAKAI_M", E + ".SELISIH_PAKAI", "Selisih pakai bahan termasuk sisa potong", "Material usage variance incl. scrap", "%", "TARIF", "m", "PR-E3.5", sifat="VAR")
X.z("DIO_BAHAN_M", E + ".DIO_BAHAN", "Hari persediaan bahan dan suku cadang", "Material and spare part stock days", "hari", "KUANTITAS", "m", "PR-E3.4; PR-E8.2")
X.z("USANG_BAHAN_M", E + ".USANG_BAHAN_PCT", "Porsi persediaan bahan dan suku cadang yang diperkirakan usang", "Share of materials and spare parts expected obsolete", "%", "TARIF", "m", "PR-E8.4",
    cat="Suku cadang usang karena produk induk dihentikan; cadangan = nilai buku dikurangi nilai bersih terealisasi, dibebankan")
X.z("PORSI_SUBKON_RI", E + ".PORSI_SUBKON", "Porsi item dikerjakan subkontraktor", "Share of item performed by subcontractors", "%", "TARIF", "r,i", "PR-E4.5", ue="sub")
X.z("HARGA_SUBKON_RI", E + ".HARGA_SUBKON", "Harga subkontrak per satuan item", "Subcontract price per item unit", "Rp/unit", "TARIF", "r,i", "PR-E4.5; PR-E6.1", sifat="VAR")
X.z("UNIT_ALAT", E + ".UNIT_SD", "Unit mesin dan fasilitas uji", "Machine and test facility units", "unit", "KUANTITAS", "s", "PR-E4.1")
X.z("SHIFT_ALAT", E + ".SHIFT", "Shift per hari", "Shifts per day", "unit", "KUANTITAS", "s", "PR-E4.1")
X.z("JAM_SHIFT_ALAT", E + ".JAM_SHIFT", "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", "PR-E4.1")
X.z("HENTI_ALAT", E + ".HENTI_PCT", "Waktu henti mesin dan fasilitas uji", "Machine and test facility downtime", "%", "TARIF", "s", "PR-E4.1")
X.z("JAM_ALAT_ITEM", E + ".JAM_SD_UNIT", "Jam mesin per satuan item", "Machine hours per item unit", "jam/unit", "TARIF", "i,s", "PR-E4.2", ue="rate", sifat="VAR")
X.z("PORSI_SEWA_ALAT", E + ".PORSI_SEWA", "Porsi jam mesin disewa", "Share of machine hours rented", "%", "TARIF", "s", "PR-E4.1")
X.z("TARIF_SEWA_ALAT", E + ".TARIF_SEWA", "Tarif sewa mesin per jam", "Machine rental rate per hour", "Rp/unit", "TARIF", "s", "PR-E6.1", sifat="VAR")
X.z("JAM_ORANG_HARI", E + ".JAM_HARI_ORANG", "Jam kerja per orang per hari", "Working hours per person per day", "jam", "KUANTITAS", "-", "PR-E4.2")
X.z("JAM_ORANG_ITEM", E + ".JAM_ORANG_UNIT", "Jam orang per satuan item", "Labour hours per item unit", "jam/unit", "TARIF", "i", "PR-E2.2; PR-E5.2", ue="nre", sifat="VAR")

# --- overhead dan bersama
X.z("KANTOR_LAP", E + ".POOL_KANTOR_LAP_DASAR", "Kantor dan fasilitas program", "Programme office and facilities", "Rp", "MEMO", "-", "PR-E4.1", sifat="TETAP")
X.z("UTIL_LAP", E + ".POOL_UTIL_LAP_DASAR", "Listrik dan utilitas lini rakit", "Assembly line power and utilities", "Rp", "MEMO", "-", "PR-E4.1", sifat="SEMI")
X.z("PEML_ALAT", E + ".POOL_PEML_ALAT_DASAR", "Pemeliharaan mesin, oven, dan fasilitas uji", "Machine, oven, and test facility upkeep", "Rp", "MEMO", "-", "PR-E4.1", sifat="SEMI")
X.z("KESELAMATAN", E + ".POOL_KESELAMATAN_DASAR", "Keselamatan dan lingkungan kerja", "Safety and work environment", "Rp", "MEMO", "-", "PR-E4.3", sifat="TETAP")
X.z("ASURANSI_PROGRAM", E + ".POOL_ASURANSI_CAR_DASAR", "Asuransi program dan fasilitas", "Programme and facility insurance", "Rp", "MEMO", "-", "PR-E4.1", sifat="TETAP")
X.z("PENGAMANAN", E + ".POOL_PENGAMANAN_DASAR", "Pengamanan fasilitas dan informasi", "Facility and information security", "Rp", "MEMO", "-", "PR-E4.1", sifat="TETAP")
X.z("UJI_MUTU", E + ".POOL_UJI_MUTU_DASAR", "Inspeksi mutu, uji penerimaan, dan laboratorium material", "Quality inspection, acceptance test, and material laboratory", "Rp", "MEMO", "-", "PR-E4.3; PR-E6.2", sifat="TETAP")
X.z("KAP_NORMAL_PABRIK", E + ".KAP_NORMAL", "Utilisasi normal fasilitas", "Normal facility utilisation", "%", "TARIF", "-", "PR-E4.1")
X.z("PORSI_BERSAMA_E7", E + ".PORSI_BERSAMA", "Porsi biaya bersama yang ditanggung engine", "Share of shared cost carried by the engine", "%", "TARIF", "-", "PR-E4.6",
    cat="Porsi SDM langsung, SDM tidak langsung, dan penyusutan lapis umum yang ditanggung engine; paket berengine tunggal memakai seluruhnya")
X.z("PORSI_INTERNAL_C", E + ".PORSI_INTERNAL", "Porsi pendapatan dari pihak berelasi dalam grup", "Share of revenue from related parties in the group", "%", "TARIF", "c", "PR-E7.1")

# --- pengembangan sendiri dikapitalisasi
X.z("PORSI_KAPITAL_PENG", E + ".PORSI_KAPITAL", "Porsi pool SDM tidak langsung dan staf yang dikapitalisasi sebagai pengembangan sendiri", "Share of indirect and staff pool capitalised as own development", "%", "TARIF", "-", "PR-E2.3", ue="dev",
    cat="Hanya proyek pengembangan sendiri yang lolos kriteria pengakuan; rekayasa untuk kontrak tertentu tetap biaya kontrak. Pool SDM engine hanya staf tidak langsung dan staf pabrik")
X.z("MASA_AMORT_PENG", E + ".MASA_AMORT_PENGEMBANGAN", "Masa amortisasi biaya pengembangan sendiri, dalam bulan", "Own development amortisation period in months", "bulan", "KUANTITAS", "-", "PR-E2.3",
    cat="Amortisasi di luar beban pokok kontrak, lewat lain-lain engine")

# --- peta unit economics
X.f("PDPT_KONTRAK_MEMO", "Pendapatan kontrak sepanjang waktu", "Over-time contract revenue", "Rp", "MEMO", "JUMLAH_r(L2.E7.PDPT_POC[r])", "-", "PR-E7.2", ue="rev", fsli="Pendapatan kontrak")
X.f("MARGIN_KONTRAK_MEMO", "Laba kotor kontrak", "Contract gross profit", "Rp", "MEMO", "JUMLAH_r(L2.E7.MARGIN_PROYEK[r])", "-", "PR-E4.6; PR-E7.2", ue="gm", fsli="Laba kotor")
X.f("POC_MEMO", "Persentase penyelesaian kumulatif kontrak serial", "Cumulative completion of serial contract", "%", "TARIF", "L2.E7.POC_KUM[r=" + R1 + "]", "-", "PR-E5.5", ue="pct")
X.f("EAC_MEMO", "Estimasi biaya total kontrak serial", "Estimated total cost of serial contract", "Rp", "MEMO", "L2.E7.EAC[r=" + R1 + "]", "-", "PR-E1.3; PR-E7.5", ue="eac", fsli="Beban pokok kontrak – bahan, upah, dan overhead")
X.f("COGS_MEMO", "Beban pokok kontrak", "Contract cost of revenue", "Rp", "MEMO", "JUMLAH_r(L2.E7.BIAYA_KONTRAK[r])", "-", "PR-E3.6; PR-E4.6", ue="cogs", fsli="Beban pokok kontrak – bahan, upah, dan overhead",
    cat="Biaya langsung kontrak sepanjang waktu langsung ke beban pokok kontrak, tidak lewat barang dalam proses")
X.f("BAHAN_KONTRAK_MEMO", "Bahan terpasang pada kontrak", "Installed material on contracts", "Rp", "MEMO", "JUMLAH_r(L2.E7.BIAYA_BAHAN_R[r])", "-", "PR-E3.6", ue="mat", fsli="Beban pokok kontrak – bahan, upah, dan overhead")
X.f("SUBKON_MEMO", "Subkontrak dan uji", "Subcontract and test", "Rp", "MEMO", "JUMLAH_r(L2.E7.BIAYA_SUBKON_SEWA[r])", "-", "PR-E4.5; PR-E6.5", ue="sub", fsli="Beban pokok kontrak – subkontrak dan jasa uji")
X.f("JAM_ORANG_MEMO", "Jam orang kontrak", "Contract labour hours", "jam", "KUANTITAS", "JUMLAH_r(L2.E7.JAM_ORANG_R[r])", "-", "PR-E5.1; PR-E5.2", ue="hrs")
X.f("TARIF_JAM_MEMO", "Tarif jam terisi kontrak", "Loaded contract hourly rate", "Rp/unit", "TARIF",
    "(JUMLAH_r(L2.E7.UPAH_PROYEK[r]) + JUMLAH_r(L2.E7.OVH_PROYEK[r])) / L2.E7.JAM_ORANG_TOTAL", "-", "PR-E4.2", ue="rate")
X.f("REKAYASA_MEMO", "Biaya rekayasa kontrak serial", "Engineering cost of serial contract", "Rp", "MEMO", "L2.E7.BIAYA_ITEM[r=" + R1 + ",i=" + I1 + "]", "-", "PR-E2.2", ue="nre", fsli="Beban pokok kontrak – bahan, upah, dan overhead")
X.f("MARGIN_MRO_MEMO", "Laba kotor kontrak purna jual dan perawatan", "Gross profit of aftermarket contracts", "Rp", "MEMO", "L2.E7.MARGIN_PROYEK[r=" + R3 + "]", "-", "PR-E8.3; PR-E8.5", ue="spare",
    fsli="Pendapatan suku cadang dan jasa perawatan")
X.f("WC_KONTRAK_MEMO", "Modal kerja kontrak", "Contract working capital", "Rp", "MEMO", "JUMLAH_r(L2.E7.ASET_KONTRAK[r]) + JUMLAH_m(L2.E7.SALDO_MATERIAL[m]) - JUMLAH_r(L2.E7.UM_SALDO[r])", "-", "PR-E1.5; PR-E7.3; PR-E7.6",
    ue="wc", fsli="Aset kontrak (tagihan belum ditagih)")
X.a("KURS_CATAT", "Kurs pencatatan bahan impor", "Booking exchange rate of imported materials", "Rp/unit", "TARIF", "-", "PR-E3.2", cat="Kurs saat bahan dicatat; kurs bayar dari lapis umum")
X.f("KURS_BEDA_MEMO", "Efek kurs atas bahan impor terhadap kurs catat", "FX effect on imported materials against booking rate", "Rp", "MEMO",
    "JUMLAH_m(L2.E7.HARGA_USD[m] * L2.E7.BELI_UNIT[m] * (L1.1.KURS - L3.PRD60.KURS_CATAT))", "-", "PR-E3.2", ue="fx", fsli="Beban (pendapatan) selisih kurs",
    cat="Memo di luar beban pokok; arus laba rugi kurs ada di lapis umum")

FS = {
 1: ("JUMLAH_r(L2.E7.PDPT_POC[r]) - L2.E7.PDPT_POC[r=" + R3 + "]", "PR-E7.2", "Pendapatan kontrak"),
 2: ("L2.E7.PDPT_POC[r=" + R3 + "]", "PR-E8.5", "Pendapatan suku cadang dan jasa perawatan"),
 3: ("JUMLAH_r(L2.E7.ASET_KONTRAK[r])", "PR-E5.5; PR-E7.3", "Aset kontrak (tagihan belum ditagih)"),
 4: ("JUMLAH_r(L2.E7.LIAB_KONTRAK[r] + L2.E7.UM_SALDO[r])", "PR-E1.5; PR-E7.6", "Liabilitas kontrak (uang muka pelanggan)"),
 5: ("JUMLAH_r(L2.E7.RETENSI_SALDO[r])", "PR-E7.4", "Piutang retensi"),
 6: ("JUMLAH_m(L2.E7.SALDO_MATERIAL[m]) - L2.E7.SALDO_MATERIAL[m=" + M3 + "]", "PR-E3.4", "Persediaan bahan baku dan komponen"),
 7: ("L1.0.NOL", "PR-E3.6; PR-E4.6", "Persediaan barang dalam proses"),
 8: ("L2.E7.SALDO_MATERIAL[m=" + M3 + "]", "PR-E8.2", "Persediaan suku cadang"),
 9: ("JUMLAH_m(L2.E7.CAD_USANG_BAHAN[m])", "PR-E8.4", "Cadangan penurunan nilai persediaan"),
 10: ("L2.E7.SALDO_PENGEMBANGAN", "PR-E2.3", "Biaya pengembangan dikapitalisasi"),
 11: ("JUMLAH_r(L2.E7.BIAYA_SUBKON_SEWA[r])", "PR-E4.5; PR-E6.5", "Beban pokok kontrak – subkontrak dan jasa uji"),
 12: ("L2.E7.IDLE + L2.E7.VARIANS_BIAYA", "PR-E4.4", "Beban kerugian produksi abnormal"),
 13: ("JUMLAH_r(L2.E7.RUGI_KONTRAK_SALDO[r])", "PR-E1.6", "Provisi kontrak merugi"),
 14: ("JUMLAH_r(L2.E7.PROVISI_PEML[r])", "PR-E7.5", "Provisi garansi"),
 15: ("JUMLAH_r(L3.PRD60.DENDA_ESTIMASI[r] * L2.E7.POC_KUM[r])", "PR-E6.4", "Liabilitas denda keterlambatan (imbalan variabel)"),
 16: ("L3.PRD60.KURS_BEDA_MEMO", "PR-E3.2", "Beban (pendapatan) selisih kurs"),
 17: ("JUMLAH_r(L2.E7.BIAYA_KONTRAK[r])", "PR-E3.6; PR-E4.6; PR-E5.5", "Beban pokok kontrak – bahan, upah, dan overhead"),
 18: ("JUMLAH_r(L2.E7.BEBAN_PEML[r])", "PR-E7.5", "Beban garansi"),
 19: ("JUMLAH_r(L2.E7.PDPT_POC[r] / L2.E7.NILAI_EFEKTIF[r] * L3.PRD60.DENDA_ESTIMASI[r])", "PR-E6.4", "Pengurang pendapatan – denda keterlambatan"),
 20: ("JUMLAH_c(L1.14.PIUTANG[c])", "PR-E7.1", "Piutang usaha"),
 21: ("L2.E7.AMORT_PENGEMBANGAN", "PR-E2.3", "Beban amortisasi biaya pengembangan"),
}
CAT60 = {
 7: "Kontrak sepanjang waktu tidak menahan biaya langsung di barang dalam proses; produk seri titik waktu bukan engine paket ini, jadi baris ini tidak memuat nilai",
 12: "Beban kapasitas menganggur dan varians biaya aktual; scrap abnormal per kontrak belum dipisah",
 15: "Estimasi denda kumulatif pada persentase penyelesaian; denda mengurangi harga kontrak sehingga tidak ada saldo liabilitas terpisah di engine",
 16: "Memo selisih kurs atas bahan impor; arus laba rugi kurs ada di lapis umum",
 19: "Bagian denda dalam pendapatan periode ini; pendapatan kontrak sudah neto denda",
}
fsli_rows(X, FS, {7, 12, 15, 16, 19}, {n: dict(cat=c) for n, c in CAT60.items()})

# --- aktual dan cek (T1..T5)
X.k("PDPT_GL", "Pendapatan kontrak menurut buku besar", "Contract revenue per ledger", "Rp", "ARUS", "-", "PR-E7.2", "Akun pendapatan kontrak di buku besar", akun="PENJUALAN")
X.c("CEK_PDPT", "Cek pendapatan kontrak model sama dengan buku besar", "Modelled contract revenue vs ledger", "L3.PRD60.FSLI_1 + L3.PRD60.FSLI_2 - L3.PRD60.PDPT_GL", "-", "PR-E7.2", "T1",
    "Hanya bulan AKTUAL; selisih = kontrak belum dimasukkan atau persentase penyelesaian salah")
X.k("POSISI_KONTRAK_GL", "Posisi kontrak neto menurut piutang, retensi, dan uang muka di buku besar", "Net contract position per receivables, retention, and advances ledger", "Rp", "SALDO", "-", "PR-E7.3", "Saldo piutang usaha, retensi, dan uang muka di buku besar dan rekening koran",
    akun="PIUTANG")
X.c("CEK_POSISI_KONTRAK", "Cek posisi kontrak neto model sama dengan buku besar", "Modelled net contract position vs ledger", "(L3.PRD60.FSLI_3 - L3.PRD60.FSLI_4) - L3.PRD60.POSISI_KONTRAK_GL", "-", "PR-E7.3; PR-E7.6", "T2",
    "Selisih = tagihan belum diterbitkan atau uang muka belum dipotong")
X.k("STOK_MATERIAL_FISIK", "Material dan komponen menurut hitung fisik gudang dan lantai produksi", "Materials and components per physical count", "unit", "KUANTITAS", "m", "PR-E3.4", "Berita acara opname fisik gudang dan lantai produksi")
X.c("CEK_STOK_MATERIAL", "Cek material belum terpasang model sama dengan hitung fisik", "Modelled uninstalled material vs physical count", "L2.E7.STOK_UNIT[m] - L3.PRD60.STOK_MATERIAL_FISIK[m]", "m", "PR-E3.4; PR-E3.6", "T3",
    "Selisih = scrap tak tercatat atau material belum terpasang salah diukur")
X.k("STOK_SERI_FISIK", "Suku cadang menurut hitung fisik per nomor seri", "Spare parts per serial-number count", "unit", "KUANTITAS", "-", "PR-E8.2", "Hasil opname fisik gudang suku cadang per nomor seri")
X.c("CEK_STOK_SERI", "Cek suku cadang model sama dengan hitung fisik per nomor seri", "Modelled spare parts vs serial count", "L2.E7.STOK_UNIT[m=" + M3 + "] - L3.PRD60.STOK_SERI_FISIK", "-", "PR-E8.2", "T4",
    "Selisih = penerimaan atau pengeluaran tak tercatat")
X.c("CEK_BIAYA_KONTRAK", "Cek biaya kontrak terjadi model sama dengan buku besar", "Modelled contract cost incurred vs ledger", "JUMLAH_r(L2.E7.BIAYA_KONTRAK[r]) - L2.E7.BIAYA_GL", "-", "PR-E5.5", "T5",
    "Hanya bulan AKTUAL; selisih = biaya belum dibebankan ke kontrak atau tagihan pemasok belum diterima")
X.k("KURS_GL", "Selisih kurs bahan impor menurut buku besar", "FX difference on imported materials per ledger", "Rp", "ARUS", "-", "PR-E3.2", "Buku besar selisih kurs pembayaran bahan impor", akun="SELISIH_KURS")
X.c("CEK_KURS", "Cek selisih kurs model sama dengan buku besar", "Modelled FX difference vs ledger", "L3.PRD60.FSLI_16 - L3.PRD60.KURS_GL", "-", "PR-E3.2", cat="Hanya bulan AKTUAL")

# =====================================================================================
# OPS-63 konsultan dan jasa TI: E8 memiliki kanal jam dan kanal perangkat; E7 memiliki kanal proyek harga tetap dan layanan terkelola
# =====================================================================================
X = L3("OPS-63"); P = X.P; F8 = "L2.E8"; F7 = "L2.E7"
KJ = "jam orang (T&M)"; KP = "perangkat dan lisensi pihak ketiga"; KF = "proyek harga tetap dan milestone"; KM = "layanan terkelola berlangganan"
PJ = "jam konsultasi dan implementasi"; PH = "perangkat keras pihak ketiga"; PL = "lisensi pihak ketiga"
MH = "perangkat keras untuk dijual kembali"; ML = "lisensi untuk dijual kembali"
RF = "proyek harga tetap per milestone"; RM = "layanan terkelola berlangganan"
KANAL_LIST = "jam orang (T&M); perangkat dan lisensi pihak ketiga; proyek harga tetap dan milestone; layanan terkelola berlangganan"
X.d("PERAN_E8", "Peran konsultan", "Consultant roles", "r", F8 + ".PERAN", "OP-E3.1", "konsultan senior; konsultan menengah; konsultan junior; milik engine jam tertagih")
X.d("JASA_E8", "Lini jasa dan penjualan kembali", "Service lines and resale", "p", F8 + ".JASA", "OP-E1.3",
    "jam konsultasi dan implementasi; perangkat keras pihak ketiga; lisensi pihak ketiga; milik engine jam tertagih: jam orang dan penjualan kembali perangkat dan lisensi")
X.d("KANAL_E8", "Kanal pendapatan engine jam tertagih", "Revenue channels of the billable hours engine", "c", F8 + ".KANAL", "OP-E2.2",
    KANAL_LIST + "; daftar sama dengan engine proyek. Engine jam tertagih memiliki kanal jam orang dan kanal perangkat dan lisensi; kanal lain dimiliki engine proyek")
X.d("BAHAN_E8", "Perangkat dan lisensi dibeli untuk dijual kembali", "Hardware and licences bought for resale", "m", F8 + ".BAHAN", "OP-E7.1", MH + "; " + ML + "; milik engine jam tertagih")
X.d("SUMBER_DAYA_E8", "Lingkungan kerja internal", "Internal work environments", "s", F8 + ".SUMBER_DAYA", "OP-E3.1", "lingkungan pengembangan dan uji internal; milik engine jam tertagih")
X.d("KONTRAK_E7", "Kontrak proyek dan layanan terkelola", "Fixed-price projects and managed services", "r", F7 + ".PROYEK", "OP-E2.2", RF + "; " + RM + "; milik engine proyek")
X.d("ITEM_E7", "Item pekerjaan kontrak", "Contract work items", "i", F7 + ".ITEM", "OP-E2.2", "analisis dan desain; pembangunan dan integrasi; operasi dan dukungan; milik engine proyek")
X.d("KANAL_E7", "Kanal pendapatan engine proyek", "Revenue channels of the project engine", "c", F7 + ".KANAL", "OP-E2.2",
    KANAL_LIST + "; daftar sama dengan engine jam tertagih. Engine proyek memiliki kanal proyek harga tetap dan layanan terkelola")
X.d("BAHAN_E7", "Lisensi dan layanan cloud proyek", "Project licences and cloud services", "m", F7 + ".BAHAN", "OP-E7.4", "lisensi dan layanan cloud proyek; milik engine proyek")
X.d("SUMBER_E7", "Lingkungan kerja proyek", "Project work environments", "s", F7 + ".SUMBER", "OP-E4.1", "lingkungan pengembangan dan uji proyek; milik engine proyek")

# --- E8: peran, kapasitas, jam
X.z("PORSI_PERAN_E8", F8 + ".PORSI_PERAN", "Porsi karyawan langsung menurut peran", "Direct headcount share by role", "%", "TARIF", "r", "OP-E3.2")
X.z("HC_HARIAN_E8", F8 + ".HC_HARIAN_R", "Tenaga harian atau kontrak menurut peran", "Daily or contract staff by role", "orang", "KUANTITAS", "r", "OP-E3.2")
X.z("JAM_HARI_E8", F8 + ".JAM_SHIFT", "Jam kerja per hari menurut peran", "Working hours per day by role", "jam", "KUANTITAS", "r", "OP-E3.1", ue="hrs")
X.z("HARI_ABSEN_E8", F8 + ".HARI_ABSEN", "Hari cuti, pelatihan, dan jam internal per bulan", "Leave, training, and internal days per month", "hari", "KUANTITAS", "r", "OP-E3.1")
X.z("JAM_LEMBUR_E8", F8 + ".JAM_LEMBUR", "Jam lembur menurut peran", "Overtime hours by role", "jam", "KUANTITAS", "r", "OP-E4.1")
X.z("UNIT_ALAT_E8", F8 + ".UNIT_ALAT", "Unit lingkungan kerja internal", "Internal work environment units", "unit", "KUANTITAS", "s", "OP-E3.1")
X.z("JAM_OPERASI_ALAT_E8", F8 + ".JAM_OPERASI_ALAT", "Jam operasi lingkungan kerja per hari", "Work environment operating hours per day", "jam", "KUANTITAS", "s", "OP-E3.1")
X.z("HENTI_ALAT_E8", F8 + ".HENTI_ALAT_PCT", "Waktu henti lingkungan kerja", "Work environment downtime", "%", "TARIF", "s", "OP-E3.1")
X.z("JAM_ALAT_UNIT_E8", F8 + ".JAM_ALAT_UNIT", "Jam lingkungan kerja per unit jasa", "Work environment hours per service unit", "jam/unit", "TARIF", "p,s", "OP-E4.1")
X.z("JAM_UNIT_E8", F8 + ".JAM_UNIT", "Jam menurut peran per unit jam tertagih", "Hours by role per billable hour", "jam/unit", "TARIF", "p,r", "OP-E1.2; OP-E4.1", ue="hrs", sifat="VAR",
    cat="Bauran peran dalam jam tertagih; jam estimasi per peran dari pemecahan lingkup")
X.z("ULANG_PCT_E8", F8 + ".ULANG_PCT", "Jam perbaikan dan pengerjaan ulang ditanggung sendiri", "Rework hours borne by the firm", "%", "TARIF", "p", "OP-E4.2", sifat="VAR")
X.z("QC_PCT_E8", F8 + ".QC_PCT", "Jam tinjauan mutu internal", "Internal quality review hours", "%", "TARIF", "p", "OP-E4.2", sifat="VAR")
X.z("TUNGGU_PCT_E8", F8 + ".TUNGGU_PCT", "Jam menunggu klien atau lingkungan", "Hours waiting for client or environment", "%", "TARIF", "p", "OP-E4.2", sifat="VAR")
X.z("PERMINTAAN_E8", F8 + ".PERMINTAAN", "Permintaan jam dan unit penjualan kembali menurut kanal", "Hours and resale unit demand by channel", "unit", "KUANTITAS", "p,c", "OP-E1.5; OP-E4.1")
X.z("TOLAK_UNIT_E8", F8 + ".TOLAK_UNIT", "Permintaan yang tidak dilayani", "Demand not served", "unit", "KUANTITAS", "p,c", "OP-E3.1")
X.z("VOL_TAK_TAGIH_E8", F8 + ".VOL_TAK_TAGIH", "Jam di luar lingkup atau dihapus tidak ditagih", "Out-of-scope or written-off unbilled hours", "unit", "KUANTITAS", "p,c", "OP-E4.2; OP-E4.4", ue="creep",
    cat="Jam di luar lingkup yang tidak berhasil dijadikan change request menjadi biaya tanpa pendapatan")
X.a("TARIF_JAM_E8", "Tarif jam menurut peran sebagai bauran terhadap tarif jual", "Billing rate per hour", "Rp/unit", "TARIF", "-", "OP-E1.3", masuk=F8 + ".HARGA[p=" + PJ + ",c=" + KJ + "]", ue="rate", sifat="VAR",
    cat="Tarif jual = biaya per jam dibagi (porsi penuh dikurangi margin target), ditambah cadangan risiko; diisi sebagai tarif transaksi")
X.z("DISKON_E8", F8 + ".DISKON_PCT", "Diskon dan potongan tarif menurut kanal", "Rate discounts by channel", "%", "TARIF", "p,c", "OP-E1.4", sifat="VAR")
X.z("SLA_E8", F8 + ".POTONGAN_SLA_PCT", "Potongan karena capaian layanan menurut kanal", "Service level credits by channel", "%", "TARIF", "p,c", "OP-E5.2", sifat="VAR")
X.z("HARI_WIP_E8", F8 + ".HARI_BELUM_TAGIH", "Hari pekerjaan belum ditagih menurut kanal", "Unbilled work days by channel", "hari", "KUANTITAS", "c", "OP-E6.1; OP-E6.5", ue="wc")
X.a("UM_KLIEN_E8", "Penagihan di muka dari klien menurut kanal", "Client advance billings by channel", "Rp", "ARUS", "c", "OP-E2.3", masuk=F8 + ".UM_KONTRAK_TERIMA", akun="UM_KONTRAK")
X.z("DINAS_UNIT_E8", F8 + ".DINAS_UNIT", "Biaya perjalanan per unit jam", "Travel quantity per billable unit", "unit", "TARIF", "p", "OP-E4.3", ue="direct", sifat="VAR")
X.z("TARIF_DINAS_E8", F8 + ".TARIF_DINAS", "Tarif perjalanan dan biaya langsung proyek", "Travel and project direct cost rate", "Rp/unit", "TARIF", "p", "OP-E4.3", sifat="VAR")
X.z("TAGIH_DINAS_E8", F8 + ".TAGIH_DINAS_PCT", "Porsi biaya langsung yang ditagih balik ke klien", "Share of direct cost recharged to the client", "%", "TARIF", "p", "OP-E4.3")
X.z("HARI_UM_DINAS_E8", F8 + ".HARI_UM_DINAS", "Hari uang muka perjalanan", "Travel advance days", "hari", "KUANTITAS", "-", "OP-E4.3")
X.z("SUBKON_UNIT_E8", F8 + ".SUBKON_UNIT", "Biaya subkontraktor dan freelancer per unit jam", "Subcontractor and freelancer cost per billable unit", "Rp/unit", "TARIF", "p", "OP-E3.3", ue="thirdp", sifat="VAR")
X.z("HARI_GAJI_E8", F8 + ".HARI_UTANG_GAJI", "Hari gaji terutang akhir bulan", "Payroll payable days at month end", "hari", "KUANTITAS", "-", "OP-E3.4")

# --- penjualan kembali perangkat dan lisensi: prinsipal atau agen
X.a("HARGA_JUAL_HW", "Harga jual perangkat keras ke klien per unit", "Hardware selling price to client per unit", "Rp/unit", "TARIF", "-", "OP-E7.1", sifat="VAR")
X.a("HARGA_BELI_HW", "Harga beli perangkat keras dari pemasok per unit", "Hardware purchase price from supplier per unit", "Rp/unit", "TARIF", "-", "OP-E7.1", masuk=F8 + ".HARGA_LOKAL[m=" + MH + "]", sifat="VAR")
X.a("PRINSIPAL_HW", "Porsi penjualan perangkat keras yang berstatus prinsipal", "Share of hardware sales where the firm is principal", "%", "TARIF", "-", "OP-E7.2",
    cat="Hasil penilaian: prinsipal bila perusahaan mengendalikan barang sebelum diserahkan (risiko persediaan, penetapan harga sendiri); agen bila hanya mengatur pengadaan")
X.f("HARGA_EFEKTIF_HW", "Harga pengakuan perangkat keras: bruto bila prinsipal, komisi bila agen", "Recognised hardware price: gross if principal, commission if agent", "Rp/unit", "TARIF",
    "L3.OPS63.HARGA_JUAL_HW - (L1.0.SATU - L3.OPS63.PRINSIPAL_HW) * L3.OPS63.HARGA_BELI_HW", "-", "OP-E7.2; OP-E7.3", masuk=F8 + ".HARGA[p=" + PH + ",c=" + KP + "]", ue="hw",
    cat="Porsi agen hanya mengakui selisih harga jual dan harga beli sebagai pendapatan")
X.f("RESEP_HW", "Perangkat keras dibeli dan dikeluarkan ke beban pokok per unit terjual", "Hardware bought and expensed per unit sold", "unit", "KUANTITAS", "L3.OPS63.PRINSIPAL_HW", "-", "OP-E7.2; OP-E7.3",
    masuk=F8 + ".RESEP[p=" + PH + ",m=" + MH + "]", ue="hwc", cat="Hanya porsi prinsipal yang menimbulkan persediaan dan beban pokok perangkat; porsi agen tidak menyentuh persediaan")
X.a("HARGA_JUAL_LIS", "Harga jual lisensi ke klien per unit", "Licence selling price to client per unit", "Rp/unit", "TARIF", "-", "OP-E7.1", sifat="VAR")
X.a("HARGA_BELI_LIS", "Harga beli lisensi dari penerbit per unit", "Licence purchase price from publisher per unit", "Rp/unit", "TARIF", "-", "OP-E7.1", masuk=F8 + ".HARGA_LOKAL[m=" + ML + "]", sifat="VAR")
X.a("PRINSIPAL_LIS", "Porsi penjualan lisensi yang berstatus prinsipal", "Share of licence sales where the firm is principal", "%", "TARIF", "-", "OP-E7.2",
    cat="Lisensi yang hanya diteruskan dari penerbit biasanya berstatus agen; prinsipal bila ada pengendalian sebelum diserahkan")
X.f("HARGA_EFEKTIF_LIS", "Harga pengakuan lisensi: bruto bila prinsipal, komisi bila agen", "Recognised licence price: gross if principal, commission if agent", "Rp/unit", "TARIF",
    "L3.OPS63.HARGA_JUAL_LIS - (L1.0.SATU - L3.OPS63.PRINSIPAL_LIS) * L3.OPS63.HARGA_BELI_LIS", "-", "OP-E7.2; OP-E7.3", masuk=F8 + ".HARGA[p=" + PL + ",c=" + KP + "]", ue="hw")
X.f("RESEP_LIS", "Lisensi dibeli dan dikeluarkan ke beban pokok per unit terjual", "Licences bought and expensed per unit sold", "unit", "KUANTITAS", "L3.OPS63.PRINSIPAL_LIS", "-", "OP-E7.2; OP-E7.3",
    masuk=F8 + ".RESEP[p=" + PL + ",m=" + ML + "]", ue="hwc")
X.z("SELISIH_PAKAI_E8", F8 + ".SELISIH_PAKAI", "Selisih pakai perangkat dan lisensi", "Hardware and licence usage variance", "%", "TARIF", "m", "OP-E7.1", sifat="VAR")
X.z("DIO_BAHAN_E8", F8 + ".DIO_BAHAN", "Hari persediaan perangkat sebelum diserahkan", "Hardware stock days before delivery", "hari", "KUANTITAS", "m", "OP-E7.1",
    cat="Barang yang belum diserahkan ditahan sebagai persediaan")

# --- E8: overhead dan bersama
X.z("PEML_ALAT_E8", F8 + ".POOL_PEML_ALAT_DASAR", "Peralatan kerja dan perangkat staf", "Staff work equipment and devices", "Rp", "MEMO", "-", "OP-E3.1", sifat="SEMI")
X.z("KENDARAAN_E8", F8 + ".POOL_KENDARAAN_DASAR", "Kendaraan operasional", "Operating vehicles", "Rp", "MEMO", "-", "OP-E4.3", sifat="SEMI")
X.z("LISENSI_E8", F8 + ".POOL_LISENSI_DASAR", "Lisensi alat bantu proyek dan sertifikasi", "Project tool licences and certifications", "Rp", "MEMO", "-", "OP-E7.4", sifat="TETAP")
X.z("UTIL_E8", F8 + ".POOL_UTIL_OPS_DASAR", "Utilitas operasi dan komunikasi", "Operating utilities and communications", "Rp", "MEMO", "-", "OP-E3.1", sifat="SEMI")
X.z("ASURANSI_E8", F8 + ".POOL_ASURANSI_OPS_DASAR", "Asuransi tanggung gugat profesional", "Professional liability insurance", "Rp", "MEMO", "-", "OP-E1.4", sifat="TETAP")
X.z("PELATIHAN_E8", F8 + ".POOL_PELATIHAN_DASAR", "Pelatihan dan sertifikasi personel", "Personnel training and certification", "Rp", "MEMO", "-", "OP-E3.5", sifat="TETAP")
X.z("FASILITAS_E8", F8 + ".POOL_PEML_FASILITAS_DASAR", "Pemeliharaan fasilitas kantor", "Office facility upkeep", "Rp", "MEMO", "-", "OP-E3.1", sifat="TETAP")
X.z("KAP_NORMAL_E8", F8 + ".KAP_NORMAL", "Utilisasi normal lingkungan kerja", "Normal work environment utilisation", "%", "TARIF", "-", "OP-E3.5")
X.z("PORSI_INTERNAL_E8", F8 + ".PORSI_INTERNAL", "Porsi pendapatan dari pihak berelasi dalam grup", "Share of revenue from related parties in the group", "%", "TARIF", "c", "OP-E6.1")
X.z("PORSI_KAPITAL_E8", F8 + ".PORSI_KAPITAL", "Porsi pool SDM tidak langsung dan staf yang dikapitalisasi sebagai pengembangan internal", "Share of indirect and staff pool capitalised as internal development", "%", "TARIF", "-", "OP-E7.5", ue="amort",
    cat="Hanya tahap pengembangan yang memenuhi syarat layak teknis dan komersial; tahap riset beban. Pool SDM engine hanya staf tidak langsung dan staf; jam konsultan langsung yang mengembangkan perangkat belum bisa dikapitalisasi lewat blok ini")
X.z("MASA_AMORT_E8", F8 + ".MASA_AMORT_PENGEMBANGAN", "Umur manfaat aset pengembangan internal, dalam bulan", "Useful life of internally developed asset in months", "bulan", "KUANTITAS", "-", "OP-E7.6", ue="amort")

# --- porsi bersama kedua engine
X.a("PORSI_BERSAMA_E8", "Porsi biaya bersama yang dipikul engine jam tertagih", "Shared cost share borne by the billable hours engine", "%", "TARIF", "-", "OP-E3.2", masuk=F8 + ".PORSI_BERSAMA",
    cat="SDM langsung, SDM tidak langsung, staf, dan penyusutan lapis umum; dasar jam orang jam tertagih terhadap jam seluruh paket. Jumlah dengan porsi engine proyek harus penuh dan diperiksa L1.9.CEK_SDM_BERSAMA")
X.a("PORSI_BERSAMA_E7", "Porsi biaya bersama yang dipikul engine proyek", "Shared cost share borne by the project engine", "%", "TARIF", "-", "OP-E5.3", masuk=F7 + ".PORSI_BERSAMA",
    cat="Dasar jam orang proyek harga tetap dan layanan terkelola terhadap jam seluruh paket; jumlah dengan porsi engine jam tertagih harus penuh")
X.c("CEK_PORSI_BERSAMA", "Cek porsi biaya bersama kedua engine menutup seluruh biaya", "Shared cost shares of both engines sum to full", "L3.OPS63.PORSI_BERSAMA_E8 + L3.OPS63.PORSI_BERSAMA_E7 - L1.0.SATU", "-", "OP-E3.2; OP-E5.3",
    cat="Selisih berarti sebagian biaya SDM bersama tidak terbebani atau terbebani ganda; mendukung L1.9.CEK_SDM_BERSAMA")

# --- E7: proyek harga tetap dan layanan terkelola
X.a("PEMILIK_PROYEK", "Kanal pemilik proyek harga tetap", "Owning channel of the fixed-price project", "teks", "TEKS", "-", "OP-E2.2", masuk=F7 + ".PEMILIK[r=" + RF + "]")
X.a("PEMILIK_LAYANAN", "Kanal pemilik layanan terkelola", "Owning channel of the managed service", "teks", "TEKS", "-", "OP-E2.2", masuk=F7 + ".PEMILIK[r=" + RM + "]")
X.z("BULAN_TTD_E7", F7 + ".BULAN_KONTRAK", "Bulan penandatanganan kontrak", "Contract signing month", "bulan", "TEKS", "r", "OP-E2.1")
X.z("BULAN_SERAH_E7", F7 + ".BULAN_FHO", "Bulan serah terima akhir", "Final handover month", "bulan", "TEKS", "r", "OP-E5.1")
X.z("HARGA_KONTRAK_E7", F7 + ".NILAI_KONTRAK_LANGSUNG", "Harga kontrak proyek dan layanan terkelola", "Contract price of projects and managed services", "Rp", "MEMO", "r", "OP-E2.2", ue="fix", sifat="TETAP",
    cat="Harga transaksi per kewajiban pelaksanaan; langganan = nilai per periode dikali bulan layanan")
X.z("VOL_ITEM_E7", F7 + ".VOL_RAP", "Volume jam anggaran per item", "Budget hours per item", "satuan item", "KUANTITAS", "r,i", "OP-E2.3")
X.z("KOEF_E7", F7 + ".KOEF", "Lisensi dan layanan cloud per satuan item", "Licences and cloud services per item unit", "satuan/unit", "TARIF", "i,m", "OP-E7.4")
X.z("HARGA_ANGGARAN_E7", F7 + ".HARGA_RAP_BAHAN", "Harga anggaran lisensi dan layanan cloud", "Budget price of licences and cloud services", "Rp/satuan", "TARIF", "m", "OP-E7.4", sifat="VAR")
X.z("UPAH_ANGGARAN_E7", F7 + ".RAP_UPAH_UNIT", "Biaya orang anggaran per satuan item", "Budget people cost per item unit", "Rp/unit", "TARIF", "r,i", "OP-E2.3", sifat="VAR")
X.z("ALAT_ANGGARAN_E7", F7 + ".RAP_ALAT_UNIT", "Biaya perangkat kerja anggaran per satuan item", "Budget work equipment cost per item unit", "Rp/unit", "TARIF", "r,i", "OP-E2.3", sifat="VAR")
X.z("OVH_ANGGARAN_E7", F7 + ".RAP_OVH", "Overhead anggaran proyek", "Budget project overhead", "Rp", "MEMO", "r", "OP-E2.3", sifat="TETAP")
X.z("KURVA_E7", F7 + ".KURVA_S_BULAN", "Porsi penyelesaian per item per bulan", "Item completion share per month", "%", "TARIF", "r,i", "OP-E5.3", ue="eac")
X.z("OVERRUN_E7", F7 + ".OVERRUN_SISA", "Perkiraan kelebihan biaya sisa pekerjaan", "Expected cost overrun on remaining work", "%", "TARIF", "r", "OP-E2.4; OP-E4.5", sifat="VAR",
    cat="Kontrak merugi hanya muncul pada proyek harga tetap; kelebihan biaya sisa mendorong estimasi biaya total")
X.z("TERMIN_E7", F7 + ".TERMIN_PCT", "Porsi harga kontrak ditagih per bulan menurut milestone atau langganan", "Share of contract price billed per month by milestone or subscription", "%", "TARIF", "r", "OP-E2.2; OP-E6.2")
X.z("UM_E7", F7 + ".UM_PCT", "Penagihan di muka sebagai persen harga kontrak", "Advance billing as share of contract price", "%", "TARIF", "r", "OP-E2.3; OP-E6.3",
    cat="Langganan ditagih di muka dicatat sebagai pendapatan diterima di muka dan diakui bulanan sesuai bulan terlayani")
X.z("RETENSI_E7", F7 + ".RETENSI_PCT", "Retensi sebagai persen tagihan", "Retention as share of billings", "%", "TARIF", "r", "OP-E6.5")
X.z("GARANSI_E7", F7 + ".GARANSI_PCT", "Garansi pascaserah sebagai persen pendapatan", "Post-handover warranty as share of revenue", "%", "TARIF", "r", "OP-E5.2", sifat="VAR")
X.a("BIAYA_PERBAIKAN_E7", "Biaya perbaikan garansi dipakai per bulan", "Warranty repair cost used per month", "Rp", "ARUS", "r", "OP-E5.2", masuk=F7 + ".BIAYA_PERBAIKAN", akun="K18_PROVISI_GARANSI")
X.z("HARGA_LOKAL_E7", F7 + ".HARGA_LOKAL", "Harga lisensi dan layanan cloud proyek per satuan", "Project licence and cloud price per unit", "Rp/unit", "TARIF", "m", "OP-E7.4", sifat="VAR")
X.z("SELISIH_PAKAI_E7", F7 + ".SELISIH_PAKAI", "Selisih pakai lisensi dan layanan cloud", "Licence and cloud usage variance", "%", "TARIF", "m", "OP-E7.4", sifat="VAR")
X.z("DIO_E7", F7 + ".DIO_BAHAN", "Hari persediaan lisensi dibeli di muka", "Prepaid licence stock days", "hari", "KUANTITAS", "m", "OP-E7.4")
X.z("USANG_E7", F7 + ".USANG_BAHAN_PCT", "Porsi lisensi dibeli di muka yang tidak terpakai", "Share of prepaid licences unused", "%", "TARIF", "m", "OP-E7.4")
X.z("PORSI_SUBKON_E7", F7 + ".PORSI_SUBKON", "Porsi item dikerjakan subkontraktor", "Share of item performed by subcontractors", "%", "TARIF", "r,i", "OP-E3.3", ue="sub")
X.z("HARGA_SUBKON_E7", F7 + ".HARGA_SUBKON", "Harga subkontraktor per satuan item", "Subcontractor price per item unit", "Rp/unit", "TARIF", "r,i", "OP-E3.3", sifat="VAR")
X.z("UNIT_SD_E7", F7 + ".UNIT_SD", "Unit lingkungan kerja proyek", "Project work environment units", "unit", "KUANTITAS", "s", "OP-E4.1")
X.z("SHIFT_E7", F7 + ".SHIFT", "Shift per hari", "Shifts per day", "unit", "KUANTITAS", "s", "OP-E4.1")
X.z("JAM_SHIFT_E7", F7 + ".JAM_SHIFT", "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", "OP-E4.1")
X.z("HENTI_E7", F7 + ".HENTI_PCT", "Waktu henti lingkungan kerja proyek", "Project work environment downtime", "%", "TARIF", "s", "OP-E4.1")
X.z("JAM_SD_E7", F7 + ".JAM_SD_UNIT", "Jam lingkungan kerja per satuan item", "Work environment hours per item unit", "jam/unit", "TARIF", "i,s", "OP-E4.1", sifat="VAR")
X.z("JAM_HARI_E7", F7 + ".JAM_HARI_ORANG", "Jam kerja per orang per hari", "Working hours per person per day", "jam", "KUANTITAS", "-", "OP-E4.1")
X.z("JAM_ORANG_E7", F7 + ".JAM_ORANG_UNIT", "Jam orang per satuan item", "Labour hours per item unit", "jam/unit", "TARIF", "i", "OP-E4.1", sifat="VAR")
X.z("KANTOR_E7", F7 + ".POOL_KANTOR_LAP_DASAR", "Kantor dan fasilitas proyek", "Project office and facilities", "Rp", "MEMO", "-", "OP-E2.5", sifat="TETAP")
X.z("UTIL_E7", F7 + ".POOL_UTIL_LAP_DASAR", "Utilitas dan komunikasi proyek", "Project utilities and communications", "Rp", "MEMO", "-", "OP-E2.5", sifat="SEMI")
X.z("PEML_E7", F7 + ".POOL_PEML_ALAT_DASAR", "Pemeliharaan perangkat kerja proyek", "Project work equipment upkeep", "Rp", "MEMO", "-", "OP-E2.5", sifat="SEMI")
X.z("KESELAMATAN_E7", F7 + ".POOL_KESELAMATAN_DASAR", "Keselamatan dan keamanan informasi proyek", "Project safety and information security", "Rp", "MEMO", "-", "OP-E2.5", sifat="TETAP")
X.z("ASURANSI_E7", F7 + ".POOL_ASURANSI_CAR_DASAR", "Asuransi proyek", "Project insurance", "Rp", "MEMO", "-", "OP-E1.4", sifat="TETAP")
X.z("PENGAMANAN_E7", F7 + ".POOL_PENGAMANAN_DASAR", "Pengamanan lingkungan proyek", "Project environment security", "Rp", "MEMO", "-", "OP-E2.5", sifat="TETAP")
X.z("UJI_MUTU_E7", F7 + ".POOL_UJI_MUTU_DASAR", "Pengujian dan penerimaan proyek", "Project testing and acceptance", "Rp", "MEMO", "-", "OP-E5.2", sifat="TETAP")
X.z("KAP_NORMAL_E7", F7 + ".KAP_NORMAL", "Utilisasi normal lingkungan kerja proyek", "Normal project environment utilisation", "%", "TARIF", "-", "OP-E4.1")
X.z("PORSI_INTERNAL_E7", F7 + ".PORSI_INTERNAL", "Porsi pendapatan dari pihak berelasi dalam grup", "Share of revenue from related parties in the group", "%", "TARIF", "c", "OP-E6.1")

# --- peta unit economics
X.f("PDPT_TOTAL_MEMO", "Pendapatan seluruh kanal", "Revenue of all channels", "Rp", "MEMO",
    "JUMLAH_p(JUMLAH_c(L2.E8.PDPT_NETO[p,c])) + JUMLAH_r(L2.E7.PDPT_POC[r])", "-", "OP-E4.2; OP-E5.3; OP-E6.2; OP-E7.3", ue="rev", fsli="Pendapatan usaha")
X.f("MARGIN_MEMO", "Laba kotor seluruh kanal", "Gross profit of all channels", "Rp", "MEMO",
    "L3.OPS63.PDPT_TOTAL_MEMO - JUMLAH_p(L2.E8.HPP[p]) - L2.E8.BENCH - JUMLAH_r(L2.E7.BIAYA_KONTRAK[r])", "-", "OP-E4.5; OP-E7.7", ue="m", fsli="Laba kotor")
X.f("HPP_TOTAL_MEMO", "Beban pokok seluruh kanal", "Cost of revenue of all channels", "Rp", "MEMO",
    "JUMLAH_p(L2.E8.HPP[p]) + L2.E8.BENCH + JUMLAH_r(L2.E7.BIAYA_KONTRAK[r])", "-", "OP-E4.2", ue="cost", fsli="Beban pokok pendapatan")
X.f("JAM_TERTAGIH_MEMO", "Jam tertagih seluruh peran", "Billable hours of all roles", "jam", "KUANTITAS", "JUMLAH_r(L2.E8.JAM_TERTAGIH[r])", "-", "OP-E4.2", ue="hrs")
X.f("PDPT_PROYEK_MEMO", "Pendapatan proyek harga tetap", "Fixed-price project revenue", "Rp", "MEMO", "L2.E7.PDPT_POC[r=" + RF + "]", "-", "OP-E5.3", ue="fix", fsli="Pendapatan usaha – jasa proyek")
X.f("PDPT_PERANGKAT_MEMO", "Pendapatan penjualan perangkat dan lisensi", "Hardware and licence sales revenue", "Rp", "MEMO",
    "JUMLAH_c(L2.E8.PDPT_NETO[p=" + PH + ",c]) + JUMLAH_c(L2.E8.PDPT_NETO[p=" + PL + ",c])", "-", "OP-E7.3", ue="hw", fsli="Pendapatan usaha – penjualan perangkat dan lisensi pihak ketiga")
X.f("PDPT_LANGGANAN_MEMO", "Pendapatan layanan terkelola berlangganan", "Managed service subscription revenue", "Rp", "MEMO", "L2.E7.PDPT_POC[r=" + RM + "]", "-", "OP-E6.3; OP-E6.4", ue="sub",
    fsli="Pendapatan usaha – layanan terkelola berlangganan")
X.f("BIAYA_ORANG_MEMO", "Biaya orang proyek dan jam", "People cost of projects and hours", "Rp", "MEMO",
    "JUMLAH_p(L2.E8.UPAH_PRODUK[p]) + L2.E8.BENCH + JUMLAH_r(L2.E7.UPAH_PROYEK[r])", "-", "OP-E3.4", ue="staff", fsli="Beban pokok – gaji dan tunjangan staf proyek")
X.f("BENCH_MEMO", "Beban tenaga menganggur", "Bench cost", "Rp", "MEMO", "L2.E8.BENCH", "-", "OP-E3.5", ue="bench", fsli="Beban pokok – gaji dan tunjangan staf proyek")
X.f("EAC_MEMO", "Estimasi biaya total proyek harga tetap", "Estimated total cost of fixed-price project", "Rp", "MEMO", "L2.E7.EAC[r=" + RF + "]", "-", "OP-E4.5; OP-E5.3", ue="eac", fsli="Pendapatan usaha – jasa proyek")

FS = {
 1: ("JUMLAH_c(L2.E8.PDPT_NETO[p=" + PJ + ",c])", "OP-E6.2", "Pendapatan usaha – jasa konsultasi dan T&M"),
 2: ("L2.E7.PDPT_POC[r=" + RF + "]", "OP-E5.3", "Pendapatan usaha – jasa proyek"),
 3: ("L2.E7.PDPT_POC[r=" + RM + "]", "OP-E6.4", "Pendapatan usaha – layanan terkelola berlangganan"),
 4: ("JUMLAH_p(L2.E8.UPAH_PRODUK[p]) + L2.E8.BENCH + JUMLAH_r(L2.E7.UPAH_PROYEK[r])", "OP-E3.4; OP-E4.2", "Beban pokok – gaji dan tunjangan staf proyek"),
 5: ("JUMLAH_p(L2.E8.BIAYA_SUBKON[p]) + JUMLAH_r(L2.E7.BIAYA_SUBKON_SEWA[r])", "OP-E3.3; OP-E7.4", "Beban pokok – subkontraktor"),
 6: ("JUMLAH_p(L2.E8.BIAYA_DINAS[p])", "OP-E4.3", "Beban pokok – biaya langsung proyek"),
 7: ("JUMLAH_r(L2.E7.BEBAN_RUGI[r])", "OP-E5.5", "Beban pokok – cadangan kontrak merugi"),
 8: ("L2.E8.AMORT_PENGEMBANGAN", "OP-E7.6", "Beban pokok – amortisasi perangkat lunak"),
 9: ("JUMLAH_c(L1.14.PIUTANG[c])", "OP-E6.5", "Piutang usaha"),
 10: ("JUMLAH_r(L2.E7.ASET_KONTRAK[r]) + JUMLAH_c(L2.E8.ASET_BELUM_TAGIH[c])", "OP-E5.4", "Aset kontrak (tagihan belum ditagih)"),
 11: ("JUMLAH_r(L2.E7.LIAB_KONTRAK[r]) + L2.E7.UM_SALDO[r=" + RF + "] + JUMLAH_c(L2.E8.PDPT_MUKA[c])", "OP-E2.3; OP-E5.4", "Liabilitas kontrak – penagihan di muka"),
 12: ("L2.E7.UM_SALDO[r=" + RM + "]", "OP-E6.3; OP-E6.4", "Pendapatan diterima di muka"),
 13: ("JUMLAH_m(L2.E8.SALDO_BAHAN[m])", "OP-E7.1; OP-E7.3", "Persediaan perangkat untuk proyek"),
 14: ("L2.E8.SALDO_PENGEMBANGAN", "OP-E7.5; OP-E7.6", "Aset tak berwujud – perangkat lunak dikembangkan"),
 15: ("JUMLAH_c(L2.E8.PDPT_NETO[p=" + PH + ",c]) + JUMLAH_c(L2.E8.PDPT_NETO[p=" + PL + ",c])", "OP-E7.2; OP-E7.3", "Pendapatan usaha – penjualan perangkat dan lisensi pihak ketiga"),
 16: ("L2.E8.HPP[p=" + PH + "] + L2.E8.HPP[p=" + PL + "]", "OP-E7.3", "Beban pokok – perangkat dan lisensi dijual"),
}
CAT63 = {
 4: "Gaji dan tunjangan staf langsung termasuk tenaga menganggur; jam konsultan yang mengembangkan aset internal belum dikeluarkan",
 10: "Pekerjaan belum ditagih dari engine jam tertagih ditambah aset kontrak proyek, disajikan neto per kontrak",
 11: "Liabilitas kontrak proyek, uang muka proyek, dan penagihan di muka kanal jam",
 12: "Langganan ditagih di muka dikurangi bulan terlayani, bagian uang muka kontrak layanan terkelola",
 16: "Beban pokok hanya muncul bila prinsipal; porsi agen tidak punya beban pokok",
}
fsli_rows(X, FS, {12, 13}, {n: dict(cat=c) for n, c in CAT63.items()})

# --- aktual dan cek (T1..T6, pembanding prinsipal dan agen)
X.k("JAM_FAKTUR_AKT", "Jam di faktur T&M menurut peran", "Hours on T&M invoices by role", "jam", "KUANTITAS", "r", "OP-E6.2", "Rekap faktur T&M per peran")
X.c("CEK_JAM_FAKTUR", "Cek jam tertagih timesheet sama dengan jam di faktur", "Timesheet billable hours vs invoice hours", "L2.E8.JAM_TERTAGIH[r] - L3.OPS63.JAM_FAKTUR_AKT[r]", "r", "OP-E4.2; OP-E6.2", "T1",
    "Selisih = jam lupa ditagih atau penghapusan yang sah")
X.k("PDPT_GL", "Pendapatan usaha menurut buku besar", "Revenue per ledger", "Rp", "ARUS", "-", "OP-E5.3", "Akun pendapatan usaha di buku besar", akun="PENJUALAN")
X.c("CEK_PDPT", "Cek pendapatan proyek dan jam model sama dengan buku besar", "Modelled project and hours revenue vs ledger", "L3.OPS63.FSLI_1 + L3.OPS63.FSLI_2 + L3.OPS63.FSLI_3 + L3.OPS63.FSLI_15 - L3.OPS63.PDPT_GL", "-", "OP-E5.3; OP-E6.2", "T2",
    "Hanya bulan AKTUAL; selisih di luar pembulatan diselidiki")
X.k("SUBKON_FAKTUR_AKT", "Tagihan subkontraktor menurut faktur dan rekap pemasok", "Subcontractor charges per supplier invoices", "Rp", "ARUS", "-", "OP-E3.3", "Faktur dan rekap tagihan pemasok subkontraktor", akun="HPP_JASA")
X.c("CEK_SUBKON", "Cek biaya subkontraktor model sama dengan faktur pemasok", "Modelled subcontractor cost vs supplier invoices", "L3.OPS63.FSLI_5 - L3.OPS63.SUBKON_FAKTUR_AKT", "-", "OP-E3.3", "T3",
    "Selisih = jam belum ditagih pemasok atau salah tarif")
X.c("CEK_BIAYA_ORANG", "Cek biaya orang model sama dengan penggajian di buku besar", "Modelled people cost vs payroll ledger", "L3.OPS63.FSLI_4 - L2.E8.BIAYA_SDM_GL", "-", "OP-E3.4; OP-E4.2", "T4",
    "Selisih = jam bench atau tarif biaya usang; hanya bulan AKTUAL")
X.k("POSISI_KONTRAK_GL", "Aset kontrak neto menurut kertas kerja proyek di buku besar", "Net contract position per ledger project schedules", "Rp", "SALDO", "-", "OP-E5.4", "Saldo aset dan liabilitas kontrak di buku besar", akun="ASET_KONTRAK")
X.c("CEK_POSISI_KONTRAK", "Cek aset dan liabilitas kontrak model sama dengan buku besar", "Modelled contract assets and liabilities vs ledger", "(L3.OPS63.FSLI_10 - L3.OPS63.FSLI_11) - L3.OPS63.POSISI_KONTRAK_GL", "-", "OP-E5.4", "T5",
    "Selisih harus habis setelah jurnal penyesuaian")
X.k("MUKA_GL", "Pendapatan layanan terkelola diterima di muka menurut buku besar", "Managed service deferred income per ledger", "Rp", "SALDO", "-", "OP-E6.4", "Saldo pendapatan diterima di muka di buku besar", akun="UM_KONTRAK")
X.c("CEK_MUKA", "Cek pendapatan langganan ditangguhkan model sama dengan buku besar", "Modelled deferred subscription income vs ledger", "L3.OPS63.FSLI_12 - L3.OPS63.MUKA_GL", "-", "OP-E6.3; OP-E6.4", "T6",
    "Selisih harus habis setelah jurnal penyesuaian")
X.k("PDPT_PERANGKAT_FAKTUR", "Penjualan perangkat dan lisensi menurut faktur ke klien", "Hardware and licence sales per client invoices", "Rp", "ARUS", "-", "OP-E7.3", "Faktur penjualan perangkat dan lisensi ke klien", akun="PENJUALAN")
X.c("CEK_PRINSIPAL_PDPT", "Cek pendapatan perangkat dan lisensi sesuai status prinsipal atau agen terhadap faktur", "Hardware and licence revenue by principal or agent status vs invoices", "L3.OPS63.FSLI_15 - L3.OPS63.PDPT_PERANGKAT_FAKTUR", "-", "OP-E7.2; OP-E7.3",
    cat="Pembanding penilaian prinsipal atau agen: faktur yang diakui bruto padahal berstatus agen membuat selisih positif; hanya bulan AKTUAL")
X.k("BELI_VENDOR_AKT", "Pembelian perangkat dan lisensi menurut faktur vendor", "Hardware and licence purchases per vendor invoices", "Rp", "ARUS", "-", "OP-E7.1", "Faktur pembelian vendor perangkat dan lisensi", akun="PERS_BAHAN")
X.c("CEK_PRINSIPAL_BELI", "Cek pembelian perangkat dan lisensi model sama dengan faktur vendor", "Modelled hardware and licence purchases vs vendor invoices", "JUMLAH_m(L2.E8.BELI_RP[m]) - L3.OPS63.BELI_VENDOR_AKT", "-", "OP-E7.1; OP-E7.2",
    cat="Pembelian hanya untuk porsi prinsipal; faktur vendor di luar porsi itu menandakan penilaian status perlu ditinjau; hanya bulan AKTUAL")

NONKEU = {
 "PRD-61": {"PR-E4.2": "pemindaian nomor rangka dan mesin adalah mampu telusur; tidak menggerakkan uang atau kuantitas persediaan",
            "PR-E5.3": "persetujuan tipe adalah syarat rilis; tidak punya nilai atau kuantitas, hanya menahan atau merilis unit"},
 "PRD-71": {"PR-E1.1": "pemeriksaan izin edar adalah syarat jadwal; tidak punya nilai atau kuantitas, hanya menahan produk tanpa izin",
            "PR-E2.4": "uji identitas dan kadar lot adalah keputusan mutu; hasilnya menahan atau merilis lot, kuantitas ditolak sudah di cadangan bahan",
            "PR-E3.4": "pengukuran dalam proses menahan batch sampai penyelidikan; tidak menggerakkan uang selain reject yang sudah di yield",
            "PR-E4.1": "penandaan nomor batch dan kedaluwarsa adalah kendali; kuantitas rencana sudah di volume produksi",
            "PR-E4.3": "pemeriksaan label dan brosur adalah kendali mutu; salah label hanya memicu kemas ulang yang sudah di reject"},
 "PRD-60": {"PR-E1.2": "pemeriksaan izin industri, izin ekspor, dan kewajiban imbal dagang adalah syarat tanda tangan kontrak; tidak punya nilai atau kuantitas sendiri",
            "PR-E2.6": "penerbitan versi BOM baku adalah kendali konfigurasi; anggaran biaya kontrak yang berubah sudah masuk lewat koefisien dan anggaran",
            "PR-E3.3": "penerimaan, pencocokan sertifikat material, dan karantina adalah kendali mutu; kuantitas diterima sudah di pembelian bahan",
            "PR-E5.3": "pencatatan nomor seri terpasang adalah mampu telusur; tidak menggerakkan uang"},
 "OPS-63": {"OP-E1.1": "pencatatan peluang dan penilaian kelayakan adalah kendali penerimaan klien; tidak punya nilai atau kuantitas sampai kontrak ditandatangani"}}
BELUM_MAN = {
 "PRD-61": {"PR-E8.1": "anggaran proyek perkakas dan biaya per unit menurut volume umur model belum ada; hanya penyusutan pabrik lewat pool penyusutan",
            "PR-E8.3": "amortisasi per unit menurut volume produksi belum ada di engine; L1.11 menyusutkan garis lurus per aset tanpa kelas perkakas (kandidat naik lapis)",
            "PR-E8.4": "beban amortisasi perkakas per unit belum dimodelkan; hanya pendekatan penyusutan pabrik",
            "ue:tool": "amortisasi perkakas per unit memakai pendekatan penyusutan pabrik dibagi unit; metode per unit belum ada",
            "F13": "perkakas belum dibedakan dari aset tetap lain di register; baris memakai seluruh nilai buku sebagai batas atas",
            "F14": "amortisasi per unit belum ada; baris memakai penyusutan pabrik sebagai pendekatan"},
 "PRD-71": {"PR-E8.1": "anggaran proyek riset belum dimodelkan; hanya porsi pool SDM yang dikapitalisasi sebagai pengembangan",
            "PR-E8.5": "biaya fase riset sebagai beban periode di bawah laba kotor belum ada; pool SDM yang tidak dikapitalisasi tetap masuk biaya produksi",
            "F13": "beban riset dan pengembangan di bawah laba kotor belum ada baris sendiri; baris memakai amortisasi pengembangan yang di engine masuk beban pokok"},
 "PRD-60": {"PR-E2.5": "kurva belajar biaya unit ke-n belum ada di engine proyek; biaya per satuan item tetap menurut anggaran",
            "PR-E5.1": "jam standar per unit menurut kurva belajar belum ada; jam orang per satuan item tetap",
            "F7": "produk seri titik waktu dan barang dalam proses bukan engine paket ini; baris tidak memuat nilai",
            "F15": "denda mengurangi harga kontrak sehingga tidak ada saldo liabilitas terpisah di engine; baris hanya memo estimasi kumulatif"},
 "OPS-63": {}}

# =====================================================================================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K20.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["kunci", "nama", "lapis", "jenis"])
    for k, n, l, j in AKUN_K20: w.writerow([k, n, l, j])

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"1":"perencanaan","2":"pengadaan dan bahan","3":"harga, pendapatan, dan kapasitas","4":"biaya dan pool","5":"hasil dan persediaan","6":"hasil, reject, dan susut",
        "8":"penjualan","9":"SDM dan upah","11":"kapitalisasi dan aset","12":"liabilitas dan provisi","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
for kode, tab in (("PRD-61", "L3-PRD-61"), ("PRD-71", "L3-PRD-71"), ("PRD-60", "L3-PRD-60"), ("OPS-63", "L3-OPS-63")):
    if tab not in ROWS: continue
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
        elif p["langkah"] in NONKEU.get(kode, {}):
            p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[kode][p["langkah"]]
        elif rs:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
            bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
            p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
        else:
            p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
    with open(fp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
    print("PETA", kode, len(rin), "belum:", belum)
