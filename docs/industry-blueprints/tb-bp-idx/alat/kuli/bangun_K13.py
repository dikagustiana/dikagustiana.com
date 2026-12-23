"""K13: engine E9 holding dan investasi (TB entitas induk, PSAK 227) dan lapis 3 OPS-64, akun tambahan, PETA.
Tanpa angka bisnis. Menulis registry-L2-E9.csv, registry-L3-OPS-64.csv, akun-tambahan-K13.csv, PETA-OPS-64.csv.
Pakai: python3 -I bangun_K13.py   (lalu tambal_engine.py <bp> E9, rakit_paket.py, periksa_bp.py)"""
import csv, os, shutil

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
PETA_ASLI = "/home/claude/alat/kuli/K13/peta_asli"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = []

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
def AB(kunci, nama, jenis): A(kunci, nama, 2, jenis); BARU.append(kunci)
def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    A(a["kunci"], a["nama"], a["lapis"], a["jenis"])

# ---------------- akun baru K13 ----------------
FS_DIV = "Pendapatan dividen"
FS_BG_ANAK = "Pendapatan bunga – pinjaman kepada entitas anak"
FS_BG_SURAT = "Pendapatan bunga – obligasi dan deposito"
FS_JASA = "Pendapatan usaha – jasa manajemen ke entitas anak"
FS_EKUITAS = "Bagian laba (rugi) asosiasi dan ventura bersama"
FS_NWLR = "Keuntungan (kerugian) nilai wajar investasi"
FS_LEPAS = "Keuntungan (kerugian) pelepasan investasi"
FS_TRANS = "Beban pokok – biaya transaksi investasi"
FS_IMP = "Beban penurunan nilai investasi"
FS_PNY = "Investasi pada entitas anak, asosiasi, dan ventura bersama"
FS_NW = "Investasi nilai wajar (NW-LR dan NW-OCI)"
FS_PINJ = "Pinjaman kepada entitas anak"
FS_PIUT_DIV = "Piutang dividen"
FS_UTANG_REL = "Utang pihak berelasi"
FS_PEND = "Beban pokok – jasa pendukung investasi"
FS_OCI = "Akumulasi penghasilan komprehensif lain – nilai wajar investasi"
for k, n, j in [("K13_PDPT_DIVIDEN", FS_DIV, "pendapatan"), ("K13_PDPT_BUNGA_ANAK", FS_BG_ANAK, "pendapatan"),
                ("K13_PDPT_BUNGA_SURAT", FS_BG_SURAT, "pendapatan"), ("K13_PDPT_JASA", FS_JASA, "pendapatan"),
                ("K13_BAGIAN_LABA", FS_EKUITAS, "pendapatan"), ("K13_NW_LR", FS_NWLR, "pendapatan"),
                ("K13_LABA_LEPAS", FS_LEPAS, "pendapatan"), ("K13_BEBAN_TRANS", FS_TRANS, "beban"),
                ("K13_BEBAN_PENURUNAN", FS_IMP, "beban"), ("K13_BEBAN_PENDUKUNG", FS_PEND, "beban"), ("K13_PENYERTAAN", FS_PNY, "aset"),
                ("K13_INV_NW", FS_NW, "aset"), ("K13_PINJ_ANAK", FS_PINJ, "aset"),
                ("K13_CKPN_PINJ", "Cadangan kerugian kredit pinjaman kepada entitas anak", "aset"),
                ("K13_PIUT_DIV", FS_PIUT_DIV, "aset"), ("K13_UTANG_BERELASI", "Utang pihak berelasi – titipan kas entitas anak", "liabilitas")]:
    AB(k, n, j)

# ---------------- antarmuka (daftar IFK terbaru, disalin dari bangun_registry.py) ----------------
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
    ("BEBAN_JUAL_ENGINE","Beban penjualan khusus engine","Engine-specific selling expenses","Rp","SUBTOTAL","-"),
    ("SDM_DISERAP","Biaya bersama lapis umum yang dipikul engine","Shared cost absorbed by engine","Rp","SUBTOTAL","-"),
    ("PDPT_INTERNAL","Penjualan ke engine lain dalam paket","Sales to other engines in package","Rp","SUBTOTAL","-"),
    ("DASAR_PPN","Dasar PPN keluaran per kanal","Output VAT base by channel","Rp","SUBTOTAL","c"),
    ("BEBAN_KEUANGAN","Beban keuangan dari engine","Engine finance cost","Rp","SUBTOTAL","-"),
    ("ASET_TETAP_LAIN","Aset tetap yang dikelola engine","Engine-managed fixed assets","Rp","SUBTOTAL","-"),
    ("CAPEX_LAIN","Pengeluaran aset tetap engine","Engine capital expenditure","Rp","SUBTOTAL","-"),
    ("PELEPASAN_LAIN","Hasil kas pelepasan aset engine","Cash proceeds from engine asset disposals","Rp","SUBTOTAL","-"),
    ("LABA_LEPAS_LAIN","Laba atau rugi pelepasan aset engine (ikut PL_LAIN)","Gain or loss on engine asset disposals","Rp","SUBTOTAL","-"),
    ("PENY_LAIN","Penyusutan dan amortisasi aset engine","Engine depreciation and amortisation","Rp","SUBTOTAL","-"),
    ("INVESTASI","Saldo investasi, penyertaan, dan pinjaman ke anak","Investments and loans to subsidiaries","Rp","SUBTOTAL","-"),
    ("PDPT_INVESTASI_USAHA","Pendapatan investasi sebagai usaha pokok","Investment income as core business","Rp","SUBTOTAL","-"),
    ("PDPT_INVESTASI_LAIN","Pendapatan investasi di bawah laba usaha","Investment income below operating profit","Rp","SUBTOTAL","-"),
    ("NONKAS_INVESTASI","Pendapatan investasi dikurangi kas diterima","Investment income less cash received","Rp","SUBTOTAL","-"),
    ("OCI_INVESTASI","Perubahan nilai wajar investasi lewat OCI","Fair value changes through OCI","Rp","SUBTOTAL","-"),
    ("ARUS_INVESTASI_NETO","Arus kas investasi neto engine (akuisisi negatif)","Engine net investing cash flow","Rp","SUBTOTAL","-"),
    ("PPH_FINAL_BEBAN","Beban PPh final","Final tax expense","Rp","SUBTOTAL","-"),
    ("PPH_FINAL_SETOR","PPh final disetor","Final tax paid","Rp","SUBTOTAL","-"),
    ("KOREKSI_FISKAL","Koreksi fiskal dari engine","Engine fiscal adjustments","Rp","SUBTOTAL","-"),
    ("KAS_DIBATASI","Kas dibatasi terkait operasi","Operating restricted cash","Rp","SUBTOTAL","-"),
    ("DASAR_PPN_MASUKAN","Dasar PPN masukan engine tanpa utang lapis umum","Engine input VAT base","Rp","SUBTOTAL","-"),
    ("BUNGA_DIKAPITALISASI","Bunga pinjaman yang dikapitalisasi engine","Interest capitalised by engine","Rp","SUBTOTAL","-"),
    ("BEBAN_JUAL_NONKAS","Bagian beban penjualan engine yang nonkas atau tanpa PPN","Non-cash engine selling expense","Rp","SUBTOTAL","-")]
def ekspor_if(T, E, peta):
    for k,n,e,sat,ars,dim in IFK:
        if k not in peta: continue
        R(T,f"{E}.IF_{k}",0,"Ekspor: "+n.lower(),"Export: "+e.lower(),sat,"RUMUS",ars,peta[k],dim=dim,fsli=("Antarmuka" if sat=="Rp" else ""))

# =====================================================================================
# ENGINE E9: holding dan investasi (TB entitas induk)
# =====================================================================================
T = "L2-E9"; E = "L2.E9"
NOL = "L1.0.NOL"
BI, EK, LR, OC = "BIAYA", "EKUITAS", "NW_LR", "NW_OCI"
def M(row, *ms): return " + ".join(f"{E}.{row}[b: {E}.METODE={m}]" for m in ms)
def r_(nm): return f"{E}.{nm}"

ekspor_if(T, E, {
  "PDPT_NETO": f"{E}.PDPT_JASA[c]", "DASAR_PIUTANG": f"{E}.PDPT_JASA[c]",
  "PDPT_SAMPINGAN": NOL, "VOL_JUAL": NOL, "HPP": f"{E}.BEBAN_BERSAMA", "HPP_VAR": NOL, "BELI": NOL, "SALDO_PERSEDIAAN": NOL,
  "ASET_OPS_LAIN": NOL, "LIAB_OPS_LAIN": f"{E}.TITIPAN_SALDO", "PL_LAIN": NOL, "UPAH_VARIABEL": NOL,
  "HC_BUTUH": NOL, "HC_HARIAN": NOL, "OVH_TUNAI": NOL, "BEBAN_JUAL_ENGINE": NOL,
  "BEBAN_KEUANGAN": NOL, "ASET_TETAP_LAIN": NOL, "CAPEX_LAIN": NOL, "PELEPASAN_LAIN": NOL, "LABA_LEPAS_LAIN": NOL, "PENY_LAIN": NOL,
  "INVESTASI": f"{E}.INVESTASI_TOTAL",
  "PDPT_INVESTASI_USAHA": f"{E}.PDPT_INV_TOTAL * {E}.POSISI_USAHA",
  "PDPT_INVESTASI_LAIN": f"{E}.PDPT_INV_TOTAL * (L1.0.SATU - {E}.POSISI_USAHA)",
  "NONKAS_INVESTASI": f"{E}.PDPT_INV_TOTAL - {E}.KAS_TERIMA_OPS",
  "OCI_INVESTASI": f"JUMLAH_b({E}.OCI_NW[b])",
  "ARUS_INVESTASI_NETO": f"{E}.ARUS_INVESTASI",
  "PPH_FINAL_BEBAN": f"{E}.PPH_FINAL_HITUNG", "PPH_FINAL_SETOR": f"{E}.PPH_FINAL_KAS",
  "KOREKSI_FISKAL": f"{E}.KOREKSI_TOTAL",
  "KAS_DIBATASI": NOL, "BUNGA_DIKAPITALISASI": NOL})

