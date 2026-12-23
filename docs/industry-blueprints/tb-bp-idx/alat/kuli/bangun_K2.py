"""K2: lapis 3 untuk sub-industri engine E2 (PRD-17, 18, 21-26). Tanpa angka bisnis.
Menulis registry-L3-<KODE>.csv, akun-tambahan-K2.csv, dan PETA-<KODE>.csv versi tinjauan.
Pakai: python3 -I bangun_K2.py   (jalur tetap di bawah)"""
import csv, json, os, re, sys

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
SPEC = "/home/claude/kerja/spec56.json"

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}

def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "",
        sumber_aktual=src, catatan=cat))

# daftar akun dibaca dari akun-tb-usulan.csv (tidak ditulis ulang di sini)
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    A(a["kunci"], a["nama"], a["lapis"], a["jenis"])

IFK = ["PDPT_NETO","DASAR_PIUTANG","PDPT_SAMPINGAN","VOL_JUAL","HPP","HPP_VAR","BELI","SALDO_PERSEDIAAN","ASET_OPS_LAIN",
       "LIAB_OPS_LAIN","PL_LAIN","UPAH_VARIABEL","HC_BUTUH","HC_HARIAN","OVH_TUNAI","BEBAN_JUAL_ENGINE"]  # K2 tidak menulis engine

def ekspor_if(T, E, peta):  # disalin dari bangun_registry.py; tidak dipakai K2 (engine E2 sudah ada dan tidak ditulis ulang)
    pass

E = "L2.E2"; T = ""; F = ""; KODE = ""
LAIN_NONKEU = {}   # per kode: {langkah: alasan}
EKSTRA_ENG = {}    # per kode: {langkah: [id engine]}

def mulai(kode):
    global T, F, KODE
    KODE = kode; T = f"L3-{kode}"; F = "L3." + kode.replace("-", "")

def ap(name, bag, lid, en, sat, ars, dim, lk, masuk="", ue="", fr="", src="", cat="", sifat=""):
    R(T, f"{F}.{name}", bag, lid, en, sat, "ASUMSI", ars, dim=dim, sifat=sifat, masuk=masuk, ue=ue, fref=fr, langkah=lk, src=src, cat=cat)
