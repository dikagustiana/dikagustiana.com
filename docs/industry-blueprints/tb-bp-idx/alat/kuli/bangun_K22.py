"""K22: paket lapis 3 OPS-78 (gas dan air: E10 + E3), OPS-76 (telekomunikasi: E10 + E5), OPS-69 (siaran dan film: E5 + E10).
Tanpa engine baru. Membaca registry engine E3, E5, E10 yang terkini setiap dijalankan.
Menulis registry-L3-OPS-78.csv, registry-L3-OPS-76.csv, registry-L3-OPS-69.csv, akun-tambahan-K22.csv, dan PETA tiga paket.
Pakai: python3 -I bangun_K22.py"""
import csv, glob, os, re, sys

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = []

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
def AB(kunci, nama, jenis):
    A(kunci, nama, 3, jenis); BARU.append(kunci)

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

# akun yang sudah ada: usulan dasar dan semua akun-tambahan kuli lain (K22 sendiri ditulis ulang)
for f in [os.path.join(BP, "akun-tb-usulan.csv")] + sorted(glob.glob(os.path.join(BP, "akun-tambahan-K*.csv"))):
    if f.endswith("akun-tambahan-K22.csv"): continue
    for a in csv.DictReader(open(f, encoding="utf-8")): A(a["kunci"], a["nama"], a["lapis"], a["jenis"])

def baca(e): return list(csv.DictReader(open(os.path.join(BP, f"registry-L2-{e}.csv"), encoding="utf-8")))
E3R, E5R, E10R = baca("E3"), baca("E5"), baca("E10")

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

def isi(Z, rows, E_, suf, lbl_id, lbl_en, step, skip=lambda nm: False):
    """Salin setiap ASUMSI engine ke lapis 3 sebagai <NAMA>_<suf>; sel yang diisi khusus dilewati lewat skip."""
    P = Z.P
    for r in rows:
        if r["tipe"] != "ASUMSI": continue
        nm = r["id"][len(E_) + 1:]
        if skip(nm): continue
        dim = r["dimensi"]; sat = r["satuan"]; ars = r["arus_saldo"]
        if sat == "Rp": ars = "MEMO"
        masuk = f"{E_}.{nm}" + (f"[{dim}]" if dim not in ("-", "") else "")
        R(Z.T, f"{P}.{nm}_{suf}", 3, r["label_id"] + lbl_id, r["label_en"] + lbl_en, sat, "ASUMSI", ars, dim=dim,
          langkah=step(nm), masuk=masuk, cat=r["catatan"])

def pre(nm, *awalan): return any(nm.startswith(a) for a in awalan)

L1S = "L1.0.SATU"; L1N = "L1.0.NOL"; HK = "L1.1.HARI_KAL"
def G0(den, num): return f"JIKA(SAMA({den}, {L1N}), {L1N}, {num})"   # penjaga bagi nol

