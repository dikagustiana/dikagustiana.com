"""K18: lapis 3 PRD-66 (rokok, engine konversi BOM) dan PRD-65 (minuman beralkohol, engine konversi yield) beserta PETA.
Blok pungutan per unit, PPN hasil tembakau, dan kemasan beredar ada di engine (alat/tambal_e2e3_blok.py); skrip ini hanya mengisinya dari lapis 3.
Menulis registry-L3-PRD-66.csv, registry-L3-PRD-65.csv, akun-tambahan-K18.csv, PETA-PRD-66.csv, PETA-PRD-65.csv. Tanpa angka bisnis.
Pakai: python3 -I bangun_K18.py [folder bp] [folder peta]"""
import csv, os, re, sys

BP = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/kerja/bp"
PETA = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/kerja/peta"
exec(open("/home/claude/alat/kuli/K18_bersama.py", encoding="utf-8").read())
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
ENG = {"E2": "engine konversi BOM", "E3": "engine konversi yield"}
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

for f in [os.path.join(BP, "akun-tb-usulan.csv")] + sorted(os.path.join(BP, x) for x in os.listdir(BP) if re.fullmatch(r"akun-tambahan-K\d+\.csv", x) and x != "akun-tambahan-K18.csv"):
    for a in csv.DictReader(open(f, encoding="utf-8")): A(a["kunci"], a["nama"], a["lapis"], a["jenis"])
for k, n, l, j in AKUN_K18: A(k, n, l, j)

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

# =====================================================================================
# PRD-66 rokok: engine konversi BOM (E2) saja
# =====================================================================================
X = L3("PRD-66"); P = X.P; E = "L2.E2"
X.d("PRODUK", "Produk rokok (unit pak)", "Cigarette products (pack unit)", "p", E + ".PRODUK", "PR-E5.1",
    "kretek mesin; kretek lintingan tangan; rokok putih mesin; milik engine konversi BOM: pendapatan, biaya konversi, dan blok pungutan per pak")
X.d("STASIUN", "Stasiun pabrik", "Plant stations", "s", E + ".STASIUN", "PR-E3.1",
    "racik dan saus; linting; kemas dan pita; milik engine konversi BOM. Stasiun linting dibayar borongan menurut batang disetor")
X.d("KANAL", "Saluran distribusi", "Distribution channels", "c", E + ".KANAL", "PR-E7.1",
    "distributor wilayah; grosir dan pengecer besar; milik engine konversi BOM")
X.d("BAHAN", "Bahan baku dan kemasan", "Materials and packaging", "m", E + ".BAHAN", "PR-E1.1",
    "tembakau daun; cengkeh; saus dan perisa; kertas rokok dan filter; kemasan pak dan karton; milik engine konversi BOM. Pita cukai bukan bahan: lewat blok pungutan")
X.d("ENERGI", "Jenis energi pabrik", "Plant energy types", "j", E + ".JENIS_ENERGI", "PR-E4.4", "listrik pabrik; milik engine konversi BOM")

# --- produk dan resep
X.a("ISI_PAK", "Batang per pak", "Sticks per pack", "unit", "KUANTITAS", "p", "PR-E5.1", cat="Dasar konversi batang ke pak; juga dasar tarif cukai per batang menjadi per pak")
X.a("GRAM_BATANG", "Gram tembakau dan cengkeh per batang", "Grams of tobacco and clove per stick", "unit", "KUANTITAS", "p", "PR-E4.5", ue="gram", cat="Standar; selisih aktual terhadap standar masuk selisih pakai bahan")
X.a("PORSI_CENGKEH", "Porsi cengkeh dalam racikan", "Clove share of the blend", "%", "TARIF", "p", "PR-E3.1", cat="Kosong untuk rokok putih")
X.f("RESEP_DAUN", "Kebutuhan daun per pak", "Leaf needed per pack", "unit", "TARIF",
    "L3.PRD66.GRAM_BATANG[p] * L3.PRD66.ISI_PAK[p] * (L1.0.SATU - L3.PRD66.PORSI_CENGKEH[p]) / L1.0.GRAM_PER_KG", "p", "PR-E3.1",
    masuk=E + ".RESEP[p,m=tembakau daun]", cat="Kilogram bahan per pak dari gram per batang, batang per pak, dan porsi racikan; kg racikan = kg komponen sebelum susut proses")
X.f("RESEP_CENGKEH", "Kebutuhan cengkeh per pak", "Clove needed per pack", "unit", "TARIF",
    "L3.PRD66.GRAM_BATANG[p] * L3.PRD66.ISI_PAK[p] * L3.PRD66.PORSI_CENGKEH[p] / L1.0.GRAM_PER_KG", "p", "PR-E3.1",
    masuk=E + ".RESEP[p,m=cengkeh]")
X.a("SAUS_PAK", "Saus dan perisa per pak", "Casing and flavour per pack", "unit", "KUANTITAS", "p", "PR-E3.1", masuk=E + ".RESEP[p,m=saus dan perisa]")
X.a("KERTAS_PAK", "Kertas rokok dan filter per pak", "Paper and filter per pack", "unit", "KUANTITAS", "p", "PR-E4.4", masuk=E + ".RESEP[p,m=kertas rokok dan filter]")
X.a("KEMASAN_PAK", "Kemasan pak dan karton per pak", "Pack and carton material per pack", "unit", "KUANTITAS", "p", "PR-E5.2",
    masuk=E + ".RESEP[p,m=kemasan pak dan karton]")
X.a("SUSUT_RACIK", "Susut proses racikan", "Blend process loss", "%", "TARIF", "p", "PR-E3.2", masuk=E + ".REJECT_PCT[p,s=racik dan saus]", sifat="VAR",
    cat="Susut di atas normal masuk beban kerugian produksi abnormal lewat afkir dan selisih")
X.f("YIELD_RACIK", "Yield racikan", "Blend yield", "%", "TARIF", "L1.0.SATU - L3.PRD66.SUSUT_RACIK[p]", "p", "PR-E3.2", ue="y", cat="Kg racikan dibagi kg bahan")
X.a("REJECT_LINTING", "Batang cacat di stasiun linting", "Defective sticks at rolling station", "%", "TARIF", "p", "PR-E4.2", masuk=E + ".REJECT_PCT[p,s=linting]", sifat="VAR")
X.a("REJECT_KEMAS", "Pak cacat di stasiun kemas", "Defective packs at packing station", "%", "TARIF", "p", "PR-E5.2", masuk=E + ".REJECT_PCT[p,s=kemas dan pita]", sifat="VAR")
X.a("SELISIH_GRAM", "Selisih gram aktual terhadap standar", "Actual gram variance against standard", "%", "TARIF", "-", "PR-E4.5", sifat="VAR")
X.a("SUSUT_SIMPAN_DAUN", "Susut simpan daun", "Leaf storage shrink", "%", "TARIF", "-", "PR-E2.2", ue="loss", sifat="VAR", cat="Kg masuk dikurangi kg keluar dibagi kg masuk")
X.a("SUSUT_SIMPAN_CENGKEH", "Susut simpan cengkeh", "Clove storage shrink", "%", "TARIF", "-", "PR-E2.2", sifat="VAR")
X.f("SELISIH_DAUN", "Selisih pakai daun", "Leaf usage variance", "%", "TARIF", "L3.PRD66.SUSUT_SIMPAN_DAUN + L3.PRD66.SELISIH_GRAM", "-", "PR-E2.2; PR-E4.5",
    masuk=E + ".SELISIH_PAKAI[m=tembakau daun]")
X.f("SELISIH_CENGKEH", "Selisih pakai cengkeh", "Clove usage variance", "%", "TARIF", "L3.PRD66.SUSUT_SIMPAN_CENGKEH + L3.PRD66.SELISIH_GRAM", "-", "PR-E2.2; PR-E4.5",
    masuk=E + ".SELISIH_PAKAI[m=cengkeh]")

# --- harga bahan dan persediaan
X.a("HARGA_DAUN", "Harga daun per kg rata-rata grade", "Average leaf price per kg", "Rp/unit", "TARIF", "-", "PR-E1.1; PR-E1.2", masuk=E + ".HARGA_LOKAL[m=tembakau daun]", ue="leaf", sifat="VAR",
    cat="Harga acuan per grade dibobot bauran grade; penilaian mutu per lot menentukan grade dan karena itu harga rata-rata")
X.a("HARGA_CENGKEH", "Harga cengkeh per kg", "Clove price per kg", "Rp/unit", "TARIF", "-", "PR-E1.1", masuk=E + ".HARGA_LOKAL[m=cengkeh]", ue="leaf", sifat="VAR")
X.a("HARGA_SAUS", "Harga saus dan perisa per kg", "Casing and flavour price per kg", "Rp/unit", "TARIF", "-", "PR-E1.1", masuk=E + ".HARGA_LOKAL[m=saus dan perisa]", sifat="VAR")
X.a("HARGA_KERTAS", "Harga kertas rokok dan filter per satuan", "Paper and filter price per unit", "Rp/unit", "TARIF", "-", "PR-E1.1", masuk=E + ".HARGA_LOKAL[m=kertas rokok dan filter]", sifat="VAR")
X.a("HARGA_KEMASAN", "Harga kemasan pak dan karton per satuan", "Pack and carton price per unit", "Rp/unit", "TARIF", "-", "PR-E1.1", masuk=E + ".HARGA_LOKAL[m=kemasan pak dan karton]", sifat="VAR")
X.a("HARI_SIMPAN_DAUN", "Hari simpan daun sebelum pematangan", "Leaf storage days before maturing", "hari", "KUANTITAS", "-", "PR-E2.1")
X.a("HARI_MATANG", "Hari pematangan daun", "Leaf maturing days", "hari", "KUANTITAS", "-", "PR-E2.1")
X.f("DIO_DAUN", "Hari persediaan daun", "Leaf stock days", "hari", "KUANTITAS", "L3.PRD66.HARI_SIMPAN_DAUN + L3.PRD66.HARI_MATANG", "-", "PR-E1.4; PR-E2.1",
    masuk=E + ".DIO_BAHAN[m=tembakau daun]", ue="wc", cat="Daun ditimbun berbulan-bulan: hari simpan ditambah hari pematangan")
