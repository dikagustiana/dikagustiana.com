"""K21: lapis 3 OPS-58 (jasa pengeboran, E5), OPS-62 (limbah, E6 + E5), OPS-79 (angkutan berjadwal, E6 + E5), PRD-77 (listrik, E3 + E5),
akun tambahan K21, dan PETA keempat paket. Tanpa angka bisnis. Tidak membangun engine baru dan tidak menyentuh berkas engine.
Blok konsesi E5 (alat/tambal_e5_blok.py, K17) dan blok provisi, aset, royalti E3 dipakai lewat masuk_ke.
Urutan di bangun_semua.sh: skrip kuli ini, lalu tambal (e2e3, e5), lalu tambal_engine.py. Skrip ini tidak membaca berkas engine.
Pakai: python3 -I bangun_K21.py [folder_bp] [folder_peta]"""
import csv, os, sys

BP = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/kerja/bp"
PETA = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]

AKUN = {}
for _f in [os.path.join(BP, "akun-tb-usulan.csv")]:
    for _a in csv.DictReader(open(_f, encoding="utf-8")):
        AKUN[_a["kunci"]] = dict(kunci=_a["kunci"], nama=_a["nama"], lapis=_a["lapis"], jenis=_a["jenis"])
# akun engine lain yang dipakai sebagai cermin AKTUAL (sumber tunggal: akun-tambahan berkas kuli lain; dibaca bila ada, jika tidak ditulis ulang di sini)
AKUN_PINJAM = {
    "K5_ASET_KONTRAK": ("Aset kontrak – pendapatan belum ditagih", "2", "aset"),
    "K5_UTANG_PUNGUT": ("Utang pungutan atas nama pihak ketiga", "2", "liabilitas"),
    "K17_PROVISI_PEML": ("Provisi pemeliharaan besar konsesi", "2", "liabilitas"),
    "K17_PIUT_KONSESI": ("Aset keuangan konsesi", "2", "aset"),
    "K17_BEBAN_AMORT_HAK": ("Beban pokok pendapatan – amortisasi hak konsesi", "2", "beban"),
    "K3_PROVISI_ENGINE": ("Provisi yang dikelola engine", "2", "liabilitas"),
    "ARM_AMORT_DOCKING": ("Beban pokok – penyusutan docking dan perawatan besar", "2", "beban"),
    "ARM_DOCKING": ("Aset tetap – biaya docking dan perawatan besar", "2", "aset"),
    "ARM_PERS_OPS": ("Persediaan BBM, ban, dan pelumas armada", "2", "aset"),
    "K5_JAMINAN": ("Uang jaminan pelanggan", "2", "liabilitas"),
    "K16_LIAB_POIN": ("Liabilitas poin loyalitas", "2", "liabilitas"),
    "K17_PIUT_KOMPENSASI": ("Piutang kompensasi pemberi konsesi", "2", "aset"),
    "K17_PDPT_KOMPENSASI": ("Pendapatan usaha – kompensasi dan subsidi pemberi konsesi", "2", "pendapatan"),
}
for _g in sorted(__import__("glob").glob(os.path.join(BP, "akun-tambahan-K*.csv"))):
    if os.path.basename(_g) == "akun-tambahan-K21.csv": continue
    for _a in csv.DictReader(open(_g, encoding="utf-8")):
        AKUN.setdefault(_a["kunci"], dict(kunci=_a["kunci"], nama=_a["nama"], lapis=_a["lapis"], jenis=_a["jenis"]))
for _k, (_n, _l, _j) in AKUN_PINJAM.items():
    AKUN.setdefault(_k, dict(kunci=_k, nama=_n, lapis=_l, jenis=_j))
BARU = []          # akun K21_ baru
def akun_baru(kunci, nama, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis="3", jenis=jenis); BARU.append(kunci)

SEMUA = {}   # kode -> (ROWS, peta_param)