# =====================================================================================
# OPS-78 utilitas gas dan air: E10 (ritel) + E3 (transmisi, terminal, pengolahan)
# =====================================================================================
def bangun78():
    Z = L3("OPS-78"); P = Z.P
    PG, PA = "gas bumi olahan", "air bersih olahan"
    PTV, PTK, PSW, PTM = "jasa transmisi gas per volume", "jasa transmisi gas kapasitas dipesan", "jasa sewa tangki", "jasa lewat terminal"
    CG, CA, CI, CT, CM = "ritel gas", "ritel air", "distribusi ritel sendiri", "pengguna transmisi pihak ketiga", "penyewa terminal pihak ketiga"
    KANAL = "; ".join([CG, CA, CI, CT, CM])
    Z.d("PRODUK_E3","Produk dan jasa engine pengolahan","Processing engine products and services","p","L2.E3.PRODUK","OP-E3.1",
        "; ".join([PG, PA, PTV, PTK, PSW, PTM]) + "; Milik engine pengolahan: gas dan air olahan untuk jaringan ritel sendiri, jasa transmisi, dan jasa terminal")
    Z.d("KANAL_E3","Kanal engine pengolahan","Processing engine channels","c","L2.E3.KANAL","OP-E8.1",
        KANAL + "; Milik engine pengolahan: distribusi ritel sendiri sebagai transfer internal, pengguna transmisi, dan penyewa terminal; kanal ritel milik engine pelanggan dikosongkan di sini")
    Z.d("STASIUN_E3","Stasiun proses","Process stations","s","L2.E3.STASIUN","OP-E3.2","penerimaan; pengolahan; transmisi; terminal; Milik engine pengolahan")
    Z.d("IKUTAN_E3","Produk ikutan","By-products","b","L2.E3.IKUTAN","OP-E3.2","produk ikutan olah tidak dipakai; Milik engine pengolahan")
    Z.d("BAHAN_E3","Bahan pasokan dan olah","Supply and treatment inputs","m","L2.E3.BAHAN","OP-E2.2",
        "gas dari pemasok; air baku; bahan kimia olah; material pipa dan meter; Milik engine pengolahan")
    Z.d("ENERGI_E3","Jenis energi olah","Treatment energy types","j","L2.E3.JENIS_ENERGI","OP-E3.2","listrik instalasi; bahan bakar kompresor; Milik engine pengolahan")
    Z.d("KEMASAN_E3","Kemasan kembali","Returnable packaging","q","L2.E3.KEMASAN","OP-E3.2","kemasan tidak dipakai; Milik engine pengolahan")
    Z.d("POOL_E3","Anggota pool biaya instalasi","Plant cost pool members","g","","OP-E3.6",
        "upah tidak langsung instalasi; gaji staf instalasi; penyusutan instalasi dan jaringan; listrik instalasi; air instalasi; pemeliharaan mesin instalasi; pemeliharaan bangunan instalasi; rumah tangga instalasi; mutu dan laboratorium; asuransi instalasi. Urutan sama dengan susunan pool engine pengolahan".replace(". Urutan", "; Urutan"))
    OG, OKG, OA, ONA = "rumah tangga gas", "komersial dan industri gas", "rumah tangga air", "niaga dan industri air"
    Z.d("PAKET_E10","Golongan pelanggan ritel","Retail customer classes","o","L2.E10.PAKET","OP-E1.2",
        "; ".join([OG, OKG, OA, ONA]) + "; Milik engine pelanggan: abonemen dan tarif blok per golongan")
    Z.d("KANAL_E10","Kanal engine pelanggan","Customer engine channels","c","L2.E10.KANAL","OP-E6.2",
        KANAL + "; Milik engine pelanggan: kanal ritel gas dan ritel air; kanal transmisi dan terminal milik engine pengolahan dikosongkan di sini")
    Z.d("JENJANG_E10","Blok tarif","Tariff blocks","t","L2.E10.JENJANG","OP-E1.2","blok dasar; blok progresif; Milik engine pelanggan")
    Z.d("PERANGKAT_E10","Meter dan pipa sambung","Meters and service pipes","v","L2.E10.PERANGKAT","OP-E5.2","meter pelanggan; pipa sambung pelanggan; Milik engine pelanggan")
    Z.d("SEGMEN_E10","Segmen jaringan","Network segments","w","L2.E10.SEGMEN","OP-E4.1","jaringan gas; jaringan air; Milik engine pelanggan")
    Z.d("JENIS_BIAYA_E10","Jenis biaya per pemakaian","Usage-based cost types","y","L2.E10.JENIS_BIAYA","OP-E7.2","pemeliharaan jaringan distribusi; baca meter dan tagih; Milik engine pelanggan")
    Z.d("FASE_E10","Fase kerja teknologi","Technology work phases","h","L2.E10.FASE","OP-E7.1","fase teknologi tidak dipakai; Milik engine pelanggan")
    Z.d("POOL_E10","Anggota pool biaya layanan pelanggan","Customer service cost pool members","g","","OP-E7.2",
        "biaya SDM operasi layanan; upah tidak langsung layanan; gaji staf layanan; penyusutan fasilitas layanan; pusat data tagihan; keamanan jaringan; pemeliharaan jaringan distribusi umum; asuransi jaringan; Urutan sama dengan susunan pool engine pelanggan")

    # ---------- langkah per nama baris ----------
    ST3 = {"LINI":"OP-E3.1","KAP_JAM":"OP-E3.1","JAM_SHIFT":"OP-E3.1","SHIFT":"OP-E3.1","HENTI_PCT":"OP-E3.1","JAM_MESIN_UNIT":"OP-E3.1","ORANG_PER_LINI":"OP-E3.1",
       "HC_HARIAN":"OP-E3.1","JAM_ORANG_UNIT":"OP-E3.1","KAP_NORMAL":"OP-E3.1","LUAS_PRODUK":"OP-E3.1","REND_PCT":"OP-E3.2","RESEP_MASUK":"OP-E3.2","RESEP_KELUAR":"OP-E3.2",
       "REWORK_PCT":"OP-E3.5","SELISIH_PAKAI":"OP-E3.2","HARGA_LOKAL":"OP-E2.2","HARGA_USD":"OP-E2.2","REFAKSI_PCT":"OP-E2.2","DIO_BAHAN":"OP-E2.2","DIO_JADI":"OP-E3.6",
       "PENGHAPUSAN_PCT":"OP-E3.6","BASIS_UPAH":"OP-E3.6","TARIF_BORONG":"OP-E3.6","ENERGI_UNIT":"OP-E3.2","HARGA_ENERGI":"OP-E3.2","HARI_WIP":"OP-E3.6",
       "CAPEX_ASET_LAIN":"OP-E7.5","DEPLESI_ASET_LAIN":"OP-E7.6","BEBAN_PROVISI":"OP-E7.6","AKRESI_LAIN":"OP-E7.6","REALISASI_PROVISI":"OP-E7.6",
       "HARI_BAYAR_ROYALTI":"OP-E7.6","PORSI_BERSAMA":"OP-E3.6","POOL_VAR_PCT":"OP-E3.6","DISKON_PCT":"OP-E8.4","KLAIM_PCT":"OP-E8.4","RETUR_PCT":"OP-E8.4"}
    def st3(nm):
        if nm in ST3: return ST3[nm]
        if nm.startswith("POOL_"): return "OP-E3.6"
        return "OP-E3.6"
    sk3 = lambda nm: (pre(nm, "PUNGUT_", "PPN_HT_", "KEM_", "KOEF_IKUTAN", "HARGA_IKUTAN", "BIAYA_IKUTAN", "DIO_IKUTAN", "BEBAN_JUAL_LAIN", "NILAI_KONTRAK", "PCT_SELESAI")
                      or nm in ("VOL_JUAL", "HARGA", "PORSI_INTERNAL", "BEBAN_ROYALTI"))
    isi(Z, E3R, "L2.E3", "E3", " – engine pengolahan", " – processing engine", st3, sk3)
    ST10 = {"MUATAN_PEL":"OP-E4.1","PORSI_SEGMEN":"OP-E4.1","KAP_JARINGAN":"OP-E4.1","PEL_BARU":"OP-E5.3","CHURN_PCT":"OP-E6.6","PORSI_AKTIF_BARU":"OP-E5.3",
       "ARPU":"OP-E1.2","VOL_PEL":"OP-E6.1","BATAS_BAWAH":"OP-E1.2","BATAS_ATAS":"OP-E1.2","TARIF_JENJANG":"OP-E1.2","KOMPENSASI_UNIT":"OP-E1.4","DISKON_PCT":"OP-E6.2",
       "PERANGKAT_BARU":"OP-E5.2","PORSI_DIJUAL":"OP-E5.2","HARGA_LOKAL":"OP-E5.2","HARGA_USD":"OP-E5.2","DIO_PERANGKAT":"OP-E5.2","HARGA_PASANG":"OP-E5.2",
       "UMUR_PERANGKAT":"OP-E5.6","UMUR_PELANGGAN":"OP-E5.6","BIAYA_AKTIVASI":"OP-E5.1; OP-E5.3","PORSI_PRABAYAR":"OP-E6.3","HARI_MUKA":"OP-E6.3","PORSI_KEDALUWARSA":"OP-E6.3",
       "HARI_BELUM_TAGIH":"OP-E7.3","PAKAI_BIAYA":"OP-E7.1; OP-E7.2","HARGA_BIAYA":"OP-E7.1; OP-E7.2","VOL_DISTRIBUSI":"OP-E4.1","POOL_VAR_PCT":"OP-E7.2","KAP_NORMAL":"OP-E3.1",
       "JAM_ORANG_PLAN":"OP-E7.2","JAM_MESIN_PLAN":"OP-E7.2","LUAS_PLAN":"OP-E7.2","PORSI_BERSAMA":"OP-E3.6"}
    sk10 = lambda nm: nm in ("LIS_BARU","HARGA_LISENSI","PORSI_PEMELIHARAAN","MENIT_HENTI","MENIT_TARGET","TARIF_KREDIT","JAM_FASE","JAM_OPERASI","JAM_PRODUKTIF",
        "PORSI_KAPITAL","PORSI_RILIS","UMUR_MANFAAT","KOMISI_UNIT","PORSI_PERPANJANG","KOMISI_PERP_UNIT","TIKET_PER_PEL","BIAYA_TIKET","GARANSI_PCT","PORSI_SELESAI_GARANSI",
        "BEBAN_RUGI_KONTRAK","PAKAI_RUGI_KONTRAK","PORSI_INTERNAL","PUNGUTAN_PCT","HARI_BAYAR_PUNGUTAN","BIAYA_PASOKAN_UNIT","BAYAR_PERANGKAT","SSP_PERANGKAT","SSP_BERULANG","KOMITMEN_KONTRAK")
    isi(Z, E10R, "L2.E10", "E10", " – engine pelanggan", " – customer engine", lambda nm: ST10.get(nm, "OP-E7.2") if not nm.startswith("POOL_") else "OP-E7.2", sk10)

    # ---------- pengisian khusus engine pengolahan ----------
    for p, nm, lbl, len_ in [(PG, "GAS", "gas", "gas"), (PA, "AIR", "air", "water")]:
        Z.a(f"PASOK_RITEL_{nm}", f"Volume {lbl} dipasok ke jaringan ritel sendiri", f"{len_.capitalize()} volume supplied to own retail network", "unit", "KUANTITAS", "-", "OP-E4.1",
            masuk=f"L2.E3.VOL_JUAL[p={p},c={CI}]", sifat="VAR", cat="Rencana pasok engine pengolahan ke engine pelanggan; dibandingkan dengan volume masuk jaringan engine pelanggan")
        Z.f(f"HARGA_TRANSFER_{nm}", f"Harga transfer {lbl} ke jaringan ritel sendiri sama dengan biaya", f"Transfer price of {len_} equals cost", "Rp/unit", "TARIF",
            f"L2.E3.HPP_UNIT[p={p}] / ({L1S} + L1.17.SKEN_HARGA)", "-", "OP-E8.5", masuk=f"L2.E3.HARGA[p={p},c={CI}]",
            cat="Harga transfer sama dengan biaya produksi per unit; pembagi menghapus pengali skenario harga agar harga bersih tepat sama dengan biaya")
    Z.f("PORSI_INTERNAL_RITEL","Seluruh pendapatan kanal ritel sendiri adalah transfer internal","All own-retail channel revenue is internal transfer","%","TARIF",L1S,"-","OP-E8.5",
        masuk=f"L2.E3.PORSI_INTERNAL[c={CI}]", cat="Pendapatan kanal ini dieliminasi di lapis umum; angkut gas untuk unit ritel sendiri bukan pendapatan")
    Z.a("VOL_TRANSMISI","Volume jasa pihak ketiga transmisi dan lewat terminal","Third-party transmission and throughput volume","unit","KUANTITAS","p","OP-E8.2",
        masuk=f"L2.E3.VOL_JUAL[p,c={CT}]", sifat="VAR", cat="Diisi hanya untuk jasa transmisi per volume dan kapasitas dipesan; produk lain dikosongkan")
    Z.a("VOL_TERMINAL","Volume jasa sewa tangki dan lewat terminal","Tank lease and terminal throughput volume","unit","KUANTITAS","p","OP-E8.2",
        masuk=f"L2.E3.VOL_JUAL[p,c={CM}]", sifat="VAR", cat="Diisi hanya untuk jasa sewa tangki dan jasa lewat terminal")
    Z.a("TARIF_TRANSMISI","Tarif jasa pengguna transmisi","Transmission user tariff","Rp/unit","TARIF","p","OP-E8.1",
        masuk=f"L2.E3.HARGA[p,c={CT}]", sifat="VAR")
    Z.a("TARIF_TERMINAL","Tarif jasa penyewa terminal","Terminal tenant tariff","Rp/unit","TARIF","p","OP-E8.1",
        masuk=f"L2.E3.HARGA[p,c={CM}]", sifat="VAR")
    Z.a("TARIF_RETRIBUSI","Tarif retribusi pengambilan air baku","Raw water extraction levy rate","Rp/unit","TARIF","-","OP-E7.6", sifat="VAR",
        cat="Dikalikan volume air baku dipakai; masuk beban pokok lewat baris royalti engine pengolahan")
    Z.f("RETRIBUSI_AIR","Beban retribusi dan pungutan sumber daya","Resource levy expense","Rp","MEMO",
        f"L2.E3.PAKAI_M[m=air baku] * {P}.TARIF_RETRIBUSI","-","OP-E7.6", masuk="L2.E3.BEBAN_ROYALTI", fr="F21", ue="rt", fsli="Beban retribusi dan pungutan sumber daya",
        cat="Volume diambil dikali tarif retribusi")
    # ---------- pengisian khusus engine pelanggan ----------
    Z.f("BIAYA_PASOKAN_RITEL","Biaya pasokan per unit dari engine pengolahan","Supply cost per unit from processing engine","Rp/unit","TARIF",
        G0("L2.E10.VOL_DISTRIBUSI", "L2.E3.IF_PDPT_INTERNAL / L2.E10.VOL_DISTRIBUSI"),"-","OP-E4.1; OP-E2.6", masuk="L2.E10.BIAYA_PASOKAN_UNIT", ue="sp",
        cat="Seluruh penjualan internal engine pengolahan dibagi volume masuk jaringan; kehilangan jaringan menaikkan biaya per unit terjual dan bukan beban tambahan")
    R(Z.T, f"{P}.SUSUT_UKUR_ZONA", 16, "Kehilangan jaringan menurut meter zona", "Network loss per zone meters", "unit", "AKTUAL", "KUANTITAS", dim="-",
      langkah="OP-E4.3; OP-E4.6", src="Rekap meter distribusi lawan meter pelanggan per zona", masuk="L2.E10.SUSUT_METER", ue="ls",
      cat="Kehilangan adalah memo dan tidak dibukukan sebagai beban baru")

    # ---------- ambil-atau-bayar (memo) ----------
    Z.a("VOL_MIN_KONTRAK","Volume minimum kontrak pasokan","Contract minimum supply volume","unit","KUANTITAS","m","OP-E2.1; OP-E2.3", cat="Diisi untuk gas dari pemasok dan air baku bila ada klausul")
    Z.a("PORSI_TEBUS","Porsi kekurangan yang dapat diambil kemudian","Share of shortfall recoverable later","%","TARIF","m","OP-E2.5", cat="Sisanya dianggap tidak dapat ditebus")
    Z.f("KURANG_TOP","Kekurangan volume terhadap minimum kontrak","Shortfall against contract minimum","unit","KUANTITAS","MAKS(L1.0.NOL, "+f"{P}.VOL_MIN_KONTRAK[m] - L2.E3.PAKAI_M[m])","m","OP-E2.3")
    Z.f("KURANG_TOP_RP","Nilai kekurangan ambil-atau-bayar","Take-or-pay shortfall value","Rp","MEMO",f"{P}.KURANG_TOP[m] * L2.E3.HARGA_BAHAN[m]","m","OP-E2.3", fsli="Analisis",
        cat="Memo: mesin belum membukukan aset muka dan beban kekurangan; kandidat naik lapis")
    Z.f("ASET_TOP","Aset hak ambil-atau-bayar dibayar di muka","Take-or-pay prepaid asset","Rp","MEMO",f"JUMLAH_m({P}.KURANG_TOP_RP[m] * {P}.PORSI_TEBUS[m])","-","OP-E2.3", fr="F3", fsli="Aset hak ambil-atau-bayar dibayar di muka",
        cat="Memo, belum dibukukan karena lapis umum belum punya aset muka jenis ini")
    Z.f("BEBAN_TOP","Beban kekurangan ambil-atau-bayar tidak dapat ditebus","Non-recoverable take-or-pay shortfall expense","Rp","MEMO",f"JUMLAH_m({P}.KURANG_TOP_RP[m] * ({L1S} - {P}.PORSI_TEBUS[m]))","-","OP-E2.3; OP-E2.5", fr="F4", fsli="Beban pokok – kekurangan ambil-atau-bayar",
        cat="Memo, belum dibukukan; sudah termasuk dalam batas beban pokok menurut peta UE")
    Z.f("TOP_UNIT","Kekurangan ambil-atau-bayar per unit dipakai","Shortfall per unit used","Rp/unit","TARIF",G0("L2.E3.PAKAI_M[m]", f"{P}.KURANG_TOP_RP[m] / L2.E3.PAKAI_M[m]"),"m","OP-E2.5", ue="top")
    Z.f("SAMBUNG_TAK_TERTAGIH","Selisih biaya pasang di atas biaya sambung ditagih","Installation cost above connection fee charged","Rp","MEMO",
        "JUMLAH_o(JUMLAH_c(MAKS(L1.0.NOL, JUMLAH_v(L2.E10.HARGA_PASANG[v]) - L2.E10.BIAYA_AKTIVASI[o,c]) * L2.E10.PEL_BARU_BP[o,c]))","-","OP-E5.5", fr="F16", fsli="Beban pokok – sambung baru tidak tertagih",
        cat="Memo turunan dari harga pasang dan biaya sambung; belum dibukukan sebagai beban karena mesin mengkapitalisasi seluruh biaya pasang")

    # ---------- peta UE (per unit; golongan sebagai indeks supaya satuan tidak tercampur) ----------
    VOLO = "JUMLAH_c(L2.E10.VOL_TERTAGIH[o,c])"
    Z.f("VOL_TERJUAL","Volume terjual per golongan","Volume sold by class","unit","KUANTITAS",VOLO,"o","OP-E4.2", ue="vol")
    Z.f("TARIF_RATA","Tarif rata-rata per unit terjual","Average tariff per unit sold","Rp/unit","TARIF",G0(f"{P}.VOL_TERJUAL[o]", f"JUMLAH_c(L2.E10.PDPT_NETO[o,c]) / {P}.VOL_TERJUAL[o]"),"o","OP-E1.2; OP-E1.5; OP-E1.6; OP-E6.2", ue="tf")
    Z.f("PORSI_BLOK_ATAS","Porsi volume pada blok progresif","Share of volume in progressive block","%","TARIF",
        G0(f"{P}.VOL_TERJUAL[o]", f"MAKS({L1N}, JUMLAH_c(L2.E10.VOL_PEL[o,c]) - L2.E10.BATAS_BAWAH[o,t=blok progresif]) / JUMLAH_c(L2.E10.VOL_PEL[o,c])"),"o","OP-E1.2", ue="bl")
    Z.f("ABONEMEN_UNIT","Abonemen per unit terjual","Subscription charge per unit sold","Rp/unit","TARIF",G0(f"{P}.VOL_TERJUAL[o]", f"JUMLAH_c(L2.E10.PDPT_TETAP[o,c]) / {P}.VOL_TERJUAL[o]"),"o","OP-E6.2", ue="ab")
    Z.f("VOL_PER_PEL","Volume per pelanggan tertagih","Volume per billed customer","unit","KUANTITAS",G0("L2.E10.PEL_TAGIH_O[o]", f"{P}.VOL_TERJUAL[o] / L2.E10.PEL_TAGIH_O[o]"),"o","OP-E5.3; OP-E6.1", ue="cu")
    Z.f("REND_TOTAL","Rendemen produksi seluruh tahap","Total production yield","%","TARIF",G0("L2.E3.INPUT_UNIT[p]", "L2.E3.VOL_PROD[p] / L2.E3.INPUT_UNIT[p]"),"p","OP-E3.2", ue="ys")
    Z.f("KEHILANGAN_PCT","Kehilangan jaringan terhadap volume masuk","Network loss over input volume","%","TARIF","L2.E10.SUSUT_PCT","-","OP-E4.3; OP-E4.6", ue="ls",
        cat="Memo: kehilangan menaikkan biaya per unit, bukan beban tambahan")
    Z.f("UTIL_INSTALASI","Utilisasi kapasitas instalasi","Plant capacity utilisation","%","TARIF","L2.E3.UTIL_PENENTU","-","OP-E3.1", ue="cap")
    Z.f("BIAYA_UNIT","Biaya per unit terjual dalam batas beban pokok","Cost per unit sold within cost-of-revenue boundary","Rp/unit","TARIF",
        G0(f"{P}.VOL_TERJUAL[o]", f"(L2.E10.HPP_O[o] + L2.E10.BIAYA_PASOKAN_UNIT * {P}.VOL_TERJUAL[o]) / {P}.VOL_TERJUAL[o]"),"o","OP-E3.6", ue="c",
        cat="Beban pokok golongan ditambah pasokan menurut volume; pasokan sudah memuat biaya olah dan transmisi engine pengolahan")
    Z.f("LABA_KOTOR_UNIT","Laba kotor per unit terjual","Gross profit per unit sold","Rp/unit","TARIF",f"{P}.TARIF_RATA[o] - {P}.BIAYA_UNIT[o]","o","OP-E6.2", ue="m")
    Z.f("BIAYA_OLAH_UNIT","Biaya olah per unit keluar","Treatment cost per output unit","Rp/unit","TARIF",
        G0("L2.E3.VOL_PROD[p]", "(L2.E3.ENERGI[p] + L2.E3.UPAH_PRODUK[p] + L2.E3.BIAYA_BAHAN[p,m=bahan kimia olah]) / L2.E3.VOL_PROD[p]"),"p","OP-E3.2; OP-E3.6", ue="op")
    Z.f("PEML_UNIT","Biaya pemeliharaan jaringan per unit terjual","Network maintenance per unit sold","Rp/unit","TARIF",
        G0(f"{P}.VOL_TERJUAL[o]", f"L2.E10.BIAYA_PAKAI[o,y=pemeliharaan jaringan distribusi] / {P}.VOL_TERJUAL[o]"),"o","OP-E7.2", ue="nm")
    Z.f("PENY_UNIT","Penyusutan per unit terjual","Depreciation per unit sold","Rp/unit","TARIF",
        G0("L2.E10.VOL_TERTAGIH_TOTAL", "(L2.E10.POOL_PENY + L2.E3.POOL_PENY + JUMLAH_v(L2.E10.PENY_PERANGKAT[v])) / L2.E10.VOL_TERTAGIH_TOTAL"),"-","OP-E7.6", ue="dp")
    Z.f("BIAYA_SAMBUNG_UNIT","Biaya sambung per pelanggan baru","Connection cost per new customer","Rp/pelanggan","TARIF","JUMLAH_v(L2.E10.HARGA_PASANG[v])","-","OP-E5.2; OP-E5.6", ue="cn")
    Z.f("HARI_TAGIH","Hari piutang terhadap dasar tagihan","Days receivable over billing base","hari","KUANTITAS",
        G0("JUMLAH_c(L2.E10.IF_DASAR_PIUTANG[c])", f"JUMLAH_c(L1.14.PIUTANG[c]) * {HK} / JUMLAH_c(L2.E10.IF_DASAR_PIUTANG[c])"),"-","OP-E6.3; OP-E6.5", ue="co")
    Z.f("RETRIBUSI_UNIT","Retribusi sumber daya per unit terjual","Resource levy per unit sold","Rp/unit","TARIF",G0("L2.E10.VOL_TERTAGIH_TOTAL","L2.E3.BEBAN_ROYALTI / L2.E10.VOL_TERTAGIH_TOTAL"),"-","OP-E7.6", ue="rt")
    PDPT_TR = f"JUMLAH_c(L2.E3.PDPT_NETO[p={PTV},c]) + JUMLAH_c(L2.E3.PDPT_NETO[p={PTK},c])"
    PDPT_TM = f"JUMLAH_c(L2.E3.PDPT_NETO[p={PSW},c]) + JUMLAH_c(L2.E3.PDPT_NETO[p={PTM},c])"
    Z.f("PDPT_TRANSMISI_UNIT","Pendapatan transmisi per unit diangkut","Transmission revenue per unit moved","Rp/unit","TARIF",
        G0(f"JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTV},c])", f"({PDPT_TR}) / JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTV},c])"),"-","OP-E8.4", ue="tt")
    Z.f("UTIL_TRANSMISI","Utilisasi kapasitas dipesan transmisi","Booked transmission capacity utilisation","%","TARIF",
        G0(f"JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTK},c])", f"JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTV},c]) / JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTK},c])"),"-","OP-E8.2", ue="ut")
    Z.f("BIAYA_TRANSMISI_UNIT","Biaya transmisi dan terminal per unit diangkut","Transmission and terminal cost per unit moved","Rp/unit","TARIF",
        G0(f"JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTV},c])", f"(L2.E3.HPP[p={PTV}] + L2.E3.HPP[p={PTK}] + L2.E3.HPP[p={PSW}] + L2.E3.HPP[p={PTM}]) / JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTV},c])"),"-","OP-E8.6", ue="tc")

    # ---------- baris pemetaan akun F1..F25 ----------
    def F(nm, lid, len_, rumus, lk, fr, fsli, ars="SUBTOTAL", cat=""): Z.f(nm, lid, len_, "Rp", ars, rumus, "-", lk, fr=fr, fsli=fsli, cat=cat)
    SM = lambda x, m: f"{x}[m={m}]"
    F("F_PERS","Persediaan bahan kimia, meter, dan material pipa","Chemicals, meters, and pipe material inventory","JUMLAH_m(L2.E3.SALDO_BAHAN[m]) + JUMLAH_v(L2.E10.SALDO_PERANGKAT[v])","OP-E3.2; OP-E5.2; OP-E7.2","F1","Persediaan bahan kimia, meter, dan material pipa")
    F("F_BEBAN_PASOKAN","Beban pokok gas dan air baku","Gas and raw water cost","L2.E3.PAKAI_RP[m=gas dari pemasok] + L2.E3.PAKAI_RP[m=air baku]","OP-E2.2","F2","Beban pokok – gas dan air baku")
    F("F_KIMIA_ENERGI","Beban pokok bahan kimia dan energi","Chemicals and energy cost","JUMLAH_p(L2.E3.ENERGI[p]) + JUMLAH_p(L2.E3.BIAYA_BAHAN[p,m=bahan kimia olah])","OP-E3.2; OP-E3.6","F5","Beban pokok – bahan kimia dan energi")
    F("F_PDPT_AIR","Pendapatan penjualan air","Water sales revenue",f"JUMLAH_c(L2.E10.PDPT_NETO[o={OA},c]) + JUMLAH_c(L2.E10.PDPT_NETO[o={ONA},c])","OP-E6.2","F6","Pendapatan usaha – penjualan air")
    F("F_PDPT_GAS","Pendapatan penjualan gas","Gas sales revenue",f"JUMLAH_c(L2.E10.PDPT_NETO[o={OG},c]) + JUMLAH_c(L2.E10.PDPT_NETO[o={OKG},c])","OP-E6.2","F7","Pendapatan usaha – penjualan gas")
    F("F_BELUM_TAGIH","Pendapatan masih harus ditagih","Unbilled revenue","JUMLAH_o(JUMLAH_c(L2.E10.ASET_BELUM_TAGIH[o,c]))","OP-E7.3","F8","Pendapatan masih harus ditagih")
    F("F_KAS_PELANGGAN","Kas penerimaan pelanggan","Customer cash receipts","L1.15.KAS","OP-E6.3","F9","Kas – penerimaan pelanggan","MEMO","Saldo kas lapis umum; arus penerimaan dihitung di lapis umum modal kerja")
    F("F_PIUTANG","Piutang usaha pelanggan","Customer trade receivables","JUMLAH_c(L1.14.PIUTANG[c])","OP-E6.2","F10","Piutang usaha – pelanggan","MEMO","Dihitung di lapis umum modal kerja dari dasar tagihan engine pelanggan")
    F("F_CKPN","Beban penurunan nilai piutang pelanggan","Customer receivable impairment expense","L1.14.CKPN_BEBAN","OP-E6.5","F11","Beban penurunan nilai piutang pelanggan","MEMO")
    F("F_KOMPENSASI","Kompensasi tarif dari pemerintah","Government tariff compensation","JUMLAH_o(JUMLAH_c(L2.E10.PDPT_KOMPENSASI[o,c]))","OP-E1.4","F12","Piutang kompensasi pemerintah","MEMO",
      "Hanya arus pendapatan kompensasi; saldo piutang kompensasi tidak dipisah dari piutang usaha")
    F("F_ADP","Aset jaringan dalam pengerjaan","Network assets under construction","JUMLAH_a(L1.11.ADP[a])","OP-E5.2","F13","Aset jaringan dalam pengerjaan","MEMO","Dikelola lapis umum aset tetap")
    F("F_MUKA_SAMBUNG","Pendapatan diterima di muka biaya sambung","Deferred connection fee revenue","JUMLAH_o(JUMLAH_c(L2.E10.SALDO_AKTIVASI[o,c]))","OP-E5.3","F14","Pendapatan diterima di muka – biaya sambung")
    F("F_PDPT_SAMBUNG","Pendapatan biaya sambung diamortisasi","Amortised connection fee revenue","JUMLAH_o(JUMLAH_c(L2.E10.PDPT_AKTIVASI[o,c]))","OP-E5.6","F15","Pendapatan usaha – biaya sambung")
    F("F_JAMINAN","Uang jaminan pelanggan","Customer guarantee deposits","JUMLAH_c(L1.14.UM_PELANGGAN[c])","OP-E5.3","F17","Uang jaminan pelanggan","MEMO","Dicatat sebagai uang muka pelanggan di lapis umum")
    F("F_ASET_JARINGAN","Aset jaringan dan instalasi","Network and plant assets","JUMLAH_v(L2.E10.ASET_PERANGKAT[v]) + L2.E3.SALDO_ASET_LAIN + JUMLAH_a(L1.11.NILAI_BUKU[a])","OP-E5.6; OP-E7.5; OP-E7.6","F18","Aset jaringan dan instalasi","MEMO")
    F("F_PEML_JARINGAN","Beban pokok pemeliharaan jaringan","Network maintenance cost","JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y=pemeliharaan jaringan distribusi])","OP-E7.2","F19","Beban pokok – pemeliharaan jaringan")
    F("F_PENY_JARINGAN","Beban pokok penyusutan jaringan dan instalasi","Network and plant depreciation","L2.E10.POOL_PENY + L2.E3.POOL_PENY + JUMLAH_v(L2.E10.PENY_PERANGKAT[v])","OP-E7.6","F20","Beban pokok – penyusutan jaringan dan instalasi")
    F("F_PROVISI","Provisi pembongkaran","Dismantling provision","L2.E3.SALDO_PROVISI_LAIN","OP-E7.6","F22","Provisi pembongkaran","MEMO",
      "Mesin membebankan penambahan provisi sebagai beban pokok; kapitalisasi ke aset jaringan menurut PSAK 237 belum ada")
    F("F_TRANSMISI","Pendapatan transmisi gas","Gas transmission revenue",PDPT_TR,"OP-E8.4","F23","Pendapatan usaha – transmisi gas")
    F("F_TERMINAL","Pendapatan sewa dan layanan terminal tangki","Tank terminal lease and service revenue",PDPT_TM,"OP-E8.5","F24","Pendapatan usaha – sewa dan layanan terminal tangki")
    F("F_BIAYA_TRANSMISI","Beban pokok operasi transmisi dan terminal","Transmission and terminal operating cost",f"L2.E3.HPP[p={PTV}] + L2.E3.HPP[p={PTK}] + L2.E3.HPP[p={PSW}] + L2.E3.HPP[p={PTM}]","OP-E8.6","F25","Beban pokok – operasi transmisi dan terminal")

    # ---------- aktual dan cek T1..T6 ----------
    Z.k("VOL_TAGIHAN_PEMASOK","Volume pada tagihan dan berita acara pemasok","Volume per supplier invoice and meter record","unit","KUANTITAS","-","OP-E2.2","Tagihan pemasok gas atau air baku dan berita acara meter pemasok")
    Z.c("CEK_VOL_PEMASOK","Cek volume terima model sama dengan tagihan pemasok","Received volume model vs supplier invoice","JUMLAH_m(L2.E3.BELI_UNIT[m=gas dari pemasok] + L2.E3.BELI_UNIT[m=air baku]) - "+f"{P}.VOL_TAGIHAN_PEMASOK","-","OP-E2.2","T1",
        "Selisih dijelaskan oleh batas waktu akhir bulan dan selisih meter")
    Z.k("PDPT_GL","Pendapatan penjualan menurut buku besar","Sales revenue per ledger","Rp","ARUS","-","OP-E6.2","Buku besar pendapatan dan rekap tagihan",akun="PENJUALAN",fsli="Pendapatan usaha")
    Z.c("CEK_PDPT_GL","Cek pendapatan model sama dengan buku besar","Revenue model vs ledger",f"{P}.F_PDPT_AIR + {P}.F_PDPT_GAS - {P}.PDPT_GL","-","OP-E6.1; OP-E6.2","T2","Selisih dijelaskan oleh pendapatan masih harus ditagih")
    Z.k("ASET_TOP_PEMASOK","Aset ambil-atau-bayar menurut pernyataan pemasok","Take-or-pay asset per supplier statement","Rp","SALDO","-","OP-E2.3","Pernyataan kewajiban ambil-atau-bayar pemasok",akun="PREPAID",fsli="Aset hak ambil-atau-bayar dibayar di muka")
    Z.c("CEK_TOP_PEMASOK","Cek ambil-atau-bayar model sama dengan pernyataan pemasok","Take-or-pay model vs supplier statement",f"{P}.ASET_TOP - {P}.ASET_TOP_PEMASOK","-","OP-E2.3","T3","Selisih dijelaskan oleh tebusan periode berikutnya")
    Z.k("VOL_METER_UJI","Volume terjual menurut uji meter pelanggan","Volume sold per customer meter test","unit","KUANTITAS","-","OP-E4.2","Hasil uji meter pelanggan sampel dan laporan kehilangan zona")
    Z.c("CEK_VOL_METER","Cek volume terjual model sama dengan uji meter","Volume sold model vs meter test","L2.E10.VOL_TERTAGIH_TOTAL - "+f"{P}.VOL_METER_UJI","-","OP-E4.2","T4","Selisih dibahas sebagai kehilangan dan tidak dibukukan sebagai beban baru")
    Z.k("VOL_BERITA_ACARA","Volume angkut menurut berita acara pengguna","Volume moved per user acceptance report","unit","KUANTITAS","-","OP-E8.2; OP-E8.7","Berita acara meter yang ditandatangani pengguna dan operator hulu")
    Z.c("CEK_VOL_TRANSMISI","Cek volume angkut model sama dengan berita acara","Moved volume model vs acceptance report",f"JUMLAH_c(L2.E3.VOL_JUAL_BP[p={PTV},c]) - {P}.VOL_BERITA_ACARA","-","OP-E8.2; OP-E8.7","T5","Selisih dijelaskan oleh gas bakar kompresor dan line pack")
    Z.k("STOK_OPNAME","Stok bahan kimia menurut opname fisik","Chemical stock per physical count","unit","KUANTITAS","-","OP-E3.2","Opname fisik bahan kimia dan tabel ukur tangki")
    Z.c("CEK_STOK_OPNAME","Cek stok model sama dengan opname","Stock model vs physical count",f"L2.E3.STOK_UNIT[m=bahan kimia olah] - {P}.STOK_OPNAME","-","OP-E3.2; OP-E8.2","T6","Selisih dijelaskan oleh selisih opname yang dicatat")
    # ---------- kepemilikan dan porsi ----------
    Z.c("CEK_PORSI_BERSAMA","Cek porsi biaya bersama kedua engine menutup seluruh biaya","Shared cost shares of both engines sum to full",f"{P}.PORSI_BERSAMA_E10 + {P}.PORSI_BERSAMA_E3 - {L1S}","-","OP-E3.6","",
        "Selisih berarti sebagian biaya SDM bersama tidak terbebani atau terbebani ganda")
    Z.c("CEK_KEPEMILIKAN_KANAL","Cek kanal milik engine lain kosong","Channel ownership check",
        f"JUMLAH_o(L2.E10.PDPT_NETO[o,c={CI}]) + JUMLAH_o(L2.E10.PDPT_NETO[o,c={CT}]) + JUMLAH_o(L2.E10.PDPT_NETO[o,c={CM}]) + JUMLAH_p(L2.E3.PDPT_NETO[p,c={CG}]) + JUMLAH_p(L2.E3.PDPT_NETO[p,c={CA}])",
        "-","OP-E6.2; OP-E8.4","","Harus kosong: kanal ritel hanya di engine pelanggan; kanal internal, transmisi, dan terminal hanya di engine pengolahan")
    Z.c("CEK_VOL_ENGINE","Cek volume pasok engine pengolahan sama dengan volume masuk jaringan","Processing supply volume vs network input volume",
        f"JUMLAH_p(L2.E3.VOL_JUAL_BP[p,c={CI}]) - L2.E10.VOL_DISTRIBUSI","-","OP-E4.1","","Selisih berarti rencana pasok dan rencana distribusi tidak sama")
    return Z