X.a("HARI_CENGKEH", "Hari persediaan cengkeh", "Clove stock days", "hari", "KUANTITAS", "-", "PR-E1.4", masuk=E + ".DIO_BAHAN[m=cengkeh]")
X.a("HARI_SAUS", "Hari persediaan saus dan perisa", "Casing stock days", "hari", "KUANTITAS", "-", "PR-E1.4", masuk=E + ".DIO_BAHAN[m=saus dan perisa]")
X.a("HARI_KERTAS", "Hari persediaan kertas rokok dan filter", "Paper stock days", "hari", "KUANTITAS", "-", "PR-E1.4", masuk=E + ".DIO_BAHAN[m=kertas rokok dan filter]")
X.a("HARI_KEMASAN", "Hari persediaan kemasan", "Packaging stock days", "hari", "KUANTITAS", "-", "PR-E1.4", masuk=E + ".DIO_BAHAN[m=kemasan pak dan karton]")
X.a("HARI_BDP", "Hari barang dalam proses", "Work in process days", "hari", "KUANTITAS", "p", "PR-E3.5", masuk=E + ".HARI_WIP")
X.a("HARI_JADI", "Hari persediaan barang jadi", "Finished goods days", "hari", "KUANTITAS", "p", "PR-E5.5", masuk=E + ".DIO_JADI", ue="wc")
X.a("AFKIR_PCT", "Barang jadi afkir atau kedaluwarsa per bulan", "Finished goods written off per month", "%", "TARIF", "p", "PR-E8.3", masuk=E + ".PENGHAPUSAN_PCT", sifat="VAR")

# --- kapasitas, upah, energi, overhead
X.a("JAM_SHIFT_ST", "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", "PR-E4.1", masuk=E + ".JAM_SHIFT")
X.a("SHIFT_ST", "Shift per hari", "Shifts per day", "unit", "KUANTITAS", "s", "PR-E4.1", masuk=E + ".SHIFT")
X.a("LINI_ST", "Lini atau mesin per stasiun", "Lines or machines per station", "unit", "KUANTITAS", "s", "PR-E4.1", masuk=E + ".LINI")
X.a("HENTI_ST", "Waktu henti stasiun", "Station downtime", "%", "TARIF", "s", "PR-E4.2", masuk=E + ".HENTI_PCT")
X.a("KAP_JAM_RACIK", "Kapasitas stasiun racik per jam", "Blending station capacity per hour", "unit", "KUANTITAS", "-", "PR-E3.1", masuk=E + ".KAP_JAM[s=racik dan saus]")
X.a("KAP_JAM_KEMAS", "Kapasitas stasiun kemas per jam", "Packing station capacity per hour", "unit", "KUANTITAS", "-", "PR-E5.1", masuk=E + ".KAP_JAM[s=kemas dan pita]")
X.a("BATANG_PER_JAM", "Batang baik per jam per mesin linting", "Good sticks per hour per rolling machine", "unit", "KUANTITAS", "-", "PR-E4.2", ue="mch", cat="Batang baik dibagi jam jalan")
X.a("ISI_PAK_STD", "Isi pak standar untuk konversi kapasitas", "Standard pack size for capacity conversion", "unit", "KUANTITAS", "-", "PR-E4.1")
X.f("KAP_JAM_LINTING", "Kapasitas stasiun linting per jam dalam pak", "Rolling station capacity per hour in packs", "unit", "KUANTITAS",
    "L3.PRD66.BATANG_PER_JAM / L3.PRD66.ISI_PAK_STD", "-", "PR-E4.1; PR-E4.2", masuk=E + ".KAP_JAM[s=linting]", ue="mch")
X.a("JAM_MESIN_PAK", "Jam mesin per pak per stasiun", "Machine hours per pack by station", "jam", "TARIF", "p,s", "PR-E4.1", masuk=E + ".JAM_MESIN_UNIT", sifat="VAR")
X.a("JAM_ORANG_PAK", "Jam kru per pak per stasiun", "Crew hours per pack by station", "jam", "TARIF", "p,s", "PR-E4.4", masuk=E + ".JAM_ORANG_UNIT", sifat="VAR")
X.a("ORANG_STASIUN", "Orang per lini per shift", "People per line per shift", "orang", "KUANTITAS", "s", "PR-E4.1", masuk=E + ".ORANG_PER_LINI")
X.a("BASIS_UPAH_ST", "Basis upah per stasiun", "Pay basis by station", "teks", "TEKS", "s", "PR-E4.3", masuk=E + ".BASIS_UPAH", cat="JAM, BORONG, atau BULANAN; stasiun linting BORONG, stasiun lain BULANAN lewat gaji lapis umum")
X.a("TARIF_SATUAN_BORONG", "Tarif borongan per satuan tarif", "Piece rate per rate unit", "Rp/unit", "TARIF", "p", "PR-E4.3", sifat="VAR", cat="Kosong untuk produk mesin; satuan tarif lazim per sekian batang")
X.a("BATANG_PER_SATUAN", "Batang per satuan tarif borongan", "Sticks per piece rate unit", "unit", "KUANTITAS", "p", "PR-E4.3")
X.f("TARIF_PAK_BORONG", "Tarif borongan per pak", "Piece rate per pack", "Rp/unit", "TARIF",
    "JIKA(KOSONG(L3.PRD66.BATANG_PER_SATUAN[p]), L1.0.NOL, L3.PRD66.TARIF_SATUAN_BORONG[p] * L3.PRD66.ISI_PAK[p] / L3.PRD66.BATANG_PER_SATUAN[p])", "p", "PR-E4.3; PR-E4.4")
X.f("TARIF_BORONG_LINTING", "Tarif borongan stasiun linting terbobot produk", "Product-weighted piece rate of the rolling station", "Rp/unit", "TARIF",
    "JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s=linting] * L3.PRD66.TARIF_PAK_BORONG[p]) / JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s=linting])", "-", "PR-E4.3; PR-E4.4",
    masuk=E + ".TARIF_BORONG[s=linting]",
    cat="Engine memakai tarif tunggal per stasiun; tarif per produk dibobot output stasiun supaya borongan total sama dengan jumlah setoran kali tarif produk")
X.f("UPAH_SATUAN_MODEL", "Upah borongan model per satuan tarif", "Modelled piece wage per rate unit", "Rp/unit", "TARIF",
    "JIKA(KOSONG(L3.PRD66.BATANG_PER_SATUAN[p]), L1.0.NOL, L3.PRD66.TARIF_PAK_BORONG[p] * L3.PRD66.BATANG_PER_SATUAN[p] / L3.PRD66.ISI_PAK[p])", "p", "PR-E4.3; PR-E4.4", ue="lab",
    cat="Upah per satuan tarif sebelum indeks upah dan skenario")
X.a("ENERGI_PAK", "Listrik per pak per stasiun", "Power per pack by station", "unit", "TARIF", "p,s", "PR-E4.4", masuk=E + ".ENERGI_UNIT[p,s,j=listrik pabrik]", sifat="VAR")
X.a("HARGA_LISTRIK", "Harga listrik pabrik", "Plant power price", "Rp/unit", "TARIF", "-", "PR-E4.4", masuk=E + ".HARGA_ENERGI[j=listrik pabrik]", sifat="VAR")
X.a("LISTRIK_PABRIK", "Listrik dan utilitas pabrik tetap", "Fixed plant power and utilities", "Rp", "MEMO", "-", "PR-E4.4", masuk=E + ".POOL_LISTRIK_DASAR", sifat="SEMI")
X.a("PEML_MESIN", "Pemeliharaan mesin linting dan kemas", "Rolling and packing machine upkeep", "Rp", "MEMO", "-", "PR-E4.4", masuk=E + ".POOL_PEML_MESIN_DASAR", sifat="SEMI")
X.a("MUTU_PABRIK", "Mutu, fumigasi, dan laboratorium pabrik", "Plant quality, fumigation, and laboratory", "Rp", "MEMO", "-", "PR-E2.3; PR-E3.3; PR-E4.4", masuk=E + ".POOL_MUTU_DASAR", sifat="TETAP")
X.a("KAP_NORMAL_PABRIK", "Utilisasi normal pabrik", "Normal plant utilisation", "%", "TARIF", "-", "PR-E4.2", masuk=E + ".KAP_NORMAL")
X.a("PORSI_BERSAMA_PABRIK", "Porsi biaya bersama pabrik", "Plant share of shared cost", "%", "TARIF", "-", "PR-E4.4", masuk=E + ".PORSI_BERSAMA",
    cat="Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang ditanggung engine; paket berengine tunggal memakai seluruhnya")

# --- penjualan
X.a("VOL_PAK", "Penjualan pak per saluran", "Pack sales by channel", "unit", "KUANTITAS", "p,c", "PR-E7.1; PR-E7.2", masuk=E + ".VOL_JUAL", cat="Kuota wilayah dikali porsi saluran")
X.a("HARGA_PAK", "Harga transaksi per pak", "Transaction price per pack", "Rp/unit", "TARIF", "p,c", "PR-E7.4", masuk=E + ".HARGA", sifat="VAR",
    cat="Harga ke distributor; tidak lebih rendah dari harga jual eceran dikurangi margin; batas banderol bukan diskon")