# ---- dimensi ----
R(T,r_("INVESTEE"),11,"Investee (penyertaan dan investasi keuangan)","Investees (equity interests and financial investments)","daftar","DIMENSI","TEKS",dim="b",langkah="IC IC-A",
  cat="Anggota ditulis di lapis khusus; dimensi baru: b. Tiap anggota membawa atribut metode: BIAYA, EKUITAS, NW_LR, atau NW_OCI")
R(T,r_("PINJAMAN"),12,"Pinjaman kepada entitas anak","Loans to subsidiaries","daftar","DIMENSI","TEKS",dim="q",langkah="IC IC-D",
  cat="Anggota ditulis di lapis khusus; dimensi baru: q")
R(T,r_("KANAL"),3,"Kanal jasa kepada pihak berelasi","Related-party service channel","daftar","DIMENSI","TEKS",dim="c",langkah="IC IC-E",
  cat="Anggota ditulis di lapis khusus; engine ini pemilik pendapatan jasa manajemen")

# ---- kapasitas: batas pendanaan ----
R(T,r_("KAP_PENERIMAAN"),2,"Penerimaan kas dari investasi bulan ini","Cash receipts from investments this month","Rp","RUMUS","MEMO",
  f"{E}.KAS_TERIMA_OPS + JUMLAH_b({E}.HASIL_LEPAS_TOTAL[b]) + JUMLAH_q({E}.LUNAS[q])",fsli="Analisis",
  cat="Dividen, bunga, hasil pelepasan, dan pelunasan pinjaman anak yang menambah dana investasi")
R(T,r_("KAP_DANA"),2,"Kapasitas pendanaan investasi","Investment funding capacity","Rp","RUMUS","MEMO",
  f"MAKS(L1.0.NOL, AWAL(L1.15.KAS) - L1.12.KAS_MIN) + {E}.KAP_PENERIMAAN + JUMLAH_f(L1.12.PLAFON[f: L1.12.JENIS=REVOLVER]) - JUMLAH_f(AWAL(L1.12.PINJAMAN[f: L1.12.JENIS=REVOLVER]))",
  fsli="Analisis",langkah="TRS T-D",cat="Kas di atas saldo minimum, penerimaan investasi, dan sisa plafon rekening koran; kapasitas pendanaan menggantikan kapasitas fisik")
R(T,r_("KEBUTUHAN_DANA"),2,"Kebutuhan dana investasi bulan ini","Investment funding need this month","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.KAS_AKUIS[b]) + JUMLAH_q({E}.CAIR[q])",fsli="Analisis",cat="Akuisisi yang dikapitalisasi dan pencairan pinjaman ke anak")
R(T,r_("CEK_KAP_DANA"),2,"Cek kebutuhan dana tidak melebihi kapasitas pendanaan","Funding need within capacity check","Rp","CEK","MEMO",
  f"MIN(L1.0.NOL, {E}.KAP_DANA - {E}.KEBUTUHAN_DANA)",cat="Negatif berarti kebutuhan dana investasi melebihi kas tersedia dan plafon")

# ---- jasa manajemen ke anak (kanal tersendiri, kena PPN, punya hari tagih) ----
R(T,r_("DASAR_JASA"),3,"Dasar perhitungan jasa manajemen","Management fee base","Rp","ASUMSI","MEMO",dim="c",langkah="IC IC-E",
  cat="Dasar menurut perjanjian jasa, misalnya pendapatan atau biaya entitas anak")
R(T,r_("BIAYA_PENDUKUNG_DASAR"),2,"Anggaran biaya jasa pendukung investasi (penilai, konsultan, kustodian)","Investment support service cost budget","Rp","ASUMSI","MEMO",langkah="IC IC-C",
  cat="Dibayar tunai pada bulan yang sama")
R(T,r_("BEBAN_BERSAMA"),9,"Beban SDM dan penyusutan bersama yang dipikul engine","Shared staff and depreciation cost borne by the engine","Rp","RUMUS","ARUS",
  f"{E}.IF_SDM_DISERAP",fsli=FS_PEND,akun="K13_BEBAN_PENDUKUNG",cat="Membebankan biaya bersama lapis umum yang diserap engine; tanpa baris ini biaya itu hilang dari laba rugi")
R(T,r_("BEBAN_PENDUKUNG"),2,"Beban jasa pendukung investasi setelah indeks inflasi","Investment support cost after inflation index","Rp","RUMUS","ARUS",
  f"{E}.BIAYA_PENDUKUNG_DASAR * L1.1.IDX_INFL",fsli=FS_PEND,akun="K13_BEBAN_PENDUKUNG",cat="Jasa pihak ketiga ikut indeks inflasi")
R(T,r_("PERSEN_JASA"),3,"Persentase jasa manajemen","Management fee rate","%","ASUMSI","TARIF",dim="c",langkah="IC IC-E")
R(T,r_("PDPT_JASA"),3,"Pendapatan jasa manajemen","Management fee revenue","Rp","RUMUS","ARUS",f"{E}.DASAR_JASA[c] * (L1.0.SATU + L1.17.SKEN_VOL) * {E}.PERSEN_JASA[c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="c",
  fsli=FS_JASA,akun="K13_PDPT_JASA",cat="Lewat kanal pendapatan lapis umum: kena PPN dan punya hari tagih; bukan pendapatan investasi")

# ---- atribut dan mutasi unit per investee ----
R(T,r_("METODE"),11,"Metode pengukuran investee","Investee measurement method","teks","ASUMSI","TEKS",dim="b",langkah="IC IC-A",
  cat="BIAYA; EKUITAS; NW_LR; NW_OCI. Dipilih per investee menurut kendali, pengaruh signifikan, dan klasifikasi di laporan tersendiri (PSAK 227)")
R(T,r_("PERSEN"),11,"Persentase kepemilikan","Ownership percentage","%","ASUMSI","TARIF",dim="b",langkah="IC IC-A")
R(T,r_("LEMBAR_BELI"),11,"Lembar dibeli atau disetor","Units acquired or subscribed","lembar","ASUMSI","KUANTITAS",dim="b",langkah="EQ E")
R(T,r_("LEMBAR_JUAL"),11,"Lembar dilepas","Units disposed","lembar","ASUMSI","KUANTITAS",dim="b",langkah="EQ E")
R(T,r_("LEMBAR_AKHIR"),11,"Lembar dimiliki akhir bulan","Units held at month end","lembar","RUMUS","KUANTITAS",
  f"AWAL({E}.LEMBAR_AKHIR[b]) + {E}.LEMBAR_BELI[b] - {E}.LEMBAR_JUAL[b]",dim="b",cat="Mutasi unit per investee; Rp-nya di mutasi nilai tercatat")
R(T,r_("CEK_LEMBAR"),11,"Cek lembar dimiliki tidak negatif","Units held not negative check","lembar","CEK","MEMO",
  f"MIN(L1.0.NOL, AWAL({E}.LEMBAR_AKHIR[b]) + {E}.LEMBAR_BELI[b] - {E}.LEMBAR_JUAL[b])",dim="b",cat="Negatif berarti pelepasan melebihi lembar yang dimiliki")
R(T,r_("HARGA_BELI"),11,"Harga beli per lembar","Acquisition price per unit","Rp/lembar","ASUMSI","TARIF",dim="b",langkah="EQ E")
R(T,r_("HARGA_JUAL"),11,"Harga jual per lembar","Disposal price per unit","Rp/lembar","ASUMSI","TARIF",dim="b",langkah="EQ E")
R(T,r_("HARGA_AKHIR"),11,"Harga pasar per lembar akhir bulan","Market price per unit at month end","Rp/lembar","ASUMSI","TARIF",dim="b",langkah="FSCP FS-D",
  cat="Hanya untuk investee NW_LR dan NW_OCI; kosong untuk BIAYA dan EKUITAS")
R(T,r_("TRANS"),11,"Biaya transaksi akuisisi","Acquisition transaction costs","Rp","ASUMSI","MEMO",dim="b",langkah="EQ E",
  cat="Dikapitalisasi untuk BIAYA, EKUITAS, dan NW_OCI; dibebankan untuk NW_LR")
R(T,r_("HARGA_AKUIS"),11,"Harga akuisisi (lembar × harga)","Acquisition price (units × price)","Rp","RUMUS","MEMO",
  f"{E}.LEMBAR_BELI[b] * {E}.HARGA_BELI[b]",dim="b",fsli=FS_PNY)
R(T,r_("AKUIS_PNY"),11,"Akuisisi dikapitalisasi: penyertaan metode biaya dan ekuitas","Capitalised acquisitions: cost and equity method","Rp","RUMUS","MEMO",
  f"{E}.HARGA_AKUIS[b: {E}.METODE={BI}] + {E}.TRANS[b: {E}.METODE={BI}] + {E}.HARGA_AKUIS[b: {E}.METODE={EK}] + {E}.TRANS[b: {E}.METODE={EK}]",dim="b",fsli=FS_PNY)
R(T,r_("AKUIS_NW"),11,"Akuisisi dikapitalisasi: investasi nilai wajar","Capitalised acquisitions: fair value investments","Rp","RUMUS","MEMO",
  f"{E}.HARGA_AKUIS[b: {E}.METODE={LR}] + {E}.HARGA_AKUIS[b: {E}.METODE={OC}] + {E}.TRANS[b: {E}.METODE={OC}]",dim="b",fsli=FS_NW,
  cat="Biaya transaksi NW_LR tidak masuk sini; langsung beban")
