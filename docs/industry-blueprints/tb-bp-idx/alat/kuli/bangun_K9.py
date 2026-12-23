"""Kuli K9: lapis 3 multi-engine (E3 + E2) untuk PRD-04, PRD-15, PRD-20. Tidak menulis engine.
Konvensi rumus: @ = L2.E3., # = L2.E2., $ = baris L3 sub-industri ini.
Keluaran: registry-L3-<KODE>.csv, akun-tambahan-K9.csv, PETA-<KODE>.csv."""
import csv, os, re
BP = "/home/claude/kerja/bp"
PETA_IN = "/home/claude/alat/kuli/K9/peta_asli"
PETA_OUT = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = {}
def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=id.split(".")[0][1], bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"])
for f in sorted(os.listdir(BP)):
    if f.startswith("akun-tambahan-") and f != "akun-tambahan-K9.csv":
        for a in csv.DictReader(open(os.path.join(BP, f), encoding="utf-8")):
            AKUN.setdefault(a["kunci"], dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"]))

T3 = F = KODE = None
LEWAT = {}
MEM = {}   # (kode, mesin, dim) -> anggota, untuk pemeriksaan sendiri
def mulai(kode):
    global T3, F, KODE
    KODE = kode; F = "L3." + kode.replace("-", ""); T3 = "L3-" + kode; LEWAT[kode] = {}
def sub(t): return t.replace("@", "L2.E3.").replace("#", "L2.E2.").replace("$", F + ".")
def d_(key, lid, len_, dim, eng, lk, members, pemilik, bag=3):
    MEM[(KODE, eng, dim)] = [m.strip().lower() for m in members.split(";")]
    R(T3, f"{F}.{key}", bag, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=f"L2.{eng}.{ {'p':'PRODUK','s':'STASIUN','m':'BAHAN','c':'KANAL','j':'JENIS_ENERGI','b':'IKUTAN'}[dim] }",
      langkah=lk, cat=members + "; " + pemilik)
def x_(key, lid, len_, sat, dim, masuk, lk, ue="", fref="", src="", ars="TARIF", bag=5, cat="", tipe="ASUMSI"):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, tipe, ars, dim=dim, masuk=sub(masuk), ue=ue, fref=fref, langkah=lk, src=src, cat=cat)
def q_(key, lid, len_, sat, rumus, dim, lk, masuk="", ue="", fref="", ars="TARIF", bag=6, fsli="", cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "RUMUS", ars, sub(rumus), dim=dim, masuk=sub(masuk), ue=ue, fref=fref, langkah=lk, fsli=fsli, cat=cat)
def a_(key, lid, len_, sat, dim, lk, src, ars="KUANTITAS", bag=6, ue="", fref="", cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fref, cat=cat)
def c_(key, lid, len_, sat, rumus, dim, tie, lk, bag=16, cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "CEK", "MEMO", sub(rumus), dim=dim, tie=tie, langkah=lk, cat=cat)
def f_(k, fsli, rumus, lk, cat="", bag=15, en=""):
    R(T3, f"{F}.FSLI_{k}", bag, "Peta FSLI: " + fsli, "FSLI map: " + (en or fsli), "Rp", "RUMUS", "SUBTOTAL", sub(rumus),
      langkah=lk, fsli=fsli, fref=(f"F{k}" if isinstance(k, int) else ""), cat=cat)
def lewat(key, baris, status, cat): LEWAT[KODE][key] = (baris, status, cat)
def dua(x): return x + " + " + x.replace("@", "#")

# ---------- blok bersama ----------
def terima(sfx, pre, lk, sel="", lk_stok="PR-E1.7"):
    """harga landed per bahan; sel = selektor atribut untuk bahan yang dibeli luar (kosong = semua bahan)"""
    s = f"[m: {sel}]" if sel else "[m]"
    x_(f"HARGA_PO_{sfx}", "Harga pesanan beli per satuan bahan", "Purchase order price per material unit", "Rp/satuan", "m", "", lk["po"], ue="", src="Pesanan beli")
    x_(f"ONGKOS_{sfx}", "Ongkos angkut per satuan bahan", "Freight per material unit", "Rp/satuan", "m", "", lk["po"], src="Faktur angkutan")
    x_(f"POTONGAN_{sfx}", "Potongan harga lot bersyarat per satuan", "Conditional-lot price cut per unit", "Rp/satuan", "m", "", lk["pot"], src="Berita acara lot")
    x_(f"PORSI_POTONG_{sfx}", "Porsi lot yang diterima dengan potongan", "Share of lots received with a price cut", "%", "m", "", lk.get("porsi", lk["pot"]))
    x_(f"SUSUT_TERIMA_{sfx}", "Susut terima: surat jalan terhadap diterima", "Receiving loss: delivery note vs received", "%", "m",
       (f"{pre}REFAKSI_PCT" if pre == "@" else ""), lk["susut"], src="Timbangan atau tally terima")
    base = f"$HARGA_PO_{sfx}{s} + $ONGKOS_{sfx}[m] - $POTONGAN_{sfx}[m] * $PORSI_POTONG_{sfx}[m]"
    if pre == "@":
        q_(f"HARGA_LANDED_{sfx}", "Harga bahan landed per satuan", "Landed material price per unit", "Rp/satuan", base, "m", lk["landed"], masuk=f"@HARGA_LOKAL{s}", ue="")
    else:
        q_(f"HARGA_LANDED_{sfx}", "Harga bahan landed per satuan setelah susut terima", "Landed material price per unit after receiving loss", "Rp/satuan",
           f"({base}) / (L1.0.SATU - $SUSUT_TERIMA_{sfx}[m])", "m", lk["landed"], masuk=f"#HARGA_LOKAL{s}")
    x_(f"HARI_STOK_{sfx}", "Hari stok bahan", "Material stock days", "hari", "m", f"{pre}DIO_BAHAN", lk_stok, src="Stock opname bahan")
    a_(f"STOK_FISIK_{sfx}", "Stok fisik bahan akhir bulan", "Physical material stock at month end", "satuan", "m", lk_stok, "Stock opname bulanan")
    c_(f"CEK_STOK_{sfx}", "Cek stok buku terhadap stok fisik", "Book stock vs physical stock check", "satuan", f"{pre}STOK_UNIT[m] - $STOK_FISIK_{sfx}[m]", "m", "", lk_stok, bag=5, cat="Hanya bulan AKTUAL; selisih opname diselesaikan ke beban pokok")

def komersial(sfx, pre, kanal_lk="R2C R-B", ue=""):
    x_(f"TRADE_{sfx}", "Rasio program dagang per kanal", "Trade programme ratio by channel", "%", "c", f"{pre}DISKON_PCT", kanal_lk, ue=ue, bag=3, cat="Sama untuk semua produk di kanal itu")
    x_(f"RETUR_{sfx}", "Retur pasar per produk dan kanal", "Market returns by product and channel", "%", "p,c", f"{pre}RETUR_PCT", kanal_lk, bag=3, src="Laporan retur R2C")