X.a("DISKON_KANAL", "Diskon tunai, bonus volume, dan promosi per saluran", "Cash discount, volume bonus, and promotion by channel", "%", "TARIF", "c", "PR-E7.3", masuk=E + ".DISKON_PCT", ue="promo", sifat="VAR")
X.a("RETUR_PAK", "Retur kemasan rusak", "Damaged pack returns", "%", "TARIF", "p,c", "PR-E7.3", masuk=E + ".RETUR_PCT", sifat="VAR")

# --- pungutan: cukai, pajak rokok, pita, penundaan, PPN hasil tembakau
X.a("TARIF_BATANG", "Tarif cukai per batang menurut golongan", "Excise rate per stick by group", "Rp/unit", "TARIF", "p", "PR-E5.4; PR-E6.1", sifat="VAR",
    cat="Tarif bergantung golongan dan banderol; nilai perlu dikonfirmasi ke aturan berlaku")
X.f("CUKAI_PAK", "Tarif cukai per pak", "Excise rate per pack", "Rp/unit", "TARIF", "L3.PRD66.TARIF_BATANG[p] * L3.PRD66.ISI_PAK[p]", "p", "PR-E5.2; PR-E6.1; PR-E6.4",
    masuk=E + ".PUNGUT_TARIF", ue="tax", cat="Cukai melekat per pak termasuk pajak rokok = nilai pita per pak dari blok pungutan")
X.a("PAJAK_ROKOK_PCT", "Pajak rokok sebagai persen cukai", "Cigarette tax as share of excise", "%", "TARIF", "p", "PR-E6.4", masuk=E + ".PUNGUT_PAJAK_PCT")
X.a("PORSI_LUNAS_KELUAR", "Porsi pungutan dilunasi saat barang keluar pabrik", "Share of levy settled on exit from the plant", "%", "TARIF", "p", "PR-E6.7", masuk=E + ".PUNGUT_PORSI_KELUAR",
    cat="Varian pelunasan keluar pabrik tanpa persediaan pita; kosong berarti seluruhnya lewat tebus pita. Mode per golongan perlu dikonfirmasi ke aturan berlaku")
X.a("PITA_RUSAK", "Pita rusak terhadap pak baik", "Spoiled stamps against good packs", "%", "TARIF", "p", "PR-E5.2", masuk=E + ".PUNGUT_RUSAK_PCT", sifat="VAR")
X.a("HARI_PITA", "Hari persediaan pita cukai", "Stamp stock days", "hari", "KUANTITAS", "p", "PR-E6.2", masuk=E + ".PUNGUT_DIO_PITA", ue="wc")
X.a("TUNDA_PCT", "Porsi pungutan ditunda dengan jaminan bank", "Share of levy deferred under bank guarantee", "%", "TARIF", "p", "PR-E6.1", masuk=E + ".PUNGUT_TUNDA_PCT")
X.a("HARI_TUNDA", "Hari penundaan pelunasan pungutan", "Levy deferral days", "hari", "KUANTITAS", "p", "PR-E6.5", masuk=E + ".PUNGUT_HARI_TUNDA")
X.a("JAMINAN_PCT", "Biaya jaminan bank per tahun atas nilai ditunda", "Annual bank guarantee fee on deferred value", "%", "TARIF", "-", "PR-E6.5", masuk=E + ".PUNGUT_JAMINAN_PCT", ue="guar")
X.a("REFUND_PCT", "Porsi cukai barang musnah yang dikembalikan", "Share of excise refunded on destroyed goods", "%", "TARIF", "p", "PR-E8.3; PR-E8.4", masuk=E + ".PUNGUT_REFUND_PCT")
X.a("HJE_BATANG", "Harga jual eceran per batang", "Retail selling price per stick", "Rp/unit", "TARIF", "p", "PR-E5.4", cat="Banderol; dasar PPN hasil tembakau")
X.f("HJE_PAK", "Harga jual eceran per pak", "Retail selling price per pack", "Rp/unit", "TARIF", "L3.PRD66.HJE_BATANG[p] * L3.PRD66.ISI_PAK[p]", "p", "PR-E5.4; PR-E6.3", masuk=E + ".PPN_HT_HJE")
X.a("TARIF_PPN_HT", "Tarif efektif PPN hasil tembakau atas harga jual eceran", "Effective tobacco VAT rate on retail price", "%", "TARIF", "p", "PR-E6.3", masuk=E + ".PPN_HT_TARIF",
    cat="Tarif efektif dan dasar perlu dikonfirmasi ke aturan berlaku; timing dibayar di muka saat tebus pita belum dimodelkan di lapis umum")

# --- peta unit economics
X.f("HARGA_NETO_PAK", "Harga neto per pak", "Net price per pack", "Rp/unit", "TARIF", "L2.E2.HARGA_NETO[p]", "p", "PR-E7.3; PR-E7.4", ue="asp")
X.f("BIAYA_PAK", "Biaya per pak termasuk cukai dan pajak melekat", "Cost per pack including attached levy", "Rp/unit", "TARIF",
    "L2.E2.HPP_UNIT[p] + L2.E2.RATA_JADI_PUNGUT[p]", "p", "PR-E5.5", ue="cu", cat="Biaya konversi dan bahan dari engine ditambah cukai dan pajak rokok melekat per pak")
X.f("MARGIN_PAK", "Laba kotor per pak", "Gross profit per pack", "Rp/unit", "TARIF", "L3.PRD66.HARGA_NETO_PAK[p] - L3.PRD66.BIAYA_PAK[p]", "p", "PR-E7.4; PR-E6.6", ue="gm")
X.f("RACIKAN_PAK", "Biaya racikan per pak", "Blend cost per pack", "Rp/unit", "TARIF",
    "(L2.E2.BIAYA_BAHAN[p,m=tembakau daun] + L2.E2.BIAYA_BAHAN[p,m=cengkeh] + L2.E2.BIAYA_BAHAN[p,m=saus dan perisa]) / L2.E2.VOL_PROD[p]", "p", "PR-E3.4; PR-E3.5", ue="tob")
X.f("KEMAS_PAK_BIAYA", "Biaya kemasan per pak", "Packaging cost per pack", "Rp/unit", "TARIF", "L2.E2.BIAYA_BAHAN[p,m=kemasan pak dan karton] / L2.E2.VOL_PROD[p]", "p", "PR-E5.2", ue="pk")
X.f("KONVERSI_PAK", "Konversi pabrik per pak", "Plant conversion per pack", "Rp/unit", "TARIF", "(L2.E2.OVH_PRODUK[p] + L2.E2.UPAH_PRODUK[p]) / L2.E2.VOL_PROD[p]", "p", "PR-E4.4", ue="conv",
    cat="Overhead pabrik dan penyusutan mesin ditambah upah langsung per pak")
X.f("PPN_HT_PAK", "PPN hasil tembakau per pak", "Tobacco VAT per pack", "Rp/unit", "TARIF", "L3.PRD66.HJE_PAK[p] * L3.PRD66.TARIF_PPN_HT[p]", "p", "PR-E6.3", ue="ppn", cat="Memo; pungutan, bukan beban pokok")
X.f("JAMINAN_MEMO", "Beban jaminan atas penundaan cukai", "Guarantee fee on deferred excise", "Rp", "MEMO", "L2.E2.BEBAN_JAMINAN_CUKAI", "-", "PR-E6.5", ue="guar",
    fsli="Beban jaminan dan bunga", cat="Beban keuangan di luar beban pokok")