def fm(name, bag, lid, en, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", cat="", fsli="", sifat=""):
    R(T, f"{F}.{name}", bag, lid, en, sat, "RUMUS", ars, rumus=rumus, dim=dim, sifat=sifat, masuk=masuk, ue=ue, fref=fr, langkah=lk, fsli=fsli, cat=cat)
def ak(name, bag, lid, en, sat, ars, dim, lk, src, cat="", ue="", fr="", akun="", fsli=""):
    R(T, f"{F}.{name}", bag, lid, en, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, cat=cat, ue=ue, fref=fr, akun=akun, fsli=fsli)
def ck(name, bag, lid, en, sat, rumus, dim, lk, tie="", cat=""):
    R(T, f"{F}.{name}", bag, lid, en, sat, "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=lk, cat=cat)
def dm(name, bag, lid, en, dim, masuk, lk, cat):
    R(T, f"{F}.{name}", bag, lid, en, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)

# ---------------- blok umum (dipakai semua sub-industri E2) ----------------
def blok_dimensi(S, produk, stasiun, bahan, kanal, energi, grup=None):
    dm("PRODUK", 3, "Anggota produk", "Product members", "p", f"{E}.PRODUK", S["dim_p"], produk)
    dm("STASIUN", 2, "Anggota stasiun", "Station members", "s", f"{E}.STASIUN", S["dim_s"], stasiun)
    dm("BAHAN", 5, "Anggota bahan", "Material members", "m", f"{E}.BAHAN", S["dim_m"], bahan)
    dm("KANAL", 3, "Anggota kanal", "Channel members", "c", f"{E}.KANAL", S["dim_c"], kanal)
    dm("JENIS_ENERGI", 6, "Anggota energi", "Energy members", "j", f"{E}.JENIS_ENERGI", S["dim_j"], energi)
    if grup:
        ap("KELOMPOK_BAHAN", 5, "Kelompok bahan", "Material group", "teks", "TEKS", "m", S["dim_m"], cat=grup)

def blok_terima(S, ue=None, fr=None, satuan="satuan"):
    ue = ue or {}; fr = fr or {}
    ap("SUSUT_TERIMA", 6, "Susut terima (surat jalan dikurangi diterima)", "Receiving shrink", "%", "TARIF", "m", S["terima"], cat="Dari selisih surat jalan dan tiket timbang atau hitung")
    ap("POTONGAN_LOT", 5, "Porsi lot ditolak atau diberi potongan harga", "Rejected or discounted lot share", "%", "TARIF", "m", S["mutu"], src="Berita acara penolakan atau potongan")
    ap("HARGA_PO", 5, "Harga pesanan beli", "Purchase order price", f"Rp/{satuan}", "TARIF", "m", S["harga"], src="Pesanan beli")
    ap("ONGKOS_ANGKUT", 5, "Ongkos angkut masuk", "Inbound freight", f"Rp/{satuan}", "TARIF", "m", S["landed"], src="Faktur ekspedisi")
    fm("HARGA_LANDED", 5, "Harga landed per satuan diterima", "Landed cost per unit received", f"Rp/{satuan}", "TARIF",
       f"({F}.HARGA_PO[m] * (L1.0.SATU - {F}.POTONGAN_LOT[m]) + {F}.ONGKOS_ANGKUT[m]) / (L1.0.SATU - {F}.SUSUT_TERIMA[m])", "m", S["landed"],
       masuk=f"{E}.HARGA_LOKAL", ue=ue.get("landed", ""), fr=fr.get("landed", ""), cat="Biaya diterima dibagi kuantitas diterima, bukan kuantitas surat jalan")
    ap("HARI_STOK", 5, "Hari stok bahan", "Material stock days", "hari", "KUANTITAS", "m", S["stok"], masuk=f"{E}.DIO_BAHAN", fr=fr.get("stok", ""), src="Stock opname bulanan")
    ak("SJ_AKTUAL", 5, "Kuantitas surat jalan", "Delivery note quantity", "satuan", "KUANTITAS", "m", S.get("sj", S["terima"]), "Surat jalan pemasok")
    ak("TERIMA_AKTUAL", 5, "Kuantitas diterima aktual", "Actual received quantity", "satuan", "KUANTITAS", "m", S["terima"], "Tiket timbang atau berita acara hitung")
    ck("CEK_SUSUT_TERIMA", 16, "Cek susut terima model vs aktual", "Receiving shrink check", "satuan",
       f"{F}.SJ_AKTUAL[m] * {F}.SUSUT_TERIMA[m] - ({F}.SJ_AKTUAL[m] - {F}.TERIMA_AKTUAL[m])", "m", S["terima"], cat="Hanya bulan AKTUAL")

def blok_pakai(S, tie="", ue=""):
    ap("SELISIH_PAKAI_STD", 5, "Selisih pemakaian terhadap standar", "Usage variance vs standard", "%", "TARIF", "m", S["pakai"], masuk=f"{E}.SELISIH_PAKAI", ue=ue, src="Kartu produksi")
    ak("PAKAI_AKTUAL", 5, "Pemakaian bahan aktual", "Actual material usage", "satuan", "KUANTITAS", "m", S["pakai"], "Kartu stok dan lembar timbang")
    ck("CEK_PAKAI", 16, "Cek pemakaian model vs aktual per bahan", "Material usage check", "satuan",
       f"{E}.PAKAI_M[m] - {F}.PAKAI_AKTUAL[m]", "m", S["pakai"], tie=tie, cat="Hanya bulan AKTUAL; selisih dijelaskan per perintah kerja")

def blok_jadi(S, fr=None, bdp=True):
    fr = fr or {}
    ap("HARI_FG", 6, "Hari stok barang jadi", "Finished goods days", "hari", "KUANTITAS", "p", S["jadi"], masuk=f"{E}.DIO_JADI", fr=fr.get("fg", ""))
    if S.get("hapus"):
        ap("HAPUS_PCT", 6, "Barang jadi dihapus (usang atau rusak)", "Finished goods write-off rate", "%", "TARIF", "p", S["hapus"], masuk=f"{E}.PENGHAPUSAN_PCT", fr=fr.get("hapus", ""), src="Berita acara penghapusan")
    if bdp:
        ap("HARI_BDP", 6, "Hari barang dalam proses", "WIP days", "hari", "KUANTITAS", "p", S["bdp"], masuk=f"{E}.HARI_WIP", fr=fr.get("bdp", ""))

def blok_jual(S, ue=None):
    ue = ue or {}
    ap("DISKON_KANAL", 3, "Potongan dan program dagang per kanal", "Discount and trade spend by channel", "%", "TARIF", "c", "R2C R-B", masuk=f"{E}.DISKON_PCT", ue=ue.get("disc", ""), cat="Sama untuk semua produk di kanal itu")
    ap("RETUR_KANAL", 3, "Retur penjualan per produk dan kanal", "Sales returns by product and channel", "%", "TARIF", "p,c", "R2C R-H", masuk=f"{E}.RETUR_PCT", src="Laporan retur R2C")

def blok_afal(S, ue="", fr=""):
    ap("AFAL_JUAL_PCT", 6, "Porsi reject atau afal yang terjual", "Share of rejects or scrap sold", "%", "TARIF", "p", S["afal"], masuk=f"{E}.GRADE2_PCT", ue=ue, fr=fr)
    ap("NRV_AFAL", 3, "Harga bersih afal per unit", "Scrap net price per unit", "Rp/unit", "TARIF", "p", S["afal"], masuk=f"{E}.NRV_GRADE2", src="Faktur penjualan afal")

def blok_biaya(S, ue=None, fr=None, mesin=True, upah=True, jam_orang=True):
    ue = ue or {}; fr = fr or {}
    ap("UTIL_NORMAL", 4, "Utilisasi kapasitas normal", "Normal capacity utilisation", "%", "TARIF", "-", S["normal"], masuk=f"{E}.KAP_NORMAL", cat="Dasar pembebanan overhead tetap ke persediaan")
    ap("POOL_VAR_L3", 4, "Porsi variabel pool", "Pool variable share", "%", "TARIF", "g", S["normal"], masuk=f"{E}.POOL_VAR_PCT", src="Regresi biaya terhadap jam mesin")
    if upah:
        ap("ORANG_LINI", 9, "Operator per lini per shift", "Operators per line-shift", "orang", "KUANTITAS", "s", S["upah"], masuk=f"{E}.ORANG_PER_LINI")
        if jam_orang:
            ap("JAM_ORANG_STD", 9, "Jam orang per unit masuk", "Labour hours per unit", "jam/unit", "TARIF", "p,s", S["upah"], masuk=f"{E}.JAM_ORANG_UNIT", src="Studi waktu")
        ap("BASIS_UPAH_L3", 9, "Basis upah stasiun", "Station pay basis", "teks", "TEKS", "s", S["upah"], masuk=f"{E}.BASIS_UPAH", cat="JAM, BORONG, atau BULANAN")
        ap("TARIF_BORONG_L3", 9, "Tarif borongan per unit keluar", "Piece rate per output unit", "Rp/unit", "TARIF", "s", S["upah"], masuk=f"{E}.TARIF_BORONG")
    if mesin:
        ap("JAM_MESIN_STD", 2, "Jam mesin per unit masuk", "Machine hours per unit", "jam/unit", "TARIF", "p,s", S["mesin"], masuk=f"{E}.JAM_MESIN_UNIT", src="Log mesin")
    ap("ENERGI_STD", 6, "Energi per unit keluar stasiun", "Energy per output unit", "satuan energi/unit", "TARIF", "p,s,j", S["energi"], masuk=f"{E}.ENERGI_UNIT", ue=ue.get("en", ""), src="Meter per lini")
    ap("HARGA_ENERGI_L3", 6, "Harga energi", "Energy price", "Rp/satuan", "TARIF", "j", S["energi"], masuk=f"{E}.HARGA_ENERGI", src="Tagihan energi")

def blok_ue(S, ue, fr, u="unit"):
    """Baris laporan unit economics per produk (tanpa masuk_ke). Kunci ue/fr: harga, bahan, upah, energi, ovh, biaya, margin, wip, idle, persed."""
    fm("HARGA_NETO_U", 3, f"Harga bersih per {u}", f"Net price per {u}", f"Rp/{u}", "TARIF", f"{E}.HARGA_NETO[p]", "p", S["asp"], ue=ue.get("harga", ""), fr=fr.get("harga", ""))
    fm("BIAYA_U", 6, f"Beban pokok per {u}", f"Cost per {u}", f"Rp/{u}", "TARIF", f"{E}.HPP_UNIT[p]", "p", S["cogs"], ue=ue.get("biaya", ""), fr=fr.get("biaya", ""))
    fm("BAHAN_U", 6, f"Bahan per {u}", f"Materials per {u}", f"Rp/{u}", "TARIF", f"JUMLAH_m({E}.BIAYA_BAHAN[p,m]) / {E}.VOL_PROD[p]", "p", S["mat"], ue=ue.get("bahan", ""), fr=fr.get("bahan", ""))
    fm("UPAH_U", 6, f"Upah langsung per {u}", f"Direct labour per {u}", f"Rp/{u}", "TARIF", f"{E}.UPAH_PRODUK[p] / {E}.VOL_PROD[p]", "p", S["lab"], ue=ue.get("upah", ""), fr=fr.get("upah", ""))
    fm("ENERGI_U", 6, f"Energi per {u}", f"Energy per {u}", f"Rp/{u}", "TARIF", f"{E}.ENERGI[p] / {E}.VOL_PROD[p]", "p", S["en"], ue=ue.get("energi", ""), fr=fr.get("energi", ""))
    fm("OVH_U", 6, f"Overhead per {u}", f"Overhead cost per {u}", f"Rp/{u}", "TARIF", f"{E}.OVH_PRODUK[p] / {E}.VOL_PROD[p]", "p", S["ovh"], ue=ue.get("ovh", ""), fr=fr.get("ovh", ""))
    fm("MARGIN_U", 6, f"Margin kotor per {u}", f"Gross margin per {u}", f"Rp/{u}", "TARIF", f"{F}.HARGA_NETO_U[p] - {F}.BIAYA_U[p]", "p", S.get("margin", S["cogs"]), ue=ue.get("margin", ""), fr=fr.get("margin", ""))
    fm("WIP_U", 6, f"Barang dalam proses per {u}", f"WIP per {u}", f"Rp/{u}", "TARIF", f"{E}.SALDO_WIP[p] / {E}.VOL_PROD[p]", "p", S["cogs"], ue=ue.get("wip", ""), fr=fr.get("wip", ""))
    fm("BIAYA_MENGANGGUR", 4, "Biaya kapasitas menganggur", "Idle capacity cost", "Rp", "SUBTOTAL", f"{E}.IDLE", "-", S["ovh"], ue=ue.get("idle", ""), fr=fr.get("idle", ""), fsli="Beban pokok – kapasitas menganggur")
    fm("PERSEDIAAN_TOTAL", 15, "Persediaan bahan, proses, dan jadi", "Total inventory", "Rp", "SUBTOTAL",
       f"JUMLAH_m({E}.SALDO_BAHAN[m]) + JUMLAH_p({E}.SALDO_WIP[p]) + JUMLAH_p({E}.SALDO_JADI[p])", "-", S["cogs"], ue=ue.get("persed", ""), fr=fr.get("persed", ""), fsli="Persediaan")

def blok_tie_umum(S, t_biaya="", t_qty="", t_pdpt="", t_ovh="", u="unit"):
    """Cek tie struktural yang sama bentuknya: biaya selesai vs GL, keseimbangan kuantitas, pendapatan vs GL, overhead vs GL."""
    tz = lambda t: "" if t == "-" else t
    if t_biaya:
        ak("GL_MUTASI_JADI", 16, "Mutasi barang jadi menurut GL", "Finished goods movement per GL", "Rp", "ARUS", "-", S["t_biaya"], "Neraca saldo", akun="PERS_JADI", fsli="Persediaan barang jadi",
           cat="Cermin mutasi akun persediaan barang jadi (masuk dikurangi keluar); bagian dari akun yang sama di engine ini")
        ck("CEK_BIAYA_JADI", 16, "Cek mutasi barang jadi model vs GL", "Modelled vs GL finished goods movement check", "Rp",
           f"JUMLAH_p({E}.BIAYA_SELESAI[p]) - JUMLAH_p({E}.HPP[p]) - JUMLAH_p({E}.AFKIR[p]) - {F}.GL_MUTASI_JADI", "-", S["t_biaya"], tie=tz(t_biaya),
           cat="Hanya bulan AKTUAL; model: biaya selesai dikurangi beban pokok dan afkir, lawan mutasi akun di GL")
    if t_qty:
        ak("INPUT_FISIK", 16, f"Input proses fisik ({u})", f"Physical process input ({u})", "unit", "KUANTITAS", "p", S["t_qty"], "Catatan produksi")
        ak("BAIK_FISIK", 16, f"Hasil baik fisik ({u})", f"Physical good output ({u})", "unit", "KUANTITAS", "p", S["t_qty"], "Catatan produksi")
        ak("REJECT_FISIK", 16, f"Reject dan susut fisik ({u})", f"Physical reject and loss ({u})", "unit", "KUANTITAS", "p", S["t_qty"], "Catatan reject")
        ck("CEK_KESEIMBANGAN", 16, "Cek keseimbangan kuantitas", "Quantity balance check", "unit",
           f"{F}.INPUT_FISIK[p] - {F}.BAIK_FISIK[p] - {F}.REJECT_FISIK[p]", "p", S["t_qty"], tie=tz(t_qty), cat="Selisih berarti susut belum masuk pohon unit economics")
        ck("CEK_BAIK_MODEL", 16, "Cek hasil baik model vs fisik", "Model vs physical good output check", "unit",
           f"{E}.VOL_PROD[p] - {F}.BAIK_FISIK[p]", "p", S["t_qty"], cat="Hanya bulan AKTUAL")
    if t_pdpt:
        ak("PDPT_GL", 16, "Penjualan bruto menurut GL", "Gross sales per GL", "Rp", "ARUS", "-", S["t_pdpt"], "Neraca saldo", akun="PENJUALAN", fsli="Pendapatan – kotor",
           cat="Cermin akun penjualan sebelum potongan, klaim, dan retur")
        ck("CEK_PENDAPATAN", 16, "Cek volume × harga vs penjualan bruto GL", "Volume times price vs GL gross sales check", "Rp",
           f"JUMLAH_p(JUMLAH_c({E}.PDPT_KOTOR[p,c])) - {F}.PDPT_GL", "-", S["t_pdpt"], tie=tz(t_pdpt), cat="Hanya bulan AKTUAL; selisih menunjukkan volume atau harga model berbeda dari faktur")
    if t_ovh:
        ak("KELOMPOK_GL", 16, "Kelompok akun GL menurut bagan akun", "GL account group per chart of accounts", "teks", "TEKS", "n", S["t_ovh"], "Bagan akun",
           cat="Atribut akun GL (dimensi akun L1.16.MAP_GL) berupa kelompok akun; diisi OVERHEAD_PABRIK untuk SDM pabrik, penyusutan pabrik, dan akun overhead pabrik. "
               "Kandidat naik lapis: atribut kelompok overhead pabrik ditaruh sebagai baris atribut di L1.16 sehingga tidak perlu diulang per sub-industri")
        fm("OVH_GL", 16, "Overhead pabrik menurut GL", "Factory overhead per GL", "Rp", "MEMO",
           f"JUMLAH_n(L1.16.AKTUAL_GL[n: {F}.KELOMPOK_GL=OVERHEAD_PABRIK])", "-", S["t_ovh"], fsli="Overhead pabrik",
           cat="Pembanding: jumlah saldo atau mutasi GL akun berkelompok overhead pabrik; bukan akun penampung, hanya membaca L1.16.AKTUAL_GL")
        ck("CEK_OVERHEAD", 16, "Cek overhead terbebankan plus menganggur vs GL", "Absorbed plus idle overhead vs GL check", "Rp",
           f"JUMLAH_p({E}.OVH_PRODUK[p]) + {E}.IDLE - {F}.OVH_GL", "-", S["t_ovh"], tie=tz(t_ovh), cat="Hanya bulan AKTUAL; memastikan biaya menganggur tidak terselip di persediaan")

def blok_kap(S, ue=None, fr=None):
    ue = ue or {}; fr = fr or {}
    ap("LINI_L3", 2, "Jumlah lini per stasiun", "Lines per station", "lini", "KUANTITAS", "s", S["kap"], masuk=f"{E}.LINI")
    ap("SHIFT_L3", 2, "Shift per hari", "Shifts per day", "shift", "KUANTITAS", "s", S["kap"], masuk=f"{E}.SHIFT")
    ap("JAM_SHIFT_L3", 2, "Jam efektif per shift", "Effective hours per shift", "jam", "KUANTITAS", "s", S["kap"], masuk=f"{E}.JAM_SHIFT")
    ap("KAP_JAM_L3", 2, "Kapasitas nominal per jam per lini", "Nominal capacity per line-hour", "unit/jam", "TARIF", "s", S["kap"], masuk=f"{E}.KAP_JAM", src="Spesifikasi mesin")
    ap("SETUP_JAM", 2, "Jam setup per penggantian", "Setup hours per changeover", "jam", "KUANTITAS", "s", S["setup"], src="Log waktu henti")
    ap("SETUP_KALI", 2, "Jumlah penggantian per bulan", "Changeovers per month", "kali", "KUANTITAS", "s", S["setup"], src="Jadwal produksi")
    ap("HENTI_LAIN_PCT", 2, "Waktu henti lain di luar setup", "Other downtime share", "%", "TARIF", "s", S["setup"], src="Log waktu henti")
    fm("HENTI_TOTAL", 2, "Waktu henti dan setup", "Downtime and setup", "%", "TARIF",
       f"{F}.HENTI_LAIN_PCT[s] + {F}.SETUP_JAM[s] * {F}.SETUP_KALI[s] / (L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.LINI[s])", "s", S["setup"],
       masuk=f"{E}.HENTI_PCT", ue=ue.get("henti", ""), cat="Setup dibagi jam kerja kotor agar tidak sirkular dengan jam tersedia")
    fm("UTIL_STASIUN", 2, "Utilisasi stasiun", "Station utilisation", "%", "TARIF", f"{E}.UTILISASI[s]", "s", S["util"], ue=ue.get("util", ""), fr=fr.get("util", ""))

def blok_selisih(S, ue=""):
    """Selisih biaya: pemakaian di L3, selisih produksi total di engine."""
    fm("VAR_PAKAI_RP", 16, "Selisih pemakaian bahan dalam rupiah", "Material usage variance value", "Rp", "SUBTOTAL",
       f"JUMLAH_m(({E}.PAKAI_M[m] - JUMLAH_p({E}.PAKAI_STD[p,m])) * {E}.HARGA_RATA[m])", "-", S["selisih"], fsli="Analisis", ue=ue)
    fm("PENY_UNIT", 6, "Penyusutan pabrik per unit", "Factory depreciation per unit", "Rp/unit", "TARIF",
       f"L1.11.PENY_TUJUAN[u=PABRIK] * {E}.JAM_MESIN_P[p] / JUMLAH_p({E}.JAM_MESIN_P[p]) / {E}.VOL_PROD[p]", "p", S["cash"], cat="Dibagi menurut jam mesin, sama dengan basis pool penyusutan")
    fm("CASH_COST_U", 6, "Biaya tunai per unit terjual", "Unit cash cost", "Rp/unit", "TARIF", f"{E}.HPP_UNIT[p] - {F}.PENY_UNIT[p]", "p", S["cash"])

S_UMUM_DEF = {}

# =========================================================================
# PRD-17 Plastik dan kemasan
# =========================================================================
def prd17():
    mulai("PRD-17")
    S = dict(dim_p="PR-E2.1", dim_s="PR-E3.1; PR-E4.1; PR-E5.1", dim_m="PR-E1.1", dim_c="R2C R-A", dim_j="PR-E3.6",
             terima="PR-E1.2", sj="PR-E1.1; PR-E1.2", mutu="PR-E1.3; PR-E1.5", harga="PR-E1.6", landed="PR-E1.6", stok="PR-E1.7",
             pakai="PR-E2.2", jadi="PR-E7.4", bdp="PR-E7.4", afal="PR-E6.5", normal="PR-E7.3", upah="PR-E7.1", mesin="PR-E7.3",
             energi="PR-E3.6; PR-E7.2", asp="R2C R-B", margin="PR-E5.4; PR-E7.4", cogs="PR-E7.4", mat="PR-E2.5", lab="PR-E7.1", en="PR-E7.2", ovh="PR-E7.3",
             kap="PR-E3.1", setup="PR-E3.1; PR-E5.1", util="PR-E3.2", selisih="PR-E7.6", cash="PR-E7.7",
             t_biaya="PR-E7.4", t_qty="PR-E6.6", t_pdpt="R2C R-G", t_ovh="PR-E7.3")
    blok_dimensi(S, "injection molding; blow molding; kantong film cetak; satuan unit adalah pcs (ember, tutup, krat, botol, jeriken, kantong)",
        "pencampuran; molding; ekstrusi film; cetak dan laminasi; potong dan kantong; uji dan kemas",
        "resin; masterbatch; tinta cetak; film laminasi; perekat",
        "distributor dan grosir; pabrik pengguna kemasan; ritel modern; daring", "listrik; gas", grup="CAMPURAN; PENOLONG; LAMINASI")
    ap("GRUP_STASIUN", 2, "Golongan stasiun menurut dasar jam mesin", "Station group by machine-hour basis", "teks", "TEKS", "s", "PR-E3.1", cat="SIKLUS (cavity × waktu siklus); LAIN (jam mesin per unit dari log mesin)")
    # --- terima, bahan
    blok_terima(S, ue={"landed": "mat"}, fr={"landed": "F2", "stok": "F6"})
    ap("GRAM_PCS", 5, "Berat per pcs menurut BOM", "BOM weight per piece", "gram/pcs", "TARIF", "p", "PR-E2.1", src="BOM produk")
    ap("PORSI_CAMPURAN", 5, "Porsi resin dan masterbatch dalam resep", "Resin and masterbatch share in recipe", "%", "TARIF", "p,m", "PR-E2.1", src="Kartu resep")
    fm("RESEP_CAMPURAN", 5, "Resep campuran per pcs", "Mix recipe per piece", "kg/pcs", "TARIF",
       f"{F}.GRAM_PCS[p] * {F}.PORSI_CAMPURAN[p,m: {F}.KELOMPOK_BAHAN=CAMPURAN] / L1.0.GRAM_PER_KG", "p,m", "PR-E2.1; PR-E2.2",
       masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=CAMPURAN]", cat="Mengisi baris resin dan masterbatch")
    ap("REGRIND_PCT", 5, "Porsi regrind menggantikan resin baru", "Regrind share replacing virgin resin", "%", "TARIF", "p", "PR-E2.2; PR-E6.4", masuk=f"{E}.REWORK_PCT", ue="rg", src="Lembar mixing")
    ap("TINTA_PCS", 5, "Tinta per pcs", "Ink per piece", "kg/pcs", "TARIF", "p", "PR-E5.2", masuk=f"{E}.RESEP[p,m=tinta cetak]", ue="ink", src="Catatan pemakaian tinta")
    ap("PEREKAT_PCS", 5, "Perekat per pcs", "Adhesive per piece", "kg/pcs", "TARIF", "p", "PR-E5.2", masuk=f"{E}.RESEP[p,m=perekat]", ue="ink", src="Catatan pemakaian perekat")
    ap("FILM_LAMINASI_PCS", 5, "Film laminasi per pcs", "Lamination film per piece", "m²/pcs", "TARIF", "p", "PR-E5.2; PR-E5.3", masuk=f"{E}.RESEP[p,m=film laminasi]", src="Perintah kerja laminasi")
    blok_pakai(S, tie="T2")
    # --- molding dan film
    ap("CAVITY_AKTIF", 2, "Cavity aktif per cetakan", "Active cavities per mould", "cavity", "KUANTITAS", "p", "PR-E3.1", ue="ct", src="Kartu cetakan")
    ap("WAKTU_SIKLUS", 2, "Waktu siklus dalam jam", "Cycle time in hours", "jam/siklus", "TARIF", "p", "PR-E3.2", ue="ct", src="Log mesin")
    fm("JAM_MESIN_MOLDING", 2, "Jam mesin per pcs di molding", "Machine hours per piece at moulding", "jam/unit", "TARIF",
       f"{F}.WAKTU_SIKLUS[p] / {F}.CAVITY_AKTIF[p]", "p", "PR-E3.1; PR-E3.2", masuk=f"{E}.JAM_MESIN_UNIT[p,s=molding]")
    ap("JAM_MESIN_LAIN", 2, "Jam mesin per unit masuk di stasiun lain", "Machine hours per unit at other stations", "jam/unit", "TARIF", "p,s", "PR-E7.3", src="Log mesin")
    fm("JAM_MESIN_LAIN_EF", 2, "Jam mesin stasiun lain terpilih", "Selected machine hours at other stations", "jam/unit", "TARIF",
       f"{F}.JAM_MESIN_LAIN[p,s: {F}.GRUP_STASIUN=LAIN]", "p,s", "PR-E7.3", masuk=f"{E}.JAM_MESIN_UNIT[p,s: {F}.GRUP_STASIUN=LAIN]")
    ap("REJECT_STASIUN", 6, "Reject dan sisa per stasiun", "Reject and scrap by station", "%", "TARIF", "p,s", "PR-E3.3; PR-E4.2; PR-E5.3; PR-E6.2", masuk=f"{E}.REJECT_PCT", src="Catatan reject")
    ak("GRAM_AKTUAL", 6, "Berat aktual per pcs", "Actual weight per piece", "gram/pcs", "TARIF", "p", "PR-E3.3", "Sampel timbang per shot", ue="gpp")
    ck("CEK_GRAM_BOM", 16, "Cek berat aktual vs BOM", "Actual vs BOM weight check", "gram/pcs", f"{F}.GRAM_AKTUAL[p] - {F}.GRAM_PCS[p]", "p", "PR-E3.3", cat="Hanya bulan AKTUAL; selisih berarti overweight atau bahan lebih")
    ap("TEBAL_FILM", 5, "Ketebalan film", "Film thickness", "mikron", "KUANTITAS", "p", "PR-E4.1", src="Spesifikasi film")
    ap("DENSITAS_RESIN", 5, "Densitas resin", "Resin density", "gram/volume", "TARIF", "m", "PR-E4.1", src="Lembar data bahan")
    ap("LUAS_FILM_PCS", 5, "Luas film per kantong", "Film area per bag", "m²/pcs", "TARIF", "p", "PR-E4.1", src="Spesifikasi kantong")
    fm("BERAT_FILM_PCS", 5, "Berat film dari ketebalan dan luas", "Film weight from thickness and area", "gram/pcs", "TARIF",
       f"{F}.TEBAL_FILM[p] * {F}.DENSITAS_RESIN[m=resin] * {F}.LUAS_FILM_PCS[p]", "p", "PR-E4.1", cat="Faktor satuan ada pada isian asumsi; dipakai untuk memeriksa BOM kantong film")
    ck("CEK_BERAT_FILM", 16, "Cek berat BOM vs berat dari ketebalan", "BOM weight vs gauge weight check", "gram/pcs",
       f"{F}.GRAM_PCS[p=kantong film cetak] - {F}.BERAT_FILM_PCS[p=kantong film cetak]", "-", "PR-E4.1")
    fm("BIAYA_ROLL_KG", 6, "Biaya roll film per kg", "Film roll cost per kg", "Rp/kg", "TARIF",
       f"(JUMLAH_m({E}.BIAYA_BAHAN[p,m: {F}.KELOMPOK_BAHAN=CAMPURAN]) + {E}.ENERGI[p]) * L1.0.GRAM_PER_KG / ({E}.VOL_PROD[p] * {F}.GRAM_PCS[p])", "p", "PR-E4.3", cat="Bahan dibagi rendemen sudah termasuk lewat reject stasiun ekstrusi")
    ap("HARGA_KONVERSI", 3, "Premi konversi per pcs di atas bahan resin", "Conversion premium per piece", "Rp/unit", "TARIF", "p", "R2C R-B", src="Daftar harga")
    ap("PASS_THROUGH", 3, "Porsi perubahan harga resin diteruskan ke harga jual", "Resin price pass-through share", "%", "TARIF", "p", "R2C R-B", src="Klausul harga kontrak")
    fm("HARGA_JUAL_RESIN", 3, "Harga jual daftar terikat harga resin", "Resin-linked list price", "Rp/unit", "TARIF",
       f"{F}.HARGA_KONVERSI[p] + {F}.PASS_THROUGH[p] * {E}.HARGA_BAHAN[m=resin] * {E}.RESEP[p,m=resin]", "p", "R2C R-B", masuk=f"{E}.HARGA", ue="resin_link", fr="F1")
    # --- kapasitas, jual, jadi, afal, biaya
    blok_kap(S, ue={"henti": ""}, fr={})
    blok_jual(S, ue={"disc": ""})
    blok_afal(S, ue="rg", fr="F7")
    blok_jadi(S, fr={"fg": "F6", "bdp": "F6"})
    blok_biaya(S, ue={"en": "en"}, mesin=False)
    blok_selisih(S)
    # --- laporan unit economics
    blok_ue(S, ue={"harga": "asp", "biaya": "cogs", "bahan": "mat", "margin": "gm", "energi": "", "ovh": ""}, fr={"harga": "F1", "bahan": "F2", "upah": "F3", "energi": "F4", "ovh": "F4", "idle": "F5", "persed": "F6"}, u="pcs")
    fm("HARGA_KG_SETARA", 3, "Harga bersih per kg setara", "Net price per kg equivalent", "Rp/kg", "TARIF", f"{E}.HARGA_NETO[p] * L1.0.GRAM_PER_KG / {F}.GRAM_PCS[p]", "p", "R2C R-B", ue="pcs")
    fm("VOL_KG", 3, "Volume jual dalam kg", "Sales volume in kg", "kg", "KUANTITAS", f"{E}.VOL_JUAL_P[p] * {F}.GRAM_PCS[p] / L1.0.GRAM_PER_KG", "p", "R2C R-C", ue="vol", fr="F1")
    fm("UTIL_MOLDING", 2, "Utilisasi stasiun molding", "Moulding station utilisation", "%", "TARIF", f"{E}.UTILISASI[s=molding]", "-", "PR-E3.2", ue="cap")
    fm("BAHAN_KG", 6, "Bahan per kg hasil baik", "Material per kg good output", "Rp/kg", "TARIF",
       f"JUMLAH_m({E}.BIAYA_BAHAN[p,m]) * L1.0.GRAM_PER_KG / ({E}.VOL_PROD[p] * {F}.GRAM_PCS[p])", "p", "PR-E2.5", cat="Biaya bahan per kg campuran setelah regrind")
    fm("PENOLONG_KG", 6, "Tinta, perekat, dan masterbatch per kg", "Ink, adhesive and masterbatch per kg", "Rp/kg", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=tinta cetak] + {E}.BIAYA_BAHAN[p,m=perekat] + {E}.BIAYA_BAHAN[p,m=masterbatch]) * L1.0.GRAM_PER_KG / ({E}.VOL_PROD[p] * {F}.GRAM_PCS[p])", "p", "PR-E5.2", ue="ink")
    fm("OVH_JAM_MESIN", 4, "Overhead per jam mesin", "Overhead per machine hour", "Rp/jam", "TARIF",
       f"JUMLAH_p({E}.OVH_PRODUK[p]) / JUMLAH_s({E}.JAM_MESIN[s])", "-", "PR-E7.3", ue="mh", fr="F4")
    ap("UMUR_SHOT", 11, "Umur cetakan dalam shot", "Mould life in shots", "shot", "KUANTITAS", "p", "PR-E3.1", fr="F8", src="Kartu cetakan")
    ak("NILAI_CETAKAN", 11, "Nilai perolehan cetakan per produk", "Mould cost by product", "Rp", "SALDO", "p", "PR-E3.1; PR-E5.1", "Register aset", fr="F8", akun="ASET_TETAP", fsli="Aset tetap",
       cat="Cermin bagian harga perolehan aset tetap berupa cetakan; sudah termasuk di lapis umum, bukan tambahan")
    ak("KELAS_CETAKAN", 11, "Penanda aset cetakan di register aset", "Mould asset flag in asset register", "teks", "TEKS", "a", "PR-E3.1", "Register aset",
       cat="Atribut aset (dimensi L1.11.ASET): diisi CETAKAN untuk aset berupa cetakan. Kandidat naik lapis: atribut ini sebagai baris atribut di L1.11")
    ap("PORSI_CETAKAN", 11, "Porsi harga perolehan cetakan per produk", "Mould cost share by product", "%", "TARIF", "p", "PR-E3.1; PR-E5.1", fr="F8", src="Register aset",
       cat="Asumsi model: bagian harga perolehan aset cetakan yang dipakai tiap produk; jumlah semua produk tidak melebihi seluruh aset cetakan")
    fm("NILAI_CETAKAN_MODEL", 11, "Nilai perolehan cetakan per produk menurut model", "Mould cost by product per plan", "Rp", "MEMO",
       f"{F}.PORSI_CETAKAN[p] * JUMLAH_a(L1.11.HARGA[a: {F}.KELAS_CETAKAN=CETAKAN])", "p", "PR-E3.1; PR-E5.1", fr="F8", fsli="Aset tetap",
       cat="Nilai model dari register aset lapis umum; dasar penyusutan cetakan per pcs. Nilai aktual di baris NILAI_CETAKAN hanya pembanding dan tidak mengalir ke baris model")
    fm("PENY_CETAKAN_UNIT", 11, "Penyusutan cetakan per pcs", "Mould depreciation per piece", "Rp/unit", "TARIF", f"{F}.NILAI_CETAKAN_MODEL[p] / ({F}.UMUR_SHOT[p] * {F}.CAVITY_AKTIF[p])", "p", "PR-E3.1", fr="F8")
    ck("CEK_NILAI_CETAKAN", 11, "Cek nilai cetakan model vs register", "Mould cost plan vs register check", "Rp",
       f"{F}.NILAI_CETAKAN_MODEL[p] - {F}.NILAI_CETAKAN[p]", "p", "PR-E3.1", cat="Hanya bulan AKTUAL")
    ak("PENY_CETAKAN_REGISTER", 16, "Penyusutan cetakan menurut register", "Mould depreciation per register", "Rp", "ARUS", "-", "PR-E3.1", "Register aset", akun="PENY", fsli="Beban penyusutan",
       cat="Cermin bagian beban penyusutan berupa cetakan; sudah termasuk di lapis umum, bukan tambahan")
    ck("CEK_PENY_CETAKAN", 16, "Cek penyusutan cetakan per shot vs register", "Mould depreciation vs register check", "Rp",
       f"JUMLAH_p({F}.PENY_CETAKAN_UNIT[p] * {E}.VOL_PROD[p]) - {F}.PENY_CETAKAN_REGISTER", "-", "PR-E3.1", cat="Hanya bulan AKTUAL")
    # --- tie
    blok_tie_umum(S, t_biaya="T1", t_qty="T2", t_pdpt="T3", t_ovh="T4", u="pcs")
    ak("KWH_METER", 16, "kWh menurut meter mesin", "kWh per machine meter", "kWh", "KUANTITAS", "s", "PR-E3.6", "Meter per mesin")
    ak("KWH_TAGIHAN", 16, "kWh menurut tagihan listrik", "kWh per utility bill", "kWh", "KUANTITAS", "-", "PR-E3.6", "Tagihan listrik")
    ck("CEK_KWH", 16, "Cek kWh meter vs tagihan", "Meter vs bill kWh check", "kWh", f"JUMLAH_s({F}.KWH_METER[s]) - {F}.KWH_TAGIHAN", "-", "PR-E3.6", tie="T5", cat="Selisih adalah porsi utilitas umum")
    EKSTRA_ENG[KODE] = {"PR-E7.6": [f"{E}.VARIANS", f"{E}.COGM_KARTU", f"{E}.COGM_GL"]}
    LAIN_NONKEU[KODE] = {"PR-E6.1": "Hasil uji mutu per batch berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas"}


# =========================================================================
# PRD-18 Kimia dan cat
# =========================================================================
def prd18():
    mulai("PRD-18")
    S = dict(dim_p="PR-E2.1", dim_s="PR-E2.1; PR-E3.1; PR-E4.1; PR-E5.1; PR-E6.4", dim_m="PR-E1.1", dim_c="R2C R-A", dim_j="PR-E3.1",
             terima="PR-E1.2", sj="PR-E1.1; PR-E1.2", mutu="PR-E1.3; PR-E1.5", harga="PR-E1.6", landed="PR-E1.6", stok="PR-E1.7",
             pakai="PR-E2.2; PR-E4.1", jadi="PR-E8.4", bdp="PR-E8.4", hapus="PR-E6.3", afal="PR-E6.3; PR-E7.5", normal="PR-E8.3", upah="PR-E8.1",
             mesin="PR-E8.3", energi="PR-E3.1; PR-E8.2", asp="R2C R-B", cogs="PR-E8.4", margin="PR-E5.3; PR-E8.4", mat="PR-E2.5; PR-E4.3", lab="PR-E8.1",
             en="PR-E8.2", ovh="PR-E8.3", kap="PR-E3.4", setup="PR-E3.4; PR-E5.1", util="PR-E3.4", selisih="PR-E8.6", cash="PR-E8.7",
             t_biaya="PR-E8.4", t_qty="PR-E7.6", t_pdpt="R2C R-G", t_ovh="PR-E8.3")
    blok_dimensi(S, "cat dekoratif air; cat dekoratif solvent; cat industri dan coating; kimia formulasi; satuan unit adalah liter",
        "penimbangan dan premix; dispersi dan penggilingan; let-down dan tinting; blending kimia; uji dan pengisian",
        "titanium dioksida; pigmen dan ekstender; resin dan binder; pelarut dan air; aditif; bahan aktif kimia; tinter; kaleng dan kemasan",
        "distributor dan toko cat; kontraktor dan proyek; pabrik pengguna; ritel modern; daring", "listrik; uap",
        grup="FORMULA; AKTIF; TINTER; KEMASAN")
    ap("GRUP_STASIUN", 2, "Golongan stasiun menurut dasar jam mesin", "Station group by machine-hour basis", "teks", "TEKS", "s", "PR-E3.1", cat="GILING (jam giling per batch); LAIN (jam mesin per unit dari log mesin)")
    blok_terima(S, ue={"landed": "mat"}, fr={"landed": "F2", "stok": "F6"}, satuan="kg")
    ap("LITER_BATCH", 5, "Liter teoretis per batch", "Theoretical litres per batch", "liter", "KUANTITAS", "p", "PR-E2.1", src="Kartu formula")
    ap("TAKARAN_BATCH", 5, "Kilogram bahan per batch formula", "Material kilograms per formula batch", "kg", "KUANTITAS", "p,m", "PR-E2.1; PR-E5.1", src="Kartu formula")
    fm("RESEP_FORMULA", 5, "Bahan formula per liter", "Formula material per litre", "kg/liter", "TARIF",
       f"{F}.TAKARAN_BATCH[p,m: {F}.KELOMPOK_BAHAN=FORMULA] / {F}.LITER_BATCH[p]", "p,m", "PR-E2.1; PR-E2.2",
       masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=FORMULA]", cat="Mengisi baris bahan formula selain bahan aktif, tinter, dan kemasan")
    ap("KELEBIHAN_AKTIF", 5, "Kelebihan bahan aktif terhadap spesifikasi", "Active ingredient overdose over specification", "%", "TARIF", "p", "PR-E5.2", src="Hasil uji bahan aktif")
    fm("RESEP_AKTIF", 5, "Bahan aktif per liter termasuk kelebihan", "Active ingredient per litre incl. overdose", "kg/liter", "TARIF",
       f"{F}.TAKARAN_BATCH[p,m: {F}.KELOMPOK_BAHAN=AKTIF] * (L1.0.SATU + {F}.KELEBIHAN_AKTIF[p]) / {F}.LITER_BATCH[p]", "p,m", "PR-E5.1; PR-E5.2",
       masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=AKTIF]")
    ap("TINTER_L", 5, "Tinter tambahan per liter", "Extra tinter per litre", "kg/liter", "TARIF", "p", "PR-E4.2", masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=TINTER]", src="Catatan koreksi warna")
    ap("KEMASAN_L", 5, "Kemasan per liter termasuk sisa", "Packaging per litre incl. waste", "unit/liter", "TARIF", "p", "PR-E6.4", masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=KEMASAN]", ue="pack", src="Catatan pengisian per ukuran")
    blok_pakai(S, tie="T5", ue="var")
    ap("JAM_GILING_BATCH", 2, "Jam giling per batch", "Grinding hours per batch", "jam", "KUANTITAS", "p", "PR-E3.1", src="Log mesin giling")
    ap("ULANG_GILING_PCT", 2, "Porsi jam giling ulang", "Regrind-hours share", "%", "TARIF", "p", "PR-E3.4", ue="reg", src="Catatan giling ulang")
    fm("JAM_MESIN_GILING", 2, "Jam mesin giling per liter", "Grinding machine hours per litre", "jam/unit", "TARIF",
       f"{F}.JAM_GILING_BATCH[p] * (L1.0.SATU + {F}.ULANG_GILING_PCT[p]) / {F}.LITER_BATCH[p]", "p", "PR-E3.1; PR-E3.4", masuk=f"{E}.JAM_MESIN_UNIT[p,s=dispersi dan penggilingan]")
    ap("JAM_MESIN_LAIN", 2, "Jam mesin per unit masuk di stasiun lain", "Machine hours per unit at other stations", "jam/unit", "TARIF", "p,s", "PR-E8.3", src="Log mesin")
    fm("JAM_MESIN_LAIN_EF", 2, "Jam mesin stasiun lain terpilih", "Selected machine hours at other stations", "jam/unit", "TARIF",
       f"{F}.JAM_MESIN_LAIN[p,s: {F}.GRUP_STASIUN=LAIN]", "p,s", "PR-E8.3", masuk=f"{E}.JAM_MESIN_UNIT[p,s: {F}.GRUP_STASIUN=LAIN]")
    ap("REWORK_L3", 5, "Porsi batch reject dipakai ulang sebagai bahan", "Rejected batch share reused as material", "%", "TARIF", "p", "PR-E7.4", masuk=f"{E}.REWORK_PCT", ue="reg", src="Catatan reproses")
    ap("REJECT_STASIUN", 6, "Reject dan susut volume per stasiun", "Reject and volume loss by station", "%", "TARIF", "p,s", "PR-E4.1; PR-E6.4; PR-E7.2", masuk=f"{E}.REJECT_PCT", src="Catatan reject dan sisa tangki")
    blok_kap(S, ue={"util": "cap"}, fr={})
    blok_jual(S, ue={"disc": "disc"})
    blok_afal(S, ue="reg", fr="F7")
    blok_jadi(S, fr={"fg": "F6", "bdp": "F6", "hapus": "F8"})
    blok_biaya(S, ue={"en": ""}, mesin=False)
    blok_selisih(S)
    blok_ue(S, ue={"harga": "asp", "biaya": "cogs", "bahan": "mat", "margin": "gm"},
            fr={"harga": "F1", "bahan": "F2", "upah": "F3", "energi": "F4", "ovh": "F4", "idle": "F5", "persed": "F6"}, u="liter")
    fm("VOL_LITER", 3, "Volume jual dalam liter", "Sales volume in litres", "liter", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C; PR-E6.5", ue="vol", fr="F1")
    fm("BAURAN_UKURAN", 3, "Bauran volume per SKU dan ukuran", "Volume mix by SKU and size", "%", "TARIF", f"{E}.VOL_JUAL_P[p] / JUMLAH_p({E}.VOL_JUAL_P[p])", "p", "PR-E6.5", ue="mixp")
    fm("PIGMEN_L", 6, "Titanium dioksida dan pigmen per liter", "Titanium dioxide and pigment per litre", "Rp/liter", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=titanium dioksida] + {E}.BIAYA_BAHAN[p,m=pigmen dan ekstender]) / {E}.VOL_PROD[p]", "p", "PR-E2.5", ue="tio2")
    fm("TINTER_U", 6, "Biaya tinter per liter", "Tinter cost per litre", "Rp/liter", "TARIF", f"{E}.BIAYA_BAHAN[p,m=tinter] / {E}.VOL_PROD[p]", "p", "PR-E4.2")
    fm("KEMASAN_U", 6, "Kemasan per liter", "Packaging per litre", "Rp/liter", "TARIF", f"{E}.BIAYA_BAHAN[p,m=kaleng dan kemasan] / {E}.VOL_PROD[p]", "p", "PR-E6.4", ue="pack")
    fm("JAM_MESIN_L", 2, "Jam mesin per liter hasil baik", "Machine hours per good litre", "jam/unit", "TARIF", f"{E}.JAM_MESIN_P[p] / {E}.VOL_PROD[p]", "p", "PR-E8.3", ue="mh")
    fm("SPREAD_KG", 6, "Selisih harga jual dan bahan per liter", "Unit spread over materials", "Rp/liter", "TARIF", f"{F}.HARGA_NETO_U[p] - {F}.BAHAN_U[p]", "p", "PR-E5.3")
    fm("OVH_JAM_MESIN", 4, "Overhead per jam mesin", "Overhead per machine hour", "Rp/jam", "TARIF", f"JUMLAH_p({E}.OVH_PRODUK[p]) / JUMLAH_s({E}.JAM_MESIN[s])", "-", "PR-E3.5; PR-E8.3", fr="F4")
    blok_tie_umum(S, t_biaya="T1", t_qty="T2", t_pdpt="T3", t_ovh="T4", u="liter")
    EKSTRA_ENG[KODE] = {"PR-E8.6": [f"{E}.VARIANS", f"{E}.COGM_KARTU", f"{E}.COGM_GL"]}
    LAIN_NONKEU[KODE] = {"PR-E3.2": "Nilai Hegman adalah hasil uji kehalusan, bukan data uang atau kuantitas; hasilnya memicu giling ulang yang dimodelkan di ULANG_GILING_PCT",
                         "PR-E6.1": "Hasil uji lab dan status lepas berupa keputusan lulus atau gagal; liter ditahan dimodelkan lewat langkah berikutnya",
                         "PR-E7.1": "Hasil uji mutu per batch berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas"}


# =========================================================================
# PRD-21 Tekstil dan garmen
# =========================================================================
def prd21():
    mulai("PRD-21")
    S = dict(dim_p="PR-E2.1", dim_s="PR-E2.1; PR-E3.1; PR-E4.1; PR-E5.1", dim_m="PR-E1.1", dim_c="R2C R-A", dim_j="PR-E4.1",
             terima="PR-E1.2", sj="PR-E1.1; PR-E1.2", mutu="PR-E1.3; PR-E1.5", harga="PR-E1.6", landed="PR-E1.6", stok="PR-E1.7",
             pakai="PR-E2.2", jadi="PR-E8.4", bdp="PR-E8.4", afal="PR-E7.5", normal="PR-E8.3", upah="PR-E3.1; PR-E8.1", mesin="PR-E8.3",
             energi="PR-E4.1; PR-E8.2", asp="R2C R-B; PR-E6.3", cogs="PR-E8.4", margin="PR-E8.4", mat="PR-E2.6", lab="PR-E3.6; PR-E8.1", en="PR-E8.2", ovh="PR-E8.3",
             kap="PR-E3.1", setup="PR-E3.3", util="PR-E3.3; PR-E8.3", selisih="PR-E8.6", cash="PR-E8.7",
             t_biaya="PR-E8.4", t_qty="PR-E7.6", t_pdpt="R2C R-G", t_ovh="PR-E8.3")
    blok_dimensi(S, "garmen FOB atasan; garmen FOB bawahan; garmen CMT; kain jadi; satuan unit adalah pcs untuk garmen dan meter untuk kain",
        "potong; jahit; washing dan finishing; tenun atau rajut; celup kain; uji dan kemas",
        "kain utama; benang; aksesori; zat warna dan kimia; karton dan kemasan",
        "pembeli merek FOB; pembeli CMT; distributor kain; ritel dan daring", "listrik; gas; uap")
    ap("GRUP_STASIUN", 2, "Golongan stasiun menurut dasar jam orang", "Station group by labour-hour basis", "teks", "TEKS", "s", "PR-E3.1", cat="JAHIT (SAM ÷ efisiensi lini); LAIN (jam orang per unit dari studi waktu)")
    blok_terima(S, ue={"landed": "fab"}, fr={"landed": "F2", "stok": "F6"})
    ap("METER_PCS_STD", 5, "Kain bersih per pcs menurut pola", "Net fabric per piece per pattern", "meter/pcs", "TARIF", "p", "PR-E2.1", src="Kartu BOM per style")
    ap("MARKER_EFF", 5, "Efisiensi marker", "Marker efficiency", "%", "TARIF", "p", "PR-E2.1", ue="cons", src="Laporan marker")
    fm("KONSUMSI_KAIN", 5, "Konsumsi kain per pcs menurut marker", "Fabric consumption per piece per marker", "meter/pcs", "TARIF",
       f"{F}.METER_PCS_STD[p] / {F}.MARKER_EFF[p]", "p", "PR-E2.1; PR-E2.6", masuk=f"{E}.RESEP[p,m=kain utama]", ue="cons", cat="Kosong untuk garmen CMT dan pabrik kain; kain CMT adalah titipan pembeli")
    ap("AKSESORI_PCS", 5, "Aksesori per pcs", "Trims per piece", "satuan/pcs", "TARIF", "p", "PR-E4.2", masuk=f"{E}.RESEP[p,m=aksesori]", ue="acc", src="Kartu aksesori")
    ap("PCS_PER_KARTON", 6, "Pcs per karton", "Pieces per carton", "pcs", "KUANTITAS", "p", "PR-E4.2", src="Spesifikasi packing")
    fm("KARTON_PER_PCS", 6, "Karton per pcs", "Cartons per piece", "karton/pcs", "TARIF", f"L1.0.SATU / {F}.PCS_PER_KARTON[p]", "p", "PR-E4.2", masuk=f"{E}.RESEP[p,m=karton dan kemasan]", ue="acc")
    ap("KIMIA_UNIT", 5, "Zat warna dan kimia per unit", "Dyes and chemicals per unit", "kg/unit", "TARIF", "p", "PR-E4.1; PR-E5.2", src="Resep washing dan celup")
    ap("ULANG_CELUP_PCT", 5, "Porsi celup ulang", "Re-dye share", "%", "TARIF", "p", "PR-E5.4", src="Catatan celup ulang")
    fm("RESEP_KIMIA", 5, "Zat warna dan kimia per unit termasuk celup ulang", "Dyes and chemicals per unit incl. re-dye", "kg/unit", "TARIF",
       f"{F}.KIMIA_UNIT[p] * (L1.0.SATU + {F}.ULANG_CELUP_PCT[p])", "p", "PR-E4.1; PR-E5.2; PR-E5.4", masuk=f"{E}.RESEP[p,m=zat warna dan kimia]", ue="wash")
    ap("BENANG_METER", 5, "Benang per meter kain greige", "Yarn per metre of greige fabric", "kg/meter", "TARIF", "p", "PR-E5.1", masuk=f"{E}.RESEP[p,m=benang]", src="Kartu tenun atau rajut")
    blok_pakai(S, tie="")
    ap("SAM_JAM", 2, "Standar menit kerja dalam jam per pcs", "Standard allowed minutes in hours per piece", "jam/pcs", "TARIF", "p", "PR-E3.1", src="Studi waktu per style")
    ap("EFISIENSI_LINI", 2, "Efisiensi lini jahit direncanakan", "Planned sewing-line efficiency", "%", "TARIF", "p", "PR-E3.2", ue="eff", src="Laporan efisiensi lini")
    fm("JAM_ORANG_JAHIT", 2, "Jam orang per pcs di jahit", "Labour hours per piece at sewing", "jam/unit", "TARIF", f"{F}.SAM_JAM[p] / {F}.EFISIENSI_LINI[p]", "p", "PR-E3.1; PR-E3.6",
       masuk=f"{E}.JAM_ORANG_UNIT[p,s=jahit]", ue="eff")
    ap("JAM_ORANG_LAIN", 2, "Jam orang per unit masuk di stasiun lain", "Labour hours per unit at other stations", "jam/unit", "TARIF", "p,s", "PR-E8.1", src="Studi waktu")
    fm("JAM_ORANG_LAIN_EF", 2, "Jam orang stasiun lain terpilih", "Selected labour hours at other stations", "jam/unit", "TARIF",
       f"{F}.JAM_ORANG_LAIN[p,s: {F}.GRUP_STASIUN=LAIN]", "p,s", "PR-E8.1", masuk=f"{E}.JAM_ORANG_UNIT[p,s: {F}.GRUP_STASIUN=LAIN]")
    ap("EFISIENSI_TARGET", 2, "Efisiensi lini target", "Target line efficiency", "%", "TARIF", "p", "PR-E3.1", src="Target produksi")
    fm("TARGET_JAM", 2, "Target pcs per jam lini", "Target pieces per line-hour", "pcs/jam", "TARIF",
       f"{E}.ORANG_PER_LINI[s=jahit] * {F}.EFISIENSI_TARGET[p] / {F}.SAM_JAM[p]", "p", "PR-E3.1")
    ak("PCS_JAM_AKTUAL", 2, "Pcs per jam aktual", "Actual pieces per hour", "pcs/jam", "TARIF", "p", "PR-E3.2", "Laporan output lini")
    ck("CEK_TARGET_JAM", 16, "Cek output per jam vs target", "Hourly output vs target check", "pcs/jam", f"{F}.PCS_JAM_AKTUAL[p] - {F}.TARGET_JAM[p]", "p", "PR-E3.2", cat="Hanya bulan AKTUAL")
    ak("METER_DIGELAR", 5, "Kain digelar aktual", "Actual fabric spread", "meter", "KUANTITAS", "p", "PR-E2.2", "Lembar gelar dan potong")
    ak("PCS_DIPOTONG", 6, "Pcs dipotong aktual", "Actual pieces cut", "unit", "KUANTITAS", "p", "PR-E2.2; PR-E2.3", "Kartu ikat")
    fm("METER_PCS_AKT", 5, "Kain per pcs aktual", "Actual fabric per piece", "meter/pcs", "TARIF", f"{F}.METER_DIGELAR[p] / {F}.PCS_DIPOTONG[p]", "p", "PR-E2.2")
    ck("CEK_KONSUMSI_KAIN", 16, "Cek kain per pcs aktual vs marker", "Actual vs marker fabric check", "meter/pcs", f"{F}.METER_PCS_AKT[p] - {F}.KONSUMSI_KAIN[p]", "p", "PR-E2.2")
    ck("CEK_POTONG_MODEL", 16, "Cek pcs dipotong model vs kartu ikat", "Pieces cut model vs bundle ticket check", "unit", f"{E}.INPUT_UNIT[p] - {F}.PCS_DIPOTONG[p]", "p", "PR-E2.3")
    ap("REJECT_STASIUN", 6, "Reject dan susut per stasiun", "Reject and loss by station", "%", "TARIF", "p,s", "PR-E3.2; PR-E5.2; PR-E7.2", masuk=f"{E}.REJECT_PCT", src="Catatan reject dan inspeksi")
    ap("REWORK_L3", 5, "Porsi pcs reject diperbaiki dan dipakai ulang", "Rejected pieces repaired and reused", "%", "TARIF", "p", "PR-E7.4", masuk=f"{E}.REWORK_PCT", src="Catatan perbaikan")
    ap("HARGA_FOB_CMT", 3, "Harga FOB atau ongkos jahit CMT per unit", "FOB price or CMT sewing fee per unit", "Rp/unit", "TARIF", "p,c", "R2C R-B", masuk=f"{E}.HARGA", ue="fob", fr="F1", src="Konfirmasi pesanan pembeli")
    ap("JATAH_KAIN", 3, "Jatah kain per pcs dari pembeli", "Buyer fabric allowance per piece", "meter/pcs", "TARIF", "p", "PR-E6.2", src="Kontrak CMT")
    ap("KONSUMSI_CMT", 3, "Konsumsi kain CMT per pcs", "CMT fabric consumption per piece", "meter/pcs", "TARIF", "p", "PR-E6.2", src="Laporan konsumsi")
    ap("HARGA_KAIN_PEMBELI", 3, "Harga kain yang ditagihkan pembeli", "Fabric price charged by buyer", "Rp/satuan", "TARIF", "p", "PR-E6.2", src="Kontrak CMT")
    fm("KLAIM_CMT", 3, "Klaim kelebihan konsumsi kain terhadap ongkos jahit", "Excess-consumption claim over sewing fee", "%", "TARIF",
       f"MAKS(L1.0.NOL, {F}.KONSUMSI_CMT[p] - {F}.JATAH_KAIN[p]) * {F}.HARGA_KAIN_PEMBELI[p] / {E}.HARGA_BP[p,c]", "p,c", "PR-E6.2; PR-E6.3", masuk=f"{E}.KLAIM_PCT")
    ak("TITIPAN_MASUK", 5, "Kain titipan pembeli diterima", "Buyer-supplied fabric received", "meter", "KUANTITAS", "p", "PR-E6.1", "Berita acara kain titipan", fr="F8")
    ak("TITIPAN_TERPAKAI", 5, "Kain titipan terpakai", "Buyer-supplied fabric used", "meter", "KUANTITAS", "p", "PR-E6.2", "Laporan konsumsi")
    ak("TITIPAN_SISA", 5, "Kain titipan sisa fisik", "Buyer-supplied fabric on hand", "meter", "KUANTITAS", "p", "PR-E6.1", "Stock opname kain titipan")
    ck("CEK_TITIPAN", 16, "Cek kain titipan masuk, terpakai, dan sisa", "Buyer-supplied fabric balance check", "meter",
       f"{F}.TITIPAN_MASUK[p] - {F}.TITIPAN_TERPAKAI[p] - {F}.TITIPAN_SISA[p]", "p", "PR-E6.1; PR-E6.2", cat="Kain titipan tidak masuk persediaan; hanya diungkap")
    blok_kap(S, ue={"util": "cap"}, fr={})
    blok_jual(S, ue={})
    blok_afal(S, ue="", fr="F7")
    blok_jadi(S, fr={"fg": "F6", "bdp": "F6"})
    blok_biaya(S, ue={"en": ""}, jam_orang=False)
    blok_selisih(S)
    blok_ue(S, ue={"harga": "asp", "biaya": "cogs", "margin": "gm", "upah": "lab", "ovh": "oh"},
            fr={"harga": "F1", "bahan": "F2", "upah": "F3", "energi": "F4", "ovh": "F4", "idle": "F5", "persed": "F6"}, u="pcs")
    fm("VOL_PCS", 3, "Volume jual", "Sales volume", "unit", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C", ue="vol", fr="F1")
    fm("BAURAN_STYLE", 3, "Bauran volume per style", "Volume mix by style", "%", "TARIF", f"{E}.VOL_JUAL_P[p] / JUMLAH_p({E}.VOL_JUAL_P[p])", "p", "R2C R-C", ue="sty")
    fm("KAIN_U", 6, "Kain per pcs", "Fabric per piece", "Rp/unit", "TARIF", f"{E}.BIAYA_BAHAN[p,m=kain utama] / {E}.VOL_PROD[p]", "p", "PR-E2.6", ue="fab")
    fm("AKSESORI_U", 6, "Aksesori dan karton per pcs", "Trims and cartons per piece", "Rp/unit", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=aksesori] + {E}.BIAYA_BAHAN[p,m=karton dan kemasan]) / {E}.VOL_PROD[p]", "p", "PR-E4.2", ue="acc")
    fm("WASH_U", 6, "Washing dan celup per unit", "Washing and dyeing per unit", "Rp/unit", "TARIF", f"{E}.BIAYA_BAHAN[p,m=zat warna dan kimia] / {E}.VOL_PROD[p]", "p", "PR-E4.1; PR-E5.2", ue="wash")
    ak("PCS_POTONG_T5", 16, "Pcs dipotong untuk rekonsiliasi lot", "Pieces cut for lot reconciliation", "unit", "KUANTITAS", "p", "PR-E2.3", "Kartu ikat")
    ak("PCS_JAHIT_BAIK", 16, "Pcs jahit baik", "Good sewn pieces", "unit", "KUANTITAS", "p", "PR-E3.2", "Laporan output lini")
    ak("PCS_REJECT_JAHIT", 16, "Pcs reject jahit", "Sewing reject pieces", "unit", "KUANTITAS", "p", "PR-E3.2", "Catatan reject")
    ak("PCS_BELUM_SELESAI", 16, "Pcs belum selesai di lini", "Unfinished pieces on line", "unit", "KUANTITAS", "p", "PR-E3.2", "Hitung fisik lini")
    ck("CEK_LOT_POTONG", 16, "Cek pcs dipotong vs jahit baik, reject, dan belum selesai", "Cut vs sewn, rejected and unfinished check", "unit",
       f"{F}.PCS_POTONG_T5[p] - {F}.PCS_JAHIT_BAIK[p] - {F}.PCS_REJECT_JAHIT[p] - {F}.PCS_BELUM_SELESAI[p]", "p", "PR-E2.3; PR-E3.2", tie="T5")
    ak("PCS_SIAP_INSPEKSI", 16, "Pcs siap inspeksi setelah finishing", "Pieces ready for inspection after finishing", "unit", "KUANTITAS", "p", "PR-E4.3", "Kartu ikat finishing")
    ak("REJECT_FINISHING", 16, "Pcs reject di finishing", "Finishing reject pieces", "unit", "KUANTITAS", "p", "PR-E4.3", "Catatan reject finishing")
    ck("CEK_FINISHING", 16, "Cek pcs jahit baik vs siap inspeksi dan reject finishing", "Sewn vs finished and rejected pieces check", "unit",
       f"{F}.PCS_JAHIT_BAIK[p] - {F}.PCS_SIAP_INSPEKSI[p] - {F}.REJECT_FINISHING[p]", "p", "PR-E4.3")
    fm("BIAYA_KAIN_M", 6, "Biaya kain jadi per meter", "Finished fabric cost per metre", "Rp/unit", "TARIF",
       f"(JUMLAH_m({E}.BIAYA_BAHAN[p,m]) + {E}.ENERGI[p] + {E}.OVH_PRODUK[p]) / {E}.VOL_PROD[p]", "p", "PR-E5.5", fr="F6")
    blok_tie_umum(S, t_biaya="T1", t_qty="T2", t_pdpt="T3", t_ovh="T4", u="pcs")
    EKSTRA_ENG[KODE] = {"PR-E8.6": [f"{E}.VARIANS", f"{E}.COGM_KARTU", f"{E}.COGM_GL"]}
    LAIN_NONKEU[KODE] = {"PR-E7.1": "Hasil uji mutu per batch berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas"}


# =========================================================================
# PRD-22 Suku cadang dan ban
# =========================================================================
def prd22():
    mulai("PRD-22")
    S = dict(dim_p="PR-E1.1", dim_s="PR-E3.2; PR-E4.3; PR-E5.1; PR-E6.1; PR-E7.1", dim_m="PR-E1.2", dim_c="R2C R-A", dim_j="PR-E5.2",
             terima="PR-E2.1", sj="PR-E2.1", mutu="PR-E2.2", harga="PR-E2.1", landed="PR-E2.1", stok="PR-E2.5",
             pakai="PR-E1.2; PR-E2.5", jadi="PR-E8.2", bdp="PR-E3.6; PR-E4.5; PR-E6.6", afal="PR-E6.6; PR-E7.4", normal="PR-E5.4; PR-E8.3",
             upah="PR-E8.3", mesin="PR-E1.5; PR-E4.3; PR-E5.2; PR-E6.2", energi="PR-E3.2; PR-E5.2", asp="R2C R-B; PR-E8.4", cogs="PR-E8.3; PR-E8.4",
             margin="PR-E8.4", mat="PR-E2.5; PR-E3.6", lab="PR-E8.3", en="PR-E5.2", ovh="PR-E5.4; PR-E8.3", kap="PR-E5.1", setup="PR-E6.1",
             util="PR-E5.2; PR-E1.5", selisih="PR-E2.5", cash="PR-E8.3", t_biaya="PR-E8.3", t_qty="PR-E5.3; PR-E8.2", t_pdpt="R2C R-G", t_ovh="PR-E5.4")
    blok_dimensi(S, "komponen logam; ban baru; ban vulkanisir; satuan unit adalah pcs",
        "mixing compound; komponen dan building; curing; stamping dan machining; pelapisan; inspeksi dan kemas",
        "baja coil; karet dan polimer; bahan kimia karet; kain ban dan bead; cat dan pelapis; jasa subkon; kemasan",
        "OEM; aftermarket dan distributor; ekspor; daring", "listrik; uap; gas", grup="BOM; LAIN")
    blok_terima(S, ue={"landed": ""}, fr={"landed": "F2", "stok": "F6"})
    ap("KOEFISIEN_BOM", 5, "Koefisien BOM per pcs", "BOM coefficient per piece", "satuan/pcs", "TARIF", "p,m", "PR-E1.2; PR-E3.1; PR-E4.1; PR-E4.2", src="BOM per part number")
    fm("RESEP_BOM", 5, "Resep BOM per pcs", "BOM recipe per piece", "satuan/pcs", "TARIF", f"{F}.KOEFISIEN_BOM[p,m: {F}.KELOMPOK_BAHAN=BOM]", "p,m", "PR-E1.2; PR-E4.1",
       masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=BOM]", cat="Koefisien BOM bahan utama; scrap standar masuk lewat selisih pemakaian")
    ap("PELAPIS_PCS", 5, "Cat dan pelapis per pcs", "Paint and coating per piece", "satuan/pcs", "TARIF", "p", "PR-E6.4", masuk=f"{E}.RESEP[p,m=cat dan pelapis]", src="Catatan pelapisan")
    ap("SUBKON_PCS", 5, "Jasa subkon per pcs", "Subcontract service per piece", "satuan/pcs", "TARIF", "p", "PR-E1.4; PR-E6.5", masuk=f"{E}.RESEP[p,m=jasa subkon]", fr="F5", cat="Jasa luar diperlakukan sebagai bahan jasa pada BOM karena engine ini belum punya jalur jasa luar; kandidat naik lapis: jalur jasa luar di engine agar tidak lewat persediaan bahan")
    ap("KEMASAN_PCS", 5, "Kemasan per pcs", "Packaging per piece", "satuan/pcs", "TARIF", "p", "PR-E8.1", masuk=f"{E}.RESEP[p,m=kemasan]", src="Catatan pengemasan")
    blok_pakai(S, tie="T3", ue="bom")
    ak("OPNAME_AKHIR", 16, "Stok bahan akhir menurut opname", "Closing material stock per count", "satuan", "KUANTITAS", "m", "PR-E2.5", "Berita acara stock opname")
    ck("CEK_KESEIMBANGAN_BAHAN", 16, "Cek saldo awal plus terima dikurangi keluar vs opname", "Material balance check", "satuan",
       f"AWAL({E}.STOK_UNIT[m]) + {F}.TERIMA_AKTUAL[m] - {F}.PAKAI_AKTUAL[m] - {F}.OPNAME_AKHIR[m]", "m", "PR-E2.1; PR-E2.5", tie="T2", cat="Hanya bulan AKTUAL; selisih berarti susut atau pemakaian tidak tercatat")
    ap("REJECT_STASIUN", 6, "Reject dan scrap per stasiun", "Reject and scrap by station", "%", "TARIF", "p,s", "PR-E3.2; PR-E4.4; PR-E6.1; PR-E7.1", masuk=f"{E}.REJECT_PCT", src="Catatan reject")
    ap("REWORK_L3", 5, "Porsi scrap dan rework dipakai ulang", "Scrap and rework reused share", "%", "TARIF", "p", "PR-E3.5; PR-E7.3; PR-E7.4", masuk=f"{E}.REWORK_PCT", src="Catatan re-mill dan rework")
    ak("SUBKON_KIRIM", 6, "Pcs dikirim ke subkon", "Pieces sent to subcontractor", "unit", "KUANTITAS", "p", "PR-E6.5", "Surat jalan subkon")
    ak("SUBKON_TERIMA", 6, "Pcs diterima kembali dari subkon", "Pieces received from subcontractor", "unit", "KUANTITAS", "p", "PR-E6.5", "Penerimaan barang subkon")
    ak("SUBKON_REJECT", 6, "Pcs ditolak dari subkon", "Pieces rejected from subcontractor", "unit", "KUANTITAS", "p", "PR-E6.5", "Berita acara penolakan subkon")
    ck("CEK_SUBKON", 16, "Cek pcs subkon kirim vs terima dan tolak", "Subcontract pieces balance check", "unit",
       f"{F}.SUBKON_KIRIM[p] - {F}.SUBKON_TERIMA[p] - {F}.SUBKON_REJECT[p]", "p", "PR-E6.5")
    ap("HARGA_KONVERSI", 3, "Premi konversi per pcs di atas bahan", "Conversion premium per piece", "Rp/unit", "TARIF", "p", "R2C R-B", src="Daftar harga")
    ap("PASS_THROUGH", 3, "Porsi perubahan harga bahan diteruskan ke harga jual", "Material price pass-through share", "%", "TARIF", "p", "R2C R-B", src="Klausul harga kontrak")
    fm("HARGA_JUAL_BAHAN", 3, "Harga jual daftar terikat harga bahan", "Material-linked list price", "Rp/unit", "TARIF",
       f"{F}.HARGA_KONVERSI[p] + {F}.PASS_THROUGH[p] * JUMLAH_m({E}.RESEP[p,m] * {E}.HARGA_BAHAN[m])", "p", "R2C R-B", masuk=f"{E}.HARGA", ue="pt", fr="F1")
    blok_kap(S, ue={}, fr={})
    blok_jual(S, ue={})
    blok_afal(S, ue="", fr="F9")
    blok_jadi(S, fr={"fg": "F8", "bdp": "F7"})
    blok_biaya(S, ue={"en": "en"})
    blok_selisih(S)
    blok_ue(S, ue={"harga": "asp", "biaya": "cogs", "bahan": "mat", "upah": "lab", "ovh": "oh", "margin": "gm", "persed": "inv"},
            fr={"harga": "F1", "bahan": "F2", "upah": "F3", "energi": "F4", "ovh": "F4"}, u="pcs")
    fm("VOL_PCS", 3, "Volume jual per part", "Sales volume by part", "unit", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C; PR-E1.1", fr="F1")
    fm("BAURAN_KANAL", 3, "Bauran volume OEM dan aftermarket", "OEM and aftermarket volume mix", "%", "TARIF",
       f"JUMLAH_p({E}.VOL_JUAL_BP[p,c]) / JUMLAH_p({E}.VOL_JUAL_P[p])", "c", "R2C R-C", ue="mix")
    fm("YIELD_BAHAN", 6, "Yield bahan dari input ke hasil baik", "Material yield from input to good output", "%", "TARIF", f"{E}.VOL_PROD[p] / {E}.INPUT_UNIT[p]", "p", "PR-E6.1", ue="yld")
    fm("FPY", 6, "First pass yield di inspeksi", "First pass yield at inspection", "%", "TARIF", f"L1.0.SATU - {E}.REJECT_PCT[p,s=inspeksi dan kemas]", "p", "PR-E7.1")
    fm("COPQ_U", 6, "Biaya mutu per pcs", "Cost of poor quality per piece", "Rp/unit", "TARIF",
       f"({E}.AFKIR[p] + ({E}.INPUT_UNIT[p] - {E}.VOL_PROD[p]) * {E}.HPP_UNIT[p] - {E}.PDPT_GRADE2[p]) / {E}.VOL_PROD[p]", "p", "PR-E7.3; PR-E7.5", ue="copq",
       cat="Scrap dan penghapusan dikurangi penjualan afal, dibagi hasil baik")
    fm("OUTPUT_JAM_BUILDING", 2, "Output per jam mesin building", "Building machine output per hour", "unit/jam", "TARIF",
       f"JUMLAH_p({E}.OUTPUT_STASIUN[p,s=komponen dan building]) / {E}.JAM_MESIN[s=komponen dan building]", "-", "PR-E4.3")
    fm("UTIL_PRESS", 2, "Utilisasi press curing", "Curing press utilisation", "%", "TARIF", f"{E}.UTILISASI[s=curing]", "-", "PR-E5.2", ue="util")
    fm("OVH_BAN_MATANG", 4, "Overhead per unit hasil curing", "Overhead per cured unit", "Rp/unit", "TARIF", f"JUMLAH_p({E}.OVH_PRODUK[p]) / JUMLAH_p({E}.VOL_PROD[p])", "-", "PR-E5.4", fr="F4")
    ak("JAM_JALAN", 2, "Jam press jalan", "Press run hours", "jam", "KUANTITAS", "s", "PR-E5.2", "Log press")
    ak("JAM_HENTI", 2, "Jam press berhenti", "Press stop hours", "jam", "KUANTITAS", "s", "PR-E5.2", "Log press")
    ck("CEK_JAM_PRESS", 16, "Cek jam tercatat vs jam kerja kotor", "Recorded hours vs gross hours check", "jam",
       f"{F}.JAM_JALAN[s] + {F}.JAM_HENTI[s] - L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.LINI[s]", "s", "PR-E5.2", tie="T4", cat="Jam hilang berarti overhead tidak terserap")
    blok_tie_umum(S, t_biaya="T1", t_qty="-", t_pdpt="-", t_ovh="-", u="pcs")
    EKSTRA_ENG[KODE] = {}
    LAIN_NONKEU[KODE] = {"PR-E3.3": "Hasil uji compound per batch berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas"}


# =========================================================================
# PRD-23 Peralatan listrik
# =========================================================================
def prd23():
    mulai("PRD-23")
    S = dict(dim_p="PR-E1.1", dim_s="PR-E3.1; PR-E4.2; PR-E5.1; PR-E6.1; PR-E7.1", dim_m="PR-E2.1", dim_c="R2C R-A", dim_j="PR-E3.2",
             terima="PR-E2.1", sj="PR-E2.1", mutu="PR-E2.2", harga="PR-E2.3", landed="PR-E2.3", stok="PR-E2.3",
             pakai="PR-E2.3", jadi="PR-E8.1", bdp="PR-E3.4; PR-E4.5; PR-E6.3", afal="PR-E3.4; PR-E5.3", normal="PR-E8.2", upah="PR-E7.1; PR-E8.2",
             mesin="PR-E1.5; PR-E3.1; PR-E6.1", energi="PR-E3.2; PR-E8.2", asp="R2C R-B; PR-E8.3", cogs="PR-E8.2", margin="PR-E8.3", mat="PR-E1.2; PR-E2.3",
             lab="PR-E7.1; PR-E8.2", en="PR-E3.2", ovh="PR-E8.2", kap="PR-E4.2", setup="PR-E3.1", util="PR-E1.5; PR-E4.2", selisih="PR-E1.4", cash="PR-E8.2",
             t_biaya="PR-E8.2", t_qty="PR-E5.4", t_pdpt="R2C R-G", t_ovh="PR-E8.2")
    blok_dimensi(S, "kabel instalasi; kabel daya; panel listrik; lampu dan perlengkapan; satuan unit adalah meter untuk kabel dan unit untuk panel dan lampu",
        "drawing dan annealing; stranding dan ekstrusi; uji dan rilis kabel; fabrikasi box panel; perakitan dan FAT panel; perakitan lampu",
        "rod tembaga; compound insulasi dan selubung; komponen panel; pelat baja; cat; komponen lampu; kemasan dan drum",
        "distributor listrik; kontraktor dan proyek; pabrik pengguna; daring", "listrik; gas")
    ap("GRUP_STASIUN", 2, "Golongan stasiun menurut dasar jam orang", "Station group by labour-hour basis", "teks", "TEKS", "s", "PR-E7.1", cat="PANEL (jam teknisi per panel); LAIN (jam orang per unit dari studi waktu)")
    blok_terima(S, ue={"landed": ""}, fr={"landed": "F3", "stok": "F6"}, satuan="kg")
    ap("KG_TEMBAGA_M", 5, "Tembaga per unit kabel", "Copper per cable unit", "kg/unit", "TARIF", "p", "PR-E4.1", masuk=f"{E}.RESEP[p,m=rod tembaga]", src="Spesifikasi kabel")
    ap("KG_COMPOUND_M", 5, "Compound per unit kabel", "Compound per cable unit", "kg/unit", "TARIF", "p", "PR-E4.2", masuk=f"{E}.RESEP[p,m=compound insulasi dan selubung]", ue="cmp", src="Spesifikasi kabel")
    ap("QTY_KOMPONEN", 5, "Komponen per panel menurut BOM", "Components per panel per BOM", "satuan/unit", "TARIF", "p", "PR-E1.2", src="Daftar komponen panel")
    ap("KOMPONEN_TAMBAHAN", 5, "Komponen tambahan di luar BOM", "Extra components outside BOM", "satuan/unit", "TARIF", "p", "PR-E7.2", ue="ext", src="Catatan komponen tambahan")
    fm("RESEP_KOMPONEN", 5, "Komponen per unit termasuk tambahan", "Components per unit incl. extras", "satuan/unit", "TARIF",
       f"{F}.QTY_KOMPONEN[p] + {F}.KOMPONEN_TAMBAHAN[p]", "p", "PR-E1.2; PR-E7.2", masuk=f"{E}.RESEP[p,m=komponen panel]", ue="ext")
    ap("PELAT_UNIT", 5, "Pelat baja per box panel", "Steel plate per panel box", "kg/unit", "TARIF", "p", "PR-E6.1", masuk=f"{E}.RESEP[p,m=pelat baja]", src="Gambar kerja box")
    ap("CAT_UNIT", 5, "Cat per unit", "Paint per unit", "kg/unit", "TARIF", "p", "PR-E6.2", masuk=f"{E}.RESEP[p,m=cat]", src="Catatan pengecatan")
    ap("KOMPONEN_LAMPU", 5, "Komponen lampu per unit", "Lamp components per unit", "satuan/unit", "TARIF", "p", "PR-E1.2", masuk=f"{E}.RESEP[p,m=komponen lampu]", src="BOM lampu")
    ap("PANJANG_DRUM", 5, "Panjang kabel per drum", "Cable length per drum", "unit/drum", "KUANTITAS", "p", "PR-E4.5", src="Kartu drum")
    fm("DRUM_PER_UNIT", 5, "Drum dan kemasan per unit", "Drum and packing per unit", "satuan/unit", "TARIF", f"L1.0.SATU / {F}.PANJANG_DRUM[p]", "p", "PR-E4.5; PR-E8.1", masuk=f"{E}.RESEP[p,m=kemasan dan drum]")
    blok_pakai(S, tie="", ue="")
    ap("REJECT_STASIUN", 6, "Reject, scrap, dan panjang hilang per stasiun", "Reject, scrap and lost length by station", "%", "TARIF", "p,s", "PR-E3.1; PR-E4.2; PR-E4.4; PR-E5.3; PR-E6.1", masuk=f"{E}.REJECT_PCT", ue="su", src="Catatan scrap start-up dan uji")
    ap("REWORK_L3", 5, "Porsi scrap dikembalikan ke proses", "Scrap returned to process share", "%", "TARIF", "p", "PR-E3.4; PR-E7.5", masuk=f"{E}.REWORK_PCT", src="Catatan scrap dan perbaikan")
    ap("JAM_TEKNISI", 9, "Jam teknisi per panel", "Technician hours per panel", "jam/unit", "TARIF", "p", "PR-E7.1", ue="hrs", src="Kartu jam pesanan")
    ap("JAM_PERBAIKAN", 9, "Jam perbaikan setelah FAT", "Rework hours after FAT", "jam/unit", "TARIF", "p", "PR-E7.5", src="Daftar punch list")
    fm("JAM_ORANG_PANEL", 9, "Jam orang per unit di perakitan panel", "Labour hours per unit at panel assembly", "jam/unit", "TARIF", f"{F}.JAM_TEKNISI[p] + {F}.JAM_PERBAIKAN[p]", "p", "PR-E7.1; PR-E7.5",
       masuk=f"{E}.JAM_ORANG_UNIT[p,s=perakitan dan FAT panel]", ue="hrs")
    ap("JAM_ESTIMASI", 9, "Jam teknisi per panel menurut estimasi", "Estimated technician hours per panel", "jam/unit", "TARIF", "p", "PR-E7.1", src="Estimasi pesanan")
    ck("CEK_JAM_ESTIMASI", 16, "Cek jam teknisi vs estimasi", "Technician hours vs estimate check", "jam/unit", f"{F}.JAM_TEKNISI[p] - {F}.JAM_ESTIMASI[p]", "p", "PR-E7.1")
    ap("JAM_ORANG_LAIN", 9, "Jam orang per unit masuk di stasiun lain", "Labour hours per unit at other stations", "jam/unit", "TARIF", "p,s", "PR-E8.2", src="Studi waktu")
    fm("JAM_ORANG_LAIN_EF", 9, "Jam orang stasiun lain terpilih", "Selected labour hours at other stations", "jam/unit", "TARIF",
       f"{F}.JAM_ORANG_LAIN[p,s: {F}.GRUP_STASIUN=LAIN]", "p,s", "PR-E8.2", masuk=f"{E}.JAM_ORANG_UNIT[p,s: {F}.GRUP_STASIUN=LAIN]")
    ap("HARGA_ACUAN_TEMBAGA", 3, "Harga acuan tembaga", "Copper reference price", "Rp/kg", "TARIF", "-", "PR-E1.4", src="Indeks harga logam")
    ap("HARGA_KONVERSI", 3, "Premi konversi atau nilai kontrak per unit di luar tembaga", "Conversion premium or contract value excluding copper", "Rp/unit", "TARIF", "p", "R2C R-B", src="Daftar harga atau kontrak")
    fm("HARGA_JUAL_TEMBAGA", 3, "Harga jual daftar terikat harga tembaga", "Copper-linked list price", "Rp/unit", "TARIF",
       f"{F}.HARGA_KONVERSI[p] + {F}.KG_TEMBAGA_M[p] * {F}.HARGA_ACUAN_TEMBAGA", "p", "R2C R-B; PR-E8.3", masuk=f"{E}.HARGA", ue="asp")
    blok_kap(S, ue={}, fr={})
    blok_jual(S, ue={})
    blok_afal(S, ue="", fr="F9")
    blok_jadi(S, fr={"fg": "F8", "bdp": "F7"})
    blok_biaya(S, ue={"en": ""}, jam_orang=False)
    blok_selisih(S)
    blok_ue(S, ue={"biaya": "", "margin": "gm", "persed": "wc"}, fr={"bahan": "F3", "upah": "F4", "energi": "F5", "ovh": "F5"}, u="unit")
    fm("NILAI_TEMBAGA_M", 6, "Nilai tembaga per unit kabel", "Copper value per cable unit", "Rp/unit", "TARIF", f"{E}.RESEP[p,m=rod tembaga] * {E}.HARGA_RATA[m=rod tembaga]", "p", "PR-E8.2", ue="cu")
    fm("PREMI_KONVERSI", 3, "Premi konversi per unit (harga bersih dikurangi tembaga)", "Conversion premium per unit", "Rp/unit", "TARIF", f"{E}.HARGA_NETO[p] - {F}.NILAI_TEMBAGA_M[p]", "p", "PR-E8.3", ue="prem")
    fm("SELISIH_WAKTU_CU", 6, "Selisih waktu harga tembaga per unit", "Copper price timing difference per unit", "Rp/unit", "TARIF",
       f"({E}.HARGA_BAHAN[m=rod tembaga] - {E}.HARGA_RATA[m=rod tembaga]) * {E}.RESEP[p,m=rod tembaga]", "p", "PR-E1.4", ue="cul")
    fm("YIELD_TEMBAGA", 6, "Yield tembaga di drawing", "Copper yield at drawing", "%", "TARIF",
       f"{E}.OUTPUT_STASIUN[p,s=drawing dan annealing] / {E}.INPUT_STASIUN[p,s=drawing dan annealing]", "p", "PR-E3.1", ue="cuy")
    fm("KONVERSI_UNIT", 6, "Biaya konversi per unit", "Conversion cost per unit", "Rp/unit", "TARIF", f"({E}.UPAH_PRODUK[p] + {E}.ENERGI[p] + {E}.OVH_PRODUK[p]) / {E}.VOL_PROD[p]", "p", "PR-E8.2", ue="conv")
    fm("UTIL_EKSTRUDER", 2, "Utilisasi stasiun stranding dan ekstrusi", "Stranding and extrusion utilisation", "%", "TARIF", f"{E}.UTILISASI[s=stranding dan ekstrusi]", "-", "PR-E1.5; PR-E4.2", ue="ut")
    fm("MARGIN_PANEL", 6, "Margin per unit panel", "Margin per panel unit", "Rp/unit", "TARIF", f"{E}.MARGIN_UNIT[p=panel listrik]", "-", "PR-E7.6", ue="pnl")
    fm("BIAYA_BOX", 6, "Biaya box per unit panel", "Box cost per panel unit", "Rp/unit", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=pelat baja] + {E}.BIAYA_BAHAN[p,m=cat]) / {E}.VOL_PROD[p]", "p", "PR-E6.3")
    fm("HARGA_LOT_TERPAKAI", 5, "Harga rata-rata lot terpakai", "Average lot price consumed", "Rp/satuan", "TARIF", f"{E}.HARGA_RATA[m]", "m", "PR-E2.3")
    fm("VOL_UNIT", 3, "Volume jual per tipe", "Sales volume by type", "unit", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C; PR-E1.1")
    fm("PDPT_KABEL", 3, "Pendapatan kabel", "Cable revenue", "Rp", "SUBTOTAL",
       f"JUMLAH_c({E}.PDPT_NETO[p=kabel instalasi,c]) + JUMLAH_c({E}.PDPT_NETO[p=kabel daya,c])", "-", "R2C R-G; PR-E8.1", fr="F1", fsli="Pendapatan")
    fm("PDPT_PANEL", 3, "Pendapatan panel menurut nilai kontrak", "Panel revenue per contract value", "Rp", "SUBTOTAL", f"JUMLAH_c({E}.PDPT_NETO[p=panel listrik,c])", "-", "R2C R-G; PR-E7.6", fr="F2", fsli="Pendapatan")
    ak("KOMPONEN_KURANG", 5, "Komponen kurang menurut daftar pesanan", "Components short per order list", "satuan", "KUANTITAS", "m", "PR-E2.4", "Daftar kekurangan komponen")
    ck("CEK_KEKURANGAN", 16, "Cek kebutuhan komponen dikurangi stok dan terima vs daftar kurang", "Component shortage check", "satuan",
       f"{E}.PAKAI_M[m] - AWAL({E}.STOK_UNIT[m]) - {F}.TERIMA_AKTUAL[m] - {F}.KOMPONEN_KURANG[m]", "m", "PR-E2.4", cat="Hanya bulan AKTUAL; kekurangan menunda penyelesaian dan termin")
    # tie khusus
    ak("KG_ROD_KELUAR", 16, "Rod tembaga keluar gudang", "Copper rod issued from warehouse", "kg", "KUANTITAS", "-", "PR-E3.1", "Kartu stok gudang")
    ak("KG_DI_KABEL", 16, "Tembaga di dalam kabel jadi", "Copper in finished cable", "kg", "KUANTITAS", "-", "PR-E3.1; PR-E4.1", "Laporan produksi kabel")
    ak("KG_SCRAP_CU", 16, "Scrap tembaga", "Copper scrap", "kg", "KUANTITAS", "-", "PR-E3.4", "Timbangan scrap")
    ak("KG_SUSUT_CU", 16, "Susut tembaga", "Copper loss", "kg", "KUANTITAS", "-", "PR-E3.4", "Perhitungan neraca massa")
    ck("CEK_TEMBAGA", 16, "Cek keseimbangan tembaga", "Copper balance check", "kg", f"{F}.KG_ROD_KELUAR - {F}.KG_DI_KABEL - {F}.KG_SCRAP_CU - {F}.KG_SUSUT_CU", "-", "PR-E3.1; PR-E3.4", tie="T1", cat="Selisih berarti tembaga hilang")
    ak("BIAYA_PESANAN_SERAH", 16, "Biaya pesanan panel yang diserahterimakan", "Cost of handed-over panel orders", "Rp", "ARUS", "-", "PR-E7.6", "Kartu biaya pesanan", akun="PERS_JADI", fsli="Persediaan barang jadi",
       cat="Cermin masuknya biaya pesanan panel ke persediaan barang jadi")
    ck("CEK_PESANAN_PANEL", 16, "Cek biaya pesanan vs mutasi barang jadi panel", "Panel order cost vs movement check", "Rp",
       f"{E}.BIAYA_SELESAI[p=panel listrik] - {F}.BIAYA_PESANAN_SERAH", "-", "PR-E7.6", tie="T2", cat="Pesanan tanpa biaya berarti biaya belum terbebankan")
    ak("M_KELUAR_EXTRUDER", 16, "Meter keluar dari ekstrusi", "Metres out of extrusion", "unit", "KUANTITAS", "p", "PR-E4.4", "Penghitung meter")
    ak("M_DIRILIS", 16, "Meter dirilis", "Metres released", "unit", "KUANTITAS", "p", "PR-E5.4", "Sertifikat rilis")
    ak("M_GRADE_B", 16, "Meter grade B", "Grade B metres", "unit", "KUANTITAS", "p", "PR-E5.3", "Catatan uji rutin")
    ak("M_DIPOTONG", 16, "Meter dipotong", "Metres cut off", "unit", "KUANTITAS", "p", "PR-E4.4", "Catatan potong drum")
    ck("CEK_METER", 16, "Cek meter dirilis vs diproduksi", "Metres released vs produced check", "unit",
       f"{F}.M_KELUAR_EXTRUDER[p] - {F}.M_DIRILIS[p] - {F}.M_GRADE_B[p] - {F}.M_DIPOTONG[p]", "p", "PR-E4.4; PR-E5.4", tie="T3", cat="Selisih berarti panjang hilang tak tercatat")
    blok_tie_umum(S, t_biaya="-", t_qty="-", t_pdpt="-", t_ovh="-", u="unit")
    EKSTRA_ENG[KODE] = {}
    LAIN_NONKEU[KODE] = {"PR-E2.2": "Hasil uji per lot berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas",
                         "PR-E3.3": "Hasil uji per spool berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas",
                         "PR-E5.1": "Hasil uji per drum berupa status lulus atau gagal; meter gagal dimodelkan di langkah berikutnya",
                         "PR-E7.3": "Hasil FAT dan punch list berupa status; jam perbaikan dimodelkan di PR-E7.5"}


# =========================================================================
# PRD-24 Alat kesehatan
# =========================================================================
def prd24():
    mulai("PRD-24")
    S = dict(dim_p="PR-E1.1", dim_s="PR-E3.1; PR-E4.1; PR-E5.1; PR-E6.1; PR-E7.1; PR-E8.1", dim_m="PR-E2.1", dim_c="R2C R-A", dim_j="PR-E4.2",
             terima="PR-E2.1", sj="PR-E2.1", mutu="PR-E2.2", harga="PR-E2.1", landed="PR-E2.1", stok="PR-E2.1",
             pakai="PR-E2.5; PR-E3.4", jadi="PR-E8.2", bdp="PR-E6.4", hapus="PR-E7.3", afal="PR-E7.3", normal="PR-E8.3", upah="PR-E8.3",
             mesin="PR-E1.5; PR-E4.3; PR-E5.1", energi="PR-E4.2", asp="R2C R-B; PR-E8.4", cogs="PR-E8.3", margin="PR-E8.4", mat="PR-E2.5; PR-E3.5",
             lab="PR-E8.3", en="PR-E4.2", ovh="PR-E8.3; PR-E4.4", kap="PR-E4.1", setup="PR-E4.1", util="PR-E4.1; PR-E1.5", selisih="PR-E2.5", cash="PR-E8.3",
             t_biaya="PR-E8.3", t_qty="PR-E7.1", t_pdpt="R2C R-G", t_ovh="PR-E8.3")
    blok_dimensi(S, "sarung tangan; masker medis; kasa dan perban; produk steril; satuan unit adalah box",
        "compounding; lini celup; perakitan masker; potong dan lipat kasa; sterilisasi; inspeksi dan kemas",
        "lateks atau nitril; bahan kimia compound; non-woven dan komponen masker; kain kasa dan kapas; jasa sterilisasi EO; kemasan primer; box dan karton",
        "distributor alat kesehatan; rumah sakit dan klinik; ritel dan apotek; ekspor", "listrik; gas", grup="FORMULA; LAIN")
    blok_terima(S, ue={"landed": ""}, fr={"landed": "F2", "stok": "F7"}, satuan="kg")
    ap("TAHAN_IZIN_PCT", 3, "Porsi SKU tertahan karena izin edar", "SKU share held for registration", "%", "TARIF", "p", "PR-E1.3", src="Daftar izin edar")
    ap("PERMINTAAN", 3, "Permintaan per SKU dan kanal", "Demand by SKU and channel", "unit", "KUANTITAS", "p,c", "PR-E1.1", src="Pesanan dan peramalan")
    fm("VOL_JUAL_TERSEDIA", 3, "Volume jual setelah SKU tertahan", "Sales volume net of held SKUs", "unit", "KUANTITAS",
       f"{F}.PERMINTAAN[p,c] * (L1.0.SATU - {F}.TAHAN_IZIN_PCT[p])", "p,c", "PR-E1.1; PR-E1.3", masuk=f"{E}.VOL_JUAL", fr="F1", cat="SKU tertahan dihitung sebagai penjualan hilang")
    ap("KOEF_BAHAN", 5, "Koefisien bahan per box", "Material coefficient per box", "satuan/unit", "TARIF", "p,m", "PR-E1.4", ue="coef", src="Formula produk")
    fm("RESEP_FORMULA", 5, "Resep bahan formula per box", "Formula material recipe per box", "satuan/unit", "TARIF",
       f"{F}.KOEF_BAHAN[p,m: {F}.KELOMPOK_BAHAN=FORMULA]", "p,m", "PR-E1.4; PR-E2.5; PR-E3.1; PR-E5.1", masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=FORMULA]")
    ap("BOX_PER_PALET", 5, "Box per palet", "Boxes per pallet", "unit", "KUANTITAS", "p", "PR-E6.1", src="Spesifikasi palet")
    ap("PALET_PER_SIKLUS", 5, "Palet per siklus sterilisasi", "Pallets per sterilisation cycle", "palet", "KUANTITAS", "-", "PR-E6.1", src="Catatan siklus EO")
    fm("SIKLUS_PER_BOX", 5, "Siklus sterilisasi per box", "Sterilisation cycles per box", "siklus/unit", "TARIF",
       f"L1.0.SATU / ({F}.BOX_PER_PALET[p] * {F}.PALET_PER_SIKLUS)", "p", "PR-E6.1; PR-E6.3", masuk=f"{E}.RESEP[p,m=jasa sterilisasi EO]", ue="st", fr="F5", cat="Hanya produk steril; tarif per siklus diisi sebagai harga bahan jasa karena engine ini belum punya jalur jasa luar; kandidat naik lapis: jalur jasa luar di engine")
    ap("KEMASAN_PRIMER_BOX", 5, "Kemasan primer per box", "Primary packaging per box", "satuan/unit", "TARIF", "p", "PR-E8.1", masuk=f"{E}.RESEP[p,m=kemasan primer]", src="Catatan pengemasan")
    ap("KARTON_BOX", 5, "Box dan karton per unit", "Box and carton per unit", "satuan/unit", "TARIF", "p", "PR-E8.1", masuk=f"{E}.RESEP[p,m=box dan karton]", src="Catatan pengemasan")
    blok_pakai(S, tie="")
    ap("REJECT_STASIUN", 6, "Reject per stasiun", "Reject by station", "%", "TARIF", "p,s", "PR-E3.4; PR-E7.1", masuk=f"{E}.REJECT_PCT", src="Catatan reject AQL")
    ap("HARI_PROSES", 6, "Hari proses sampai sebelum karantina", "Process days before quarantine", "hari", "KUANTITAS", "p", "PR-E4.4", src="Catatan lini")
    ap("HARI_KARANTINA", 6, "Hari karantina sampai rilis", "Quarantine days until release", "hari", "KUANTITAS", "p", "PR-E6.4; PR-E7.4", src="Catatan hasil BI dan rilis")
    fm("HARI_BDP_TOTAL", 6, "Hari barang dalam proses dan karantina", "WIP and quarantine days", "hari", "KUANTITAS", f"{F}.HARI_PROSES[p] + {F}.HARI_KARANTINA[p]", "p", "PR-E3.5; PR-E4.4; PR-E5.3; PR-E6.4; PR-E7.4",
       masuk=f"{E}.HARI_WIP", fr="F8", cat="Hari karantina menambah hari persediaan")
    ap("HARGA_BOX", 3, "Harga daftar per box", "List price per box", "Rp/unit", "TARIF", "p,c", "R2C R-B", masuk=f"{E}.HARGA", fr="F1", src="Daftar harga")
    blok_kap(S, ue={}, fr={})
    blok_jual(S, ue={})
    blok_afal(S, ue="", fr="")
    blok_jadi(S, fr={"fg": "F9"}, bdp=False)
    blok_biaya(S, ue={"en": "en"})
    blok_selisih(S)
    blok_ue(S, ue={"harga": "asp", "biaya": "cogs", "bahan": "mat", "margin": "gm", "persed": "wc"},
            fr={"harga": "F1", "bahan": "F2", "upah": "F3", "energi": "F4", "ovh": "F4"}, u="box")
    fm("BAURAN_KANAL", 3, "Bauran volume per kanal", "Volume mix by channel", "%", "TARIF", f"JUMLAH_p({E}.VOL_JUAL_BP[p,c]) / JUMLAH_p({E}.VOL_JUAL_P[p])", "c", "R2C R-C", ue="ch")
    fm("KONVERSI_BOX", 6, "Upah dan overhead per box", "Labour and overhead per box", "Rp/unit", "TARIF", f"({E}.UPAH_PRODUK[p] + {E}.OVH_PRODUK[p]) / {E}.VOL_PROD[p]", "p", "PR-E4.4; PR-E8.3", ue="conv")
    fm("OUTPUT_JAM_LINI", 2, "Output per jam lini celup", "Dipping line output per hour", "unit/jam", "TARIF",
       f"JUMLAH_p({E}.OUTPUT_STASIUN[p,s=lini celup]) / {E}.JAM_MESIN[s=lini celup]", "-", "PR-E4.3", ue="oph")
    fm("OUTPUT_JAM_MASKER", 2, "Output per jam mesin masker", "Mask machine output per hour", "unit/jam", "TARIF",
       f"JUMLAH_p({E}.OUTPUT_STASIUN[p,s=perakitan masker]) / {E}.JAM_MESIN[s=perakitan masker]", "-", "PR-E5.1", ue="oph")
    fm("UTIL_LINI", 2, "Utilisasi lini celup", "Dipping line utilisation", "%", "TARIF", f"{E}.UTILISASI[s=lini celup]", "-", "PR-E4.1; PR-E1.5", ue="ut")
    fm("STERIL_U", 6, "Sterilisasi per box", "Sterilisation per box", "Rp/unit", "TARIF", f"{E}.BIAYA_BAHAN[p,m=jasa sterilisasi EO] / {E}.VOL_PROD[p]", "p", "PR-E6.1; PR-E6.3", ue="st", fr="F5")
    fm("COPQ_U", 6, "Biaya mutu per box", "Cost of poor quality per box", "Rp/unit", "TARIF",
       f"({E}.AFKIR[p] + ({E}.INPUT_UNIT[p] - {E}.VOL_PROD[p]) * {E}.HPP_UNIT[p] - {E}.PDPT_GRADE2[p]) / {E}.VOL_PROD[p]", "p", "PR-E7.3", ue="q",
       cat="Reject, pemusnahan, dan grade B dikurangi penjualan grade B, dibagi hasil baik")
    fm("RUGI_ABNORMAL", 6, "Kerugian produksi abnormal", "Abnormal production loss", "Rp", "SUBTOTAL", f"JUMLAH_p({E}.AFKIR[p])", "-", "PR-E7.3", fr="F6", fsli="Beban pokok – kerugian produksi abnormal")
    fm("VOL_BOX", 3, "Volume jual dalam box", "Sales volume in boxes", "unit", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C; PR-E8.2")
    ak("JAM_JALAN", 2, "Jam lini jalan", "Line run hours", "jam", "KUANTITAS", "s", "PR-E4.1", "Log lini celup")
    ak("JAM_HENTI", 2, "Jam lini berhenti per sebab", "Line stop hours by cause", "jam", "KUANTITAS", "s", "PR-E4.1", "Log lini celup")
    ck("CEK_JAM_LINI", 16, "Cek jam tercatat vs jam kerja kotor", "Recorded hours vs gross hours check", "jam",
       f"{F}.JAM_JALAN[s] + {F}.JAM_HENTI[s] - L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.LINI[s]", "s", "PR-E4.1")
    ak("BOX_RILIS", 16, "Box menurut sertifikat rilis", "Boxes per release certificate", "unit", "KUANTITAS", "p", "PR-E7.4", "Sertifikat rilis batch")
    ak("BOX_GUDANG", 16, "Box diterima gudang barang jadi", "Boxes received by finished goods store", "unit", "KUANTITAS", "p", "PR-E8.2", "Penerimaan gudang barang jadi")
    ck("CEK_RILIS_GUDANG", 16, "Cek box dirilis vs diterima gudang", "Released vs received boxes check", "unit", f"{F}.BOX_RILIS[p] - {F}.BOX_GUDANG[p]", "p", "PR-E7.4; PR-E8.2", tie="T1", cat="Selisih berarti box hilang setelah rilis")
    ak("PCS_HASIL_LINI", 16, "Pcs hasil lini", "Line output pieces", "unit", "KUANTITAS", "p", "PR-E4.3; PR-E5.1", "Catatan produksi")
    ak("PCS_REJECT_B", 16, "Pcs reject", "Rejected pieces", "unit", "KUANTITAS", "p", "PR-E7.1", "Catatan reject AQL")
    ak("PCS_SAMPEL_QC", 16, "Pcs sampel QC", "QC sample pieces", "unit", "KUANTITAS", "p", "PR-E7.1", "Catatan QC")
    ak("PCS_MUSNAH", 16, "Pcs dimusnahkan", "Destroyed pieces", "unit", "KUANTITAS", "p", "PR-E7.3", "Berita acara pemusnahan")
    ak("PCS_DIKEMAS", 16, "Pcs dikemas", "Packed pieces", "unit", "KUANTITAS", "p", "PR-E8.1", "Catatan pengemasan")
    ck("CEK_PCS_BATCH", 16, "Cek pcs hasil lini dikurangi reject, sampel, dan musnah vs dikemas", "Batch piece balance check", "unit",
       f"{F}.PCS_HASIL_LINI[p] - {F}.PCS_REJECT_B[p] - {F}.PCS_SAMPEL_QC[p] - {F}.PCS_MUSNAH[p] - {F}.PCS_DIKEMAS[p]", "p", "PR-E7.1; PR-E8.1", tie="T2")
    blok_tie_umum(S, t_biaya="T3", t_qty="-", t_pdpt="-", t_ovh="-", u="box")
    EKSTRA_ENG[KODE] = {}
    LAIN_NONKEU[KODE] = {"PR-E3.2": "Hasil uji compound berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas",
                         "PR-E2.2": "Hasil uji per lot berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas",
                         "PR-E5.2": "Hasil uji per jam berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas"}


# =========================================================================
# PRD-25 Perawatan diri dan rumah tangga
# =========================================================================
def prd25():
    mulai("PRD-25")
    S = dict(dim_p="PR-E1.1", dim_s="PR-E3.1; PR-E4.1; PR-E5.1; PR-E6.1", dim_m="PR-E2.1", dim_c="R2C R-A", dim_j="PR-E3.1",
             terima="PR-E2.1", sj="PR-E2.1", mutu="PR-E2.2", harga="PR-E2.1", landed="PR-E2.1", stok="PR-E2.1",
             pakai="PR-E2.5; PR-E3.4", jadi="PR-E7.1", bdp="PR-E3.5; PR-E4.5; PR-E5.3", hapus="PR-E6.4", afal="PR-E6.4", normal="PR-E7.2", upah="PR-E7.2",
             mesin="PR-E1.4; PR-E4.1", energi="PR-E3.1", asp="R2C R-B; PR-E7.3", cogs="PR-E7.2", margin="PR-E7.3", mat="PR-E1.2; PR-E2.5; PR-E3.5",
             lab="PR-E7.2", en="PR-E3.1", ovh="PR-E7.2", kap="PR-E1.4", setup="PR-E1.3", util="PR-E1.4; PR-E4.1", selisih="PR-E2.5", cash="PR-E7.2",
             t_biaya="PR-E7.2", t_qty="PR-E6.2", t_pdpt="R2C R-G", t_ovh="PR-E7.2")
    blok_dimensi(S, "produk cair (sampo dan sabun cair); deterjen bubuk; sabun batangan; maklon private label; satuan unit adalah pcs",
        "penimbangan dan mixing bulk; filling dan capping; plodding dan stamping; labeling dan packing; uji dan rilis",
        "bahan baku bulk; noodle sabun; pewangi dan aktif; kemasan primer; label; karton",
        "ritel modern; distributor dan grosir; pemilik merek maklon; daring", "listrik; uap")
    blok_terima(S, ue={"landed": ""}, fr={"landed": "F2", "stok": "F5"}, satuan="kg")
    ap("TAKARAN_ISI", 5, "Takaran isi standar per pcs", "Standard fill per piece", "kg/pcs", "TARIF", "p", "PR-E4.2", src="Spesifikasi produk")
    ap("OVERFILL", 5, "Kelebihan isi terhadap takaran", "Overfill over standard fill", "%", "TARIF", "p", "PR-E4.2", ue="of", src="Sampel berat isi")
    ap("RENDEMEN_BULK", 5, "Rendemen bulk dari bahan", "Bulk yield from materials", "%", "TARIF", "p", "PR-E3.1", ue="ry", src="Catatan batch bulk")
    fm("BULK_PER_PCS", 5, "Bahan bulk per pcs termasuk overfill", "Bulk material per piece incl. overfill", "kg/pcs", "TARIF",
       f"{F}.TAKARAN_ISI[p] * (L1.0.SATU + {F}.OVERFILL[p]) / {F}.RENDEMEN_BULK[p]", "p", "PR-E1.2; PR-E3.1; PR-E4.2", masuk=f"{E}.RESEP[p,m=bahan baku bulk]", ue="bulk")
    ap("NOODLE_PCS", 5, "Noodle sabun per batangan", "Soap noodle per bar", "kg/pcs", "TARIF", "p", "PR-E5.1", masuk=f"{E}.RESEP[p,m=noodle sabun]", src="Catatan plodding")
    ap("PEWANGI_PCS", 5, "Pewangi dan bahan aktif per pcs", "Fragrance and actives per piece", "kg/pcs", "TARIF", "p", "PR-E3.4; PR-E5.1", masuk=f"{E}.RESEP[p,m=pewangi dan aktif]", src="Kartu formula")
    ap("KEMASAN_PCS", 5, "Kemasan primer per pcs termasuk reject", "Primary packaging per piece incl. reject", "unit/pcs", "TARIF", "p", "PR-E4.5", masuk=f"{E}.RESEP[p,m=kemasan primer]", ue="pk", src="Catatan pengisian")
    ap("LABEL_PCS", 5, "Label per pcs", "Label per piece", "unit/pcs", "TARIF", "p", "PR-E6.1", masuk=f"{E}.RESEP[p,m=label]", ue="pk", src="Catatan labeling")
    ap("PCS_PER_KARTON", 6, "Pcs per karton", "Pieces per carton", "pcs", "KUANTITAS", "p", "PR-E1.1; PR-E6.1", src="Spesifikasi packing")
    fm("KARTON_PCS", 5, "Karton per pcs", "Cartons per piece", "unit/pcs", "TARIF", f"L1.0.SATU / {F}.PCS_PER_KARTON[p]", "p", "PR-E6.1", masuk=f"{E}.RESEP[p,m=karton]", ue="pk")
    blok_pakai(S, tie="")
    ap("BERAT_BATANG_STD", 5, "Berat batangan standar", "Standard bar weight", "kg/pcs", "TARIF", "p", "PR-E5.2", src="Spesifikasi sabun")
    ak("BERAT_BATANG_AKT", 6, "Berat batangan aktual", "Actual bar weight", "kg/pcs", "TARIF", "p", "PR-E5.2", "Sampel timbang plodding")
    ck("CEK_BERAT_BATANG", 16, "Cek berat batangan aktual vs standar", "Actual vs standard bar weight check", "kg/pcs", f"{F}.BERAT_BATANG_AKT[p] - {F}.BERAT_BATANG_STD[p]", "p", "PR-E5.2")
    ap("REWORK_L3", 5, "Porsi regrind dan produk salah dipakai ulang", "Regrind and rework reused share", "%", "TARIF", "p", "PR-E5.3; PR-E6.4", masuk=f"{E}.REWORK_PCT", src="Catatan regrind")
    ap("REJECT_STASIUN", 6, "Reject dan susut per stasiun", "Reject and loss by station", "%", "TARIF", "p,s", "PR-E4.5; PR-E5.2; PR-E6.2", masuk=f"{E}.REJECT_PCT", src="Catatan reject dan sisa tangki")
    ap("HARGA_DAFTAR", 3, "Harga daftar per pcs", "List price per piece", "Rp/unit", "TARIF", "p,c", "R2C R-B", masuk=f"{E}.HARGA", ue="gp", fr="F1", src="Daftar harga")
    blok_kap(S, ue={}, fr={})
    blok_jual(S, ue={"disc": "ts"})
    blok_afal(S, ue="", fr="")
    blok_jadi(S, fr={"fg": "F7", "bdp": "F6"})
    blok_biaya(S, ue={"en": ""})
    blok_selisih(S)
    blok_ue(S, ue={"harga": "asp", "biaya": "cogs", "margin": "gm", "persed": "wc", "upah": "cv"},
            fr={"harga": "F1", "upah": "F4", "energi": "F4", "ovh": "F4"}, u="pcs")
    fm("BULK_U", 6, "Bahan bulk per pcs", "Bulk material per piece", "Rp/unit", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=bahan baku bulk] + {E}.BIAYA_BAHAN[p,m=noodle sabun] + {E}.BIAYA_BAHAN[p,m=pewangi dan aktif]) / {E}.VOL_PROD[p]", "p", "PR-E3.5; PR-E7.2", ue="bulk", fr="F2")
    fm("KEMASAN_U", 6, "Bahan kemasan per pcs", "Packaging materials per piece", "Rp/unit", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=kemasan primer] + {E}.BIAYA_BAHAN[p,m=label] + {E}.BIAYA_BAHAN[p,m=karton]) / {E}.VOL_PROD[p]", "p", "PR-E4.5; PR-E7.2", ue="pk", fr="F3")
    fm("KONVERSI_UNIT", 6, "Konversi per pcs", "Conversion per piece", "Rp/unit", "TARIF", f"({E}.UPAH_PRODUK[p] + {E}.ENERGI[p] + {E}.OVH_PRODUK[p]) / {E}.VOL_PROD[p]", "p", "PR-E7.2", ue="cv")
    fm("OUTPUT_JAM_LINI", 2, "Output per jam lini filling", "Filling line output per hour", "unit/jam", "TARIF",
       f"JUMLAH_p({E}.OUTPUT_STASIUN[p,s=filling dan capping]) / {E}.JAM_MESIN[s=filling dan capping]", "-", "PR-E4.1", ue="oph")
    fm("COPQ_U", 6, "Biaya mutu per pcs", "Cost of poor quality per piece", "Rp/unit", "TARIF",
       f"({E}.AFKIR[p] + ({E}.INPUT_UNIT[p] - {E}.VOL_PROD[p]) * {E}.HPP_UNIT[p] - {E}.PDPT_GRADE2[p]) / {E}.VOL_PROD[p]", "p", "PR-E6.4", ue="cq")
    fm("VOL_PCS", 3, "Volume jual per SKU", "Sales volume by SKU", "unit", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C; PR-E1.1; PR-E7.1")
    ak("KG_BULK_DIBUAT", 16, "Bulk dibuat per batch", "Bulk made per batch", "kg", "KUANTITAS", "p", "PR-E3.1", "Catatan batch bulk")
    ak("KG_TERISI", 16, "Bulk terisi ke kemasan", "Bulk filled into packs", "kg", "KUANTITAS", "p", "PR-E4.5", "Catatan filling")
    ak("KG_DIBUANG", 16, "Bulk dibuang", "Bulk discarded", "kg", "KUANTITAS", "p", "PR-E3.4", "Catatan pembuangan")
    ak("KG_SISA_TANGKI", 16, "Sisa bulk di tangki", "Bulk left in tank", "kg", "KUANTITAS", "p", "PR-E4.5", "Ukur tangki akhir")
    ck("CEK_BULK", 16, "Cek keseimbangan bulk", "Bulk balance check", "kg", f"{F}.KG_BULK_DIBUAT[p] - {F}.KG_TERISI[p] - {F}.KG_DIBUANG[p] - {F}.KG_SISA_TANGKI[p]", "p", "PR-E3.1; PR-E4.5", tie="T1", cat="Selisih berarti bulk hilang atau overfill tak terukur")
    ak("KEMASAN_KELUAR", 16, "Kemasan keluar gudang", "Packaging issued from store", "unit", "KUANTITAS", "p", "PR-E4.5", "Kartu stok kemasan")
    ak("KEMASAN_TERPAKAI", 16, "Kemasan terpakai di produk lolos", "Packaging used in good products", "unit", "KUANTITAS", "p", "PR-E4.5", "Catatan pengisian")
    ak("KEMASAN_REJECT", 16, "Kemasan reject", "Rejected packaging", "unit", "KUANTITAS", "p", "PR-E4.5", "Catatan reject kemasan")
    ck("CEK_KEMASAN", 16, "Cek keseimbangan kemasan", "Packaging balance check", "unit", f"{F}.KEMASAN_KELUAR[p] - {F}.KEMASAN_TERPAKAI[p] - {F}.KEMASAN_REJECT[p]", "p", "PR-E4.5", tie="T2", cat="Hanya bulan AKTUAL; selisih dijelaskan lewat opname")
    blok_tie_umum(S, t_biaya="T3", t_qty="-", t_pdpt="-", t_ovh="-", u="pcs")
    EKSTRA_ENG[KODE] = {}
    LAIN_NONKEU[KODE] = {"PR-E2.2": "Hasil uji per lot berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas",
                         "PR-E3.2": "Hasil uji per batch berupa status lulus atau gagal, tidak menghasilkan data uang atau kuantitas",
                         "PR-E6.5": "Pelepasan batch berupa status rilis, tidak menghasilkan data uang atau kuantitas baru"}

# =========================================================================
# PRD-26 Percetakan
# =========================================================================
def prd26():
    mulai("PRD-26")
    S = dict(dim_p="PR-E1.1", dim_s="PR-E2.4; PR-E3.2; PR-E4.1; PR-E5.2; PR-E6.1", dim_m="PR-E3.1", dim_c="R2C R-A", dim_j="PR-E4.2",
             pakai="PR-E3.1; PR-E4.4", jadi="PR-E7.2", bdp="PR-E2.4; PR-E3.3; PR-E4.5; PR-E5.6", afal="PR-E6.4", normal="PR-E7.3", upah="PR-E7.3",
             mesin="PR-E4.5; PR-E7.3", energi="PR-E4.2", asp="R2C R-B; PR-E7.4", cogs="PR-E7.3", margin="PR-E7.4", mat="PR-E3.3", lab="PR-E7.3",
             en="PR-E4.2", ovh="PR-E7.3", kap="PR-E1.4", setup="PR-E4.1", util="PR-E1.4", selisih="PR-E7.4", cash="PR-E7.3",
             t_biaya="PR-E7.3", t_qty="PR-E5.3", t_pdpt="R2C R-G", t_ovh="PR-E7.3")
    blok_dimensi(S, "kemasan karton lipat; label dan stiker; cetak komersial dan buku; satuan unit adalah pcs hasil cetak",
        "pra-cetak dan plate; potong plano; cetak; finishing; uji dan kemas",
        "kertas dan karton; plate; tinta; film dan varnish; lem dan bahan finishing; jasa subkon; karton kemas",
        "pelanggan merek dan korporasi; penerbit dan agen; instansi dan lembaga; daring", "listrik; gas")
    ap("GRUP_STASIUN", 2, "Golongan stasiun menurut dasar waste dan jam mesin", "Station group by waste and machine-hour basis", "teks", "TEKS", "s", "PR-E4.1", cat="CETAK (make-ready dan jalan); QC (cetak ulang); LAIN (waste dan jam mesin dari log)")
    ap("HARGA_BAHAN_L3", 5, "Harga bahan per satuan", "Material price per unit", "Rp/satuan", "TARIF", "m", "PR-E3.3; PR-E4.2; PR-E5.1", masuk=f"{E}.HARGA_LOKAL", src="Faktur pemasok")
    ap("HARI_STOK", 5, "Hari stok bahan", "Material stock days", "hari", "KUANTITAS", "m", "PR-E3.1", masuk=f"{E}.DIO_BAHAN", fr="F5", src="Stock opname bulanan")
    ap("UP", 5, "Pcs per lembar (up)", "Pieces per sheet (ups)", "pcs", "KUANTITAS", "p", "PR-E5.2", src="Kartu job")
    fm("KERTAS_PCS", 5, "Lembar kertas per pcs", "Paper sheets per piece", "lembar/unit", "TARIF", f"L1.0.SATU / {F}.UP[p]", "p", "PR-E3.1; PR-E5.2", masuk=f"{E}.RESEP[p,m=kertas dan karton]", ue="pap")
    ap("PCS_PER_JOB", 5, "Pcs rata-rata per job", "Average pieces per job", "pcs", "KUANTITAS", "p", "PR-E1.1", src="Job ticket")
    ap("PLATE_PER_JOB", 5, "Plate per job", "Plates per job", "plate", "KUANTITAS", "p", "PR-E1.1; PR-E2.4", src="Job ticket")
    ap("PLATE_ULANG", 5, "Plate ulang per job", "Re-made plates per job", "plate", "KUANTITAS", "p", "PR-E2.4", ue="pl", src="Catatan plate")
    fm("PLATE_PCS", 5, "Plate per pcs", "Plates per piece", "plate/unit", "TARIF", f"({F}.PLATE_PER_JOB[p] + {F}.PLATE_ULANG[p]) / {F}.PCS_PER_JOB[p]", "p", "PR-E2.4", masuk=f"{E}.RESEP[p,m=plate]", ue="pl")
    ap("TINTA_LEMBAR", 5, "Tinta per lembar cetak", "Ink per printed sheet", "kg/lembar", "TARIF", "p", "PR-E4.2", src="Catatan pemakaian tinta")
    fm("TINTA_PCS", 5, "Tinta per pcs", "Ink per piece", "kg/pcs", "TARIF", f"{F}.TINTA_LEMBAR[p] / {F}.UP[p]", "p", "PR-E4.2", masuk=f"{E}.RESEP[p,m=tinta]", ue="pl")
    ap("FILM_PCS", 5, "Film dan varnish per pcs", "Film and varnish per piece", "m²/pcs", "TARIF", "p", "PR-E5.1", masuk=f"{E}.RESEP[p,m=film dan varnish]", ue="fin", src="Catatan finishing")
    ap("LEM_PCS", 5, "Lem dan bahan finishing per pcs", "Glue and finishing materials per piece", "satuan/pcs", "TARIF", "p", "PR-E5.1", masuk=f"{E}.RESEP[p,m=lem dan bahan finishing]", ue="fin", src="Catatan finishing")
    ap("SUBKON_PCS", 5, "Jasa subkon per pcs", "Subcontract service per piece", "satuan/pcs", "TARIF", "p", "PR-E5.5", masuk=f"{E}.RESEP[p,m=jasa subkon]", ue="fin", fr="F4", cat="Jasa luar diperlakukan sebagai bahan jasa pada BOM karena engine ini belum punya jalur jasa luar; kandidat naik lapis: jalur jasa luar di engine agar tidak lewat persediaan bahan")
    ap("KARTON_PCS", 5, "Karton kemas per pcs", "Packing carton per piece", "satuan/pcs", "TARIF", "p", "PR-E7.1", masuk=f"{E}.RESEP[p,m=karton kemas]", src="Catatan pengemasan")
    blok_pakai(S, tie="")
    ap("LEMBAR_PER_JAM", 2, "Lembar per jam mesin cetak", "Sheets per press hour", "lembar/jam", "TARIF", "p", "PR-E4.2", ue="spd", src="Log mesin cetak")
    ap("JAM_MR_JOB", 2, "Jam make-ready per job", "Make-ready hours per job", "jam", "KUANTITAS", "p", "PR-E4.1", src="Log make-ready")
    fm("JAM_MESIN_CETAK", 2, "Jam mesin per pcs di cetak", "Press machine hours per piece", "jam/unit", "TARIF",
       f"{F}.KERTAS_PCS[p] / {F}.LEMBAR_PER_JAM[p] + {F}.JAM_MR_JOB[p] / {F}.PCS_PER_JOB[p]", "p", "PR-E1.1; PR-E4.1; PR-E4.2", masuk=f"{E}.JAM_MESIN_UNIT[p,s=cetak]", ue="mach")
    ap("JAM_MESIN_LAIN", 2, "Jam mesin per unit masuk di stasiun lain", "Machine hours per unit at other stations", "jam/unit", "TARIF", "p,s", "PR-E7.3", src="Log mesin")
    fm("JAM_MESIN_LAIN_EF", 2, "Jam mesin stasiun lain terpilih", "Selected machine hours at other stations", "jam/unit", "TARIF",
       f"{F}.JAM_MESIN_LAIN[p,s: {F}.GRUP_STASIUN=LAIN]", "p,s", "PR-E7.3", masuk=f"{E}.JAM_MESIN_UNIT[p,s: {F}.GRUP_STASIUN=LAIN]")
    ap("WASTE_MAKE_READY", 6, "Waste make-ready terhadap lembar keluar", "Make-ready waste over sheets issued", "%", "TARIF", "p", "PR-E4.1", ue="mr", src="Log make-ready")
    ap("WASTE_JALAN", 6, "Lembar rusak saat jalan", "Spoiled sheets while running", "%", "TARIF", "p", "PR-E4.2", src="Laporan produksi cetak")
    fm("WASTE_CETAK", 6, "Waste total di stasiun cetak", "Total waste at press", "%", "TARIF", f"{F}.WASTE_MAKE_READY[p] + {F}.WASTE_JALAN[p]", "p", "PR-E4.1; PR-E4.2", masuk=f"{E}.REJECT_PCT[p,s=cetak]", ue="mr")
    ap("CETAK_ULANG_PCT", 6, "Porsi job dicetak ulang", "Reprint share", "%", "TARIF", "p", "PR-E6.3", masuk=f"{E}.REJECT_PCT[p,s=uji dan kemas]", ue="rp", src="Catatan cetak ulang")
    ap("REJECT_LAIN", 6, "Waste potong dan finishing", "Cutting and finishing waste", "%", "TARIF", "p,s", "PR-E3.2; PR-E5.3; PR-E6.1", src="Catatan waste")
    fm("REJECT_LAIN_EF", 6, "Waste stasiun lain terpilih", "Selected waste at other stations", "%", "TARIF", f"{F}.REJECT_LAIN[p,s: {F}.GRUP_STASIUN=LAIN]", "p,s", "PR-E3.2; PR-E5.3",
       masuk=f"{E}.REJECT_PCT[p,s: {F}.GRUP_STASIUN=LAIN]")
    ap("REWORK_L3", 5, "Porsi waste kertas dipakai ulang", "Paper waste reused share", "%", "TARIF", "p", "PR-E6.4", masuk=f"{E}.REWORK_PCT", src="Catatan sisa kertas")
    ap("HARGA_PCS", 3, "Harga job per pcs", "Job price per piece", "Rp/unit", "TARIF", "p", "PR-E1.1; R2C R-B", src="Penawaran job")
    ap("REVISI_KALI", 3, "Revisi desain per job", "Design revisions per job", "kali", "KUANTITAS", "p", "PR-E2.1", src="Catatan revisi")
    ap("REVISI_DITAGIH", 3, "Revisi yang ditagih per job", "Billed revisions per job", "kali", "KUANTITAS", "p", "PR-E2.3", src="Kontrak job")
    ap("TARIF_REVISI", 3, "Tarif per revisi", "Rate per revision", "Rp/kali", "TARIF", "p", "PR-E2.3", src="Daftar harga")
    fm("HARGA_JOB", 3, "Harga job per pcs termasuk revisi ditagih", "Job price per piece incl. billed revisions", "Rp/unit", "TARIF",
       f"{F}.HARGA_PCS[p] + {F}.REVISI_DITAGIH[p] * {F}.TARIF_REVISI[p] / {F}.PCS_PER_JOB[p]", "p,c", "PR-E1.1; PR-E2.3", masuk=f"{E}.HARGA", ue="pr; rev", fr="F1")
    ck("CEK_REVISI", 16, "Cek revisi ditagih tidak melebihi revisi terjadi", "Billed vs incurred revisions check", "kali", f"{F}.REVISI_KALI[p] - {F}.REVISI_DITAGIH[p]", "p", "PR-E2.1; PR-E2.3")
    blok_kap(S, ue={}, fr={})
    blok_jual(S, ue={})
    blok_afal(S, ue="", fr="F8")
    blok_jadi(S, fr={"fg": "F7", "bdp": "F6"})
    blok_biaya(S, ue={"en": ""}, mesin=False)
    blok_selisih(S)
    blok_ue(S, ue={"harga": "", "biaya": "cost", "margin": "gm", "persed": "wc"}, fr={"harga": "F1", "bahan": "F2", "upah": "F3", "energi": "F3", "ovh": "F3"}, u="pcs")
    fm("KERTAS_U", 6, "Kertas per pcs", "Paper per piece", "Rp/unit", "TARIF", f"{E}.BIAYA_BAHAN[p,m=kertas dan karton] / {E}.VOL_PROD[p]", "p", "PR-E3.3", ue="pap")
    fm("WASTE_TOTAL", 6, "Waste kertas total per job", "Total paper waste per job", "%", "TARIF", f"L1.0.SATU - {E}.VOL_PROD[p] / {E}.INPUT_UNIT[p]", "p", "PR-E6.4", ue="wst")
    fm("JAM_MESIN_PCS", 2, "Jam mesin per pcs hasil baik", "Machine hours per good piece", "jam/unit", "TARIF", f"{E}.JAM_MESIN_P[p] / {E}.VOL_PROD[p]", "p", "PR-E4.5; PR-E7.3", ue="mach")
    fm("FINISHING_U", 6, "Finishing per pcs", "Finishing per piece", "Rp/unit", "TARIF",
       f"({E}.BIAYA_BAHAN[p,m=film dan varnish] + {E}.BIAYA_BAHAN[p,m=lem dan bahan finishing] + {E}.BIAYA_BAHAN[p,m=jasa subkon]) / {E}.VOL_PROD[p]", "p", "PR-E5.5; PR-E5.6", ue="fin")
    fm("PLATE_TINTA_U", 6, "Plate dan tinta per pcs", "Plates and ink per piece", "Rp/unit", "TARIF", f"({E}.BIAYA_BAHAN[p,m=plate] + {E}.BIAYA_BAHAN[p,m=tinta]) / {E}.VOL_PROD[p]", "p", "PR-E2.4; PR-E4.5", ue="pl")
    fm("UTIL_CETAK", 2, "Utilisasi mesin cetak", "Press utilisation", "%", "TARIF", f"{E}.UTILISASI[s=cetak]", "-", "PR-E1.4", ue="ut")
    fm("HARGA_JOB_U", 3, "Harga job per pcs", "Job price per piece", "Rp/unit", "TARIF", f"{E}.HARGA_NETO[p]", "p", "PR-E7.4", ue="pr")
    fm("VOL_PCS", 3, "Pcs terjual", "Pieces sold", "unit", "KUANTITAS", f"{E}.VOL_JUAL_P[p]", "p", "R2C R-C; PR-E7.2", fr="F1")
    ak("BIAYA_JOB_DIKIRIM", 16, "Biaya job yang dikirim", "Cost of dispatched jobs", "Rp", "ARUS", "-", "PR-E7.3", "Kartu biaya job", akun="HPP", fsli="Beban pokok penjualan",
       cat="Cermin beban pokok penjualan menurut kartu biaya job")
    ck("CEK_BIAYA_JOB", 16, "Cek biaya job dikirim vs beban pokok bulan berjalan", "Dispatched job cost vs cost of sales check", "Rp",
       f"JUMLAH_p({E}.HPP[p]) - {F}.BIAYA_JOB_DIKIRIM", "-", "PR-E7.3", tie="T1", cat="Job dikirim tanpa biaya berarti biaya belum terbebankan")
    ak("LEMBAR_KELUAR", 16, "Lembar keluar gudang", "Sheets issued from store", "unit", "KUANTITAS", "p", "PR-E3.1", "Bon pengeluaran kertas")
    ak("LEMBAR_LOLOS", 16, "Lembar setara pcs lolos", "Sheets equivalent to good pieces", "unit", "KUANTITAS", "p", "PR-E5.3", "Laporan finishing")
    ak("LEMBAR_WASTE", 16, "Lembar waste", "Waste sheets", "unit", "KUANTITAS", "p", "PR-E6.4", "Timbangan waste")
    ak("LEMBAR_SISA", 16, "Lembar sisa kembali ke gudang", "Sheets returned to store", "unit", "KUANTITAS", "p", "PR-E3.1", "Bon pengembalian kertas")
    ck("CEK_KERTAS", 16, "Cek keseimbangan kertas per job", "Paper balance check", "unit",
       f"{F}.LEMBAR_KELUAR[p] - {F}.LEMBAR_LOLOS[p] - {F}.LEMBAR_WASTE[p] - {F}.LEMBAR_SISA[p]", "p", "PR-E3.1; PR-E6.4", tie="T2")
    ak("JAM_TERBEBANKAN", 16, "Jam mesin terbebankan ke job", "Machine hours charged to jobs", "jam", "KUANTITAS", "s", "PR-E4.5; PR-E7.3", "Kartu job")
    ak("JAM_MENGANGGUR", 16, "Jam mesin menganggur", "Idle machine hours", "jam", "KUANTITAS", "s", "PR-E7.3", "Log mesin")
    ck("CEK_JAM_MESIN", 16, "Cek jam terbebankan plus menganggur vs jam kerja kotor", "Charged plus idle vs gross hours check", "jam",
       f"{F}.JAM_TERBEBANKAN[s] + {F}.JAM_MENGANGGUR[s] - L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.LINI[s]", "s", "PR-E7.3", tie="T3", cat="Jam menganggur berarti overhead tidak terserap")
    blok_tie_umum(S, t_biaya="-", t_qty="-", t_pdpt="-", t_ovh="-", u="pcs")
    EKSTRA_ENG[KODE] = {}
    LAIN_NONKEU[KODE] = {}

# =========================================================================
# KELUARAN: registry, akun tambahan, PETA
# =========================================================================
NAMA_BAGIAN = {2: "kapasitas", 3: "harga dan pendapatan", 4: "biaya dan pool", 5: "bahan dan pemakaian", 6: "hasil, reject, dan susut",
               9: "SDM dan upah", 11: "aset tetap", 15: "laporan", 16: "cek dan rekonsiliasi"}

def tulis_registry(kode):
    rows = ROWS[f"L3-{kode}"]
    with open(os.path.join(BP, f"registry-L3-{kode}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    return rows

def tulis_peta(kode, rows):
    spec = json.load(open(SPEC, encoding="utf-8"))
    key = [k for k in spec if k.startswith(kode + "-")][0]
    path = os.path.join(PETA, f"PETA-{kode}.csv")
    pr = list(csv.DictReader(open(path, encoding="utf-8")))
    kol = list(pr[0].keys())
    tok = {}
    for r in rows:
        toks = [x.strip() for x in r["langkah"].split(";") if x.strip()]
        for t in toks: tok.setdefault(t, []).append(r)
        for x in [y.strip() for y in r["ue_node"].split(";") if y.strip()]: tok.setdefault("ue:" + x, []).append(r)
        for x in [y.strip() for y in r["fsli_ref"].split(";") if y.strip()]: tok.setdefault(x, []).append(r)
        for x in [y.strip() for y in r["tie_ref"].split(";") if y.strip()]: tok.setdefault(x, []).append(r)
    nonk = LAIN_NONKEU.get(kode, {}); eks = EKSTRA_ENG.get(kode, {})
    belum = []
    for x in pr:
        st = x["langkah"]; hit = tok.get(st, [])
        ids = [h["id"] for h in hit]
        ids += [i for i in eks.get(st, []) if i not in ids]
        nd = [h for h in hit if h["tipe"] != "DIMENSI"] + [i for i in eks.get(st, [])]
        kosong = not (x["data"].strip() or x["ue"].strip() or x["fsli_flowchart"].strip()) and not st.startswith(("ue:", "F", "T"))
        if nd:
            x["baris_bp"] = "; ".join(ids); x["status"] = "TERPETAKAN"
            baris = [h for h in hit if h["tipe"] != "DIMENSI"] or hit
            b = int(baris[0]["bagian"]) if baris else 15
            x["bagian_bp"] = str(b); x["nama_bagian"] = NAMA_BAGIAN.get(b, "")
            x["catatan"] = ("Sebagian ditangani engine: " + ", ".join(eks[st])) if st in eks else ""
        elif st in nonk:
            x["baris_bp"] = ""; x["bagian_bp"] = ""; x["nama_bagian"] = ""; x["status"] = "NONKEUANGAN"; x["catatan"] = nonk[st]
        elif kosong:
            x["baris_bp"] = ""; x["bagian_bp"] = ""; x["nama_bagian"] = ""; x["status"] = "NONKEUANGAN"
            x["catatan"] = "Langkah kendali, persetujuan, atau transaksi sistem tanpa data uang atau kuantitas baru"
        else:
            x["baris_bp"] = "; ".join(ids); x["status"] = "BELUM"; x["catatan"] = "hanya terwakili baris DIMENSI atau belum ada baris BP"; belum.append(st)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(pr)
    return belum

if __name__ == "__main__":
    DAFTAR = [prd17, prd18, prd21, prd22, prd23, prd24, prd25, prd26]  #__DAFTAR__
    for fn in DAFTAR:
        fn()
        kode = KODE
        rows = tulis_registry(kode)
        belum = tulis_peta(kode, rows)
        sifat = {}
        print(kode, "baris L3:", len(rows), "ASUMSI:", sum(1 for r in rows if r["tipe"] == "ASUMSI"), "BELUM di PETA:", belum)
    # akun tambahan: tidak ada akun baru, hanya kepala kolom
    with open(os.path.join(BP, "akun-tambahan-K2.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["kunci", "nama", "lapis", "jenis"]); w.writeheader()