def ue2(sfx, pre, m, per, fak=""):
    def g(r): return m.get(r, ("", "", ""))
    def fx(r): return f"({r}) {fak}" if fak else r
    P = per
    if "harga" in m:
        n, lk, fr = g("harga"); q_(f"HARGA_JUAL_{sfx}", f"Harga jual bersih per {P}", f"Net selling price per {P}", f"Rp/{P}", fx(f"{pre}HARGA_NETO[p]"), "p", lk, ue=n, fref=fr)
    if "biaya" in m:
        n, lk, fr = g("biaya"); q_(f"BIAYA_UNIT_{sfx}", f"Biaya per {P} barang jadi", f"Cost per finished {P}", f"Rp/{P}", fx(f"{pre}HPP_UNIT[p]"), "p", lk, ue=n, fref=fr)
    if "margin" in m:
        n, lk, fr = g("margin"); q_(f"MARGIN_UNIT_{sfx}", f"Margin kotor per {P}", f"Gross margin per {P}", f"Rp/{P}", f"$HARGA_JUAL_{sfx}[p] - $BIAYA_UNIT_{sfx}[p]", "p", lk, ue=n, fref=fr)
    if "bahan" in m:
        n, lk, fr = g("bahan"); q_(f"BAHAN_UNIT_{sfx}", f"Biaya bahan per {P} barang jadi", f"Material cost per finished {P}", f"Rp/{P}", fx(f"JUMLAH_m({pre}BIAYA_BAHAN[p,m]) / {pre}VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "rend" in m:
        n, lk, fr = g("rend"); q_(f"REND_KUM_{sfx}", "Rendemen kumulatif", "Cumulative yield", "%", f"{pre}VOL_PROD[p] / {pre}INPUT_UNIT[p]", "p", lk, ue=n, fref=fr)
    if "energi" in m:
        n, lk, fr = g("energi"); q_(f"ENERGI_RP_{sfx}", f"Biaya energi per {P} barang jadi", f"Energy cost per finished {P}", f"Rp/{P}", fx(f"{pre}ENERGI[p] / {pre}VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "upah" in m:
        n, lk, fr = g("upah"); q_(f"UPAH_UNIT_{sfx}", f"Upah langsung per {P} barang jadi", f"Direct labour per finished {P}", f"Rp/{P}", fx(f"{pre}UPAH_PRODUK[p] / {pre}VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "ovh" in m:
        n, lk, fr = g("ovh"); q_(f"OVH_UNIT_{sfx}", f"Overhead per {P} barang jadi", f"Overhead per finished {P}", f"Rp/{P}", fx(f"{pre}OVH_PRODUK[p] / {pre}VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "util" in m:
        n, lk, fr = g("util"); q_(f"UTIL_PENENTU_{sfx}", "Utilisasi tahap penentu", "Bottleneck stage utilisation", "%", f"{pre}UTIL_PENENTU", "-", lk, ue=n, fref=fr)
    if "kredit" in m:
        n, lk, fr = g("kredit"); q_(f"KREDIT_UNIT_{sfx}", f"Kredit produk ikutan per {P} barang jadi", f"By-product credit per finished {P}", f"Rp/{P}", fx(f"{pre}KREDIT_IKUTAN[p] / {pre}VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "vol" in m:
        n, lk, fr = g("vol"); q_(f"VOL_{sfx}", f"Volume jual per {P}", f"Sales volume per {P}", P, f"{pre}VOL_JUAL_P[p]", "p", lk, ue=n, fref=fr, ars="KUANTITAS")

MESINNM = {"E3": "MESIN_PERTAMA", "E2": "MESIN_KEDUA"}
def cek_std(sfx, pre, lk_pers, lk_pindah, lk_alok, lk_pdpt, tie, satjual="unit"):
    TP = f"AWAL(JUMLAH_p({pre}SALDO_JADI[p])) + JUMLAH_p({pre}BIAYA_SELESAI[p]) - JUMLAH_p({pre}SALDO_JADI[p]) - JUMLAH_p({pre}HPP[p]) - JUMLAH_p({pre}AFKIR[p])"
    kr = f" + JUMLAH_p({pre}KREDIT_IKUTAN[p])" if pre == "@" else ""
    TW = (f"JUMLAH_p(JUMLAH_m({pre}BIAYA_BAHAN[p,m])) + JUMLAH_p({pre}UPAH_PRODUK[p]) + JUMLAH_p({pre}ENERGI[p]) + JUMLAH_p({pre}OVH_PRODUK[p])"
          f" - (JUMLAH_p({pre}BIAYA_SELESAI[p]) + JUMLAH_p({pre}SALDO_WIP[p]) + JUMLAH_p({pre}VARIANS_P[p]){kr}) + AWAL(JUMLAH_p({pre}SALDO_WIP[p]))")
    c_(f"CEK_PERS_JADI_{sfx}", "Cek mutasi persediaan barang jadi", "Finished goods movement check", "Rp", TP, "-", tie.get("pers", ""), lk_pers)
    c_(f"CEK_PINDAH_{sfx}", "Cek komponen biaya sama dengan biaya selesai ditambah perubahan BDP", "Cost transfer to finished goods check", "Rp", TW, "-", tie.get("pindah", ""), lk_pindah)
    if tie.get("alok"):
        # pembanding nyata: overhead terbebankan ditambah menganggur lawan overhead menurut kartu biaya dan buku besar
        if not any(r["id"] == f"{F}.KELOMPOK_GL" for r in ROWS.get(T3, [])):
            R(T3, f"{F}.KELOMPOK_GL", 4, "Kelompok akun GL menurut bagan akun", "GL account group per chart of accounts", "teks", "AKTUAL", "TEKS", dim="n",
              langkah=lk_alok, src="Bagan akun", cat="Atribut akun GL (dimensi akun L1.16.MAP_GL) berupa kelompok akun; diisi OVERHEAD_PABRIK_MESIN_PERTAMA untuk akun overhead pabrik bagian mesin pertama dan OVERHEAD_PABRIK_MESIN_KEDUA untuk bagian mesin kedua, menurut kartu biaya departemen. Kandidat naik lapis: atribut kelompok overhead pabrik ditaruh sebagai baris atribut di L1.16 sehingga tidak perlu diulang per sub-industri")
        R(T3, f"{F}.OVH_GL_{sfx}", 4, "Overhead pabrik total menurut buku besar", "Factory overhead total per ledger", "Rp", "RUMUS", "MEMO",
          fsli="Overhead pabrik", rumus=f"JUMLAH_n(L1.16.AKTUAL_GL[n: {F}.KELOMPOK_GL=OVERHEAD_PABRIK_{MESINNM[sfx]}])", langkah=lk_alok,
          cat="Pembanding: jumlah saldo atau mutasi GL akun berkelompok overhead pabrik bagian mesin ini; bukan akun penampung, hanya membaca L1.16.AKTUAL_GL; hanya bulan AKTUAL")
        c_(f"CEK_ALOKASI_{sfx}", "Cek overhead terbebankan ditambah menganggur lawan overhead buku besar", "Absorbed plus idle overhead against ledger check", "Rp",
           f"JUMLAH_p({pre}OVH_PRODUK[p]) + {pre}IDLE - $OVH_GL_{sfx}", "-", tie["alok"], lk_alok, cat="Pembanding nyata: model lawan kartu biaya dan buku besar; hanya bulan AKTUAL")
    else:
        c_(f"CEK_ALOKASI_{sfx}", "Cek overhead terbebankan ditambah menganggur sama dengan pool", "Absorbed plus idle overhead equals pool check", "Rp",
           f"JUMLAH_g({pre}POOL_NILAI[g]) - JUMLAH_p({pre}OVH_PRODUK[p]) - {pre}IDLE", "-", "", lk_alok)
    a_(f"VOL_JUAL_AKT_{sfx}", "Volume terjual menurut faktur penjualan", "Volume sold per sales invoices", satjual, "p", lk_pdpt, "Faktur penjualan", cat="Hanya bulan AKTUAL; dasar pembanding pendapatan menurut buku besar")
    c_(f"CEK_PDPT_{sfx}", "Cek volume faktur kali harga bersih lawan pendapatan model", "Invoiced volume times net price against modelled revenue", "Rp",
       f"$VOL_JUAL_AKT_{sfx}[p] * {pre}HARGA_NETO[p] - JUMLAH_c({pre}PDPT_NETO[p,c])", "p", tie.get("pdpt", ""), lk_pdpt, cat="Pembanding nyata: volume faktur aktual lawan model; selisih dijelaskan oleh diskon, klaim, dan retur di faktur")

def bersama(sfx, pre, nama_id, nama_en, basis, lk):
    x_(f"PORSI_BERSAMA_{sfx}", f"Porsi biaya bersama {nama_id}", f"Shared cost share of {nama_en}", "%", "-", f"{pre}PORSI_BERSAMA", lk, src=basis, bag=4,
       cat=f"Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang dipikul {nama_id}. Basis: {basis}. Jumlah porsi semua engine paket diperiksa L1.9.CEK_SDM_BERSAMA")

def fsli_umum(lk, nama, ikut=True, idle=True):
    pass


LKT = dict(po="PR-E1.5", pot="PR-E1.5", susut="PR-E1.2", landed="PR-E1.5")
LK15 = dict(po="PR-E1.6", porsi="PR-E1.3; PR-E1.5", pot="PR-E1.5", susut="PR-E1.2", landed="PR-E1.6")
P_PDPT = "JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))"
P_BAHAN_BS = "JUMLAH_m(@SALDO_BAHAN[m])"; P_WIP = "JUMLAH_p(@SALDO_WIP[p])"; P_JADI = "JUMLAH_p(@SALDO_JADI[p])"
P_BHN = "JUMLAH_p(JUMLAH_m(@BIAYA_BAHAN[p,m]))"; P_UPAH = "JUMLAH_p(@UPAH_PRODUK[p])"
P_OVH = "JUMLAH_p(@OVH_PRODUK[p]) + JUMLAH_p(@ENERGI[p])"; P_AFKIR = "JUMLAH_p(@AFKIR[p])"
P_IKT_BS = "JUMLAH_b(@SALDO_IKUTAN[b])"; P_IKT_PL = "JUMLAH_b(@PDPT_IKUTAN[b])"
PEMILIK3 = "pemilik aliran: L2.E3.PRODUK dan seluruh dimensi mesin konversi yield; aliran mesin resep tetap dikosongkan di sini"
def pem(e, nama): return f"pemilik aliran {nama}: baris mesin L2.{e}.*; aliran milik mesin lain dikosongkan agar tidak terhitung ganda"

# ======================= PRD-04 susu dan minuman =======================
def prd04():
    mulai("PRD-04")
    S1,S2,S3,S4 = "penerimaan dan standardisasi","perlakuan panas","pengisian","pengemasan"
    d_("PRODUK_E3","Anggota produk susu (mesin konversi yield)","Dairy product members (yield engine)","p","E3","PR-E5.5","susu pasteurisasi dan yoghurt; susu UHT dan kental", pem("E3","susu"))
    d_("STASIUN_E3","Anggota tahap susu","Dairy stage members","s","E3","PR-E2.1; PR-E2.2; PR-E4.1; PR-E5.1",f"{S1}; {S2}; {S3}; {S4}", "urutan hulu ke hilir",bag=2)
    d_("BAHAN_E3","Anggota bahan susu","Dairy material members","m","E3","PR-E1.5; PR-E3.1","susu segar; kultur dan bahan penstabil; gula dan perisa susu; kemasan primer susu; karton dan palet susu","bahan susu saja",bag=5)
    d_("KANAL_E3","Anggota kanal susu","Dairy channel members","c","E3","R2C R-B","ritel modern; distributor dan pasar tradisional; horeka dan institusi; daring","kanal sama dengan mesin lain; volume dibagi menurut pemilik produk")
    d_("ENERGI_E3","Anggota energi susu","Dairy energy members","j","E3","PR-E2.2","uap; listrik; pendingin","energi proses susu",bag=6)
    d_("IKUTAN_E3","Anggota produk ikutan susu","Dairy by-product members","b","E3","PR-E2.1","krim terpisah","hanya mesin konversi yield",bag=6)
    d_("PRODUK_E2","Anggota produk minuman nonsusu (mesin resep tetap)","Non-dairy beverage product members (fixed-recipe engine)","p","E2","PR-E3.1","teh dan minuman siap minum; sari buah; air minum dalam kemasan", pem("E2","minuman nonsusu"))
    d_("STASIUN_E2","Anggota tahap minuman","Beverage stage members","s","E2","PR-E3.1; PR-E4.1; PR-E5.1","pencampuran sirup; pengisian minuman; pengemasan minuman","urutan hulu ke hilir",bag=2)
    d_("BAHAN_E2","Anggota bahan minuman","Beverage material members","m","E2","PR-E1.5; PR-E3.1","gula dan pemanis; konsentrat dan perisa; air proses dan bahan curah; kemasan primer minuman; karton minuman","bahan minuman saja",bag=5)
    d_("KANAL_E2","Anggota kanal minuman","Beverage channel members","c","E2","R2C R-B","ritel modern; distributor dan pasar tradisional; horeka dan institusi; daring","kanal sama dengan mesin lain; volume dibagi menurut pemilik produk")
    d_("ENERGI_E2","Anggota energi minuman","Beverage energy members","j","E2","PR-E3.1","listrik; uap","energi proses minuman",bag=6)
    # --- susu: penerimaan dan mutu (PR-E1)
    x_("LEMAK","Kadar lemak susu segar","Fat content of raw milk","%","-","","PR-E1.2",ue="q",src="Hasil uji lab penerimaan")
    x_("SNF","Kadar padatan bukan lemak (SNF)","Solids-not-fat content","%","-","","PR-E1.2",ue="q",src="Hasil uji lab penerimaan")
    x_("BJ_SUSU","Berat jenis susu","Milk density","kg/liter","-","","PR-E1.2",src="Hasil uji lab penerimaan")
    q_("PADATAN_LITER","Kg padatan per liter susu masuk","Solids kg per incoming litre","kg/liter","($LEMAK + $SNF) * $BJ_SUSU","-","PR-E1.2",ue="q",bag=5)
    x_("HARGA_PADATAN","Harga susu per kg padatan menurut tabel mutu","Milk price per kg solids by quality table","Rp/kg","-","","PR-E1.5",ue="rm",src="Tabel harga mutu")
    x_("POTONGAN_MUTU","Potongan harga mutu per liter","Quality price cut per litre","Rp/liter","-","","PR-E1.5",ue="rm",src="Tabel harga mutu")
    q_("HARGA_SUSU_LITER","Harga susu segar per liter","Raw milk price per litre","Rp/liter","$HARGA_PADATAN * $PADATAN_LITER - $POTONGAN_MUTU","-","PR-E1.5",masuk="@HARGA_LOKAL[m=susu segar]",ue="rm",bag=5,cat="Biaya per kg padatan = nilai bayar dibagi kg padatan")
    x_("SUSUT_TERIMA_E3","Susut timbang terima susu","Milk receiving weigh loss","%","-","@REFAKSI_PCT[m=susu segar]","PR-E1.1",src="Catatan timbang terima",bag=5)
    x_("HARI_STOK_E3","Hari stok bahan susu","Dairy material stock days","hari","m","@DIO_BAHAN","PR-E1.5",bag=5)
    # --- standardisasi dan krim (PR-E2)
    x_("KRIM_PCT","Porsi krim terpisah dari susu masuk","Cream share separated from incoming milk","%","p","@KOEF_IKUTAN[p,b=krim terpisah,s=penerimaan dan standardisasi]","PR-E2.1",ue="cr",src="Lembar standardisasi",bag=6)
    x_("SUSUT_STD","Susut standardisasi tak terpakai","Unrecovered standardisation loss","%","p","","PR-E2.4",src="Lembar standardisasi",bag=6)
    q_("REND_STD","Rendemen susu terstandar","Standardised milk yield","%","L1.0.SATU - $KRIM_PCT[p] - $SUSUT_STD[p]","p","PR-E2.4",masuk="@REND_PCT[p,s=penerimaan dan standardisasi]",ue="y")
    x_("HARGA_KRIM","Harga jual krim per liter","Cream selling price per litre","Rp/liter","-","@HARGA_IKUTAN[b=krim terpisah]","PR-E2.1",ue="cr",src="Daftar harga krim",bag=6)
    x_("BIAYA_KRIM_PCT","Biaya olah dan jual krim","Cream handling and selling cost","%","-","@BIAYA_IKUTAN_PCT[b=krim terpisah]","PR-E2.1",ue="cr",bag=6)
    # --- perlakuan panas (PR-E2)
    x_("UAP_E3","Uap per liter masuk perlakuan panas","Steam per litre entering heat treatment","satuan energi/liter","p","@ENERGI_UNIT[p,s=perlakuan panas,j=uap]","PR-E2.2",ue="en",src="Lembar perlakuan panas",bag=6)
    x_("LISTRIK_E3","Listrik per liter masuk perlakuan panas","Electricity per litre entering heat treatment","kWh/liter","p","@ENERGI_UNIT[p,s=perlakuan panas,j=listrik]","PR-E2.2",ue="en",src="Lembar perlakuan panas",bag=6)
    x_("PENDINGIN_E3","Energi pendingin per liter masuk perlakuan panas","Chilling energy per litre entering heat treatment","kWh/liter","p","@ENERGI_UNIT[p,s=perlakuan panas,j=pendingin]","PR-E2.2",ue="en",src="Lembar perlakuan panas",bag=6)
    x_("HARGA_ENERGI_E3","Harga energi susu per jenis","Dairy energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E2.2",ue="en",bag=6)
    x_("LOSS_PANAS","Loss hold-up dan flush perlakuan panas","Heat treatment hold-up and flush loss","%","p","","PR-E2.4",src="Keseimbangan padatan",bag=6)
    q_("REND_PANAS","Rendemen perlakuan panas","Heat treatment yield","%","L1.0.SATU - $LOSS_PANAS[p]","p","PR-E2.4",masuk="@REND_PCT[p,s=perlakuan panas]",ue="y")
    x_("JAM_PANAS","Jam mesin perlakuan panas per liter masuk","Heat treatment machine hours per input litre","jam/liter","p","@JAM_MESIN_UNIT[p,s=perlakuan panas]","PR-E2.2",bag=2)
    # --- pencampuran susu rasa dan resep (PR-E3)
    x_("KULTUR_E3","Kultur dan penstabil per liter masuk","Culture and stabiliser per input litre","satuan/liter","p","@RESEP_MASUK[p,m=kultur dan bahan penstabil]","PR-E3.1",ue="rm",src="Lembar timbang resep")
    x_("PERISA_E3","Gula dan perisa per liter masuk","Sugar and flavour per input litre","satuan/liter","p","@RESEP_MASUK[p,m=gula dan perisa susu]","PR-E3.1",ue="rm",src="Lembar timbang resep")
    x_("SELISIH_PAKAI_E3","Selisih pemakaian aktual terhadap resep susu","Dairy usage variance vs recipe","%","m","@SELISIH_PAKAI","PR-E3.1",ue="rm",src="Lembar timbang resep")
    # --- pengisian dan CIP (PR-E4)
    x_("LOSS_ISI_E3","Reject isi kurang dan kemasan rusak di filler","Filler under-fill and damaged pack reject","%","p","","PR-E4.1",ue="y",src="Lembar filler",bag=6)
    x_("FLUSH_CIP_E3","Produk terbuang saat flush ganti produk","Product lost in changeover flush","%","p","","PR-E4.2",ue="y",src="Catatan CIP",bag=6)
    q_("REND_ISI_E3","Rendemen pengisian susu","Dairy filling yield","%","L1.0.SATU - $LOSS_ISI_E3[p] - $FLUSH_CIP_E3[p]","p","PR-E4.1; PR-E4.2",masuk="@REND_PCT[p,s=pengisian]",ue="y")
    x_("HENTI_ISI_E3","Waktu henti dan CIP filler susu","Dairy filler downtime and CIP time","%","-","@HENTI_PCT[s=pengisian]","PR-E4.2",src="Lembar filler",bag=2)
    x_("JAM_ISI_E3","Jam mesin filler per liter masuk","Filler hours per input litre","jam/liter","p","@JAM_MESIN_UNIT[p,s=pengisian]","PR-E6.1",bag=2)
    x_("KAP_ISI_E3","Kapasitas filler per jam per lini","Filler capacity per line-hour","liter/jam","-","@KAP_JAM[s=pengisian]","PR-E6.1",bag=2)
    x_("KEMASAN_E3","Kemasan primer per unit bagus termasuk rusak","Primary pack per good unit including damaged","satuan/unit","p","@RESEP_KELUAR[p,m=kemasan primer susu]","PR-E4.3",ue="pk",src="Lembar filler",bag=5)
    # --- pengemasan dan inkubasi (PR-E5)
    x_("KARTON_E3","Karton dan palet per unit bagus","Carton and pallet per good unit","satuan/unit","p","@RESEP_KELUAR[p,m=karton dan palet susu]","PR-E5.1",ue="pk",bag=5)
    x_("BATCH_GAGAL_E3","Batch ditahan dan dimusnahkan","Batches held and destroyed","%","p","","PR-E5.4",src="Catatan inkubasi",bag=6)
    q_("REND_KEMAS_E3","Rendemen pengemasan dan inkubasi susu","Dairy packing and incubation yield","%","L1.0.SATU - $BATCH_GAGAL_E3[p]","p","PR-E5.4",masuk="@REND_PCT[p,s=pengemasan]",ue="y")
    x_("HARI_INKUBASI_E3","Hari tahan inkubasi dan pelepasan batch","Incubation hold and release days","hari","p","@HARI_WIP","PR-E5.2",bag=6)
    # --- kapasitas, upah, overhead (PR-E6)
    x_("JAM_ORANG_E3","Jam orang per liter masuk per tahap susu","Labour hours per input litre by dairy stage","jam/liter","p,s","@JAM_ORANG_UNIT","PR-E6.2",ue="lab",src="Rekap orang dan jam",bag=9)
    x_("KAP_NORMAL_E3","Utilisasi kapasitas normal pembebanan susu","Normal utilisation for dairy absorption","%","-","@KAP_NORMAL","PR-E6.3",ue="oh",bag=4)
    komersial("E3","@",ue="p")
    x_("KEDALUWARSA_E3","Susu jadi kedaluwarsa di gudang","Finished dairy expired in warehouse","%","p","@PENGHAPUSAN_PCT","PR-E6.4",src="Daftar umur stok",bag=6)
    x_("UMUR_SIMPAN_E3","Umur simpan produk susu","Dairy shelf life","hari","p","","PR-E6.4",bag=6,cat="Dasar cek hari stok")
    c_("CEK_UMUR_E3","Cek hari stok tidak melebihi umur simpan susu","Stock days vs shelf life check, dairy","hari","MIN(L1.0.NOL, $UMUR_SIMPAN_E3[p] - @DIO_JADI[p])","p","","PR-E6.4",bag=6)
    # --- aktual dan tie padatan / liter bagus
    x_("PADATAN_PRODUK","Kg padatan per liter produk jadi","Solids kg per finished litre","kg/liter","p","","PR-E2.3; PR-E2.4",src="Hasil uji lab proses",bag=6)
    x_("PADATAN_KRIM","Kg padatan per liter krim","Solids kg per cream litre","kg/liter","-","","PR-E2.1",src="Hasil uji lab proses",bag=6)
    x_("PADATAN_SUSUT","Kg padatan per liter susut proses","Solids kg per process-loss litre","kg/liter","-","","PR-E2.4",src="Hasil uji lab proses",bag=6)
    c_("CEK_PADATAN","Cek keseimbangan padatan masuk, krim, loss, dan produk","Solids balance check: in, cream, loss, product","kg",
       "JUMLAH_p(@INPUT_UNIT[p]) * $PADATAN_LITER - JUMLAH_p(@VOL_PROD[p] * $PADATAN_PRODUK[p]) - JUMLAH_p(JUMLAH_b(@IKUTAN_UNIT[p,b])) * $PADATAN_KRIM - JUMLAH_p(JUMLAH_s(@SUSUT_UNIT[p,s])) * $PADATAN_SUSUT","-","T1","PR-E2.4",bag=6,cat="Cek struktural harian dalam bentuk bulanan")
    a_("LITER_PROSES_AKT","Liter diproses di filler aktual","Actual litres processed at filler","liter","p","PR-E4.1","Lembar filler")
    a_("FLUSH_AKT","Liter flush aktual","Actual flush litres","liter","p","PR-E4.2","Catatan CIP")
    a_("REJECT_ISI_AKT","Liter reject filler aktual","Actual filler reject litres","liter","p","PR-E4.1","Lembar filler")
    a_("UNIT_BAGUS_AKT","Unit bagus aktual","Actual good units","unit","p","PR-E4.1","Counter filler")
    x_("ISI_UNIT_E3","Isi per unit kemasan","Fill volume per pack","liter/unit","p","","PR-E4.1",bag=6,cat="Dasar konversi unit ke liter")
    c_("CEK_LITER_BAGUS_E3","Cek liter diproses dikurangi flush dan reject sama dengan unit bagus","Litres processed less flush and reject vs good units check","liter",
       "$LITER_PROSES_AKT[p] - $FLUSH_AKT[p] - $REJECT_ISI_AKT[p] - $UNIT_BAGUS_AKT[p] * $ISI_UNIT_E3[p]","p","T2","PR-E4.1; PR-E4.2",cat="Hanya bulan AKTUAL")
    bersama("E3","@","mesin susu","the dairy engine","jam orang langsung per mesin menurut rekap orang dan jam","PR-E6.3")
    cek_std("E3","@","PR-E5.5; PR-E6.4","PR-E5.5","PR-E6.3","R2C R-B",{"pers":"T3"})
    # --- minuman nonsusu (mesin resep tetap)
    terima("E2","#",LKT,lk_stok="PR-E1.5")
    x_("GULA_E2","Gula dan pemanis per liter masuk","Sugar and sweetener per input litre","kg/liter","p","#RESEP[p,m=gula dan pemanis]","PR-E3.1",ue="rm",src="Lembar timbang resep")
    x_("KONSENTRAT_E2","Konsentrat dan perisa per liter masuk","Concentrate and flavour per input litre","kg/liter","p","#RESEP[p,m=konsentrat dan perisa]","PR-E3.1",ue="rm",src="Lembar timbang resep")
    x_("AIR_E2","Air proses dan bahan curah per liter masuk","Process water and bulk per input litre","liter/liter","p","#RESEP[p,m=air proses dan bahan curah]","PR-E3.1",ue="rm",src="Lembar timbang resep")
    x_("BRIX_LEBIH_E2","Gula terbuang karena Brix melebihi spesifikasi","Sugar wasted by above-spec Brix","%","-","#SELISIH_PAKAI[m=gula dan pemanis]","PR-E3.2",ue="rm",src="Lembar uji sirup")
    x_("SETEL_ULANG_E2","Porsi batch disetel ulang menggantikan bahan baru","Re-adjusted batch share replacing new material","%","p","#REWORK_PCT","PR-E3.4",src="Catatan koreksi batch")
    x_("REJECT_CAMPUR_E2","Reject pencampuran di luar spesifikasi","Out-of-spec mixing reject","%","p","#REJECT_PCT[p,s=pencampuran sirup]","PR-E3.4",src="Lembar uji sirup",bag=6)
    x_("LOSS_ISI_E2","Reject isi kurang dan kemasan rusak di filler minuman","Beverage filler under-fill and damaged pack reject","%","p","","PR-E4.1",ue="y",bag=6)
    x_("FLUSH_CIP_E2","Produk terbuang saat flush ganti minuman","Product lost in beverage changeover flush","%","p","","PR-E4.2",ue="y",bag=6)
    q_("REJECT_ISI_E2","Reject pengisian minuman termasuk flush","Beverage filling reject including flush","%","$LOSS_ISI_E2[p] + $FLUSH_CIP_E2[p]","p","PR-E4.1; PR-E4.2",masuk="#REJECT_PCT[p,s=pengisian minuman]",ue="y")
    x_("BATCH_GAGAL_E2","Batch minuman ditahan dan dimusnahkan","Beverage batches held and destroyed","%","p","#REJECT_PCT[p,s=pengemasan minuman]","PR-E5.4",bag=6)
    x_("KEMASAN_E2","Kemasan primer per liter masuk termasuk rusak","Primary pack per input litre including damaged","satuan/liter","p","#RESEP[p,m=kemasan primer minuman]","PR-E4.3",ue="pk",bag=5)
    x_("KARTON_E2","Karton per liter masuk","Carton per input litre","satuan/liter","p","#RESEP[p,m=karton minuman]","PR-E5.1",ue="pk",bag=5)
    x_("LISTRIK_E2","Listrik pengisian per unit keluar","Filling electricity per output unit","kWh/liter","p","#ENERGI_UNIT[p,s=pengisian minuman,j=listrik]","PR-E4.1",ue="en",bag=6)
    x_("UAP_E2","Uap pencampuran per unit keluar","Mixing steam per output unit","satuan energi/liter","p","#ENERGI_UNIT[p,s=pencampuran sirup,j=uap]","PR-E3.1",ue="en",bag=6)
    x_("HARGA_ENERGI_E2","Harga energi minuman per jenis","Beverage energy price by type","Rp/satuan","j","#HARGA_ENERGI","PR-E4.1",ue="en",bag=6)
    x_("HENTI_ISI_E2","Waktu henti dan CIP filler minuman","Beverage filler downtime and CIP time","%","-","#HENTI_PCT[s=pengisian minuman]","PR-E4.2",bag=2)
    x_("JAM_ISI_E2","Jam mesin filler minuman per liter masuk","Beverage filler hours per input litre","jam/liter","p","#JAM_MESIN_UNIT[p,s=pengisian minuman]","PR-E6.1",bag=2)
    x_("JAM_ORANG_E2","Jam orang per liter masuk per tahap minuman","Labour hours per input litre by beverage stage","jam/liter","p,s","#JAM_ORANG_UNIT","PR-E6.2",ue="lab",bag=9)
    x_("KAP_NORMAL_E2","Utilisasi kapasitas normal pembebanan minuman","Normal utilisation for beverage absorption","%","-","#KAP_NORMAL","PR-E6.3",ue="oh",bag=4)
    komersial("E2","#",ue="p")
    x_("KEDALUWARSA_E2","Minuman jadi kedaluwarsa atau rusak di gudang","Finished beverage expired or damaged in warehouse","%","p","#PENGHAPUSAN_PCT","PR-E6.4",bag=6)
    bersama("E2","#","mesin minuman nonsusu","the non-dairy beverage engine","jam orang langsung per mesin menurut rekap orang dan jam","PR-E6.3")
    cek_std("E2","#","PR-E5.5; PR-E6.4","PR-E5.5","PR-E6.3","R2C R-B",{"pers":"T3"})
    # --- unit economics per mesin
    ue2("E3","@",{"harga":("p","PR-E5.5","F1"),"biaya":("c","PR-E5.5","F4"),"margin":("m","PR-E5.5",""),"bahan":("rm","PR-E1.5","F5"),"rend":("y","PR-E4.1",""),
        "energi":("en","PR-E2.2","F7"),"upah":("lab","PR-E6.2","F6"),"ovh":("oh","PR-E6.3",""),"kredit":("cr","PR-E2.1","")},"unit")
    q_("KEMAS_UNIT_E3","Biaya kemasan per unit susu","Packaging cost per dairy unit","Rp/unit","(@BIAYA_BAHAN[p,m=kemasan primer susu] + @BIAYA_BAHAN[p,m=karton dan palet susu]) / @VOL_PROD[p]","p","PR-E4.3",ue="pk")
    ue2("E2","#",{"harga":("p","PR-E5.5",""),"biaya":("c","PR-E5.5",""),"margin":("m","PR-E5.5",""),"bahan":("rm","PR-E3.5",""),"rend":("y","PR-E4.1",""),
        "energi":("en","PR-E4.1",""),"upah":("lab","PR-E6.2",""),"ovh":("oh","PR-E6.3","")},"unit")
    q_("KEMAS_UNIT_E2","Biaya kemasan per unit minuman","Packaging cost per beverage unit","Rp/unit","(#BIAYA_BAHAN[p,m=kemasan primer minuman] + #BIAYA_BAHAN[p,m=karton minuman]) / #VOL_PROD[p]","p","PR-E4.3",ue="pk")
    # --- peta FSLI (jumlah dua mesin)
    f_(1,"Pendapatan usaha",dua(P_PDPT),"PR-E5.5")
    f_(2,"Persediaan bahan baku (susu, gula, konsentrat) dan kemasan",dua(P_BAHAN_BS),"PR-E1.5; PR-E3.1")
    f_(3,"Barang dalam proses",dua(P_WIP),"PR-E2.4; PR-E3.5")
    f_(4,"Persediaan barang jadi",dua(P_JADI),"PR-E5.5; PR-E6.4")
    f_(5,"Beban pokok – bahan baku",dua(P_BHN),"PR-E1.5; PR-E3.5")
    f_(6,"Beban pokok – upah langsung",dua(P_UPAH),"PR-E6.2")
    f_(7,"Beban pokok – overhead (uap, listrik, pendingin, penyusutan)",dua(P_OVH),"PR-E2.2; PR-E6.3")
    f_(8,"Beban pokok – loss produksi dan afkir",dua(P_AFKIR),"PR-E4.2; PR-E5.4")
    f_("IDLE","Beban kapasitas tidak terpakai","@IDLE + #IDLE","PR-E6.3")
    f_("IKT","Persediaan produk ikutan (krim)",P_IKT_BS,"PR-E2.1")
    lewat("PR-E1.4","","NONKEUANGAN","penolakan susu terjadi sebelum bongkar sehingga tidak menjadi biaya atau persediaan; dicatat per peternak di siklus P2P")
    lewat("PR-E3.2","","NONKEUANGAN","pengukuran Brix dan pH adalah uji mutu; dampak uang gula berlebih masuk lewat BRIX_LEBIH_E2")
    lewat("PR-E5.2","","NONKEUANGAN","pelepasan batch UHT adalah keputusan mutu; waktu tahannya masuk lewat HARI_INKUBASI_E3")

# ======================= PRD-15 keramik dan sanitasi =======================
def prd15():
    mulai("PRD-15")
    G1,G2,G3,G4,G5 = "giling dan spray dryer","press","glasir dan dekorasi","kiln","sortir"
    d_("PRODUK_E3","Anggota produk ubin (mesin konversi yield)","Tile product members (yield engine)","p","E3","PR-E7.6","ubin keramik; ubin granit porselen", pem("E3","ubin; satuan unit adalah meter persegi setara"))
    d_("STASIUN_E3","Anggota tahap ubin","Tile stage members","s","E3","PR-E2.2; PR-E3.2; PR-E5.1; PR-E6.1; PR-E7.2",f"{G1}; {G2}; {G3}; {G4}; {G5}","urutan hulu ke hilir",bag=2)
    d_("BAHAN_E3","Anggota bahan ubin","Tile material members","m","E3","PR-E1.2; PR-E2.1","tanah liat; feldspar; pasir silika dan frit; glasir; tinta digital; kemasan dan karton ubin","bahan ubin saja",bag=5)
    d_("KANAL_E3","Anggota kanal ubin","Tile channel members","c","E3","R2C R-B","toko bangunan dan distributor; proyek dan pengembang","kanal sama dengan mesin lain; volume dibagi menurut pemilik produk")
    d_("ENERGI_E3","Anggota energi ubin","Tile energy members","j","E3","PR-E6.1","gas; listrik","energi proses ubin",bag=6)
    d_("IKUTAN_E3","Anggota produk ikutan ubin","Tile by-product members","b","E3","PR-E7.2; PR-E7.5","ubin grade kedua; afal dan pecahan","hanya mesin konversi yield; varian dekorasi dan potong belum dimodelkan",bag=6)
    d_("PRODUK_E2","Anggota produk sanitasi (mesin resep tetap)","Sanitaryware product members (fixed-recipe engine)","p","E2","PR-E4.4","kloset; wastafel dan perlengkapan", pem("E2","sanitasi; satuan unit adalah buah"))
    d_("STASIUN_E2","Anggota tahap sanitasi","Sanitaryware stage members","s","E2","PR-E4.2; PR-E4.3; PR-E5.1; PR-E6.1; PR-E7.2","slip casting; pengeringan dan rapikan; glasir sanitasi; pembakaran sanitasi; sortir sanitasi","urutan hulu ke hilir",bag=2)
    d_("BAHAN_E2","Anggota bahan sanitasi","Sanitaryware material members","m","E2","PR-E1.2; PR-E4.1","slip tanah liat dan kaolin; feldspar dan silika sanitasi; glasir sanitasi; cetakan gips; kemasan sanitasi","bahan sanitasi saja",bag=5)
    d_("KANAL_E2","Anggota kanal sanitasi","Sanitaryware channel members","c","E2","R2C R-B","toko bangunan dan distributor; proyek dan pengembang","kanal sama dengan mesin lain; volume dibagi menurut pemilik produk")
    d_("ENERGI_E2","Anggota energi sanitasi","Sanitaryware energy members","j","E2","PR-E6.1","gas; listrik","energi proses sanitasi",bag=6)
    # --- ubin: penerimaan, body, spray dryer
    terima("E3","@",LK15)
    x_("KELOMPOK_BAHAN_E3","Kelompok bahan ubin","Tile material group","teks","m","","PR-E2.1",ars="TEKS",cat="BODY; GLASIR; KEMASAN")
    x_("KG_BODY_M2","Kg body kering per meter persegi setara","Dry body kg per equivalent square metre","kg/m²","p","","PR-E2.1",ue="mat",src="Resep body")
    x_("PORSI_BODY","Porsi bahan dalam resep body","Material share in body recipe","%","p,m","","PR-E2.1",ue="mat",src="Resep body")
    q_("RESEP_BODY_E3","Bahan body per meter persegi masuk","Body material per input square metre","kg/m²","$PORSI_BODY[p,m: $KELOMPOK_BAHAN_E3=BODY] * $KG_BODY_M2[p]","p,m","PR-E2.1",masuk="@RESEP_MASUK[p,m: $KELOMPOK_BAHAN_E3=BODY]",ue="mat",bag=5,cat="Mengisi baris bahan body")
    x_("GAS_SPRAY","Gas spray dryer per meter persegi setara","Spray dryer gas per equivalent square metre","m³/m²","p","@ENERGI_UNIT[p,s=giling dan spray dryer,j=gas]","PR-E2.3",ue="gas",src="Meter gas spray dryer",bag=6)
    x_("LISTRIK_GILING","Listrik giling per meter persegi setara","Milling electricity per equivalent square metre","kWh/m²","p","@ENERGI_UNIT[p,s=giling dan spray dryer,j=listrik]","PR-E2.2",src="Meter listrik giling",bag=6)
    x_("SUSUT_BODY","Susut serbuk body dan kadar air","Body powder loss and moisture","%","p","","PR-E2.6",ue="yield",src="Timbang serbuk",bag=6)
    q_("REND_BODY","Rendemen giling dan spray dryer","Milling and spray dryer yield","%","L1.0.SATU - $SUSUT_BODY[p]","p","PR-E2.6",masuk="@REND_PCT[p,s=giling dan spray dryer]",ue="yield")
    x_("JAM_GILING","Jam mesin giling dan spray dryer per meter persegi masuk","Mill and spray dryer hours per input square metre","jam/m²","p","@JAM_MESIN_UNIT[p,s=giling dan spray dryer]","PR-E2.2",bag=2)
    # --- press
    x_("KETUKAN_JAM","Ketukan press per jam","Press strokes per hour","ketukan/jam","-","","PR-E3.2",bag=2)
    x_("KEPING_KETUKAN","Keping per ketukan","Pieces per stroke","keping/ketukan","-","","PR-E3.2",bag=2)
    x_("M2_KEPING","Meter persegi per keping","Square metres per piece","m²/keping","-","","PR-E3.2",bag=2)
    q_("KAP_PRESS","Kapasitas press per jam per lini","Press capacity per line-hour","m²/jam","$KETUKAN_JAM * $KEPING_KETUKAN * $M2_KEPING","-","PR-E3.2",masuk="@KAP_JAM[s=press]",ue="cap",bag=2)
    x_("HENTI_PRESS","Waktu ganti cetakan dan henti press","Die change and press downtime","%","-","@HENTI_PCT[s=press]","PR-E3.1",src="Catatan ganti cetakan",bag=2)
    x_("JAM_PRESS","Jam press per meter persegi masuk","Press hours per input square metre","jam/m²","p","@JAM_MESIN_UNIT[p,s=press]","PR-E3.4",bag=2)
    x_("REJECT_MENTAH","Reject ubin mentah retak atau pecah","Cracked or broken green tile reject","%","p","","PR-E3.3",ue="yield",src="Catatan reject press",bag=6)
    x_("PORSI_DAUR_MENTAH","Porsi reject mentah dikembalikan ke silo","Green reject share returned to silo","%","p","","PR-E3.3",bag=6)
    q_("REND_PRESS","Rendemen press","Press yield","%","L1.0.SATU - $REJECT_MENTAH[p]","p","PR-E3.3",masuk="@REND_PCT[p,s=press]",ue="yield")
    # --- glasir
    x_("GLASIR_M2","Glasir per meter persegi barang jadi","Glaze per finished square metre","kg/m²","p","@RESEP_KELUAR[p,m=glasir]","PR-E5.1",ue="mat",src="Catatan glasir",bag=5)
    x_("TINTA_M2","Tinta digital per meter persegi barang jadi","Digital ink per finished square metre","liter/m²","p","@RESEP_KELUAR[p,m=tinta digital]","PR-E5.1",ue="mat",src="Catatan tinta",bag=5)
    x_("KEMASAN_M2","Kemasan dan karton per meter persegi barang jadi","Packaging per finished square metre","satuan/m²","p","@RESEP_KELUAR[p,m=kemasan dan karton ubin]","PR-E7.6",bag=5)
    x_("HARGA_DASAR_SERI","Harga daftar dasar per meter persegi","Base list price per square metre","Rp/m²","p","","PR-E5.3",ue="seri",src="Daftar harga seri",bag=3)
    x_("PREMIUM_SERI","Premi harga seri granit, ukuran besar, dan motif","Price premium for granite, large-size and design series","%","p","","PR-E5.3",ue="seri",bag=3)
    q_("HARGA_SERI","Harga daftar per meter persegi setelah premi seri","List price per square metre after series premium","Rp/m²","$HARGA_DASAR_SERI[p] * (L1.0.SATU + $PREMIUM_SERI[p])","p","PR-E5.3",masuk="@HARGA",ue="seri",bag=3,cat="Sama untuk semua kanal produk itu")
    # --- kiln
    x_("GAS_KILN","Gas kiln per meter persegi masuk","Kiln gas per input square metre","m³/m²","p","@ENERGI_UNIT[p,s=kiln,j=gas]","PR-E6.1",ue="gas",src="Meter gas kiln",bag=6)
    x_("HARGA_ENERGI_E3","Harga energi ubin per jenis","Tile energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E6.1",ue="gas",src="Tagihan gas dan listrik",bag=6)
    x_("KAP_KILN","Kapasitas kiln per jam per lini","Kiln capacity per line-hour","m²/jam","-","@KAP_JAM[s=kiln]","PR-E6.2",ue="kl",bag=2)
    x_("HENTI_KILN","Celah kosong dan henti kiln","Kiln empty gaps and downtime","%","-","@HENTI_PCT[s=kiln]","PR-E6.2",ue="kl",src="Catatan celah kosong",bag=2)
    x_("JAM_KILN","Jam kiln per meter persegi masuk","Kiln hours per input square metre","jam/m²","p","@JAM_MESIN_UNIT[p,s=kiln]","PR-E6.1",bag=2)
    x_("SUSUT_BAKAR","Susut bakar retak atau pecah di kiln","Firing breakage loss","%","p","","PR-E6.5",ue="yield",src="Catatan keluar kiln",bag=6)
    q_("REND_BAKAR","Rendemen bakar","Firing yield","%","L1.0.SATU - $SUSUT_BAKAR[p]","p","PR-E6.5",masuk="@REND_PCT[p,s=kiln]",ue="yield")
    q_("KILN_LOAD","Kiln load factor","Kiln load factor (firing capacity use)","%","@UTILISASI[s=kiln]","-","PR-E6.2",ue="kl",bag=2)
    # --- sortir
    x_("PORSI_GRADE_B","Porsi grade kedua dari keluaran kiln","Second-grade share of kiln output","%","p","@KOEF_IKUTAN[p,b=ubin grade kedua,s=sortir]","PR-E7.2",ue="mix",src="Catatan grading",bag=6)
    x_("PORSI_AFAL","Porsi afal dan pecahan tak bisa diproses ulang","Share of unrecoverable scrap","%","p","@KOEF_IKUTAN[p,b=afal dan pecahan,s=sortir]","PR-E7.5",src="Timbang afal",bag=6)
    x_("REGRIND_RATE","Porsi reject sortir didaur ulang","Sorting reject share regrind","%","p","","PR-E7.4",src="Catatan daur ulang",bag=6)
    x_("SAMPEL_UJI","Sampel uji destruktif","Destructive test samples","%","p","","PR-E7.6",bag=6)
    q_("REND_SORTIR","Rendemen sortir grade utama","Main-grade sorting yield","%","L1.0.SATU - $PORSI_GRADE_B[p] - $PORSI_AFAL[p] - $REGRIND_RATE[p] - $SAMPEL_UJI[p]","p","PR-E7.2; PR-E7.6",masuk="@REND_PCT[p,s=sortir]",ue="yield")
    q_("REWORK_E3","Porsi daur ulang menggantikan bahan baru","Recycled share replacing new material","%","$REJECT_MENTAH[p] * $PORSI_DAUR_MENTAH[p] + $REGRIND_RATE[p]","p","PR-E3.3; PR-E7.4",masuk="@REWORK_PCT",ue="yield",cat="Nilai daur ulang sama dengan bahan baru yang dihemat")
    x_("HARGA_GRADE_B","Harga ubin grade kedua per meter persegi","Second-grade tile price per square metre","Rp/m²","-","@HARGA_IKUTAN[b=ubin grade kedua]","PR-E7.2",ue="mix",bag=6)
    x_("HARGA_AFAL","Nilai afal per meter persegi setara","Scrap value per equivalent square metre","Rp/m²","-","@HARGA_IKUTAN[b=afal dan pecahan]","PR-E7.5",src="Daftar harga afal",bag=6)
    x_("BIAYA_IKUT_E3","Biaya olah dan jual produk ikutan ubin","Tile by-product handling and selling cost","%","b","@BIAYA_IKUTAN_PCT","PR-E7.5",bag=6)
    # --- upah, overhead, komersial
    x_("JAM_ORANG_E3","Jam orang per meter persegi masuk per tahap ubin","Labour hours per input square metre by tile stage","jam/m²","p,s","@JAM_ORANG_UNIT","PR-E8.1",ue="lab",src="Rekap upah per bagian",bag=9)
    x_("KAP_NORMAL_E3","Utilisasi kapasitas normal pembebanan ubin","Normal utilisation for tile absorption","%","-","@KAP_NORMAL","PR-E8.3",bag=4)
    q_("OVH_TETAP_E3","Overhead tetap terserap per meter persegi","Absorbed fixed overhead per square metre","Rp/m²","JUMLAH_g(@TETAP_DISERAP[g]) / JUMLAH_p(@VOL_PROD[p])","-","PR-E8.3",ue="fix",bag=4)
    komersial("E3","@")
    # --- sanitasi (mesin resep tetap)
    terima("E2","#",LK15)
    x_("KELOMPOK_BAHAN_E2","Kelompok bahan sanitasi","Sanitaryware material group","teks","m","","PR-E4.1",ars="TEKS",cat="SLIP; GLASIR; KEMASAN; CETAKAN")
    x_("BERAT_SLIP","Kg slip kering per unit sanitasi","Dry slip kg per sanitaryware unit","kg/unit","p","","PR-E4.1",ue="mat",src="Resep slip")
    x_("PORSI_SLIP","Porsi bahan dalam resep slip","Material share in slip recipe","%","p,m","","PR-E4.1",ue="mat",src="Resep slip")
    q_("RESEP_SLIP","Bahan slip per unit masuk","Slip material per input unit","kg/unit","$PORSI_SLIP[p,m: $KELOMPOK_BAHAN_E2=SLIP] * $BERAT_SLIP[p]","p,m","PR-E4.1",masuk="#RESEP[p,m: $KELOMPOK_BAHAN_E2=SLIP]",ue="mat",bag=5,cat="Mengisi baris bahan slip")
    x_("UMUR_TUANG","Umur cetakan dalam jumlah tuang","Mould life in pours","tuang/cetakan","p","","PR-E4.1",ue="fix",fref="F8",src="Catatan umur cetakan",bag=5)
    q_("RESEP_CETAKAN","Cetakan gips terpakai per unit dituang","Plaster mould consumed per poured unit","cetakan/unit","L1.0.SATU / $UMUR_TUANG[p]","p","PR-E4.1",masuk="#RESEP[p,m=cetakan gips]",ue="fix",fref="F8",bag=5,cat="Biaya cetakan per unit = harga cetakan dibagi umur tuang")
    x_("GLASIR_UNIT","Glasir per unit masuk","Glaze per input unit","kg/unit","p","#RESEP[p,m=glasir sanitasi]","PR-E5.1",ue="mat",src="Catatan glasir",bag=5)
    x_("KEMASAN_UNIT_E2","Kemasan per unit masuk","Packaging per input unit","satuan/unit","p","#RESEP[p,m=kemasan sanitasi]","PR-E7.6",bag=5)
    x_("TUANG_REJECT","Reject tuang","Casting reject","%","p","#REJECT_PCT[p,s=slip casting]","PR-E4.4",src="Catatan cetakan",bag=6)
    x_("RETAK_KERING","Reject retak kering","Dry crack reject","%","p","#REJECT_PCT[p,s=pengeringan dan rapikan]","PR-E4.3",ue="yield",src="Catatan retak kering",bag=6)
    x_("REJECT_GLASIR_E2","Reject glasir dan warna","Glaze and colour reject","%","p","#REJECT_PCT[p,s=glasir sanitasi]","PR-E5.2",bag=6)
    x_("REJECT_BAKAR_E2","Reject bakar sanitasi","Sanitaryware firing reject","%","p","#REJECT_PCT[p,s=pembakaran sanitasi]","PR-E6.5",ue="yield",bag=6)
    x_("REJECT_SORTIR_E2","Reject sortir sanitasi","Sanitaryware sorting reject","%","p","#REJECT_PCT[p,s=sortir sanitasi]","PR-E7.2",bag=6)
    x_("DAUR_SLIP","Porsi reject mentah digiling ulang menjadi slip","Green reject share re-milled into slip","%","p","#REWORK_PCT","PR-E4.3",bag=6)
    x_("GRADE_B_E2","Porsi reject terjual sebagai produk grade kedua","Reject share sold as second-grade product","%","p","#GRADE2_PCT","PR-E7.2",ue="mix",bag=6)
    x_("NRV_B_E2","Harga bersih produk grade kedua sanitasi","Second-grade sanitaryware net price","Rp/unit","p","#NRV_GRADE2","PR-E7.2",ue="mix",bag=6)
    x_("GAS_SAN","Gas pembakaran per unit keluar tahap bakar","Firing gas per unit leaving firing stage","m³/unit","p","#ENERGI_UNIT[p,s=pembakaran sanitasi,j=gas]","PR-E6.1",ue="gas",src="Meter gas kiln sanitasi",bag=6)
    x_("LISTRIK_SLIP","Listrik slip per unit keluar tahap tuang","Slip electricity per unit leaving casting stage","kWh/unit","p","#ENERGI_UNIT[p,s=slip casting,j=listrik]","PR-E2.2",bag=6)
    x_("HARGA_ENERGI_E2","Harga energi sanitasi per jenis","Sanitaryware energy price by type","Rp/satuan","j","#HARGA_ENERGI","PR-E6.1",ue="gas",bag=6)
    x_("TUANG_CETAKAN_HARI","Tuang per cetakan per hari","Pours per mould per day","tuang/hari","-","","PR-E4.2",bag=2)
    x_("CETAKAN_AKTIF","Jumlah cetakan aktif","Active moulds","cetakan","-","","PR-E4.1",bag=2)
    q_("KAP_CAST","Kapasitas tuang per jam per lini","Casting capacity per line-hour","unit/jam","$TUANG_CETAKAN_HARI * $CETAKAN_AKTIF / (#LINI[s=slip casting] * #SHIFT[s=slip casting] * #JAM_SHIFT[s=slip casting])","-","PR-E4.2",masuk="#KAP_JAM[s=slip casting]",ue="cap",bag=2)
    x_("KAP_KILN_E2","Kapasitas kiln sanitasi per jam per lini","Sanitaryware kiln capacity per line-hour","unit/jam","-","#KAP_JAM[s=pembakaran sanitasi]","PR-E6.2",ue="kl",bag=2)
    x_("HENTI_KILN_E2","Celah kosong dan henti kiln sanitasi","Sanitaryware kiln gaps and downtime","%","-","#HENTI_PCT[s=pembakaran sanitasi]","PR-E6.2",ue="kl",bag=2)
    x_("JAM_KILN_E2","Jam kiln sanitasi per unit masuk","Sanitaryware kiln hours per input unit","jam/unit","p","#JAM_MESIN_UNIT[p,s=pembakaran sanitasi]","PR-E6.1",bag=2)
    q_("KILN_LOAD_E2","Kiln load factor sanitasi","Sanitaryware kiln load factor","%","#UTILISASI[s=pembakaran sanitasi]","-","PR-E6.2",ue="kl",bag=2)
    x_("JAM_ORANG_E2","Jam orang per unit masuk per tahap sanitasi","Labour hours per input unit by sanitaryware stage","jam/unit","p,s","#JAM_ORANG_UNIT","PR-E8.1",ue="lab",bag=9)
    x_("KAP_NORMAL_E2","Utilisasi kapasitas normal pembebanan sanitasi","Normal utilisation for sanitaryware absorption","%","-","#KAP_NORMAL","PR-E8.3",bag=4)
    q_("OVH_TETAP_E2","Overhead tetap terserap per unit sanitasi","Absorbed fixed overhead per sanitaryware unit","Rp/unit","JUMLAH_g(#TETAP_DISERAP[g]) / JUMLAH_p(#VOL_PROD[p])","-","PR-E8.3",ue="fix",bag=4)
    komersial("E2","#")
    # --- aktual dan cek
    a_("M2_MASUK_AKT","Meter persegi masuk tahap pertama aktual (ubin)","Actual input square metres, tiles","m²","p","PR-E7.6","Catatan produksi")
    a_("M2_BAIK_AKT","Meter persegi baik aktual (ubin)","Actual good square metres, tiles","m²","p","PR-E7.6","Catatan produksi")
    a_("M2_REJECT_AKT","Meter persegi reject dan ikutan aktual (ubin)","Actual reject and by-product square metres, tiles","m²","p","PR-E7.2","Catatan grading")
    a_("M2_SUSUT_AKT","Meter persegi susut aktual (ubin)","Actual loss square metres, tiles","m²","p","PR-E7.5","Hitung fisik akhir bulan")
    c_("CEK_KUANTITAS_E3","Cek input dikurangi baik, reject, dan susut (ubin)","Input less good, reject and loss check, tiles","m²","$M2_MASUK_AKT[p] - $M2_BAIK_AKT[p] - $M2_REJECT_AKT[p] - $M2_SUSUT_AKT[p]","p","T2","PR-E7.6",cat="Hanya bulan AKTUAL")
    a_("UNIT_MASUK_AKT","Unit masuk tuang aktual (sanitasi)","Actual units poured, sanitaryware","unit","p","PR-E4.4","Catatan cetakan")
    a_("UNIT_BAIK_AKT","Unit baik aktual (sanitasi)","Actual good units, sanitaryware","unit","p","PR-E7.6","Catatan produksi")
    a_("UNIT_REJECT_AKT","Unit reject dan grade kedua aktual (sanitasi)","Actual reject and second-grade units, sanitaryware","unit","p","PR-E7.2","Catatan grading")
    a_("UNIT_SUSUT_AKT","Unit susut aktual (sanitasi)","Actual loss units, sanitaryware","unit","p","PR-E7.5","Hitung fisik akhir bulan")
    c_("CEK_KUANTITAS_E2","Cek unit dituang dikurangi baik, reject, dan susut (sanitasi)","Poured less good, reject and loss check, sanitaryware","unit","$UNIT_MASUK_AKT[p] - $UNIT_BAIK_AKT[p] - $UNIT_REJECT_AKT[p] - $UNIT_SUSUT_AKT[p]","p","T2","PR-E7.6",cat="Hanya bulan AKTUAL")
    a_("GAS_TAGIHAN_AKT","Gas menurut tagihan bulan","Gas per monthly invoice","m³","-","PR-E6.1","Tagihan gas")
    c_("CEK_GAS","Cek gas model sama dengan tagihan gas","Model gas vs gas invoice check","m³",
       "JUMLAH_p(@INPUT_STASIUN[p,s=giling dan spray dryer] * @ENERGI_UNIT[p,s=giling dan spray dryer,j=gas]) + JUMLAH_p(@INPUT_STASIUN[p,s=kiln] * @ENERGI_UNIT[p,s=kiln,j=gas]) + JUMLAH_p(#OUTPUT_STASIUN[p,s=pembakaran sanitasi] * #ENERGI_UNIT[p,s=pembakaran sanitasi,j=gas]) - $GAS_TAGIHAN_AKT","-","T5","PR-E2.3; PR-E6.1",cat="Hanya bulan AKTUAL")
    bersama("E3","@","mesin ubin","the tile engine","jam orang langsung per mesin menurut rekap upah per bagian","PR-E8.3")
    bersama("E2","#","mesin sanitasi","the sanitaryware engine","jam orang langsung per mesin menurut rekap upah per bagian","PR-E8.3")
    cek_std("E3","@","PR-E7.6; PR-E8.7","PR-E7.6","PR-E8.3","R2C R-B",{"pers":"","pindah":"T1","alok":"T4","pdpt":"T3"},"m²")
    cek_std("E2","#","PR-E7.6; PR-E8.7","PR-E7.6","PR-E8.3","R2C R-B",{"pers":"","pindah":"T1","alok":"T4","pdpt":"T3"})
    q_("UNIT_CASH_E3","Biaya tunai per meter persegi terjual","Cash cost per square metre sold","Rp/m²","(JUMLAH_p(@HPP[p]) - @POOL_PENY) / JUMLAH_p(@VOL_JUAL_P[p])","-","PR-E8.7")
    q_("UNIT_CASH_E2","Biaya tunai per unit sanitasi terjual","Cash cost per sanitaryware unit sold","Rp/unit","(JUMLAH_p(#HPP[p]) - #POOL_PENY) / JUMLAH_p(#VOL_JUAL_P[p])","-","PR-E8.7")
    # --- unit economics
    ue2("E3","@",{"harga":("asp","PR-E7.6","F1"),"biaya":("cogs","PR-E8.4","F6"),"margin":("gm","PR-E8.4",""),"bahan":("mat","PR-E5.3","F2"),"rend":("yield","PR-E7.6",""),
        "energi":("gas","PR-E6.5","F4"),"upah":("lab","PR-E8.1","F3"),"ovh":("fix","PR-E8.3",""),"util":("cap","PR-E8.3",""),"vol":("vol","PR-E7.6","")},"m²")
    ue2("E2","#",{"harga":("asp","PR-E7.6",""),"biaya":("cogs","PR-E8.4",""),"margin":("gm","PR-E8.4",""),"bahan":("mat","PR-E5.1",""),"rend":("yield","PR-E7.6",""),
        "energi":("gas","PR-E6.1",""),"upah":("lab","PR-E8.1",""),"ovh":("fix","PR-E8.3",""),"util":("cap","PR-E8.3",""),"vol":("vol","PR-E7.6","")},"unit")
    f_(1,"Pendapatan usaha",dua(P_PDPT),"PR-E7.6")
    f_(2,"Beban pokok penjualan – bahan baku",dua(P_BHN),"PR-E1.6")
    f_(3,"Beban pokok penjualan – upah langsung",dua(P_UPAH),"PR-E8.1")
    f_(4,"Beban pokok penjualan – overhead pabrik (energi, perawatan, penyusutan)",dua(P_OVH),"PR-E8.2; PR-E8.3")
    f_(5,"Beban pokok – biaya kapasitas menganggur","@IDLE + #IDLE","PR-E8.3")
    f_(6,"Persediaan bahan baku, BDP, dan barang jadi",dua(P_BAHAN_BS + " + " + P_WIP + " + " + P_JADI),"PR-E1.7; PR-E7.6; PR-E8.4")
    f_(7,"Pendapatan lain-lain – penjualan afal","JUMLAH_b(@PDPT_IKUTAN[b]) + JUMLAH_p(#PDPT_GRADE2[p])","PR-E7.5")
    f_(8,"Aset tetap – cetakan (atau perlengkapan habis pakai)","JUMLAH_p(#BIAYA_BAHAN[p,m=cetakan gips])","PR-E4.1")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E7.2")
    lewat("PR-E1.1","","NONKEUANGAN","pencocokan surat jalan dengan pesanan beli adalah kontrol dokumen; nilainya masuk lewat harga landed")
    lewat("PR-E2.5","","NONKEUANGAN","penahanan serbuk di silo menyesuaikan kadar air; dampak uang masuk lewat susut body")
    lewat("PR-E5.2","","NONKEUANGAN","pemeriksaan warna terhadap master adalah uji mutu; dampaknya masuk lewat reject sortir")
    lewat("PR-E7.1","","NONKEUANGAN","pengambilan sampel uji adalah kontrol mutu; sampel destruktif masuk lewat SAMPEL_UJI")
    lewat("PR-E8.5","","NONKEUANGAN","keputusan menyelidiki selisih adalah tindakan")
    lewat("PR-E8.6","","BELUM","engine belum memecah selisih menjadi harga, pemakaian, efisiensi, dan volume; hanya varians produksi total; kandidat naik lapis")

# ======================= PRD-20 kayu dan mebel =======================
def prd20():
    mulai("PRD-20")
    PK = "papan kayu kering"; KT = "transfer ke produksi mebel"
    d_("PRODUK_E3","Anggota produk kayu olahan (mesin konversi yield)","Processed timber product members (yield engine)","p","E3","PR-E3.3",PK, "pemilik aliran kayu olahan: baris mesin L2.E3.*; satuan unit adalah meter kubik papan; pemakaian internal pabrik mebel dijual lewat kanal transfer")
    d_("STASIUN_E3","Anggota tahap kayu olahan","Timber stage members","s","E3","PR-E2.2; PR-E2.3; PR-E3.1; PR-E3.2","penggergajian; pengeringan kiln","urutan hulu ke hilir",bag=2)
    d_("BAHAN_E3","Anggota bahan kayu olahan","Timber material members","m","E3","PR-E1.2; PR-E2.2","kayu bulat; bahan penolong penggergajian","bahan hulu saja",bag=5)
    d_("KANAL_E3","Anggota kanal kayu olahan","Timber channel members","c","E3","R2C R-B",f"penjualan kayu olahan ke pihak luar; {KT}","kanal transfer hanya milik mesin konversi yield dan dikosongkan di mesin lain; parameter per kanal di lapis pertama untuk transfer dikosongkan karena tidak ditagih, tidak dikenai komisi, dan tidak berpajak")
    d_("ENERGI_E3","Anggota energi kayu olahan","Timber energy members","j","E3","PR-E3.1","listrik; panas boiler","energi proses kayu olahan",bag=6)
    d_("IKUTAN_E3","Anggota produk ikutan kayu olahan","Timber by-product members","b","E3","PR-E2.3","sebetan dan serbuk","hanya mesin konversi yield",bag=6)
    d_("PRODUK_E2","Anggota produk mebel (mesin resep tetap)","Furniture product members (fixed-recipe engine)","p","E2","PR-E4.1","mebel ruang makan; mebel ruang tidur; lemari dan rak", pem("E2","mebel; satuan unit adalah buah"))
    d_("STASIUN_E2","Anggota tahap mebel","Furniture stage members","s","E2","PR-E4.2; PR-E5.1; PR-E6.1","komponen; perakitan; ampelas dan finishing; kemas","urutan hulu ke hilir",bag=2)
    d_("BAHAN_E2","Anggota bahan mebel","Furniture material members","m","E2","PR-E1.2; PR-E4.1",f"{PK}; hardware dan fitting; lem; cat dan bahan finishing; amplas dan thinner; kemasan dan karton mebel","papan kayu kering datang dari mesin lain lewat transfer; bahan lain dibeli luar",bag=5)
    d_("KANAL_E2","Anggota kanal mebel","Furniture channel members","c","E2","R2C R-B","ekspor per kontainer; pembeli lokal dan toko mebel; proyek dan institusi","kanal penjualan luar saja")
    d_("ENERGI_E2","Anggota energi mebel","Furniture energy members","j","E2","PR-E4.2","listrik; udara tekan","energi proses mebel",bag=6)
    # --- transfer antar mesin
    q_("TRANSFER_HARGA","Harga transfer papan kering ke produksi mebel sama dengan biaya per meter kubik","Dry timber transfer price equals unit cost","Rp/m³",f"@HPP_UNIT[p={PK}] / (L1.0.SATU + L1.17.SKEN_HARGA)","-","PR-E3.3; PR-E4.6",masuk=f"@HARGA[p={PK},c={KT}]",bag=3,cat="Harga transfer ditetapkan sama dengan biaya per unit barang jadi mesin kayu olahan (setelah faktor skenario harga), sehingga tidak ada laba antar mesin di persediaan akhir dan tidak perlu eliminasi laba; sisi mesin mebel membeli pada harga yang sama")
    q_("TRANSFER_HARGA_E2","Harga papan kering di sisi mesin mebel","Dry timber price on furniture engine side","Rp/m³","$TRANSFER_HARGA * (L1.0.SATU + L1.17.SKEN_HARGA) / (L1.0.SATU + L1.17.SKEN_BAHAN)","-","PR-E4.6",masuk=f"#HARGA_LOKAL[m={PK}]",bag=5,cat="Faktor skenario disamakan agar kedua sisi sama")
    q_("TRANSFER_VOL","Volume transfer papan kering sama dengan pembelian mesin mebel","Dry timber transfer volume equals furniture purchases","m³",f"#BELI_UNIT[m={PK}] / (L1.0.SATU + L1.17.SKEN_VOL)","-","PR-E4.2",masuk=f"@VOL_JUAL[p={PK},c={KT}]",ars="KUANTITAS",bag=3,cat="Kuantitas keluar dari penggergajian sama dengan kuantitas masuk ke produksi mebel")
    c_("CEK_TRANSFER_KUANTITAS","Cek kuantitas transfer keluar sama dengan masuk","Transfer quantity out equals in check","m³",f"@VOL_JUAL_BP[p={PK},c={KT}] - #BELI_UNIT[m={PK}]","-","","PR-E4.2; PR-E3.3",bag=16)
    c_("CEK_TRANSFER_NILAI","Cek penjualan internal mesin kayu olahan sama dengan pembelian internal mesin mebel","Internal sales of timber engine equals internal purchases of furniture engine check","Rp","@IF_PDPT_INTERNAL - #BELI_RP[m=%s]" % PK,"-","","PR-E4.6",bag=16)
    # --- penerimaan bahan
    terima("E3","@",LK15)
    x_("KELOMPOK_BAHAN_E2","Kelompok bahan mebel menurut asal","Furniture material group by origin","teks","m","","PR-E4.1",ars="TEKS",cat="BELI; INTERNAL")
    terima("E2","#",LK15,sel="$KELOMPOK_BAHAN_E2=BELI")
    # --- penggergajian dan kiln (E3)
    x_("REND_GERGAJI","Rendemen gergaji papan terhadap kayu bulat","Sawing yield of boards on logs","%","p","@REND_PCT[p,s=penggergajian]","PR-E2.3",ue="ry",src="Tally sheet",bag=6)
    x_("SEBETAN_PCT","Porsi sebetan dan serbuk dari kayu bulat","Slab and sawdust share of logs","%","p","@KOEF_IKUTAN[p,b=sebetan dan serbuk,s=penggergajian]","PR-E2.3",src="Tally sheet",bag=6)
    x_("HARGA_SEBETAN","Harga sebetan dan serbuk","Slab and sawdust price","Rp/m³","-","@HARGA_IKUTAN[b=sebetan dan serbuk]","PR-E2.3",src="Daftar harga serbuk",bag=6)
    x_("BIAYA_SEBETAN","Biaya olah dan jual sebetan","Slab handling and selling cost","%","-","@BIAYA_IKUTAN_PCT[b=sebetan dan serbuk]","PR-E2.3",bag=6)
    x_("JAM_GERGAJI","Jam mesin gergaji per meter kubik kayu bulat","Saw hours per log cubic metre","jam/m³","p","@JAM_MESIN_UNIT[p,s=penggergajian]","PR-E2.2",bag=2)
    x_("SUSUT_KILN","Papan pecah atau melengkung setelah kiln","Boards cracked or warped after kiln","%","p","","PR-E3.2",ue="ry",src="Catatan keluar kiln",bag=6)
    q_("REND_KILN","Rendemen kiln","Kiln yield","%","L1.0.SATU - $SUSUT_KILN[p]","p","PR-E3.2",masuk="@REND_PCT[p,s=pengeringan kiln]",ue="ry")
    x_("JAM_KILN_M3","Jam kiln per meter kubik masuk","Kiln hours per input cubic metre","jam/m³","p","@JAM_MESIN_UNIT[p,s=pengeringan kiln]","PR-E3.1",ue="cap",bag=2)
    x_("BAKAR_BOILER","Bahan bakar boiler per meter kubik masuk kiln","Boiler fuel per cubic metre entering kiln","satuan energi/m³","p","@ENERGI_UNIT[p,s=pengeringan kiln,j=panas boiler]","PR-E3.1",src="Catatan boiler",bag=6)
    x_("HARGA_ENERGI_E3","Harga energi kayu olahan per jenis","Timber energy price by type","Rp/satuan","j","@HARGA_ENERGI","PR-E3.1",bag=6)
    x_("JAM_ORANG_E3","Jam orang per meter kubik masuk per tahap kayu olahan","Labour hours per input cubic metre by timber stage","jam/m³","p,s","@JAM_ORANG_UNIT","PR-E8.1",ue="lab",bag=9)
    x_("KAP_NORMAL_E3","Utilisasi kapasitas normal pembebanan kayu olahan","Normal utilisation for timber absorption","%","-","@KAP_NORMAL","PR-E8.3",bag=4)
    komersial("E3","@")
    a_("KAYU_BULAT_AKT","Kayu bulat masuk gergaji menurut tally","Logs into saw per tally","m³","p","PR-E2.2","Tally sheet")
    a_("PAPAN_AKT","Papan hasil menurut tally","Boards out per tally","m³","p","PR-E2.3","Tally sheet")
    a_("SEBETAN_AKT","Sebetan dan serbuk menurut tally","Slabs and sawdust per tally","m³","p","PR-E2.3","Tally sheet")
    c_("CEK_TALLY","Cek kayu bulat sama dengan papan ditambah sebetan dan serbuk","Logs equal boards plus slabs and sawdust check","m³","$KAYU_BULAT_AKT[p] - $PAPAN_AKT[p] - $SEBETAN_AKT[p]","p","T5","PR-E2.2; PR-E2.3",cat="Selisih adalah susut ukur; hanya bulan AKTUAL")
    # --- mebel (E2)
    x_("M3_BERSIH","Kayu bersih per unit menurut cutting list","Net timber per unit per cutting list","m³/unit","p","","PR-E4.1",ue="cl",src="Cutting list")
    x_("FAKTOR_SISA","Faktor sisa standar cutting list","Standard cutting list waste factor","x","p","","PR-E4.1",ue="cl",src="Cutting list")
    q_("BOM_KOTOR","Kayu kotor per unit masuk","Gross timber per input unit","m³/unit","$M3_BERSIH[p] * $FAKTOR_SISA[p]","p","PR-E4.1",masuk=f"#RESEP[p,m={PK}]",ue="wood",bag=5)
    x_("SELISIH_KAYU","Selisih pemakaian kayu terhadap cutting list","Timber usage variance against cutting list","%","-",f"#SELISIH_PAKAI[m={PK}]","PR-E4.6",ue="cl",src="Perintah kerja",bag=5)
    a_("M3_KELUAR_AKT","Papan dikeluarkan untuk perintah kerja","Boards issued to work orders","m³","p","PR-E4.2","Bon keluar papan",ue="cl",bag=5)
    a_("UNIT_KOMPONEN_AKT","Unit setara komponen jadi","Finished component unit equivalents","unit","p","PR-E4.3","Catatan komponen",bag=5)
    q_("KAYU_VS_BOM","Pemakaian kayu aktual terhadap cutting list","Actual timber use vs cutting list","x","$M3_KELUAR_AKT[p] / ($UNIT_KOMPONEN_AKT[p] * $BOM_KOTOR[p])","p","PR-E4.2",ue="cl",bag=5,cat="Hanya bulan AKTUAL")
    c_("CEK_BOM","Cek kayu dikeluarkan terhadap cutting list","Timber issued vs cutting list check","m³","$M3_KELUAR_AKT[p] - $UNIT_KOMPONEN_AKT[p] * $BOM_KOTOR[p]","p","","PR-E4.2",cat="Hanya bulan AKTUAL; selisih dijelaskan per perintah kerja")
    q_("BIAYA_KAYU_PAPAN","Biaya kayu bulat per meter kubik papan","Log cost per cubic metre of boards","Rp/m³","@BIAYA_BAHAN[p,m=kayu bulat] / @VOL_PROD[p]","p","PR-E2.6",ue="wood")
    x_("DAUR_REJECT_E2","Porsi reject dikembalikan ke tahap awal sebagai bahan daur ulang","Reject share returned as recycled material","%","p","#REWORK_PCT","PR-E7.4",bag=6)
    x_("REJECT_KOMPONEN","Reject komponen","Component reject","%","p","#REJECT_PCT[p,s=komponen]","PR-E4.3",ue="ry",src="Catatan mesin",bag=6)
    x_("REJECT_RAKIT","Reject perakitan","Assembly reject","%","p","#REJECT_PCT[p,s=perakitan]","PR-E5.3",bag=6)
    x_("REJECT_FINISH","Reject finishing tidak cocok sampel pembeli","Finishing reject failing buyer sample","%","p","#REJECT_PCT[p,s=ampelas dan finishing]","PR-E6.2",bag=6)
    x_("GRADE_KW_E2","Porsi reject terjual sebagai produk grade kedua","Reject share sold as second-grade product","%","p","#GRADE2_PCT","PR-E7.2",bag=6)
    x_("NRV_KW_E2","Harga bersih produk grade kedua mebel","Second-grade furniture net price","Rp/unit","p","#NRV_GRADE2","PR-E7.5",bag=6)
    x_("HARDWARE_UNIT","Hardware dan fitting per unit masuk","Hardware and fittings per input unit","pcs/unit","p","#RESEP[p,m=hardware dan fitting]","PR-E5.2",ue="hw",src="Bon hardware",bag=5)
    x_("LEM_UNIT","Lem per unit masuk","Glue per input unit","kg/unit","p","#RESEP[p,m=lem]","PR-E5.2",ue="hw",src="Bon lem",bag=5)
    x_("CAT_UNIT","Cat dan bahan finishing per unit sebelum ulang","Paint and finishing material per unit before redo","liter/unit","p","","PR-E6.1",ue="hw",src="Catatan cat",bag=5)
    x_("FINISH_ULANG","Porsi unit ulang finishing","Share of units refinished","%","p","","PR-E6.4",ue="hw",src="Catatan ulang finishing",bag=5)
    q_("CAT_TOTAL","Cat dan bahan finishing per unit termasuk ulang","Paint and finishing material per unit including redo","liter/unit","$CAT_UNIT[p] * (L1.0.SATU + $FINISH_ULANG[p])","p","PR-E6.1; PR-E6.4",masuk="#RESEP[p,m=cat dan bahan finishing]",ue="hw",bag=5)
    x_("AMPLAS_UNIT","Amplas dan thinner per unit masuk","Sandpaper and thinner per input unit","satuan/unit","p","#RESEP[p,m=amplas dan thinner]","PR-E6.1",ue="hw",bag=5)
    x_("KEMASAN_MEBEL","Kemasan dan karton per unit masuk","Packaging per input unit","satuan/unit","p","#RESEP[p,m=kemasan dan karton mebel]","PR-E7.6",bag=5)
    x_("JAM_RAKIT","Jam orang perakitan per unit masuk","Assembly labour hours per input unit","jam/unit","p","#JAM_ORANG_UNIT[p,s=perakitan]","PR-E5.3",ue="lab",src="Catatan jam tukang",bag=9)
    x_("JAM_KOMPONEN","Jam orang komponen per unit masuk","Component labour hours per input unit","jam/unit","p","#JAM_ORANG_UNIT[p,s=komponen]","PR-E4.3",ue="lab",bag=9)
    x_("JAM_FINISH_DASAR","Jam orang finishing per unit sebelum ulang","Finishing labour hours per unit before redo","jam/unit","p","","PR-E6.4",ue="lab",bag=9)
    q_("JAM_FINISH","Jam orang finishing per unit termasuk ulang","Finishing labour hours per unit including redo","jam/unit","$JAM_FINISH_DASAR[p] * (L1.0.SATU + $FINISH_ULANG[p])","p","PR-E6.4",masuk="#JAM_ORANG_UNIT[p,s=ampelas dan finishing]",ue="lab",bag=9)
    x_("JAM_KEMAS_E2","Jam orang kemas per unit masuk","Packing labour hours per input unit","jam/unit","p","#JAM_ORANG_UNIT[p,s=kemas]","PR-E7.6",bag=9)
    x_("BASIS_UPAH_RAKIT","Basis upah tahap perakitan","Assembly stage wage basis","teks","-","#BASIS_UPAH[s=perakitan]","PR-E5.1",ars="TEKS",bag=9,cat="JAM; BORONG; BULANAN")
    x_("TARIF_BORONG_RAKIT","Tarif borongan perakitan per unit keluar","Assembly piece rate per output unit","Rp/unit","-","#TARIF_BORONG[s=perakitan]","PR-E5.1",ue="lab",src="Daftar tarif borongan",bag=9)
    x_("JAM_MESIN_KOMP","Jam mesin komponen per unit masuk","Component machine hours per input unit","jam/unit","p","#JAM_MESIN_UNIT[p,s=komponen]","PR-E4.2",ue="oh",bag=2)
    x_("LISTRIK_E2","Listrik mesin per unit keluar tahap komponen","Machine electricity per unit leaving component stage","kWh/unit","p","#ENERGI_UNIT[p,s=komponen,j=listrik]","PR-E8.2",bag=6)
    x_("HARGA_ENERGI_E2","Harga energi mebel per jenis","Furniture energy price by type","Rp/satuan","j","#HARGA_ENERGI","PR-E8.2",bag=6)
    x_("KAP_NORMAL_E2","Utilisasi kapasitas normal pembebanan mebel","Normal utilisation for furniture absorption","%","-","#KAP_NORMAL","PR-E8.3",ue="oh",bag=4)
    x_("HARGA_KONTRAK_USD","Harga kontrak pembeli ekspor per unit dalam dolar","Export buyer contract price per unit in dollars","USD/unit","p","","R2C R-B",ue="fob",src="Kontrak pembeli",bag=3)
    q_("HARGA_FOB","Harga ekspor per unit dalam rupiah","Export price per unit in rupiah","Rp/unit","$HARGA_KONTRAK_USD[p] * L1.1.KURS","p","R2C R-B",masuk="#HARGA[p,c=ekspor per kontainer]",ue="fob",bag=3)
    komersial("E2","#")
    q_("MARGIN_MODEL","Margin kotor per model","Gross margin per model","%","#MARGIN_PCT[p]","p","PR-E8.4",ue="mdl")
    q_("OVH_UNIT_TETAP_E2","Overhead tetap terserap per unit mebel","Absorbed fixed overhead per furniture unit","Rp/unit","JUMLAH_g(#TETAP_DISERAP[g]) / JUMLAH_p(#VOL_PROD[p])","-","PR-E8.3",ue="oh",bag=4)
    q_("OVH_TETAP_E3","Overhead tetap terserap per meter kubik papan","Absorbed fixed overhead per cubic metre of boards","Rp/m³","JUMLAH_g(@TETAP_DISERAP[g]) / JUMLAH_p(@VOL_PROD[p])","-","PR-E8.3",ue="oh",bag=4)
    q_("KAYU_UNIT_E2","Biaya kayu per unit mebel","Timber cost per furniture unit","Rp/unit",f"#BIAYA_BAHAN[p,m={PK}] / #VOL_PROD[p]","p","PR-E4.6",ue="wood")
    q_("HARDWARE_RP_E2","Biaya hardware, lem, cat per unit mebel","Hardware, glue and paint cost per furniture unit","Rp/unit","(#BIAYA_BAHAN[p,m=hardware dan fitting] + #BIAYA_BAHAN[p,m=lem] + #BIAYA_BAHAN[p,m=cat dan bahan finishing]) / #VOL_PROD[p]","p","PR-E5.2; PR-E6.5",ue="hw")
    bersama("E3","@","mesin kayu olahan","the timber engine","jam orang langsung per mesin menurut rekap upah per bagian","PR-E8.3")
    bersama("E2","#","mesin mebel","the furniture engine","jam orang langsung per mesin menurut rekap upah per bagian","PR-E8.3")
    x_("PORSI_INTERNAL_E3","Porsi penjualan kanal transfer yang dieliminasi sebagai penjualan internal","Share of transfer channel sales eliminated as internal","%","-",f"@PORSI_INTERNAL[c={KT}]","PR-E3.3; PR-E4.6",bag=3,
       cat="Seluruh penjualan kanal transfer ke produksi mebel adalah penjualan internal; lapis umum mengeliminasi pendapatan, beban pokok, piutang, PPN, dan pembelian; kuantitas keluar sama dengan masuk dijaga CEK_TRANSFER_KUANTITAS")
    cek_std("E3","@","PR-E8.7","PR-E8.4","PR-E8.3","R2C R-B",{"pers":"","pindah":"T1","alok":"T4","pdpt":"T3"},"m³")
    cek_std("E2","#","PR-E8.7","PR-E8.4","PR-E8.3","R2C R-B",{"pers":"","pindah":"T1","alok":"T4","pdpt":"T3"})
    a_("INPUT_AKT_E3","Kayu masuk tahap pertama aktual","Actual input at first stage","m³","p","PR-E7.6","Catatan produksi")
    a_("BAIK_AKT_E3","Papan baik aktual","Actual good boards","m³","p","PR-E7.6","Catatan produksi")
    a_("REJECT_AKT_E3","Papan reject dan ikutan aktual","Actual reject and by-product boards","m³","p","PR-E7.2","Catatan grading")
    a_("SUSUT_AKT_E3","Susut aktual kayu olahan","Actual timber loss","m³","p","PR-E7.5","Hitung fisik akhir bulan")
    c_("CEK_KUANTITAS_E3","Cek input dikurangi baik, reject, dan susut (kayu olahan)","Input less good, reject and loss check, timber","m³","$INPUT_AKT_E3[p] - $BAIK_AKT_E3[p] - $REJECT_AKT_E3[p] - $SUSUT_AKT_E3[p]","p","T2","PR-E7.6",cat="Hanya bulan AKTUAL")
    a_("INPUT_AKT_E2","Unit masuk komponen aktual","Actual units entering components","unit","p","PR-E7.6","Catatan produksi")
    a_("BAIK_AKT_E2","Unit mebel baik aktual","Actual good furniture units","unit","p","PR-E7.6","Catatan produksi")
    a_("REJECT_AKT_E2","Unit reject dan grade kedua aktual","Actual reject and second-grade units","unit","p","PR-E7.2","Catatan grading")
    a_("SUSUT_AKT_E2","Unit susut aktual mebel","Actual furniture loss units","unit","p","PR-E7.5","Hitung fisik akhir bulan")
    c_("CEK_KUANTITAS_E2","Cek input dikurangi baik, reject, dan susut (mebel)","Input less good, reject and loss check, furniture","unit","$INPUT_AKT_E2[p] - $BAIK_AKT_E2[p] - $REJECT_AKT_E2[p] - $SUSUT_AKT_E2[p]","p","T2","PR-E7.6",cat="Hanya bulan AKTUAL")
    ue2("E3","@",{"harga":("asp","PR-E8.4","F1"),"biaya":("cogs","PR-E8.4","F2"),"margin":("gm","PR-E8.4",""),"bahan":("wood","PR-E1.6","F2"),"rend":("ry","PR-E3.2",""),
        "energi":("oh","PR-E8.2","F4"),"upah":("lab","PR-E8.1","F3"),"util":("cap","PR-E8.3",""),"kredit":("wood","PR-E2.3",""),"vol":("vol","PR-E7.6","")},"m³")
    ue2("E2","#",{"harga":("asp","PR-E8.4",""),"biaya":("cogs","PR-E8.4",""),"margin":("gm","PR-E8.4",""),"rend":("ry","PR-E4.3",""),
        "energi":("oh","PR-E8.2",""),"upah":("lab","PR-E8.1",""),"util":("cap","PR-E8.3",""),"vol":("vol","PR-E7.6","")},"unit")
    f_(1,"Pendapatan usaha",dua(P_PDPT),"PR-E7.6")
    f_(2,"Beban pokok penjualan – bahan baku",dua(P_BHN),"PR-E1.6")
    f_(3,"Beban pokok penjualan – upah langsung",dua(P_UPAH),"PR-E8.1")
    f_(4,"Beban pokok penjualan – overhead pabrik (energi, perawatan, penyusutan)",dua(P_OVH),"PR-E8.2; PR-E8.3")
    f_(5,"Beban pokok – biaya kapasitas menganggur","@IDLE + #IDLE","PR-E8.3")
    f_(6,"Persediaan bahan baku, BDP, dan barang jadi",dua(P_BAHAN_BS + " + " + P_WIP + " + " + P_JADI),"PR-E1.7; PR-E7.6; PR-E8.4")
    f_(7,"Pendapatan lain-lain – penjualan afal","JUMLAH_b(@PDPT_IKUTAN[b]) + JUMLAH_p(#PDPT_GRADE2[p])","PR-E7.5")
    f_("IKT","Persediaan produk ikutan",P_IKT_BS,"PR-E2.3")
    lewat("PR-E1.1","","NONKEUANGAN","pencocokan surat jalan dengan pesanan beli adalah kontrol dokumen; nilainya masuk lewat harga landed")
    lewat("PR-E2.1","","NONKEUANGAN","pola potong per kelas diameter adalah keputusan teknis; dampaknya masuk lewat rendemen gergaji")
    lewat("PR-E7.1","","NONKEUANGAN","pengambilan sampel uji adalah kontrol mutu")
    lewat("PR-E8.5","","NONKEUANGAN","keputusan menyelidiki selisih adalah tindakan")
    lewat("PR-E8.6","","BELUM","engine belum memecah selisih menjadi harga, pemakaian, efisiensi, dan volume; hanya varians produksi total; kandidat naik lapis")

# ======================= penulisan =======================
for fn in (prd04, prd15, prd20): fn()
def tulis(path, fieldnames, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames); w.writeheader(); w.writerows(rows)
for tab, rows in ROWS.items():
    tulis(os.path.join(BP, f"registry-{tab}.csv"), KOL, rows)
    print(tab, len(rows), "baris;", sum(1 for r in rows if r["tipe"] == "ASUMSI"), "ASUMSI;", sum(1 for r in rows if r["tipe"] == "CEK"), "CEK")
tulis(os.path.join(BP, "akun-tambahan-K9.csv"), ["kunci", "nama", "lapis", "jenis"], list(BARU.values()))

# ---- pemeriksaan sendiri: anggota selektor harus milik mesin yang benar ----
NAMA = {}
for (kode, eng, dim), mem in MEM.items(): NAMA[(kode, eng, dim)] = set(mem)
salah = 0
for tab, rows in ROWS.items():
    kode = tab[3:]
    for r in rows:
        for fld in ("masuk_ke", "rumus"):
            for m in re.finditer(r"L2\.(E\d)\.[A-Z0-9_]+\[([^\]]*)\]", r[fld]):
                for part in re.split(r"[,:]", m.group(2)):
                    if "=" in part:
                        a, b = [x.strip() for x in part.split("=", 1)]
                        if a in "pscmjb" and len(a) == 1 and (kode, m.group(1), a) in NAMA and b.lower() not in NAMA[(kode, m.group(1), a)]:
                            print("ANGGOTA SALAH MESIN", r["id"], m.group(1), a, b); salah += 1
print("pemeriksaan anggota:", salah, "salah")

# ---- PETA ----
bagnama = {"15": "laporan", "16": "cek dan rekonsiliasi", "3": "volume, harga, pendapatan", "2": "kapasitas", "4": "pool biaya dan alokasi",
           "5": "bahan dan pemakaian", "6": "hasil, reject, dan susut", "8": "penjualan", "9": "SDM dan upah"}
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
LAP = {}
for tab, rows in ROWS.items():
    kode = tab[3:]
    inp = list(csv.DictReader(open(os.path.join(PETA_IN, f"PETA-{kode}.csv"), encoding="utf-8")))
    kol = list(inp[0].keys()); out = []; hit = {"TERPETAKAN": 0, "NONKEUANGAN": 0, "BELUM": 0}
    for r in inp:
        lk = r["langkah"]
        if lk.startswith("ue:"): ids = [x["id"] for x in rows if lk[3:] in toks(x["ue_node"])]
        elif re.fullmatch(r"F\d+", lk): ids = [x["id"] for x in rows if lk in toks(x["fsli_ref"])]
        else: ids = [x["id"] for x in rows if lk in toks(x["langkah"]) and x["tipe"] != "DIMENSI"]
        ov = LEWAT.get(kode, {}).get(lk); cat = ""
        if ov and not ids:
            status, cat = ov[1], ov[2]
        elif ids:
            status = "TERPETAKAN"
        else:
            status = "BELUM"; cat = "belum ada baris BP untuk langkah ini"
        r = dict(r); r["baris_bp"] = "; ".join(ids); r["status"] = status; r["catatan"] = cat
        if ids:
            bag = {x["id"]: x["bagian"] for x in rows}.get(ids[0], "")
            if str(bag) in bagnama: r["bagian_bp"] = str(bag); r["nama_bagian"] = bagnama[str(bag)]
        hit[status] += 1; out.append(r)
    tulis(os.path.join(PETA_OUT, f"PETA-{kode}.csv"), kol, out)
    LAP[kode] = hit
    for r in out:
        if r["status"] == "BELUM": print("  PETA BELUM", kode, r["langkah"], "|", r["data"][:40], "|", r["ue"][:40])
print(LAP)