# --- baris peta FSLI
FS = {  # nomor: (rumus, langkah, fsli)
 1: ("JUMLAH_p(JUMLAH_c(L2.E2.PDPT_NETO[p,c]))", "PR-E7.4", "Pendapatan penjualan"),
 2: ("JUMLAH_p(L2.E2.HPP[p])", "PR-E7.4", "Beban pokok penjualan – bahan dan konversi"),
 3: ("JUMLAH_p(L2.E2.BEBAN_CUKAI_JUAL[p] + L2.E2.BEBAN_CUKAI_KELUAR[p] + L2.E2.BEBAN_CUKAI_HAPUS[p])", "PR-E6.6; PR-E6.7", "Beban cukai dan pajak rokok dalam beban pokok"),
 4: ("L2.E2.BEBAN_JAMINAN_CUKAI", "PR-E6.5", "Beban jaminan dan bunga"),
 5: ("L2.E2.SALDO_BAHAN[m=tembakau daun] * (L1.0.SATU - L3.PRD66.PORSI_MATANG_DAUN) + L2.E2.SALDO_BAHAN[m=cengkeh]", "PR-E1.4; PR-E8.5", "Persediaan tembakau dan cengkeh"),
 6: ("L1.14.UM_PEMASOK", "PR-E1.5", "Uang muka pembelian bahan"),
 7: ("L2.E2.SALDO_BAHAN[m=tembakau daun] * L3.PRD66.PORSI_MATANG_DAUN", "PR-E2.5", "Persediaan bahan siap racik"),
 8: ("JUMLAH_p(L2.E2.SALDO_WIP[p])", "PR-E3.5; PR-E4.4; PR-E8.5", "Persediaan barang dalam proses"),
 9: ("JUMLAH_p(L2.E2.SALDO_JADI[p] + L2.E2.CUKAI_JADI_SALDO[p])", "PR-E5.5; PR-E6.3; PR-E8.5", "Persediaan barang jadi"),
 10: ("JUMLAH_p(L2.E2.PITA_SALDO[p])", "PR-E5.2; PR-E6.2; PR-E8.5", "Persediaan pita cukai"),
 11: ("JUMLAH_p(L2.E2.UTANG_CUKAI[p])", "PR-E6.1; PR-E6.5; PR-E6.7", "Utang cukai"),
 12: ("JUMLAH_p(L2.E2.UTANG_PAJAK_ROKOK[p])", "PR-E6.4", "Utang pajak rokok"),
 13: ("JUMLAH_p(JUMLAH_c(L2.E2.DISKON[p,c]))", "PR-E7.3", "Liabilitas diskon dan promosi"),
 14: ("JUMLAH_c(L1.14.PIUTANG[c])", "PR-E7.5", "Piutang usaha"),
 15: ("JUMLAH_p(L2.E2.CAD_NRV[p])", "PR-E2.4", "Cadangan penurunan nilai persediaan"),
 16: ("JUMLAH_p(L2.E2.AFKIR[p]) + L2.E2.IDLE + L2.E2.VARIANS", "PR-E3.4; PR-E8.2; PR-E8.4", "Beban kerugian produksi abnormal"),
 17: ("JUMLAH_p(L2.E2.PITA_TEBUS_UNIT[p] * L3.PRD66.HJE_PAK[p] * L3.PRD66.TARIF_PPN_HT[p])", "PR-E6.3", "PPN hasil tembakau dibayar di muka"),
 18: ("L1.14.UTANG_BAHAN", "PR-E1.3", "Utang usaha – pemasok bahan"),
}
X.f("PORSI_MATANG_DAUN", "Porsi saldo daun yang sudah matang", "Matured share of leaf stock", "%", "TARIF", "JIKA(KOSONG(L3.PRD66.HARI_MATANG), L1.0.NOL, L3.PRD66.HARI_MATANG / L3.PRD66.DIO_DAUN)", "-", "PR-E2.5", cat="Hari pematangan dibagi hari persediaan daun; dasar pemisahan persediaan bahan siap racik")
X.a("NRV_PAK", "Nilai bersih terealisasi per pak", "Net realisable value per pack", "Rp/unit", "TARIF", "p", "PR-E2.4", masuk=E + ".CAD_NRV_UNIT", cat="Dasar cadangan penurunan nilai persediaan; engine membukukan cadangan dan bebannya")
for n, (rm, lk, fs) in FS.items():
    fr = f"F{n}"
    extra = {}
    if n == 6: extra["cat"] = "Saldo uang muka pemasok dari lapis umum; engine tidak membuat saldo sendiri"
    if n == 13: extra["cat"] = "Arus diskon bulan ini; saldo liabilitas belum ada baris engine. Diskon sudah mengurangi pendapatan neto"
    if n == 15: extra["cat"] = "Saldo cadangan dari engine; dibandingkan dengan buku besar"
    if n == 17: extra["cat"] = "PPN hasil tembakau pada pita ditebus bulan ini; tanpa saldo dibayar di muka karena lapis umum melunasi PPN bulan berikutnya"
    if n == 18: extra["cat"] = "Utang pemasok bahan dari lapis umum menurut hari bayar"
    X.f(f"FSLI_{n}", fs + " (peta)", fs + " (map)", "Rp", "SUBTOTAL" if n <= 12 or n in (14, 15, 16, 18) else "MEMO", rm, "-", lk, fr=fr, fsli=fs, **extra)

# --- aktual dan cek
X.k("PAK_BAIK_AKT", "Pak baik berpita menurut hitung lini kemas", "Good banded packs per packing line count", "unit", "KUANTITAS", "p", "PR-E5.2", "Catatan hasil lini kemas")
X.k("PITA_RUSAK_AKT", "Pita rusak menurut catatan pita", "Spoiled stamps per stamp register", "unit", "KUANTITAS", "p", "PR-E5.3", "Catatan pemakaian pita dan laporan ke otoritas")
X.c("CEK_PITA_PAKAI", "Cek pita terpakai sama dengan pak baik berpita ditambah pita rusak", "Stamps used vs good banded packs plus spoiled", "L2.E2.PITA_PAKAI_UNIT[p] - (L3.PRD66.PAK_BAIK_AKT[p] + L3.PRD66.PITA_RUSAK_AKT[p])", "p", "PR-E5.2; PR-E5.3", "T1",
    "Hanya bulan AKTUAL; selisih = pita rusak atau hilang atau pak tanpa pita")
X.k("CUKAI_BAYAR_AKT", "Cukai dibayar menurut bukti bayar", "Excise paid per payment evidence", "Rp", "ARUS", "p", "PR-E6.1; PR-E6.5", "Bukti bayar cukai", akun="K18_UTANG_CUKAI")
X.k("CUKAI_DOKUMEN_AKT", "Cukai timbul menurut dokumen pemesanan pita dan pengeluaran", "Excise arising per stamp order and release documents", "Rp", "ARUS", "p", "PR-E6.1", "Dokumen pemesanan pita cukai dan dokumen pengeluaran barang", akun="K18_UTANG_CUKAI")
X.c("CEK_CUKAI_TIMBUL", "Cek cukai timbul model sama dengan dokumen pemesanan pita", "Modelled excise arising vs stamp order documents", "L2.E2.PUNGUT_ALIRAN_CUKAI[p] - L3.PRD66.CUKAI_DOKUMEN_AKT[p]", "p", "PR-E6.1", cat="Akrual: cukai timbul bulan ini sebelum pajak rokok")
X.c("CEK_CUKAI_BAYAR", "Cek cukai dibayar sama dengan cukai timbul dikurangi perubahan utang cukai", "Excise paid vs arising less change in excise payable", "L3.PRD66.CUKAI_BAYAR_AKT[p] - (L2.E2.PUNGUT_ALIRAN_CUKAI[p] - (L2.E2.UTANG_CUKAI[p] - AWAL(L2.E2.UTANG_CUKAI[p])))", "p", "PR-E6.1; PR-E6.5", "T2",
    "Kas: bukti bayar lawan akrual dikoreksi penundaan; selisih = golongan atau tarif salah atau pengeluaran tak tercatat")
X.k("UTANG_CUKAI_GL", "Saldo utang cukai menurut buku besar", "Excise payable per ledger", "Rp", "SALDO", "-", "PR-E6.5", "Buku besar utang cukai", akun="K18_UTANG_CUKAI")
X.c("CEK_UTANG_CUKAI", "Cek saldo utang cukai model sama dengan buku besar", "Modelled excise payable vs ledger", "JUMLAH_p(L2.E2.UTANG_CUKAI[p]) - L3.PRD66.UTANG_CUKAI_GL", "-", "PR-E6.1; PR-E6.5",
    cat="Hanya bulan AKTUAL")
X.k("STOK_DAUN_FISIK", "Stok daun hasil opname", "Leaf stock from physical count", "unit", "KUANTITAS", "-", "PR-E8.1", "Berita acara opname gudang daun")
X.c("CEK_BERAT_DAUN", "Cek berat daun buku sama dengan opname fisik", "Leaf weight book vs physical count", "L2.E2.STOK_UNIT[m=tembakau daun] - L3.PRD66.STOK_DAUN_FISIK", "-", "PR-E2.2; PR-E8.1", "T3",
    "Selisih = susut tak wajar atau lot hilang")
X.k("UPAH_BORONG_GL", "Upah borongan dibayar menurut buku besar", "Piece wages paid per ledger", "Rp", "ARUS", "-", "PR-E4.3", "Akun upah langsung dan bukti pembayaran upah", akun="UPAH_HARIAN")
X.c("CEK_UPAH_BORONG", "Cek upah borongan model sama dengan upah dibayar", "Modelled piece wages vs wages paid",
    "JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s=linting]) * L2.E2.TARIF_BORONG[s=linting] * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH) - L3.PRD66.UPAH_BORONG_GL", "-", "PR-E4.3; PR-E4.4", "T4",
    "Selisih = setoran tak terbayar atau upah ganda")
X.k("PITA_DOKUMEN_AKT", "Nilai pita menurut dokumen pemesanan cukai dan bukti bayar", "Stamp value per excise order document and payment", "Rp", "ARUS", "p", "PR-E6.1", "Dokumen pemesanan cukai dan mutasi rekening koran",
    akun="K18_PERS_PITA")
X.c("CEK_PITA_TEBUS", "Cek nilai pita ditebus model sama dengan dokumen pemesanan", "Modelled stamp redemption vs order documents", "L2.E2.PITA_TEBUS_RP[p] - L3.PRD66.PITA_DOKUMEN_AKT[p]", "p", "PR-E6.1", "T5",
    "Selisih = pita belum tercatat atau bayar ganda")
X.k("PPN_HT_SETOR_AKT", "PPN hasil tembakau disetor menurut bukti setor", "Tobacco VAT remitted per payment slip", "Rp", "ARUS", "-", "PR-E6.3", "Bukti setor pajak", akun="UTANG_PPN")
X.c("CEK_PPN_HT", "Cek PPN hasil tembakau model sama dengan bukti setor", "Modelled tobacco VAT vs payment slips", "L3.PRD66.FSLI_17 - L3.PRD66.PPN_HT_SETOR_AKT", "-", "PR-E6.3", "T6",
    "Selisih = dasar eceran atau tarif salah")
X.k("PENYISIHAN_GL", "Penyisihan penurunan nilai persediaan menurut buku besar", "Inventory write-down allowance per ledger", "Rp", "SALDO", "-", "PR-E2.4", "Buku besar penyisihan persediaan", akun="PENYISIHAN_PERS",
    cat="Besaran positif")
X.c("CEK_CADANGAN", "Cek cadangan menurut nilai bersih terealisasi sama dengan buku besar", "NRV allowance vs ledger", "L3.PRD66.FSLI_15 - L3.PRD66.PENYISIHAN_GL", "-", "PR-E2.4", cat="Hanya bulan AKTUAL")