# =====================================================================================
# OPS-76 telekomunikasi: E10 (ritel dan interkoneksi) + E5 (grosir, menara, hak frekuensi)
# =====================================================================================
def bangun76():
    Z = L3("OPS-76"); P = Z.P
    OP_, OS_, OF_, OI_ = "paket seluler prabayar", "paket seluler pascabayar", "paket fixed broadband", "mitra interkoneksi dan roaming"
    C_PRE, C_POST, C_FIX, C_IC, C_WS, C_TW = ("penjualan prabayar lewat distributor", "langganan pascabayar", "layanan fixed broadband",
        "interkoneksi dan roaming", "grosir dan korporasi kapasitas", "penyewa menara dan serat")
    T_CAP, T_TW = "jalur sewa dan hak guna", "slot menara dan serat"
    K_FR, K_LV = "hak penggunaan frekuensi", "pungutan regulator pendapatan grosir"
    Y_IC, Y_ST, Y_LS = "interkoneksi menit keluar", "sewa situs pihak lain", "listrik situs"
    Y_FR = K_FR
    KANAL = "; ".join([C_PRE, C_POST, C_FIX, C_IC, C_WS, C_TW])
    Z.d("PAKET_E10","Paket ritel dan mitra interkoneksi","Retail plans and interconnection partners","o","L2.E10.PAKET","OP-E3.1",
        "; ".join([OP_, OS_, OF_, OI_]) + "; Milik engine pelanggan: pendapatan seluler, fixed broadband, dan interkoneksi")
    Z.d("KANAL_E10","Kanal engine pelanggan","Customer engine channels","c","L2.E10.KANAL","OP-E3.2",
        KANAL + "; Milik engine pelanggan: kanal prabayar, pascabayar, fixed broadband, dan interkoneksi; kanal grosir dan menara dikosongkan di sini")
    Z.d("JENJANG_E10","Jenjang tarif pemakaian","Usage tariff tiers","t","L2.E10.JENJANG","OP-E4.2","jenjang dasar; jenjang tambahan; Milik engine pelanggan")
    Z.d("PERANGKAT_E10","Perangkat bundel pelanggan","Customer bundled devices","v","L2.E10.PERANGKAT","OP-E3.5","perangkat genggam bundel; modem dan router pelanggan; Milik engine pelanggan")
    Z.d("SEGMEN_E10","Segmen kapasitas jaringan","Network capacity segments","w","L2.E10.SEGMEN","OP-E7.1","jaringan akses seluler; jaringan akses tetap; Milik engine pelanggan")
    Z.d("JENIS_BIAYA_E10","Jenis biaya per pemakaian","Usage-based cost types","y","L2.E10.JENIS_BIAYA","OP-E6.4",
        "; ".join([Y_IC, Y_FR, Y_ST, Y_LS]) + "; Milik engine pelanggan")
    Z.d("FASE_E10","Fase kerja teknologi","Technology work phases","h","L2.E10.FASE","OP-E7.1","fase teknologi tidak dipakai; Milik engine pelanggan")
    Z.d("POOL_E10","Anggota pool biaya layanan pelanggan","Customer service cost pool members","g","","OP-E7.2",
        "biaya SDM operasi jaringan; upah tidak langsung jaringan; gaji staf jaringan; penyusutan fasilitas jaringan; pusat data dan kolokasi; keamanan jaringan; pemeliharaan jaringan dan platform; asuransi jaringan; Urutan sama dengan susunan pool engine pelanggan")
    Z.d("UNIT_TIPE_E5","Jenis unit kapasitas grosir","Wholesale capacity unit types","t","L2.E5.UNIT_TIPE","OP-E8.1",
        "; ".join([T_CAP, T_TW]) + "; Milik engine kapasitas: sewa kapasitas, hak guna tak dapat dicabut, sewa menara dan serat")
    Z.d("KANAL_E5","Kanal engine kapasitas","Capacity engine channels","c","L2.E5.KANAL","OP-E8.2",
        KANAL + "; Milik engine kapasitas: grosir dan korporasi kapasitas serta penyewa menara dan serat; kanal ritel dikosongkan di sini")
    Z.d("LAYANAN_E5","Layanan tambahan","Additional services","q","L2.E5.LAYANAN","OP-E8.1","layanan tambahan tidak dipakai; Milik engine kapasitas")
    Z.d("BAHAN_E5","Suku cadang situs","Site spare parts","m","L2.E5.BAHAN","OP-E7.2","suku cadang situs; Milik engine kapasitas")
    Z.d("ENERGI_E5","Energi situs","Site energy","j","L2.E5.JENIS_ENERGI","OP-E7.4","listrik situs menara; bahan bakar genset; Milik engine kapasitas")
    Z.d("KONSESI_E5","Hak izin dan pungutan","Licence rights and levies","o","L2.E5.KONSESI","OP-E1.3",
        "; ".join([K_FR, K_LV]) + "; Milik engine kapasitas: hak penggunaan frekuensi sebagai aset takberwujud dan pungutan regulator atas pendapatan grosir")
    Z.d("JUDUL_E5","Judul tayang","Titles","w","L2.E5.JUDUL","OP-E8.1","judul tidak dipakai; Milik engine kapasitas")
    Z.d("POOL_E5","Anggota pool biaya situs","Site cost pool members","g","","OP-E7.2",
        "upah tidak langsung situs; gaji staf situs; penyusutan menara dan serat; listrik situs; air situs; pemeliharaan alat situs; pemeliharaan bangunan situs; kebersihan dan keamanan situs; mutu dan keselamatan situs; asuransi situs; Urutan sama dengan susunan pool engine kapasitas")

    ST10 = {"MUATAN_PEL":"OP-E7.1","PORSI_SEGMEN":"OP-E7.1","KAP_JARINGAN":"OP-E7.1","PEL_BARU":"OP-E3.3","CHURN_PCT":"OP-E5.3","PORSI_AKTIF_BARU":"OP-E3.3",
       "ARPU":"OP-E3.1","VOL_PEL":"OP-E4.1; OP-E4.2","BATAS_BAWAH":"OP-E4.2","BATAS_ATAS":"OP-E4.2","TARIF_JENJANG":"OP-E4.2; OP-E6.1","DISKON_PCT":"OP-E3.1; OP-E3.4",
       "PERANGKAT_BARU":"OP-E3.5","PORSI_DIJUAL":"OP-E3.5","BAYAR_PERANGKAT":"OP-E3.5","SSP_PERANGKAT":"OP-E3.5","SSP_BERULANG":"OP-E3.5","KOMITMEN_KONTRAK":"OP-E3.5",
       "HARGA_LOKAL":"OP-E3.5","HARGA_USD":"OP-E3.5","DIO_PERANGKAT":"OP-E3.5","HARGA_PASANG":"OP-E3.5","UMUR_PERANGKAT":"OP-E3.5","BIAYA_AKTIVASI":"OP-E3.3",
       "UMUR_PELANGGAN":"OP-E3.6","PORSI_PRABAYAR":"OP-E3.4","HARI_MUKA":"OP-E3.4","PORSI_KEDALUWARSA":"OP-E5.5","HARI_BELUM_TAGIH":"OP-E5.1",
       "PUNGUTAN_PCT":"OP-E4.6","HARI_BAYAR_PUNGUTAN":"OP-E4.6","KOMISI_UNIT":"OP-E3.6","HARGA_BIAYA":"OP-E6.1; OP-E1.4; OP-E7.3; OP-E7.4","KAP_NORMAL":"OP-E7.1","PORSI_BERSAMA":"OP-E7.2"}
    sk10 = lambda nm: nm in ("LIS_BARU","HARGA_LISENSI","PORSI_PEMELIHARAAN","MENIT_HENTI","MENIT_TARGET","TARIF_KREDIT","JAM_FASE","JAM_OPERASI","JAM_PRODUKTIF",
        "PORSI_KAPITAL","PORSI_RILIS","UMUR_MANFAAT","PORSI_PERPANJANG","KOMISI_PERP_UNIT","TIKET_PER_PEL","BIAYA_TIKET","GARANSI_PCT","PORSI_SELESAI_GARANSI",
        "BEBAN_RUGI_KONTRAK","PAKAI_RUGI_KONTRAK","PORSI_INTERNAL","BIAYA_PASOKAN_UNIT","VOL_DISTRIBUSI","PAKAI_BIAYA","KOMPENSASI_UNIT")
    isi(Z, E10R, "L2.E10", "E10", " – engine pelanggan", " – customer engine", lambda nm: ST10.get(nm, "OP-E7.2"), sk10)
    ST5 = {"UNIT_TUTUP":"OP-E8.3","HARI_TUTUP":"OP-E8.3","LUAS_UNIT":"OP-E8.1","MIN_TAGIH":"OP-E8.2","DISKON_PCT":"OP-E8.2","KLAIM_PCT":"OP-E8.2",
       "TERIMA_MUKA":"OP-E8.4","MASA_MUKA":"OP-E8.4","DEPOSIT_TERIMA":"OP-E8.4","DEPOSIT_KEMBALI":"OP-E8.4","DEPOSIT_POTONG":"OP-E8.4","PUNGUT_PCT":"OP-E4.6",
       "HARI_BELUM_TAGIH":"OP-E8.4","TARIF_SELISIH":"OP-E8.6","INSENTIF_BAYAR":"OP-E8.4","MASA_INSENTIF":"OP-E8.4","CAPEX_PROPERTI":"OP-E1.2; OP-E1.5; OP-E2.5",
       "JAM_ORANG_UNIT":"OP-E7.2","BASIS_UPAH":"OP-E7.2","TARIF_BORONG":"OP-E7.2","JAM_ORANG_HARI":"OP-E7.2","HC_HARIAN":"OP-E7.2","RESEP_UNIT":"OP-E7.2",
       "HARGA_LOKAL":"OP-E7.2","HARGA_USD":"OP-E7.2","DIO_BAHAN":"OP-E7.2","ENERGI_UNIT":"OP-E7.4","HARGA_ENERGI":"OP-E7.4","POOL_LISTRIK_DASAR":"OP-E7.4",
       "OKUPANSI_NORMAL":"OP-E7.1","JAM_ALAT_UNIT":"OP-E7.2","POOL_VAR_PCT":"OP-E7.2","PORSI_BERSAMA":"OP-E7.2","BEBAN_JUAL_LAIN":"OP-E8.1",
       "MODE_KONSESI":"OP-E1.3","KEWAJIBAN_KONSESI":"OP-E1.3; OP-E1.4","BAYAR_KONSESI":"OP-E1.3","SISA_BULAN":"OP-E1.4","PCT_BAGI":"OP-E4.6","TARIF_AKRESI_LIAB":"OP-E1.4"}
    keep5 = set(ST5) | {"POOL_AIR_DASAR","POOL_PEML_ALAT_DASAR","POOL_PEML_BANG_DASAR","POOL_KEBERSIHAN_DASAR","POOL_MUTU_DASAR","POOL_ASURANSI_DASAR"}
    sk5 = lambda nm: nm not in keep5
    isi(Z, E5R, "L2.E5", "E5", " – engine kapasitas", " – capacity engine", lambda nm: ST5.get(nm, "OP-E7.2"), sk5)

    # ---------- isian khusus engine kapasitas: grosir dan menara ----------
    Z.f("PUTARAN_BULAN","Putaran unit sewa per bulan","Unit rental turns per month","putaran/hari","TARIF",f"{L1S} / L2.E5.HARI_JUAL[t]","t","OP-E8.1; OP-E8.6", masuk="L2.E5.PUTARAN[t]",
        cat="Unit dijual per unit-bulan: kapasitas bulanan sama dengan unit tersedia")
    Z.a("KAPASITAS_TERPASANG","Kapasitas jalur sewa dan hak guna tersedia","Leasable line and IRU capacity available","unit","KUANTITAS","-","OP-E8.1",
        masuk=f"L2.E5.UNIT_FISIK[t={T_CAP}]", sifat="VAR")
    Z.a("KAPASITAS_DIPESAN","Permintaan kapasitas grosir dan korporasi","Wholesale and corporate capacity demand","unit-waktu","KUANTITAS","-","OP-E8.2",
        masuk=f"L2.E5.PERMINTAAN[t={T_CAP},c={C_WS}]", sifat="VAR")
    Z.a("TARIF_KAPASITAS","Tarif sewa kapasitas per unit-bulan","Capacity rental tariff per unit-month","Rp/unit-waktu","TARIF","-","OP-E8.1",
        masuk=f"L2.E5.TARIF[t={T_CAP},c={C_WS}]", sifat="VAR")
    Z.a("SITUS_MENARA","Jumlah situs menara dan serat disewakan","Number of leased tower and fibre sites","unit","KUANTITAS","-","OP-E8.6", sifat="VAR")
    Z.a("SLOT_PER_SITUS","Slot tersedia per situs","Slots available per site","unit","KUANTITAS","-","OP-E8.6", sifat="VAR")
    Z.a("PENYEWA_PER_SITUS","Penyewa per situs","Tenants per site","unit","KUANTITAS","-","OP-E8.6", sifat="VAR")
    Z.a("TARIF_SEWA_MENARA","Tarif sewa menara dan serat per slot-bulan","Tower and fibre rental tariff per slot-month","Rp/unit-waktu","TARIF","-","OP-E8.6",
        masuk=f"L2.E5.TARIF[t={T_TW},c={C_TW}]", sifat="VAR")
    Z.f("SLOT_TOTAL","Slot menara dan serat tersedia","Tower and fibre slots available","unit","KUANTITAS",f"{P}.SITUS_MENARA * {P}.SLOT_PER_SITUS","-","OP-E8.6",
        masuk=f"L2.E5.UNIT_FISIK[t={T_TW}]")
    Z.f("PENYEWA_TOTAL","Penyewa menara dan serat terikat","Tower and fibre tenants contracted","unit-waktu","KUANTITAS",f"{P}.SITUS_MENARA * {P}.PENYEWA_PER_SITUS","-","OP-E8.6",
        masuk=f"L2.E5.PERMINTAAN[t={T_TW},c={C_TW}]")
    # hak frekuensi sebagai aset takberwujud diamortisasi garis lurus lewat sisa lalu lintas = lalu lintas periode kali sisa bulan
    Z.a("SISA_MASA_HAK","Sisa masa hak frekuensi dalam bulan","Remaining frequency right term in months","bulan","KUANTITAS","-","OP-E1.4", masuk=f"L2.E5.SISA_BULAN[o={K_FR}]", sifat="TETAP",
        cat="Diisi sisa bulan termasuk bulan berjalan; amortisasi merata sepanjang sisa masa izin")
    Z.f("PORSI_GARIS_LURUS_FREKUENSI","Hak frekuensi diamortisasi garis lurus atas sisa masa izin","Frequency right amortised straight line","%","TARIF",L1S,"-","OP-E1.4", masuk=f"L2.E5.PORSI_GARIS_LURUS[o={K_FR}]",
        cat="Mode garis lurus mesin kapasitas: nilai tercatat dibagi sisa bulan masa izin")
    Z.f("PORSI_LALIN_FREKUENSI","Seluruh lalu lintas dikaitkan ke hak frekuensi","All traffic linked to frequency right","%","TARIF",L1S,"-","OP-E1.4", masuk=f"L2.E5.PORSI_LALIN[o={K_FR}]")
    Z.f("PORSI_LALIN_PUNGUTAN","Seluruh pendapatan grosir dikaitkan ke pungutan regulator","All wholesale revenue linked to regulator levy","%","TARIF",L1S,"-","OP-E4.6", masuk=f"L2.E5.PORSI_LALIN[o={K_LV}]",
        cat="Pungutan atas pendapatan grosir dan menara memakai mekanisme bagi hasil mesin kapasitas; dasar pendapatan neto, bukan kotor")
    # ---------- isian khusus engine pelanggan: biaya pemakaian ----------
    Z.a("MENIT_KELUAR_MITRA","Menit keluar per mitra interkoneksi","Outgoing minutes per interconnection partner","menit","KUANTITAS","-","OP-E6.2; OP-E6.3",
        masuk=f"L2.E10.PAKAI_BIAYA[o={OI_},y={Y_IC}]", sifat="VAR", cat="Menit keluar hasil rekonsiliasi dengan laporan mitra")
    Z.a("LEBAR_PITA","Lebar pita frekuensi dipakai","Frequency bandwidth in use","unit","KUANTITAS","-","OP-E1.4", sifat="VAR")
    Z.a("PORSI_PITA","Porsi pita per paket","Band share per plan","%","TARIF","o","OP-E1.4", sifat="VAR", cat="Jumlah porsi seluruh paket tidak melebihi seluruh pita; sisanya milik engine kapasitas")
    Z.f("PAKAI_FREKUENSI","Pita per pelanggan tertagih","Band per billed customer","unit/pelanggan","TARIF",
        G0("L2.E10.PEL_TAGIH_O[o]", f"{P}.LEBAR_PITA * {P}.PORSI_PITA[o] / L2.E10.PEL_TAGIH_O[o]"),"o","OP-E1.4", masuk=f"L2.E10.PAKAI_BIAYA[o,y={Y_FR}]")
    Z.a("SITUS_DISEWA","Situs milik pihak lain yang disewa operator","Third-party sites leased by operator","unit","KUANTITAS","-","OP-E7.3", sifat="VAR")
    Z.a("KWH_SITUS","Pemakaian listrik seluruh situs","Electricity use of all sites","unit","KUANTITAS","-","OP-E7.4", sifat="VAR")
    Z.a("PORSI_SITUS","Porsi situs dan listrik per paket","Site and electricity share per plan","%","TARIF","o","OP-E7.3", sifat="VAR", cat="Jumlah porsi seluruh paket tidak melebihi seluruh situs dan listrik")
    Z.f("PAKAI_SEWA","Situs disewa per pelanggan tertagih","Leased sites per billed customer","unit/pelanggan","TARIF",
        G0("L2.E10.PEL_TAGIH_O[o]", f"{P}.SITUS_DISEWA * {P}.PORSI_SITUS[o] / L2.E10.PEL_TAGIH_O[o]"),"o","OP-E7.3", masuk=f"L2.E10.PAKAI_BIAYA[o,y={Y_ST}]")
    Z.f("PAKAI_LISTRIK","Listrik situs per pelanggan tertagih","Site electricity per billed customer","unit/pelanggan","TARIF",
        G0("L2.E10.PEL_TAGIH_O[o]", f"{P}.KWH_SITUS * {P}.PORSI_SITUS[o] / L2.E10.PEL_TAGIH_O[o]"),"o","OP-E7.4", masuk=f"L2.E10.PAKAI_BIAYA[o,y={Y_LS}]")
    Z.a("HARI_TEMPO_DISTRIBUTOR","Hari tempo pembayaran distributor","Distributor payment days","hari","KUANTITAS","-","OP-E3.2")

    # ---------- peta UE ----------
    E10 = lambda x, o: f"JUMLAH_c(L2.E10.{x}[o={o},c])"
    E5C = lambda t: f"JUMLAH_c(L2.E5.PDPT_NETO[t={t},c])"
    PEL = "L2.E10.PEL_TAGIH_O[o]"
    Z.f("PELANGGAN_AKTIF","Pelanggan tertagih per paket","Billed customers per plan","pelanggan","KUANTITAS",PEL,"o","OP-E3.3", ue="sub")
    Z.f("ARPU_RATA","Pendapatan neto per pelanggan tertagih","Net revenue per billed customer","Rp/pelanggan","TARIF",G0(PEL, f"JUMLAH_c(L2.E10.PDPT_NETO[o,c]) / {PEL}"),"o","OP-E4.3; OP-E4.5", ue="arpu")
    Z.f("PAKAI_PER_PEL","Pemakaian per pelanggan tertagih","Usage per billed customer","satuan/pelanggan","KUANTITAS",G0(PEL, f"JUMLAH_c(L2.E10.VOL_TERTAGIH[o,c]) / {PEL}"),"o","OP-E4.2", ue="use")
    Z.f("TARIF_PAKAI_RATA","Tarif pemakaian rata-rata per satuan","Average usage tariff per unit","Rp/satuan","TARIF",
        G0("JUMLAH_c(L2.E10.VOL_TERTAGIH[o,c])", "JUMLAH_c(L2.E10.PDPT_PAKAI[o,c]) / JUMLAH_c(L2.E10.VOL_TERTAGIH[o,c])"),"o","OP-E4.2", ue="tar")
    Z.f("PDPT_NETO_TOTAL","Pendapatan neto kedua engine","Net revenue of both engines","Rp","SUBTOTAL","JUMLAH_c(L2.E10.IF_PDPT_NETO[c]) + JUMLAH_c(L2.E5.IF_PDPT_NETO[c])","-","OP-E4.5; OP-E8.4", ue="rev", fsli="Pendapatan")
    Z.f("HPP_TOTAL","Beban pokok kedua engine","Cost of revenue of both engines","Rp","SUBTOTAL","L2.E10.IF_HPP + L2.E5.IF_HPP","-","OP-E7.2; OP-E7.5", ue="hpp", fsli="Beban pokok pendapatan")
    Z.f("LABA_KOTOR","Laba kotor","Gross profit","Rp","SUBTOTAL",f"{P}.PDPT_NETO_TOTAL - {P}.HPP_TOTAL","-","OP-E4.5", ue="g", fsli="Laba kotor",
        cat="Batas beban pokok: biaya situs, interkoneksi, penyusutan dan amortisasi jaringan dan izin, hak frekuensi, pungutan regulator, dan beban pokok perangkat; di luar beban pokok: amortisasi komisi")
    Z.f("DI_LUAR_HPP","Beban di luar beban pokok dari engine","Engine costs outside cost of revenue","Rp","MEMO","L2.E10.IF_BEBAN_JUAL_ENGINE","-","OP-E3.6", ue="memo", fsli="Analisis",
        cat="Amortisasi komisi inkremental; pemasaran dan umum berada di lapis umum")
    # ---------- pemetaan akun F1..F33 ----------
    def F(nm, lid, len_, rumus, lk, fr, fsli, ars="SUBTOTAL", cat="", ue=""): Z.f(nm, lid, len_, "Rp", ars, rumus, "-", lk, fr=fr, fsli=fsli, ue=ue, cat=cat)
    F("F_PDPT_PRABAYAR","Pendapatan seluler prabayar","Prepaid mobile revenue",E10("PDPT_NETO",OP_),"OP-E4.5; OP-E5.5","F1","Pendapatan seluler – prabayar", ue="pre")
    F("F_PDPT_PASCA_FIX","Pendapatan pascabayar dan fixed broadband","Postpaid and fixed broadband revenue",E10("PDPT_NETO",OS_)+" + "+E10("PDPT_NETO",OF_),"OP-E4.5; OP-E5.1","F2","Pendapatan pascabayar dan fixed broadband", ue="post")
    F("F_PDPT_INTERKONEKSI","Pendapatan interkoneksi","Interconnection revenue",E10("PDPT_NETO",OI_),"OP-E6.4","F3","Pendapatan interkoneksi", ue="ic")
    F("F_PDPT_KAPASITAS","Pendapatan kapasitas dan sewa","Capacity and rental revenue",E5C(T_CAP),"OP-E8.4","F4","Pendapatan kapasitas dan sewa", ue="cap")
    F("F_PDPT_MENARA","Pendapatan sewa menara dan serat","Tower and fibre rental revenue",E5C(T_TW),"OP-E8.6","F5","Pendapatan sewa menara dan serat", ue="twr")
    F("F_MUKA_KONTRAK","Pendapatan diterima di muka kontrak","Contract deferred revenue","JUMLAH_c(L2.E5.SALDO_MUKA[c])","OP-E8.4","F6","Pendapatan diterima di muka – kontrak")
    F("F_PDPT_PERANGKAT","Pendapatan penjualan perangkat","Device sales revenue","JUMLAH_o(JUMLAH_c(L2.E10.PDPT_PERANGKAT[o,c]))","OP-E3.5","F7","Pendapatan penjualan perangkat")
    F("F_KOMISI_DISTRIBUTOR","Pengurang pendapatan komisi distributor","Distributor commission deduction",E10("DISKON",OP_),"OP-E3.4","F8","Pengurang pendapatan – komisi distributor", ue="cdist")
    F("F_MUKA_PRABAYAR","Pendapatan diterima di muka prabayar","Prepaid deferred revenue","JUMLAH_o(JUMLAH_c(L2.E10.SALDO_MUKA[o,c]))","OP-E3.4; OP-E5.5","F9","Pendapatan diterima di muka – prabayar")
    F("F_PIUTANG_PASCA","Piutang usaha pascabayar","Postpaid trade receivables","JUMLAH_c(L1.14.PIUTANG[c])","OP-E5.1; OP-E5.2","F10","Piutang usaha – pascabayar","MEMO","Dihitung di lapis umum modal kerja dari dasar tagihan; prabayar tanpa dasar piutang")
    F("F_PIUTANG_DISTRIBUTOR","Piutang distributor","Distributor receivable",f"JUMLAH_c(L2.E10.TERIMA_MUKA[o={OP_},c]) * {P}.HARI_TEMPO_DISTRIBUTOR / {HK}","OP-E3.2","F11","Piutang distributor","MEMO",
      "Memo: mesin tidak memberi dasar piutang prabayar sehingga piutang distributor belum dibukukan")
    F("F_CKPN","Cadangan kerugian kredit ekspektasian","Expected credit loss allowance","JUMLAH_c(L1.14.CKPN_SALDO[c])","OP-E5.4","F12","Cadangan kerugian kredit ekspektasian","MEMO", ue="dso")
    F("F_PIUTANG_IC","Piutang interkoneksi","Interconnection receivable",f"L1.14.PIUTANG[c={C_IC}]","OP-E6.5","F13","Piutang interkoneksi","MEMO")
    F("F_UTANG_IC","Utang interkoneksi","Interconnection payable","L1.14.UTANG_LAIN","OP-E6.5","F14","Utang interkoneksi","MEMO","Utang lain-lain lapis umum; saldo bersih mitra tidak dipisah")
    F("F_ASET_SPEKTRUM","Aset izin spektrum","Spectrum licence asset",f"L2.E5.SALDO_HAK[o={K_FR}]","OP-E1.3; OP-E1.4","F15","Aset izin spektrum")
    F("F_BEBAN_FREKUENSI","Beban hak penggunaan frekuensi","Frequency right expense",f"JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y={Y_FR}])","OP-E1.4","F16","Beban hak penggunaan frekuensi", ue="frq")
    F("F_ADP","Aset dalam pembangunan","Assets under construction","JUMLAH_a(L1.11.ADP[a])","OP-E2.3","F17","Aset dalam pembangunan","MEMO", ue="cx")
    F("F_ASET_JARINGAN","Aset tetap jaringan","Network fixed assets","JUMLAH_a(L1.11.NILAI_BUKU[a])","OP-E2.5","F18","Aset tetap jaringan","MEMO")
    F("F_PROVISI_BONGKAR","Provisi pembongkaran aset","Asset dismantling provision","L1.12.PROVISI","OP-E2.4","F19","Provisi pembongkaran aset","MEMO","Provisi umum lapis umum; kapitalisasi ke aset menara belum ada")
    F("F_ROU","Aset hak guna menara","Tower right-of-use assets","JUMLAH_l(L1.12.ROU[l])","OP-E7.3","F20","Aset hak guna – menara","MEMO")
    F("F_LIAB_SEWA","Liabilitas sewa","Lease liabilities","JUMLAH_l(L1.12.LIAB_SEWA[l])","OP-E7.3","F21","Liabilitas sewa","MEMO")
    F("F_BEBAN_SEWA_SITUS","Beban sewa situs","Site rent expense",f"JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y={Y_ST}])","OP-E7.3","F22","Beban sewa situs", ue="site")
    F("F_BEBAN_INTERKONEKSI","Beban interkoneksi","Interconnection expense",f"JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y={Y_IC}])","OP-E6.4","F23","Beban interkoneksi", ue="icx")
    F("F_BEBAN_LISTRIK","Beban listrik dan energi jaringan","Network electricity and energy expense",f"JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y={Y_LS}]) + L2.E5.POOL_LISTRIK","OP-E7.4","F24","Beban listrik dan energi jaringan")
    F("F_BEBAN_PERAWATAN","Beban perawatan jaringan","Network maintenance expense","L2.E10.POOL_PEML_PLATFORM + L2.E5.POOL_PEML_ALAT + L2.E5.POOL_PEML_BANG","OP-E7.2","F25","Beban perawatan jaringan")
    F("F_PENYUSUTAN","Beban penyusutan dan amortisasi","Depreciation and amortisation expense","L2.E10.POOL_PENY + L2.E5.POOL_PENY + JUMLAH_v(L2.E10.PENY_PERANGKAT[v]) + JUMLAH_o(L2.E5.AMORT_HAK[o])","OP-E7.5; OP-E2.5","F26","Beban penyusutan dan amortisasi", ue="dep")
    F("F_PERS_PERANGKAT","Persediaan perangkat","Device inventory","JUMLAH_v(L2.E10.SALDO_PERANGKAT[v])","OP-E3.5","F27","Persediaan perangkat")
    F("F_HPP_PERANGKAT","Beban pokok perangkat","Device cost of goods","JUMLAH_v(L2.E10.HPP_PERANGKAT[v])","OP-E3.5","F28","Beban pokok perangkat", ue="dvc")
    F("F_ASET_KONTRAK","Aset kontrak","Contract assets","JUMLAH_o(JUMLAH_c(L2.E10.ASET_BUNDEL[o,c] + L2.E10.ASET_BELUM_TAGIH[o,c])) + JUMLAH_c(L2.E5.ASET_KONTRAK[c])","OP-E3.5; OP-E8.3","F29","Aset kontrak")
    F("F_ASET_KOMISI","Aset biaya memperoleh kontrak","Contract acquisition cost asset","JUMLAH_o(JUMLAH_c(L2.E10.ASET_KOMISI[o,c]))","OP-E3.6","F30","Aset biaya memperoleh kontrak")
    F("F_AMORT_KOMISI","Beban amortisasi biaya memperoleh kontrak","Contract acquisition cost amortisation","JUMLAH_o(JUMLAH_c(L2.E10.AMORT_KOMISI[o,c]))","OP-E3.6","F31","Beban amortisasi biaya memperoleh kontrak", ue="cacu")
    F("F_PUNGUTAN","Beban pungutan regulator atas pendapatan","Regulator levy expense",f"JUMLAH_o(JUMLAH_c(L2.E10.PUNGUTAN[o,c])) + L2.E5.BAGI_HASIL[o={K_LV}]","OP-E4.6","F32","Beban pungutan regulator atas pendapatan", ue="lev")
    F("F_UTANG_PUNGUTAN","Utang pungutan regulator","Regulator levy payable",f"L2.E10.SALDO_PUNGUTAN + L2.E5.SALDO_UTANG_BAGI[o={K_LV}]","OP-E4.6","F33","Utang pungutan regulator")
    # ---------- aktual dan cek T1..T7 ----------
    Z.k("PDPT_PRABAYAR_GL","Pendapatan prabayar menurut buku besar dan sistem pengisian","Prepaid revenue per ledger and charging system","Rp","ARUS","-","OP-E4.5","Buku besar pendapatan dan laporan sistem pengisian online",akun="PENJUALAN",fsli="Pendapatan seluler – prabayar")
    Z.c("CEK_PDPT_PRABAYAR","Cek pendapatan prabayar model sama dengan buku besar","Prepaid revenue model vs ledger",f"{P}.F_PDPT_PRABAYAR - {P}.PDPT_PRABAYAR_GL","-","OP-E4.3; OP-E4.5","T1","Selisih dijelaskan oleh pulsa kedaluwarsa dan jadwal akhir bulan")
    Z.k("SALDO_PULSA_AKTIF","Saldo pulsa aktif menurut sistem pengisian dan buku besar","Active prepaid balance per charging system","Rp","SALDO","-","OP-E3.4","Laporan saldo pulsa dan kuota aktif sistem pengisian online",akun="K14_LIAB_MUKA",fsli="Pendapatan diterima di muka – prabayar")
    Z.c("CEK_SALDO_PULSA","Cek pendapatan diterima di muka prabayar model sama dengan saldo pulsa","Prepaid deferred revenue model vs balance",f"{P}.F_MUKA_PRABAYAR - {P}.SALDO_PULSA_AKTIF","-","OP-E3.4; OP-E5.5","T2")
    Z.k("BEBAN_IC_MITRA","Beban interkoneksi menurut penyelesaian mitra","Interconnection expense per partner settlement","Rp","ARUS","-","OP-E6.5","Laporan penyelesaian mitra dan tagihan",akun="K14_HPP_PEMAKAIAN",fsli="Beban interkoneksi")
    Z.c("CEK_BEBAN_IC","Cek beban interkoneksi model sama dengan penyelesaian mitra","Interconnection expense model vs settlement",f"{P}.F_BEBAN_INTERKONEKSI - {P}.BEBAN_IC_MITRA","-","OP-E6.3; OP-E6.5","T3")
    AB("K22_HPP_SEWA_SITUS","Beban pokok telekomunikasi – sewa situs pihak lain","beban")
    Z.k("SEWA_SITUS_FAKTUR","Sewa situs menurut tagihan pemilik situs","Site rent per landlord invoices","Rp","ARUS","-","OP-E7.3","Tagihan pemilik situs dan kontrak sewa",akun="K22_HPP_SEWA_SITUS",fsli="Beban sewa situs")
    Z.c("CEK_SEWA_SITUS","Cek sewa situs model sama dengan tagihan pemilik","Site rent model vs landlord invoices",f"{P}.F_BEBAN_SEWA_SITUS - {P}.SEWA_SITUS_FAKTUR","-","OP-E7.3","T4")
    AB("K22_HPP_FREKUENSI","Beban pokok telekomunikasi – hak penggunaan frekuensi tahunan","beban")
    Z.k("FREKUENSI_TAGIHAN","Biaya hak penggunaan frekuensi menurut tagihan regulator","Frequency right fee per regulator invoice","Rp","ARUS","-","OP-E1.4","Surat tagihan regulator",akun="K22_HPP_FREKUENSI",fsli="Beban hak penggunaan frekuensi")
    Z.c("CEK_FREKUENSI","Cek biaya frekuensi model sama dengan tagihan regulator","Frequency fee model vs regulator invoice",f"{P}.F_BEBAN_FREKUENSI - {P}.FREKUENSI_TAGIHAN","-","OP-E1.4","T5")
    Z.k("PUNGUTAN_TAGIHAN","Pungutan regulator menurut surat tagihan dan bukti setor","Regulator levy per invoice and payment proof","Rp","ARUS","-","OP-E4.6","Surat tagihan dan bukti setor ke regulator",akun="K14_HPP_PUNGUTAN",fsli="Beban pungutan regulator atas pendapatan")
    Z.c("CEK_PUNGUTAN","Cek pungutan model sama dengan surat tagihan","Levy model vs regulator invoice",f"{P}.F_PUNGUTAN - {P}.PUNGUTAN_TAGIHAN","-","OP-E4.6","T6")
    Z.k("FAKTUR_SEWA_MENARA","Pendapatan sewa menara menurut faktur dan buku besar","Tower rental revenue per invoices and ledger","Rp","ARUS","-","OP-E8.6","Faktur sewa terbit, kontrak penyewa, dan buku besar",akun="PENJUALAN",fsli="Pendapatan sewa menara dan serat")
    Z.c("CEK_SEWA_MENARA","Cek pendapatan sewa menara model sama dengan faktur","Tower rental revenue model vs invoices",f"{P}.F_PDPT_MENARA - {P}.FAKTUR_SEWA_MENARA","-","OP-E8.6","T7")
    Z.k("PIUTANG_DISTRIBUTOR_LAPORAN","Piutang distributor menurut laporan distributor","Distributor receivable per distributor report","Rp","SALDO","-","OP-E3.2","Laporan penjualan voucher tempo dan pembayaran distributor",akun="PIUTANG",fsli="Piutang distributor")
    Z.c("CEK_PIUTANG_DISTRIBUTOR","Cek piutang distributor model sama dengan laporan distributor","Distributor receivable model vs distributor report",f"{P}.F_PIUTANG_DISTRIBUTOR - {P}.PIUTANG_DISTRIBUTOR_LAPORAN","-","OP-E3.2","")
    # ---------- kepemilikan dan porsi ----------
    Z.c("CEK_PORSI_BERSAMA","Cek porsi biaya bersama kedua engine menutup seluruh biaya","Shared cost shares of both engines sum to full",f"{P}.PORSI_BERSAMA_E10 + {P}.PORSI_BERSAMA_E5 - {L1S}","-","OP-E7.2","",
        "Selisih berarti sebagian biaya SDM bersama tidak terbebani atau terbebani ganda")
    Z.c("CEK_KEPEMILIKAN_KANAL","Cek kanal milik engine lain kosong","Channel ownership check",
        f"JUMLAH_o(L2.E10.PDPT_NETO[o,c={C_WS}]) + JUMLAH_o(L2.E10.PDPT_NETO[o,c={C_TW}]) + JUMLAH_t(L2.E5.PDPT_NETO[t,c={C_PRE}]) + JUMLAH_t(L2.E5.PDPT_NETO[t,c={C_POST}]) + JUMLAH_t(L2.E5.PDPT_NETO[t,c={C_FIX}]) + JUMLAH_t(L2.E5.PDPT_NETO[t,c={C_IC}])",
        "-","OP-E3.1; OP-E8.2","","Harus kosong: kanal ritel dan interkoneksi hanya di engine pelanggan, kanal grosir dan menara hanya di engine kapasitas")
    return Z