R(T,r_("KAS_AKUIS"),11,"Kas akuisisi dikapitalisasi","Capitalised acquisition cash","Rp","RUMUS","MEMO",f"{E}.AKUIS_PNY[b] + {E}.AKUIS_NW[b]",dim="b",fsli=FS_PNY,
  cat="Masuk arus kas investasi; biaya transaksi NW_LR mengalir di arus kas operasi lewat beban")
R(T,r_("BEBAN_TRANS"),11,"Beban biaya transaksi investasi NW_LR","Transaction cost expense for NW_LR investments","Rp","RUMUS","ARUS",
  f"{E}.TRANS[b: {E}.METODE={LR}]",dim="b",fsli=FS_TRANS,akun="K13_BEBAN_TRANS")

# ---- laba investee dan metode ekuitas ----
R(T,r_("LABA_INVESTEE"),11,"Laba bersih investee menurut laporan investee","Investee net profit per investee report","Rp","ASUMSI","MEMO",dim="b",langkah="FSCP FS-D")
R(T,r_("LABA_BAGIAN"),11,"Laba investee × persentase kepemilikan","Investee profit × ownership","Rp","RUMUS","MEMO",
  f"{E}.LABA_INVESTEE[b] * {E}.PERSEN[b]",dim="b",fsli=FS_EKUITAS)
R(T,r_("BAGIAN_LABA"),11,"Bagian laba asosiasi dan ventura bersama","Share of profit of associates and joint ventures","Rp","RUMUS","ARUS",
  f"{E}.LABA_BAGIAN[b: {E}.METODE={EK}]",dim="b",fsli=FS_EKUITAS,akun="K13_BAGIAN_LABA",
  cat="Hanya metode EKUITAS; bagian laba menambah nilai tercatat dan nonkas di arus kas operasi")

# ---- dividen: tanggal hak lawan tanggal kas ----
R(T,r_("DPS"),11,"Dividen per lembar diumumkan","Dividend per unit declared","Rp/lembar","ASUMSI","TARIF",dim="b",langkah="IC IC-F")
R(T,r_("HARI_KAS_DIV"),11,"Hari dari tanggal hak ke tanggal kas dividen","Days from entitlement date to cash receipt","hari","ASUMSI","KUANTITAS",dim="b",langkah="IC IC-G")
R(T,r_("DIVIDEN"),11,"Dividen diumumkan (lembar × dividen per lembar)","Dividend declared (units × per-unit amount)","Rp","RUMUS","MEMO",
  f"{E}.DPS[b] * AWAL({E}.LEMBAR_AKHIR[b])",dim="b",fsli=FS_DIV,cat="Lembar yang dimiliki pada tanggal hak, didekati dengan lembar awal bulan")
R(T,r_("DIV_PDPT"),11,"Dividen sebagai pendapatan (BIAYA, NW_LR, NW_OCI)","Dividends recognised as income (cost, FVTPL, FVOCI)","Rp","RUMUS","ARUS",
  M("DIVIDEN",BI,LR,OC),dim="b",fsli=FS_DIV,akun="K13_PDPT_DIVIDEN",cat="Dividen investee metode EKUITAS bukan pendapatan; masuk pengurang nilai tercatat")
R(T,r_("DIV_POTONG"),11,"Dividen pengurang nilai tercatat (EKUITAS)","Dividends reducing carrying amount (equity method)","Rp","RUMUS","MEMO",
  f"{E}.DIVIDEN[b: {E}.METODE={EK}]",dim="b",fsli=FS_PNY)
R(T,r_("DIV_DEKL"),11,"Dividen diumumkan menurut seluruh metode","Dividend declared across all methods","Rp","RUMUS","MEMO",
  f"{E}.DIV_PDPT[b] + {E}.DIV_POTONG[b]",dim="b",fsli=FS_PIUT_DIV,cat="Dasar piutang dividen; penjumlahan kedua jalur harus sama dengan dividen diumumkan (CEK_PARTISI_DIV)")
R(T,r_("PIUT_DIV"),11,"Piutang dividen","Dividends receivable","Rp","RUMUS","SALDO",
  f"MIN(AWAL({E}.PIUT_DIV[b]) + {E}.DIV_DEKL[b], {E}.DIV_DEKL[b] * {E}.HARI_KAS_DIV[b] / L1.1.HARI_KAL)",dim="b",fsli=FS_PIUT_DIV,akun="K13_PIUT_DIV",
  cat="Dihitung dari hari antara tanggal hak dan tanggal kas; masuk saldo investasi supaya selisih pendapatan dan kas diterima lengkap")
R(T,r_("KAS_DIV"),11,"Kas dividen diterima","Dividend cash received","Rp","RUMUS","MEMO",
  f"AWAL({E}.PIUT_DIV[b]) + {E}.DIV_DEKL[b] - {E}.PIUT_DIV[b]",dim="b",fsli=FS_PIUT_DIV,cat="Masuk arus kas operasi, termasuk dividen investee EKUITAS")
R(T,r_("CEK_PARTISI_DIV"),11,"Cek tiap dividen masuk metode yang sah","Each dividend falls under a valid method check","Rp","CEK","MEMO",
  f"{E}.DIVIDEN[b] - {E}.DIV_DEKL[b]",dim="b",cat="Selisih berarti ada investee tanpa metode yang sah")

# ---- pelepasan ----
R(T,r_("HASIL_LEPAS"),11,"Hasil pelepasan (lembar × harga jual)","Disposal proceeds (units × price)","Rp","RUMUS","MEMO",
  f"{E}.LEMBAR_JUAL[b] * {E}.HARGA_JUAL[b]",dim="b",fsli=FS_LEPAS)
R(T,r_("HASIL_LEPAS_TOTAL"),11,"Hasil pelepasan menurut seluruh metode","Disposal proceeds across all methods","Rp","RUMUS","MEMO",
  M("HASIL_LEPAS",BI,EK,LR,OC),dim="b",fsli=FS_LEPAS,cat="Masuk arus kas investasi")
R(T,r_("PORSI_LEPAS"),11,"Porsi nilai tercatat yang dilepas","Share of carrying amount disposed","%","RUMUS","TARIF",
  f"MIN(L1.0.SATU, JIKA(SAMA(AWAL({E}.LEMBAR_AKHIR[b]), L1.0.NOL), L1.0.NOL, {E}.LEMBAR_JUAL[b] / AWAL({E}.LEMBAR_AKHIR[b])))",dim="b",
  cat="Biaya rata-rata: lembar dilepas dibagi lembar awal")
R(T,r_("LEPAS_PNY"),11,"Nilai tercatat penyertaan yang dilepas","Carrying amount of disposed interests","Rp","RUMUS","MEMO",
  f"AWAL({E}.NILAI_PNY[b]) * {E}.PORSI_LEPAS[b]",dim="b",fsli=FS_PNY)
R(T,r_("LEPAS_NW"),11,"Nilai tercatat investasi nilai wajar yang dilepas","Carrying amount of disposed fair value investments","Rp","RUMUS","MEMO",
  f"AWAL({E}.NILAI_NW[b]) * {E}.PORSI_LEPAS[b]",dim="b",fsli=FS_NW)
R(T,r_("LEPAS_PNY_G"),11,"Pengurang nilai tercatat penyertaan karena pelepasan","Disposal deduction from interests","Rp","RUMUS","MEMO",
  M("LEPAS_PNY",BI,EK),dim="b",fsli=FS_PNY)
R(T,r_("LEPAS_NW_G"),11,"Pengurang nilai tercatat investasi nilai wajar karena pelepasan","Disposal deduction from fair value investments","Rp","RUMUS","MEMO",
  M("LEPAS_NW",LR,OC),dim="b",fsli=FS_NW)
R(T,r_("LABA_LEPAS"),11,"Laba (rugi) pelepasan ke laba rugi","Gain (loss) on disposal in profit or loss","Rp","RUMUS","ARUS",
  f"{E}.HASIL_LEPAS[b: {E}.METODE={BI}] + {E}.HASIL_LEPAS[b: {E}.METODE={EK}] + {E}.HASIL_LEPAS[b: {E}.METODE={LR}] - {E}.LEPAS_PNY_G[b] - {E}.LEPAS_NW[b: {E}.METODE={LR}]",
  dim="b",fsli=FS_LEPAS,akun="K13_LABA_LEPAS",cat="Pelepasan NW_OCI tidak ke laba rugi; selisihnya ke OCI (OCI_NW)")

# ---- nilai wajar ----
R(T,r_("UBAH_NW"),11,"Perubahan nilai wajar (nilai pasar akhir dikurangi nilai awal dan mutasi)","Fair value change (closing market less opening and movements)","Rp","RUMUS","MEMO",
  f"{E}.LEMBAR_AKHIR[b] * {E}.HARGA_AKHIR[b] - (AWAL({E}.NILAI_NW[b]) + {E}.AKUIS_NW[b] - {E}.LEPAS_NW[b])",dim="b",fsli=FS_NWLR,
  cat="Nilai akhir adalah lembar akhir × harga pasar; hanya baris NW_LR dan NW_OCI yang dipakai")
R(T,r_("UBAH_LR"),11,"Perubahan nilai wajar ke laba rugi (NW_LR)","Fair value change in profit or loss","Rp","RUMUS","ARUS",
  f"{E}.UBAH_NW[b: {E}.METODE={LR}]",dim="b",fsli=FS_NWLR,akun="K13_NW_LR",cat="Belum terealisasi; dikeluarkan di koreksi fiskal")
R(T,r_("UBAH_OCI"),11,"Perubahan nilai wajar ke OCI (NW_OCI)","Fair value change in OCI","Rp","RUMUS","MEMO",
  f"{E}.UBAH_NW[b: {E}.METODE={OC}]",dim="b",fsli=FS_OCI)