# =====================================================================================
# PRD-65 minuman beralkohol: engine konversi yield (E3) saja
# =====================================================================================
Y = L3("PRD-65"); Q = Y.P; F = "L2.E3"
Y.d("PRODUK", "Produk minuman (unit botol atau kemasan)", "Beverage products (bottle or pack unit)", "p", F + ".PRODUK", "PR-E1.2",
    "bir dan malt; anggur; spirit dan minuman campuran; milik engine konversi yield: pendapatan, yield, pematangan, dan blok pungutan per botol")
Y.d("STASIUN", "Stasiun proses", "Process stations", "s", F + ".STASIUN", "PR-E3.1",
    "fermentasi dan distilasi; pematangan; pembotolan dan pita; milik engine konversi yield")
Y.d("KANAL", "Saluran distribusi", "Distribution channels", "c", F + ".KANAL", "PR-E7.1", "distributor berizin; pengecer berizin; milik engine konversi yield")
Y.d("BAHAN", "Bahan baku dan kemasan sekali pakai", "Raw materials and single-use packaging", "m", F + ".BAHAN", "PR-E2.1",
    "molase dan gula; malt dan biji-bijian; buah dan anggur; ragi dan bahan pembantu; tutup dan label; milik engine konversi yield. Botol, krat, dan keg beredar bukan bahan: lewat blok kemasan beredar")
Y.d("IKUTAN", "Produk ikutan", "By-products", "b", F + ".IKUTAN", "PR-E3.4", "ampas dan ragi bekas; karbon dioksida; milik engine konversi yield")
Y.d("ENERGI", "Jenis energi proses", "Process energy types", "j", F + ".JENIS_ENERGI", "PR-E3.2", "uap proses; listrik proses; milik engine konversi yield")
Y.d("KEMASAN", "Kemasan beredar", "Returnable packaging", "q", F + ".KEMASAN", "PR-E7.6", "botol beredar; krat; keg; milik engine konversi yield: aset dengan penyusutan per putaran dan jaminan dari distributor")

# --- yield dan resep
Y.a("ISI_LITER", "Isi cairan per botol dalam liter", "Liquid volume per bottle in litres", "unit", "KUANTITAS", "p", "PR-E5.1", cat="Dasar konversi botol ke liter dan cukai per liter")
Y.a("YIELD_ALKOHOL", "Yield cairan jadi per kg bahan", "Finished liquid yield per kg of material", "unit", "TARIF", "p", "PR-E3.3", ue="y", sifat="VAR", cat="Liter alkohol murni atau liter cairan per kg bahan, aktual dari pengukuran")
Y.a("KOMPOSISI_MOLASE", "Porsi molase dan gula dalam bahan", "Molasses and sugar share of material", "%", "TARIF", "p", "PR-E3.1")
Y.a("KOMPOSISI_MALT", "Porsi malt dan biji-bijian dalam bahan", "Malt and grain share of material", "%", "TARIF", "p", "PR-E3.1")
Y.f("KOMPOSISI_BUAH", "Porsi buah dan anggur dalam bahan", "Fruit and grape share of material", "%", "TARIF", "L1.0.SATU - L3.PRD65.KOMPOSISI_MOLASE[p] - L3.PRD65.KOMPOSISI_MALT[p]", "p", "PR-E3.1")
for nm, lab_, len_, mem in (("MOLASE", "molase dan gula", "molasses and sugar", "molase dan gula"), ("MALT", "malt dan biji-bijian", "malt and grain", "malt dan biji-bijian"), ("BUAH", "buah dan anggur", "fruit and grape", "buah dan anggur")):
    Y.f(f"RESEP_{nm}", f"Kebutuhan {lab_} per botol", f"{len_.capitalize()} needed per bottle", "unit", "TARIF",
        f"L3.PRD65.ISI_LITER[p] * L3.PRD65.KOMPOSISI_{nm}[p] / L3.PRD65.YIELD_ALKOHOL[p]", "p", "PR-E1.3", masuk=F + f".RESEP_MASUK[p,m={mem}]",
        cat="Bahan per botol = isi liter dikali porsi bahan dibagi yield; ledakan resep memakai yield standar")
Y.a("RAGI_BOTOL", "Ragi dan bahan pembantu per botol", "Yeast and aids per bottle", "unit", "KUANTITAS", "p", "PR-E3.1", masuk=F + ".RESEP_MASUK[p,m=ragi dan bahan pembantu]")
Y.a("TUTUP_LABEL", "Tutup dan label per botol", "Closure and label per bottle", "unit", "KUANTITAS", "p", "PR-E5.2", masuk=F + ".RESEP_KELUAR[p,m=tutup dan label]", ue="pk")
Y.a("REND_FERMENTASI", "Yield stasiun fermentasi dan distilasi", "Fermentation and distillation station yield", "%", "TARIF", "p", "PR-E3.3", masuk=F + ".REND_PCT[p,s=fermentasi dan distilasi]", ue="y", sifat="VAR")
Y.a("SUSUT_PENGUAPAN", "Susut penguapan per bulan pematangan", "Evaporation loss per ageing month", "%", "TARIF", "p", "PR-E4.2", ue="ev", sifat="VAR", cat="Liter awal dikurangi liter akhir dibagi liter awal")
Y.f("REND_PEMATANGAN", "Yield stasiun pematangan", "Ageing station yield", "%", "TARIF", "L1.0.SATU - L3.PRD65.SUSUT_PENGUAPAN[p]", "p", "PR-E4.2", masuk=F + ".REND_PCT[p,s=pematangan]", ue="ev")
Y.a("YIELD_BOTOL", "Yield pembotolan", "Bottling yield", "%", "TARIF", "p", "PR-E5.2", masuk=F + ".REND_PCT[p,s=pembotolan dan pita]", ue="bq", sifat="VAR", cat="Liter terpakai dibagi botol baik kali isi")
Y.a("KOEF_AMPAS", "Ampas dan ragi bekas terhadap input fermentasi", "Spent grain and yeast share of fermentation input", "%", "TARIF", "p", "PR-E3.4", masuk=F + ".KOEF_IKUTAN[p,b=ampas dan ragi bekas,s=fermentasi dan distilasi]")
Y.a("KOEF_CO2", "Karbon dioksida terhadap input fermentasi", "Carbon dioxide share of fermentation input", "%", "TARIF", "p", "PR-E3.4", masuk=F + ".KOEF_IKUTAN[p,b=karbon dioksida,s=fermentasi dan distilasi]")
Y.a("HARGA_AMPAS", "Harga ampas dan ragi bekas", "Spent grain price", "Rp/unit", "TARIF", "-", "PR-E3.4", masuk=F + ".HARGA_IKUTAN[b=ampas dan ragi bekas]")
Y.a("HARGA_CO2", "Harga karbon dioksida", "Carbon dioxide price", "Rp/unit", "TARIF", "-", "PR-E3.4", masuk=F + ".HARGA_IKUTAN[b=karbon dioksida]")
Y.a("SELISIH_BAHAN", "Selisih pakai bahan terhadap standar", "Material usage variance", "%", "TARIF", "m", "PR-E2.3", masuk=F + ".SELISIH_PAKAI", sifat="VAR")
Y.a("HARGA_IMPOR", "Harga bahan impor dalam valuta", "Imported material price in foreign currency", "USD/unit", "TARIF", "m", "PR-E2.1; PR-E2.6", masuk=F + ".HARGA_USD", ue="rm", sifat="VAR", cat="Harga dalam valuta asing per satuan; dikali kurs lapis umum oleh engine")
Y.a("HARGA_BAHAN_LOKAL", "Harga bahan lokal per kg", "Local material price per kg", "Rp/unit", "TARIF", "m", "PR-E2.1; PR-E2.2", masuk=F + ".HARGA_LOKAL", ue="rm", sifat="VAR")
Y.a("BEA_ANGKUT", "Bea masuk dan angkut sebagai persen harga", "Duty and freight as share of price", "%", "TARIF", "m", "PR-E2.2", masuk=F + ".REFAKSI_PCT", cat="Dipakai sebagai pengali harga landed; kosong untuk bahan lokal")
Y.a("HARI_STOK_BAHAN", "Hari persediaan bahan", "Material stock days", "hari", "KUANTITAS", "m", "PR-E2.4", masuk=F + ".DIO_BAHAN")
Y.a("HARI_PROSES", "Hari proses fermentasi dan distilasi", "Fermentation and distillation days", "hari", "KUANTITAS", "p", "PR-E3.5")
Y.a("HARI_MATANG", "Hari pematangan target", "Target ageing days", "hari", "KUANTITAS", "p", "PR-E4.1", ue="aging", cat="Umur target dalam hari; pematangan lama membuat modal kerja berumur panjang")
Y.a("HARI_SIAP_BOTOL", "Hari cairan siap botol", "Ready-to-bottle liquid days", "hari", "KUANTITAS", "p", "PR-E4.5")
Y.f("HARI_BDP_TOTAL", "Hari barang dalam proses termasuk pematangan", "Work in process days including ageing", "hari", "KUANTITAS",
    "L3.PRD65.HARI_PROSES[p] + L3.PRD65.HARI_MATANG[p] + L3.PRD65.HARI_SIAP_BOTOL[p]", "p", "PR-E3.5; PR-E4.1; PR-E4.5", masuk=F + ".HARI_WIP", ue="aging",
    cat="Engine memegang saldo barang dalam proses tunggal; pemisahan proses, pematangan, dan siap botol dibaca lewat porsi hari")