# =====================================================================================
# OPS-69 media siaran dan film: E5 (iklan, lisensi, pustaka konten) + E10 (kanal berbayar)
# =====================================================================================
def bangun69():
    Z = L3("OPS-69"); P = Z.P
    T_AD, T_LIC = "detik slot iklan", "paket lisensi dan hak siar"
    C_AD, C_LIC, C_TV, C_ST = "agensi iklan dan sponsor", "mitra lisensi dan distributor hak", "langganan TV berbayar", "langganan layanan streaming"
    O_TV, O_ST = "paket TV berbayar", "paket layanan streaming"
    K_FR, K_MU, K_BH = "hak penggunaan frekuensi siaran", "royalti hak cipta musik", "bagi hasil pemilik hak lisensi"
    W_OWN, W_LIC = "judul produksi sendiri", "judul lisensi pihak ketiga"
    Y_TR = "sewa transponder dan menara"
    KANAL = "; ".join([C_AD, C_LIC, C_TV, C_ST])
    Z.d("UNIT_TIPE_E5","Jenis unit jual iklan dan lisensi","Advertising and licence sales units","t","L2.E5.UNIT_TIPE","OP-E4.1",
        "; ".join([T_AD, T_LIC]) + "; Milik engine kapasitas: slot iklan dan sponsor serta paket lisensi dan hak siar")
    Z.d("KANAL_E5","Kanal engine kapasitas","Capacity engine channels","c","L2.E5.KANAL","OP-E4.2",
        KANAL + "; Milik engine kapasitas: agensi iklan dan mitra lisensi; kanal langganan dikosongkan di sini")
    Z.d("LAYANAN_E5","Layanan tambahan","Additional services","q","L2.E5.LAYANAN","OP-E4.1","layanan tambahan tidak dipakai; Milik engine kapasitas")
    Z.d("BAHAN_E5","Perlengkapan siaran","Broadcast supplies","m","L2.E5.BAHAN","OP-E3.4","perlengkapan siaran tidak dipakai; Milik engine kapasitas")
    Z.d("ENERGI_E5","Energi pemancar","Transmitter energy","j","L2.E5.JENIS_ENERGI","OP-E3.4","listrik pemancar; Milik engine kapasitas")
    Z.d("KONSESI_E5","Hak izin dan kewajiban royalti","Licence rights and royalty obligations","o","L2.E5.KONSESI","OP-E8.2",
        "; ".join([K_FR, K_MU, K_BH]) + "; Milik engine kapasitas: hak frekuensi sebagai aset takberwujud serta royalti dan bagi hasil sebagai persentase pendapatan")
    Z.d("JUDUL_E5","Judul program dan film","Program and film titles","w","L2.E5.JUDUL","OP-E2.3",
        "; ".join([W_OWN, W_LIC]) + "; Milik engine kapasitas: pustaka konten")
    Z.d("POOL_E5","Anggota pool biaya siaran","Broadcast cost pool members","g","","OP-E3.4",
        "upah tidak langsung siaran; gaji staf siaran; penyusutan peralatan siaran; listrik pemancar; air fasilitas siaran; pemeliharaan peralatan siaran; pemeliharaan bangunan studio; kebersihan dan keamanan studio; kepatuhan dan mutu siaran; asuransi siaran; Urutan sama dengan susunan pool engine kapasitas")
    Z.d("PAKET_E10","Paket langganan kanal berbayar","Pay channel subscription plans","o","L2.E10.PAKET","OP-E5.1",
        "; ".join([O_TV, O_ST]) + "; Milik engine pelanggan: pendapatan langganan TV berbayar dan streaming")
    Z.d("KANAL_E10","Kanal engine pelanggan","Customer engine channels","c","L2.E10.KANAL","OP-E5.3",
        KANAL + "; Milik engine pelanggan: kanal langganan TV berbayar dan streaming; kanal iklan dan lisensi dikosongkan di sini")
    Z.d("JENJANG_E10","Jenjang tarif pemakaian","Usage tariff tiers","t","L2.E10.JENJANG","OP-E5.1","jenjang dasar; Milik engine pelanggan")
    Z.d("PERANGKAT_E10","Perangkat penerima","Receiving devices","v","L2.E10.PERANGKAT","OP-E5.1","perangkat penerima dan dekoder; Milik engine pelanggan")
    Z.d("SEGMEN_E10","Segmen platform","Platform segments","w","L2.E10.SEGMEN","OP-E3.2","platform siaran dan streaming; Milik engine pelanggan")
    Z.d("JENIS_BIAYA_E10","Jenis biaya per pemakaian","Usage-based cost types","y","L2.E10.JENIS_BIAYA","OP-E3.4",Y_TR + "; Milik engine pelanggan")
    Z.d("FASE_E10","Fase kerja teknologi","Technology work phases","h","L2.E10.FASE","OP-E3.2","fase teknologi tidak dipakai; Milik engine pelanggan")
    Z.d("POOL_E10","Anggota pool biaya platform","Platform cost pool members","g","","OP-E3.4",
        "biaya SDM operasi platform; upah tidak langsung platform; gaji staf platform; penyusutan fasilitas platform; pusat data dan distribusi digital; keamanan siber; pemeliharaan platform; asuransi platform; Urutan sama dengan susunan pool engine pelanggan")

    ST5 = {"UNIT_TUTUP":"OP-E3.1","HARI_TUTUP":"OP-E3.1","LUAS_UNIT":"OP-E3.1","MIN_TAGIH":"OP-E6.2","DISKON_PCT":"OP-E4.1","KLAIM_PCT":"OP-E4.4",
       "TERIMA_MUKA":"OP-E4.6","MASA_MUKA":"OP-E4.6","DEPOSIT_TERIMA":"OP-E4.3","DEPOSIT_KEMBALI":"OP-E4.3","DEPOSIT_POTONG":"OP-E4.3","HARI_BELUM_TAGIH":"OP-E4.5",
       "POOL_LISTRIK_DASAR":"OP-E3.4","POOL_AIR_DASAR":"OP-E3.4","POOL_PEML_ALAT_DASAR":"OP-E3.4","POOL_PEML_BANG_DASAR":"OP-E3.4","POOL_KEBERSIHAN_DASAR":"OP-E3.4",
       "POOL_MUTU_DASAR":"OP-E3.5","POOL_ASURANSI_DASAR":"OP-E3.6","POOL_VAR_PCT":"OP-E3.4","OKUPANSI_NORMAL":"OP-E3.1","PORSI_BERSAMA":"OP-E3.4",
       "MODE_KONSESI":"OP-E8.2","KEWAJIBAN_KONSESI":"OP-E8.2","BAYAR_KONSESI":"OP-E8.2","SISA_BULAN":"OP-E8.2","PCT_BAGI":"OP-E6.5; OP-E8.3","TARIF_AKRESI_LIAB":"OP-E8.2",
       "KAP_KONTEN":"OP-E2.1; OP-E2.3; OP-E2.4","TAYANG":"OP-E7.2","SISA_TAYANG":"OP-E7.1","NILAI_PULIH":"OP-E7.4"}
    sk5 = lambda nm: nm not in ST5
    isi(Z, E5R, "L2.E5", "E5", " – engine kapasitas", " – capacity engine", lambda nm: ST5[nm], sk5)
    ST10 = {"PEL_BARU":"OP-E5.2","CHURN_PCT":"OP-E5.5","PORSI_AKTIF_BARU":"OP-E5.2","ARPU":"OP-E5.1","DISKON_PCT":"OP-E5.1","PERANGKAT_BARU":"OP-E5.1","PORSI_DIJUAL":"OP-E5.1",
       "BAYAR_PERANGKAT":"OP-E5.1","SSP_PERANGKAT":"OP-E5.1","SSP_BERULANG":"OP-E5.1","KOMITMEN_KONTRAK":"OP-E5.1","HARGA_LOKAL":"OP-E5.1","HARGA_USD":"OP-E5.1",
       "DIO_PERANGKAT":"OP-E5.1","HARGA_PASANG":"OP-E5.1","UMUR_PERANGKAT":"OP-E5.1","BIAYA_AKTIVASI":"OP-E5.2","UMUR_PELANGGAN":"OP-E5.1","KOMISI_UNIT":"OP-E5.1",
       "PORSI_PRABAYAR":"OP-E5.6","HARI_MUKA":"OP-E5.6","PORSI_KEDALUWARSA":"OP-E5.6","HARI_BELUM_TAGIH":"OP-E5.3","HARGA_BIAYA":"OP-E3.4",
       "POOL_PUSAT_DATA_DASAR":"OP-E3.4","POOL_KEAMANAN_DASAR":"OP-E3.5","POOL_PEML_PLATFORM_DASAR":"OP-E3.4","POOL_ASURANSI_DASAR":"OP-E3.6","POOL_VAR_PCT":"OP-E3.4",
       "KAP_NORMAL":"OP-E3.1","JAM_ORANG_PLAN":"OP-E3.4","JAM_MESIN_PLAN":"OP-E3.4","LUAS_PLAN":"OP-E3.4","PORSI_BERSAMA":"OP-E3.4"}
    isi(Z, E10R, "L2.E10", "E10", " – engine pelanggan", " – customer engine", lambda nm: ST10[nm], lambda nm: nm not in ST10)

    # ---------- isian khusus engine kapasitas ----------
    Z.a("DETIK_IKLAN_TERSEDIA","Detik slot iklan tersedia per hari","Advertising seconds available per day","unit","KUANTITAS","-","OP-E3.1",
        masuk=f"L2.E5.UNIT_FISIK[t={T_AD}]", sifat="VAR", cat="Dari grid mingguan: jam siar dikali batas iklan per jam")
    Z.a("PAKET_LISENSI_TERSEDIA","Paket lisensi dan hak siar tersedia","Licence packages available","unit","KUANTITAS","-","OP-E6.1",
        masuk=f"L2.E5.UNIT_FISIK[t={T_LIC}]", sifat="VAR")
    Z.a("PUTARAN_IKLAN","Putaran penjualan detik slot iklan per hari","Advertising second turns per day","putaran/hari","TARIF","-","OP-E3.1",
        masuk=f"L2.E5.PUTARAN[t={T_AD}]", sifat="VAR")
    Z.f("PUTARAN_LISENSI","Putaran paket lisensi per bulan","Licence package turns per month","putaran/hari","TARIF",f"{L1S} / L2.E5.HARI_JUAL[t={T_LIC}]","-","OP-E6.1",
        masuk=f"L2.E5.PUTARAN[t={T_LIC}]", cat="Paket lisensi dijual per paket-bulan")
    Z.a("DETIK_DIPESAN","Detik tayang dipesan agensi","Seconds ordered by agencies","unit-waktu","KUANTITAS","-","OP-E4.2",
        masuk=f"L2.E5.PERMINTAAN[t={T_AD},c={C_AD}]", sifat="VAR", cat="Detik tayang dikali hari dalam bulan menurut surat order")
    Z.a("PAKET_DIPESAN","Paket lisensi dipesan mitra","Licence packages ordered by partners","unit-waktu","KUANTITAS","-","OP-E6.2",
        masuk=f"L2.E5.PERMINTAAN[t={T_LIC},c={C_LIC}]", sifat="VAR")
    Z.a("TARIF_DETIK","Tarif neto per detik tayang","Net rate per aired second","Rp/unit-waktu","TARIF","-","OP-E4.1",
        masuk=f"L2.E5.TARIF[t={T_AD},c={C_AD}]", sifat="VAR", cat="Rate card sebelum diskon volume dan komisi agensi yang dimodelkan sebagai pengurang")
    Z.a("TARIF_PAKET","Harga kontrak paket lisensi per paket-bulan","Licence package contract price per package-month","Rp/unit-waktu","TARIF","-","OP-E6.2",
        masuk=f"L2.E5.TARIF[t={T_LIC},c={C_LIC}]", sifat="VAR")
    Z.a("SISA_MASA_HAK","Sisa masa izin frekuensi dalam bulan","Remaining frequency licence term in months","bulan","KUANTITAS","-","OP-E8.2", masuk=f"L2.E5.SISA_BULAN[o={K_FR}]", sifat="TETAP",
        cat="Diisi sisa bulan termasuk bulan berjalan; biaya izin tahunan diamortisasi merata sepanjang sisa masa izin")
    Z.f("PORSI_GARIS_LURUS_FREKUENSI","Hak frekuensi diamortisasi garis lurus atas sisa masa izin","Frequency right amortised straight line","%","TARIF",L1S,"-","OP-E8.2", masuk=f"L2.E5.PORSI_GARIS_LURUS[o={K_FR}]",
        cat="Mode garis lurus mesin kapasitas: nilai tercatat dibagi sisa bulan masa izin")
    for k_, nm_, lbl_, len_ in [(K_FR, "FREKUENSI", "izin frekuensi", "frequency licence"), (K_MU, "MUSIK", "royalti musik", "music royalty"), (K_BH, "BAGI_HASIL", "bagi hasil pemilik hak", "rights holder share")]:
        Z.f(f"PORSI_LALIN_{nm_}", f"Seluruh pendapatan dikaitkan ke {lbl_}", f"All revenue linked to {len_}", "%", "TARIF", L1S, "-", "OP-E8.2" if nm_ == "FREKUENSI" else "OP-E6.5",
            masuk=f"L2.E5.PORSI_LALIN[o={k_}]", cat="Royalti dan bagi hasil memakai mekanisme persentase pendapatan engine kapasitas; dasar pendapatan neto kedua kanal engine" if nm_ != "FREKUENSI" else "")
    # ---------- isian khusus engine pelanggan: sewa transponder ----------
    Z.a("TRANSPONDER_DISEWA","Transponder dan menara disewa operator","Transponders and towers leased","unit","KUANTITAS","-","OP-E3.4", sifat="VAR")
    Z.a("PORSI_TRANSPONDER","Porsi sewa transponder per paket","Transponder lease share per plan","%","TARIF","o","OP-E3.4", sifat="VAR", cat="Jumlah porsi seluruh paket tidak melebihi seluruh sewa")
    Z.f("PAKAI_TRANSPONDER","Transponder per pelanggan tertagih","Transponders per billed customer","unit/pelanggan","TARIF",
        G0("L2.E10.PEL_TAGIH_O[o]", f"{P}.TRANSPONDER_DISEWA * {P}.PORSI_TRANSPONDER[o] / L2.E10.PEL_TAGIH_O[o]"),"o","OP-E3.4", masuk=f"L2.E10.PAKAI_BIAYA[o,y={Y_TR}]")
    Z.a("JAM_SIAR","Jam siar menurut rencana","Planned broadcast hours","jam","KUANTITAS","-","OP-E3.2")

    # ---------- peta UE ----------
    E5C = lambda t: f"JUMLAH_c(L2.E5.PDPT_NETO[t={t},c])"
    PEL = "L2.E10.PEL_TAGIH_O[o]"
    Z.f("PDPT_NETO_TOTAL","Pendapatan neto kedua engine","Net revenue of both engines","Rp","SUBTOTAL","JUMLAH_c(L2.E5.IF_PDPT_NETO[c]) + JUMLAH_c(L2.E10.IF_PDPT_NETO[c])","-","OP-E4.5; OP-E5.6", ue="rev", fsli="Pendapatan")
    Z.f("HPP_TOTAL","Beban pokok kedua engine","Cost of revenue of both engines","Rp","SUBTOTAL","L2.E5.IF_HPP + L2.E10.IF_HPP","-","OP-E7.2", ue="hpp", fsli="Beban pokok pendapatan")
    Z.f("LABA_KOTOR","Laba kotor","Gross profit","Rp","SUBTOTAL",f"{P}.PDPT_NETO_TOTAL - {P}.HPP_TOTAL","-","OP-E4.5", ue="g", fsli="Laba kotor",
        cat="Batas beban pokok: amortisasi dan penurunan nilai aset program dan film, royalti dan bagi hasil, transmisi dan distribusi sinyal, hak frekuensi, dan penyusutan peralatan siaran; di luar beban pokok: akuisisi pelanggan")
    Z.f("DI_LUAR_HPP","Beban akuisisi pelanggan di luar beban pokok","Customer acquisition outside cost of revenue","Rp","MEMO","L2.E10.IF_BEBAN_JUAL_ENGINE","-","OP-E5.1", ue="memo", fsli="Analisis",
        cat="Amortisasi komisi inkremental; pemasaran dan umum berada di lapis umum")
    Z.f("SELL_THROUGH","Porsi detik iklan terjual terhadap tersedia","Share of advertising seconds sold","%","TARIF",f"L2.E5.OKUPANSI[t={T_AD}]","-","OP-E4.2", ue="sell")
    Z.f("TAYANG_SESUAI_ORDER","Porsi permintaan iklan yang ditolak atau tidak tayang","Share of advertising demand rejected","%","TARIF",f"L2.E5.TOLAK_PCT[t={T_AD}]","-","OP-E3.3; OP-E4.4", ue="air",
        cat="Spot diganti dan tidak tayang menurut log as-run")
    Z.f("CHURN_RATE","Tingkat berhenti per paket","Churn rate per plan","%","TARIF","L2.E10.CHURN_PCT[o]","o","OP-E5.5", ue="churn")
    Z.f("BIAYA_AKUISISI_PEL","Biaya akuisisi per pelanggan baru","Acquisition cost per new subscriber","Rp/pelanggan","TARIF",
        G0("JUMLAH_c(L2.E10.PEL_BARU_BP[o,c])","JUMLAH_c(L2.E10.KOMISI_KAPITAL[o,c]) / JUMLAH_c(L2.E10.PEL_BARU_BP[o,c])"),"o","OP-E5.1", ue="cacu")
    Z.f("BIAYA_KONTEN_BARU","Biaya kapitalisasi judul bulan ini","Capitalised title cost this month","Rp","MEMO","JUMLAH_w(L2.E5.KAP_KONTEN[w])","-","OP-E2.2; OP-E2.3", ue="pcost", fsli="Analisis")
    Z.f("POLA_AMORT","Porsi nilai tercatat judul diamortisasi bulan ini","Share of title carrying value amortised","%","TARIF",
        G0("JUMLAH_w(AWAL(L2.E5.SALDO_KONTEN[w])) + JUMLAH_w(L2.E5.KAP_KONTEN[w])","JUMLAH_w(L2.E5.AMORT_KONTEN[w]) / (JUMLAH_w(AWAL(L2.E5.SALDO_KONTEN[w])) + JUMLAH_w(L2.E5.KAP_KONTEN[w]))"),"-","OP-E7.1; OP-E7.3", ue="amort")
    Z.f("BIAYA_TRANSMISI_JAM","Biaya transmisi per jam siar","Transmission cost per broadcast hour","Rp/jam","TARIF",G0(f"{P}.JAM_SIAR", f"{P}.F_TRANSMISI / {P}.JAM_SIAR"),"-","OP-E3.2; OP-E3.4", ue="txh")
    # ---------- pemetaan akun F1..F23 ----------
    def F(nm, lid, len_, rumus, lk, fr, fsli, ars="SUBTOTAL", cat="", ue=""): Z.f(nm, lid, len_, "Rp", ars, rumus, "-", lk, fr=fr, fsli=fsli, ue=ue, cat=cat)
    F("F_PDPT_IKLAN","Pendapatan iklan","Advertising revenue",E5C(T_AD),"OP-E4.5","F1","Pendapatan iklan", ue="ad")
    F("F_POTONGAN_AGENSI","Pengurang pendapatan komisi agensi dan diskon volume","Agency commission and volume discount deduction",f"JUMLAH_c(L2.E5.DISKON[t={T_AD},c])","OP-E4.1","F2","Pengurang pendapatan – komisi agensi dan diskon volume", ue="rate")
    F("F_PDPT_LANGGANAN","Pendapatan langganan","Subscription revenue","JUMLAH_o(JUMLAH_c(L2.E10.PDPT_NETO[o,c]))","OP-E5.6","F3","Pendapatan langganan", ue="sub")
    F("F_PDPT_LISENSI","Pendapatan lisensi dan hak siar","Licence and broadcast rights revenue",E5C(T_LIC),"OP-E6.3; OP-E6.4","F4","Pendapatan lisensi dan hak siar", ue="lic")
    F("F_PIUTANG_AGENSI","Piutang usaha agensi","Agency trade receivables",f"L1.14.PIUTANG[c={C_AD}]","OP-E4.5; OP-E4.7","F5","Piutang usaha – agensi","MEMO","Dihitung di lapis umum modal kerja dari dasar tagihan", ue="dso")
    F("F_PIUTANG_PELANGGAN","Piutang usaha pelanggan langganan","Subscriber trade receivables",f"L1.14.PIUTANG[c={C_TV}] + L1.14.PIUTANG[c={C_ST}]","OP-E5.4","F6","Piutang usaha – pelanggan","MEMO")
    F("F_PIUTANG_LISENSI","Piutang usaha lisensi","Licence trade receivables",f"L1.14.PIUTANG[c={C_LIC}]","OP-E6.6","F7","Piutang usaha – lisensi","MEMO")
    F("F_MUKA_IKLAN","Pendapatan diterima di muka iklan","Advertising deferred revenue",f"L2.E5.SALDO_MUKA[c={C_AD}]","OP-E4.6","F8","Pendapatan diterima di muka – iklan")
    F("F_MUKA_LANGGANAN","Pendapatan diterima di muka langganan","Subscription deferred revenue","JUMLAH_o(JUMLAH_c(L2.E10.SALDO_MUKA[o,c]))","OP-E5.3; OP-E5.6","F9","Pendapatan diterima di muka – langganan")
    F("F_MUKA_LISENSI","Pendapatan diterima di muka lisensi","Licence deferred revenue",f"L2.E5.SALDO_MUKA[c={C_LIC}]","OP-E6.3","F10","Pendapatan diterima di muka – lisensi")
    F("F_KONTEN_PROSES","Aset program dan film dalam proses","Programs and films in progress","JUMLAH_w(JIKA(KOSONG(L2.E5.SISA_TAYANG[w]), L2.E5.SALDO_KONTEN[w], L1.0.NOL))","OP-E2.3","F11","Aset program dan film dalam proses")
    F("F_KONTEN_SIAP","Aset program dan film siap tayang","Programs and films ready for broadcast",f"JUMLAH_w(L2.E5.SALDO_KONTEN[w]) - {P}.F_KONTEN_PROSES","OP-E2.5; OP-E2.6; OP-E7.5","F12","Aset program dan film siap tayang", ue="lib")
    F("F_UM_HAK_SIAR","Uang muka hak siar","Broadcast rights advances","L1.14.UM_PEMASOK","OP-E2.5","F13","Uang muka hak siar","MEMO","Uang muka pemasok lapis umum; uang muka khusus hak siar tidak dipisah")
    F("F_UTANG_HAK_SIAR","Utang usaha hak siar","Broadcast rights payables","L1.14.UTANG_LAIN","OP-E2.5","F14","Utang usaha hak siar","MEMO","Utang lain-lain lapis umum; kewajiban lisensi tidak dipisah dari utang lain")
    F("F_AMORT_KONTEN","Beban amortisasi program dan film","Program and film amortisation","JUMLAH_w(L2.E5.AMORT_KONTEN[w])","OP-E7.2","F15","Beban amortisasi program dan film", ue="pc")
    F("F_TURUN_KONTEN","Beban penurunan nilai aset program","Program asset impairment","JUMLAH_w(L2.E5.PENURUNAN_KONTEN[w])","OP-E7.4","F16","Beban penurunan nilai aset program", ue="imp")
    F("F_ROYALTI","Beban royalti dan bagi hasil","Royalty and revenue share expense",f"L2.E5.BAGI_HASIL[o={K_MU}] + L2.E5.BAGI_HASIL[o={K_BH}]","OP-E6.5; OP-E8.3","F17","Beban royalti dan bagi hasil", ue="roy")
    F("F_UTANG_ROYALTI","Utang royalti","Royalty payable",f"L2.E5.SALDO_UTANG_BAGI[o={K_MU}] + L2.E5.SALDO_UTANG_BAGI[o={K_BH}]","OP-E6.5","F18","Utang royalti")
    F("F_TRANSMISI","Beban transmisi dan distribusi sinyal","Signal transmission and distribution expense",f"JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y={Y_TR}]) + L2.E5.POOL_LISTRIK + L2.E5.POOL_PEML_ALAT + L2.E5.POOL_PEML_BANG","OP-E3.4","F19","Beban transmisi dan distribusi sinyal", ue="tx")
    F("F_FREKUENSI","Beban izin dan biaya hak penggunaan frekuensi","Licence and frequency right expense",f"L2.E5.AMORT_HAK[o={K_FR}]","OP-E8.2","F20","Beban izin dan biaya hak penggunaan frekuensi", ue="frq")
    F("F_PENYUSUTAN","Beban penyusutan peralatan siaran","Broadcast equipment depreciation","L2.E5.POOL_PENY + L2.E10.POOL_PENY + JUMLAH_v(L2.E10.PENY_PERANGKAT[v])","OP-E3.6","F21","Beban penyusutan peralatan siaran", ue="cap")
    F("F_PROVISI_DENDA","Provisi denda dan sengketa","Fines and disputes provision","L1.12.PROVISI","OP-E8.4","F22","Provisi denda dan sengketa","MEMO")
    F("F_UTANG_PAJAK","Utang pajak lain","Other taxes payable","L1.14.UTANG_LAIN","OP-E8.5","F23","Utang pajak lain","MEMO","Utang lain-lain lapis umum; pajak tontonan dan hiburan tidak dipisah")
    # ---------- aktual dan cek T1..T5 ----------
    Z.k("PDPT_IKLAN_FAKTUR","Pendapatan iklan menurut faktur agensi dan buku besar","Advertising revenue per agency invoices and ledger","Rp","ARUS","-","OP-E4.5","Faktur terbit ke agensi, laporan pemantauan iklan pihak luar, dan buku besar",akun="PENJUALAN",fsli="Pendapatan iklan")
    Z.c("CEK_PDPT_IKLAN","Cek pendapatan iklan model sama dengan faktur agensi","Advertising revenue model vs agency invoices",f"{P}.F_PDPT_IKLAN - {P}.PDPT_IKLAN_FAKTUR","-","OP-E4.4; OP-E4.5","T1")
    Z.k("DETIK_PEMANTAUAN","Detik tayang menurut pemantauan iklan pihak luar","Aired seconds per external monitoring","unit-waktu","KUANTITAS","-","OP-E4.4","Laporan pemantauan iklan pihak luar dan log as-run master control")
    Z.c("CEK_DETIK_TAYANG","Cek detik tayang model sama dengan pemantauan","Aired seconds model vs monitoring",f"L2.E5.TERJUAL[t={T_AD},c={C_AD}] - {P}.DETIK_PEMANTAUAN","-","OP-E3.3; OP-E4.4","T1")
    Z.k("PDPT_LANGGANAN_BANK","Pendapatan langganan menurut sistem billing dan penerimaan bank","Subscription revenue per billing and bank receipts","Rp","ARUS","-","OP-E5.6","Sistem billing, rekening koran penerimaan, dan buku besar pendapatan langganan",akun="K14_PDPT_LANGGANAN",fsli="Pendapatan langganan")
    Z.c("CEK_PDPT_LANGGANAN","Cek pendapatan langganan model sama dengan billing dan bank","Subscription revenue model vs billing and bank",f"{P}.F_PDPT_LANGGANAN - {P}.PDPT_LANGGANAN_BANK","-","OP-E5.4; OP-E5.6","T2")
    Z.k("ASET_KONTEN_KONTRAK","Aset konten menurut sisa hak kontrak lisensi dan buku besar","Content asset per remaining contract rights and ledger","Rp","SALDO","-","OP-E7.5","Daftar kontrak lisensi sisa tayang dikali harga per tayang dan saldo aset program",akun="K17_ASET_KONTEN",fsli="Aset program dan film siap tayang")
    Z.c("CEK_ASET_KONTEN","Cek saldo aset konten model sama dengan sisa hak kontrak","Content asset model vs remaining contract rights","JUMLAH_w(L2.E5.SALDO_KONTEN[w]) - "+f"{P}.ASET_KONTEN_KONTRAK","-","OP-E7.4; OP-E7.5","T3")
    Z.k("ROYALTI_TAGIHAN","Royalti musik menurut tagihan lembaga manajemen kolektif","Music royalty per collective management invoice","Rp","ARUS","-","OP-E8.3","Tagihan lembaga manajemen kolektif dan buku besar beban royalti",akun="K17_BEBAN_BAGI_HASIL",fsli="Beban royalti dan bagi hasil")
    Z.c("CEK_ROYALTI_MUSIK","Cek royalti musik model sama dengan tagihan","Music royalty model vs invoice",f"L2.E5.BAGI_HASIL[o={K_MU}] - {P}.ROYALTI_TAGIHAN","-","OP-E8.3","T4")
    AB("K22_HPP_TRANSMISI","Beban pokok siaran – transmisi dan distribusi sinyal","beban")
    Z.k("TRANSMISI_TAGIHAN","Beban transmisi menurut tagihan penyedia transponder dan menara","Transmission expense per provider invoices","Rp","ARUS","-","OP-E3.4","Tagihan penyedia transponder, menara, dan listrik serta buku besar beban transmisi",akun="K22_HPP_TRANSMISI",fsli="Beban transmisi dan distribusi sinyal")
    Z.c("CEK_TRANSMISI","Cek beban transmisi model sama dengan tagihan penyedia","Transmission expense model vs provider invoices",f"{P}.F_TRANSMISI - {P}.TRANSMISI_TAGIHAN","-","OP-E3.4","T5")
    Z.k("JAM_SIAR_LOG","Jam siar menurut log master control","Broadcast hours per master control log","jam","KUANTITAS","-","OP-E3.2","Log playout master control dan laporan ketersediaan")
    Z.c("CEK_JAM_SIAR","Cek jam siar rencana sama dengan log master control","Planned broadcast hours vs master control log",f"{P}.JAM_SIAR - {P}.JAM_SIAR_LOG","-","OP-E3.2","")
    # ---------- kepemilikan dan porsi ----------
    Z.c("CEK_PORSI_BERSAMA","Cek porsi biaya bersama kedua engine menutup seluruh biaya","Shared cost shares of both engines sum to full",f"{P}.PORSI_BERSAMA_E10 + {P}.PORSI_BERSAMA_E5 - {L1S}","-","OP-E3.4","",
        "Selisih berarti sebagian biaya SDM bersama tidak terbebani atau terbebani ganda")
    Z.c("CEK_KEPEMILIKAN_KANAL","Cek kanal milik engine lain kosong","Channel ownership check",
        f"JUMLAH_o(L2.E10.PDPT_NETO[o,c={C_AD}]) + JUMLAH_o(L2.E10.PDPT_NETO[o,c={C_LIC}]) + JUMLAH_t(L2.E5.PDPT_NETO[t,c={C_TV}]) + JUMLAH_t(L2.E5.PDPT_NETO[t,c={C_ST}])",
        "-","OP-E4.2; OP-E5.1","","Harus kosong: kanal langganan hanya di engine pelanggan, kanal iklan dan lisensi hanya di engine kapasitas")
    return Z