R(T,r_("OCI_NW"),11,"OCI investasi nilai wajar termasuk selisih pelepasan","OCI on fair value investments including disposal difference","Rp","RUMUS","ARUS",
  f"{E}.UBAH_OCI[b] + {E}.HASIL_LEPAS[b: {E}.METODE={OC}] - {E}.LEPAS_NW[b: {E}.METODE={OC}]",dim="b",fsli=FS_OCI,akun="AKUM_OCI",
  cat="Tidak didaur ulang ke laba rugi; pemindahan akumulasi OCI ke saldo laba saat pelepasan belum dimodelkan di lapis umum")
R(T,r_("KUPON_PCT"),11,"Suku bunga efektif surat utang tahunan","Annual effective interest rate on debt securities","%","ASUMSI","TARIF",dim="b",langkah="TRS T-H",
  cat="Kosong untuk saham; bunga dihitung atas nilai tercatat awal investasi nilai wajar")
R(T,r_("BUNGA_SURAT"),11,"Bunga obligasi dan surat utang","Interest on bonds and debt securities","Rp","RUMUS","ARUS",
  f"AWAL({E}.NILAI_NW[b]) * {E}.KUPON_PCT[b] / L1.0.BULAN_PER_TAHUN",dim="b",fsli=FS_BG_SURAT,akun="K13_PDPT_BUNGA_SURAT",
  cat="Diterima tunai pada bulan yang sama; deposito bank tetap di pendapatan bunga lapis umum")

# ---- penurunan nilai (hanya BIAYA dan EKUITAS) ----
R(T,r_("PENURUNAN_NILAI"),11,"Penurunan nilai menurut uji (tercatat dikurangi terpulihkan)","Impairment per test (carrying less recoverable)","Rp","ASUMSI","MEMO",dim="b",langkah="FA FA-I",
  cat="Kosong bila tidak ada indikasi; hanya berlaku untuk BIAYA dan EKUITAS; diisi lapis khusus bila ada")
R(T,r_("BEBAN_PENURUNAN"),11,"Beban penurunan nilai penyertaan","Impairment expense on interests","Rp","RUMUS","ARUS",
  f"{E}.PENURUNAN_NILAI[b: {E}.METODE={BI}] + {E}.PENURUNAN_NILAI[b: {E}.METODE={EK}]",dim="b",fsli=FS_IMP,akun="K13_BEBAN_PENURUNAN")

# ---- nilai tercatat per investee ----
R(T,r_("NILAI_SEBELUM_PNY"),11,"Nilai tercatat penyertaan sebelum penurunan nilai","Interest carrying amount before impairment","Rp","RUMUS","MEMO",
  f"AWAL({E}.NILAI_PNY[b]) + {E}.AKUIS_PNY[b] - {E}.LEPAS_PNY_G[b] + {E}.BAGIAN_LABA[b] - {E}.DIV_POTONG[b]",dim="b",fsli=FS_PNY,
  cat="Dasar uji penurunan nilai")
R(T,r_("NILAI_PNY"),11,"Nilai tercatat penyertaan (BIAYA dan EKUITAS)","Carrying amount of interests (cost and equity method)","Rp","RUMUS","SALDO",
  f"AWAL({E}.NILAI_PNY[b]) + {E}.AKUIS_PNY[b] - {E}.LEPAS_PNY_G[b] + {E}.BAGIAN_LABA[b] - {E}.DIV_POTONG[b] - {E}.BEBAN_PENURUNAN[b]",dim="b",
  fsli=FS_PNY,akun="K13_PENYERTAAN",cat="Awal + akuisisi - pelepasan + bagian laba - dividen EKUITAS - penurunan nilai")
R(T,r_("NILAI_NW"),11,"Nilai tercatat investasi nilai wajar (NW_LR dan NW_OCI)","Carrying amount of fair value investments","Rp","RUMUS","SALDO",
  f"AWAL({E}.NILAI_NW[b]) + {E}.AKUIS_NW[b] - {E}.LEPAS_NW_G[b] + {E}.UBAH_LR[b] + {E}.UBAH_OCI[b]",dim="b",
  fsli=FS_NW,akun="K13_INV_NW",cat="Awal + akuisisi - pelepasan + perubahan nilai wajar")
R(T,r_("NILAI_TOTAL"),11,"Nilai tercatat per investee","Carrying amount per investee","Rp","RUMUS","SUBTOTAL",
  f"{E}.NILAI_PNY[b] + {E}.NILAI_NW[b]",dim="b",fsli=FS_PNY)
R(T,r_("CEK_METODE_ISIAN"),11,"Cek isian di luar metode investee kosong","Inputs outside the investee method are empty check","Rp","CEK","MEMO",
  f"{E}.HARGA_AKHIR[b: {E}.METODE={BI}] + {E}.HARGA_AKHIR[b: {E}.METODE={EK}] + {E}.PENURUNAN_NILAI[b: {E}.METODE={LR}] + {E}.PENURUNAN_NILAI[b: {E}.METODE={OC}]",
  dim="b",cat="Harus kosong: penurunan nilai hanya untuk BIAYA dan EKUITAS; harga pasar dan nilai wajar hanya untuk NW_LR dan NW_OCI")
R(T,r_("CEK_PENURUNAN_NILAI"),11,"Cek penurunan nilai tidak melebihi nilai tercatat","Impairment within carrying amount check","Rp","CEK","MEMO",
  f"MIN(L1.0.NOL, {E}.NILAI_SEBELUM_PNY[b] - {E}.BEBAN_PENURUNAN[b])",dim="b",cat="Negatif berarti beban penurunan nilai lebih besar daripada nilai tercatat")
R(T,r_("REGISTER_PNY"),16,"Nilai tercatat penyertaan menurut register dan laporan investee","Interest carrying amount per register and investee report","Rp","AKTUAL","SALDO",
  dim="b",fsli=FS_PNY,akun="K13_PENYERTAAN",src="Register penyertaan dan laporan keuangan investee")
R(T,r_("REGISTER_NW"),16,"Nilai tercatat investasi nilai wajar menurut register","Fair value investment carrying amount per register","Rp","AKTUAL","SALDO",
  dim="b",fsli=FS_NW,akun="K13_INV_NW",src="Register efek dan laporan kustodian")
R(T,r_("SELISIH_REGISTER_PNY"),16,"Selisih nilai tercatat penyertaan lawan register","Interest carrying amount difference vs register","Rp","RUMUS","MEMO",
  f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.NILAI_PNY[b] - {E}.REGISTER_PNY[b], L1.0.NOL)",dim="b",fsli=FS_PNY,cat="Hanya bulan AKTUAL; pembanding nyata, register penyertaan dan laporan investee")
R(T,r_("SELISIH_REGISTER_NW"),16,"Selisih nilai tercatat investasi nilai wajar lawan register","Fair value investment difference vs register","Rp","RUMUS","MEMO",
  f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.NILAI_NW[b] - {E}.REGISTER_NW[b], L1.0.NOL)",dim="b",fsli=FS_NW,cat="Hanya bulan AKTUAL; pembanding nyata, register efek dan kustodian")
R(T,r_("CEK_REGISTER"),16,"Cek nilai tercatat investee lawan register","Investee carrying amount vs register check","Rp","CEK","MEMO",
  f"{E}.SELISIH_REGISTER_PNY[b] + {E}.SELISIH_REGISTER_NW[b]",dim="b",cat="Selisih berarti nilai tercatat berbeda dari register atau laporan investee")

# ---- pinjaman ke anak (INVESTASI dan arus investasi; bunga di pendapatan investasi) ----
R(T,r_("CAIR"),12,"Pencairan pinjaman kepada entitas anak","Loan drawdowns to subsidiaries","Rp","ASUMSI","ARUS",dim="q",langkah="IC IC-D",fsli=FS_PINJ,akun="K13_PINJ_ANAK")
R(T,r_("LUNAS"),12,"Pelunasan pokok oleh entitas anak","Loan principal repaid by subsidiaries","Rp","ASUMSI","ARUS",dim="q",langkah="IC IC-G",fsli=FS_PINJ,akun="K13_PINJ_ANAK")
R(T,r_("SUKU_EFEKTIF"),12,"Suku bunga efektif tahunan pinjaman anak","Annual effective rate on subsidiary loans","%","ASUMSI","TARIF",dim="q",langkah="IC IC-D")
R(T,r_("CKPN_PCT"),12,"Tingkat kerugian kredit pinjaman anak","Expected credit loss rate on subsidiary loans","%","ASUMSI","TARIF",dim="q",langkah="IC IC-D")
R(T,r_("POKOK"),12,"Saldo pokok pinjaman kepada entitas anak","Subsidiary loan principal balance","Rp","RUMUS","SALDO",
  f"AWAL({E}.POKOK[q]) + {E}.CAIR[q] - {E}.LUNAS[q]",dim="q",fsli=FS_PINJ,akun="K13_PINJ_ANAK")
R(T,r_("BUNGA_ANAK"),12,"Bunga pinjaman kepada entitas anak","Interest on subsidiary loans","Rp","RUMUS","ARUS",
  f"AWAL({E}.POKOK[q]) * {E}.SUKU_EFEKTIF[q] / L1.0.BULAN_PER_TAHUN",dim="q",fsli=FS_BG_ANAK,akun="K13_PDPT_BUNGA_ANAK",
  cat="Diterima tunai pada bulan yang sama; piutang bunga belum dimodelkan. Pendapatan bunga lapis umum hanya bunga bank")
R(T,r_("CKPN_SALDO"),12,"Cadangan kerugian kredit pinjaman anak","Allowance for credit losses on subsidiary loans","Rp","RUMUS","SALDO",
  f"{E}.POKOK[q] * {E}.CKPN_PCT[q]",dim="q",fsli="Pinjaman kepada entitas anak – cadangan",akun="K13_CKPN_PINJ")