Y.a("HARI_JADI", "Hari persediaan barang jadi", "Finished goods days", "hari", "KUANTITAS", "p", "PR-E5.5", masuk=F + ".DIO_JADI", ue="wc")
Y.a("AFKIR_PCT", "Barang jadi afkir atau kedaluwarsa per bulan", "Finished goods written off per month", "%", "TARIF", "p", "PR-E8.3", masuk=F + ".PENGHAPUSAN_PCT", sifat="VAR")

# --- kapasitas, upah, energi, overhead
Y.a("JAM_SHIFT_ST", "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", "PR-E3.1", masuk=F + ".JAM_SHIFT")
Y.a("SHIFT_ST", "Shift per hari", "Shifts per day", "unit", "KUANTITAS", "s", "PR-E3.1", masuk=F + ".SHIFT")
Y.a("LINI_ST", "Tangki, alat, atau lini per stasiun", "Tanks, equipment, or lines per station", "unit", "KUANTITAS", "s", "PR-E3.1", masuk=F + ".LINI")
Y.a("KAP_JAM_ST", "Kapasitas per jam per stasiun", "Capacity per hour by station", "unit", "KUANTITAS", "s", "PR-E3.1", masuk=F + ".KAP_JAM")
Y.a("HENTI_ST", "Waktu henti stasiun", "Station downtime", "%", "TARIF", "s", "PR-E5.1", masuk=F + ".HENTI_PCT")
Y.a("JAM_MESIN_BOTOL", "Jam mesin per botol per stasiun", "Machine hours per bottle by station", "jam", "TARIF", "p,s", "PR-E3.2", masuk=F + ".JAM_MESIN_UNIT", sifat="VAR")
Y.a("JAM_ORANG_BOTOL", "Jam kru per botol per stasiun", "Crew hours per bottle by station", "jam", "TARIF", "p,s", "PR-E5.2", masuk=F + ".JAM_ORANG_UNIT", ue="con", sifat="VAR")
Y.a("ORANG_STASIUN", "Orang per lini per shift", "People per line per shift", "orang", "KUANTITAS", "s", "PR-E3.1", masuk=F + ".ORANG_PER_LINI")
Y.a("ENERGI_BOTOL_UAP", "Uap per botol per stasiun", "Steam per bottle by station", "unit", "TARIF", "p,s", "PR-E3.2", masuk=F + ".ENERGI_UNIT[p,s,j=uap proses]", ue="con", sifat="VAR")
Y.a("ENERGI_BOTOL_LISTRIK", "Listrik per botol per stasiun", "Power per bottle by station", "unit", "TARIF", "p,s", "PR-E5.2", masuk=F + ".ENERGI_UNIT[p,s,j=listrik proses]", ue="con", sifat="VAR")
Y.a("HARGA_UAP", "Harga uap proses", "Process steam price", "Rp/unit", "TARIF", "-", "PR-E3.2", masuk=F + ".HARGA_ENERGI[j=uap proses]", sifat="VAR")
Y.a("HARGA_LISTRIK", "Harga listrik proses", "Process power price", "Rp/unit", "TARIF", "-", "PR-E5.2", masuk=F + ".HARGA_ENERGI[j=listrik proses]", sifat="VAR")
Y.a("PEML_TANGKI", "Pemeliharaan tangki dan lini pembotolan", "Tank and bottling line upkeep", "Rp", "MEMO", "-", "PR-E4.3", masuk=F + ".POOL_PEML_MESIN_DASAR", sifat="SEMI")
Y.a("MUTU_PABRIK", "Mutu dan laboratorium pabrik", "Plant quality and laboratory", "Rp", "MEMO", "-", "PR-E5.3", masuk=F + ".POOL_MUTU_DASAR", sifat="TETAP")
Y.a("KAP_NORMAL_PABRIK", "Utilisasi normal pabrik", "Normal plant utilisation", "%", "TARIF", "-", "PR-E5.1", masuk=F + ".KAP_NORMAL")
Y.a("PORSI_BERSAMA_PABRIK", "Porsi biaya bersama pabrik", "Plant share of shared cost", "%", "TARIF", "-", "PR-E5.5", masuk=F + ".PORSI_BERSAMA",
    cat="Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang ditanggung engine; paket berengine tunggal memakai seluruhnya")

# --- penjualan
Y.a("VOL_BOTOL", "Penjualan botol per saluran", "Bottle sales by channel", "unit", "KUANTITAS", "p,c", "PR-E1.2; PR-E7.1; PR-E7.2", masuk=F + ".VOL_JUAL", cat="Rencana produksi mengikuti pesanan distributor dan proyeksi. Hanya ke pihak berizin; izin dan kuota pembeli diperiksa sebelum pesanan diterima")
Y.a("HARGA_BOTOL", "Harga distributor per botol", "Distributor price per bottle", "Rp/unit", "TARIF", "p,c", "PR-E7.4", masuk=F + ".HARGA", sifat="VAR")
Y.a("DISKON_KANAL", "Diskon volume dan promosi per saluran", "Volume discount and promotion by channel", "%", "TARIF", "c", "PR-E7.3", masuk=F + ".DISKON_PCT", ue="ret", sifat="VAR")
Y.a("RETUR_BOTOL", "Estimasi retur barang rusak atau mendekati kedaluwarsa", "Estimated returns of damaged or near-expiry goods", "%", "TARIF", "p,c", "PR-E7.3", masuk=F + ".RETUR_PCT", ue="ret", sifat="VAR")

# --- pungutan: cukai per liter lewat pita
Y.a("TARIF_LITER", "Tarif cukai per liter menurut golongan", "Excise rate per litre by group", "Rp/unit", "TARIF", "p", "PR-E1.4; PR-E6.1", sifat="VAR",
    cat="Tarif bergantung golongan kadar alkohol; nilai perlu dikonfirmasi ke aturan berlaku")
Y.f("CUKAI_BOTOL", "Tarif cukai per botol", "Excise rate per bottle", "Rp/unit", "TARIF", "L3.PRD65.TARIF_LITER[p] * L3.PRD65.ISI_LITER[p]", "p", "PR-E1.4; PR-E5.4; PR-E6.1; PR-E6.3",
    masuk=F + ".PUNGUT_TARIF", ue="exc", cat="Cukai melekat per botol = isi liter dikali tarif golongan, dari pita terpakai")
Y.a("PORSI_LUNAS_KELUAR", "Porsi cukai dilunasi saat barang keluar pabrik", "Share of excise settled on exit from the plant", "%", "TARIF", "p", "PR-E6.7", masuk=F + ".PUNGUT_PORSI_KELUAR",
    cat="Varian pelunasan keluar pabrik tanpa persediaan pita; kosong berarti seluruhnya lewat tebus pita. Mode per golongan perlu dikonfirmasi ke aturan berlaku")
Y.a("PITA_RUSAK", "Pita rusak terhadap botol baik", "Spoiled stamps against good bottles", "%", "TARIF", "p", "PR-E5.4", masuk=F + ".PUNGUT_RUSAK_PCT", sifat="VAR")
Y.a("HARI_PITA", "Hari persediaan pita cukai", "Stamp stock days", "hari", "KUANTITAS", "p", "PR-E6.2", masuk=F + ".PUNGUT_DIO_PITA", ue="wc")
Y.a("TUNDA_PCT", "Porsi cukai ditunda", "Share of excise deferred", "%", "TARIF", "p", "PR-E6.1", masuk=F + ".PUNGUT_TUNDA_PCT")
Y.a("HARI_TUNDA", "Hari penundaan pelunasan cukai", "Excise deferral days", "hari", "KUANTITAS", "p", "PR-E6.4", masuk=F + ".PUNGUT_HARI_TUNDA")
Y.a("JAMINAN_PCT", "Biaya jaminan bank per tahun atas nilai ditunda", "Annual bank guarantee fee on deferred value", "%", "TARIF", "-", "PR-E6.4", masuk=F + ".PUNGUT_JAMINAN_PCT")
Y.a("REFUND_PCT", "Porsi cukai barang musnah yang dikembalikan", "Share of excise refunded on destroyed goods", "%", "TARIF", "p", "PR-E8.3; PR-E8.4", masuk=F + ".PUNGUT_REFUND_PCT")

# --- kemasan beredar: botol, krat, keg (blok kemasan di engine)
Y.a("HARGA_KEMASAN_BEREDAR", "Harga perolehan per kemasan beredar", "Acquisition cost per returnable pack", "Rp/unit", "TARIF", "q", "PR-E7.7", masuk=F + ".KEM_HARGA", sifat="VAR")
Y.a("BELI_KEMASAN", "Kemasan beredar baru dibeli", "New returnable packs bought", "unit", "KUANTITAS", "q", "PR-E7.7", masuk=F + ".KEM_BELI")
Y.a("KEMASAN_PER_BOTOL", "Kemasan beredar keluar per botol terjual", "Returnable packs shipped per bottle sold", "unit", "KUANTITAS", "q", "PR-E7.6", cat="Botol beredar sebanyak botol terjual; krat dan keg menurut isi")
Y.f("KEMASAN_KELUAR", "Kemasan beredar keluar bersama penjualan", "Returnable packs shipped with sales", "unit", "KUANTITAS",
    "JUMLAH_p(L2.E3.VOL_JUAL_P[p]) * L3.PRD65.KEMASAN_PER_BOTOL[q]", "q", "PR-E7.6", masuk=F + ".KEM_KELUAR", cat="Kemasan keluar mengikuti volume jual semua produk")
