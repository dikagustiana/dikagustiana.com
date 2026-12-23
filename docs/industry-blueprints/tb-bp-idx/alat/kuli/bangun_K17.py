"""K17: lapis 3 OPS-75 (konsesi tol, rel, dan bandara; engine E5 dengan blok konsesi), akun tambahan K17, dan PETA.
Tanpa angka bisnis. Menulis registry-L3-OPS-75.csv, akun-tambahan-K17.csv, PETA-OPS-75.csv.
Akun diambil dari alat/tambal_e5_blok.py (sumber tunggal). Urutan di bangun_semua.sh: skrip kuli ini, lalu tambal_e5_blok.py, lalu tambal_engine.py.
Pakai: python3 -I bangun_K17.py [folder_bp] [folder_peta]"""
import csv, os, re, sys, importlib.util

BP = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/kerja/bp"
PETA = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]

sp = importlib.util.spec_from_file_location("tambal_e5_blok", "/home/claude/alat/tambal_e5_blok.py")
TB = importlib.util.module_from_spec(sp); sp.loader.exec_module(TB)
AKUN = {}
for f in [os.path.join(BP, "akun-tb-usulan.csv")]:
    for a in csv.DictReader(open(f, encoding="utf-8")): AKUN[a["kunci"]] = dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"])
BARU = []
for kunci, nama, lapis, jenis in TB.AKUN:
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis); BARU.append(kunci)