class Paket:
    def __init__(self, kode, P, E):
        self.kode, self.P, self.E = kode, P, E
        self.rows = []
    def _r(self, nm, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", masuk="", ue="", fref="", tie="", langkah="",
           fsli="", akun="", src="", cat=""):
        if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({nm})")
        self.rows.append(dict(id=f"{self.P}.{nm}", lapis=3, bagian=bag, label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
            rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi="", masuk_ke=masuk, ue_node=ue, fsli_ref=fref, tie_ref=tie,
            langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))
    def d(self, nm, lid, len_, dim, masuk, lk, cat):
        self._r(nm, 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)
    def a(self, nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", sifat="", cat="", bag=3):
        self._r(nm, bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=masuk, ue=ue, sifat=sifat, cat=cat)
    def f(self, nm, lid, len_, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", fsli="", cat="", bag=3):
        self._r(nm, bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, fsli=fsli, cat=cat)
    def k(self, nm, lid, len_, sat, ars, dim, lk, src, akun="", fsli="", cat=""):
        self._r(nm, 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, akun=akun, fsli=fsli, cat=cat)
    def c(self, nm, lid, len_, rumus, dim, lk, tie="", cat="", sat="Rp"):
        self._r(nm, 16, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=lk, cat=cat)

def bagi(num, den):  # pembagian dengan penjaga penyebut kosong
    return f"JIKA(SAMA({den}, L1.0.NOL), L1.0.NOL, ({num}) / {den})"

def toks(s): return [x.strip() for x in s.split(";") if x.strip()]

def selesai_peta(kode, rows, nama_bag, nonkeu, belum_man):
    idx = {}
    for r in rows:
        for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
        for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
        for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
    fp = os.path.join(PETA, f"PETA-{kode}.csv")
    rin = list(csv.DictReader(open(fp, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
    for p in rin:
        rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
        if p["langkah"] in belum_man:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = belum_man[p["langkah"]]
        elif rs:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
            bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
            p["bagian_bp"] = b; p["nama_bagian"] = nama_bag.get(b, p["nama_bagian"])
        elif p["langkah"] in nonkeu:
            p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = nonkeu[p["langkah"]]
        else:
            p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
    with open(fp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
    print("PETA", kode, len(rin), "belum:", belum)

NAMA_BAG = {"2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil, reject, dan susut",
            "8":"penjualan","9":"SDM dan upah","11":"aset tetap","12":"sewa, pinjaman, dan provisi","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}


# ===================================================================================================
# OPS-58 jasa pengeboran (E5 pemilik semua kanal)
# ===================================================================================================
def paket_58():
    X = Paket("OPS-58", "L3.OPS58", "L2.E5."); P, E = X.P, X.E
    d, a, f, k, c = X.d, X.a, X.f, X.k, X.c
    TD, TL = "t=rig darat", "t=rig lepas pantai"
    COP, CSB, CPM = "c=tarif operasi", "c=tarif siaga", "c=tarif pindah dan mobilisasi"
    QMOB = "q=mobilisasi diamortisasi"
    MSC = "m=suku cadang dan bahan perawatan"
    DAYS = f"{P}.HARI_RIG_TAGIH"

    # ---------------- dimensi
    d("UNIT_TIPE", "Kelas rig", "Rig classes", "t", E + "UNIT_TIPE", "OP-E1.1", "rig darat; rig lepas pantai")
    d("KANAL", "Kode tagih hari rig", "Rig-day billing codes", "c", E + "KANAL", "OP-E6.2",
      "tarif operasi; tarif siaga; tarif pindah dan mobilisasi")
    d("LAYANAN", "Layanan tambahan dan ditagih ulang", "Additional and re-billed services", "q", E + "LAYANAN", "OP-E4.2",
      "layanan tambahan crew dan katering; sub-kontrak dan sewa alat diteruskan; mobilisasi diamortisasi")
    d("BAHAN", "Bahan pemakaian habis dan jasa pihak ketiga", "Consumables and third-party services", "m", E + "BAHAN", "OP-E3.3",
      "BBM; lumpur dan bahan kimia pengeboran; mata bor; suku cadang dan bahan perawatan; jasa sub-kontrak dan sewa alat")

    # ---------------- kapasitas rig dan permintaan hari rig (OP-E1, OP-E2, OP-E3)
    a("RIG_DIMILIKI", "Rig dimiliki menurut kelas", "Rigs owned by class", "unit", "KUANTITAS", "t", "OP-E1.1", masuk=E + "UNIT_FISIK[t]", ue="ut",
      cat="Kapasitas yang dijual adalah hari rig; setiap rig tersedia menjual hari rig sepanjang hari kalender")
    a("RIG_PERAWATAN_BESAR", "Rig tidak dapat dijual karena perawatan besar atau sertifikasi ulang", "Rigs unavailable for major maintenance or recertification", "unit", "KUANTITAS", "t", "OP-E5.1",
      masuk=E + "UNIT_TUTUP[t]", ue="av")
    a("HARI_HENTI_INSPEKSI", "Hari henti inspeksi terencana per rig", "Planned inspection downtime days per rig", "hari", "KUANTITAS", "t", "OP-E5.5",
      masuk=E + "HARI_TUTUP[t]", ue="av", cat="Henti terencana yang tidak ditagih tarif; pengganti sementara dicatat sebagai rig lain")
    a("HARI_RIG_PER_HARI", "Hari rig dijual per rig per hari kalender", "Rig-days sold per rig per calendar day", "hari rig/hari", "TARIF", "t", "OP-E1.6", masuk=E + "PUTARAN[t]")
    a("HARI_RIG_DIMINTA", "Hari rig diminta menurut kontrak per kode tagih", "Rig-days requested per billing code", "hari rig", "KUANTITAS", "t,c", "OP-E3.2; OP-E1.6; OP-E2.2",
      masuk=E + "PERMINTAAN[t,c]", cat="Hari operasi dan siaga dari laporan harian rencana; hari pindah dari rencana pindah rig; hari tertunda karena serah terima dicatat sebagai hari tanpa tarif penuh")
    a("HARI_KONTRAK_SISA", "Hari kontrak tersisa per kelas rig", "Remaining contract days by rig class", "hari rig", "KUANTITAS", "t", "OP-E1.5",
      ue="bk", cat="Dasar backlog; dijaga cek terhadap hari rig diminta")
    a("UTIL_NORMAL", "Utilisasi normal rig", "Normal rig utilisation", "%", "TARIF", "-", "OP-E1.6", masuk=E + "OKUPANSI_NORMAL")

    # ---------------- tarif, potongan henti, pembatas sengketa (OP-E1.2, OP-E3.5, OP-E6.4)
    a("TARIF_HARIAN", "Tarif harian per kode tagih", "Daily rate per billing code", "Rp/hari rig", "TARIF", "t,c", "OP-E1.2; OP-E6.2", masuk=E + "TARIF[t,c]",
      cat="Tarif operasi, tarif siaga, dan tarif pindah menurut kontrak; mata uang fungsional USD adalah batas templat Rupiah: tarif kontrak dalam USD diisi setelah dikonversi")
    a("NPT_KONTRAKTOR", "Porsi jam henti karena kontraktor terhadap jam total", "Contractor non-productive time share", "%", "TARIF", "t", "OP-E3.5; OP-E3.2", ue="npt",
      cat="Jam henti kontraktor dibagi jam total; dasar potongan tarif sesuai klausul")
    f("POTONGAN_HENTI_PCT", "Potongan tarif karena henti kontraktor", "Rate deduction for contractor downtime", "%", "TARIF", f"{P}.NPT_KONTRAKTOR[t]", "t,c", "OP-E3.5; OP-E2.5",
      masuk=E + f"DISKON_PCT[t,{COP}]", cat="Hanya tarif operasi; potongan = jam henti dibagi jam total kali tarif")
    a("SENGKETA_PCT", "Porsi tagihan disengketakan yang tidak diakui", "Disputed billing share not recognised", "%", "TARIF", "t,c", "OP-E6.4", masuk=E + "KLAIM_PCT[t,c]",
      cat="Pembatas pendapatan: bagian tagihan yang belum sangat mungkin tidak berbalik tidak diakui; liabilitas kontrak timbul hanya bila kas sudah diterima")

    # ---------------- layanan tambahan, ditagih ulang, mobilisasi ditangguhkan (OP-E4, OP-E2.6)
    a("LAYANAN_PER_HARI_RIG", "Satuan layanan per hari rig terjual", "Service units per rig-day sold", "satuan layanan/hari rig", "TARIF", "q,t", "OP-E4.1; OP-E4.2", masuk=E + "INTENSITAS[q,t]",
      cat="Layanan atas perintah kerja tertulis; mobilisasi diamortisasi memakai satuan hari kontrak")
    a("TARIF_LAYANAN_KONTRAK", "Tarif layanan menurut kontrak dan mark-up teruskan", "Contract service rate incl. pass-through mark-up", "Rp/satuan layanan", "TARIF", "q,c", "OP-E4.2; OP-E4.3")
    a("LAYANAN_DITOLAK_PCT", "Porsi layanan ditolak operator", "Service share rejected by operator", "%", "TARIF", "q", "OP-E4.5",
      cat="Pengurang pendapatan, bukan beban; layanan tanpa perintah kerja tertulis")
    f("TARIF_LAYANAN_NETO", "Tarif layanan setelah klaim ditolak", "Service rate after rejected claims", "Rp/satuan layanan", "TARIF",
      f"{P}.TARIF_LAYANAN_KONTRAK[q,c] * (L1.0.SATU - {P}.LAYANAN_DITOLAK_PCT[q])", "q,c", "OP-E4.5; OP-E4.2", masuk=E + "TARIF_LAYANAN[q,c]")
    a("PORSI_MOBILISASI_MUKA", "Porsi tagihan pindah dan mobilisasi yang diterima sekaligus di muka", "Share of move and mobilisation billing received upfront", "%", "TARIF", "c", "OP-E2.6", ue="mb",
      cat="Penerimaan mobilisasi dicatat sebagai liabilitas kontrak lalu diakui sepanjang masa kontrak; biaya mobilisasi tidak ditangguhkan")
    f("MOBILISASI_DITERIMA", "Pendapatan mobilisasi diterima di muka", "Mobilisation fee received in advance", "Rp", "SUBTOTAL",
      f"{P}.PORSI_MOBILISASI_MUKA[c] * JUMLAH_t({E}PDPT_KOTOR[t,c])", "c", "OP-E2.6", masuk=E + "TERIMA_MUKA[c]", fsli="Antarmuka")
    a("MASA_MOBILISASI", "Masa pengakuan pendapatan mobilisasi", "Mobilisation revenue recognition period", "bulan", "KUANTITAS", "c", "OP-E2.6", masuk=E + "MASA_MUKA[c]")
    a("HARI_BELUM_BERNOTA", "Hari rig selesai yang belum bernota", "Rig-days completed but not yet invoiced", "hari", "KUANTITAS", "c", "OP-E6.5", masuk=E + "HARI_BELUM_TAGIH[c]",
      cat="Dasar pendapatan masih harus ditagih")

    # ---------------- biaya langsung, crew, bahan, pool (OP-E3.3, OP-E5)
    a("PORSI_BERSAMA_RIG", "Porsi biaya bersama yang dipikul operasi rig", "Shared cost share borne by rig operations", "%", "TARIF", "-", "OP-E5.3", masuk=E + "PORSI_BERSAMA",
      cat="Paket hanya berisi engine ini sehingga diisi penuh; SDM crew dan penyusutan rig di lapis umum mengalir lewat porsi ini")
    a("JAM_ORANG_RIG", "Jam kerja crew per hari rig terjual", "Crew hours per rig-day sold", "jam/hari rig", "TARIF", "t", "OP-E5.3", masuk=E + "JAM_ORANG_UNIT[t]", sifat="VAR")
    a("BASIS_UPAH_CREW", "Basis upah crew", "Crew wage basis", "teks", "TEKS", "t", "OP-E5.3", masuk=E + "BASIS_UPAH[t]", cat="JAM, BORONG, atau BULANAN; crew lapangan umumnya bulanan dengan lembur di lapis umum")
    a("JAM_ALAT_RIG", "Jam operasi rig per hari rig terjual", "Rig operating hours per rig-day sold", "jam/hari rig", "TARIF", "t", "OP-E5.1", masuk=E + "JAM_ALAT_UNIT[t]", sifat="SEMI")
    a("PAKAI_BAHAN_HARI_RIG", "Pemakaian bahan per hari rig terjual", "Material use per rig-day sold", "satuan/hari rig", "TARIF", "t,m", "OP-E3.3; OP-E5.2", masuk=E + "RESEP_UNIT[t,m]", sifat="VAR",
      cat="BBM, lumpur, mata bor, dan suku cadang dari bon bahan harian; yang ditagih ulang dipisahkan lewat layanan")
    a("HARGA_BAHAN_RP", "Harga bahan rupiah", "Material price in rupiah", "Rp/satuan", "TARIF", "m", "OP-E3.3", masuk=E + "HARGA_LOKAL[m]")
    a("HARGA_BAHAN_USD", "Harga bahan dolar", "Material price in USD", "Rp/satuan", "TARIF", "m", "OP-E3.3", masuk=E + "HARGA_USD[m]",
      cat="Isi harga rupiah atau harga dolar, bukan keduanya; dikali kurs lapis umum")
    a("HARI_STOK_BAHAN", "Hari stok bahan di lokasi", "Material stock days on site", "hari", "KUANTITAS", "m", "OP-E3.3", masuk=E + "DIO_BAHAN[m]")
    a("PAKAI_BAHAN_LAYANAN", "Pemakaian bahan atau jasa pihak ketiga per satuan layanan", "Third-party input per service unit", "satuan/satuan layanan", "TARIF", "q,m", "OP-E4.3",
      masuk=E + "RESEP_LAYANAN[q,m]", sifat="VAR", cat="Biaya vendor yang diteruskan ke operator; dasar mark-up dan porsi pendapatan ditagih ulang")
    a("PEML_RIG_RUTIN", "Perawatan rutin rig dan komponen", "Routine rig and component maintenance", "Rp", "MEMO", "-", "OP-E5.2", masuk=E + "POOL_PEML_ALAT_DASAR", sifat="SEMI",
      cat="Perawatan rutin dibebankan; perawatan besar dan sertifikasi ulang yang menambah umur rig dikapitalisasi lewat capex aset tetap lapis umum")
    a("BIAYA_MOBILISASI", "Biaya mobilisasi dan penyiapan lokasi yang terjadi", "Mobilisation and site preparation cost incurred", "Rp", "MEMO", "-", "OP-E2.1; OP-E2.6",
      masuk=E + "POOL_PEML_BANG_DASAR", sifat="TETAP",
      cat="Biaya memperoleh atau memenuhi kontrak belum didukung blok kapitalisasi; dibebankan saat terjadi di pool area lokasi, hanya pendapatan mobilisasi yang ditangguhkan")
    a("CAMP_KEAMANAN", "Akomodasi crew, keamanan, dan kebersihan lokasi", "Crew accommodation, security and site cleaning", "Rp", "MEMO", "-", "OP-E5.3", masuk=E + "POOL_KEBERSIHAN_DASAR", sifat="TETAP")
    a("INSPEKSI_SERTIFIKASI", "Inspeksi keselamatan dan sertifikasi peralatan", "Safety inspection and equipment certification", "Rp", "MEMO", "-", "OP-E2.3; OP-E5.4", masuk=E + "POOL_MUTU_DASAR", sifat="TETAP")
    a("ASURANSI_RIG", "Premi asuransi rig diamortisasi", "Rig insurance premium amortised", "Rp", "MEMO", "-", "OP-E5.7", masuk=E + "POOL_ASURANSI_DASAR", sifat="TETAP",
      cat="Semua risiko dan tanggung gugat pihak ketiga; premi dibayar di muka diamortisasi di lapis umum, nilai bulanan di sini")

    # ---------------- simpul pohon UE
    f("HARI_RIG_TAGIH", "Hari rig tertagih: operasi, siaga, dan pindah", "Billable rig-days", "hari rig", "KUANTITAS", f"JUMLAH_t(JUMLAH_c({E}TAGIH[t,c]))", "-", "OP-E3.2; OP-E6.1", ue="dy")
    f("UTILISASI_RIG", "Utilisasi rig: hari rig berkontrak terhadap hari rig tersedia", "Rig utilisation", "%", "TARIF", f"{E}OKUPANSI_TOTAL", "-", "OP-E1.6; OP-E1.1", ue="ut")
    f("KETERSEDIAAN_TEKNIS", "Ketersediaan teknis rig", "Rig technical availability", "%", "TARIF", f"L1.0.SATU - {E}HARI_TUTUP[t] / L1.1.HARI_KAL", "t", "OP-E5.1; OP-E5.6", ue="av")
    f("PDPT_PER_HARI_RIG", "Pendapatan per hari rig", "Revenue per rig-day", "Rp/hari", "TARIF", bagi(f"JUMLAH_c({E}PDPT_NETO_KANAL[c])", DAYS), "-", "OP-E6.2", ue="tf")
    f("TARIF_OPERASI", "Tarif operasi per hari", "Operating day rate", "Rp/hari", "TARIF", f"{E}TARIF_BP[t,{COP}]", "t", "OP-E1.2", ue="rt")
    f("RASIO_SIAGA_PINDAH", "Tarif siaga dan pindah terhadap tarif operasi", "Standby and move rate to operating rate", "%", "TARIF",
      bagi(f"{E}TARIF_BP[t,{CSB}] + {E}TARIF_BP[t,{CPM}]", f"{E}TARIF_BP[t,{COP}]"), "t", "OP-E2.2; OP-E3.2", ue="sb")
    f("LAYANAN_PER_HARI_PDPT", "Pendapatan layanan tambahan per hari rig", "Additional service revenue per rig-day", "Rp/hari", "TARIF",
      bagi(f"JUMLAH_q(JUMLAH_c({E}PDPT_LAYANAN[q,c]))", DAYS), "-", "OP-E4.2; OP-E4.6", ue="ad")
    f("POTONGAN_PCT_PDPT", "Potongan henti dan sengketa terhadap pendapatan kotor", "Downtime and dispute deductions to gross revenue", "%", "TARIF",
      bagi(f"JUMLAH_t(JUMLAH_c({E}DISKON[t,c] + {E}KLAIM[t,c]))", f"JUMLAH_t(JUMLAH_c({E}PDPT_KOTOR[t,c]))"), "-", "OP-E3.5; OP-E6.4", ue="pt")
    f("BACKLOG", "Backlog: hari kontrak tersisa dikali tarif operasi", "Backlog: remaining days times operating rate", "Rp", "MEMO",
      f"JUMLAH_t({P}.HARI_KONTRAK_SISA[t] * {E}TARIF_BP[t,{COP}])", "-", "OP-E1.5", ue="bk", fsli="Analisis")
    f("BIAYA_PER_HARI_RIG", "Biaya langsung per hari rig dalam batas beban pokok", "Direct cost per rig-day within cost of revenue", "Rp/hari", "TARIF",
      bagi(f"{E}IF_HPP", DAYS), "-", "OP-E5.3; OP-E5.7", ue="c")
    f("LABA_KOTOR_PER_HARI", "Laba kotor per hari rig", "Gross profit per rig-day", "Rp/hari", "TARIF",
      bagi(f"JUMLAH_c({E}PDPT_NETO_KANAL[c]) - {E}IF_HPP", DAYS), "-", "OP-E6.2", ue="m")
    f("CREW_PER_HARI_RIG", "Biaya crew per hari rig", "Crew cost per rig-day", "Rp/hari", "TARIF",
      bagi(f"JUMLAH_t({E}UPAH_T[t]) + {E}UPAH_VARIABEL", DAYS), "-", "OP-E5.3", ue="cw")
    f("PERAWATAN_PER_HARI_RIG", "Biaya perawatan per hari rig", "Maintenance cost per rig-day", "Rp/hari", "TARIF",
      bagi(f"{E}POOL_PEML_ALAT + JUMLAH_t({E}BIAYA_BAHAN_T[t,{MSC}])", DAYS), "-", "OP-E5.2", ue="mt")
    f("BAHAN_PER_HARI_RIG", "Biaya BBM dan bahan per hari rig", "Fuel and consumables cost per rig-day", "Rp/hari", "TARIF",
      bagi(f"JUMLAH_t({E}BIAYA_BAHAN_T[t,m=BBM] + {E}BIAYA_BAHAN_T[t,m=lumpur dan bahan kimia pengeboran] + {E}BIAYA_BAHAN_T[t,m=mata bor])", DAYS), "-", "OP-E3.3", ue="fu")
    f("SUBKON_PER_HARI_RIG", "Biaya sub-kontrak dan sewa alat per hari rig", "Subcontract and equipment hire per rig-day", "Rp/hari", "TARIF",
      bagi(f"JUMLAH_q({E}BIAYA_BAHAN_Q[q,m=jasa sub-kontrak dan sewa alat])", DAYS), "-", "OP-E4.3", ue="sub")
    f("MOBILISASI_PER_HARI", "Biaya mobilisasi dibebankan per hari rig", "Mobilisation cost expensed per rig-day", "Rp/hari", "TARIF",
      bagi(f"{E}POOL_PEML_BANG", DAYS), "-", "OP-E2.6", ue="mb")
    f("PENYUSUTAN_PER_HARI_RIG", "Penyusutan rig dan perawatan besar per hari rig", "Rig depreciation per rig-day", "Rp/hari", "TARIF",
      bagi(f"{E}POOL_PENY", DAYS), "-", "OP-E5.7", ue="dep")
    f("ASURANSI_PER_HARI_RIG", "Asuransi rig per hari rig", "Rig insurance per rig-day", "Rp/hari", "TARIF",
      bagi(f"{E}POOL_ASURANSI", DAYS), "-", "OP-E5.7", ue="ins")

    # ---------------- peta FSLI F1..F17
    f("F_PDPT_TARIF", "Pendapatan jasa pengeboran tarif harian", "Drilling service revenue at daily rates", "Rp", "SUBTOTAL", f"JUMLAH_t(JUMLAH_c({E}PDPT_KOTOR[t,c]))", "-", "OP-E6.2",
      fr="F1", fsli="Pendapatan usaha – jasa pengeboran (tarif harian)")
    f("F_LAYANAN", "Pendapatan layanan tambahan", "Additional service revenue", "Rp", "SUBTOTAL", f"JUMLAH_q(JUMLAH_c({E}PDPT_LAYANAN[q,c]))", "-", "OP-E4.2",
      fr="F2", fsli="Pendapatan usaha – layanan tambahan")
    f("F_POTONGAN_HENTI", "Potongan karena henti kontraktor", "Deduction for contractor downtime", "Rp", "SUBTOTAL", f"JUMLAH_t(JUMLAH_c({E}DISKON[t,c]))", "-", "OP-E3.5",
      fr="F3", fsli="Pendapatan usaha – potongan karena henti")
    f("F_KLAIM_DITOLAK", "Klaim layanan ditolak operator", "Service claims rejected by operator", "Rp", "SUBTOTAL",
      f"JUMLAH_q(JUMLAH_c({E}VOL_LAYANAN[q,c] * {P}.TARIF_LAYANAN_KONTRAK[q,c] * {P}.LAYANAN_DITOLAK_PCT[q]))", "-", "OP-E4.5",
      fr="F4", fsli="Pengurang pendapatan – klaim ditolak", cat="Sudah tercermin dalam tarif layanan neto; ditampilkan sebagai memo pengurang")
    f("F_TAGIHAN_BELUM", "Pendapatan masih harus ditagih", "Accrued revenue not yet billed", "Rp", "SUBTOTAL", f"JUMLAH_c({E}ASET_KONTRAK[c])", "-", "OP-E6.5",
      fr="F5", fsli="Pendapatan masih harus ditagih")
    f("F_PEMBATAS", "Pembatas pendapatan atas tagihan disengketakan", "Revenue constraint on disputed billing", "Rp", "SUBTOTAL", f"JUMLAH_t(JUMLAH_c({E}KLAIM[t,c]))", "-", "OP-E6.4",
      fr="F6", fsli="Pendapatan usaha – pembatas atas tagihan disengketakan")
    f("F_LIAB_MOBILISASI", "Liabilitas kontrak pendapatan mobilisasi ditangguhkan", "Contract liability deferred mobilisation revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}SALDO_MUKA[c])", "-", "OP-E2.6",
      fr="F7", fsli="Liabilitas kontrak – pendapatan mobilisasi ditangguhkan")
    f("F_BEBAN_MOBILISASI", "Beban pokok mobilisasi", "Mobilisation cost of revenue", "Rp", "SUBTOTAL", f"{E}POOL_PEML_BANG", "-", "OP-E2.6",
      fr="F8", fsli="Beban pokok pendapatan – mobilisasi")
    f("F_BAHAN", "Beban pokok bahan, BBM, dan bahan pemakaian habis", "Cost of fuel and consumables", "Rp", "SUBTOTAL",
      f"JUMLAH_t({E}BIAYA_BAHAN_T[t,m=BBM] + {E}BIAYA_BAHAN_T[t,m=lumpur dan bahan kimia pengeboran] + {E}BIAYA_BAHAN_T[t,m=mata bor])", "-", "OP-E3.3",
      fr="F9", fsli="Beban pokok pendapatan – bahan, BBM, dan bahan pemakaian habis")
    f("F_PERSEDIAAN", "Persediaan suku cadang dan bahan", "Spare parts and materials inventory", "Rp", "SUBTOTAL", f"JUMLAH_m({E}SALDO_BAHAN[m])", "-", "OP-E3.3; OP-E5.2",
      fr="F10", fsli="Persediaan suku cadang dan bahan")
    f("F_SUBKON", "Beban pokok sub-kontrak dan sewa alat", "Subcontract and equipment hire cost", "Rp", "SUBTOTAL", f"JUMLAH_q(JUMLAH_m({E}BIAYA_BAHAN_Q[q,m]))", "-", "OP-E4.3",
      fr="F11", fsli="Beban pokok pendapatan – sub-kontrak dan sewa alat")
    f("F_CREW", "Beban pokok upah crew", "Crew wage cost", "Rp", "SUBTOTAL", f"JUMLAH_t({E}UPAH_T[t]) + {E}UPAH_VARIABEL", "-", "OP-E5.3",
      fr="F12", fsli="Beban pokok pendapatan – upah crew")
    f("F_PERAWATAN", "Beban pokok perawatan rig", "Rig maintenance cost", "Rp", "SUBTOTAL", f"{E}POOL_PEML_ALAT + JUMLAH_t({E}BIAYA_BAHAN_T[t,{MSC}])", "-", "OP-E5.2",
      fr="F13", fsli="Beban pokok pendapatan – perawatan rig")
    f("F_PIUTANG", "Piutang usaha operator", "Operator trade receivables", "Rp", "SUBTOTAL", "JUMLAH_c(L1.14.PIUTANG[c])", "-", "OP-E6.6",
      fr="F14", fsli="Piutang usaha")
    f("F_ASET_RIG", "Aset tetap rig dan peralatan pengeboran", "Rigs and drilling equipment", "Rp", "SUBTOTAL", "JUMLAH_a(L1.11.NILAI_BUKU[a]) + JUMLAH_a(L1.11.ADP[a])", "-", "OP-E5.2; OP-E5.7",
      fr="F15", fsli="Aset tetap – rig dan peralatan pengeboran", cat="Perawatan besar yang dikapitalisasi masuk lewat capex aset tetap lapis umum dan disusutkan per komponen")
    f("F_PENY_RIG", "Beban pokok penyusutan rig", "Rig depreciation cost", "Rp", "SUBTOTAL", f"{E}POOL_PENY", "-", "OP-E5.7",
      fr="F16", fsli="Beban pokok pendapatan – penyusutan rig")
    f("F_ASURANSI", "Beban pokok asuransi rig", "Rig insurance cost", "Rp", "SUBTOTAL", f"{E}POOL_ASURANSI", "-", "OP-E5.7",
      fr="F17", fsli="Beban pokok pendapatan – asuransi rig")

    # ---------------- aktual dan cek tie T1..T6
    k("HARI_RIG_LAPORAN", "Hari rig menurut laporan harian operator dan faktur", "Rig-days per operator daily reports and invoices", "hari rig", "KUANTITAS", "t", "OP-E3.6; OP-E6.1",
      "Laporan harian pengeboran yang ditandatangani operator dan hari pada faktur penagihan")
    c("CEK_HARI_RIG", "Cek hari rig tertagih model sama dengan laporan harian dan faktur", "Billable rig-days vs daily reports and invoices",
      f"{DAYS} - JUMLAH_t({P}.HARI_RIG_LAPORAN[t])", "-", "OP-E3.6; OP-E6.1", tie="T1", sat="hari rig",
      cat="Selisih dijelaskan oleh hari disengketakan dan potongan henti")
    k("PDPT_JASA_GL", "Pendapatan jasa pengeboran menurut buku besar", "Drilling revenue per general ledger", "Rp", "ARUS", "-", "OP-E6.2",
      "Saldo akun pendapatan jasa pengeboran di buku besar", akun="PENJUALAN", fsli="Pendapatan usaha")
    c("CEK_PDPT_GL_TARIF", "Cek pendapatan tarif harian model sama dengan buku besar", "Day-rate revenue vs general ledger",
      f"{P}.F_PDPT_TARIF - {P}.PDPT_JASA_GL", "-", "OP-E6.2", tie="T2", cat="Selisih dijelaskan oleh pendapatan masih harus ditagih dan pembatas sengketa")
    k("BBM_PEMASOK", "Pembelian BBM menurut faktur dan surat jalan pemasok", "Fuel purchases per supplier invoices and delivery notes", "satuan", "KUANTITAS", "-", "OP-E3.3",
      "Faktur dan surat jalan pemasok BBM serta mutasi persediaan tangki")
    c("CEK_BBM_PEMASOK", "Cek pembelian BBM model sama dengan tagihan pemasok", "Fuel purchases vs supplier invoices",
      f"{E}BELI_UNIT[m=BBM] - {P}.BBM_PEMASOK", "-", "OP-E3.3", tie="T3", sat="satuan",
      cat="Selisih dijelaskan oleh selisih opname tangki dan stok di lokasi")
    k("JAM_ORANG_DAFTAR_HADIR", "Jam kerja crew menurut daftar hadir dan rekap penggajian", "Crew hours per attendance and payroll", "jam", "KUANTITAS", "-", "OP-E5.3",
      "Daftar hadir crew lapangan dan rekap penggajian")
    c("CEK_CREW_HADIR", "Cek jam crew model sama dengan daftar hadir", "Crew hours vs attendance",
      f"JUMLAH_t({E}JAM_ORANG_T[t]) - {P}.JAM_ORANG_DAFTAR_HADIR", "-", "OP-E5.3", tie="T4", sat="jam",
      cat="Selisih dijelaskan oleh lembur dan tunjangan yang tercatat; nilai upah dibandingkan lewat cek penggajian lapis umum")
    k("PENY_REGISTER", "Penyusutan rig menurut register aset tetap", "Rig depreciation per fixed asset register", "Rp", "ARUS", "-", "OP-E5.7",
      "Register aset tetap per rig dan beban penyusutan di buku besar", akun="PENY", fsli="Beban penyusutan")
    c("CEK_PENY_REGISTER", "Cek penyusutan rig model sama dengan register aset", "Rig depreciation vs asset register",
      f"{P}.F_PENY_RIG - {P}.PENY_REGISTER", "-", "OP-E5.7", tie="T5", cat="Selisih dijelaskan oleh tambahan perawatan besar yang dikapitalisasi")
    k("TAGIHAN_BELUM_PERIODE_BERIKUT", "Pendapatan masih harus ditagih menurut faktur periode berikut", "Unbilled revenue per next-period invoices", "Rp", "SALDO", "-", "OP-E6.5",
      "Faktur yang terbit periode berikut dan persetujuan hari oleh operator", akun="K5_ASET_KONTRAK", fsli="Pendapatan masih harus ditagih")
    c("CEK_TAGIHAN_BELUM", "Cek pendapatan masih harus ditagih model sama dengan penagihan periode berikut", "Unbilled revenue vs next-period billing",
      f"{P}.F_TAGIHAN_BELUM - {P}.TAGIHAN_BELUM_PERIODE_BERIKUT", "-", "OP-E6.5", tie="T6", cat="Selisih dijelaskan oleh hari yang belum diakui operator")
    c("CEK_KONTRAK_CUKUP", "Cek hari kontrak tersisa mencukupi hari rig diminta", "Remaining contract days cover requested rig-days",
      f"MIN(L1.0.NOL, JUMLAH_t({P}.HARI_KONTRAK_SISA[t]) - JUMLAH_t(JUMLAH_c({E}PERMINTAAN[t,c])))", "-", "OP-E1.5; OP-E1.6", sat="hari rig",
      cat="Negatif berarti permintaan melebihi hari kontrak tersisa dan perlu kontrak baru")

    NONKEU = {
        "OP-E1.3": "keputusan batas margin tender; hasilnya adalah tarif yang masuk lewat tarif harian",
        "OP-E1.4": "keputusan penyesuaian tarif atau mundur dari tender; sebab dicatat tetapi tidak menggerakkan jurnal",
        "OP-E2.3": "pemeriksaan keselamatan sebelum serah terima; biaya sertifikasi masuk lewat pool inspeksi",
        "OP-E2.4": "keputusan penerimaan rig oleh operator; dampak hari tertunda masuk lewat potongan henti",
        "OP-E3.1": "perintah operasi harian; belum jurnal",
        "OP-E3.4": "keputusan batas henti kontraktor; dampak tarif masuk lewat potongan henti",
        "OP-E4.1": "perintah kerja layanan tambahan; belum jurnal, nilainya masuk saat layanan dicatat",
        "OP-E4.4": "keputusan klaim atas layanan tanpa perintah kerja; dampaknya tertulis di porsi layanan ditolak",
        "OP-E5.4": "keputusan jadwal henti inspeksi; dampak kapasitas masuk lewat hari henti inspeksi",
        "OP-E6.3": "keputusan sengketa tagihan; dampak masuk lewat porsi tagihan disengketakan",
    }
    BELUM = {}
    return X, NONKEU, BELUM


# ===================================================================================================
# OPS-62 limbah dan jasa lingkungan (E5 pemilik pendapatan; E6 hanya biaya armada)
# ===================================================================================================
def paket_62():
    X = Paket("OPS-62", "L3.OPS62", "L2.E5."); P, E, F = X.P, X.E, "L2.E6."
    d, a, f, k, c = X.d, X.a, X.f, X.k, X.c
    CU, CB, CM = "c=jasa limbah umum", "c=jasa limbah industri berbahaya", "c=material pulihan dan energi"
    TT, TS = "t=jalur penimbunan dan insinerasi", "t=jalur sortir dan daur ulang"
    OP = "o=penutupan lahan urug"; OS = "o=sanksi lingkungan"
    TON_JASA = f"{P}.TON_JASA"

    # ---------------- dimensi (kanal dan sama di kedua engine)
    d("UNIT_TIPE", "Jalur olah fasilitas", "Facility processing lines", "t", E + "UNIT_TIPE", "OP-E4.1", "jalur penimbunan dan insinerasi; jalur sortir dan daur ulang")
    d("KANAL_E5", "Jenis penerimaan pendapatan", "Revenue types", "c", E + "KANAL", "OP-E6.2",
      "jasa limbah umum; jasa limbah industri berbahaya; material pulihan dan energi")
    d("KANAL_E6", "Jenis penerimaan pendapatan di engine armada", "Revenue types in fleet engine", "c", F + "KANAL", "OP-E2.1",
      "jasa limbah umum; jasa limbah industri berbahaya; material pulihan dan energi")
    d("LAYANAN", "Komponen tagihan tambahan", "Additional billing components", "q", E + "LAYANAN", "OP-E3.4",
      "retainer bulanan pelanggan; surcharge limbah khusus")
    d("BAHAN_E5", "Bahan olah fasilitas", "Facility processing materials", "m", E + "BAHAN", "OP-E4.2", "bahan kimia pengolahan; solar alat berat")
    d("ARMADA", "Kelas armada angkut", "Haul fleet classes", "v", F + "ARMADA", "OP-E2.1", "truk angkut limbah umum; truk khusus limbah berbahaya")
    d("BAHAN_E6", "Input operasi armada", "Fleet operating inputs", "m", F + "BAHAN_OPS", "OP-E2.2", "BBM; ban dan pelumas")
    d("KONSESI", "Kewajiban lingkungan berbasis kapasitas lahan urug", "Landfill capacity environmental obligations", "o", E + "KONSESI", "OP-E5.4",
      "penutupan lahan urug; sanksi lingkungan")

    # ---------------- E1 permintaan, tarif, uang muka
    a("TON_DITERIMA", "Ton limbah diterima dari penghasil menurut kontrak dan permintaan", "Waste tons received per contracts", "ton", "KUANTITAS", "t,c", "OP-E1.1; OP-E3.5",
      cat="Dasar tonase setelah penimbangan; ton yang ditolak diuji tidak ikut ditagih")
    a("TOLAK_PCT", "Porsi ton ditolak karena di luar spesifikasi atau izin", "Share of tons rejected as out of specification", "%", "TARIF", "t,c", "OP-E3.2; OP-E3.4", ue="rej",
      cat="Limbah tidak sesuai karakter atau izin ditolak dan tidak menjadi dasar tagihan")
    f("PERMINTAAN_NETO", "Ton ditagihkan setelah penolakan", "Billable tons after rejection", "ton", "KUANTITAS", f"{P}.TON_DITERIMA[t,c] * (L1.0.SATU - {P}.TOLAK_PCT[t,c])", "t,c", "OP-E3.4; OP-E1.1",
      masuk=E + "PERMINTAAN[t,c]")
    a("TARIF_TON", "Tarif per ton menurut jenis limbah dan penghasil", "Tariff per ton", "Rp/ton", "TARIF", "t,c", "OP-E1.3; OP-E6.2", masuk=E + "TARIF[t,c]",
      cat="Tarif tonase, jarak, dan harga jual material pulihan; mata uang rupiah")
    a("POTONGAN_KHUSUS_PCT", "Pengurangan tarif untuk limbah khusus", "Tariff reduction for special waste", "%", "TARIF", "t,c", "OP-E3.4", masuk=E + "DISKON_PCT[t,c]")
    a("SENGKETA_PCT", "Porsi tagihan disengketakan penghasil", "Share of billing disputed by generators", "%", "TARIF", "t,c", "OP-E6.2", masuk=E + "KLAIM_PCT[t,c]")
    a("UNIT_JALUR", "Jumlah jalur olah tersedia", "Processing lines available", "unit", "KUANTITAS", "t", "OP-E4.1; OP-E1.4", masuk=E + "UNIT_FISIK[t]", ue="eff",
      cat="Kapasitas diukur dalam ton per hari sebagai jumlah jalur dikali ton olah per jalur")
    a("TON_PER_JALUR_HARI", "Ton olah per jalur per hari", "Tons processed per line per day", "ton/hari", "TARIF", "t", "OP-E4.5; OP-E1.4", masuk=E + "PUTARAN[t]")
    a("HARI_JALUR_HENTI", "Hari jalur berhenti perawatan atau gangguan", "Line downtime days", "hari", "KUANTITAS", "t", "OP-E4.5", masuk=E + "HARI_TUTUP[t]")
    a("UTIL_NORMAL", "Utilisasi normal fasilitas", "Normal facility utilisation", "%", "TARIF", "-", "OP-E4.5", masuk=E + "OKUPANSI_NORMAL")
    a("INTENSITAS_TAGIHAN", "Komponen tagihan per ton olah", "Billing components per ton", "satuan/ton", "TARIF", "q,t", "OP-E1.3; OP-E3.4", masuk=E + "INTENSITAS[q,t]",
      cat="Retainer dinyatakan sebagai kontrak-bulan per ton; surcharge sebagai satuan khusus per ton")
    a("TARIF_KOMPONEN", "Tarif retainer dan surcharge", "Retainer and surcharge rates", "Rp/satuan", "TARIF", "q,c", "OP-E1.3; OP-E3.4", masuk=E + "TARIF_LAYANAN[q,c]",
      cat="Retainer dan surcharge adalah dasar tagihan atas jasa yang sama; pendapatan baru diakui saat tagihan disusun, bukan di timbangan")
    a("PORSI_UANG_MUKA", "Porsi tagihan yang dibayar di muka", "Share of billing paid in advance", "%", "TARIF", "c", "OP-E1.5; OP-E6.4")
    f("UANG_MUKA_TERIMA", "Uang muka pelanggan diterima", "Customer advances received", "Rp", "SUBTOTAL",
      f"{P}.PORSI_UANG_MUKA[c] * JUMLAH_t({E}PDPT_KOTOR[t,c])", "c", "OP-E1.5; OP-E6.4", masuk=E + "TERIMA_MUKA[c]", fsli="Antarmuka",
      cat="Kontrak dengan pembayaran di muka dicatat sebagai uang muka pelanggan dan dikurangi sesuai layanan")
    a("MASA_UANG_MUKA", "Masa pengurangan uang muka", "Advance drawdown period", "bulan", "KUANTITAS", "c", "OP-E6.4", masuk=E + "MASA_MUKA[c]")
    a("HARI_BELUM_BERNOTA", "Hari layanan selesai belum bernota", "Days of service not yet invoiced", "hari", "KUANTITAS", "c", "OP-E6.2", masuk=E + "HARI_BELUM_TAGIH[c]")
    a("PUNGUT_TITIPAN", "Porsi tagihan berupa retribusi titipan pihak ketiga", "Pass-through levy share", "%", "TARIF", "c", "OP-E6.2", masuk=E + "PUNGUT_PCT[c]")

    # ---------------- E5 biaya fasilitas
    a("PORSI_BERSAMA_E5", "Porsi biaya bersama dipikul fasilitas", "Shared cost share borne by facility", "%", "TARIF", "-", "OP-E4.5", masuk=E + "PORSI_BERSAMA",
      cat="Basis jam orang dan luas fasilitas; jumlah porsi fasilitas dan armada harus utuh (L1.9.CEK_SDM_BERSAMA)")
    a("JAM_ORANG_JALUR", "Jam kerja operator per ton olah", "Operator hours per ton processed", "jam/ton", "TARIF", "t", "OP-E4.5", masuk=E + "JAM_ORANG_UNIT[t]", sifat="VAR")
    a("BASIS_UPAH_FASILITAS", "Basis upah operator fasilitas", "Facility operator wage basis", "teks", "TEKS", "t", "OP-E4.5", masuk=E + "BASIS_UPAH[t]")
    a("JAM_ALAT_JALUR", "Jam alat operasi per jalur per hari", "Equipment hours per line per day", "jam/hari", "TARIF", "t", "OP-E4.5", masuk=E + "JAM_ALAT_UNIT[t]", sifat="SEMI")
    a("PAKAI_BAHAN_TON", "Pemakaian bahan kimia dan solar alat berat per ton", "Chemicals and heavy equipment fuel per ton", "satuan/ton", "TARIF", "t,m", "OP-E4.2", masuk=E + "RESEP_UNIT[t,m]", sifat="VAR", ue="proc")
    a("HARGA_BAHAN_OLAH", "Harga bahan olah", "Processing material price", "Rp/satuan", "TARIF", "m", "OP-E4.2", masuk=E + "HARGA_LOKAL[m]")
    a("STOK_BAHAN_OLAH", "Hari stok bahan olah", "Processing material stock days", "hari", "KUANTITAS", "m", "OP-E4.2", masuk=E + "DIO_BAHAN[m]")
    a("LISTRIK_FASILITAS", "Listrik dan energi fasilitas olah", "Facility electricity and energy", "Rp", "MEMO", "-", "OP-E4.2", masuk=E + "POOL_LISTRIK_DASAR", sifat="SEMI")
    a("PEML_ALAT_FASILITAS", "Perawatan alat berat dan peralatan fasilitas", "Facility equipment maintenance", "Rp", "MEMO", "-", "OP-E7.2", masuk=E + "POOL_PEML_ALAT_DASAR", sifat="SEMI")
    a("PEML_AREA", "Perawatan jalan dan area timbun", "Road and cell area upkeep", "Rp", "MEMO", "-", "OP-E5.3", masuk=E + "POOL_PEML_BANG_DASAR", sifat="TETAP")
    a("KOREKTIF_LINDI", "Pengolahan lindi dan tindakan korektif", "Leachate treatment and corrective action", "Rp", "MEMO", "-", "OP-E5.3", masuk=E + "POOL_KEBERSIHAN_DASAR", sifat="TETAP")
    a("PEMANTAUAN_LINGKUNGAN", "Pengujian laboratorium dan pemantauan lingkungan", "Environmental testing and monitoring", "Rp", "MEMO", "-", "OP-E5.2", masuk=E + "POOL_MUTU_DASAR", sifat="TETAP", ue="env")
    a("ASURANSI_FASILITAS", "Asuransi fasilitas dan pencemaran", "Facility and pollution insurance", "Rp", "MEMO", "-", "OP-E7.3", masuk=E + "POOL_ASURANSI_DASAR", sifat="TETAP")

    # ---------------- E6 armada: trip, bahan, kru
    a("PORSI_BERSAMA_E6", "Porsi biaya bersama dipikul armada", "Shared cost share borne by fleet", "%", "TARIF", "-", "OP-E2.4", masuk=F + "PORSI_BERSAMA",
      cat="Basis jam orang awak dan mekanik serta luas pool; jumlah porsi harus utuh")
    a("PORSI_ANGKUT", "Porsi ton kanal yang diangkut armada kelas ini", "Share of channel tons hauled by this fleet class", "%", "TARIF", "v,c", "OP-E2.1")
    a("MUATAN_TON_TRIP", "Muatan rata-rata per trip", "Average load per trip", "ton/trip", "TARIF", "v,c", "OP-E2.3", masuk=F + "MUATAN_LAYANAN[v,c]")
    a("KAP_MUATAN_TON", "Kapasitas muatan per trip", "Load capacity per trip", "ton/trip", "KUANTITAS", "v", "OP-E2.3", masuk=F + "KAP_MUATAN[v]")
    f("TRIP_ANGKUT", "Trip angkut menurut kanal", "Haul trips by channel", "trip", "KUANTITAS",
      bagi(f"{P}.PORSI_ANGKUT[v,c] * JUMLAH_t({E}TAGIH[t,c])", f"{P}.MUATAN_TON_TRIP[v,c]"), "v,c", "OP-E2.1", masuk=F + "VOL_LAYANAN[v,c]",
      cat="Ton ditagih dibagi muatan per trip; armada tidak memiliki pendapatan di sini karena pendapatan semua kanal milik engine kapasitas")
    a("PORSI_SUBKON_ANGKUT", "Porsi trip dilayani angkutan pihak ketiga", "Share of trips by third-party haulers", "%", "TARIF", "v,c", "OP-E2.1", masuk=F + "SUBKON_PCT[v,c]")
    a("TARIF_VENDOR_TRIP", "Tarif angkutan pihak ketiga per trip", "Third-party haul rate per trip", "Rp/trip", "TARIF", "v,c", "OP-E2.1", masuk=F + "TARIF_VENDOR[v,c]")
    a("TRIP_PER_UNIT_HARI", "Trip per unit per hari siap", "Trips per unit per ready day", "trip/hari", "TARIF", "v", "OP-E2.1", masuk=F + "LAYANAN_HARI[v]")
    a("HARI_SERVIS", "Hari unit tidak siap karena servis berkala", "Service downtime days per unit", "hari", "KUANTITAS", "v", "OP-E7.1; OP-E7.5", masuk=F + "HARI_OFF[v]")
    a("HARI_LIBUR_ANGKUT", "Hari libur tetap beroperasi", "Holiday operating days", "hari", "KUANTITAS", "v", "OP-E7.5", masuk=F + "HARI_LIBUR_JALAN[v]")
    a("KM_PER_TRIP", "Jarak per trip bermuatan", "Loaded distance per trip", "km/trip", "TARIF", "v,c", "OP-E2.5", masuk=F + "JARAK_LAYANAN[v,c]")
    a("KOSONG_KM_PCT", "Porsi jarak tanpa muatan", "Empty distance share", "%", "TARIF", "v", "OP-E2.5", masuk=F + "KOSONG_PCT[v]")
    a("LITER_PER_KM", "Pemakaian BBM per km", "Fuel per km", "liter/km", "TARIF", "v", "OP-E2.2", masuk=F + "STANDAR[v,m=BBM]", sifat="VAR", ue="fuel")
    a("BAN_PER_KM", "Pemakaian ban dan pelumas per km", "Tyre and lubricant use per km", "satuan/km", "TARIF", "v", "OP-E7.2", masuk=F + "STANDAR[v,m=ban dan pelumas]", sifat="VAR")
    a("KELOMPOK_INPUT_ARMADA", "Kelompok input operasi armada", "Fleet input group", "teks", "TEKS", "m", "OP-E2.2", masuk=F + "JENIS_INPUT[m]", cat="BBM, PERAWATAN, atau LAIN menurut kelompok engine")
    a("HARGA_BBM", "Harga BBM", "Fuel price", "Rp/liter", "TARIF", "-", "OP-E2.2", masuk=F + "HARGA_LOKAL[m=BBM]")
    a("HARGA_BAN", "Harga ban dan pelumas", "Tyre and lubricant price", "Rp/satuan", "TARIF", "-", "OP-E7.2", masuk=F + "HARGA_LOKAL[m=ban dan pelumas]")
    a("STOK_INPUT_ARMADA", "Hari stok input armada", "Fleet input stock days", "hari", "KUANTITAS", "m", "OP-E2.2", masuk=F + "DIO_INPUT[m]")
    a("SERVIS_PER_KM", "Servis dan suku cadang per km", "Service and spares per km", "Rp/km", "TARIF", "v", "OP-E7.2", masuk=F + "SERVIS_KM[v]", sifat="VAR")
    a("SERVIS_BULANAN", "Servis tetap per unit per bulan", "Fixed service per unit per month", "Rp/unit", "TARIF", "v", "OP-E7.1", masuk=F + "SERVIS_BULAN_UNIT[v]", sifat="TETAP")
    a("RETRIBUSI_TRIP", "Tol dan retribusi per trip", "Toll and levy per trip", "Rp/trip", "TARIF", "v,c", "OP-E2.4", masuk=F + "RUTE_LAYANAN[v,c]")
    a("UANG_JALAN_TRIP", "Uang jalan per trip", "Trip allowance", "Rp/trip", "TARIF", "v,c", "OP-E2.4", masuk=F + "UJ_LAYANAN[v,c]")
    a("AWAK_PER_UNIT", "Awak per unit siap", "Crew per ready unit", "orang/unit", "TARIF", "v", "OP-E2.4", masuk=F + "AWAK_UNIT[v]", ue="crew")
    a("PREMI_LEMBUR_TRIP", "Premi dan lembur awak per trip", "Crew premium and overtime per trip", "Rp/trip", "TARIF", "v,c", "OP-E2.4", masuk=F + "PREMI_LAYANAN[v,c]")
    a("ASURANSI_ARMADA", "Premi asuransi per unit per tahun", "Insurance premium per unit per year", "Rp/unit", "TARIF", "v", "OP-E7.3", masuk=F + "PREMI_UNIT_TAHUN[v]")
    a("IZIN_UJI_ARMADA", "Izin, uji berkala, dan pajak kendaraan", "Permits, periodic tests and vehicle tax", "Rp", "MEMO", "-", "OP-E7.1", masuk=F + "POOL_IZIN_DASAR", sifat="TETAP")
    a("BENGKEL_ARMADA", "Pemeliharaan pool dan bengkel", "Pool and workshop upkeep", "Rp", "MEMO", "-", "OP-E7.2", masuk=F + "POOL_BENGKEL_DASAR", sifat="SEMI")
    a("UNIT_BARU", "Unit armada baru dibeli", "New fleet units bought", "unit", "KUANTITAS", "v", "OP-E7.3", masuk=F + "UNIT_BELI[v]")
    a("HARGA_UNIT_BARU", "Harga perolehan per unit baru", "Acquisition cost per new unit", "Rp/unit", "TARIF", "v", "OP-E7.3", masuk=F + "HARGA_UNIT[v]")
    a("UMUR_UNIT_BARU", "Umur manfaat unit baru", "Useful life of new unit", "bulan", "KUANTITAS", "v", "OP-E7.3", masuk=F + "UMUR_UNIT[v]", ue="dep")
    a("KAP_NORMAL_ARMADA", "Utilisasi normal armada", "Normal fleet utilisation", "%", "TARIF", "-", "OP-E7.5", masuk=F + "KAP_NORMAL")

    # ---------------- E5 blok provisi: penutupan dan pasca-penutupan lahan urug
    a("KAPASITAS_URUG_TOTAL", "Kapasitas total lahan urug yang diizinkan", "Total permitted landfill capacity", "meter kubik", "KUANTITAS", "-", "OP-E5.4; OP-E4.4")
    a("KEPADATAN_URUG", "Kepadatan limbah terpadatkan di sel", "Compacted waste density in cell", "ton per meter kubik", "TARIF", "-", "OP-E4.4")
    a("PORSI_TIMBUN", "Porsi ton jalur timbun yang masuk sel", "Share of landfill-line tons going to cell", "%", "TARIF", "-", "OP-E4.1")
    a("RESIDU_SORTIR_PCT", "Porsi residu jalur sortir yang ditimbun", "Residue share of sorting line landfilled", "%", "TARIF", "-", "OP-E4.5")
    f("TON_TIMBUN", "Ton ditimbun pada sel bulan ini", "Tons landfilled this month", "ton", "KUANTITAS",
      f"{P}.PORSI_TIMBUN * JUMLAH_c({E}TERJUAL[{TT},c]) + {P}.RESIDU_SORTIR_PCT * JUMLAH_c({E}TERJUAL[{TS},c])", "-", "OP-E4.4; OP-E4.5")
    f("M3_TERPAKAI_MODEL", "Volume sel terpakai bulan ini menurut model", "Cell volume used this month per model", "meter kubik", "KUANTITAS",
      bagi(f"{P}.TON_TIMBUN", f"{P}.KEPADATAN_URUG"), "-", "OP-E4.4")
    a("ESTIMASI_PENUTUPAN", "Estimasi nilai kini biaya penutupan dan pasca-penutupan seluruh kapasitas", "Present value of total closure and post-closure cost", "Rp", "MEMO", "-", "OP-E5.4", ue="cap",
      cat="Dari estimasi teknis; diperbarui setiap tahun dan perubahan estimasi ditambahkan ke atau dikurangkan dari nilai aset terkait")
    f("PENYISIHAN_BULAN", "Penyisihan penutupan bulan ini menurut kapasitas terpakai", "Closure charge this month by capacity used", "Rp", "MEMO",
      bagi(f"{P}.ESTIMASI_PENUTUPAN * {P}.M3_TERPAKAI_MODEL", f"{P}.KAPASITAS_URUG_TOTAL"), "-", "OP-E5.4", masuk=E + f"ESTIMASI_PEML[{OP}]", fsli="Analisis",
      cat="Penyisihan mengikuti kapasitas terpakai; siklus engine dibuat sepanjang bulan berjalan sehingga seluruh penyisihan bulan ini dibebankan")
    f("SIKLUS_SATU_BULAN", "Siklus provisi sepanjang bulan berjalan", "Provision cycle covering the current month", "bulan", "KUANTITAS", "L1.0.SATU", "-", "OP-E5.4", masuk=E + f"SIKLUS_BULAN[{OP}]")
    a("DISKONTO_PENUTUPAN", "Tingkat diskonto provisi penutupan", "Closure provision discount rate", "%", "TARIF", "-", "OP-E5.5", masuk=E + f"DISKONTO_PROVISI[{OP}]")
    a("PEKERJAAN_PENUTUPAN", "Pekerjaan penutupan dan pasca-penutupan dibayar", "Closure and post-closure work paid", "Rp", "MEMO", "-", "OP-E5.4", masuk=E + f"PAKAI_PROVISI[{OP}]")
    a("HARI_SANKSI", "Hari atau kejadian ketidakpatuhan lingkungan", "Environmental non-compliance events", "kejadian", "KUANTITAS", "-", "OP-E5.3", masuk=E + f"HARI_PELANGGARAN[{OS}]")
    a("NILAI_SANKSI", "Denda atau sanksi per kejadian", "Fine per event", "Rp/kejadian", "TARIF", "-", "OP-E5.3", masuk=E + f"DENDA_HARI[{OS}]")

    # ---------------- jaminan reklamasi dan aset (L1)
    f("F_KAS_JAMINAN_MEMO", "Kas dibatasi dana jaminan reklamasi", "Restricted cash for reclamation guarantee", "Rp", "SUBTOTAL", "L1.12.KAS_DIBATASI_LAIN", "-", "OP-E7.4",
      fr="F15", fsli="Kas dibatasi",
      cat="Saldo diisi di lapis umum sebagai kas dibatasi lain; penempatan adalah arus kas investasi, bukan kas operasi; di sini hanya tampilan")

    # ---------------- simpul UE
    f("TON_JASA", "Ton jasa limbah ditagih", "Billed service tons", "ton", "KUANTITAS", f"JUMLAH_t({E}TAGIH[t,{CU}] + {E}TAGIH[t,{CB}])", "-", "OP-E6.2")
    f("TON_MATERIAL", "Ton atau satuan material pulihan terjual", "Recovered material sold", "ton", "KUANTITAS", f"JUMLAH_t({E}TAGIH[t,{CM}])", "-", "OP-E6.3")
    f("LABA_KOTOR_TON", "Laba kotor per ton jasa", "Gross profit per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_JASA + {P}.F_MATERIAL - {E}IF_HPP - {F}IF_HPP", TON_JASA), "-", "OP-E6.2", ue="m")
    f("PDPT_PER_TON", "Pendapatan per ton jasa", "Revenue per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_JASA + {P}.F_MATERIAL", TON_JASA), "-", "OP-E6.2; OP-E6.3", ue="rev")
    f("TARIF_JASA_PER_TON", "Tarif jasa per ton", "Service revenue per ton", "Rp/ton", "TARIF", bagi(f"{P}.F_JASA", TON_JASA), "-", "OP-E1.3; OP-E6.2", ue="svc")
    f("MATERIAL_PER_TON", "Pendapatan material pulihan per ton terjual", "Recovered material revenue per ton sold", "Rp/ton", "TARIF", bagi(f"{P}.F_MATERIAL", f"{P}.TON_MATERIAL"), "-", "OP-E4.3; OP-E6.3", ue="rec")
    f("HPP_PER_TON", "Beban pokok per ton jasa", "Cost of revenue per service ton", "Rp/ton", "TARIF", bagi(f"{E}IF_HPP + {F}IF_HPP", TON_JASA), "-", "OP-E6.2", ue="cost")
    f("ANGKUT_PER_TON", "Biaya angkut per ton jasa", "Haul cost per service ton", "Rp/ton", "TARIF", bagi(f"{F}IF_HPP", TON_JASA), "-", "OP-E2.2; OP-E2.4; OP-E7.2", ue="haul")
    f("BBM_PER_TON", "BBM per ton jasa", "Fuel per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_BBM", TON_JASA), "-", "OP-E2.2")
    f("KRU_PER_TON", "Kru per ton jasa", "Crew per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_KRU", TON_JASA), "-", "OP-E2.4", ue="crew")
    f("OLAH_PER_TON", "Biaya olah per ton jasa", "Processing cost per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_OLAH", TON_JASA), "-", "OP-E4.2")
    f("KAPASITAS_PER_TON", "Amortisasi kapasitas lahan urug per ton jasa", "Landfill capacity amortisation per service ton", "Rp/ton", "TARIF", bagi(f"{P}.PENYISIHAN_BULAN", TON_JASA), "-", "OP-E4.4")
    f("LINGKUNGAN_PER_TON", "Biaya lingkungan per ton jasa", "Environmental cost per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_PEMANTAUAN + {P}.F_PENYISIHAN", TON_JASA), "-", "OP-E5.2; OP-E5.4")
    f("PENYUSUTAN_PER_TON", "Penyusutan per ton jasa", "Depreciation per service ton", "Rp/ton", "TARIF", bagi(f"{P}.F_PENYUSUTAN", TON_JASA), "-", "OP-E7.3")
    f("PRODUKTIVITAS_ASET", "Produktivitas fasilitas: okupansi seluruh jalur", "Facility productivity: line occupancy", "%", "TARIF", f"{E}OKUPANSI_TOTAL", "-", "OP-E2.1; OP-E4.5", ue="eff")
    f("HARI_PIUTANG", "Hari piutang", "Receivable days", "hari", "TARIF", bagi(f"{P}.F_PIUTANG * L1.1.HARI_KAL", f"{P}.F_JASA + {P}.F_MATERIAL"), "-", "OP-E6.5", ue="dso")

    # ---------------- peta FSLI F1..F18
    f("F_JASA", "Pendapatan jasa pengelolaan limbah", "Waste management service revenue", "Rp", "SUBTOTAL",
      f"JUMLAH_t({E}PDPT_KOTOR[t,{CU}] + {E}PDPT_KOTOR[t,{CB}]) + JUMLAH_q(JUMLAH_c({E}PDPT_LAYANAN[q,c]))", "-", "OP-E3.4; OP-E6.2",
      fr="F1", fsli="Pendapatan usaha – jasa pengelolaan limbah")
    f("F_MATERIAL", "Pendapatan penjualan material daur ulang", "Recycled material sales revenue", "Rp", "SUBTOTAL", f"JUMLAH_t({E}PDPT_KOTOR[t,{CM}])", "-", "OP-E6.3",
      fr="F2", fsli="Pendapatan usaha – penjualan material daur ulang")
    f("F_BBM", "Beban pokok BBM armada", "Fleet fuel cost", "Rp", "SUBTOTAL", f"JUMLAH_v({F}BEBAN_BBM[v])", "-", "OP-E2.2", fr="F3", fsli="Beban pokok – BBM")
    f("F_KRU", "Beban pokok upah, lembur, dan uang jalan kru", "Crew wages, overtime and allowances", "Rp", "SUBTOTAL",
      f"JUMLAH_v({F}UPAH_ARMADA[v] + {F}BEBAN_UJ[v])", "-", "OP-E2.4", fr="F4", fsli="Beban pokok – upah dan lembur kru")
    f("F_OLAH", "Beban pokok biaya pengolahan dan bahan kimia", "Processing and chemicals cost", "Rp", "SUBTOTAL",
      f"JUMLAH_t(JUMLAH_m({E}BIAYA_BAHAN_T[t,m])) + {E}POOL_LISTRIK", "-", "OP-E4.2", fr="F5", fsli="Beban pokok – biaya pengolahan dan bahan kimia")
    f("F_PERBAIKAN", "Beban pokok perbaikan dan suku cadang", "Repairs and spare parts cost", "Rp", "SUBTOTAL",
      f"JUMLAH_v({F}BEBAN_SERVIS[v] + {F}BEBAN_BAHAN_AWAT[v]) + {E}POOL_PEML_ALAT", "-", "OP-E7.2", fr="F6", fsli="Beban pokok – perbaikan dan suku cadang")
    f("F_PENYUSUTAN", "Beban pokok penyusutan armada dan fasilitas", "Fleet and facility depreciation", "Rp", "SUBTOTAL",
      f"{F}POOL_PENY + JUMLAH_v({F}PENY_UNIT[v]) + {E}POOL_PENY", "-", "OP-E7.3", fr="F7", fsli="Beban pokok – penyusutan armada dan fasilitas")
    f("F_AMORT_KAPASITAS", "Amortisasi kapasitas lahan urug menurut kapasitas terpakai", "Landfill capacity amortisation by volume used", "Rp", "MEMO",
      bagi(f"JUMLAH_a(L1.11.NILAI_BUKU[a]) * {P}.M3_TERPAKAI_MODEL", f"{P}.KAPASITAS_URUG_TOTAL"), "-", "OP-E4.4", fr="F8", fsli="Analisis",
      cat="Hanya tampilan memo: engine belum menggerakkan amortisasi menurut volume; penyusutan sel berjalan lewat register aset tetap lapis umum")
    f("F_PEMANTAUAN", "Beban pokok pemantauan lingkungan", "Environmental monitoring cost", "Rp", "SUBTOTAL", f"{E}POOL_MUTU", "-", "OP-E5.2", fr="F9", fsli="Beban pokok – pemantauan lingkungan")
    f("F_DENDA", "Beban denda dan sanksi lingkungan", "Environmental fines and sanctions", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BEBAN_DENDA[o])", "-", "OP-E5.3",
      fr="F10", fsli="Beban lain-lain – denda dan sanksi")
    f("F_PIUTANG", "Piutang usaha", "Trade receivables", "Rp", "SUBTOTAL", "JUMLAH_c(L1.14.PIUTANG[c])", "-", "OP-E6.5", fr="F11", fsli="Piutang usaha")
    f("F_UANG_MUKA", "Pendapatan diterima di muka", "Revenue received in advance", "Rp", "SUBTOTAL", f"JUMLAH_c({E}SALDO_MUKA[c])", "-", "OP-E1.5; OP-E6.4",
      fr="F12", fsli="Pendapatan diterima di muka")
    f("F_PERSEDIAAN_PULIHAN", "Persediaan material daur ulang", "Recycled material inventory", "Rp", "MEMO", "L1.0.NOL", "-", "OP-E4.3", fr="F13", fsli="Analisis",
      cat="Belum dimodelkan: engine kapasitas tidak memiliki stok hasil; material dianggap terjual pada bulan dipilah")
    f("F_PROVISI", "Provisi penutupan dan pasca-penutupan", "Closure and post-closure provision", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PROVISI[o])", "-", "OP-E5.4",
      fr="F14", fsli="Provisi penutupan dan pasca-penutupan",
      cat="Memakai akun blok provisi engine yang bernama pemeliharaan besar; nama akun belum netral untuk penutupan")
    f("F_ASET_SEL", "Aset tetap lahan dan sel penimbunan", "Land and landfill cells", "Rp", "SUBTOTAL", "JUMLAH_a(L1.11.NILAI_BUKU[a]) + JUMLAH_a(L1.11.ADP[a])", "-", "OP-E7.4",
      fr="F16", fsli="Aset tetap – lahan dan sel penimbunan")
    f("F_PENYISIHAN", "Beban pokok penyisihan penutupan dan pasca-penutupan", "Closure and post-closure charge", "Rp", "SUBTOTAL", f"JUMLAH_o({E}TAMBAH_PROVISI[o])", "-", "OP-E5.4",
      fr="F17", fsli="Beban pokok – penyisihan penutupan dan pasca-penutupan")
    f("F_AKRESI", "Beban keuangan akresi provisi", "Provision accretion finance cost", "Rp", "SUBTOTAL", f"JUMLAH_o({E}AKRESI_PROVISI[o])", "-", "OP-E5.5",
      fr="F18", fsli="Beban keuangan – akresi provisi")

    # ---------------- aktual dan cek T1..T6
    k("TON_TIMBANG", "Ton jasa menurut tiket timbang", "Service tons per weighing tickets", "ton", "KUANTITAS", "-", "OP-E3.3; OP-E6.1",
      "Rekap tiket timbang masuk dan keluar per penghasil")
    c("CEK_TON_TIMBANG", "Cek ton tiket timbang sama dengan ton ditagih", "Weighed tons vs billed tons", f"{P}.TON_TIMBANG - {TON_JASA}", "-", "OP-E3.3; OP-E6.1", tie="T1", sat="ton",
      cat="Selisih dijelaskan oleh ton ditolak dan ton belum bernota")
    k("PDPT_JASA_GL", "Pendapatan jasa menurut buku besar", "Service revenue per general ledger", "Rp", "ARUS", "-", "OP-E6.2", "Saldo akun pendapatan jasa pengelolaan limbah",
      akun="PENJUALAN", fsli="Pendapatan usaha")
    c("CEK_PDPT_JASA_GL", "Cek pendapatan jasa model sama dengan buku besar", "Service revenue vs general ledger",
      f"{P}.F_JASA - JUMLAH_t({E}DISKON[t,{CU}] + {E}DISKON[t,{CB}]) - {P}.PDPT_JASA_GL", "-", "OP-E6.2", tie="T2", cat="Selisih dijelaskan oleh klaim yang disengketakan dan pungutan titipan")
    k("M3_SURVEI", "Volume sel terpakai menurut survei topografi", "Cell volume used per topographic survey", "meter kubik", "KUANTITAS", "-", "OP-E4.4", "Laporan survei topografi berkala")
    c("CEK_M3_SURVEI", "Cek volume terpakai model sama dengan survei", "Modelled cell volume vs survey", f"{P}.M3_TERPAKAI_MODEL - {P}.M3_SURVEI", "-", "OP-E4.4", tie="T3", sat="meter kubik",
      cat="Selisih berarti kepadatan atau porsi timbun tidak sesuai kenyataan")
    k("BBM_PEMASOK", "Pembelian BBM menurut tagihan pemasok atau kartu BBM", "Fuel purchases per supplier invoices or fuel cards", "liter", "KUANTITAS", "-", "OP-E2.2", "Tagihan pemasok BBM atau kartu BBM")
    c("CEK_BBM_PEMASOK", "Cek BBM model sama dengan tagihan pemasok", "Modelled fuel vs supplier invoices", f"{F}BELI_UNIT[m=BBM] - {P}.BBM_PEMASOK", "-", "OP-E2.2", tie="T4", sat="liter",
      cat="Selisih dijelaskan oleh perubahan stok tangki")
    k("TON_MANIFEST_BERBAHAYA", "Ton limbah berbahaya menurut manifest", "Hazardous waste tons per manifest", "ton", "KUANTITAS", "-", "OP-E2.3; OP-E3.1", "Manifest limbah berbahaya yang ditandatangani penghasil, pengangkut, dan pengolah")
    c("CEK_MANIFEST", "Cek ton manifest sama dengan ton diterima fasilitas", "Manifest tons vs facility received tons",
      f"{P}.TON_MANIFEST_BERBAHAYA - JUMLAH_t({E}TERJUAL[t,{CB}])", "-", "OP-E2.3; OP-E3.3", tie="T5", sat="ton", cat="Selisih berarti kehilangan di perjalanan atau penolakan di fasilitas")
    k("PROVISI_GL", "Saldo provisi penutupan menurut buku besar", "Closure provision per general ledger", "Rp", "SALDO", "-", "OP-E5.4; OP-E5.5",
      "Saldo akun provisi penutupan dan pasca-penutupan", akun="K17_PROVISI_PEML", fsli="Provisi penutupan dan pasca-penutupan")
    c("CEK_PROVISI_GL", "Cek saldo provisi model sama dengan buku besar", "Modelled provision vs general ledger", f"{P}.F_PROVISI - {P}.PROVISI_GL", "-", "OP-E5.4; OP-E5.5", tie="T6",
      cat="Selisih dijelaskan oleh perubahan estimasi dan pekerjaan yang sudah dibayar")
    c("CEK_E6_TANPA_PENDAPATAN", "Penjaga: armada tidak memiliki pendapatan", "Guard: fleet carries no revenue",
      f"JUMLAH_c({F}IF_PDPT_NETO[c]) + JUMLAH_v(JUMLAH_c({F}PDPT_KOTOR[v,c]))", "-", "OP-E2.1", cat="Pendapatan semua kanal milik engine kapasitas; angka tidak boleh muncul di armada")
    c("CEK_PORSI_BERSAMA", "Cek jumlah porsi biaya bersama fasilitas dan armada utuh", "Shared cost shares sum check",
      f"{P}.PORSI_BERSAMA_E5 + {P}.PORSI_BERSAMA_E6 - L1.0.SATU", "-", "OP-E2.4; OP-E4.5", sat="%")

    NONKEU = {
        "OP-E1.2": "klasifikasi limbah dan pemeriksaan izin adalah pengendalian kepatuhan; hasilnya menentukan tarif dan penolakan",
        "OP-E1.4": "penilaian kelayakan kapasitas adalah keputusan; kapasitas masuk lewat jalur olah",
        "OP-E2.5": "penutupan trip dan titik gagal dicatat operasional; dampak lewat trip dan jarak",
        "OP-E5.1": "pengambilan contoh lingkungan adalah kegiatan teknis; biayanya masuk lewat pemantauan lingkungan",
        "OP-E5.6": "pelaporan ke regulator adalah kewajiban pelaporan tanpa jurnal",
        "OP-E7.5": "rekap ketersediaan armada adalah laporan kinerja yang memakai hari siap",
    }
    BELUM = {
        "OP-E4.4": "amortisasi kapasitas menurut volume terpakai belum digerakkan engine; hanya memo; penyusutan sel lewat register aset tetap",
        "OP-E4.3": "stok material pulihan belum dimodelkan; material dianggap terjual pada bulan dipilah",
    }
    return X, NONKEU, BELUM