Y.a("KEMBALI_PCT", "Porsi kemasan di pasar yang kembali per bulan", "Share of packs in market returned per month", "%", "TARIF", "q", "PR-E7.7", masuk=F + ".KEM_KEMBALI_PCT")
Y.a("HILANG_PCT", "Porsi kemasan di pasar yang hilang atau pecah per bulan", "Share of packs in market lost or broken per month", "%", "TARIF", "q", "PR-E7.7", masuk=F + ".KEM_HILANG_PCT")
Y.a("PUTARAN", "Jumlah putaran per umur manfaat kemasan", "Trips per pack useful life", "putaran", "KUANTITAS", "q", "PR-E7.7", masuk=F + ".KEM_PUTARAN", ue="rp")
Y.a("JAMINAN_UNIT", "Uang jaminan per kemasan dari distributor", "Deposit per pack from distributor", "Rp/unit", "TARIF", "q", "PR-E7.6", masuk=F + ".KEM_JAMINAN_UNIT", ue="gj")

# --- peta unit economics
Y.f("HARGA_NETO_BOTOL", "Harga neto per botol", "Net price per bottle", "Rp/unit", "TARIF", "L2.E3.HARGA_NETO[p]", "p", "PR-E7.3; PR-E7.4", ue="asp")
Y.f("BIAYA_BOTOL", "Biaya per botol termasuk cukai melekat", "Cost per bottle including attached excise", "Rp/unit", "TARIF",
    "L2.E3.HPP_UNIT[p] + L2.E3.RATA_JADI_PUNGUT[p]", "p", "PR-E1.5; PR-E5.5", ue="cu", cat="Biaya cairan, kemasan, konversi dari engine ditambah cukai melekat per botol")
Y.f("MARGIN_BOTOL", "Laba kotor per botol", "Gross profit per bottle", "Rp/unit", "TARIF", "L3.PRD65.HARGA_NETO_BOTOL[p] - L3.PRD65.BIAYA_BOTOL[p]", "p", "PR-E7.4; PR-E6.6", ue="gm")
Y.f("CAIRAN_BOTOL", "Biaya cairan per botol", "Liquid cost per bottle", "Rp/unit", "TARIF",
    "(L2.E3.BIAYA_BAHAN[p,m=molase dan gula] + L2.E3.BIAYA_BAHAN[p,m=malt dan biji-bijian] + L2.E3.BIAYA_BAHAN[p,m=buah dan anggur] + L2.E3.BIAYA_BAHAN[p,m=ragi dan bahan pembantu]) / L2.E3.VOL_PROD[p]",
    "p", "PR-E3.4; PR-E4.5", ue="liq")
Y.f("KEMASAN_BOTOL", "Biaya kemasan sekali pakai per botol", "Single-use packaging cost per bottle", "Rp/unit", "TARIF", "L2.E3.BIAYA_BAHAN[p,m=tutup dan label] / L2.E3.VOL_PROD[p]", "p", "PR-E5.2; PR-E2.5", ue="pk")
Y.f("KONVERSI_BOTOL", "Konversi per botol", "Conversion per bottle", "Rp/unit", "TARIF", "(L2.E3.OVH_PRODUK[p] + L2.E3.UPAH_PRODUK[p] + L2.E3.ENERGI[p]) / L2.E3.VOL_PROD[p]", "p", "PR-E5.2", ue="con",
    cat="Upah, energi, dan penyusutan per botol")
Y.f("PENY_KEMASAN_BOTOL", "Penyusutan kemasan beredar per botol terjual", "Returnable pack depreciation per bottle sold", "Rp/unit", "TARIF",
    "JUMLAH_q(L2.E3.KEM_PENY[q]) / JUMLAH_p(L2.E3.VOL_JUAL_P[p])", "-", "PR-E7.7", ue="rp", cat="Biaya kemasan dibagi jumlah putaran")
Y.f("JAMINAN_MEMO", "Liabilitas jaminan kemasan", "Packaging deposit liability", "Rp", "MEMO", "JUMLAH_q(L2.E3.SALDO_JAMINAN[q])", "-", "PR-E7.6", ue="gj", fsli="Liabilitas jaminan kemasan",
    cat="Kemasan di pasar dikali jaminan per unit")

FS2 = {
 1: ("JUMLAH_p(JUMLAH_c(L2.E3.PDPT_NETO[p,c]))", "PR-E7.4", "Pendapatan penjualan"),
 2: ("JUMLAH_p(L2.E3.HPP[p])", "PR-E7.4", "Beban pokok penjualan – bahan dan konversi"),
 3: ("JUMLAH_p(L2.E3.BEBAN_CUKAI_JUAL[p] + L2.E3.BEBAN_CUKAI_KELUAR[p] + L2.E3.BEBAN_CUKAI_HAPUS[p])", "PR-E6.6; PR-E6.7", "Beban cukai dalam beban pokok"),
 4: ("JUMLAH_m(L2.E3.SALDO_BAHAN[m=molase dan gula] + L2.E3.SALDO_BAHAN[m=malt dan biji-bijian] + L2.E3.SALDO_BAHAN[m=buah dan anggur] + L2.E3.SALDO_BAHAN[m=ragi dan bahan pembantu])", "PR-E2.4; PR-E8.5", "Persediaan bahan baku"),
 5: ("L2.E3.SALDO_BAHAN[m=tutup dan label]", "PR-E2.5", "Persediaan kemasan dan botol"),
 6: ("JUMLAH_p(L2.E3.SALDO_WIP[p] * L3.PRD65.PORSI_PROSES[p])", "PR-E3.5", "Persediaan barang dalam proses"),
 7: ("JUMLAH_p(L2.E3.SALDO_WIP[p] * L3.PRD65.PORSI_MATANG[p])", "PR-E4.3", "Persediaan barang dalam proses (dalam pematangan)"),
 8: ("JUMLAH_p(L2.E3.SALDO_WIP[p] * (L1.0.SATU - L3.PRD65.PORSI_PROSES[p] - L3.PRD65.PORSI_MATANG[p]))", "PR-E4.5", "Persediaan cairan siap botol"),
 9: ("JUMLAH_p(L2.E3.SALDO_JADI[p] + L2.E3.CUKAI_JADI_SALDO[p])", "PR-E5.5; PR-E6.3; PR-E8.5", "Persediaan barang jadi"),
 10: ("JUMLAH_p(L2.E3.PITA_SALDO[p])", "PR-E5.4; PR-E6.2; PR-E8.5", "Persediaan pita cukai"),
 11: ("JUMLAH_p(L2.E3.UTANG_CUKAI[p])", "PR-E6.1; PR-E6.4; PR-E6.7", "Utang cukai"),
 12: ("JUMLAH_p(JUMLAH_c(L2.E3.DISKON[p,c] + L2.E3.RETUR[p,c]))", "PR-E7.3", "Liabilitas diskon dan retur"),
 13: ("JUMLAH_c(L1.14.PIUTANG[c])", "PR-E7.5", "Piutang usaha"),
 14: ("JUMLAH_p(L2.E3.CAD_NRV[p])", "PR-E4.4", "Cadangan penurunan nilai persediaan"),
 15: ("JUMLAH_p(L2.E3.AFKIR[p]) + L2.E3.IDLE + L2.E3.VARIANS", "PR-E3.4; PR-E8.2; PR-E8.4", "Beban kerugian produksi abnormal"),
 16: ("JUMLAH_m(L2.E3.HARGA_USD[m] * L2.E3.BELI_UNIT[m] * (L1.1.KURS - L3.PRD65.KURS_CATAT))", "PR-E2.6", "Beban (pendapatan) selisih kurs"),
 17: ("JUMLAH_q(L2.E3.SALDO_KEMASAN[q])", "PR-E7.7", "Kemasan beredar (neto)"),
 18: ("JUMLAH_q(L2.E3.KEM_PENY[q] + L2.E3.KEM_HAPUS_RP[q])", "PR-E7.7", "Beban penyusutan kemasan beredar"),
 19: ("JUMLAH_q(L2.E3.SALDO_JAMINAN[q])", "PR-E7.6", "Liabilitas jaminan kemasan"),
}
Y.f("PORSI_PROSES", "Porsi saldo barang dalam proses yang masih di fermentasi atau distilasi", "Share of work in process still in fermentation or distillation", "%", "TARIF", "JIKA(KOSONG(L3.PRD65.HARI_PROSES[p]), L1.0.NOL, L3.PRD65.HARI_PROSES[p] / L3.PRD65.HARI_BDP_TOTAL[p])", "p", "PR-E3.5", cat="Hari proses dibagi hari total barang dalam proses")
Y.f("PORSI_MATANG", "Porsi saldo barang dalam proses yang sedang matang", "Share of work in process in ageing", "%", "TARIF", "JIKA(KOSONG(L3.PRD65.HARI_MATANG[p]), L1.0.NOL, L3.PRD65.HARI_MATANG[p] / L3.PRD65.HARI_BDP_TOTAL[p])", "p", "PR-E4.3", cat="Hari pematangan dibagi hari total barang dalam proses")
Y.a("NRV_BOTOL", "Nilai bersih terealisasi per botol", "Net realisable value per bottle", "Rp/unit", "TARIF", "p", "PR-E4.4", masuk=F + ".CAD_NRV_UNIT", cat="Dasar cadangan penurunan nilai persediaan; engine membukukan cadangan dan bebannya")
Y.a("KURS_CATAT", "Kurs pencatatan bahan impor", "Booking exchange rate of imported materials", "Rp/unit", "TARIF", "-", "PR-E2.6", cat="Kurs saat bahan dicatat; kurs bayar dari lapis umum")
for n, (rm, lk, fs) in FS2.items():
    extra = {}
    if n == 6: extra["cat"] = "Saldo barang dalam proses dipecah menurut porsi hari proses, pematangan, dan siap botol; engine memegang saldo tunggal"
    if n == 12: extra["cat"] = "Arus diskon dan retur bulan ini; saldo liabilitas belum ada baris engine. Diskon dan retur sudah mengurangi pendapatan neto"
    if n == 14: extra["cat"] = "Saldo cadangan dari engine; dibandingkan dengan buku besar"
    if n == 16: extra["cat"] = "Memo selisih kurs atas bahan impor yang dibeli; arus laba rugi kurs ada di lapis umum"
    Y.f(f"FSLI_{n}", fs + " (peta)", fs + " (map)", "Rp", "SUBTOTAL" if n in (1, 2, 3, 4, 5, 9, 10, 11, 13, 14, 15, 17, 18, 19) else "MEMO", rm, "-", lk, fr=f"F{n}", fsli=fs, **extra)