R(T,r_("BEBAN_CKPN"),12,"Beban kerugian kredit pinjaman anak","Credit loss expense on subsidiary loans","Rp","RUMUS","ARUS",
  f"{E}.CKPN_SALDO[q] - AWAL({E}.CKPN_SALDO[q])",dim="q",fsli=FS_IMP,akun="K13_BEBAN_PENURUNAN")
R(T,r_("CEK_POKOK"),12,"Cek pelunasan tidak melebihi saldo pokok","Repayment within principal check","Rp","CEK","MEMO",
  f"MIN(L1.0.NOL, AWAL({E}.POKOK[q]) + {E}.CAIR[q] - {E}.LUNAS[q])",dim="q",cat="Negatif berarti pelunasan melebihi saldo pinjaman")

# ---- titipan kas dari anak (utang pihak berelasi, dikelola engine) ----
R(T,r_("TITIPAN_TERIMA"),14,"Titipan kas diterima dari entitas anak","Cash deposits received from subsidiaries","Rp","ASUMSI","ARUS",langkah="IC IC-G",fsli=FS_UTANG_REL,akun="K13_UTANG_BERELASI")
R(T,r_("TITIPAN_KEMBALI"),14,"Titipan kas dikembalikan ke entitas anak","Cash deposits returned to subsidiaries","Rp","ASUMSI","ARUS",langkah="IC IC-G",fsli=FS_UTANG_REL,akun="K13_UTANG_BERELASI")
R(T,r_("TITIPAN_SALDO"),14,"Saldo utang pihak berelasi (titipan kas)","Related-party payable balance (cash deposits)","Rp","RUMUS","SALDO",
  f"AWAL({E}.TITIPAN_SALDO) + {E}.TITIPAN_TERIMA - {E}.TITIPAN_KEMBALI",fsli=FS_UTANG_REL,akun="K13_UTANG_BERELASI",
  cat="Keluar lewat liabilitas operasi lain; klasifikasi pendanaan di arus kas belum dimodelkan")
R(T,r_("CEK_TITIPAN"),14,"Cek pengembalian titipan tidak melebihi saldo","Deposit return within balance check","Rp","CEK","MEMO",
  f"MIN(L1.0.NOL, AWAL({E}.TITIPAN_SALDO) + {E}.TITIPAN_TERIMA - {E}.TITIPAN_KEMBALI)",cat="Negatif berarti pengembalian melebihi saldo titipan")

# ---- pajak final dan koreksi fiskal ----
R(T,r_("TARIF_FINAL_BUNGA"),13,"Tarif PPh final bunga obligasi","Final tax rate on bond interest","%","ASUMSI","TARIF",langkah="TAX T-E")
R(T,r_("TARIF_FINAL_SAHAM"),13,"Tarif PPh final penjualan saham di bursa","Final tax rate on exchange share sales","%","ASUMSI","TARIF",langkah="TAX T-E")
R(T,r_("PORSI_BURSA"),13,"Porsi pelepasan melalui bursa","Share of disposals through exchange","%","ASUMSI","TARIF",dim="b",langkah="TAX T-E",cat="Kosong untuk pelepasan di luar bursa")
R(T,r_("HASIL_BURSA"),13,"Hasil pelepasan melalui bursa","Disposal proceeds through exchange","Rp","RUMUS","MEMO",
  f"{E}.HASIL_LEPAS_TOTAL[b] * {E}.PORSI_BURSA[b]",dim="b",fsli="Beban pajak final",cat="Dasar PPh final penjualan saham")
R(T,r_("PPH_FINAL_HITUNG"),13,"Beban PPh final diakui","Final tax expense recognised","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.BUNGA_SURAT[b]) * {E}.TARIF_FINAL_BUNGA + JUMLAH_b({E}.HASIL_BURSA[b]) * {E}.TARIF_FINAL_SAHAM",fsli="Beban pajak final",
  cat="Atas bunga obligasi dan hasil penjualan saham di bursa; basis akrual")
R(T,r_("PPH_FINAL_KAS"),13,"PPh final disetor atas kas diterima","Final tax paid on cash received","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.BUNGA_SURAT[b]) * {E}.TARIF_FINAL_BUNGA + JUMLAH_b({E}.HASIL_BURSA[b]) * {E}.TARIF_FINAL_SAHAM",fsli="Beban pajak final",
  cat="Basis kas: bunga obligasi dan hasil bursa diterima pada bulan yang sama, sehingga sama dengan beban; berbeda bila penerimaan bergeser")
R(T,r_("KOREKSI_TOTAL"),13,"Koreksi fiskal dari investasi","Fiscal adjustments from investments","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.BEBAN_PENURUNAN[b]) + JUMLAH_q({E}.BEBAN_CKPN[q]) - JUMLAH_b({E}.DIV_PDPT[b]) - JUMLAH_b({E}.BAGIAN_LABA[b]) - JUMLAH_b({E}.UBAH_LR[b]) - JUMLAH_b({E}.BUNGA_SURAT[b]) - JUMLAH_b({E}.LABA_LEPAS[b] * {E}.PORSI_BURSA[b])",
  fsli="Koreksi fiskal",
  cat="Dividen dikecualikan, bagian laba, nilai wajar belum terealisasi, penghasilan final (negatif); penurunan nilai (positif). Perlakuan pajak perlu dikonfirmasi konsultan pajak sebelum dikunci; beban terkait penghasilan final dan pembalikan nilai wajar saat pelepasan belum dimodelkan")

# ---- agregat dan ekspor ----
R(T,r_("POSISI_USAHA"),3,"Porsi pendapatan investasi sebagai usaha pokok","Share of investment income as core business","%","ASUMSI","TARIF",langkah="FSCP FS-G",
  cat="Input hanya penyajian: penuh untuk holding, kosong bila engine ini pelengkap paket lain sehingga pendapatan investasi di bawah laba usaha")
R(T,r_("PDPT_INV_TOTAL"),3,"Pendapatan investasi neto","Net investment income","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.DIV_PDPT[b]) + JUMLAH_b({E}.BAGIAN_LABA[b]) + JUMLAH_b({E}.UBAH_LR[b]) + JUMLAH_b({E}.LABA_LEPAS[b]) + JUMLAH_q({E}.BUNGA_ANAK[q]) + JUMLAH_b({E}.BUNGA_SURAT[b]) - JUMLAH_b({E}.BEBAN_PENURUNAN[b]) - JUMLAH_q({E}.BEBAN_CKPN[q]) - JUMLAH_b({E}.BEBAN_TRANS[b]) - {E}.BEBAN_PENDUKUNG",
  fsli="Pendapatan investasi neto",cat="Dividen, bunga, bagian laba, nilai wajar, laba pelepasan, dikurangi penurunan nilai dan biaya transaksi; jasa manajemen lewat kanal pendapatan")
R(T,r_("KAS_TERIMA_OPS"),3,"Kas diterima dari investasi di operasi","Investment cash received in operations","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.KAS_DIV[b]) + JUMLAH_q({E}.BUNGA_ANAK[q]) + JUMLAH_b({E}.BUNGA_SURAT[b]) - JUMLAH_b({E}.BEBAN_TRANS[b]) - {E}.BEBAN_PENDUKUNG",fsli="Analisis",
  cat="Dividen kas (termasuk investee EKUITAS), bunga kas, biaya transaksi, dan jasa pendukung yang dibayar tunai")
R(T,r_("ARUS_INVESTASI"),11,"Arus kas investasi neto engine","Engine net investing cash flow","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.HASIL_LEPAS_TOTAL[b]) - JUMLAH_b({E}.KAS_AKUIS[b]) - JUMLAH_q({E}.CAIR[q]) + JUMLAH_q({E}.LUNAS[q])",fsli="Laporan arus kas",
  cat="Akuisisi dan pinjaman ke anak (negatif), pelepasan dan pelunasan (positif)")
R(T,r_("INVESTASI_TOTAL"),11,"Saldo investasi, piutang dividen, dan pinjaman ke anak","Investments, dividends receivable, and loans to subsidiaries","Rp","RUMUS","SUBTOTAL",
  f"JUMLAH_b({E}.NILAI_PNY[b]) + JUMLAH_b({E}.NILAI_NW[b]) + JUMLAH_q({E}.POKOK[q]) - JUMLAH_q({E}.CKPN_SALDO[q]) + JUMLAH_b({E}.PIUT_DIV[b])",fsli=FS_PNY,
  cat="Piutang dividen digabung supaya pendapatan dikurangi kas diterima melengkapi mutasi saldo")
R(T,r_("CEK_MUTASI_INVESTASI"),16,"Cek mutasi saldo investasi sama dengan arus nonkas, investasi, dan OCI","Investment roll-forward check","Rp","CEK","MEMO",
  f"({E}.IF_INVESTASI - AWAL({E}.IF_INVESTASI)) - ({E}.IF_NONKAS_INVESTASI - {E}.IF_ARUS_INVESTASI_NETO + {E}.IF_OCI_INVESTASI)",
  cat="Perubahan saldo sama dengan pendapatan dikurangi kas diterima, dikurangi arus investasi, ditambah OCI; selisih berarti ada arus tanpa lawan")

# =====================================================================================
# LAPIS 3 OPS-64
# =====================================================================================
T3 = "L3-OPS-64"; P = "L3.OPS64"
def p_(nm): return f"{P}.{nm}"
def D(nm, lid, len_, dim, masuk, lk, cat): R(T3, p_(nm), 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)

D("INVESTEE","Anggota investee","Investee members","b",f"{E}.INVESTEE","OP-E2.3",
  "entitas anak operasi; entitas anak jasa; asosiasi; ventura bersama; saham tercatat nilai wajar laba rugi; saham tercatat nilai wajar OCI; obligasi tercatat nilai wajar. Milik engine holding: seluruh mutasi unit dan nilai")