# ===================================================================================================
# OPS-79 angkutan berjadwal (E5 pemilik pendapatan; E6 hanya biaya armada)
# ===================================================================================================
def paket_79():
    X = Paket("OPS-79", "L3.OPS79", "L2.E5."); P, E, F = X.P, X.E, "L2.E6."
    d, a, f, k, c = X.d, X.a, X.f, X.k, X.c
    TP, TB = "t=kapasitas penumpang", "t=kapasitas barang dan kendaraan"
    CP, CB, CS = "c=penumpang berjadwal", "c=barang kendaraan dan pos", "c=layanan publik bersubsidi"
    QT, QR, QK = "q=pendapatan tambahan penumpang", "q=biaya administrasi dan penalti refund", "q=tiket kedaluwarsa tidak terpakai"
    OK_, OP_, ON_ = "o=kompensasi layanan publik", "o=kondisi pengembalian armada", "o=kompensasi penumpang"
    BB = "m=bahan bakar"
    TRIP = f"{P}.PERJALANAN"

    # ---------------- dimensi
    d("UNIT_TIPE", "Jenis kapasitas terpasang", "Installed capacity types", "t", E + "UNIT_TIPE", "OP-E1.1", "kapasitas penumpang; kapasitas barang dan kendaraan")
    d("KANAL_E5", "Kanal pendapatan", "Revenue channels", "c", E + "KANAL", "OP-E2.1", "penumpang berjadwal; barang kendaraan dan pos; layanan publik bersubsidi")
    d("KANAL_E6", "Kanal pendapatan di engine armada", "Revenue channels in fleet engine", "c", F + "KANAL", "OP-E1.1", "penumpang berjadwal; barang kendaraan dan pos; layanan publik bersubsidi")
    d("LAYANAN", "Komponen pendapatan di luar tarif dasar", "Non-fare revenue components", "q", E + "LAYANAN", "OP-E7.3",
      "pendapatan tambahan penumpang; biaya administrasi dan penalti refund; tiket kedaluwarsa tidak terpakai")
    d("BAHAN_E5", "Bahan pelayanan di perjalanan", "Onboard service materials", "m", E + "BAHAN", "OP-E7.3", "makanan dan minuman penumpang")
    d("ARMADA", "Kelas armada", "Fleet classes", "v", F + "ARMADA", "OP-E1.1", "armada penumpang; armada barang dan kendaraan")
    d("BAHAN_E6", "Input operasi armada", "Fleet operating inputs", "m", F + "BAHAN_OPS", "OP-E3.2", "bahan bakar; komponen perawatan")
    d("KONSESI", "Kewajiban layanan publik, kondisi pengembalian, dan kompensasi penumpang", "Public service, return condition and passenger compensation items", "o", E + "KONSESI", "OP-E5.5",
      "kompensasi layanan publik; kondisi pengembalian armada; kompensasi penumpang")

    # ---------------- E1 kapasitas dan jadwal
    a("KAP_TEMPAT_TERPASANG", "Kapasitas tempat terpasang: tempat duduk, tempat tidur, atau ruang kendaraan", "Installed seats, berths or vehicle space", "tempat", "KUANTITAS", "t", "OP-E1.1; OP-E1.4", masuk=E + "UNIT_FISIK[t]",
      cat="Kapasitas dinyatakan dalam kapasitas-km sebagai tempat dikali km per tempat per hari")
    a("TEMPAT_TUTUP_PERAWATAN", "Tempat tidak dapat dijual karena perawatan berat atau docking", "Capacity out of service for heavy maintenance", "tempat", "KUANTITAS", "t", "OP-E4.1; OP-E4.5", masuk=E + "UNIT_TUTUP[t]")
    a("HARI_TUTUP_PERAWATAN", "Hari tutup untuk perawatan berkala", "Maintenance closure days", "hari", "KUANTITAS", "t", "OP-E4.1", masuk=E + "HARI_TUTUP[t]")
    a("KM_PER_TEMPAT_HARI", "Kilometer ditempuh per tempat per hari operasi", "Kilometres flown per seat per operating day", "km/hari", "TARIF", "t", "OP-E1.1; OP-E1.4", masuk=E + "PUTARAN[t]")
    a("UTIL_NORMAL", "Utilisasi normal armada", "Normal fleet utilisation", "%", "TARIF", "-", "OP-E1.4", masuk=E + "OKUPANSI_NORMAL")
    a("PERMINTAAN_KAPASITAS_KM", "Permintaan dalam kapasitas-km menurut kanal", "Demand in capacity-km by channel", "kapasitas-km", "KUANTITAS", "t,c", "OP-E1.1; OP-E1.2; OP-E2.6", masuk=E + "PERMINTAAN[t,c]",
      cat="Faktor muat target dikali kapasitas dijadwalkan; faktor muat hasil adalah perbandingan terjual terhadap kapasitas")
    a("JARAK_RATA_PENUMPANG", "Jarak rata-rata per penumpang", "Average distance per passenger", "km", "TARIF", "-", "OP-E1.1; OP-E5.1")
    a("JADWAL_PERJALANAN", "Perjalanan dijadwalkan menurut kelas armada dan kanal", "Scheduled trips by fleet class and channel", "perjalanan", "KUANTITAS", "v,c", "OP-E1.1; OP-E1.4; OP-E1.6; OP-E3.1", masuk=F + "VOL_LAYANAN[v,c]",
      cat="Frekuensi menurut jadwal akhir; perjalanan wajib pada lintas perintis termasuk dalam kanal layanan publik")
    a("WAKTU_SIAP_ARMADA", "Hari siap armada tidak beroperasi karena perawatan atau docking", "Fleet days out of service", "hari", "KUANTITAS", "v", "OP-E4.1; OP-E4.5", masuk=F + "HARI_OFF[v]")
    a("HARI_LIBUR_ARMADA", "Hari libur tetap beroperasi", "Holiday operating days", "hari", "KUANTITAS", "v", "OP-E1.4", masuk=F + "HARI_LIBUR_JALAN[v]")
    a("PERJALANAN_PER_HARI_SIAP", "Perjalanan per unit per hari siap", "Trips per unit per ready day", "perjalanan/hari", "TARIF", "v", "OP-E1.4", masuk=F + "LAYANAN_HARI[v]")
    a("KAP_TEMPAT_ARMADA", "Kapasitas tempat per perjalanan", "Capacity per trip", "tempat", "KUANTITAS", "v", "OP-E1.1", masuk=F + "KAP_MUATAN[v]")
    a("MUATAN_PER_PERJALANAN", "Muatan atau penumpang per perjalanan", "Load per trip", "tempat", "TARIF", "v,c", "OP-E1.2; OP-E3.5", masuk=F + "MUATAN_LAYANAN[v,c]")
    a("JARAK_PERJALANAN", "Jarak per perjalanan", "Distance per trip", "km", "TARIF", "v,c", "OP-E1.1; OP-E3.5", masuk=F + "JARAK_LAYANAN[v,c]")
    a("POSISI_KOSONG_PCT", "Porsi jarak posisi tanpa muatan", "Positioning distance share", "%", "TARIF", "v", "OP-E3.1", masuk=F + "KOSONG_PCT[v]")

    # ---------------- E2 tarif, tiket, pungutan, komisi
    a("YIELD_KELAS", "Yield rata-rata per kapasitas-km menurut kanal", "Average yield per capacity-km", "Rp/kapasitas-km", "TARIF", "t,c", "OP-E2.1; OP-E5.2; OP-E5.3", masuk=E + "TARIF[t,c]", ue="yield",
      cat="Rata-rata tertimbang kelas tarif; tarif ditetapkan pemerintah pada lintas perintis dimasukkan pada kanal layanan publik")
    a("POTONGAN_KELAS_PCT", "Potongan tarif promosi dan korporat", "Promotional and corporate fare reduction", "%", "TARIF", "t,c", "OP-E2.1", masuk=E + "DISKON_PCT[t,c]")
    a("PORSI_TIKET_DIMUKA", "Porsi pendapatan yang tiketnya dibayar sebelum perjalanan", "Share of fares paid before travel", "%", "TARIF", "c", "OP-E2.3")
    a("REFUND_PCT", "Porsi tiket yang direfund dengan kas dikembalikan", "Share of tickets refunded in cash", "%", "TARIF", "c", "OP-E7.4")
    f("TIKET_DIMUKA_NETO", "Penerimaan tiket di muka setelah refund", "Advance ticket receipts net of refunds", "Rp", "SUBTOTAL",
      f"{P}.PORSI_TIKET_DIMUKA[c] * (L1.0.SATU - {P}.REFUND_PCT[c]) * JUMLAH_t({E}PDPT_KOTOR[t,c])", "c", "OP-E2.3; OP-E7.4", masuk=E + "TERIMA_MUKA[c]", fsli="Antarmuka",
      cat="Tiket terjual dicatat sebagai pendapatan diterima di muka sampai perjalanan terjadi; refund sebelum perjalanan mengurangi saldo")
    a("MASA_JUAL_KE_BERANGKAT", "Rata-rata masa dari penjualan tiket sampai keberangkatan", "Average time from sale to departure", "bulan", "KUANTITAS", "c", "OP-E2.3", masuk=E + "MASA_MUKA[c]")
    a("PUNGUTAN_PENUMPANG_PCT", "Porsi pungutan jasa penumpang dan iuran wajib dari nilai tiket", "Passenger levy share of fare", "%", "TARIF", "c", "OP-E2.5", masuk=E + "PUNGUT_PCT[c]",
      cat="Dipungut bersama tiket dan diteruskan ke bandara, pelabuhan, stasiun, atau dana pertanggungan; bukan pendapatan")
    a("INTENSITAS_NONTARIF", "Satuan komponen di luar tarif per kapasitas-km terjual", "Non-fare units per capacity-km sold", "satuan/kapasitas-km", "TARIF", "q,t", "OP-E5.4; OP-E7.3; OP-E7.4", masuk=E + "INTENSITAS[q,t]",
      cat="Tambahan per penumpang, refund diproses, dan tiket kedaluwarsa dinyatakan per kapasitas-km terjual")
    a("TARIF_NONTARIF", "Tarif komponen di luar tarif dasar", "Rate of non-fare components", "Rp/satuan", "TARIF", "q,c", "OP-E5.4; OP-E7.3; OP-E7.4", masuk=E + "TARIF_LAYANAN[q,c]",
      cat="Bagasi, pilihan kursi, perubahan tiket; biaya administrasi refund; nilai tiket yang kedaluwarsa menurut kebijakan masa berlaku")
    a("KOMISI_PCT", "Porsi komisi agen dan kanal dari penjualan", "Agent and channel commission share", "%", "TARIF", "c", "OP-E2.2")
    a("BIAYA_BAYAR_PCT", "Porsi biaya payment gateway dan chargeback dari penerimaan", "Payment gateway and chargeback share", "%", "TARIF", "c", "OP-E2.4")
    f("KOMISI_AGEN", "Komisi agen dan kanal", "Agent and channel commission", "Rp", "SUBTOTAL", f"{P}.KOMISI_PCT[c] * JUMLAH_t({E}PDPT_KOTOR[t,c])", "c", "OP-E2.2", fsli="Analisis")
    f("BIAYA_PEMBAYARAN", "Biaya pembayaran dan chargeback", "Payment fees and chargebacks", "Rp", "SUBTOTAL", f"{P}.BIAYA_BAYAR_PCT[c] * JUMLAH_t({E}PDPT_KOTOR[t,c])", "c", "OP-E2.4", fsli="Analisis")
    f("BEBAN_PENJUALAN_KANAL", "Beban penjualan kanal: komisi dan biaya pembayaran", "Channel selling expense", "Rp", "SUBTOTAL", f"{P}.KOMISI_AGEN[c] + {P}.BIAYA_PEMBAYARAN[c]", "c", "OP-E2.2; OP-E2.4",
      masuk=E + "BEBAN_JUAL_LAIN[c]", fsli="Antarmuka")

    # ---------------- E5 pembentukan pendapatan tambahan: biaya pelayanan di perjalanan
    a("PAKAI_MAKANAN_TAMBAHAN", "Pemakaian makanan dan minuman per satuan tambahan", "Onboard food and drink per ancillary unit", "satuan/satuan", "TARIF", "q,m", "OP-E7.3", masuk=E + "RESEP_LAYANAN[q,m]", sifat="VAR")
    a("HARGA_MAKANAN", "Harga makanan dan minuman perjalanan", "Onboard food and drink price", "Rp/satuan", "TARIF", "m", "OP-E7.3", masuk=E + "HARGA_LOKAL[m]")
    a("STOK_MAKANAN", "Hari stok makanan dan minuman", "Onboard stock days", "hari", "KUANTITAS", "m", "OP-E7.3", masuk=E + "DIO_BAHAN[m]")
    a("PORSI_BERSAMA_E5", "Porsi biaya bersama dipikul penjualan dan layanan penumpang", "Shared cost share borne by sales and passenger services", "%", "TARIF", "-", "OP-E2.2", masuk=E + "PORSI_BERSAMA",
      cat="Jumlah porsi penjualan dan armada harus utuh (L1.9.CEK_SDM_BERSAMA)")

    # ---------------- E6 biaya armada
    a("PORSI_BERSAMA_E6", "Porsi biaya bersama dipikul operasi armada", "Shared cost share borne by fleet operations", "%", "TARIF", "-", "OP-E3.4", masuk=F + "PORSI_BERSAMA",
      cat="Basis jam awak dan jam perawatan serta nilai aset; penyusutan armada milik sendiri dan aset hak guna masuk lewat penyusutan tujuan pabrik di lapis umum")
    a("KELOMPOK_INPUT_ARMADA", "Kelompok input operasi armada", "Fleet input group", "teks", "TEKS", "m", "OP-E3.2", masuk=F + "JENIS_INPUT[m]", cat="BBM untuk bahan bakar dan PERAWATAN untuk komponen")
    a("KONSUMSI_BAHAN_BAKAR", "Konsumsi bahan bakar atau energi traksi per km", "Fuel or traction energy per km", "satuan/km", "TARIF", "v", "OP-E3.2", masuk=F + "STANDAR[v,m=bahan bakar]", sifat="VAR", ue="fuel")
    a("KONSUMSI_KOMPONEN", "Pemakaian komponen per km", "Component use per km", "satuan/km", "TARIF", "v", "OP-E4.2", masuk=F + "STANDAR[v,m=komponen perawatan]", sifat="VAR")
    a("HARGA_BAHAN_BAKAR_USD", "Harga bahan bakar dalam dolar menurut kontrak atau pasar", "Fuel price in USD", "USD/satuan", "TARIF", "-", "OP-E3.2", masuk=F + "HARGA_USD[m=bahan bakar]",
      cat="Dikali kurs lapis umum; mata uang fungsional dolar adalah batas templat rupiah")
    a("HARGA_KOMPONEN", "Harga komponen dan suku cadang", "Component price", "Rp/satuan", "TARIF", "-", "OP-E4.2", masuk=F + "HARGA_LOKAL[m=komponen perawatan]")
    a("STOK_INPUT_ARMADA", "Hari stok input armada", "Fleet input stock days", "hari", "KUANTITAS", "m", "OP-E3.2; OP-E4.2", masuk=F + "DIO_INPUT[m]")
    a("JASA_PRASARANA_PERJALANAN", "Jasa prasarana per perjalanan: pendaratan, labuh, tambat, atau akses jalur", "Infrastructure fee per trip", "Rp/perjalanan", "TARIF", "v,c", "OP-E3.3", masuk=F + "RUTE_LAYANAN[v,c]", ue="apt")
    a("TUNJANGAN_AWAK_PERJALANAN", "Tunjangan dan akomodasi awak per perjalanan", "Crew allowance per trip", "Rp/perjalanan", "TARIF", "v,c", "OP-E3.4", masuk=F + "UJ_LAYANAN[v,c]")
    a("PREMI_AWAK_PERJALANAN", "Premi awak per perjalanan", "Crew premium per trip", "Rp/perjalanan", "TARIF", "v,c", "OP-E3.4", masuk=F + "PREMI_LAYANAN[v,c]")
    a("AWAK_PER_UNIT", "Awak per unit siap", "Crew per ready unit", "orang/unit", "TARIF", "v", "OP-E3.4", masuk=F + "AWAK_UNIT[v]", ue="crew")
    a("SERVIS_PER_KM", "Perawatan dan suku cadang per km", "Maintenance and spares per km", "Rp/km", "TARIF", "v", "OP-E4.2", masuk=F + "SERVIS_KM[v]", sifat="VAR", ue="mx")
    a("SERVIS_BULANAN", "Perawatan tetap per unit per bulan", "Fixed maintenance per unit per month", "Rp/unit", "TARIF", "v", "OP-E4.1", masuk=F + "SERVIS_BULAN_UNIT[v]", sifat="TETAP")
    a("ASURANSI_ARMADA", "Premi asuransi armada per unit per tahun", "Fleet insurance premium per unit per year", "Rp/unit", "TARIF", "v", "OP-E6.3", masuk=F + "PREMI_UNIT_TAHUN[v]")
    a("IZIN_KELAIKAN", "Izin, sertifikasi kelaikan, dan uji berkala", "Permits, airworthiness and periodic tests", "Rp", "MEMO", "-", "OP-E1.3; OP-E4.1", masuk=F + "POOL_IZIN_DASAR", sifat="TETAP")
    a("SISTEM_OPERASI", "Telematika dan sistem operasi perjalanan", "Telematics and operations systems", "Rp", "MEMO", "-", "OP-E3.1", masuk=F + "POOL_TELEMATIKA_DASAR", sifat="TETAP")
    a("HANGAR_BENGKEL", "Pemeliharaan hangar, galangan, dan bengkel", "Hangar and workshop upkeep", "Rp", "MEMO", "-", "OP-E4.2", masuk=F + "POOL_BENGKEL_DASAR", sifat="SEMI")
    a("PERAWATAN_BERAT_BAYAR", "Perawatan berat atau docking armada milik sendiri dikapitalisasi", "Heavy maintenance or docking capitalised", "Rp", "MEMO", "v", "OP-E4.3", masuk=F + "DOCKING_BAYAR[v]")
    a("INTERVAL_PERAWATAN_BERAT", "Bulan sampai perawatan berat berikut", "Months to next heavy maintenance", "bulan", "KUANTITAS", "v", "OP-E4.3", masuk=F + "INTERVAL_DOCKING[v]")
    a("SISA_UMUR_DOCKING", "Sisa umur manfaat saldo awal perawatan berat", "Remaining life of opening heavy maintenance", "bulan", "KUANTITAS", "v", "OP-E4.3", masuk=F + "DOCKING_SISA_UMUR[v]")
    a("UNIT_BARU", "Unit armada baru dibeli", "New fleet units bought", "unit", "KUANTITAS", "v", "OP-E6.1; OP-E6.3", masuk=F + "UNIT_BELI[v]")
    a("HARGA_UNIT_BARU", "Harga perolehan per unit baru", "Acquisition cost per new unit", "Rp/unit", "TARIF", "v", "OP-E6.1; OP-E6.3", masuk=F + "HARGA_UNIT[v]")
    a("UMUR_UNIT_BARU", "Umur manfaat unit baru", "Useful life of new unit", "bulan", "KUANTITAS", "v", "OP-E6.3", masuk=F + "UMUR_UNIT[v]", ue="own")
    a("KAP_NORMAL_ARMADA", "Utilisasi normal armada", "Normal fleet utilisation", "%", "TARIF", "-", "OP-E4.5", masuk=F + "KAP_NORMAL")

    # ---------------- kompensasi layanan publik, kompensasi penumpang, kondisi pengembalian
    a("UNIT_LAYANAN_PUBLIK", "Unit layanan publik yang diselenggarakan menurut penugasan", "Public service units delivered", "unit layanan", "KUANTITAS", "-", "OP-E1.5; OP-E5.5")
    a("TARIF_KOMPENSASI", "Kompensasi per unit layanan menurut penetapan pemerintah", "Compensation per service unit", "Rp/unit layanan", "TARIF", "-", "OP-E1.5; OP-E5.5")
    f("KLAIM_KOMPENSASI_PSO", "Kompensasi layanan publik yang berhak ditagih", "Public service compensation claim", "Rp", "SUBTOTAL",
      f"{P}.UNIT_LAYANAN_PUBLIK * {P}.TARIF_KOMPENSASI", "-", "OP-E5.5; OP-E1.5", masuk=E + f"KLAIM_KOMPENSASI[{OK_}]", fsli="Antarmuka", ue="pso",
      cat="Pendapatan kanal pemerintah diakui sesuai layanan yang diberikan; piutang subsidi dikelola blok engine")
    a("PORSI_KANAL_KOMPENSASI", "Porsi kompensasi yang dibebankan ke kanal", "Share of compensation by channel", "%", "TARIF", "c", "OP-E5.5", masuk=E + "PORSI_KANAL_KOMP[c]",
      cat="Isi penuh pada kanal layanan publik bersubsidi")
    a("KOMPENSASI_DITERIMA", "Kompensasi diterima kas dari pemerintah", "Compensation received in cash", "Rp", "MEMO", "-", "OP-E5.5", masuk=E + f"TERIMA_KOMPENSASI[{OK_}]")
    a("KEJADIAN_KOMPENSASI_PENUMPANG", "Kejadian keterlambatan atau pembatalan yang dikompensasi", "Compensated delay or cancellation events", "kejadian", "KUANTITAS", "-", "OP-E3.5", masuk=E + f"HARI_PELANGGARAN[{ON_}]")
    a("NILAI_KOMPENSASI_PENUMPANG", "Nilai kompensasi per kejadian", "Compensation per event", "Rp/kejadian", "TARIF", "-", "OP-E3.5", masuk=E + f"DENDA_HARI[{ON_}]",
      cat="Memakai slot denda pelayanan engine yang tampil di laba rugi lain; spesifikasi menempatkannya di beban operasi")
    a("ESTIMASI_KONDISI_KEMBALI", "Estimasi biaya memenuhi kondisi pengembalian armada sewa", "Estimated return-condition cost of leased fleet", "Rp", "MEMO", "-", "OP-E4.4")
    a("DEPOSIT_DIKLAIM_DIHARAPKAN", "Bagian estimasi yang diharapkan diklaim dari deposit perawatan lessor", "Part of estimate expected to be claimed from lessor deposit", "Rp", "MEMO", "-", "OP-E4.4")
    a("JAM_OPERASI_BULAN", "Jam operasi armada sewa bulan ini", "Leased fleet operating hours this month", "jam", "KUANTITAS", "-", "OP-E4.4")
    a("JAM_SAMPAI_KEMBALI", "Jam operasi sampai pengembalian atau perawatan berikut", "Operating hours until return or next maintenance", "jam", "KUANTITAS", "-", "OP-E4.4")
    f("PENYISIHAN_KEMBALI", "Penyisihan kondisi pengembalian bulan ini menurut jam berjalan", "Return-condition charge by hours flown", "Rp", "MEMO",
      bagi(f"({P}.ESTIMASI_KONDISI_KEMBALI - {P}.DEPOSIT_DIKLAIM_DIHARAPKAN) * {P}.JAM_OPERASI_BULAN", f"{P}.JAM_SAMPAI_KEMBALI"), "-", "OP-E4.4",
      masuk=E + f"ESTIMASI_PEML[{OP_}]", fsli="Analisis",
      cat="Dana perawatan yang dibayar ke lessor adalah aset yang dapat diklaim, bukan pengurang beban; hanya bagian yang tidak akan diklaim menjadi beban")
    f("SIKLUS_SATU_BULAN", "Siklus provisi sepanjang bulan berjalan", "Provision cycle covering the current month", "bulan", "KUANTITAS", "L1.0.SATU", "-", "OP-E4.4", masuk=E + f"SIKLUS_BULAN[{OP_}]")
    a("DISKONTO_KEMBALI", "Tingkat diskonto provisi kondisi pengembalian", "Return-condition provision discount rate", "%", "TARIF", "-", "OP-E4.4", masuk=E + f"DISKONTO_PROVISI[{OP_}]")
    a("PEKERJAAN_KEMBALI_BAYAR", "Pekerjaan kondisi pengembalian dibayar", "Return-condition work paid", "Rp", "MEMO", "-", "OP-E4.4", masuk=E + f"PAKAI_PROVISI[{OP_}]")

    # ---------------- deposit dan uang muka ke lessor atau pabrikan (aset, bagian dari uang muka pemasok lapis umum)
    a("PORSI_UM_PEMBELIAN", "Porsi uang muka pemasok berupa uang muka pembelian armada", "Share of supplier advances for fleet purchase", "%", "TARIF", "-", "OP-E6.1",
      cat="Saldo uang muka pemasok diisi di lapis umum; porsi ini hanya membagi saldo untuk tampilan")
    a("PORSI_DEPOSIT_SEWA", "Porsi uang muka pemasok berupa deposit sewa armada", "Share of supplier advances for fleet lease deposit", "%", "TARIF", "-", "OP-E6.1")
    a("PORSI_DEPOSIT_PERAWATAN", "Porsi uang muka pemasok berupa dana perawatan dibayar ke lessor", "Share of supplier advances for maintenance reserve paid to lessor", "%", "TARIF", "-", "OP-E4.4")
    c("CEK_PORSI_UM", "Cek porsi uang muka pembelian, deposit sewa, dan dana perawatan utuh", "Supplier advance share check",
      f"{P}.PORSI_UM_PEMBELIAN + {P}.PORSI_DEPOSIT_SEWA + {P}.PORSI_DEPOSIT_PERAWATAN - L1.0.SATU", "-", "OP-E6.1; OP-E4.4", sat="%")
    c("CEK_PORSI_BERSAMA", "Cek jumlah porsi biaya bersama penjualan dan armada utuh", "Shared cost shares sum check",
      f"{P}.PORSI_BERSAMA_E5 + {P}.PORSI_BERSAMA_E6 - L1.0.SATU", "-", "OP-E2.2; OP-E3.4", sat="%")

    # ---------------- loyalitas dan antarpengangkut (hanya memo)
    a("POIN_DIBERIKAN", "Poin loyalitas diberikan bulan ini", "Loyalty points issued", "poin", "KUANTITAS", "-", "OP-E7.1")
    a("POIN_DITUKAR", "Poin ditukar bulan ini", "Points redeemed", "poin", "KUANTITAS", "-", "OP-E7.2")
    a("POIN_KEDALUWARSA", "Poin kedaluwarsa bulan ini", "Points expired", "poin", "KUANTITAS", "-", "OP-E7.2")
    a("NILAI_WAJAR_POIN", "Nilai wajar per poin", "Fair value per point", "Rp/poin", "TARIF", "-", "OP-E7.1; OP-E7.2")
    k("POIN_AWAL", "Poin beredar awal bulan menurut sistem loyalitas", "Opening outstanding points per loyalty system", "poin", "KUANTITAS", "-", "OP-E7.1", "Laporan saldo poin sistem loyalitas")
    k("POIN_SISTEM", "Poin beredar akhir bulan menurut sistem loyalitas", "Closing outstanding points per loyalty system", "poin", "KUANTITAS", "-", "OP-E7.2", "Laporan saldo poin sistem loyalitas")
    f("POIN_BEREDAR_MODEL", "Poin beredar akhir menurut model", "Outstanding points per model", "poin", "KUANTITAS",
      f"{P}.POIN_AWAL + {P}.POIN_DIBERIKAN - {P}.POIN_DITUKAR - {P}.POIN_KEDALUWARSA", "-", "OP-E7.1; OP-E7.2")
    c("CEK_POIN_SISTEM", "Cek poin beredar model sama dengan sistem loyalitas", "Outstanding points vs loyalty system",
      f"{P}.POIN_BEREDAR_MODEL - {P}.POIN_SISTEM", "-", "OP-E7.2", sat="poin")
    a("PORSI_DITERIMA_DARI_PENGANGKUT", "Porsi pendapatan tiket kita yang diangkut pengangkut lain", "Revenue share of our tickets carried by other carriers", "%", "TARIF", "-", "OP-E5.6")
    a("PORSI_DIANGKUT_UNTUK_PENGANGKUT", "Porsi pendapatan tiket pengangkut lain yang kita angkut", "Revenue share of other carriers tickets we carry", "%", "TARIF", "-", "OP-E5.6")

    k("BAGIAN_NETO_CLEARING", "Porsi neto pendapatan antarpengangkut menurut laporan clearing house", "Net interline share per clearing house report", "%", "TARIF", "-", "OP-E5.6",
      "Laporan penyelesaian antarpengangkut dari lembaga kliring")
    c("CEK_ANTARPENGANGKUT", "Cek porsi neto antarpengangkut model sama dengan kliring", "Net interline share vs clearing report",
      f"{P}.PORSI_DIANGKUT_UNTUK_PENGANGKUT - {P}.PORSI_DITERIMA_DARI_PENGANGKUT - {P}.BAGIAN_NETO_CLEARING", "-", "OP-E5.6", sat="%")

    # ---------------- simpul UE per perjalanan
    f("PERJALANAN", "Perjalanan dilaksanakan dengan armada sendiri", "Trips operated by own fleet", "perjalanan", "KUANTITAS", f"JUMLAH_v(JUMLAH_c({F}VOL_SENDIRI[v,c]))", "-", "OP-E3.5; OP-E7.5")
    f("PENUMPANG_MODEL", "Penumpang terangkut menurut model", "Passengers carried per model", "penumpang", "KUANTITAS",
      bagi(f"JUMLAH_c({E}TERJUAL[{TP},c])", f"{P}.JARAK_RATA_PENUMPANG"), "-", "OP-E5.1")
    f("PDPT_TOTAL", "Pendapatan usaha seluruh kanal", "Total operating revenue", "Rp", "SUBTOTAL",
      f"JUMLAH_c({E}PDPT_NETO_KANAL[c]) + JUMLAH_c({E}PDPT_KOMP_C[c])", "-", "OP-E7.5", fsli="Analisis")
    f("HPP_TOTAL", "Beban operasi armada dan penjualan kanal", "Operating cost", "Rp", "SUBTOTAL", f"{E}IF_HPP + {F}IF_HPP", "-", "OP-E7.5", fsli="Analisis")
    f("LABA_KOTOR_PER_PERJALANAN", "Laba kotor per perjalanan", "Gross profit per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.PDPT_TOTAL - {P}.HPP_TOTAL", TRIP), "-", "OP-E7.5", ue="m")
    f("PDPT_PER_PERJALANAN", "Pendapatan per perjalanan", "Revenue per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.PDPT_TOTAL", TRIP), "-", "OP-E5.2; OP-E5.3", ue="rev")
    f("FAKTOR_MUAT", "Faktor muat: kapasitas-km terjual terhadap tersedia", "Load factor", "%", "TARIF", f"{E}OKUPANSI_TOTAL", "-", "OP-E2.6; OP-E5.1", ue="lf")
    f("PDPT_TAMBAHAN_PER_PENUMPANG", "Pendapatan tambahan per penumpang", "Ancillary revenue per passenger", "Rp/penumpang", "TARIF", bagi(f"{P}.F_TAMBAHAN", f"{P}.PENUMPANG_MODEL"), "-", "OP-E7.3", ue="anc")
    f("HPP_PER_PERJALANAN", "Beban operasi per perjalanan", "Operating cost per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.HPP_TOTAL", TRIP), "-", "OP-E7.5", ue="cost")
    f("BAHAN_BAKAR_PER_PERJALANAN", "Bahan bakar per perjalanan", "Fuel per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.F_BAHAN_BAKAR", TRIP), "-", "OP-E3.2")
    f("PRASARANA_PER_PERJALANAN", "Jasa prasarana per perjalanan", "Infrastructure fees per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.F_PRASARANA", TRIP), "-", "OP-E3.3")
    f("AWAK_PER_PERJALANAN", "Awak per perjalanan", "Crew per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.F_AWAK", TRIP), "-", "OP-E3.4")
    f("PERAWATAN_PER_PERJALANAN", "Perawatan per perjalanan", "Maintenance per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.F_PERAWATAN + {P}.F_PENYUSUTAN_PERAWATAN", TRIP), "-", "OP-E4.2; OP-E4.3")
    f("KEPEMILIKAN_PER_PERJALANAN", "Kepemilikan armada per perjalanan", "Fleet ownership per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.F_PENYUSUTAN", TRIP), "-", "OP-E6.3")
    f("DI_BAWAH_LABA_KOTOR", "Pos di bawah laba kotor: penjualan, bunga, dan kurs", "Items below gross profit", "Rp", "MEMO", f"{P}.F_KOMISI + {P}.F_BIAYA_BAYAR + {P}.F_BUNGA + {P}.F_KURS", "-", "OP-E7.5", ue="below", fsli="Analisis")
    f("PENJUALAN_PER_PERJALANAN", "Beban penjualan per perjalanan", "Selling cost per trip", "Rp/perjalanan", "TARIF", bagi(f"{P}.F_KOMISI + {P}.F_BIAYA_BAYAR", TRIP), "-", "OP-E2.2; OP-E2.4", ue="sell")
    f("BUNGA_ARMADA", "Bunga armada: pinjaman dan liabilitas sewa", "Fleet interest", "Rp", "MEMO", f"{P}.F_BUNGA", "-", "OP-E6.4", ue="int", fsli="Analisis")
    f("KURS_LINDUNG", "Selisih kurs dan lindung nilai", "FX and hedging result", "Rp", "MEMO", f"{P}.F_KURS", "-", "OP-E6.5", ue="fx", fsli="Analisis")
    f("UTILISASI_ARMADA", "Utilisasi armada", "Fleet utilisation", "%", "TARIF", f"{F}UTIL_ARMADA", "-", "OP-E1.4; OP-E4.5", ue="util")

    # ---------------- peta FSLI F1..F31
    f("F_PENUMPANG", "Pendapatan usaha penumpang", "Passenger revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_NETO[{TP},c])", "-", "OP-E5.2",
      fr="F1", ue="pax", fsli="Pendapatan usaha – penumpang")
    f("F_BARANG", "Pendapatan usaha angkutan barang, kendaraan, dan pos", "Cargo, vehicle and mail revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_NETO[{TB},c])", "-", "OP-E5.3",
      fr="F2", ue="cargo", fsli="Pendapatan usaha – angkutan barang, kendaraan, dan pos")
    f("F_KEDALUWARSA", "Pendapatan tiket tidak terpakai", "Breakage revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_LAYANAN[{QK},c])", "-", "OP-E5.4",
      fr="F3", fsli="Pendapatan usaha – tiket tidak terpakai (breakage)")
    f("F_KOMPENSASI", "Pendapatan kompensasi kewajiban layanan publik", "Public service compensation revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_KOMP_C[c])", "-", "OP-E5.5",
      fr="F4", fsli="Pendapatan usaha – kompensasi kewajiban layanan publik")
    f("F_TAMBAHAN", "Pendapatan tambahan", "Ancillary revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_LAYANAN[{QT},c])", "-", "OP-E7.3",
      fr="F5", fsli="Pendapatan usaha – pendapatan tambahan (ancillary)")
    f("F_LOYALITAS", "Pendapatan program loyalitas", "Loyalty programme revenue", "Rp", "MEMO", f"({P}.POIN_DITUKAR + {P}.POIN_KEDALUWARSA) * {P}.NILAI_WAJAR_POIN", "-", "OP-E7.2",
      fr="F6", fsli="Analisis", cat="Hanya memo: engine belum memiliki blok loyalitas yang menunda bagian harga tiket")
    f("F_BIAYA_REFUND", "Pendapatan biaya administrasi dan penalti refund", "Refund fee revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_LAYANAN[{QR},c])", "-", "OP-E7.4",
      fr="F7", fsli="Pendapatan usaha – biaya administrasi dan penalti refund")
    f("F_BAHAN_BAKAR", "Beban operasi bahan bakar armada", "Fleet fuel cost", "Rp", "SUBTOTAL", f"JUMLAH_v({F}BEBAN_BBM[v])", "-", "OP-E3.2", fr="F8", fsli="Beban operasi – bahan bakar armada")
    f("F_PRASARANA", "Beban operasi jasa prasarana", "Infrastructure fees", "Rp", "SUBTOTAL", f"JUMLAH_v({F}BEBAN_RUTE[v])", "-", "OP-E3.3", fr="F9",
      fsli="Beban operasi – jasa prasarana (bandara, pelabuhan, akses jalur)")
    f("F_AWAK", "Beban operasi awak armada", "Fleet crew cost", "Rp", "SUBTOTAL", f"JUMLAH_v({F}UPAH_ARMADA[v] + {F}BEBAN_UJ[v])", "-", "OP-E3.4", fr="F10", fsli="Beban operasi – awak armada")
    f("F_PERAWATAN", "Beban operasi perawatan dan suku cadang", "Maintenance and spares", "Rp", "SUBTOTAL", f"JUMLAH_v({F}BEBAN_SERVIS[v] + {F}BEBAN_BAHAN_AWAT[v])", "-", "OP-E4.2",
      fr="F11", fsli="Beban operasi – perawatan dan suku cadang")
    f("F_PENYUSUTAN_PERAWATAN", "Penyusutan komponen perawatan berat dan docking", "Heavy maintenance amortisation", "Rp", "SUBTOTAL", f"JUMLAH_v({F}DOCKING_AMORT[v])", "-", "OP-E4.3",
      fsli="Beban operasi – penyusutan armada")
    f("F_PENYUSUTAN", "Beban operasi penyusutan armada", "Fleet depreciation", "Rp", "SUBTOTAL",
      f"{F}POOL_PENY + JUMLAH_v({F}PENY_UNIT[v]) + JUMLAH_v({F}DOCKING_AMORT[v])", "-", "OP-E4.3; OP-E6.3", fr="F12", fsli="Beban operasi – penyusutan armada",
      cat="Penyusutan armada milik sendiri dan aset hak guna masuk lewat register aset dan penyusutan sewa lapis umum menurut porsi bersama")
    f("F_PENYISIHAN_KEMBALI", "Beban operasi penyisihan kondisi pengembalian", "Return-condition provision charge", "Rp", "SUBTOTAL", f"JUMLAH_o({E}TAMBAH_PROVISI[o])", "-", "OP-E4.4",
      fr="F13", fsli="Beban operasi – penyisihan kondisi pengembalian",
      cat="Memakai akun blok provisi engine yang bernama pemeliharaan besar; nama akun belum netral")
    f("F_KOMPENSASI_PENUMPANG", "Beban operasi kompensasi penumpang", "Passenger compensation cost", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BEBAN_DENDA[o])", "-", "OP-E3.5",
      fr="F14", fsli="Beban operasi – kompensasi penumpang")
    f("F_KOMISI", "Beban penjualan komisi agen dan kanal", "Agent and channel commission", "Rp", "SUBTOTAL", f"JUMLAH_c({P}.KOMISI_AGEN[c])", "-", "OP-E2.2",
      fr="F15", fsli="Beban penjualan – komisi agen dan kanal")
    f("F_BIAYA_BAYAR", "Beban penjualan biaya pembayaran", "Payment fees", "Rp", "SUBTOTAL", f"JUMLAH_c({P}.BIAYA_PEMBAYARAN[c])", "-", "OP-E2.4",
      fr="F16", fsli="Beban penjualan – biaya pembayaran")
    f("F_BUNGA", "Beban bunga dan keuangan armada", "Fleet interest and finance cost", "Rp", "SUBTOTAL", "JUMLAH_f(L1.12.BUNGA[f]) + JUMLAH_l(L1.12.BUNGA_SEWA[l])", "-", "OP-E6.4",
      fr="F17", fsli="Beban bunga dan keuangan")
    f("F_KURS", "Keuntungan (kerugian) selisih kurs dan derivatif", "FX and derivative gain (loss)", "Rp", "SUBTOTAL", "L1.12.SELISIH_KURS + L1.12.DERIVATIF_LR", "-", "OP-E6.5",
      fr="F18", fsli="Keuntungan (kerugian) selisih kurs dan derivatif")
    f("F_UANG_MUKA_TIKET", "Pendapatan penumpang diterima di muka", "Passenger revenue received in advance", "Rp", "SUBTOTAL", f"JUMLAH_c({E}SALDO_MUKA[c])", "-", "OP-E2.3; OP-E5.2; OP-E7.4",
      fr="F19", fsli="Pendapatan penumpang diterima di muka")
    f("F_PUNGUTAN", "Utang pungutan dan iuran wajib penumpang", "Passenger levies payable", "Rp", "SUBTOTAL", f"JUMLAH_c({E}SALDO_PUNGUT[c])", "-", "OP-E2.5", fr="F20", fsli="Utang pungutan dan iuran wajib penumpang")
    f("F_LIAB_LOYALITAS", "Liabilitas program loyalitas", "Loyalty programme liability", "Rp", "MEMO", f"{P}.POIN_BEREDAR_MODEL * {P}.NILAI_WAJAR_POIN", "-", "OP-E7.1; OP-E7.2",
      fr="F21", fsli="Analisis", cat="Hanya memo dari poin beredar dikali nilai wajar; belum ada blok loyalitas di engine")
    f("F_PIUT_SUBSIDI", "Piutang subsidi dari pemerintah", "Government subsidy receivable", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PIUT_KOMP[o])", "-", "OP-E5.5", fr="F22", fsli="Piutang subsidi dari pemerintah")
    f("F_ANTARPENGANGKUT", "Piutang (utang) antarpengangkut", "Interline receivable (payable)", "Rp", "MEMO",
      f"({P}.PORSI_DIANGKUT_UNTUK_PENGANGKUT - {P}.PORSI_DITERIMA_DARI_PENGANGKUT) * {P}.F_PENUMPANG", "-", "OP-E5.6", fr="F23", fsli="Analisis",
      cat="Hanya memo arus bulan ini; penyelesaian antarpengangkut belum memiliki blok dan saldo di engine")
    f("F_ROU", "Aset hak guna armada", "Fleet right-of-use assets", "Rp", "SUBTOTAL", "JUMLAH_l(L1.12.ROU[l])", "-", "OP-E6.2", fr="F24", fsli="Aset hak guna armada")
    f("F_LIAB_SEWA", "Liabilitas sewa", "Lease liabilities", "Rp", "SUBTOTAL", "JUMLAH_l(L1.12.LIAB_SEWA[l])", "-", "OP-E6.2; OP-E6.6", fr="F25", fsli="Liabilitas sewa",
      cat="Porsi valas liabilitas sewa diisi di L1.12.PORSI_VALAS_SEWA lapis umum dan direvaluasi di sana")
    f("F_KOMPONEN_BERAT", "Aset tetap komponen perawatan berat dan docking", "Capitalised heavy maintenance components", "Rp", "SUBTOTAL", f"JUMLAH_v({F}DOCKING_SALDO[v])", "-", "OP-E4.3",
      fr="F26", fsli="Aset tetap – komponen perawatan berat dan docking")
    f("F_PROVISI_KEMBALI", "Provisi kondisi pengembalian armada", "Return-condition provision", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PROVISI[o])", "-", "OP-E4.4",
      fr="F27", fsli="Provisi kondisi pengembalian armada")
    f("F_DEPOSIT_PERAWATAN", "Deposit perawatan dibayar ke lessor", "Maintenance deposit paid to lessor", "Rp", "SUBTOTAL", f"{P}.PORSI_DEPOSIT_PERAWATAN * L1.14.UM_PEMASOK", "-", "OP-E4.4",
      fr="F28", fsli="Deposit perawatan dibayar ke lessor", cat="Aset yang dapat diklaim saat perawatan, bukan cadangan pengurang beban")
    f("F_UM_PEMBELIAN", "Uang muka pembelian armada", "Fleet purchase advances", "Rp", "SUBTOTAL", f"{P}.PORSI_UM_PEMBELIAN * L1.14.UM_PEMASOK", "-", "OP-E6.1", fr="F29", fsli="Uang muka pembelian armada")
    f("F_DEPOSIT_SEWA", "Deposit sewa armada", "Fleet lease deposits", "Rp", "SUBTOTAL", f"{P}.PORSI_DEPOSIT_SEWA * L1.14.UM_PEMASOK", "-", "OP-E6.1", fr="F30", fsli="Deposit sewa armada")
    f("F_PINJAMAN", "Utang pinjaman bank", "Bank borrowings", "Rp", "SUBTOTAL", "JUMLAH_f(L1.12.PINJAMAN[f])", "-", "OP-E6.6", fr="F31", fsli="Utang pinjaman bank")

    # ---------------- aktual dan cek T1..T7
    k("PDPT_PENUMPANG_GL", "Pendapatan penumpang menurut buku besar", "Passenger revenue per general ledger", "Rp", "ARUS", "-", "OP-E5.2", "Saldo akun pendapatan penumpang di buku besar",
      akun="PENJUALAN", fsli="Pendapatan usaha")
    c("CEK_PDPT_PENUMPANG_GL", "Cek pendapatan penumpang model sama dengan buku besar", "Passenger revenue vs general ledger", f"{P}.F_PENUMPANG - {P}.PDPT_PENUMPANG_GL", "-", "OP-E5.2", tie="T1",
      cat="Selisih dijelaskan oleh potongan dan tiket kedaluwarsa yang diakui terpisah")
    k("BAHAN_BAKAR_PEMASOK", "Pembelian bahan bakar menurut tagihan pemasok", "Fuel purchases per supplier invoices", "satuan", "KUANTITAS", "-", "OP-E3.2", "Tagihan pemasok bahan bakar atau energi traksi")
    c("CEK_BAHAN_BAKAR", "Cek bahan bakar model sama dengan tagihan pemasok", "Modelled fuel vs supplier invoices", f"{F}BELI_UNIT[{BB}] - {P}.BAHAN_BAKAR_PEMASOK", "-", "OP-E3.2", tie="T2", sat="satuan",
      cat="Selisih dijelaskan oleh perubahan stok dan lindung nilai bahan bakar")
    k("PENUMPANG_BOARDING", "Penumpang menurut sistem boarding atau pemindai", "Passengers per boarding system", "penumpang", "KUANTITAS", "-", "OP-E5.1", "Manifest boarding dan pemindai tiket")
    c("CEK_PENUMPANG_BOARDING", "Cek penumpang boarding sama dengan tiket diakui", "Boarded passengers vs tickets recognised", f"{P}.PENUMPANG_BOARDING - {P}.PENUMPANG_MODEL", "-", "OP-E5.1", tie="T3", sat="penumpang",
      cat="Selisih berarti tiket no-show diakui atau penumpang tanpa tiket tercatat")
    k("KOMPENSASI_PEMERINTAH", "Kompensasi menurut berita acara verifikasi pemerintah", "Compensation per government verification", "Rp", "ARUS", "-", "OP-E5.5",
      "Berita acara verifikasi dan pembayaran dari pemerintah", akun="K17_PDPT_KOMPENSASI", fsli="Pendapatan usaha – kompensasi dan subsidi")
    c("CEK_KOMPENSASI_PEMERINTAH", "Cek kompensasi model sama dengan penetapan pemerintah", "Compensation vs government determination", f"{P}.F_KOMPENSASI - {P}.KOMPENSASI_PEMERINTAH", "-", "OP-E5.5", tie="T4",
      cat="Selisih dijelaskan oleh unit layanan yang belum diverifikasi")
    k("LIAB_SEWA_LESSOR", "Saldo liabilitas sewa menurut konfirmasi lessor", "Lease liability per lessor confirmation", "Rp", "SALDO", "-", "OP-E6.2; OP-E6.6",
      "Konfirmasi saldo atau jadwal pembayaran lessor", akun="LIAB_SEWA", fsli="Liabilitas sewa")
    c("CEK_LIAB_SEWA", "Cek liabilitas sewa model sama dengan konfirmasi lessor", "Lease liability vs lessor confirmation", f"{P}.F_LIAB_SEWA - {P}.LIAB_SEWA_LESSOR", "-", "OP-E6.2; OP-E6.6", tie="T5",
      cat="Selisih dijelaskan oleh revaluasi valas dan pembayaran yang belum dikonfirmasi")
    k("UM_TIKET_GL", "Saldo pendapatan diterima di muka menurut buku besar", "Advance ticket balance per general ledger", "Rp", "SALDO", "-", "OP-E7.5", "Saldo akun pendapatan penumpang diterima di muka",
      akun="UM_JUAL", fsli="Uang muka pelanggan")
    c("CEK_UM_TIKET", "Cek roll-forward pendapatan diterima di muka sama dengan buku besar", "Advance ticket roll-forward vs ledger", f"{P}.F_UANG_MUKA_TIKET - {P}.UM_TIKET_GL", "-", "OP-E2.3; OP-E5.2; OP-E5.7", tie="T6",
      cat="Saldo awal ditambah penjualan dikurangi tiket terpakai, refund, dan kedaluwarsa")
    k("LIAB_POIN_GL", "Saldo liabilitas loyalitas menurut buku besar", "Loyalty liability per general ledger", "Rp", "SALDO", "-", "OP-E7.1; OP-E7.2",
      "Saldo akun liabilitas poin loyalitas", akun="K16_LIAB_POIN", fsli="Liabilitas program loyalitas")
    c("CEK_LIAB_POIN", "Cek poin beredar dikali nilai wajar sama dengan liabilitas buku besar", "Outstanding points value vs ledger", f"{P}.F_LIAB_LOYALITAS - {P}.LIAB_POIN_GL", "-", "OP-E7.1; OP-E7.2", tie="T7")
    c("CEK_JADWAL_KAPASITAS", "Cek jadwal tidak melebihi kapasitas terpasang", "Schedule within installed capacity",
      f"MIN(L1.0.NOL, JUMLAH_t({E}KAP_BULAN[t]) - JUMLAH_v(JUMLAH_c({F}VOL_SENDIRI[v,c] * {F}KAP_MUATAN[v] * {F}JARAK_LAYANAN[v,c])))", "-", "OP-E1.4; OP-E1.6", sat="kapasitas-km",
      cat="Negatif berarti perjalanan dijadwalkan melebihi kapasitas-km di engine kapasitas")
    c("CEK_E6_TANPA_PENDAPATAN", "Penjaga: armada tidak memiliki pendapatan", "Guard: fleet carries no revenue",
      f"JUMLAH_c({F}IF_PDPT_NETO[c]) + JUMLAH_v(JUMLAH_c({F}PDPT_KOTOR[v,c]))", "-", "OP-E3.1", cat="Pendapatan semua kanal milik engine kapasitas; angka tidak boleh muncul di armada")

    NONKEU = {
        "OP-E1.3": "pengajuan izin rute, slot, dan alokasi jalur adalah proses regulator tanpa jurnal; biaya izin masuk lewat izin dan kelaikan",
        "OP-E1.6": "penetapan jadwal akhir adalah keputusan; hasilnya adalah perjalanan terjadwal",
        "OP-E2.6": "rekap faktor muat sementara adalah laporan manajemen; faktor muat hasil dihitung dari kapasitas-km",
        "OP-E3.1": "rencana perjalanan adalah perencanaan operasi; kebutuhan bahan bakar dan awak mengalir lewat perjalanan terjadwal",
    }
    BELUM = {
        "OP-E5.6": "penyelesaian antarpengangkut belum memiliki blok engine; hanya memo arus bulan ini",
        "OP-E7.1": "poin loyalitas belum memiliki blok engine yang menunda bagian harga tiket; hanya memo",
        "OP-E7.2": "pendapatan loyalitas belum memiliki blok engine; hanya memo dari poin ditukar dan kedaluwarsa",
    }
    return X, NONKEU, BELUM