# --- aktual dan cek
Y.k("BOTOL_BAIK_AKT", "Botol baik berpita menurut hitung lini botol", "Good banded bottles per line count", "unit", "KUANTITAS", "p", "PR-E5.2", "Catatan hasil lini pembotolan")
Y.k("PITA_RUSAK_AKT", "Pita rusak menurut catatan pita", "Spoiled stamps per stamp register", "unit", "KUANTITAS", "p", "PR-E6.5", "Laporan pemakaian pita kepada otoritas")
Y.c("CEK_PITA_PAKAI", "Cek pita terpakai sama dengan botol baik berpita ditambah pita rusak", "Stamps used vs good banded bottles plus spoiled",
    "L2.E3.PITA_PAKAI_UNIT[p] - (L3.PRD65.BOTOL_BAIK_AKT[p] + L3.PRD65.PITA_RUSAK_AKT[p])", "p", "PR-E5.4; PR-E6.5", "T1", "Hanya bulan AKTUAL; pita terpakai tidak boleh melebihi botol baik")
Y.k("CUKAI_BAYAR_AKT", "Cukai dibayar menurut bukti bayar", "Excise paid per payment evidence", "Rp", "ARUS", "p", "PR-E6.1; PR-E6.4", "Bukti bayar cukai di rekening koran", akun="K18_UTANG_CUKAI")
Y.k("UTANG_CUKAI_GL", "Saldo utang cukai menurut buku besar", "Excise payable per ledger", "Rp", "SALDO", "-", "PR-E6.4", "Buku besar utang cukai", akun="K18_UTANG_CUKAI")
Y.c("CEK_UTANG_CUKAI", "Cek saldo utang cukai model sama dengan buku besar", "Modelled excise payable vs ledger", "JUMLAH_p(L2.E3.UTANG_CUKAI[p]) - L3.PRD65.UTANG_CUKAI_GL", "-", "PR-E6.1; PR-E6.4", "T2",
    "Selisih = tagihan atau pelunasan belum tercatat")
Y.k("CUKAI_DOKUMEN_AKT", "Cukai timbul menurut dokumen pemesanan pita dan pengeluaran", "Excise arising per stamp order and release documents", "Rp", "ARUS", "p", "PR-E6.1", "Dokumen pemesanan pita cukai dan dokumen pengeluaran barang", akun="K18_UTANG_CUKAI")
Y.c("CEK_CUKAI_TIMBUL", "Cek cukai timbul model sama dengan dokumen pemesanan pita", "Modelled excise arising vs stamp order documents", "L2.E3.PUNGUT_ALIRAN_CUKAI[p] - L3.PRD65.CUKAI_DOKUMEN_AKT[p]", "p", "PR-E6.1", cat="Akrual: hanya bulan AKTUAL")
Y.c("CEK_CUKAI_BAYAR", "Cek cukai dibayar sama dengan cukai timbul dikurangi perubahan utang cukai", "Excise paid vs arising less change in excise payable", "L3.PRD65.CUKAI_BAYAR_AKT[p] - (L2.E3.PUNGUT_ALIRAN_CUKAI[p] - (L2.E3.UTANG_CUKAI[p] - AWAL(L2.E3.UTANG_CUKAI[p])))", "p", "PR-E6.1; PR-E6.4",
    cat="Kas: bukti bayar lawan akrual dikoreksi penundaan; hanya bulan AKTUAL")
Y.f("SELISIH_OPNAME_LITER", "Selisih opname cairan terhadap model", "Liquid count variance against model", "unit", "KUANTITAS", "JUMLAH_p(L3.PRD65.LITER_TANGKI_AKT[p]) - JUMLAH_p(L2.E3.VOL_PROD[p] * L3.PRD65.ISI_LITER[p])", "-", "PR-E8.1; PR-E8.2", ue="loss",
    cat="Fisik dikurangi buku; susut normal dikeluarkan lewat yield, sisanya selisih tak wajar yang dibebankan sebagai beban periode")
Y.k("LITER_TANGKI_AKT", "Cairan di tangki dan barel hasil opname", "Liquid in tanks and barrels from physical count", "unit", "KUANTITAS", "p", "PR-E8.1", "Hasil opname tangki dan barel")
Y.c("CEK_VOLUME_CAIRAN", "Cek volume cairan buku sama dengan opname tangki", "Liquid volume book vs tank count", "JUMLAH_p(L2.E3.VOL_PROD[p] * L3.PRD65.ISI_LITER[p]) - JUMLAH_p(L3.PRD65.LITER_TANGKI_AKT[p])", "-", "PR-E4.2; PR-E8.1", "T3",
    "Selisih = susut tak wajar atau penguapan di atas normal; cairan jadi bulan ini dibandingkan hasil opname")
Y.k("PDPT_GL", "Pendapatan penjualan menurut buku besar", "Sales revenue per ledger", "Rp", "ARUS", "-", "PR-E7.4", "Akun pendapatan penjualan di buku besar", akun="PENJUALAN")
Y.c("CEK_PDPT", "Cek pendapatan model sama dengan buku besar", "Modelled revenue vs ledger", "L3.PRD65.FSLI_1 - L3.PRD65.PDPT_GL", "-", "PR-E7.4", "T4", "Hanya bulan AKTUAL")
Y.k("KEMASAN_REGISTER", "Kemasan di pasar menurut register distributor dan hitung fisik", "Packs in market per distributor register and count", "unit", "KUANTITAS", "q", "PR-E7.7", "Register kemasan per distributor dan hasil hitung kemasan kembali")
Y.c("CEK_KEMASAN_PASAR", "Cek kemasan di pasar model sama dengan register", "Modelled packs in market vs register", "L2.E3.KEM_PASAR[q] - L3.PRD65.KEMASAN_REGISTER[q]", "q", "PR-E7.6; PR-E7.7", "T5",
    "Selisih = kemasan tak kembali atau tak tercatat")
Y.k("JAMINAN_GL", "Jaminan kemasan menurut mutasi rekening koran", "Packaging deposits per bank statement", "Rp", "SALDO", "-", "PR-E7.6", "Penerimaan dan pengembalian jaminan di rekening koran", akun="K18_JAMINAN_KEMASAN")
Y.c("CEK_JAMINAN", "Cek jaminan kemasan model sama dengan mutasi rekening koran", "Modelled deposits vs bank statement", "JUMLAH_q(L2.E3.SALDO_JAMINAN[q]) - L3.PRD65.JAMINAN_GL", "-", "PR-E7.6", "T6",
    "Selisih = jaminan belum diterima atau belum dikembalikan")
Y.k("KURS_GL", "Selisih kurs bahan impor menurut buku besar", "FX difference on imported materials per ledger", "Rp", "ARUS", "-", "PR-E2.6", "Buku besar selisih kurs pembayaran bahan impor", akun="SELISIH_KURS")
Y.c("CEK_KURS", "Cek selisih kurs model sama dengan buku besar", "Modelled FX difference vs ledger", "L3.PRD65.FSLI_16 - L3.PRD65.KURS_GL", "-", "PR-E2.6", cat="Hanya bulan AKTUAL")
Y.k("PENYISIHAN_GL", "Penyisihan penurunan nilai persediaan menurut buku besar", "Inventory write-down allowance per ledger", "Rp", "SALDO", "-", "PR-E4.4", "Buku besar penyisihan persediaan", akun="PENYISIHAN_PERS",
    cat="Besaran positif")
Y.c("CEK_CADANGAN", "Cek cadangan menurut nilai bersih terealisasi sama dengan buku besar", "NRV allowance vs ledger", "L3.PRD65.FSLI_14 - L3.PRD65.PENYISIHAN_GL", "-", "PR-E4.4", cat="Hanya bulan AKTUAL")

# =====================================================================================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K18.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["kunci", "nama", "lapis", "jenis"])
    for k, n, l, j in AKUN_K18: w.writerow([k, n, l, j])

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil, reject, dan susut",
        "8":"penjualan","9":"SDM dan upah","12":"pungutan, kemasan, dan jaminan","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
NONKEU = {
 "PRD-66": {"PR-E3.3": "pemeriksaan mutu kadar air dan aroma tidak menggerakkan uang atau kuantitas; hasilnya hanya menahan lot",
            "PR-E1.6": "kebutuhan pembiayaan musim panen dan bunga dikapitalisasi ditetapkan di lapis umum biaya pinjaman; engine tidak menghitung bunga"},
 "PRD-65": {"PR-E1.1": "izin pabrik dan golongan produk adalah syarat operasi, tanpa nilai atau kuantitas",
            "PR-E5.3": "pemeriksaan kadar akhir, kejernihan, dan segel hanya menahan atau merilis batch",
            "PR-E7.1": "pemeriksaan izin pembeli dan kuota adalah kendali pesanan; kuantitas terjual sudah di baris penjualan"},
}
BELUM_MAN = {}
for kode, tab in (("PRD-66", "L3-PRD-66"), ("PRD-65", "L3-PRD-65")):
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