D("PINJAMAN","Anggota pinjaman kepada entitas anak","Subsidiary loan members","q",f"{E}.PINJAMAN","OP-E3.4",
  "pinjaman modal kerja ke entitas anak; pinjaman investasi ke entitas anak. Milik engine holding")
D("KANAL","Anggota kanal jasa","Service channel members","c",f"{E}.KANAL","OP-E3.3",
  "jasa manajemen ke entitas anak; jasa pendukung ke pihak berelasi lain. Milik engine holding: pemilik pendapatan jasa")

R(T3,p_("METODE_INVESTEE"),11,"Metode pengukuran per investee","Measurement method per investee","teks","ASUMSI","TEKS",dim="b",masuk=f"{E}.METODE",langkah="OP-E2.3",
  cat="entitas anak: BIAYA; asosiasi dan ventura bersama: EKUITAS; saham nilai wajar laba rugi: NW_LR; saham nilai wajar OCI: NW_OCI; obligasi: NW_LR atau NW_OCI. Anak pada entitas investasi diukur NW_LR")
R(T3,p_("LEMBAR_BEREDAR"),11,"Lembar beredar investee","Investee units outstanding","lembar","ASUMSI","KUANTITAS",dim="b",langkah="OP-E2.2",src="Daftar pemegang saham investee")
R(T3,p_("PERSEN_DIMILIKI"),11,"Persentase kepemilikan dari lembar dimiliki","Ownership from units held","%","RUMUS","TARIF",
  f"{E}.LEMBAR_AKHIR[b] / {P}.LEMBAR_BEREDAR[b]",dim="b",masuk=f"{E}.PERSEN",langkah="OP-E2.2")
R(T3,p_("ANGGARAN_INVESTASI"),11,"Anggaran investasi per investee","Investment budget per investee","Rp","ASUMSI","MEMO",dim="b",langkah="OP-E1.4",
  cat="Menjadi dasar lembar dibeli dan biaya transaksi")
R(T3,p_("LEMBAR_BELI_MODEL"),11,"Lembar dibeli dari anggaran dan harga","Units acquired from budget and price","lembar","RUMUS","KUANTITAS",
  f"JIKA(KOSONG({E}.HARGA_BELI[b]), L1.0.NOL, {P}.ANGGARAN_INVESTASI[b] / {E}.HARGA_BELI[b])",dim="b",masuk=f"{E}.LEMBAR_BELI",langkah="OP-E2.4")
R(T3,p_("BIAYA_TRANS_PCT"),11,"Biaya transaksi terhadap nilai transaksi","Transaction cost rate","%","ASUMSI","TARIF",dim="b",langkah="OP-E2.5")
R(T3,p_("TRANS_MODEL"),11,"Biaya transaksi dari anggaran","Transaction cost from budget","Rp","RUMUS","MEMO",
  f"{P}.ANGGARAN_INVESTASI[b] * {P}.BIAYA_TRANS_PCT[b]",dim="b",masuk=f"{E}.TRANS",langkah="OP-E2.5",fsli=FS_TRANS)
R(T3,p_("BATAS_ALOKASI"),11,"Batas porsi investee terhadap nilai portofolio","Investee share limit of portfolio","%","ASUMSI","TARIF",dim="b",langkah="OP-E1.1")
R(T3,p_("CEK_ALOKASI"),16,"Cek porsi investee dalam batas alokasi","Investee share within allocation limit check","Rp","CEK","MEMO",
  f"MIN(L1.0.NOL, {P}.BATAS_ALOKASI[b] * JUMLAH_b({E}.NILAI_TOTAL[b]) - {E}.NILAI_TOTAL[b])",dim="b",langkah="OP-E1.1",
  cat="Negatif berarti nilai tercatat investee melampaui batas alokasi")
R(T3,p_("HASIL_DIMINTA"),11,"Hasil yang diminta per investee","Required return per investee","%","ASUMSI","TARIF",dim="b",langkah="OP-E1.2",cat="Horizon dan hasil diminta dari kebijakan investasi")
R(T3,p_("HASIL_TOTAL"),11,"Hasil total per investee (dividen dan perubahan nilai ÷ nilai awal)","Total return per investee","%","RUMUS","TARIF",
  f"({E}.DIVIDEN[b] + {E}.UBAH_NW[b]) / AWAL({E}.NILAI_TOTAL[b])",dim="b",langkah="OP-E5.2")
R(T3,p_("CEK_HASIL_DIMINTA"),16,"Cek hasil total mencapai hasil diminta","Total return meets required return check","%","CEK","MEMO",
  f"MIN(L1.0.NOL, {P}.HASIL_TOTAL[b] - {P}.HASIL_DIMINTA[b])",dim="b",langkah="OP-E1.2",cat="Negatif berarti investee di bawah hasil yang diminta")
R(T3,p_("RASIO_UTANG_PORTOFOLIO"),12,"Utang induk dibagi nilai portofolio","Parent debt to portfolio value","x","RUMUS","TARIF",
  f"JUMLAH_f(L1.12.PINJAMAN[f]) / {E}.IF_INVESTASI",langkah="OP-E1.3",cat="Rasio untuk keputusan utang baru dan kovenan")
R(T3,p_("HASIL_PORTOFOLIO"),11,"Hasil portofolio (hasil investasi dibagi nilai awal)","Portfolio return","%","RUMUS","TARIF",
  f"{E}.PDPT_INV_TOTAL / AWAL({E}.INVESTASI_TOTAL)",langkah="OP-E3.6",cat="Hasil per investasi dijumlah lalu dibagi jumlah nilai investasi")

# --- pendapatan jasa ---
R(T3,p_("DASAR_FEE"),3,"Dasar perhitungan jasa manajemen menurut perjanjian","Management fee base per agreement","Rp","ASUMSI","MEMO",dim="c",masuk=f"{E}.DASAR_JASA",langkah="OP-E3.3")
R(T3,p_("PERSEN_FEE"),3,"Persentase jasa manajemen menurut perjanjian","Management fee rate per agreement","%","ASUMSI","TARIF",dim="c",masuk=f"{E}.PERSEN_JASA",langkah="OP-E3.3")
R(T3,p_("JASA_MANAJEMEN"),3,"Pendapatan jasa manajemen ke entitas anak","Management fee revenue from subsidiaries","Rp","RUMUS","MEMO",
  f"JUMLAH_c({E}.PDPT_JASA[c])",ue="fee",fref="F4",langkah="OP-E3.3",fsli=FS_JASA)

# --- dividen dan bunga ---
R(T3,p_("PAYOUT_INVESTEE"),11,"Rasio pembayaran dividen investee","Investee dividend payout ratio","%","ASUMSI","TARIF",dim="b",langkah="OP-E4.1",src="Kebijakan dividen investee")
R(T3,p_("DPS_MODEL"),11,"Dividen per lembar dari laba, rasio pembayaran, dan lembar beredar","Dividend per unit from profit, payout and units outstanding","Rp/lembar","RUMUS","TARIF",
  f"{E}.LABA_INVESTEE[b] * {P}.PAYOUT_INVESTEE[b] / {P}.LEMBAR_BEREDAR[b]",dim="b",masuk=f"{E}.DPS",langkah="OP-E4.1; OP-E3.1")
R(T3,p_("HASIL_DIVIDEN"),11,"Hasil dividen (dividen dibagi nilai investasi)","Dividend yield","%","RUMUS","TARIF",
  f"{E}.DIVIDEN[b] / AWAL({E}.NILAI_TOTAL[b])",dim="b",ue="div",fref="F1",langkah="OP-E4.2")
R(T3,p_("BUNGA_SURAT_DEPOSITO"),3,"Bunga obligasi dan deposito","Bond and deposit interest","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.BUNGA_SURAT[b]) + L1.15.PDPT_BUNGA",ue="intb",fref="F2",langkah="OP-E4.3",fsli=FS_BG_SURAT,
  cat="Obligasi dari engine; deposito adalah bunga bank di lapis umum")
R(T3,p_("ACUAN_BUNGA"),12,"Suku bunga acuan pinjaman anak","Reference rate on subsidiary loans","%","ASUMSI","TARIF",dim="q",langkah="OP-E3.4")
R(T3,p_("MARGIN_BUNGA"),12,"Margin pinjaman anak","Margin on subsidiary loans","%","ASUMSI","TARIF",dim="q",langkah="OP-E3.4")
R(T3,p_("SUKU_MODEL"),12,"Suku bunga efektif pinjaman anak (acuan dan margin)","Effective rate on subsidiary loans","%","RUMUS","TARIF",
  f"{P}.ACUAN_BUNGA[q] + {P}.MARGIN_BUNGA[q]",dim="q",masuk=f"{E}.SUKU_EFEKTIF",langkah="OP-E3.4")
R(T3,p_("BUNGA_ANAK_TOTAL"),12,"Bunga pinjaman kepada entitas anak","Interest on subsidiary loans","Rp","RUMUS","MEMO",
  f"JUMLAH_q({E}.BUNGA_ANAK[q])",ue="intl",fref="F3",langkah="OP-E4.4",fsli=FS_BG_ANAK)