# ===================================================================================================
# PRD-77 pembangkit listrik (E5 pemilik pendapatan kapasitas dan energi dengan blok konsesi; E3 hanya biaya pembangkitan)
# ===================================================================================================
def paket_77():
    X = Paket("PRD-77", "L3.PRD77", "L2.E5."); P, E, G = X.P, X.E, "L2.E3."
    d, a, f, k, c = X.d, X.a, X.f, X.k, X.c
    TK, TE = "t=kapasitas kontrak tersedia", "t=energi neto terkirim"
    CP, CK = "c=pembeli tunggal tenaga listrik", "c=konstruksi pembangkit"
    OA = "o=perjanjian jual beli tenaga listrik"
    BB, BK = "m=bahan bakar utama", "m=bahan kimia dan penolong"
    KWH = f"{P}.KWH_JUAL"
    OJ = f"{P}.PORSI_JAMINAN[{OA}]"

    # ---------------- dimensi
    d("UNIT_TIPE", "Jenis kapasitas yang dijual", "Capacity types sold", "t", E + "UNIT_TIPE", "PR-E1.1", "kapasitas kontrak tersedia; energi neto terkirim")
    d("KANAL_E5", "Kanal pendapatan", "Revenue channels", "c", E + "KANAL", "PR-E1.1", "pembeli tunggal tenaga listrik; konstruksi pembangkit")
    d("KANAL_E3", "Kanal pendapatan di engine pembangkitan", "Revenue channels in generation engine", "c", G + "KANAL", "PR-E1.1", "pembeli tunggal tenaga listrik; konstruksi pembangkit")
    d("KONSESI", "Perjanjian jual beli tenaga listrik", "Power purchase agreements", "o", E + "KONSESI", "PR-E4.1", "perjanjian jual beli tenaga listrik")
    d("PRODUK", "Produk pembangkitan", "Generation products", "p", G + "PRODUK", "PR-E3.2", "listrik neto terkirim")
    d("STASIUN", "Tahap pembangkitan", "Generation stages", "s", G + "STASIUN", "PR-E3.1", "unit pembangkit")
    d("BAHAN", "Bahan bakar dan bahan penolong", "Fuel and auxiliary materials", "m", G + "BAHAN", "PR-E2.1", "bahan bakar utama; bahan kimia dan penolong")

    # ---------------- E1 perjanjian, tarif, tanggal operasi komersial
    a("KAP_KONTRAK_TERBUKTI", "Kapasitas kontrak terbukti pada uji penerimaan", "Proven contract capacity", "MW", "KUANTITAS", "-", "PR-E1.1; PR-E1.2", masuk=E + f"UNIT_FISIK[{TK}]",
      cat="Sebelum tanggal operasi komersial kapasitas ini dikosongkan sehingga tidak ada pendapatan kapasitas")
    a("KAP_NETO_TERPASANG", "Kapasitas neto terpasang untuk penyerahan energi", "Net installed capacity", "kW", "KUANTITAS", "-", "PR-E1.1", masuk=E + f"UNIT_FISIK[{TE}]")
    a("JAM_PER_HARI", "Jam penyerahan per hari menurut perjanjian", "Delivery hours per day", "jam/hari", "TARIF", "t", "PR-E1.1", masuk=E + "PUTARAN[t]")
    a("UTIL_NORMAL", "Faktor kapasitas normal", "Normal capacity factor", "%", "TARIF", "-", "PR-E3.6", masuk=E + "OKUPANSI_NORMAL")
    a("TARIF_KAPASITAS_DASAR", "Tarif kapasitas dasar per MW-jam menurut perjanjian", "Base capacity rate per MW-hour", "Rp/MW-jam", "TARIF", "c", "PR-E1.1",
      cat="Komponen pemulihan modal dan operasi tetap; mata uang kontrak dolar adalah batas templat rupiah")
    a("TARIF_ENERGI_DASAR", "Tarif energi dasar per kWh menurut perjanjian", "Base energy rate per kWh", "Rp/kWh", "TARIF", "c", "PR-E1.1; PR-E1.6", ue="te",
      cat="Komponen bahan bakar dan operasi variabel")
    a("ESKALASI_TARIF", "Kenaikan indeks tarif periode ini menurut formula", "Tariff index step by formula", "%", "TARIF", "-", "PR-E1.1; PR-E1.4",
      cat="Formula indeks inflasi dan kurs; selisih tarif periode berjalan ditampilkan sebagai penyesuaian")
    a("PORSI_BAHAN_BAKAR_TARIF", "Porsi komponen bahan bakar dalam tarif energi", "Fuel component share of energy rate", "%", "TARIF", "-", "PR-E1.5",
      cat="Pihak penanggung risiko bahan bakar; bila bahan bakar diteruskan penuh kenaikan harga ikut tarif")
    a("ESKALASI_BAHAN_BAKAR", "Kenaikan indeks bahan bakar periode ini", "Fuel index step", "%", "TARIF", "-", "PR-E1.5")
    f("IDX_TARIF", "Indeks kumulatif tarif kapasitas", "Cumulative capacity tariff index", "indeks", "TARIF", f"INDEKS_KUMULATIF({P}.ESKALASI_TARIF)", "-", "PR-E1.4")
    f("IDX_ENERGI", "Indeks kumulatif tarif energi dengan komponen bahan bakar", "Cumulative energy tariff index", "indeks", "TARIF",
      f"(L1.0.SATU - {P}.PORSI_BAHAN_BAKAR_TARIF) * INDEKS_KUMULATIF({P}.ESKALASI_TARIF) + {P}.PORSI_BAHAN_BAKAR_TARIF * INDEKS_KUMULATIF({P}.ESKALASI_BAHAN_BAKAR)", "-", "PR-E1.4; PR-E1.5")
    f("TARIF_KAPASITAS_EFEKTIF", "Tarif kapasitas efektif bagian pendapatan", "Effective capacity rate revenue part", "Rp/MW-jam", "TARIF",
      f"{P}.TARIF_KAPASITAS_DASAR[c] * {P}.IDX_TARIF * (L1.0.SATU - {OJ})", "c", "PR-E1.1; PR-E1.4", masuk=E + f"TARIF[{TK},c]",
      cat="Bagian dijamin pembeli memenuhi investasi dan menjadi penerimaan atas aset keuangan, bukan pendapatan")
    f("TARIF_ENERGI_EFEKTIF", "Tarif energi efektif", "Effective energy rate", "Rp/kWh", "TARIF", f"{P}.TARIF_ENERGI_DASAR[c] * {P}.IDX_ENERGI", "c", "PR-E1.4; PR-E1.5", masuk=E + f"TARIF[{TE},c]")
    a("TOP_KWH_MINIMUM", "Minimum energi ambil-atau-bayar periode ini", "Take-or-pay minimum energy", "kWh", "KUANTITAS", "c", "PR-E1.1; PR-E6.5", masuk=E + f"MIN_TAGIH[{TE},c]",
      cat="Selisih minimum terhadap energi aktual ditagih sebagai kompensasi bila hak tagih pasti")
    a("DENDA_KETERSEDIAAN_PCT", "Potongan kapasitas karena ketersediaan di bawah perjanjian", "Capacity deduction for availability shortfall", "%", "TARIF", "c", "PR-E3.5", masuk=E + f"DISKON_PCT[{TK},c]", ue="dn")
    a("SENGKETA_PCT", "Porsi tagihan disengketakan pembeli", "Share of billing disputed by buyer", "%", "TARIF", "t,c", "PR-E5.4", masuk=E + "KLAIM_PCT[t,c]",
      cat="Hanya bagian yang sangat mungkin tidak berbalik tidak diakui")
    a("HARI_BELUM_BERNOTA", "Hari energi terkirim setelah tanggal baca belum bernota", "Days delivered after meter read not invoiced", "hari", "KUANTITAS", "c", "PR-E6.3", masuk=E + "HARI_BELUM_TAGIH[c]")

    # ---------------- permintaan, kapasitas, tutup overhaul
    f("PERMINTAAN_KAPASITAS", "Permintaan kapasitas kontrak dalam MW-jam bulan ini", "Contract capacity demand MW-hours", "MW-jam", "KUANTITAS",
      f"{P}.KAP_KONTRAK_TERBUKTI * L1.1.HARI_KAL * {P}.JAM_PER_HARI[{TK}]", "c", "PR-E1.2; PR-E1.1", masuk=E + f"PERMINTAAN[{TK},c]")
    a("KWH_DIMINTA", "Energi neto diminta pembeli menurut dispatch", "Net energy dispatched", "kWh", "KUANTITAS", "p,c", "PR-E3.1; PR-E3.2", masuk=G + "VOL_JUAL[p,c]",
      cat="Menjadi dasar produksi engine pembangkitan dan penyerahan di engine kapasitas")
    f("PERMINTAAN_ENERGI", "Permintaan energi dalam kWh bulan ini", "Energy demand kWh", "kWh", "KUANTITAS", f"JUMLAH_p({P}.KWH_DIMINTA[p,c])", "c", "PR-E3.1", masuk=E + f"PERMINTAAN[{TE},c]")
    a("MW_TUTUP_OVERHAUL", "Kapasitas keluar karena overhaul atau gangguan", "Capacity out for overhaul or outage", "unit", "KUANTITAS", "t", "PR-E7.1", masuk=E + "UNIT_TUTUP[t]")
    a("HARI_HENTI_OVERHAUL", "Hari henti overhaul terjadwal bulan ini", "Scheduled overhaul days", "hari", "KUANTITAS", "t", "PR-E7.1", masuk=E + "HARI_TUTUP[t]", ue="av")
    a("PORSI_BERSAMA_E5", "Porsi biaya bersama dipikul penagihan dan pengelolaan perjanjian", "Shared cost share borne by billing and contract management", "%", "TARIF", "-", "PR-E5.2", masuk=E + "PORSI_BERSAMA",
      cat="Jumlah porsi penagihan dan pembangkitan harus utuh (L1.9.CEK_SDM_BERSAMA)")
    a("PORSI_BERSAMA_E3", "Porsi biaya bersama dipikul pembangkitan", "Shared cost share borne by generation", "%", "TARIF", "-", "PR-E3.1", masuk=G + "PORSI_BERSAMA",
      cat="Basis jam operator dan nilai aset pembangkit; penyusutan aset pembangkit lewat register aset tetap lapis umum")

    # ---------------- E4 blok konsesi: model akuntansi, konstruksi, piutang atau hak
    a("MODE_AKUNTANSI", "Model akuntansi perjanjian", "Agreement accounting model", "teks", "TEKS", "o", "PR-E4.1", masuk=E + "MODE_KONSESI",
      cat="ASET_KEUANGAN, ASET_TAKBERWUJUD, atau CAMPURAN; perjanjian yang mengandung sewa atau konsesi jasa menurut penilaian standar; hanya penanda cek mode")
    a("PORSI_JAMINAN", "Porsi nilai konstruksi yang dijamin pembayaran kapasitas pembeli", "Share of construction value guaranteed by buyer capacity payments", "%", "TARIF", "o", "PR-E4.1; PR-E4.4",
      masuk=E + "PORSI_DIJAMIN", cat="Kosong berarti aset takberwujud dan penuh berarti aset keuangan; di antaranya campuran")
    a("BIAYA_KONSTRUKSI_EPC", "Biaya konstruksi menurut sertifikat kemajuan kontraktor", "Construction cost per contractor progress certificate", "Rp", "MEMO", "o", "PR-E4.2", masuk=E + "BIAYA_KONSTRUKSI")
    a("MARGIN_KONSTRUKSI", "Margin konstruksi atas biaya", "Construction margin on cost", "%", "TARIF", "o", "PR-E4.2", masuk=E + "MARGIN_KONSTRUKSI")
    a("PORSI_KANAL_KONSTRUKSI", "Porsi pendapatan konstruksi per kanal", "Construction revenue share by channel", "%", "TARIF", "c", "PR-E4.2", masuk=E + "PORSI_KANAL_KONSTR",
      cat="Isi seluruhnya pada kanal konstruksi pembangkit")
    a("HARI_UTANG_KONTRAKTOR", "Hari utang kontraktor konstruksi", "Contractor payable days", "hari", "KUANTITAS", "-", "PR-E4.2", masuk=E + "HARI_BAYAR_KONTRAKTOR")
    a("TARIF_BUNGA_KAPITAL", "Tingkat kapitalisasi bunga selama pembangunan", "Interest capitalisation rate during construction", "%", "TARIF", "o", "PR-E4.2", masuk=E + "TARIF_KAPITAL", ue="kt")
    a("PORSI_ENERGI_PERJANJIAN", "Porsi energi milik perjanjian", "Share of energy belonging to the agreement", "%", "TARIF", "o", "PR-E4.5", masuk=E + "PORSI_LALIN")
    a("SISA_ENERGI_PROYEKSI", "Sisa energi proyeksi sepanjang masa perjanjian", "Remaining projected energy over agreement term", "kWh", "KUANTITAS", "o", "PR-E4.5", masuk=E + "SISA_LALIN",
      cat="Dasar amortisasi hak menurut pola pemakaian; kosong berarti belum beroperasi")
    a("PORSI_GARIS_LURUS_HAK", "Porsi hak diamortisasi garis lurus atas sisa masa perjanjian", "Share of right amortised straight line", "%", "TARIF", "o", "PR-E4.5", masuk=E + "PORSI_GARIS_LURUS",
      cat="Kosong berarti amortisasi hak menurut pola energi; penuh berarti garis lurus atas sisa bulan; di antaranya campuran")
    a("SISA_BULAN_PERJANJIAN", "Sisa bulan masa perjanjian termasuk bulan ini", "Remaining agreement months", "bulan", "KUANTITAS", "o", "PR-E4.4; PR-E4.6", masuk=E + "SISA_BULAN")
    a("SUKU_BUNGA_IMPLISIT", "Suku bunga implisit piutang sewa atau aset keuangan", "Implicit interest rate of receivable", "%", "TARIF", "o", "PR-E4.4", masuk=E + "TARIF_EFEKTIF")
    f("PENERIMAAN_KAPASITAS_DIJAMIN", "Penerimaan kapasitas bagian dijamin atas aset keuangan", "Guaranteed capacity receipts against financial asset", "Rp", "SUBTOTAL",
      f"{OJ} * {P}.TARIF_KAPASITAS_DASAR[{CP}] * {P}.IDX_TARIF * JUMLAH_c({E}TAGIH[{TK},c])", "o", "PR-E4.4; PR-E6.2", masuk=E + "TERIMA_KETERSEDIAAN[o]", fsli="Antarmuka",
      cat="Pada model aset keuangan atau sewa pembiayaan pembayaran kapasitas tetap mengurangi piutang dan menambah bunga efektif, bukan pendapatan kapasitas")
    a("ECL_PCT", "Probabilitas gagal dikali kerugian bila gagal atas eksposur", "Expected credit loss rate on exposure", "%", "TARIF", "-", "PR-E4.6")

    # ---------------- E2, E3 pembangkitan dan bahan bakar
    a("LINI_UNIT", "Jumlah unit pembangkit", "Generating units", "unit", "KUANTITAS", "s", "PR-E3.1", masuk=G + "LINI[s]")
    a("KAP_JAM_UNIT", "Kapasitas masuk per jam per unit dalam kWh bruto", "Gross input capacity per unit hour", "kWh/jam", "TARIF", "s", "PR-E3.1", masuk=G + "KAP_JAM[s]")
    a("JAM_SHIFT_OPS", "Jam efektif per shift operasi", "Effective hours per shift", "jam", "KUANTITAS", "s", "PR-E3.1", masuk=G + "JAM_SHIFT[s]")
    a("SHIFT_OPS", "Shift operasi per hari", "Shifts per day", "shift", "KUANTITAS", "s", "PR-E3.1", masuk=G + "SHIFT[s]")
    a("HENTI_PAKSA_PCT", "Porsi waktu henti paksa", "Forced outage share", "%", "TARIF", "s", "PR-E3.3; PR-E3.5")
    f("HENTI_TOTAL_PCT", "Porsi waktu henti total: overhaul terjadwal dan henti paksa", "Total downtime share", "%", "TARIF",
      bagi(f"JUMLAH_t({P}.HARI_HENTI_OVERHAUL[t])", "L1.1.HARI_KAL") + f" + {P}.HENTI_PAKSA_PCT[s]", "s", "PR-E7.1; PR-E3.3", masuk=G + "HENTI_PCT[s]",
      cat="Hari henti overhaul dijumlahkan dari semua jenis kapasitas; isi hari henti hanya pada jenis kapasitas kontrak bila unit sama")
    a("PEMAKAIAN_SENDIRI_PCT", "Pemakaian sendiri terhadap kWh bruto", "Own use share of gross kWh", "%", "TARIF", "p,s", "PR-E3.2")
    f("REND_NETO", "Rendemen neto: kWh neto terhadap kWh bruto", "Net yield of gross kWh", "%", "TARIF", f"L1.0.SATU - {P}.PEMAKAIAN_SENDIRI_PCT[p,s]", "p,s", "PR-E3.2", masuk=G + "REND_PCT[p,s]")
    a("HEAT_RATE_BRUTO", "Heat rate: bahan bakar per kWh bruto", "Heat rate per gross kWh", "MMBtu/kWh", "TARIF", "p", "PR-E3.3", masuk=G + f"RESEP_MASUK[p,{BB}]", sifat="VAR", ue="hr",
      cat="Dari hasil uji kinerja atau nilai perjanjian")
    a("PAKAI_PENOLONG", "Bahan kimia dan penolong per kWh bruto", "Auxiliary use per gross kWh", "satuan/kWh", "TARIF", "p", "PR-E3.3", masuk=G + f"RESEP_MASUK[p,{BK}]", sifat="VAR")
    a("ORANG_PER_UNIT_SHIFT", "Operator per unit per shift", "Operators per unit per shift", "orang", "KUANTITAS", "s", "PR-E3.1", masuk=G + "ORANG_PER_LINI[s]")
    a("BASIS_UPAH_PEMBANGKIT", "Basis upah operator", "Operator wage basis", "teks", "TEKS", "s", "PR-E3.1", masuk=G + "BASIS_UPAH[s]")
    a("JAM_MESIN_PER_KWH", "Jam mesin per kWh bruto", "Machine hours per gross kWh", "jam/kWh", "TARIF", "p,s", "PR-E3.3", masuk=G + "JAM_MESIN_UNIT[p,s]")
    a("HARGA_KONTRAK_BAHAN", "Harga kontrak bahan bakar dan bahan penolong", "Contract price of fuel and materials", "Rp/satuan", "TARIF", "m", "PR-E2.2")
    a("POTONGAN_MUTU_PCT", "Potongan harga karena mutu di bawah spesifikasi", "Price deduction for quality shortfall", "%", "TARIF", "m", "PR-E2.5",
      cat="Potongan mengurangi nilai persediaan, bukan langsung beban pokok")
    f("HARGA_BAHAN_EFEKTIF", "Harga bahan setelah potongan mutu", "Material price after quality deduction", "Rp/satuan", "TARIF",
      f"{P}.HARGA_KONTRAK_BAHAN[m] * (L1.0.SATU - {P}.POTONGAN_MUTU_PCT[m])", "m", "PR-E2.2; PR-E2.5", masuk=G + "HARGA_LOKAL[m]", ue="fp")
    a("HARI_STOK_BAHAN", "Hari stok bahan bakar dan bahan penolong", "Fuel and material stock days", "hari", "KUANTITAS", "m", "PR-E2.1; PR-E2.3", masuk=G + "DIO_BAHAN[m]")
    a("SUSUT_OPNAME_PCT", "Selisih pemakaian atau susut opname terhadap standar", "Stock-take shrinkage against standard", "%", "TARIF", "m", "PR-E2.6", masuk=G + "SELISIH_PAKAI[m]", ue="fs")
    a("KAP_NORMAL_PEMBANGKIT", "Faktor kapasitas normal pembangkit", "Normal generation capacity factor", "%", "TARIF", "-", "PR-E3.6", masuk=G + "KAP_NORMAL")
    a("MIN_BELI_BAHAN_BAKAR", "Pembelian minimum ambil-atau-bayar bahan bakar", "Fuel take-or-pay minimum purchase", "satuan", "KUANTITAS", "-", "PR-E2.1; PR-E2.2")
    f("TOP_BAHAN_BAKAR", "Kekurangan ambil-atau-bayar bahan bakar bulan ini", "Fuel take-or-pay shortfall", "Rp", "SUBTOTAL",
      f"MAKS(L1.0.NOL, {P}.MIN_BELI_BAHAN_BAKAR - {G}BELI_UNIT[{BB}]) * {G}HARGA_BAHAN[{BB}]", "-", "PR-E2.2", masuk=G + "BEBAN_ROYALTI", fsli="Antarmuka",
      cat="Memakai slot beban royalti engine; kekurangan dibayar dibebankan, hak mengambil kembali pada periode berikut belum dimodelkan")
    a("HARI_BAYAR_TOP", "Hari antara kekurangan ambil-atau-bayar dan pembayaran", "Days to pay take-or-pay shortfall", "hari", "KUANTITAS", "-", "PR-E2.2", masuk=G + "HARI_BAYAR_ROYALTI")

    # ---------------- E7 pemeliharaan, komponen, provisi pembongkaran
    a("PEML_MESIN_KONTRAK", "Kontrak pemeliharaan jangka panjang dan pemeliharaan rutin per bulan", "Long-term maintenance contract and routine upkeep", "Rp", "MEMO", "-", "PR-E7.2", masuk=G + "POOL_PEML_MESIN_DASAR", sifat="SEMI",
      cat="Biaya tetap bulanan kontrak ditambah biaya variabel menurut jam mesin; penggantian komponen utama dikapitalisasi terpisah", ue="om")
    a("PEML_BANGUNAN", "Pemeliharaan bangunan dan area pembangkit", "Plant building and area upkeep", "Rp", "MEMO", "-", "PR-E7.2", masuk=G + "POOL_PEML_BANG_DASAR", sifat="TETAP")
    a("AIR_UTILITAS", "Air dan utilitas pembangkit", "Plant water and utilities", "Rp", "MEMO", "-", "PR-E3.1", masuk=G + "POOL_AIR_DASAR", sifat="SEMI")
    a("KEAMANAN_PEMBANGKIT", "Keamanan dan rumah tangga pembangkit", "Plant security and housekeeping", "Rp", "MEMO", "-", "PR-E3.1", masuk=G + "POOL_RT_PABRIK_DASAR", sifat="TETAP")
    a("PEMANTAUAN_EMISI", "Pemantauan emisi dan laboratorium", "Emission monitoring and laboratory", "Rp", "MEMO", "-", "PR-E3.3", masuk=G + "POOL_MUTU_DASAR", sifat="TETAP")
    a("ASURANSI_PEMBANGKIT", "Asuransi seluruh risiko pembangkit", "Plant all-risk insurance", "Rp", "MEMO", "-", "PR-E7.6", masuk=G + "POOL_ASURANSI_PABRIK_DASAR", sifat="TETAP")
    a("KOMPONEN_UTAMA_DIGANTI", "Biaya penggantian komponen utama dikapitalisasi", "Major component replacement capitalised", "Rp", "MEMO", "-", "PR-E7.3", masuk=G + "CAPEX_ASET_LAIN")
    a("SISA_UMUR_KOMPONEN", "Sisa umur manfaat komponen yang dikapitalisasi", "Remaining life of capitalised components", "bulan", "KUANTITAS", "-", "PR-E7.3")
    a("PENGHAPUSAN_KOMPONEN", "Nilai tercatat komponen lama dihapus", "Carrying amount of replaced components", "Rp", "MEMO", "-", "PR-E7.3", ue="pg")
    f("DEPLESI_KOMPONEN", "Penyusutan dan penghapusan komponen utama", "Component depreciation and write-off", "Rp", "SUBTOTAL",
      bagi(f"AWAL({G}SALDO_ASET_LAIN)", f"{P}.SISA_UMUR_KOMPONEN") + f" + {P}.PENGHAPUSAN_KOMPONEN", "-", "PR-E7.3; PR-E7.6", masuk=G + "DEPLESI_ASET_LAIN", fsli="Antarmuka")
    a("ESTIMASI_BONGKAR_NK", "Estimasi biaya pembongkaran dalam nilai kini", "Present value of decommissioning estimate", "Rp", "MEMO", "-", "PR-E7.4; PR-E7.5; PR-E7.6")
    a("SISA_BULAN_UMUR_PEMBANGKIT", "Sisa bulan umur manfaat pembangkit", "Remaining plant life months", "bulan", "KUANTITAS", "-", "PR-E7.5; PR-E7.6")
    a("DISKONTO_BONGKAR", "Tingkat diskonto provisi pembongkaran", "Decommissioning discount rate", "%", "TARIF", "-", "PR-E7.6")
    f("PROVISI_BONGKAR_BULAN", "Penambahan provisi pembongkaran bulan ini", "Decommissioning provision charge", "Rp", "SUBTOTAL",
      bagi(f"MAKS(L1.0.NOL, {P}.ESTIMASI_BONGKAR_NK - AWAL({G}SALDO_PROVISI_LAIN))", f"{P}.SISA_BULAN_UMUR_PEMBANGKIT"), "-", "PR-E7.5; PR-E7.6", masuk=G + "BEBAN_PROVISI", fsli="Antarmuka",
      cat="Menurut standar perubahan estimasi masuk nilai tercatat aset; di engine dibebankan merata ke beban pokok sepanjang sisa umur sehingga berbeda dari standar")
    f("AKRESI_BONGKAR_BULAN", "Pelepasan diskonto provisi pembongkaran bulan ini", "Decommissioning provision accretion", "Rp", "SUBTOTAL",
      f"AWAL({G}SALDO_PROVISI_LAIN) * {P}.DISKONTO_BONGKAR / L1.0.BULAN_PER_TAHUN", "-", "PR-E7.6", masuk=G + "AKRESI_LAIN", fsli="Antarmuka")
    a("BONGKAR_DIBAYAR", "Pekerjaan pembongkaran dibayar", "Decommissioning work paid", "Rp", "MEMO", "-", "PR-E7.6", masuk=G + "REALISASI_PROVISI")

    # ---------------- simpul UE per kWh
    f("KWH_JUAL", "kWh neto terjual", "Net kWh sold", "kWh", "KUANTITAS", f"JUMLAH_c({E}TERJUAL[{TE},c])", "-", "PR-E3.2; PR-E5.1; PR-E6.1", ue="vol")
    f("PDPT_USAHA", "Pendapatan usaha energi dan kapasitas", "Energy and capacity revenue", "Rp", "SUBTOTAL", f"{P}.F_ENERGI + {P}.F_KAPASITAS", "-", "PR-E6.6", fsli="Analisis")
    f("LABA_KOTOR_KWH", "Laba kotor per kWh terjual", "Gross profit per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.PDPT_USAHA - {G}IF_HPP - {E}IF_HPP", KWH), "-", "PR-E6.2", ue="m")
    f("TARIF_RATA_KWH", "Tarif rata-rata per kWh", "Average rate per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.PDPT_USAHA", KWH), "-", "PR-E1.6; PR-E6.2", ue="tf")
    f("TARIF_ENERGI_KWH", "Pendapatan energi per kWh", "Energy revenue per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_ENERGI", KWH), "-", "PR-E1.4; PR-E6.2")
    f("KAPASITAS_KWH", "Pendapatan kapasitas per kWh", "Capacity revenue per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_KAPASITAS", KWH), "-", "PR-E1.1; PR-E6.2", ue="tk")
    f("BUNGA_EFEKTIF_KWH", "Pendapatan bunga efektif per kWh", "Effective interest income per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_BUNGA_EFEKTIF", KWH), "-", "PR-E4.4", ue="ib")
    f("FAKTOR_KAPASITAS", "Faktor kapasitas energi neto", "Net energy capacity factor", "%", "TARIF", f"{E}OKUPANSI[{TE}]", "-", "PR-E3.1; PR-E3.6", ue="cf")
    f("BIAYA_PER_KWH", "Biaya per kWh dalam beban pokok", "Cost per kWh", "Rp/kWh", "TARIF", bagi(f"{G}IF_HPP + {E}IF_HPP", KWH), "-", "PR-E3.6", ue="c")
    f("BAHAN_BAKAR_PER_KWH", "Biaya bahan bakar per kWh", "Fuel cost per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_BAHAN_BAKAR + {P}.F_SUSUT_BAHAN", KWH), "-", "PR-E3.3; PR-E3.6", ue="fc")
    f("SUSUT_PER_KWH", "Susut bahan bakar per kWh", "Fuel shrinkage per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_SUSUT_BAHAN", KWH), "-", "PR-E2.6")
    f("PENYUSUTAN_PER_KWH", "Penyusutan per kWh", "Depreciation per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_PENYUSUTAN", KWH), "-", "PR-E7.6", ue="dp")
    f("OM_PER_KWH", "Biaya pemeliharaan per kWh", "Maintenance cost per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_PEMELIHARAAN", KWH), "-", "PR-E7.2")
    f("PENGHAPUSAN_PER_KWH", "Penghapusan komponen per kWh", "Component write-off per kWh", "Rp/kWh", "TARIF", bagi(f"{P}.F_PENGHAPUSAN", KWH), "-", "PR-E7.3")
    f("KETERSEDIAAN_UNIT", "Ketersediaan unit pembangkit", "Unit availability", "%", "TARIF", f"L1.0.SATU - JUMLAH_s({G}HENTI_PCT[s])", "-", "PR-E3.3; PR-E7.1")

    # ---------------- peta FSLI F1..F23
    f("F_PERSEDIAAN_BBM", "Persediaan bahan bakar", "Fuel inventory", "Rp", "SUBTOTAL", f"JUMLAH_m({G}SALDO_BAHAN[m])", "-", "PR-E2.2; PR-E2.3; PR-E2.5", fr="F1", fsli="Persediaan bahan bakar")
    f("F_BAHAN_BAKAR", "Beban pokok bahan bakar", "Fuel cost of revenue", "Rp", "SUBTOTAL",
      f"JUMLAH_p(JUMLAH_m({G}BIAYA_BAHAN[p,m])) - {P}.F_SUSUT_BAHAN", "-", "PR-E3.3", fr="F2", fsli="Beban pokok – bahan bakar")
    f("F_SUSUT_BAHAN", "Beban pokok susut dan selisih bahan bakar", "Fuel shrinkage cost", "Rp", "SUBTOTAL",
      f"JUMLAH_p(JUMLAH_m({G}BIAYA_BAHAN[p,m] * {G}SELISIH_PAKAI[m] / (L1.0.SATU + {G}SELISIH_PAKAI[m])))", "-", "PR-E2.6", fr="F3", fsli="Beban pokok – susut dan selisih bahan bakar")
    f("F_ENERGI", "Pendapatan usaha penjualan tenaga listrik energi", "Energy revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_NETO[{TE},c])", "-", "PR-E6.2",
      fr="F4", fsli="Pendapatan usaha – penjualan tenaga listrik (energi)")
    f("F_KAPASITAS", "Pendapatan usaha kapasitas", "Capacity revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_NETO[{TK},c])", "-", "PR-E6.2", fr="F5", fsli="Pendapatan usaha – kapasitas")
    f("F_PENYESUAIAN_TARIF", "Pendapatan penyesuaian tarif karena indeks", "Tariff adjustment revenue", "Rp", "SUBTOTAL",
      f"JUMLAH_c({E}PDPT_KOTOR[{TK},c]) * {bagi(f'{P}.IDX_TARIF - L1.0.SATU', f'{P}.IDX_TARIF')} + JUMLAH_c({E}PDPT_KOTOR[{TE},c]) * {bagi(f'{P}.IDX_ENERGI - L1.0.SATU', f'{P}.IDX_ENERGI')}",
      "-", "PR-E1.4", fr="F6", fsli="Pendapatan usaha – penyesuaian tarif",
      cat="Bagian pendapatan yang berasal dari indeks; sudah termasuk dalam pendapatan energi dan kapasitas")
    f("F_DENDA_KETERSEDIAAN", "Pengurang pendapatan denda ketersediaan", "Availability penalty deduction", "Rp", "SUBTOTAL", f"JUMLAH_c({E}DISKON[{TK},c])", "-", "PR-E3.5",
      fr="F7", fsli="Pengurang pendapatan – denda ketersediaan")
    f("F_TOP_PEMBELI", "Pendapatan kompensasi ambil-atau-bayar", "Take-or-pay compensation revenue", "Rp", "SUBTOTAL",
      f"JUMLAH_c({E}PDPT_KOTOR[{TE},c] * {bagi(f'{E}TAGIH[{TE},c] - {E}TERJUAL[{TE},c]', f'{E}TAGIH[{TE},c]')})", "-", "PR-E6.5", fr="F8", fsli="Pendapatan usaha – kompensasi ambil-atau-bayar")
    f("F_ASET_KONTRAK", "Pendapatan masih harus ditagih", "Accrued revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}ASET_KONTRAK[c])", "-", "PR-E6.3", fr="F9", fsli="Pendapatan masih harus ditagih")
    f("F_PIUTANG", "Piutang usaha pembeli tenaga listrik", "Trade receivables from power buyer", "Rp", "SUBTOTAL", "JUMLAH_c(L1.14.PIUTANG[c])", "-", "PR-E5.2; PR-E5.6", fr="F10",
      fsli="Piutang usaha – pembeli tenaga listrik")
    f("F_KAS_CADANGAN", "Kas dibatasi rekening cadangan utang", "Restricted debt service reserve cash", "Rp", "SUBTOTAL", "L1.12.KAS_DIBATASI_LAIN", "-", "PR-E5.5", fr="F11",
      fsli="Kas dibatasi – rekening cadangan utang", cat="Saldo diisi di lapis umum sebagai kas dibatasi lain; alokasi dari penerimaan pembeli menurut perjanjian pendanaan")
    f("F_ADP", "Aset dalam konstruksi pembangkit", "Plant assets under construction", "Rp", "SUBTOTAL", "JUMLAH_a(L1.11.ADP[a])", "-", "PR-E4.2; PR-E4.5", fr="F12", fsli="Aset dalam konstruksi – pembangkit")
    f("F_BUNGA_KAPITAL", "Bunga dikapitalisasi pada aset dalam konstruksi", "Interest capitalised to assets under construction", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BUNGA_KAPITAL[o])", "-", "PR-E4.2",
      fr="F13", ue="kt", fsli="Bunga dikapitalisasi pada aset dalam konstruksi")
    f("F_PIUTANG_SEWA", "Piutang sewa pembiayaan atau aset keuangan konsesi", "Finance lease receivable or concession financial asset", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PIUT_KONS[o])", "-", "PR-E4.4",
      fr="F14", fsli="Piutang sewa pembiayaan atau aset keuangan konsesi")
    f("F_BUNGA_EFEKTIF", "Pendapatan keuangan bunga efektif", "Effective interest income", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BUNGA_EFEKTIF[o])", "-", "PR-E4.4",
      fr="F15", fsli="Pendapatan keuangan – bunga efektif piutang sewa pembiayaan atau aset keuangan konsesi")
    f("F_HAK_KONSESI", "Aset takberwujud hak konsesi", "Concession intangible right", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_HAK[o])", "-", "PR-E4.5", fr="F16", fsli="Aset takberwujud – hak konsesi")
    f("F_KERUGIAN_KREDIT", "Kerugian kredit ekspektasian piutang sewa dan aset keuangan", "Expected credit loss on lease and financial asset", "Rp", "MEMO",
      f"{P}.ECL_PCT * {P}.F_PIUTANG_SEWA", "-", "PR-E4.6", fr="F17", ue="kc", fsli="Analisis",
      cat="Memo di luar laba kotor: engine belum memiliki jalur cadangan atas piutang konsesi")
    f("F_PEMELIHARAAN", "Beban pokok pemeliharaan", "Maintenance cost of revenue", "Rp", "SUBTOTAL", f"{G}POOL_PEML_MESIN", "-", "PR-E7.2", fr="F18", fsli="Beban pokok – pemeliharaan")
    f("F_ASET_PEMBANGKIT", "Aset tetap pembangkit dan jaringan", "Generation plant and network assets", "Rp", "SUBTOTAL", f"JUMLAH_a(L1.11.NILAI_BUKU[a]) + {G}SALDO_ASET_LAIN", "-", "PR-E4.5; PR-E7.3; PR-E7.5; PR-E7.6",
      fr="F19", fsli="Aset tetap – pembangkit dan jaringan")
    f("F_PENGHAPUSAN", "Beban penghapusan komponen", "Component write-off expense", "Rp", "SUBTOTAL", f"{G}DEPLESI_ASET_LAIN", "-", "PR-E7.3", fr="F20", ue="pg", fsli="Beban penghapusan komponen",
      cat="Memuat juga penyusutan komponen yang dikapitalisasi lewat slot deplesi engine")
    f("F_PENYUSUTAN", "Beban pokok penyusutan", "Depreciation cost of revenue", "Rp", "SUBTOTAL", f"{G}POOL_PENY + {E}POOL_PENY", "-", "PR-E7.6", fr="F21", fsli="Beban pokok – penyusutan")
    f("F_PROVISI_BONGKAR", "Provisi pembongkaran", "Decommissioning provision", "Rp", "SUBTOTAL", f"{G}SALDO_PROVISI_LAIN", "-", "PR-E7.5; PR-E7.6", fr="F22", fsli="Provisi pembongkaran")
    f("F_AKRESI_BONGKAR", "Beban keuangan pelepasan diskonto provisi", "Provision discount unwinding", "Rp", "SUBTOTAL", f"{G}AKRESI_LAIN", "-", "PR-E7.6", fr="F23",
      fsli="Beban keuangan – pelepasan diskonto provisi")

    # ---------------- aktual dan cek T1..T7
    k("KWH_METER", "kWh neto menurut meter titik serah dan berita acara pembeli", "Net kWh per delivery meter and buyer minutes", "kWh", "KUANTITAS", "-", "PR-E3.2; PR-E5.1",
      "Meter titik serah dan berita acara meter bersama yang ditandatangani pembeli")
    c("CEK_KWH_METER", "Cek kWh neto model sama dengan meter titik serah", "Modelled net kWh vs delivery meter", f"JUMLAH_p({G}VOL_PROD[p]) - {P}.KWH_METER", "-", "PR-E3.2; PR-E5.1", tie="T1", sat="kWh",
      cat="Selisih dijelaskan oleh susut jaringan antara pembangkit dan titik serah")
    k("PAKAI_BAHAN_KARTU", "Pemakaian bahan bakar menurut kartu stok dan meter alir", "Fuel use per stock card and flow meter", "satuan", "KUANTITAS", "-", "PR-E3.3; PR-E2.3",
      "Kartu stok dan meter alir bahan bakar")
    c("CEK_PAKAI_BAHAN", "Cek pemakaian bahan bakar model sama dengan kartu stok", "Modelled fuel use vs stock card", f"JUMLAH_p({G}PAKAI[p,{BB}]) - {P}.PAKAI_BAHAN_KARTU", "-", "PR-E3.3", tie="T2", sat="satuan",
      cat="Selisih menunjukkan heat rate aktual berbeda dari uji kinerja")
    k("STOK_OPNAME", "Stok bahan bakar menurut opname fisik", "Fuel stock per physical count", "satuan", "KUANTITAS", "-", "PR-E2.6", "Survei volume tumpukan atau ukur tangki")
    c("CEK_STOK_OPNAME", "Cek stok bahan bakar model sama dengan opname", "Modelled fuel stock vs physical count", f"{G}STOK_UNIT[{BB}] - {P}.STOK_OPNAME", "-", "PR-E2.3; PR-E2.6", tie="T3", sat="satuan",
      cat="Selisih dibebankan sebagai susut dan selisih bahan bakar")
    k("PDPT_LISTRIK_GL", "Pendapatan penjualan tenaga listrik menurut buku besar", "Power sales revenue per general ledger", "Rp", "ARUS", "-", "PR-E6.2", "Invoice yang disahkan pembeli dan saldo akun pendapatan di buku besar",
      akun="PENJUALAN", fsli="Pendapatan usaha")
    c("CEK_PDPT_GL", "Cek pendapatan model sama dengan invoice dan buku besar", "Modelled revenue vs invoices and ledger", f"{P}.PDPT_USAHA - {P}.PDPT_LISTRIK_GL", "-", "PR-E6.2", tie="T4",
      cat="Selisih dijelaskan oleh pendapatan masih harus ditagih dan sengketa")
    k("PIUT_KONSESI_GL", "Saldo piutang sewa atau aset keuangan menurut buku besar dan konfirmasi pembeli", "Receivable per ledger and buyer confirmation", "Rp", "SALDO", "-", "PR-E4.4",
      "Saldo buku besar dan konfirmasi saldo pembeli", akun="K17_PIUT_KONSESI", fsli="Aset keuangan konsesi")
    c("CEK_PIUT_KONSESI", "Cek piutang model sama dengan buku besar", "Modelled receivable vs ledger", f"{P}.F_PIUTANG_SEWA - {P}.PIUT_KONSESI_GL", "-", "PR-E4.4", tie="T5",
      cat="Selisih dijelaskan oleh bunga efektif yang belum dijurnal")
    k("BUNGA_KREDIT_PROYEK", "Bunga kredit proyek menurut perjanjian dan rekening koran pemberi pinjaman", "Project loan interest per agreement and lender statement", "Rp", "ARUS", "-", "PR-E4.2",
      "Perjanjian kredit proyek dan rekening koran pemberi pinjaman", akun="BUNGA_BANK", fsli="Beban keuangan")
    c("CEK_BUNGA_KAPITAL", "Cek bunga dikapitalisasi tidak melebihi bunga kredit proyek", "Capitalised interest within project loan interest", f"MIN(L1.0.NOL, {P}.BUNGA_KREDIT_PROYEK - {P}.F_BUNGA_KAPITAL)", "-", "PR-E4.2", tie="T6")
    k("REKENING_CADANGAN", "Saldo rekening cadangan utang menurut rekening koran bank", "Debt reserve account balance per bank statement", "Rp", "SALDO", "-", "PR-E5.5",
      "Rekening koran bank untuk rekening cadangan utang", akun="KAS_DIBATASI_LAIN", fsli="Kas dibatasi")
    c("CEK_REKENING_CADANGAN", "Cek kas dibatasi model sama dengan rekening koran", "Modelled restricted cash vs bank statement", f"{P}.F_KAS_CADANGAN - {P}.REKENING_CADANGAN", "-", "PR-E5.5", tie="T7")
    k("CKPN_PEMBELI", "Cadangan kerugian kredit menurut buku besar", "Credit loss allowance per ledger", "Rp", "SALDO", "-", "PR-E4.6", "Saldo akun cadangan kerugian piutang", akun="CKPN", fsli="Piutang usaha – cadangan")
    c("CEK_ECL_PEMBELI", "Cek kerugian kredit ekspektasian model sama dengan buku besar", "Modelled expected credit loss vs ledger", f"{P}.F_KERUGIAN_KREDIT - {P}.CKPN_PEMBELI", "-", "PR-E4.6")
    c("CEK_ENERGI_KAPASITAS", "Cek energi diminta tidak melebihi kapasitas energi terpasang", "Energy demand within installed capacity",
      f"MIN(L1.0.NOL, {E}KAP_BULAN[{TE}] - JUMLAH_c({E}PERMINTAAN_BP[{TE},c]))", "-", "PR-E3.1", sat="kWh")
    c("CEK_E3_TANPA_PENDAPATAN", "Penjaga: pembangkitan tidak memiliki pendapatan", "Guard: generation carries no revenue",
      f"JUMLAH_p(JUMLAH_c({G}PDPT_KOTOR[p,c])) + JUMLAH_c({G}PDPT_PROGRES[c])", "-", "PR-E3.2", cat="Pendapatan kapasitas dan energi milik engine kapasitas")
    c("CEK_PORSI_BERSAMA", "Cek jumlah porsi biaya bersama pembangkitan dan penagihan utuh", "Shared cost shares sum check",
      f"{P}.PORSI_BERSAMA_E5 + {P}.PORSI_BERSAMA_E3 - L1.0.SATU", "-", "PR-E3.1; PR-E5.2", sat="%")

    NONKEU = {
        "PR-E1.3": "keputusan klausul penyesuaian tarif; hasilnya adalah indeks tarif",
        "PR-E2.4": "keputusan mutu atau kuantitas terima di bawah spesifikasi; hasilnya adalah potongan mutu",
        "PR-E3.4": "keputusan toleransi heat rate dan ketersediaan; hasilnya adalah denda ketersediaan",
        "PR-E4.3": "keputusan model akuntansi menurut jaminan pembayaran; hasilnya adalah porsi dijamin dan model",
        "PR-E5.3": "keputusan sengketa invoice; hasilnya adalah porsi tagihan disengketakan",
        "PR-E6.4": "keputusan ambil-atau-bayar periode; hasilnya adalah minimum energi",
        "PR-E7.4": "keputusan perubahan estimasi pembongkaran atau umur manfaat; hasilnya adalah estimasi baru",
    }
    BELUM = {}
    return X, NONKEU, BELUM


# ====================================== tulis ======================================
os.makedirs(BP, exist_ok=True)
for _kode, _fn in (("OPS-58", paket_58), ("OPS-62", paket_62), ("OPS-79", paket_79), ("PRD-77", paket_77)):
    _X, _NK, _BL = _fn()
    with open(os.path.join(BP, f"registry-L3-{_kode}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(_X.rows)
    print("L3", _kode, len(_X.rows), "asumsi", sum(1 for r in _X.rows if r["tipe"] == "ASUMSI"))
    selesai_peta(_kode, _X.rows, NAMA_BAG, _NK, _BL)
with open(os.path.join(BP, "akun-tambahan-K21.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for kk in BARU: w.writerow(AKUN[kk])
print("akun baru", len(BARU))