# =====================================================================================
# keluaran
# =====================================================================================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"1":"tarif dan kapasitas","2":"pasokan dan kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil dan biaya",
        "8":"penjualan","9":"SDM dan upah","11":"aset tetap","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
def peta(kode, nonkeu, belum_man):
    rows = ROWS["L3-" + kode]; idx = {}
    for r in rows:
        for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
        for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
        for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
    fp = os.path.join(PETA, f"PETA-{kode}.csv")
    rin = list(csv.DictReader(open(fp, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
    for p in rin:
        rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
        if p["langkah"] in belum_man:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = belum_man[p["langkah"]]; belum.append(p["langkah"])
        elif p["langkah"] in nonkeu and not rs:
            p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = nonkeu[p["langkah"]]
        elif rs:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
            bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
            p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
        else:
            p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris lapis tiga untuk langkah ini"; belum.append(p["langkah"])
    with open(fp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
    print("PETA", kode, len(rin), "belum:", belum)

def tulis():
    os.makedirs(BP, exist_ok=True)
    for tab, rows in ROWS.items():
        with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
        print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
    with open(os.path.join(BP, "akun-tambahan-K22.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
        for k in BARU: w.writerow(AKUN[k])
    print("akun baru", len(BARU))

NONKEU69 = {
 "OP-E1.1": "komposisi jam tayang menurut rating dan pangsa adalah data perencanaan; jam siar dan detik slot diisi langsung",
 "OP-E1.2": "anggaran konten adalah anggaran; biaya masuk lewat biaya kapitalisasi per judul",
 "OP-E1.3": "persetujuan slate dan wewenang komitmen adalah kendali internal; tidak menggerakkan uang pada templat ini",
 "OP-E1.5": "target pendapatan per kanal adalah target anggaran; pendapatan model dihitung dari volume dan tarif",
 "OP-E8.1": "kalender izin penyiaran adalah data kepatuhan; biaya izin masuk lewat hak frekuensi"}
BELUM69 = {
 "OP-E1.4": "komitmen hak siar dan produksi jangka panjang untuk pengungkapan tidak dimodelkan; mesin tidak memuat jadwal komitmen",
 "F13": "memakai uang muka pemasok umum lapis umum; uang muka khusus hak siar tidak dipisah",
 "F14": "memakai utang lain-lain lapis umum; kewajiban lisensi hak siar tidak dipisah",
 "F23": "memakai utang lain-lain lapis umum; pajak tontonan dan hiburan tidak dimodelkan"}
NONKEU76 = {
 "OP-E1.1": "proyeksi trafik dan kebutuhan situs baru adalah data perencanaan; pelanggan baru dan kapasitas diisi langsung"}
BELUM76 = {
 "OP-E2.1": "kontrak kontraktor dan nilai per situs dikelola lapis umum aset tetap; engine kapasitas hanya memuat belanja properti",
 "OP-E2.2": "kemajuan pembangunan per tonggak dikelola lapis umum aset tetap; tidak ada baris lapis tiga untuk kemajuan situs",
 "OP-E4.4": "kebocoran pendapatan dari CDR tanpa rating tidak dimodelkan; pendapatan model dihitung dari pemakaian terrating",
 "OP-E8.5": "backlog kontrak korporasi tidak dimodelkan; mesin kapasitas tidak memuat sisa nilai kontrak",
 "F11": "hanya memo; mesin tidak memberi dasar piutang prabayar sehingga piutang distributor tidak dibukukan; kandidat naik lapis",
 "F14": "memakai utang lain-lain lapis umum; saldo utang interkoneksi per mitra tidak dipisah",
 "F19": "memakai provisi umum lapis umum; kapitalisasi estimasi pembongkaran ke aset menara menurut PSAK 237 belum ada"}
NONKEU78 = {
 "OP-E1.1": "izin, wilayah layanan, masa izin, dan rumus tarif adalah data regulasi; tidak menggerakkan uang pada templat ini",
 "OP-E3.3": "hasil uji mutu adalah data laboratorium; biaya pengolahan ulang sudah termasuk dalam biaya olah",
 "OP-E4.5": "rencana pencarian kebocoran dan volume diselamatkan adalah rencana operasi; dampaknya masuk lewat kehilangan jaringan"}
BELUM78 = {
 "OP-E8.7": "pembebanan selisih neraca massa di luar batas kepada pengguna atau operator tidak dimodelkan; selisih volume hanya diperiksa",
 "F3": "aset hak ambil-atau-bayar hanya memo turunan; mesin dan lapis umum belum punya aset muka jenis ini; kandidat naik lapis",
 "F4": "beban kekurangan tidak dapat ditebus hanya memo turunan; belum dibukukan; kandidat naik lapis",
 "F12": "hanya arus pendapatan kompensasi lewat tagihan; saldo piutang kompensasi pemerintah tidak dipisah dari piutang usaha",
 "F16": "hanya memo selisih biaya pasang; mesin mengkapitalisasi seluruh biaya pasang dan tidak membebankan sambung tidak tertagih"}
if __name__ == "__main__":
    pilih = sys.argv[1:] or ["78", "76", "69"]
    if "78" in pilih: bangun78()
    if "76" in pilih: bangun76()
    if "69" in pilih: bangun69()
    tulis()
    if "78" in pilih: peta("OPS-78", NONKEU78, BELUM78)
    if "76" in pilih: peta("OPS-76", NONKEU76, BELUM76)
    if "69" in pilih: peta("OPS-69", NONKEU69, BELUM69)