# --- penilaian ---
R(T3,p_("BAGIAN_LABA_TOTAL"),11,"Bagian laba asosiasi dan ventura bersama","Share of profit of associates and joint ventures","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.BAGIAN_LABA[b])",ue="eq",fref="F5",langkah="OP-E5.3",fsli=FS_EKUITAS)
R(T3,p_("NW_LR_TOTAL"),11,"Perubahan nilai wajar ke laba rugi","Fair value change in profit or loss","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.UBAH_LR[b])",ue="fv",fref="F6",langkah="OP-E5.2",fsli=FS_NWLR)
R(T3,p_("LABA_LEPAS_TOTAL"),11,"Laba (rugi) pelepasan investasi","Gain (loss) on disposal of investments","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.LABA_LEPAS[b])",ue="gain",fref="F7",langkah="OP-E7.3",fsli=FS_LEPAS)
R(T3,p_("TERPULIHKAN"),11,"Jumlah terpulihkan menurut uji penurunan nilai","Recoverable amount per impairment test","Rp","ASUMSI","MEMO",dim="b",langkah="OP-E5.4",
  src="Laporan penilai atau model nilai pakai",cat="Kosong bila tidak ada indikasi penurunan nilai")
R(T3,p_("PENURUNAN_MODEL"),11,"Penurunan nilai (tercatat dikurangi terpulihkan)","Impairment (carrying less recoverable)","Rp","RUMUS","MEMO",
  f"JIKA(KOSONG({P}.TERPULIHKAN[b]), L1.0.NOL, MAKS(L1.0.NOL, {E}.NILAI_SEBELUM_PNY[b] - {P}.TERPULIHKAN[b]))",dim="b",masuk=f"{E}.PENURUNAN_NILAI",langkah="OP-E5.4",fsli=FS_IMP)
R(T3,p_("PENURUNAN_TOTAL"),11,"Penurunan nilai investasi","Impairment of investments","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.BEBAN_PENURUNAN[b]) + JUMLAH_q({E}.BEBAN_CKPN[q])",ue="imp",fref="F9",langkah="OP-E5.4",fsli=FS_IMP)
R(T3,p_("BIAYA_TRANSAKSI_TOTAL"),11,"Biaya transaksi investasi NW_LR dibebankan","Transaction costs expensed for NW_LR investments","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.BEBAN_TRANS[b])",ue="txc",fref="F8",langkah="OP-E2.5",fsli=FS_TRANS)
R(T3,p_("BEBAN_POKOK_INVESTASI"),11,"Beban pokok investasi (penurunan nilai dan biaya transaksi)","Investment cost of income","Rp","RUMUS","MEMO",
  f"{P}.PENURUNAN_TOTAL + {P}.BIAYA_TRANSAKSI_TOTAL",ue="cost",langkah="OP-E5.4",fsli="Beban pokok pendapatan")
R(T3,p_("PDPT_INVESTASI_USAHA"),11,"Pendapatan investasi usaha (dividen, bunga, jasa, ekuitas, nilai wajar, pelepasan)","Operating investment income","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.DIV_PDPT[b]) + {P}.BUNGA_ANAK_TOTAL + JUMLAH_b({E}.BUNGA_SURAT[b]) + {P}.JASA_MANAJEMEN + {P}.BAGIAN_LABA_TOTAL + {P}.NW_LR_TOTAL + {P}.LABA_LEPAS_TOTAL",
  ue="inc",langkah="OP-E4.2",fsli="Pendapatan usaha")
R(T3,p_("LABA_KOTOR_INVESTASI"),3,"Laba kotor: pendapatan investasi neto sebelum biaya pendanaan","Gross profit: net investment income before funding cost","Rp","RUMUS","MEMO",
  f"{P}.PDPT_INVESTASI_USAHA - {P}.BEBAN_POKOK_INVESTASI",ue="m",langkah="OP-E4.2",fsli="Laba kotor",
  cat="Batas HPP: pendapatan investasi usaha dikurangi penurunan nilai dan biaya transaksi; di luar: biaya pendanaan, beban umum induk, pajak")

# --- saldo neraca ---
R(T3,p_("NILAI_PENYERTAAN"),11,"Nilai tercatat penyertaan","Carrying amount of interests","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.NILAI_PNY[b])",ue="book",fref="F13",langkah="OP-E2.3",fsli=FS_PNY)
R(T3,p_("NILAI_INV_NW"),11,"Nilai tercatat investasi nilai wajar","Carrying amount of fair value investments","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.NILAI_NW[b])",fref="F14",langkah="OP-E2.4",fsli=FS_NW)
R(T3,p_("AKUM_OCI_NW"),11,"Akumulasi OCI nilai wajar investasi","Accumulated OCI on fair value investments","Rp","RUMUS","MEMO",
  "L1.13.AKUM_OCI",fref="F15",langkah="OP-E5.2",fsli=FS_OCI,cat="Pemindahan ke saldo laba saat pelepasan NW_OCI belum dimodelkan di lapis umum")
R(T3,p_("POKOK_PINJAMAN_NETO"),12,"Pinjaman kepada entitas anak neto cadangan","Subsidiary loans net of allowance","Rp","RUMUS","MEMO",
  f"JUMLAH_q({E}.POKOK[q]) - JUMLAH_q({E}.CKPN_SALDO[q])",ue="loan",fref="F16",langkah="OP-E3.4",fsli=FS_PINJ)
R(T3,p_("PIUTANG_BERELASI"),14,"Piutang pihak berelasi (tagihan jasa)","Related-party receivables (service billings)","Rp","RUMUS","MEMO",
  "JUMLAH_c(L1.14.PIUTANG[c])",ue="rel",fref="F17",langkah="OP-E3.5",fsli="Piutang pihak berelasi")
R(T3,p_("UTANG_BERELASI"),14,"Utang pihak berelasi (titipan kas anak)","Related-party payables (subsidiary cash deposits)","Rp","RUMUS","MEMO",
  f"{E}.TITIPAN_SALDO",fref="F18",langkah="OP-E3.5",fsli=FS_UTANG_REL)
R(T3,p_("PIUTANG_DIVIDEN_TOTAL"),11,"Piutang dividen","Dividends receivable","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.PIUT_DIV[b])",fref="F19",langkah="OP-E4.5",fsli=FS_PIUT_DIV)

# --- pendanaan induk, pajak, dividen dibayar (lapis umum) ---
R(T3,p_("UTANG_INDUK"),12,"Utang bank dan obligasi induk","Parent bank and bond debt","Rp","RUMUS","MEMO",
  "JUMLAH_f(L1.12.PINJAMAN[f])",ue="lev",fref="F20",langkah="OP-E6.2",fsli="Utang bank dan obligasi")
R(T3,p_("BEBAN_PENDANAAN"),12,"Beban bunga dan keuangan induk","Parent interest and finance cost","Rp","RUMUS","MEMO",
  "JUMLAH_f(L1.12.BUNGA[f])",ue="fund",fref="F10",langkah="OP-E6.3",fsli="Beban bunga dan keuangan")
R(T3,p_("BEBAN_PAJAK"),13,"Beban pajak penghasilan badan","Corporate income tax expense","Rp","RUMUS","MEMO",
  "L1.13.PPH",ue="tax",fref="F11",langkah="OP-E6.5",fsli="Beban pajak penghasilan")
R(T3,p_("PAJAK_FINAL"),13,"Beban pajak final","Final tax expense","Rp","RUMUS","MEMO",
  f"{E}.PPH_FINAL_HITUNG",fref="F12",langkah="OP-E6.6",fsli="Beban pajak final")
R(T3,p_("POS_DI_BAWAH_LABA_KOTOR"),13,"Pos di bawah laba kotor (pendanaan, beban umum, pajak)","Items below gross profit","Rp","RUMUS","MEMO",
  f"L1.15.KEUANGAN + L1.10.TOTAL + L1.13.PPH + L1.13.PPH_FINAL",ue="below",langkah="OP-E6.5",fsli="Analisis")
R(T3,p_("RASIO_BAYAR_DIVIDEN"),13,"Rasio dividen dibayar terhadap laba bersih","Dividends paid to net profit","x","RUMUS","TARIF",
  "L1.13.DIVIDEN / L1.15.LABA_BERSIH",ue="pay",fref="F21",langkah="OP-E6.4",
  cat="Dividen dibayar tunai di lapis umum; utang dividen (diumumkan dikurangi dibayar) belum ada di lapis umum")
R(T3,p_("KAS_AKUISISI"),11,"Kas akuisisi (harga dan biaya transaksi)","Acquisition cash (price and transaction cost)","Rp","RUMUS","MEMO",
  f"JUMLAH_b({E}.HARGA_AKUIS[b]) + JUMLAH_b({E}.TRANS[b])",langkah="OP-E2.6",fsli=FS_PNY)

# --- pembanding nyata (tie T1 sampai T6) ---
R(T3,p_("REK_KORAN_DIVIDEN"),16,"Kas dividen menurut rekening koran","Dividend cash per bank statement","Rp","AKTUAL","ARUS",
  langkah="OP-E4.5",fsli="Kas dan bank",akun="KAS",src="Rekening koran bank induk")
R(T3,p_("CEK_DIVIDEN_KAS"),16,"Cek kas dividen model lawan rekening koran","Dividend cash model vs bank statement check","Rp","CEK","MEMO",
  f"JUMLAH_b({E}.KAS_DIV[b]) - {P}.REK_KORAN_DIVIDEN",tie="T1",langkah="OP-E4.5",
  cat="Hanya bulan AKTUAL; selisih adalah piutang dividen yang jatuh tempo atau dividen belum diterima")
R(T3,p_("EKUITAS_INVESTEE_LAPORAN"),16,"Ekuitas investee menurut laporan investee","Investee equity per investee report","Rp","AKTUAL","SALDO",dim="b",
  langkah="OP-E5.3",fsli=FS_PNY,akun="K13_PENYERTAAN",src="Laporan keuangan investee yang diaudit atau ditinjau")
R(T3,p_("CEK_EKUITAS_LAPORAN"),16,"Cek nilai tercatat EKUITAS lawan ekuitas investee × persentase","Equity method carrying amount vs investee equity share check","Rp","CEK","MEMO",
  f"JUMLAH_b({E}.NILAI_PNY[b: {E}.METODE={EK}]) - JUMLAH_b({P}.EKUITAS_INVESTEE_LAPORAN[b] * {E}.PERSEN[b])",tie="T2",langkah="OP-E5.3",
  cat="Hanya bulan AKTUAL; selisih adalah penyesuaian kebijakan akuntansi atau laba belum direalisasi")