ROWS = []
def R(id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", masuk="", ue="", fref="", tie="", langkah="",
      fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    ROWS.append(dict(id=id, lapis=3, bagian=bag, label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
        rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi="", masuk_ke=masuk, ue_node=ue, fsli_ref=fref, tie_ref=tie,
        langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

P = "L3.OPS75"; E = "L2.E5."
def d(nm, lid, len_, dim, masuk, lk, cat):
    R(f"{P}.{nm}", 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)
def a(nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", sifat="", cat="", bag=3):
    R(f"{P}.{nm}", bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=masuk, ue=ue, sifat=sifat, cat=cat)
def f(nm, lid, len_, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", fsli="", cat="", bag=3):
    R(f"{P}.{nm}", bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, fsli=fsli, cat=cat)
def k(nm, lid, len_, sat, ars, dim, lk, src, akun="", fsli="", cat=""):
    R(f"{P}.{nm}", 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, akun=akun, fsli=fsli, cat=cat)
def c(nm, lid, len_, rumus, dim, lk, tie="", cat="", sat="Rp"):
    R(f"{P}.{nm}", 16, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=lk, cat=cat)

TL = "t=kapasitas lajur jalan atau rel"; TT = "t=kapasitas terminal dan landasan"; TK = "t=ruang komersial"
CUE = "c=pengguna uang elektronik"; CSEWA = "c=penyewa komersial"
QOM = "q=bagi hasil omzet penyewa"
L = P + ".LALIN_TOTAL"
def bagi(num, den):  # pembagian dengan penjaga penyebut kosong
    return f"JIKA(SAMA({den}, L1.0.NOL), L1.0.NOL, ({num}) / {den})"

# ============================ dimensi ============================
d("UNIT_TIPE", "Jenis kapasitas konsesi", "Concession capacity types", "t", E + "UNIT_TIPE", "OP-E1.1",
  "kapasitas lajur jalan atau rel; kapasitas terminal dan landasan; ruang komersial")
d("KANAL", "Kanal pendapatan konsesi", "Concession revenue channels", "c", E + "KANAL", "OP-E3.1",
  "pengguna tunai; pengguna uang elektronik; maskapai dan operator kereta; penyewa komersial; pemberi konsesi; konstruksi")
d("LAYANAN", "Lini pendapatan tambahan", "Additional revenue lines", "q", E + "LAYANAN", "OP-E4.2",
  "bagi hasil omzet penyewa")
d("BAHAN", "Material pemeliharaan", "Maintenance materials", "m", E + "BAHAN", "OP-E5.2",
  "material pemeliharaan jalan dan rel")
d("JENIS_ENERGI", "Energi operasi", "Operating energy", "j", E + "JENIS_ENERGI", "OP-E5.2",
  "listrik dan bahan bakar operasi")
d("KONSESI", "Perjanjian konsesi", "Concession agreements", "o", E + "KONSESI", "OP-E1.1",
  "konsesi jalan tol; konsesi jalur rel; konsesi bandara")

# ============================ kapasitas dan lalu lintas (OP-E3, OP-E5.1) ============================
a("LAJUR_KM", "Panjang jalan atau rel dalam lajur-km", "Road or track length in lane-km", "unit", "KUANTITAS", "-", "OP-E5.1", masuk=f"{E}UNIT_FISIK[{TL}]", ue="cap")
a("KAP_TERMINAL", "Unit kapasitas terminal dan landasan", "Terminal and runway capacity units", "unit", "KUANTITAS", "-", "OP-E3.6", masuk=f"{E}UNIT_FISIK[{TT}]")
a("RUANG_SEWA", "Ruang komersial tersedia", "Commercial space available", "unit", "KUANTITAS", "-", "OP-E4.1", masuk=f"{E}UNIT_FISIK[{TK}]", ue="oc", cat="Dalam m² sewa")
a("PUTARAN_HARI", "Lalu lintas maksimum per unit kapasitas per hari", "Peak traffic per capacity unit per day", "putaran/hari", "TARIF", "t", "OP-E3.6", masuk=E + "PUTARAN[t]", cat="Kapasitas desain; ruang komersial memakai putaran sewa per hari")
a("LALIN_DIMINTA", "Lalu lintas atau sewa diminta", "Traffic or lease demand", "unit-waktu", "KUANTITAS", "t,c", "OP-E3.1", masuk=E + "PERMINTAAN[t,c]", cat="Transaksi per golongan, pergerakan pesawat atau penumpang, kereta-km; m²-hari untuk ruang komersial")
a("TARIF_LAMA", "Tarif berlaku sebelum penyesuaian", "Tariff before adjustment", "Rp/unit-waktu", "TARIF", "t,c", "OP-E1.2", sifat="VAR")
a("TARIF_USUL", "Tarif usulan penyesuaian", "Proposed adjusted tariff", "Rp/unit-waktu", "TARIF", "t,c", "OP-E1.2", sifat="VAR", cat="Kosong bila tidak ada usulan berlaku pada bulan ini; tarif lama tetap dipakai sampai regulator menetapkan tanggal berlaku")
f("KENAIKAN_TARIF", "Kenaikan tarif usul terhadap tarif lama", "Proposed tariff increase", "%", "TARIF",
  f"JIKA(KOSONG({P}.TARIF_LAMA[t,c]), L1.0.NOL, {P}.TARIF_USUL[t,c] / {P}.TARIF_LAMA[t,c] - L1.0.SATU)", "t,c", "OP-E1.2", ue="ad")
f("TARIF_BERLAKU", "Tarif aktif per golongan atau jenis pelayanan", "Active tariff by class", "Rp/unit-waktu", "TARIF",
  f"JIKA(KOSONG({P}.TARIF_USUL[t,c]), {P}.TARIF_LAMA[t,c], {P}.TARIF_USUL[t,c])", "t,c", "OP-E1.5", masuk=E + "TARIF[t,c]", ue="tf",
  cat="Tarif yang dikunci di sistem pungutan; golongan dan tarif tidak diubah di tengah periode")
a("SELISIH_TARIF_TUNDA", "Selisih tarif akibat penundaan penyesuaian", "Tariff gap from delayed adjustment", "Rp/unit-waktu", "TARIF", "t,c", "OP-E1.4", masuk=E + "TARIF_SELISIH[t,c]", sifat="VAR",
  cat="Dasar klaim kompensasi bila perjanjian mengatur")
a("DISKON_LANGGANAN", "Potongan tarif langganan dan program", "Subscription and programme discount", "%", "TARIF", "t,c", "OP-E3.2", masuk=E + "DISKON_PCT[t,c]")
a("KEBOCORAN_PCT", "Porsi transaksi tanpa bayar dan kartu gagal", "Unpaid and failed-card transaction share", "%", "TARIF", "t,c", "OP-E3.5", masuk=E + "KLAIM_PCT[t,c]", sifat="VAR",
  cat="Mengurangi pendapatan bersih; penagihan ulang diakui bila berhasil")
a("MIN_TAGIH_KONTRAK", "Minimum yang ditagih per kontrak", "Contract minimum billing", "unit-waktu", "KUANTITAS", "t,c", "OP-E4.2", masuk=E + "MIN_TAGIH[t,c]", cat="Dasar sewa komersial minimum")
a("OMZET_PER_RUANG", "Omzet penyewa per unit ruang tersewa", "Tenant turnover per leased unit", "satuan layanan/unit-waktu", "KUANTITAS", "-", "OP-E4.2",
  masuk=f"{E}INTENSITAS[{QOM},{TK}]", cat="Dasar bagi hasil omzet")
a("PERSEN_OMZET", "Persen bagi hasil omzet kepada konsesi", "Turnover share rate to concessionaire", "Rp/satuan layanan", "TARIF", "-", "OP-E4.2",
  masuk=f"{E}TARIF_LAYANAN[{QOM},{CSEWA}]", cat="Tarif per satuan omzet yang dilaporkan penyewa")
a("TERIMA_MUKA_KANAL", "Sewa, tiket, dan langganan diterima di muka", "Prepaid rent, ticket and subscription receipts", "Rp", "MEMO", "c", "OP-E4.3", masuk=E + "TERIMA_MUKA[c]",
  cat="Dicatat sebagai pendapatan ditangguhkan dan diakui garis lurus")
a("MASA_MUKA_KANAL", "Masa pengakuan penerimaan di muka", "Recognition period of prepaid receipts", "bulan", "KUANTITAS", "c", "OP-E4.3", masuk=E + "MASA_MUKA[c]")
a("JAMINAN_TERIMA", "Jaminan sewa diterima", "Lease deposits received", "Rp", "MEMO", "c", "OP-E4.2", masuk=E + "DEPOSIT_TERIMA[c]")
a("JAMINAN_KEMBALI", "Jaminan sewa dikembalikan", "Lease deposits returned", "Rp", "MEMO", "c", "OP-E4.5", masuk=E + "DEPOSIT_KEMBALI[c]")
a("HARI_TAGIH_KOMERSIAL", "Hari layanan selesai belum bernota", "Days of service not yet invoiced", "hari", "KUANTITAS", "c", "OP-E4.3", masuk=E + "HARI_BELUM_TAGIH[c]")

# ============================ biaya operasi dan pemeliharaan rutin (OP-E5) ============================
a("JAM_ORANG_UNIT", "Jam kerja operasi per unit kapasitas terjual", "Operating labour hours per unit sold", "jam/unit-waktu", "TARIF", "t", "OP-E5.2", masuk=E + "JAM_ORANG_UNIT[t]", sifat="VAR")
a("JAM_ALAT_UNIT", "Jam alat per unit kapasitas terjual", "Equipment hours per unit sold", "jam/unit-waktu", "TARIF", "t", "OP-E5.2", masuk=E + "JAM_ALAT_UNIT[t]", sifat="SEMI")
a("PAKAI_MATERIAL", "Pemakaian material pemeliharaan per unit terjual", "Maintenance material use per unit sold", "satuan/unit-waktu", "TARIF", "t,m", "OP-E5.2", masuk=E + "RESEP_UNIT[t,m]", sifat="VAR")
a("HARGA_MATERIAL", "Harga material pemeliharaan", "Maintenance material price", "Rp/satuan", "TARIF", "m", "OP-E5.2", masuk=E + "HARGA_LOKAL[m]")
a("ENERGI_PER_UNIT", "Energi operasi per unit terjual", "Operating energy per unit sold", "satuan energi/unit-waktu", "TARIF", "t,j", "OP-E5.6", masuk=E + "ENERGI_UNIT[t,j]", sifat="VAR")
a("HARGA_ENERGI_OPS", "Harga energi operasi", "Operating energy price", "Rp/satuan energi", "TARIF", "j", "OP-E5.6", masuk=E + "HARGA_ENERGI[j]")
a("LISTRIK_FASILITAS", "Listrik dan energi fasilitas tetap", "Facility power", "Rp", "MEMO", "-", "OP-E5.6", masuk=E + "POOL_LISTRIK_DASAR", sifat="SEMI")
a("AIR_FASILITAS", "Air dan utilitas fasilitas", "Facility water and utilities", "Rp", "MEMO", "-", "OP-E5.6", masuk=E + "POOL_AIR_DASAR", sifat="SEMI")
a("PEML_ALAT_RUTIN", "Pemeliharaan rutin alat tol, sinyal, dan sistem", "Routine upkeep of tolling, signalling and systems", "Rp", "MEMO", "-", "OP-E5.1", masuk=E + "POOL_PEML_ALAT_DASAR", sifat="SEMI")
a("PEML_JALAN_REL", "Pemeliharaan rutin perkerasan, jalur, dan terminal", "Routine upkeep of pavement, track and terminals", "Rp", "MEMO", "-", "OP-E5.1", masuk=E + "POOL_PEML_BANG_DASAR", sifat="TETAP")
a("KEAMANAN_KEBERSIHAN", "Keamanan dan kebersihan fasilitas", "Facility security and cleaning", "Rp", "MEMO", "-", "OP-E5.6", masuk=E + "POOL_KEBERSIHAN_DASAR", sifat="TETAP")
a("KESELAMATAN_LAYANAN", "Keselamatan dan mutu layanan", "Safety and service quality", "Rp", "MEMO", "-", "OP-E5.2", masuk=E + "POOL_MUTU_DASAR", sifat="TETAP")
a("ASURANSI_ASET", "Asuransi aset konsesi", "Concession asset insurance", "Rp", "MEMO", "-", "OP-E5.6", masuk=E + "POOL_ASURANSI_DASAR", sifat="TETAP")
a("UTIL_NORMAL", "Utilisasi normal kapasitas", "Normal capacity utilisation", "%", "TARIF", "-", "OP-E3.6", masuk=E + "OKUPANSI_NORMAL")

# ============================ blok konsesi: pembangunan, model akuntansi (OP-E2) ============================
a("MODE_AKUNTANSI", "Model akuntansi konsesi", "Concession accounting model", "teks", "TEKS", "o", "OP-E2.3", masuk=E + "MODE_KONSESI",
  cat="ASET_TAKBERWUJUD, ASET_KEUANGAN, atau CAMPURAN menurut standar perjanjian konsesi jasa; hanya label untuk cek mode, jurnal digerakkan oleh porsi dijamin")
a("PORSI_JAMINAN", "Porsi nilai konstruksi yang dijamin pemberi konsesi", "Share of construction value guaranteed by grantor", "%", "TARIF", "o", "OP-E2.3", masuk=E + "PORSI_DIJAMIN",
  cat="Kosong = aset takberwujud; penuh = aset keuangan; di antaranya = campuran")
a("BIAYA_SERTIFIKAT", "Biaya konstruksi menurut sertifikat kemajuan", "Construction cost per progress certificate", "Rp", "MEMO", "o", "OP-E2.2", masuk=E + "BIAYA_KONSTRUKSI",
  cat="Dibebankan sekali sebagai beban konstruksi; tidak lewat pembelian persediaan")
a("MARGIN_KONSTR", "Margin konstruksi atas biaya", "Construction margin on cost", "%", "TARIF", "o", "OP-E2.3", masuk=E + "MARGIN_KONSTRUKSI", ue="cs",
  cat="Pendapatan konstruksi = biaya dikali faktor margin menurut nilai wajar jasa konstruksi")
a("PORSI_KANAL_KONSTRUKSI", "Porsi pendapatan konstruksi per kanal", "Construction revenue share by channel", "%", "TARIF", "c", "OP-E2.3", masuk=E + "PORSI_KANAL_KONSTR",
  cat="Isi seluruhnya pada kanal konstruksi; komisi kanal pada baris lapis umum harus kosong untuk kanal ini")
a("HARI_UTANG_KONTRAKTOR", "Hari utang kontraktor konstruksi", "Construction contractor payable days", "hari", "KUANTITAS", "-", "OP-E2.2", masuk=E + "HARI_BAYAR_KONTRAKTOR")
a("TARIF_BUNGA_KAPITAL", "Tingkat kapitalisasi bunga selama pembangunan", "Interest capitalisation rate during construction", "%", "TARIF", "o", "OP-E2.2", masuk=E + "TARIF_KAPITAL",
  cat="Dibatasi bunga pinjaman lapis umum; selisih lebih ditandai cek")
a("PORSI_LALIN_KONSESI", "Porsi lalu lintas milik konsesi", "Concession share of traffic", "%", "TARIF", "o", "OP-E2.6", masuk=E + "PORSI_LALIN",
  cat="Dasar pembagian lalu lintas ke tiap perjanjian untuk amortisasi dan bagi hasil")
a("SISA_LALIN_PROYEKSI", "Sisa lalu lintas proyeksi termasuk bulan ini", "Remaining projected traffic incl. this month", "unit-waktu", "KUANTITAS", "o", "OP-E1.6", masuk=E + "SISA_LALIN",
  cat="Dari model pendapatan sepanjang sisa masa; kosong berarti aset belum beroperasi dan belum diamortisasi")
a("SISA_BULAN_MASA", "Sisa bulan masa konsesi termasuk bulan ini", "Remaining concession months incl. this month", "bulan", "KUANTITAS", "o", "OP-E1.1", masuk=E + "SISA_BULAN",
  cat="Bernilai bulan tunggal di bulan terakhir masa; saldo hak dan piutang konsesi harus habis")
a("SUKU_EFEKTIF", "Suku bunga efektif piutang konsesi", "Effective interest rate of concession receivable", "%", "TARIF", "o", "OP-E6.7", masuk=E + "TARIF_EFEKTIF")
a("PEMBAYARAN_KETERSEDIAAN", "Pembayaran ketersediaan diterima", "Availability payments received", "Rp", "MEMO", "o", "OP-E6.7", masuk=E + "TERIMA_KETERSEDIAAN")

# ============================ blok konsesi: pemberi konsesi (OP-E6) ============================
a("PERSEN_BAGI_HASIL", "Persen bagi hasil pendapatan kepada pemberi konsesi", "Revenue share rate to grantor", "%", "TARIF", "o", "OP-E6.1", masuk=E + "PCT_BAGI", ue="sh")
a("KEWAJIBAN_TETAP", "Kewajiban pembayaran tetap diakui pada nilai kini", "Fixed payment obligation recognised at present value", "Rp", "MEMO", "o", "OP-E6.2", masuk=E + "KEWAJIBAN_KONSESI")
a("TARIF_AKRESI", "Tingkat akresi liabilitas konsesi", "Concession liability accretion rate", "%", "TARIF", "o", "OP-E6.2", masuk=E + "TARIF_AKRESI_LIAB", ue="ak")
a("BAYAR_TETAP", "Pembayaran tetap kepada pemberi konsesi", "Fixed payment to grantor", "Rp", "MEMO", "o", "OP-E6.2", masuk=E + "BAYAR_KONSESI")
a("KLAIM_KOMP", "Klaim kompensasi dan subsidi diakui", "Compensation and subsidy claims recognised", "Rp", "MEMO", "o", "OP-E6.3", masuk=E + "KLAIM_KOMPENSASI", ue="cp",
  cat="Hanya bagian yang penerimaannya pasti; bagian ditunda tidak masuk")
a("PORSI_KANAL_KOMPENSASI", "Porsi pendapatan kompensasi per kanal", "Compensation revenue share by channel", "%", "TARIF", "c", "OP-E6.3", masuk=E + "PORSI_KANAL_KOMP",
  cat="Isi seluruhnya pada kanal pemberi konsesi")
a("TERIMA_KOMP", "Kompensasi diterima kas", "Compensation received in cash", "Rp", "MEMO", "o", "OP-E6.5", masuk=E + "TERIMA_KOMPENSASI")

# ============================ provisi pemeliharaan besar, denda, biaya pembayaran (OP-E5, OP-E3) ============================
a("ESTIMASI_BESAR", "Estimasi biaya pemeliharaan besar siklus berjalan", "Major maintenance estimate for current cycle", "Rp", "MEMO", "o", "OP-E5.3", masuk=E + "ESTIMASI_PEML")
a("SIKLUS_PEML", "Panjang siklus pemeliharaan besar", "Major maintenance cycle length", "bulan", "KUANTITAS", "o", "OP-E5.3", masuk=E + "SIKLUS_BULAN", ue="mp")
a("DISKONTO_PEML", "Tingkat diskonto provisi", "Provision discount rate", "%", "TARIF", "o", "OP-E5.3", masuk=E + "DISKONTO_PROVISI")
a("PEKERJAAN_BESAR", "Pekerjaan pemeliharaan besar dibayar", "Major maintenance work paid", "Rp", "MEMO", "o", "OP-E5.3", masuk=E + "PAKAI_PROVISI",
  cat="Memakai saldo provisi; PPN masukan lewat dasar PPN masukan engine")
a("HARI_LANGGAR", "Hari pelanggaran standar pelayanan minimal", "Days below minimum service standard", "hari", "KUANTITAS", "o", "OP-E5.5", masuk=E + "HARI_PELANGGARAN")
a("DENDA_PER_HARI", "Denda per hari pelanggaran", "Penalty per day of breach", "Rp/hari", "TARIF", "o", "OP-E5.5", masuk=E + "DENDA_HARI")
a("PERSEN_BIAYA_PENERBIT", "Biaya layanan pembayaran atas pendapatan kanal", "Payment service fee on channel revenue", "%", "TARIF", "c", "OP-E3.3", masuk=E + "PCT_BIAYA_BAYAR")

# ============================ simpul pohon UE ============================
f("LALIN_TOTAL", "Lalu lintas total (kendaraan, penumpang, atau kereta-km)", "Total traffic", "unit-waktu", "KUANTITAS",
  f"JUMLAH_c({E}TERJUAL[{TL},c]) + JUMLAH_c({E}TERJUAL[{TT},c])", "-", "OP-E3.1; OP-E3.6", ue="vol", cat="Ruang komersial tidak masuk lalu lintas")
f("UTILISASI_KAP", "Utilisasi kapasitas: lalu lintas terhadap kapasitas desain", "Capacity utilisation", "%", "TARIF",
  bagi(L, f"({E}KAP_BULAN[{TL}] + {E}KAP_BULAN[{TT}])"), "-", "OP-E3.6", ue="cap")
f("KOMPOSISI_GOLONGAN", "Komposisi lalu lintas per kanal pengguna", "Traffic mix by channel", "%", "TARIF",
  bagi(f"{E}TERJUAL[{TL},c] + {E}TERJUAL[{TT},c]", L), "c", "OP-E3.1", ue="mix")
f("OKUPANSI_KOMERSIAL", "Okupansi area komersial", "Commercial space occupancy", "%", "TARIF", f"{E}OKUPANSI[{TK}]", "-", "OP-E4.1", ue="oc")
f("TARIF_RATA_TERTIMBANG", "Tarif rata-rata tertimbang per unit lalu lintas", "Weighted average tariff", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_c({E}PDPT_NETO[{TL},c]) + JUMLAH_c({E}PDPT_NETO[{TT},c])", L), "-", "OP-E1.5; OP-E3.2", ue="tf")
f("KOMERSIAL_PER_UNIT", "Pendapatan komersial per unit lalu lintas", "Commercial revenue per traffic unit", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_c({E}PDPT_NETO[{TK},c]) + JUMLAH_q(JUMLAH_c({E}PDPT_LAYANAN[q,c]))", L), "-", "OP-E4.6", ue="cm")
f("KOMPENSASI_PER_UNIT", "Kompensasi dan subsidi per unit lalu lintas", "Compensation per traffic unit", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_c({E}PDPT_KOMP_C[c])", L), "-", "OP-E6.3", ue="cp")
f("BUNGA_PER_UNIT", "Pendapatan bunga efektif per unit lalu lintas", "Effective interest income per traffic unit", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_o({E}BUNGA_EFEKTIF[o])", L), "-", "OP-E6.7", ue="bi")
f("YIELD_UNIT", "Yield per unit lalu lintas", "Yield per traffic unit", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_c({E}PDPT_NETO_KANAL[c]) + JUMLAH_c({E}PDPT_KOMP_C[c]) + JUMLAH_o({E}BUNGA_EFEKTIF[o])", L), "-", "OP-E7.1; OP-E7.2", ue="y",
  cat="Pendapatan konstruksi nonkas tidak termasuk yield")
f("BIAYA_UNIT", "Biaya per unit lalu lintas dalam batas beban pokok", "Cost per traffic unit within cost of revenue", "Rp/unit-waktu", "TARIF",
  bagi(f"{E}IF_HPP - JUMLAH_o({E}BIAYA_KONSTRUKSI[o])", L), "-", "OP-E5.6", ue="c", cat="Beban konstruksi nonkas dikeluarkan")
f("LABA_KOTOR_UNIT", "Laba kotor per unit lalu lintas", "Gross profit per traffic unit", "Rp/unit-waktu", "TARIF",
  f"{P}.YIELD_UNIT - {P}.BIAYA_UNIT", "-", "OP-E7.2", ue="m")
f("AMORT_PER_UNIT", "Amortisasi hak konsesi per unit lalu lintas", "Concession right amortisation per traffic unit", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_o({E}AMORT_HAK[o])", L), "-", "OP-E2.6", ue="am")
f("PEML_RUTIN_LAJUR", "Pemeliharaan rutin per lajur-km", "Routine maintenance per lane-km", "Rp/unit", "TARIF",
  bagi(f"JUMLAH_m({E}BIAYA_BAHAN_T[{TL},m]) + {E}POOL_PEML_BANG + {E}POOL_PEML_ALAT", f"{E}UNIT_TERSEDIA[{TL}]"), "-", "OP-E5.1; OP-E5.6", ue="mr")
f("PROVISI_TAHUN", "Provisi pemeliharaan besar per tahun", "Major maintenance provision per year", "Rp", "MEMO",
  f"JUMLAH_o({E}TAMBAH_PROVISI[o]) * L1.0.BULAN_PER_TAHUN", "-", "OP-E5.3", ue="mp", fsli="Analisis")
f("PERSEN_BAGI_EFEKTIF", "Bagi hasil terhadap pendapatan kanal", "Revenue share to channel revenue", "%", "TARIF",
  bagi(f"JUMLAH_o({E}BAGI_HASIL[o])", f"JUMLAH_c({E}PDPT_NETO_KANAL[c])"), "-", "OP-E6.1", ue="sh")
f("MEMO_KONSTRUKSI", "Margin konstruksi nonkas (memo di luar yield)", "Non-cash construction margin memo", "Rp", "MEMO",
  f"JUMLAH_o({E}PDPT_KONSTRUKSI[o] - {E}BIAYA_KONSTRUKSI[o])", "-", "OP-E2.3", ue="cs", fsli="Analisis")
f("OPERASI_PER_UNIT", "Gaji, energi, dan operasi per unit lalu lintas", "Payroll, energy and operations per traffic unit", "Rp/unit-waktu", "TARIF",
  bagi(f"JUMLAH_t({E}UPAH_T[t]) + JUMLAH_t({E}ENERGI_T[t]) + {E}POOL_TUNAI", L), "-", "OP-E5.6", ue="go")
f("MEMO_AKRESI", "Akresi liabilitas konsesi dan provisi (memo di luar laba kotor)", "Accretion memo outside gross profit", "Rp", "MEMO",
  f"JUMLAH_o({E}AKRESI_LIAB[o] + {E}AKRESI_PROVISI[o])", "-", "OP-E5.3; OP-E6.2", ue="ak", fsli="Analisis")
k("TAK_BAYAR_AKTUAL", "Transaksi tanpa bayar dan kartu gagal menurut rekap", "Unpaid and failed-card transactions per recap", "unit-waktu", "KUANTITAS", "-",
  "OP-E3.5", "Rekap transaksi tanpa bayar dan kartu gagal per gerbang")
c("CEK_KEBOCORAN", "Cek transaksi tak terbayar model sama dengan rekap", "Unpaid transactions model vs recap",
  f"JUMLAH_c({E}TERJUAL[{TL},c] * {E}KLAIM_PCT[{TL},c]) + JUMLAH_c({E}TERJUAL[{TT},c] * {E}KLAIM_PCT[{TT},c]) - {P}.TAK_BAYAR_AKTUAL", "-", "OP-E3.5", sat="unit-waktu",
  cat="Selisih ditelusuri ke penagihan ulang atau penghapusan")
f("RASIO_KEBOCORAN", "Kebocoran pendapatan: transaksi tak terbayar terhadap total", "Revenue leakage ratio", "%", "TARIF",
  bagi(f"{P}.TAK_BAYAR_AKTUAL", L), "-", "OP-E3.5", ue="lk")

f("BIAYA_PER_UKURAN", "Biaya konstruksi per ukuran fisik: lajur-km dan unit terminal", "Construction cost per physical unit", "Rp/unit", "TARIF",
  bagi(f"JUMLAH_o({E}BIAYA_KONSTRUKSI[o])", f"({E}UNIT_FISIK[{TL}] + {E}UNIT_FISIK[{TT}])"), "-", "OP-E2.1")
f("SISA_MASA", "Sisa masa konsesi dalam bulan", "Remaining concession term in months", "bulan", "KUANTITAS", f"{E}SISA_BULAN[o]", "o", "OP-E6.6",
  cat="Dasar rencana serah kembali aset dan kondisi aset yang diwajibkan saat berakhir")

# ============================ peta FSLI F1..F25 ============================
FS = "Pendapatan usaha"
f("F_ADP", "Aset konsesi dalam pengerjaan", "Concession assets under construction", "Rp", "SUBTOTAL",
  f"JUMLAH_o(JIKA(KOSONG({E}SISA_LALIN[o]), {E}SALDO_HAK[o], L1.0.NOL))", "-", "OP-E2.2", fr="F1", fsli="Aset konsesi dalam pengerjaan",
  cat="Hak yang belum diamortisasi karena sisa lalu lintas belum diisi")
f("F_PDPT_KONSTRUKSI", "Pendapatan konstruksi nonkas", "Non-cash construction revenue", "Rp", "SUBTOTAL", f"JUMLAH_o({E}PDPT_KONSTRUKSI[o])", "-", "OP-E2.3", fr="F2", fsli="Pendapatan konstruksi nonkas")
f("F_BEBAN_KONSTRUKSI", "Beban konstruksi", "Construction expense", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BIAYA_KONSTRUKSI[o])", "-", "OP-E2.3", fr="F3", fsli="Beban konstruksi")
f("F_HAK", "Hak pengusahaan jalan tol, rel, dan bandara", "Concession right", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_HAK[o]) - {P}.F_ADP", "-", "OP-E2.3; OP-E2.6", fr="F4", fsli="Hak pengusahaan jalan tol, rel, dan bandara")
f("F_ASET_KEUANGAN", "Aset keuangan konsesi", "Concession financial asset", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PIUT_KONS[o])", "-", "OP-E2.3; OP-E6.7", fr="F5", fsli="Aset keuangan konsesi")
f("F_AMORT", "Beban amortisasi hak konsesi", "Concession right amortisation", "Rp", "SUBTOTAL", f"JUMLAH_o({E}AMORT_HAK[o])", "-", "OP-E2.6", fr="F6", fsli="Beban amortisasi hak konsesi")
f("F_TOL", "Pendapatan tarif jalan tol dan jalur rel", "Toll and track tariff revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_NETO[{TL},c])", "-", "OP-E3.2; OP-E7.2", fr="F7", fsli="Pendapatan usaha – tarif tol")
f("F_AERO", "Pendapatan aeronautika", "Aeronautical revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_NETO[{TT},c])", "-", "OP-E3.2; OP-E7.2", fr="F8", fsli="Pendapatan usaha – aeronautika")
f("F_KOMERSIAL", "Pendapatan komersial dan non-aeronautika", "Commercial and non-aeronautical revenue", "Rp", "SUBTOTAL",
  f"JUMLAH_c({E}PDPT_NETO[{TK},c]) + JUMLAH_q(JUMLAH_c({E}PDPT_LAYANAN[q,c]))", "-", "OP-E4.3; OP-E7.2", fr="F9", fsli="Pendapatan usaha – komersial dan non-aeronautika")
f("F_KOMPENSASI", "Pendapatan kompensasi dan subsidi", "Compensation and subsidy revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}PDPT_KOMP_C[c])", "-", "OP-E6.3", fr="F10", fsli="Pendapatan usaha – kompensasi dan subsidi")
f("F_PIUT_KOMP", "Piutang kompensasi pemberi konsesi", "Compensation receivable", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PIUT_KOMP[o])", "-", "OP-E1.4; OP-E6.3; OP-E6.5", fr="F11", fsli="Piutang kompensasi pemberi konsesi")
f("F_PIUT_PENERBIT", "Piutang dari penerbit uang elektronik", "Issuer receivable", "Rp", "SUBTOTAL", f"L1.14.PIUTANG[{CUE}]", "-", "OP-E3.3; OP-E7.5", fr="F12", fsli="Piutang dari penerbit uang elektronik")
f("F_CKPN", "Beban penurunan nilai piutang transaksi dan komersial", "Receivable impairment expense", "Rp", "SUBTOTAL", "L1.14.CKPN_BEBAN", "-", "OP-E3.5; OP-E4.5", fr="F13", fsli="Beban penurunan nilai piutang transaksi dan komersial")
f("F_PEML_RUTIN", "Pemeliharaan rutin", "Routine maintenance", "Rp", "SUBTOTAL",
  f"JUMLAH_t(JUMLAH_m({E}BIAYA_BAHAN_T[t,m])) + {E}POOL_PEML_ALAT + {E}POOL_PEML_BANG", "-", "OP-E5.2", fr="F14", fsli="Beban pokok pendapatan – pemeliharaan rutin")
f("F_PEML_PERIODIK", "Pemeliharaan periodik", "Periodic maintenance", "Rp", "SUBTOTAL", f"JUMLAH_o({E}TAMBAH_PROVISI[o])", "-", "OP-E5.3", fr="F15", fsli="Beban pokok pendapatan – pemeliharaan periodik")
f("F_DENDA", "Beban denda pelayanan", "Service penalty expense", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BEBAN_DENDA[o])", "-", "OP-E5.5", fr="F16", fsli="Beban denda pelayanan")
f("F_BAGI_HASIL", "Beban hak konsesi dan bagi hasil", "Revenue share expense", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BAGI_HASIL[o])", "-", "OP-E6.1", fr="F17", fsli="Beban hak konsesi dan bagi hasil")
f("F_LIAB_KONSESI", "Utang kepada pemberi konsesi dan liabilitas konsesi", "Grantor payable and concession liability", "Rp", "SUBTOTAL",
  f"JUMLAH_o({E}SALDO_UTANG_BAGI[o] + {E}SALDO_LIAB_KONS[o])", "-", "OP-E6.1; OP-E6.2", fr="F18", fsli="Utang kepada pemberi konsesi dan liabilitas konsesi")
f("F_MUKA", "Pendapatan diterima di muka", "Deferred revenue", "Rp", "SUBTOTAL", f"JUMLAH_c({E}SALDO_MUKA[c])", "-", "OP-E4.3; OP-E7.6", fr="F19", fsli="Pendapatan diterima di muka – sewa, tiket, dan langganan")
f("F_OPERASI", "Gaji, energi, dan operasi", "Payroll, energy and operations", "Rp", "SUBTOTAL",
  f"JUMLAH_t({E}UPAH_T[t]) + JUMLAH_t({E}ENERGI_T[t]) + {E}POOL_TUNAI", "-", "OP-E5.6", fr="F20", fsli="Beban pokok pendapatan – gaji, energi, dan operasi")
f("F_BUNGA_EFEKTIF", "Pendapatan bunga efektif aset keuangan konsesi", "Effective interest income", "Rp", "SUBTOTAL", f"JUMLAH_o({E}BUNGA_EFEKTIF[o])", "-", "OP-E6.7", fr="F21", fsli="Pendapatan keuangan – bunga efektif aset keuangan konsesi")
f("F_BIAYA_BAYAR", "Biaya layanan pembayaran", "Payment service fee", "Rp", "SUBTOTAL", f"JUMLAH_c({E}BIAYA_PEMBAYARAN[c])", "-", "OP-E3.3", fr="F22", fsli="Beban pokok pendapatan – biaya layanan pembayaran")
f("F_PROVISI", "Provisi pemeliharaan besar", "Major maintenance provision", "Rp", "SUBTOTAL", f"JUMLAH_o({E}SALDO_PROVISI[o])", "-", "OP-E5.3", fr="F23", fsli="Provisi pemeliharaan besar")
f("F_AKRESI_PROVISI", "Akresi provisi", "Provision accretion", "Rp", "SUBTOTAL", f"JUMLAH_o({E}AKRESI_PROVISI[o])", "-", "OP-E5.3", fr="F24", fsli="Beban keuangan – akresi provisi")
f("F_AKRESI_LIAB", "Akresi liabilitas konsesi", "Concession liability accretion", "Rp", "SUBTOTAL", f"JUMLAH_o({E}AKRESI_LIAB[o])", "-", "OP-E6.2", fr="F25", fsli="Beban keuangan – akresi liabilitas konsesi")

# ============================ tie T1..T7 ============================
k("PDPT_TARIF_GL", "Pendapatan tarif menurut buku besar dan rekap gerbang", "Tariff revenue per GL and gate recap", "Rp", "ARUS", "-", "OP-E3.2; OP-E7.2",
  "Buku besar pendapatan tarif dan rekap transaksi gerbang", akun="PENJUALAN", fsli="Pendapatan usaha")
c("CEK_TARIF_GL", "Cek pendapatan tarif model sama dengan buku besar", "Tariff revenue vs GL check",
  f"{P}.F_TOL + {P}.F_AERO - {P}.PDPT_TARIF_GL", "-", "OP-E3.2; OP-E7.2", tie="T1", cat="Selisih dijelaskan oleh transaksi tak terbayar yang tercatat")
k("SETTLEMENT_PENERBIT", "Piutang penerbit menurut laporan settlement", "Issuer receivable per settlement report", "Rp", "SALDO", "-", "OP-E7.3",
  "Rekening koran bank dan laporan settlement penerbit uang elektronik", akun="PIUTANG", fsli="Piutang dari penerbit uang elektronik")
c("CEK_SETTLEMENT", "Cek pendapatan harian sama dengan kredit bank dan settlement penerbit", "Daily revenue vs bank and issuer settlement",
  f"L1.14.PIUTANG[{CUE}] - {P}.SETTLEMENT_PENERBIT", "-", "OP-E7.3; OP-E7.5", tie="T2", cat="Selisih berupa transaksi dalam proses; sisa yang melewati siklus settlement berikutnya ditelusuri")
k("LALIN_PENCACAH", "Lalu lintas menurut pencacah independen", "Traffic per independent counter", "unit-waktu", "KUANTITAS", "-", "OP-E3.1",
  "Hasil pencacah lalu lintas independen, survei lalu lintas, atau data operator pesawat dan kereta")
c("CEK_LALIN", "Cek lalu lintas model sama dengan pencacah independen", "Traffic vs independent counter", f"{L} - {P}.LALIN_PENCACAH", "-", "OP-E3.1", tie="T3",
  cat="Selisih dijelaskan oleh kegagalan sensor yang tercatat")
k("AMORT_GL", "Amortisasi hak konsesi menurut buku besar", "Amortisation per GL", "Rp", "ARUS", "-", "OP-E2.6",
  "Mutasi akumulasi amortisasi di buku besar", akun="K17_BEBAN_AMORT_HAK", fsli="Beban amortisasi hak konsesi")
c("CEK_AMORT_GL", "Cek amortisasi model sama dengan buku besar", "Amortisation vs GL", f"{P}.F_AMORT - {P}.AMORT_GL", "-", "OP-E2.6", tie="T4",
  cat="Selisih dijelaskan oleh revisi proyeksi lalu lintas yang telah ditetapkan; saldo hak habis di akhir masa dijaga cek blok konsesi")
k("PIUT_PEMBERI", "Piutang konsesi menurut pernyataan pemberi konsesi", "Concession receivable per grantor statement", "Rp", "SALDO", "-", "OP-E6.7",
  "Pernyataan pembayaran ketersediaan pemberi konsesi", akun="K17_PIUT_KONSESI", fsli="Aset keuangan konsesi")
c("CEK_PIUT_PEMBERI", "Cek piutang konsesi model sama dengan pernyataan pemberi konsesi", "Concession receivable vs grantor statement",
  f"{P}.F_ASET_KEUANGAN - {P}.PIUT_PEMBERI", "-", "OP-E6.7", tie="T5", cat="Selisih berupa pembayaran dalam proses")
k("RENT_ROLL", "Ruang tersewa menurut perjanjian sewa penyewa", "Leased space per rent roll", "unit-waktu", "KUANTITAS", "-", "OP-E4.2",
  "Perjanjian sewa penyewa (rent roll)")
c("CEK_RENT_ROLL", "Cek ruang tersewa model sama dengan perjanjian sewa", "Leased space vs rent roll",
  f"{E}TERJUAL[{TK},{CSEWA}] - {P}.RENT_ROLL", "-", "OP-E4.2; OP-E4.3", tie="T6",
  cat="Hanya kuantitas ruang; tarif dan bagi hasil omzet dibandingkan lewat cek tarif buku besar. Selisih dijelaskan oleh bebas sewa")
k("PROVISI_TEKNIK", "Saldo provisi menurut estimasi teknis independen", "Provision per independent technical estimate", "Rp", "SALDO", "-", "OP-E5.3",
  "Estimasi biaya konsultan teknik atau kontrak pekerjaan periodik", akun="K17_PROVISI_PEML", fsli="Provisi pemeliharaan besar")
c("CEK_PROVISI_TEKNIK", "Cek provisi model sama dengan estimasi teknis", "Provision vs technical estimate",
  f"{P}.F_PROVISI - {P}.PROVISI_TEKNIK", "-", "OP-E5.3", tie="T7", cat="Selisih dijelaskan oleh pemakaian provisi dan perubahan estimasi")

# ====================================== tulis ======================================
os.makedirs(BP, exist_ok=True)
with open(os.path.join(BP, "registry-L3-OPS-75.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(ROWS)
print("L3-OPS-75", len(ROWS), "asumsi", sum(1 for r in ROWS if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K17.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for kk in BARU: w.writerow(AKUN[kk])
print("akun baru", len(BARU))

# ====================================== PETA ======================================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil, reject, dan susut",
        "8":"penjualan","9":"SDM dan upah","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
NONKEU = {"OP-E2.5": "revisi anggaran dan sumber dana adalah keputusan dan penjelasan sebab; realisasi biaya sudah masuk lewat biaya sertifikat kemajuan dan anggaran tidak menggerakkan jurnal"}
BELUM_MAN = {}
idx = {}
for r in ROWS:
    for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
    for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
    for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
fp = os.path.join(PETA, "PETA-OPS-75.csv")
rin = list(csv.DictReader(open(fp, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
for p in rin:
    rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
    if p["langkah"] in BELUM_MAN:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[p["langkah"]]
    elif rs:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
        bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
        p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
    elif p["langkah"] in NONKEU:
        p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[p["langkah"]]
    else:
        p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
with open(fp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
print("PETA OPS-75", len(rin), "belum:", belum)