R(T3,p_("HARGA_BURSA"),16,"Harga penutup bursa per lembar","Exchange closing price per unit","Rp/lembar","AKTUAL","TARIF",dim="b",
  langkah="OP-E5.1",src="Data penutupan bursa dan laporan kustodian")
R(T3,p_("NW_GL"),16,"Saldo investasi nilai wajar menurut GL","Fair value investment balance per GL","Rp","AKTUAL","SALDO",dim="b",
  langkah="OP-E5.1",fsli=FS_NW,akun="K13_INV_NW",src="Neraca saldo per investee")
R(T3,p_("CEK_HARGA_BURSA"),16,"Cek lembar × harga bursa lawan saldo GL","Units × exchange price vs GL balance check","Rp","CEK","MEMO",
  f"JUMLAH_b({E}.LEMBAR_AKHIR[b] * {P}.HARGA_BURSA[b]) - JUMLAH_b({P}.NW_GL[b])",tie="T3",langkah="OP-E5.1",
  cat="Hanya bulan AKTUAL; selisih hilang setelah penilaian akhir periode")
R(T3,p_("KONFIRMASI_SALDO_ANAK"),16,"Saldo pinjaman menurut konfirmasi entitas anak","Loan balance per subsidiary confirmation","Rp","AKTUAL","SALDO",dim="q",
  langkah="OP-E3.4",fsli=FS_PINJ,akun="K13_PINJ_ANAK",src="Konfirmasi saldo dari entitas anak")
R(T3,p_("CEK_PINJAMAN_KONFIRMASI"),16,"Cek pokok pinjaman model lawan konfirmasi anak","Loan principal model vs confirmation check","Rp","CEK","MEMO",
  f"JUMLAH_q({E}.POKOK[q]) - JUMLAH_q({P}.KONFIRMASI_SALDO_ANAK[q])",tie="T4",langkah="OP-E3.4",cat="Hanya bulan AKTUAL; selisih adalah transaksi dalam perjalanan")
R(T3,p_("KONFIRMASI_UTANG_INDUK"),16,"Saldo utang induk menurut konfirmasi bank atau wali amanat","Parent debt per bank or trustee confirmation","Rp","AKTUAL","SALDO",
  langkah="OP-E6.2",fsli="Utang bank dan obligasi",akun="UTANG_BANK",src="Konfirmasi bank atau agen wali amanat")
R(T3,p_("CEK_UTANG_INDUK"),16,"Cek saldo utang model lawan konfirmasi","Parent debt model vs confirmation check","Rp","CEK","MEMO",
  f"JUMLAH_f(L1.12.PINJAMAN[f]) - {P}.KONFIRMASI_UTANG_INDUK",tie="T5",langkah="OP-E6.2",cat="Hanya bulan AKTUAL; pembanding dokumen pihak luar")
R(T3,p_("NOTA_BUNGA"),16,"Bunga obligasi dan deposito menurut nota bank dan kustodian","Bond and deposit interest per notices","Rp","AKTUAL","ARUS",
  langkah="OP-E4.3",fsli=FS_BG_SURAT,akun="K13_PDPT_BUNGA_SURAT",src="Nota bunga bank dan laporan kustodian")
R(T3,p_("CEK_BUNGA_NOTA"),16,"Cek bunga model lawan nota bunga","Interest model vs notices check","Rp","CEK","MEMO",
  f"JUMLAH_b({E}.BUNGA_SURAT[b]) + L1.15.PDPT_BUNGA - {P}.NOTA_BUNGA",tie="T6",langkah="OP-E4.3",cat="Hanya bulan AKTUAL; selisih di luar pembulatan diselidiki")

# =====================================================================================
# TULIS
# =====================================================================================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K13.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for k in BARU: w.writerow(AKUN[k])
print("akun baru", len(BARU))

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil, reject, dan susut",
        "8":"penjualan","9":"SDM dan upah","11":"aset tetap dan investasi","12":"sewa, pinjaman, dan pendanaan","13":"pajak dan pungutan",
        "14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
orig = os.path.join(PETA_ASLI, "PETA-OPS-64.orig.csv")
if not os.path.exists(orig): shutil.copy(os.path.join(PETA, "PETA-OPS-64.csv"), orig)
EXTRA = {   # langkah -> baris engine atau lapis umum yang melengkapi baris lapis 3
 "OP-E1.3": [f"{E}.KAP_DANA", f"{E}.CEK_KAP_DANA"],
 "OP-E2.3": [f"{E}.METODE", f"{E}.CEK_METODE_ISIAN"],
 "OP-E2.4": [f"{E}.LEMBAR_BELI", f"{E}.HARGA_BELI", f"{E}.NILAI_NW"],
 "OP-E3.1": [f"{E}.LABA_INVESTEE"],
 "OP-E4.1": [f"{E}.HARI_KAS_DIV"],
 "OP-E4.5": [f"{E}.KAS_DIV", f"{E}.PIUT_DIV"],
 "OP-E5.1": [f"{E}.HARGA_AKHIR"],
 "OP-E5.5": [f"{E}.INVESTEE", "L1.15.LABA_BERSIH"],
 "OP-E6.1": ["L1.12.CAIR", "L1.12.BUNGA_PCT", "L1.12.ANGSURAN"],
 "OP-E7.2": [f"{E}.LEMBAR_JUAL", f"{E}.HARGA_JUAL", f"{E}.HASIL_LEPAS"],
 "OP-E7.5": [f"{E}.HASIL_LEPAS_TOTAL", f"{E}.ARUS_INVESTASI"],
 "OP-E2.6": [f"{E}.KAS_AKUIS"],
 "OP-E3.5": [f"{E}.TITIPAN_SALDO"],
 "OP-E6.6": [f"{E}.PPH_FINAL_HITUNG", f"{E}.PPH_FINAL_KAS", f"{E}.KOREKSI_TOTAL"],
 "OP-E5.2": [f"{E}.UBAH_LR", f"{E}.OCI_NW"],
 "OP-E5.4": [f"{E}.BEBAN_PENURUNAN"],
 "OP-E7.3": [f"{E}.LABA_LEPAS"],
 "OP-E4.2": [f"{E}.DIV_PDPT", f"{E}.CEK_PARTISI_DIV"],
 "OP-E4.4": [f"{E}.BUNGA_ANAK"],
 "OP-E4.3": [f"{E}.BUNGA_SURAT"],
 "OP-E3.3": [f"{E}.PDPT_JASA"],
 "OP-E5.3": [f"{E}.BAGIAN_LABA"],
}
NONKEU = {
 "OP-E1.5": "jenis transaksi (akuisisi, pinjaman, divestasi) menentukan baris input mana yang diisi; tidak menggerakkan angka sendiri",
 "OP-E2.1": "penilaian target dan negosiasi harga; harga yang disepakati masuk lewat harga beli di OP-E2.2 dan OP-E2.4",
 "OP-E3.2": "status kovenan dan risiko adalah pemantauan; batas kapasitas pendanaan diwakili CEK_KAP_DANA, sedangkan rasio kovenan bank di luar templat",
 "OP-E7.1": "target harga dan alasan divestasi adalah keputusan; harga jual yang disepakati masuk lewat OP-E7.2",
}
BELUM_MAN = {
 "OP-E6.4": "utang dividen (diumumkan dikurangi dibayar) belum ada di lapis umum; dividen dibayar tunai lewat L1.13.DIVIDEN. Kandidat naik lapis: dividen diumumkan dan utang dividen di L1.13",
 "OP-E7.4": "akumulasi OCI dimodelkan, tetapi pemindahan akumulasi OCI ke saldo laba saat pelepasan NW_OCI belum ada di lapis umum. Kandidat naik lapis di L1.13.AKUM_OCI",
 "F21": "utang dividen belum ada di lapis umum; baris rasio dividen dibayar tidak mewakili saldo utang dividen. Kandidat naik lapis",
}
all_ids = {r["id"] for rs in ROWS.values() for r in rs}
l1_ids = {r["id"] for r in csv.DictReader(open(os.path.join(BP, "registry-L1.csv"), encoding="utf-8"))}
l3 = ROWS[T3]; idx = {}
for r in l3:
    if r["tipe"] == "DIMENSI": continue
    for t in toks(r["langkah"]): idx.setdefault(t, []).append(r["id"])
    for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r["id"])
    for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r["id"])
for k, v in EXTRA.items():
    for x in v:
        if x not in all_ids and x not in l1_ids: raise SystemExit(f"EXTRA merujuk baris tidak ada: {x}")
bagian_of = {r["id"]: r["bagian"] for rs in ROWS.values() for r in rs}
rin = list(csv.DictReader(open(orig, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
for p in rin:
    lk = p["langkah"]
    ids = list(dict.fromkeys(idx.get(lk, []) + [x for x in EXTRA.get(lk, []) if x not in idx.get(lk, [])]))
    if lk in BELUM_MAN:
        p["baris_bp"] = "; ".join(ids); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[lk]; belum.append(lk)
    elif ids:
        p["baris_bp"] = "; ".join(ids); p["status"] = "TERPETAKAN"; p["catatan"] = ""
        bag = [str(bagian_of[x]) for x in ids if x in bagian_of]
        if bag:
            b = max(sorted(set(bag)), key=bag.count); p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
    elif lk in NONKEU:
        p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[lk]
    else:
        p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris untuk langkah ini"; belum.append(lk)
with open(os.path.join(PETA, "PETA-OPS-64.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
from collections import Counter
print("PETA OPS-64", len(rin), dict(Counter(p["status"] for p in rin)), "belum:", belum)
