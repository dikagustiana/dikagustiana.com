"""K15: engine E11 (pengembang properti), lapis 3 PRD-72 (E11 + E5), akun tambahan dan PETA-PRD-72. Tanpa angka bisnis.
Menulis registry-L2-E11.csv, registry-L3-PRD-72.csv, akun-tambahan-K15.csv, PETA-PRD-72.csv.
Pakai: python3 -I bangun_K15.py"""
import csv, os, re, glob

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = []

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
def AB(kunci, nama, jenis):
    A(kunci, nama, 2, jenis); BARU.append(kunci)

for f in [os.path.join(BP, "akun-tb-usulan.csv")] + sorted(glob.glob(os.path.join(BP, "akun-tambahan-K*.csv"))):
    if f.endswith("akun-tambahan-K15.csv"): continue
    for a in csv.DictReader(open(f, encoding="utf-8")): A(a["kunci"], a["nama"], a["lapis"], a["jenis"])
NAMA_ADA = {a["nama"] for a in AKUN.values()}

ENG = {"E11": "engine penjualan unit", "E5": "engine sewa berulang"}
def TX(t):
    for kk, v in ENG.items(): t = re.sub(r"\b" + kk + r"\b", v, t)
    return t
def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    lid, len_, src, cat = TX(lid), TX(len_), TX(src), TX(cat)
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=id.split(".")[0][1], bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

# ----------------------------------------------------------------------------------------------
# akun baru
# ----------------------------------------------------------------------------------------------
for k, n, j in [
 ("K15_PERS_BANK_TANAH", "Persediaan tanah cadangan (bank tanah)", "aset"),
 ("K15_PERS_TANAH_KEMBANG", "Persediaan tanah dalam pengembangan", "aset"),
 ("K15_PERS_REAL_ESTAT", "Persediaan real estat dalam pembangunan dan siap jual", "aset"),
 ("K15_CAD_NRV", "Cadangan penurunan nilai persediaan real estat", "aset"),
 ("K15_UM_LAHAN", "Uang muka pembelian tanah", "aset"),
 ("K15_UM_KONTRAKTOR", "Uang muka kepada kontraktor", "aset"),
 ("K15_ASET_KONTRAK", "Aset kontrak penjualan unit", "aset"),
 ("K15_ASET_KOMISI", "Aset biaya memperoleh kontrak penjualan", "aset"),
 ("K15_ASET_KPR_TAHAN", "Dana KPR ditahan bank penyalur", "aset"),
 ("K15_LIAB_KONTRAK", "Liabilitas kontrak penjualan unit", "liabilitas"),
 ("K15_UTANG_KONTRAKTOR", "Utang kontraktor (termasuk PPN)", "liabilitas"),
 ("K15_UTANG_RETENSI", "Utang retensi kontraktor", "liabilitas"),
 ("K15_UTANG_REFUND", "Utang pengembalian uang pembeli", "liabilitas"),
 ("K15_PROVISI_GARANSI", "Provisi garansi bangunan", "liabilitas"),
 ("K15_TAKSIRAN_BIAYA", "Taksiran biaya penyelesaian unit yang sudah diserahterimakan", "liabilitas"),
 ("K15_PDPT_PROPERTI", "Pendapatan penjualan properti", "pendapatan"),
 ("K15_PDPT_HANGUS", "Pendapatan uang hangus pembatalan pembeli", "pendapatan"),
 ("K15_PDPT_IURAN", "Pendapatan iuran pengelolaan lingkungan", "pendapatan"),
 ("K15_HPP_PROPERTI", "Beban pokok penjualan properti", "beban"),
 ("K15_HPP_GARANSI", "Beban pokok penjualan – garansi bangunan", "beban"),
 ("K15_HPP_OVH_IDLE", "Beban pokok penjualan – overhead proyek tidak terserap", "beban"),
 ("K15_BEBAN_KAWASAN", "Beban pokok penjualan – pengelolaan kawasan belum serah", "beban"),
 ("K15_AMORT_KOMISI", "Beban penjualan – amortisasi komisi pemasaran", "beban"),
 ("K15_BEBAN_PENDANAAN", "Beban keuangan – komponen pendanaan atas uang muka pembeli", "beban"),
 ("K15_OVH_PERIZINAN", "Overhead proyek – perizinan dan legalitas", "beban"),
 ("K15_OVH_KEAMANAN", "Overhead proyek – keamanan dan kebersihan lokasi", "beban"),
 ("K15_OVH_ASURANSI", "Overhead proyek – asuransi pekerjaan konstruksi", "beban"),
 ("K15_OVH_PEML_LOKASI", "Overhead proyek – pemeliharaan lokasi dan fasilitas sementara", "beban"),
]:
    if n in NAMA_ADA: raise SystemExit("nama akun bentrok: " + n)
    AB(k, n, j)

# ----------------------------------------------------------------------------------------------
# E11
# ----------------------------------------------------------------------------------------------
T2 = "L2-E11"
def X(t):
    t = re.sub(r"@([A-Z][A-Z0-9_]*)", r"L2.E11.\1", t)
    t = t.replace("~0", "L1.0.NOL").replace("~1", "L1.0.SATU").replace("~B", "L1.0.BULAN_PER_TAHUN")
    return t
def E(nm, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", lk="", fsli="", akun="", src="", cat=""):
    R(T2, "L2.E11." + nm, bag, lid, len_, sat, tipe, ars, rumus=X(rumus), dim=dim, sifat=sifat, basis=basis, langkah=lk,
      fsli=fsli, akun=akun, src=src, cat=cat)
def ASU(nm, bag, lid, len_, sat, ars, dim, lk, sifat="", cat="", akun="", fsli="", basis=""):
    E(nm, bag, lid, len_, sat, "ASUMSI", ars, dim=dim, lk=lk, sifat=sifat, cat=cat, akun=akun, fsli=fsli, basis=basis)
def RUM(nm, bag, lid, len_, sat, ars, rumus, dim="-", fsli="", akun="", sifat="", cat="", basis=""):
    if sat == "Rp" and not fsli: fsli = "Analisis"
    E(nm, bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, fsli=fsli, akun=akun, sifat=sifat, cat=cat, basis=basis)
def CEK(nm, lid, len_, rumus, dim="-", cat="", sat="Rp"):
    E(nm, 16, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim=dim, cat=cat)
def AKT(nm, bag, lid, len_, sat, ars, dim, lk, src, akun="", fsli=""):
    E(nm, bag, lid, len_, sat, "AKTUAL", ars, dim=dim, lk=lk, src=src, akun=akun, fsli=fsli)
def DIM(nm, bag, lid, len_, d, lk, cat):
    E(nm, bag, lid, len_, "daftar", "DIMENSI", "TEKS", dim=d, lk=lk, cat=cat)

DIM("PROYEK", 3, "Proyek dan tahap pengembangan", "Project and phase", "r", "R2C R-A", "Setiap proyek atau tahap menjadi anggota tersendiri; dimensi baru: r")
DIM("TIPE", 3, "Tipe unit", "Unit type", "y", "R2C R-A", "Setiap tipe unit menjadi anggota tersendiri; dimensi baru: y")
DIM("KANAL", 3, "Kelas penjualan menurut perlakuan PPN dan piutang", "Sales class by VAT and receivable treatment", "c", "R2C R-A", "Kelas penjualan unit; tipe unit dipetakan ke kelas lewat atribut kelas tipe")
DIM("POOL", 4, "Pool overhead proyek", "Project overhead pool", "g", "PRD PR-H", "Anggota mengikuti urutan SUSUN_g pada baris nilai pool")

# --- atribut dan rencana unit
ASU("KANAL_Y", 3, "Kelas penjualan tipe unit", "Sales class of unit type", "teks", "TEKS", "y", "R2C R-A", cat="Atribut tipe unit: anggota kelas penjualan; dipakai selektor ekspor ke antarmuka")
ASU("UNIT_RENCANA", 3, "Jumlah unit dalam rencana tapak", "Units in the site plan", "unit", "KUANTITAS", "r,y", "PRD PR-B")
ASU("LUAS_JUAL", 3, "Luas jual per unit", "Saleable area per unit", "m²", "KUANTITAS", "y", "PRD PR-B")
ASU("LUAS_TANAH_UNIT", 3, "Luas tanah per unit", "Land area per unit", "m²", "KUANTITAS", "y", "PRD PR-B")
ASU("PESAN_UNIT", 3, "Unit dipesan (booking) dalam bulan", "Units booked in month", "unit", "KUANTITAS", "r,y", "R2C R-C")
ASU("PPJB_UNIT", 3, "Unit masuk PPJB dalam bulan", "Units entering sale agreement in month", "unit", "KUANTITAS", "r,y", "R2C R-C")
ASU("BATAL_UNIT", 3, "Unit dibatalkan pembeli dalam bulan", "Units cancelled by buyers in month", "unit", "KUANTITAS", "r,y", "R2C R-C")
ASU("SERAH_RENCANA", 3, "Rencana serah terima unit dalam bulan", "Planned handover in month", "unit", "KUANTITAS", "r,y", "R2C R-C")
ASU("MULAI_UNIT", 6, "Unit mulai dibangun dalam bulan", "Units started in month", "unit", "KUANTITAS", "r,y", "PRD PR-A")
ASU("SELESAI_UNIT", 6, "Unit selesai dibangun dalam bulan", "Units completed in month", "unit", "KUANTITAS", "r,y", "PRD PR-A")
RUM("PESAN_EF", 3, "Unit dipesan setelah skenario volume", "Units booked after volume scenario", "unit", "KUANTITAS", "@PESAN_UNIT[r,y] * (~1 + L1.17.SKEN_VOL)", "r,y")
RUM("S0_TERJUAL", 3, "Unit terjual belum serah sebelum serah bulan ini", "Sold units before handover this month", "unit", "KUANTITAS", "AWAL(@STOK_TERJUAL[r,y]) + @PESAN_EF[r,y]", "r,y")
RUM("S0_PPJB", 3, "Unit PPJB belum serah sebelum serah bulan ini", "Units under agreement before handover this month", "unit", "KUANTITAS", "AWAL(@STOK_PPJB[r,y]) + @PPJB_UNIT[r,y]", "r,y")
RUM("JADI_SIAP", 6, "Unit selesai tersedia untuk serah", "Completed units available for handover", "unit", "KUANTITAS", "AWAL(@STOK_SELESAI[r,y]) + @SELESAI_UNIT[r,y]", "r,y")
RUM("SERAH_UNIT", 3, "Unit diserahterimakan dalam bulan", "Units handed over in month", "unit", "KUANTITAS",
    "MIN(MIN(@SERAH_RENCANA[r,y], @S0_TERJUAL[r,y] - @BATAL_UNIT[r,y]), MIN(MAKS(~0, @S0_PPJB[r,y] - @BATAL_UNIT[r,y]), @JADI_SIAP[r,y]))", "r,y",
    cat="Serah hanya atas unit yang terjual, sudah PPJB, dan sudah selesai")
RUM("STOK_TERJUAL", 3, "Unit terjual belum serah akhir bulan", "Sold units not yet handed over", "unit", "KUANTITAS", "@S0_TERJUAL[r,y] - @SERAH_UNIT[r,y] - @BATAL_UNIT[r,y]", "r,y")
RUM("STOK_PPJB", 3, "Unit PPJB belum serah akhir bulan", "Units under agreement not yet handed over", "unit", "KUANTITAS", "MAKS(~0, @S0_PPJB[r,y] - @SERAH_UNIT[r,y] - @BATAL_UNIT[r,y])", "r,y")
RUM("STOK_BANGUN", 6, "Unit dalam pembangunan akhir bulan", "Units under construction", "unit", "KUANTITAS", "AWAL(@STOK_BANGUN[r,y]) + @MULAI_UNIT[r,y] - @SELESAI_UNIT[r,y]", "r,y")
RUM("STOK_SELESAI", 6, "Unit selesai belum serah akhir bulan", "Completed units not yet handed over", "unit", "KUANTITAS", "@JADI_SIAP[r,y] - @SERAH_UNIT[r,y]", "r,y")
RUM("UNIT_JADI_BLM", 6, "Unit selesai belum terjual", "Completed unsold units", "unit", "KUANTITAS", "MAKS(~0, @STOK_SELESAI[r,y] - @STOK_TERJUAL[r,y])", "r,y")
RUM("KUM_JUAL", 3, "Unit terjual kumulatif neto pembatalan", "Cumulative net units sold", "unit", "KUANTITAS", "AWAL(@KUM_JUAL[r,y]) + @PESAN_EF[r,y] - @BATAL_UNIT[r,y]", "r,y")
RUM("KUM_SERAH", 3, "Unit diserahterimakan kumulatif", "Cumulative units handed over", "unit", "KUANTITAS", "AWAL(@KUM_SERAH[r,y]) + @SERAH_UNIT[r,y]", "r,y")
RUM("R_SERAH", 3, "Porsi unit terjual yang diserahterimakan bulan ini", "Share of sold units handed over", "%", "TARIF", "@SERAH_UNIT[r,y] / JIKA(SAMA(@S0_TERJUAL[r,y], ~0), ~1, @S0_TERJUAL[r,y])", "r,y")
RUM("R_BATAL", 3, "Porsi unit terjual yang dibatalkan bulan ini", "Share of sold units cancelled", "%", "TARIF", "@BATAL_UNIT[r,y] / JIKA(SAMA(@S0_TERJUAL[r,y], ~0), ~1, @S0_TERJUAL[r,y])", "r,y")
CEK("CEK_UNIT_RENCANA", "Cek penjualan kumulatif tidak melebihi rencana tapak", "Cumulative sales not above site plan", "MIN(~0, @UNIT_RENCANA[r,y] - @KUM_JUAL[r,y])", "r,y", sat="unit",
    cat="Negatif berarti unit terjual melebihi rencana tapak")

# --- harga dan syarat bayar
ASU("HARGA_UNIT", 3, "Harga jual unit sebelum PPN", "Unit list price before VAT", "Rp/unit", "TARIF", "r,y", "R2C R-B", cat="Harga dasar sebelum PPN; lapis khusus dapat menyusunnya dari harga per luas")
RUM("HARGA_BP", 3, "Harga jual unit setelah skenario harga", "Unit price after price scenario", "Rp/unit", "TARIF", "@HARGA_UNIT[r,y] * (~1 + L1.17.SKEN_HARGA)", "r,y")
ASU("TANDA_JADI", 3, "Tanda jadi per unit dipesan", "Booking fee per unit booked", "Rp/unit", "TARIF", "r,y", "R2C R-D")
ASU("DP_AWAL", 3, "Uang muka awal per unit saat PPJB", "Initial down payment per unit at agreement", "Rp/unit", "TARIF", "r,y", "R2C R-D")
ASU("ANGSURAN", 3, "Angsuran uang muka bulanan per unit PPJB", "Monthly down payment instalment per unit", "Rp/unit", "TARIF", "r,y", "R2C R-D")
ASU("KPR_PCT", 3, "Porsi harga dibiayai KPR", "Share of price financed by mortgage", "%", "TARIF", "y", "R2C R-D")
ASU("TAHAN_PCT", 3, "Porsi pencairan KPR yang ditahan bank", "Share of mortgage proceeds held by the bank", "%", "TARIF", "y", "R2C R-D")
ASU("LEPAS_TAHAN_PCT", 3, "Porsi dana KPR ditahan yang dilepas per bulan", "Monthly release share of held mortgage funds", "%", "TARIF", "-", "R2C R-D")
ASU("HANGUS_PCT", 3, "Porsi uang pembeli yang hangus saat batal", "Share of buyer money forfeited on cancellation", "%", "TARIF", "y", "R2C R-D")
ASU("BAYAR_REFUND_PCT", 3, "Porsi utang pengembalian yang dibayar per bulan", "Monthly payment share of refund payable", "%", "TARIF", "-", "R2C R-D")
ASU("TARIF_DISKONTO", 3, "Suku diskonto tahunan komponen pendanaan", "Annual discount rate for financing component", "%", "TARIF", "-", "R2C R-D")
ASU("PORSI_UM_PANJANG", 3, "Porsi uang muka yang lebih dari setahun sebelum serah", "Share of advances older than a year before handover", "%", "TARIF", "r", "R2C R-D",
    cat="Hanya porsi ini yang diakresi sebagai komponen pendanaan signifikan")
ASU("TARIF_FINAL", 3, "Tarif PPh final penjualan tanah dan bangunan", "Final income tax rate on land and building sales", "%", "TARIF", "y", "TAX T-A")
ASU("PORSI_INTERNAL", 3, "Porsi penjualan ke pihak internal grup", "Share of sales to group parties", "%", "TARIF", "c", "IC IC-C")
ASU("PORSI_BERSAMA", 4, "Porsi biaya bersama yang dipikul engine ini", "Share of shared cost borne by this engine", "%", "TARIF", "-", "PRD PR-H",
    cat="SDM dan penyusutan bersama di lapis umum; jumlah antar-engine diperiksa L1.9.CEK_SDM_BERSAMA")

# --- uang muka pembeli, kewajiban kontrak, akresi
RUM("PEN_UM", 3, "Uang muka dan angsuran diterima dari pembeli", "Buyer advances and instalments received", "Rp", "ARUS",
    "@PESAN_EF[r,y] * @TANDA_JADI[r,y] + @PPJB_UNIT[r,y] * @DP_AWAL[r,y] + AWAL(@STOK_PPJB[r,y]) * @ANGSURAN[r,y]", "r,y",
    fsli="Liabilitas kontrak – uang muka pembeli unit", akun="K15_LIAB_KONTRAK")
RUM("UM_LEPAS_SERAH", 3, "Uang muka dilepas saat serah", "Advances released at handover", "Rp", "MEMO", "(AWAL(@UM_KUM[r,y]) + @PEN_UM[r,y]) * @R_SERAH[r,y]", "r,y")
RUM("UM_LEPAS_BATAL", 3, "Uang muka dilepas saat pembatalan", "Advances released at cancellation", "Rp", "MEMO", "(AWAL(@UM_KUM[r,y]) + @PEN_UM[r,y]) * @R_BATAL[r,y]", "r,y")
RUM("UM_KUM", 3, "Uang muka pembeli terkumpul belum diakui", "Accumulated buyer advances not yet recognised", "Rp", "MEMO", "AWAL(@UM_KUM[r,y]) + @PEN_UM[r,y] - @UM_LEPAS_SERAH[r,y] - @UM_LEPAS_BATAL[r,y]", "r,y")
RUM("AKRESI", 3, "Beban pendanaan atas uang muka lebih dari setahun", "Financing cost on advances older than a year", "Rp", "ARUS",
    "AWAL(@UM_KUM[r,y]) * @PORSI_UM_PANJANG[r] * @TARIF_DISKONTO / ~B", "r,y", fsli="Beban keuangan – komponen pendanaan uang muka", akun="K15_BEBAN_PENDANAAN")
RUM("AKRESI_LEPAS_SERAH", 3, "Akresi dilepas ke pendapatan saat serah", "Accretion released to revenue at handover", "Rp", "MEMO", "(AWAL(@AKRESI_KUM[r,y]) + @AKRESI[r,y]) * @R_SERAH[r,y]", "r,y")
RUM("AKRESI_LEPAS_BATAL", 3, "Akresi dilepas saat pembatalan", "Accretion released at cancellation", "Rp", "MEMO", "(AWAL(@AKRESI_KUM[r,y]) + @AKRESI[r,y]) * @R_BATAL[r,y]", "r,y")
RUM("AKRESI_KUM", 3, "Akresi terkumpul pada liabilitas kontrak", "Accumulated accretion in contract liability", "Rp", "MEMO", "AWAL(@AKRESI_KUM[r,y]) + @AKRESI[r,y] - @AKRESI_LEPAS_SERAH[r,y] - @AKRESI_LEPAS_BATAL[r,y]", "r,y")

# --- pengakuan pendapatan: titik waktu (bawaan) dan sepanjang waktu (opsional per proyek)
ASU("SEPANJANG", 3, "Porsi penjualan yang diakui sepanjang waktu", "Share of sales recognised over time", "%", "TARIF", "r", "R2C R-F",
    cat="Kosong berarti seluruh penjualan diakui saat serah; terisi bila perjanjian memenuhi syarat pengakuan sepanjang waktu")
RUM("KUM_TAGIH_K", 6, "Tagihan kontraktor kumulatif tanpa tanah dan bunga", "Cumulative contractor billing excluding land and interest", "Rp", "MEMO", "AWAL(@KUM_TAGIH_K[r]) + @TAGIHAN_B[r] + @TAGIHAN_P[r]", "r")
RUM("PCT_SELESAI", 6, "Persentase penyelesaian menurut tagihan kontraktor terhadap nilai kontrak", "Completion by contractor billing against contract value", "%", "TARIF",
    "JIKA(SAMA(@NILAI_KONTRAK_B[r] + @NILAI_KONTRAK_P[r], ~0), ~0, MIN(~1, @KUM_TAGIH_K[r] / (@NILAI_KONTRAK_B[r] + @NILAI_KONTRAK_P[r])))", "r",
    cat="Progres tidak memuat tanah dan bunga dikapitalisasi")
RUM("PDPT_NOM_TITIK", 3, "Pendapatan nominal diakui saat serah", "Nominal revenue recognised at handover", "Rp", "MEMO", "(~1 - @SEPANJANG[r]) * @SERAH_UNIT[r,y] * @HARGA_BP[r,y]", "r,y")
RUM("KUM_PDPT_WAKTU", 3, "Pendapatan sepanjang waktu kumulatif", "Cumulative over-time revenue", "Rp", "MEMO", "@SEPANJANG[r] * @PCT_SELESAI[r] * @KUM_JUAL[r,y] * @HARGA_BP[r,y]", "r,y")
RUM("PDPT_WAKTU", 3, "Pendapatan sepanjang waktu bulan ini", "Over-time revenue this month", "Rp", "MEMO", "@KUM_PDPT_WAKTU[r,y] - AWAL(@KUM_PDPT_WAKTU[r,y])", "r,y")
RUM("PDPT_NOMINAL", 3, "Pendapatan nominal penjualan properti", "Nominal property sales revenue", "Rp", "MEMO", "@PDPT_NOM_TITIK[r,y] + @PDPT_WAKTU[r,y]", "r,y")
RUM("PDPT_PROPERTI", 3, "Pendapatan penjualan properti", "Property sales revenue", "Rp", "ARUS", "@PDPT_NOMINAL[r,y] + @AKRESI_LEPAS_SERAH[r,y]", "r,y",
    fsli="Pendapatan penjualan properti", akun="K15_PDPT_PROPERTI")

# --- penagihan saat serah: KPR, dana ditahan, sisa tagihan
RUM("KPR_GROSS", 3, "Plafon KPR atas unit diserahterimakan", "Mortgage amount on units handed over", "Rp", "MEMO", "@SERAH_UNIT[r,y] * @HARGA_BP[r,y] * @KPR_PCT[y]", "r,y")
RUM("KPR_TAHAN_BARU", 3, "Dana KPR yang ditahan bank bulan ini", "Mortgage funds newly held by the bank", "Rp", "MEMO", "@KPR_GROSS[r,y] * @TAHAN_PCT[y]", "r,y")
RUM("KPR_CAIR", 3, "KPR dicairkan ke pengembang bulan ini", "Mortgage disbursed to the developer", "Rp", "MEMO", "@KPR_GROSS[r,y] - @KPR_TAHAN_BARU[r,y]", "r,y",
    fsli="Kas dari pencairan KPR")
RUM("PELEPASAN_TAHAN", 3, "Dana KPR ditahan yang dilepas bank", "Held mortgage funds released by the bank", "Rp", "MEMO", "AWAL(@KPR_TAHAN_SALDO[r,y]) * @LEPAS_TAHAN_PCT", "r,y")
RUM("KPR_TAHAN_SALDO", 3, "Dana KPR ditahan bank penyalur", "Mortgage funds held by the bank", "Rp", "SALDO", "AWAL(@KPR_TAHAN_SALDO[r,y]) + @KPR_TAHAN_BARU[r,y] - @PELEPASAN_TAHAN[r,y]", "r,y",
    fsli="Aset lain – dana KPR ditahan bank", akun="K15_ASET_KPR_TAHAN",
    cat="Kandidat pengisi kas dibatasi lapis umum; sementara dicatat sebagai aset operasi lain agar arus investasi tidak berubah")
RUM("TAGIHAN_SISA", 3, "Sisa tagihan ke pembeli saat serah belum dilunasi", "Unpaid billing to buyers at handover", "Rp", "MEMO", "@SERAH_UNIT[r,y] * @HARGA_BP[r,y] - @UM_LEPAS_SERAH[r,y] - @KPR_GROSS[r,y]", "r,y")
RUM("KAS_DITERIMA", 3, "Kas diterima dari pembeli dan bank penyalur", "Cash received from buyers and mortgage banks", "Rp", "MEMO",
    "@PEN_UM[r,y] + @KPR_CAIR[r,y] + @PELEPASAN_TAHAN[r,y] + AWAL(@TAGIHAN_SISA[r,y])", "r,y",
    cat="Dasar PPN keluaran dan setor PPh final: kas diterima; tagihan sisa dianggap lunas bulan berikutnya")
RUM("NETO_FLOW", 3, "Perubahan posisi kontrak neto bulan ini", "Net contract position change this month", "Rp", "MEMO",
    "@PDPT_PROPERTI[r,y] - @PEN_UM[r,y] - @AKRESI[r,y] - @KPR_GROSS[r,y] - @TAGIHAN_SISA[r,y] + @UM_LEPAS_BATAL[r,y] + @AKRESI_LEPAS_BATAL[r,y]", "r,y")
RUM("NETO_KONTRAK", 3, "Posisi kontrak neto (aset positif, liabilitas negatif)", "Net contract position", "Rp", "MEMO", "AWAL(@NETO_KONTRAK[r,y]) + @NETO_FLOW[r,y]", "r,y")
RUM("ASET_KONTRAK", 3, "Aset kontrak penjualan unit", "Contract asset from unit sales", "Rp", "SALDO", "MAKS(~0, AWAL(@NETO_KONTRAK[r,y]) + @NETO_FLOW[r,y])", "r,y",
    fsli="Aset kontrak", akun="K15_ASET_KONTRAK")
RUM("LIAB_KONTRAK", 3, "Liabilitas kontrak penjualan unit", "Contract liability from unit sales", "Rp", "SALDO", "MAKS(~0, ~0 - (AWAL(@NETO_KONTRAK[r,y]) + @NETO_FLOW[r,y]))", "r,y",
    fsli="Liabilitas kontrak", akun="K15_LIAB_KONTRAK")

# --- pembatalan: refund dan uang hangus
RUM("REFUND", 3, "Kewajiban pengembalian uang pembeli batal", "Refund obligation to cancelling buyers", "Rp", "MEMO", "@UM_LEPAS_BATAL[r,y] * (~1 - @HANGUS_PCT[y])", "r,y")
RUM("UTANG_REFUND", 3, "Utang pengembalian uang pembeli", "Buyer refund payable", "Rp", "SALDO", "AWAL(@UTANG_REFUND[r,y]) + @REFUND[r,y] - AWAL(@UTANG_REFUND[r,y]) * @BAYAR_REFUND_PCT", "r,y",
    fsli="Utang pengembalian pembeli", akun="K15_UTANG_REFUND")
RUM("PDPT_HANGUS", 3, "Pendapatan uang hangus dan akresi atas pembatalan", "Forfeited deposits and released accretion income", "Rp", "ARUS",
    "@UM_LEPAS_BATAL[r,y] * @HANGUS_PCT[y] + @AKRESI_LEPAS_BATAL[r,y]", "r,y", fsli="Pendapatan uang hangus pembatalan", akun="K15_PDPT_HANGUS")

# --- tanah: bank tanah, tanah dalam pengembangan, real estat
ASU("TANAH_BELI_M2", 2, "Luas tanah diperoleh bulan ini", "Land area acquired this month", "m²", "KUANTITAS", "r", "P2P A")
ASU("HARGA_TANAH_M2", 2, "Harga tanah per luas tanpa PPN", "Land price per area without VAT", "Rp/m²", "TARIF", "r", "P2P C",
    cat="Pembelian tanah tidak dikenai PPN; bea perolehan hak dibebankan ke biaya perolehan")
ASU("BPHTB_PCT", 2, "Tarif bea perolehan hak atas tanah dan bangunan", "Land acquisition duty rate", "%", "TARIF", "-", "TAX T-A")
ASU("IZIN_TANAH", 2, "Biaya perizinan dan legalitas tanah diperoleh", "Land permit and legal cost", "Rp", "MEMO", "r", "P2P A")
ASU("BAYAR_UM_LAHAN", 2, "Uang muka pembelian tanah dibayar", "Land purchase advance paid", "Rp", "MEMO", "r", "P2P A")
ASU("KE_KEMBANG_M2", 2, "Luas tanah dipindah ke pengembangan", "Land area moved to development", "m²", "KUANTITAS", "r", "PRD PR-A")
RUM("NILAI_TANAH", 2, "Nilai tanah diperoleh tanpa PPN", "Land acquired value without VAT", "Rp", "MEMO", "@TANAH_BELI_M2[r] * @HARGA_TANAH_M2[r]", "r")
RUM("BPHTB", 2, "Bea perolehan hak atas tanah dan bangunan", "Land acquisition duty", "Rp", "MEMO", "@NILAI_TANAH[r] * @BPHTB_PCT", "r")
RUM("NILAI_PEROLEHAN", 2, "Biaya perolehan tanah termasuk bea dan perizinan", "Land acquisition cost including duty and permits", "Rp", "MEMO", "@NILAI_TANAH[r] + @BPHTB[r] + @IZIN_TANAH[r]", "r")
RUM("UM_PAKAI", 2, "Uang muka tanah dipakai saat perolehan", "Land advance applied on acquisition", "Rp", "MEMO", "MIN(AWAL(@UM_LAHAN[r]) + @BAYAR_UM_LAHAN[r], @NILAI_TANAH[r])", "r")
RUM("UM_LAHAN", 2, "Uang muka pembelian tanah", "Land purchase advance", "Rp", "SALDO", "AWAL(@UM_LAHAN[r]) + @BAYAR_UM_LAHAN[r] - @UM_PAKAI[r]", "r", fsli="Uang muka pembelian tanah", akun="K15_UM_LAHAN")
RUM("BANK_M2", 2, "Tanah cadangan (bank tanah) dalam luas", "Land bank area", "m²", "KUANTITAS", "AWAL(@BANK_M2[r]) + @TANAH_BELI_M2[r] - @KE_KEMBANG_M2[r]", "r")
RUM("BANK_RATA", 2, "Biaya rata-rata tanah cadangan per luas", "Average land bank cost per area", "Rp/m²", "TARIF",
    "JIKA(SAMA(AWAL(@BANK_M2[r]) + @TANAH_BELI_M2[r], ~0), ~0, (AWAL(@BANK_RP[r]) + @NILAI_PEROLEHAN[r]) / (AWAL(@BANK_M2[r]) + @TANAH_BELI_M2[r]))", "r")
RUM("KE_KEMBANG_RP", 2, "Nilai tanah dipindah ke pengembangan", "Land value moved to development", "Rp", "MEMO", "@KE_KEMBANG_M2[r] * @BANK_RATA[r]", "r")
RUM("BANK_RP", 2, "Persediaan tanah cadangan", "Land bank inventory", "Rp", "SALDO", "AWAL(@BANK_RP[r]) + @NILAI_PEROLEHAN[r] - @KE_KEMBANG_RP[r]", "r",
    fsli="Persediaan tanah cadangan", akun="K15_PERS_BANK_TANAH")
RUM("KE_RE_M2", 2, "Luas tanah dipindah ke real estat saat bangun dimulai", "Land area moved to real estate at construction start", "m²", "KUANTITAS", "JUMLAH_y(@MULAI_UNIT[r,y] * @LUAS_TANAH_UNIT[y])", "r")
RUM("KEMBANG_M2", 2, "Tanah dalam pengembangan dalam luas", "Land under development area", "m²", "KUANTITAS", "AWAL(@KEMBANG_M2[r]) + @KE_KEMBANG_M2[r] - @KE_RE_M2[r]", "r")
RUM("KE_RE_RP", 2, "Nilai tanah dipindah ke real estat", "Land value moved to real estate", "Rp", "MEMO",
    "@KE_RE_M2[r] * JIKA(SAMA(AWAL(@KEMBANG_M2[r]) + @KE_KEMBANG_M2[r], ~0), ~0, (AWAL(@KEMBANG_RP[r]) + @KE_KEMBANG_RP[r] + @TAGIHAN_P[r]) / (AWAL(@KEMBANG_M2[r]) + @KE_KEMBANG_M2[r]))", "r")
RUM("KEMBANG_RP", 2, "Persediaan tanah dalam pengembangan", "Land under development inventory", "Rp", "SALDO", "AWAL(@KEMBANG_RP[r]) + @KE_KEMBANG_RP[r] + @TAGIHAN_P[r] - @KE_RE_RP[r]", "r",
    fsli="Persediaan tanah dalam pengembangan", akun="K15_PERS_TANAH_KEMBANG")
RUM("RE_M2", 2, "Tanah pada real estat belum serah dalam luas", "Real estate land area not yet handed over", "m²", "KUANTITAS", "AWAL(@RE_M2[r]) + @KE_RE_M2[r] - JUMLAH_y(@SERAH_UNIT[r,y] * @LUAS_TANAH_UNIT[y])", "r")
RUM("RE_NETO", 2, "Posisi neto persediaan real estat (negatif berarti biaya belum terjadi)", "Net real estate inventory position", "Rp", "MEMO",
    "AWAL(@RE_NETO[r]) + @KE_RE_RP[r] + @TAGIHAN_B[r] + @BUNGA_KAP_R[r] + @OVH_KAPITAL[r] - JUMLAH_y(@HPP_PROPERTI[r,y])", "r",
    cat="Beban pokok memakai estimasi biaya total; bila serah mendahului biaya terjadi, posisi neto negatif dan disajikan sebagai liabilitas taksiran biaya")
RUM("RE_RP", 2, "Persediaan real estat dalam pembangunan dan siap jual", "Real estate inventory", "Rp", "SALDO",
    "MAKS(~0, AWAL(@RE_NETO[r]) + @KE_RE_RP[r] + @TAGIHAN_B[r] + @BUNGA_KAP_R[r] + @OVH_KAPITAL[r] - JUMLAH_y(@HPP_PROPERTI[r,y]))", "r",
    fsli="Persediaan real estat", akun="K15_PERS_REAL_ESTAT")
RUM("TAKSIRAN_BIAYA", 2, "Taksiran biaya penyelesaian unit yang sudah diserahterimakan", "Accrued cost to complete on delivered units", "Rp", "SALDO",
    "MAKS(~0, ~0 - (AWAL(@RE_NETO[r]) + @KE_RE_RP[r] + @TAGIHAN_B[r] + @BUNGA_KAP_R[r] + @OVH_KAPITAL[r] - JUMLAH_y(@HPP_PROPERTI[r,y])))", "r",
    fsli="Liabilitas taksiran biaya penyelesaian", akun="K15_TAKSIRAN_BIAYA")
CEK("CEK_BANK_TANAH", "Cek tanah cadangan tidak negatif", "Land bank area not negative", "MIN(~0, AWAL(@BANK_M2[r]) + @TANAH_BELI_M2[r] - @KE_KEMBANG_M2[r])", "r", sat="m²",
    cat="Negatif berarti tanah yang dipindah melebihi tanah cadangan")
CEK("CEK_KEMBANG", "Cek tanah dalam pengembangan tidak negatif", "Land under development not negative", "MIN(~0, AWAL(@KEMBANG_M2[r]) + @KE_KEMBANG_M2[r] - @KE_RE_M2[r])", "r", sat="m²",
    cat="Negatif berarti bangun dimulai melebihi tanah yang siap dikembangkan")

# --- kontraktor: tagihan, retensi, uang muka, utang
ASU("NILAI_KONTRAK_B", 4, "Nilai kontrak bangunan tanpa PPN", "Building contract value without VAT", "Rp", "MEMO", "r", "P2P B")
ASU("PROGRES_B", 4, "Progres terverifikasi bangunan bulan ini", "Certified building progress this month", "%", "TARIF", "r", "P2P D")
ASU("NILAI_KONTRAK_P", 4, "Nilai kontrak prasarana dan utilitas tanpa PPN", "Infrastructure contract value without VAT", "Rp", "MEMO", "r", "P2P B")
ASU("PROGRES_P", 4, "Progres terverifikasi prasarana bulan ini", "Certified infrastructure progress this month", "%", "TARIF", "r", "P2P D")
ASU("RETENSI_PCT", 4, "Porsi retensi ditahan dari tagihan kontraktor", "Retention share withheld from contractor billing", "%", "TARIF", "r", "P2P E")
ASU("LEPAS_RETENSI_PCT", 4, "Porsi retensi dibayar per bulan setelah masa pemeliharaan", "Monthly retention release share", "%", "TARIF", "-", "P2P E")
ASU("BAYAR_UM_KONTR", 4, "Uang muka kontraktor dibayar bulan ini", "Contractor advance paid this month", "Rp", "MEMO", "r", "P2P B")
ASU("POTONG_PCT", 4, "Porsi tagihan yang melunasi uang muka kontraktor", "Share of billing recouping contractor advance", "%", "TARIF", "r", "P2P E")
ASU("HARI_BAYAR_KONTR", 4, "Hari utang kontraktor sebelum dibayar", "Days payable to contractors", "hari", "KUANTITAS", "r", "P2P F")
RUM("TAGIHAN_B", 4, "Tagihan kontraktor bangunan tanpa PPN", "Building contractor billing without VAT", "Rp", "MEMO", "@NILAI_KONTRAK_B[r] * @PROGRES_B[r]", "r")
RUM("TAGIHAN_P", 4, "Tagihan kontraktor prasarana tanpa PPN", "Infrastructure contractor billing without VAT", "Rp", "MEMO", "@NILAI_KONTRAK_P[r] * @PROGRES_P[r]", "r")
RUM("RETENSI_TAHAN", 4, "Retensi ditahan bulan ini", "Retention withheld this month", "Rp", "MEMO", "(@TAGIHAN_B[r] + @TAGIHAN_P[r]) * @RETENSI_PCT[r]", "r")
RUM("UTANG_RETENSI", 4, "Utang retensi kontraktor", "Contractor retention payable", "Rp", "SALDO", "AWAL(@UTANG_RETENSI[r]) + @RETENSI_TAHAN[r] - AWAL(@UTANG_RETENSI[r]) * @LEPAS_RETENSI_PCT", "r",
    fsli="Utang retensi kontraktor", akun="K15_UTANG_RETENSI")
RUM("POTONG_UM_KONTR", 4, "Uang muka kontraktor dipotong dari tagihan", "Contractor advance recouped from billing", "Rp", "MEMO",
    "MIN(AWAL(@UM_KONTR[r]) + @BAYAR_UM_KONTR[r], (@TAGIHAN_B[r] + @TAGIHAN_P[r]) * @POTONG_PCT[r])", "r")
RUM("UM_KONTR", 4, "Uang muka kepada kontraktor", "Advances to contractors", "Rp", "SALDO", "AWAL(@UM_KONTR[r]) + @BAYAR_UM_KONTR[r] - @POTONG_UM_KONTR[r]", "r",
    fsli="Uang muka kontraktor", akun="K15_UM_KONTRAKTOR")
RUM("UTANG_KONTRAKTOR", 4, "Utang kontraktor termasuk PPN setelah retensi dan uang muka", "Contractor payable including VAT", "Rp", "SALDO",
    "((@TAGIHAN_B[r] + @TAGIHAN_P[r]) * (~1 + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) - @RETENSI_TAHAN[r] - @POTONG_UM_KONTR[r]) * @HARI_BAYAR_KONTR[r] / L1.1.HARI_KAL", "r",
    fsli="Utang kontraktor", akun="K15_UTANG_KONTRAKTOR")

# --- biaya proyek terjadi dan estimasi
ASU("SISA_BIAYA", 6, "Sisa biaya proyek sampai selesai", "Remaining project cost to complete", "Rp", "MEMO", "r", "PRD PR-F")
RUM("BIAYA_TERJADI", 6, "Biaya proyek yang dikapitalisasi bulan ini", "Project cost capitalised this month", "Rp", "MEMO",
    "@KE_KEMBANG_RP[r] + @TAGIHAN_B[r] + @TAGIHAN_P[r] + @BUNGA_KAP_R[r] + @OVH_KAPITAL[r]", "r")
RUM("KUM_BIAYA", 6, "Biaya proyek terkumpul", "Cumulative project cost", "Rp", "MEMO", "AWAL(@KUM_BIAYA[r]) + @BIAYA_TERJADI[r]", "r")
RUM("EST_BIAYA", 6, "Estimasi total biaya proyek", "Estimated total project cost", "Rp", "MEMO", "@KUM_BIAYA[r] + @SISA_BIAYA[r]", "r")

# --- HPP menurut nilai jual relatif per luas
RUM("NILAI_JUAL_REL", 6, "Nilai jual rencana tipe unit", "Planned sales value of unit type", "Rp", "MEMO", "@UNIT_RENCANA[r,y] * @HARGA_BP[r,y]", "r,y")
RUM("BIAYA_ALOKASI", 6, "Estimasi biaya proyek dialokasikan ke tipe menurut nilai jual relatif", "Project cost allocated by relative sales value", "Rp", "MEMO",
    "@EST_BIAYA[r] * @NILAI_JUAL_REL[r,y] / JUMLAH_y(@NILAI_JUAL_REL[r,y])", "r,y")
RUM("BIAYA_M2", 6, "Biaya per luas jual", "Cost per saleable area", "Rp/m²", "TARIF", "@BIAYA_ALOKASI[r,y] / (@UNIT_RENCANA[r,y] * @LUAS_JUAL[y])", "r,y")
RUM("BIAYA_UNIT", 6, "Biaya per unit menurut nilai jual relatif", "Cost per unit by relative sales value", "Rp/unit", "TARIF", "@BIAYA_M2[r,y] * @LUAS_JUAL[y]", "r,y")
RUM("HPP_TITIK", 6, "Beban pokok diakui saat serah", "Cost of sales recognised at handover", "Rp", "MEMO", "(~1 - @SEPANJANG[r]) * @SERAH_UNIT[r,y] * @BIAYA_UNIT[r,y]", "r,y")
RUM("KUM_HPP_WAKTU", 6, "Beban pokok sepanjang waktu kumulatif", "Cumulative over-time cost of sales", "Rp", "MEMO", "@SEPANJANG[r] * @PCT_SELESAI[r] * @KUM_JUAL[r,y] * @BIAYA_UNIT[r,y]", "r,y")
RUM("HPP_PROPERTI", 6, "Beban pokok penjualan properti", "Property cost of sales", "Rp", "ARUS", "@HPP_TITIK[r,y] + @KUM_HPP_WAKTU[r,y] - AWAL(@KUM_HPP_WAKTU[r,y])", "r,y",
    fsli="Beban pokok penjualan properti", akun="K15_HPP_PROPERTI")
CEK("CEK_KOMISI_L1", "Cek komisi lapis umum kanal penjualan unit kosong karena komisi dikapitalisasi engine", "General-layer commission on unit sales must be empty", "MIN(L1.8.KOMISI[c], JUMLAH_r(JUMLAH_y(@KOMISI_TIMBUL[r,y: @KANAL_Y=c])))", "c",
    cat="Harus kosong: komisi kanal ini dikelola engine; bila terisi, KOMISI_PCT kanal di lapis umum terisi dan komisi tercatat ganda")
CEK("CEK_TAKSIRAN_BIAYA", "Cek taksiran biaya penyelesaian tidak melebihi sisa biaya proyek", "Accrued cost to complete not above remaining cost", "MIN(~0, @SISA_BIAYA[r] - @TAKSIRAN_BIAYA[r])", "r",
    cat="Negatif berarti beban pokok diakui melebihi biaya terjadi ditambah sisa biaya")

# --- bunga dikapitalisasi
ASU("AKTIF_PCT", 6, "Porsi bulan pengembangan aktif", "Share of month with active development", "%", "TARIF", "r", "PRD PR-A")
RUM("PCT_TERJUAL", 6, "Porsi unit terjual terhadap rencana", "Share of units sold against plan", "%", "TARIF", "JIKA(SAMA(JUMLAH_y(@UNIT_RENCANA[r,y]), ~0), ~0, JUMLAH_y(@KUM_JUAL[r,y]) / JUMLAH_y(@UNIT_RENCANA[r,y]))", "r")
RUM("DASAR_BUNGA", 6, "Persediaan memenuhi syarat kapitalisasi bunga", "Inventory eligible for interest capitalisation", "Rp", "MEMO",
    "(AWAL(@KEMBANG_RP[r]) + AWAL(@RE_RP[r])) * @AKTIF_PCT[r] * (~1 - @SEPANJANG[r] * @PCT_TERJUAL[r])", "r",
    cat="Unit yang sudah terjual dengan pengakuan sepanjang waktu tidak lagi menarik kapitalisasi bunga")
RUM("TARIF_BUNGA_EF", 6, "Suku bunga efektif pinjaman bulan ini", "Effective loan interest rate this month", "%", "TARIF",
    "JIKA(SAMA(JUMLAH_f(AWAL(L1.12.PINJAMAN[f])), ~0), ~0, JUMLAH_f(L1.12.BUNGA[f]) / JUMLAH_f(AWAL(L1.12.PINJAMAN[f])))")
RUM("BUNGA_POTENSI", 6, "Bunga yang dapat dikapitalisasi per proyek", "Capitalisable interest by project", "Rp", "MEMO", "@DASAR_BUNGA[r] * @TARIF_BUNGA_EF", "r")
RUM("BUNGA_KAP_TOTAL", 6, "Bunga dikapitalisasi total", "Total capitalised interest", "Rp", "ARUS", "MIN(JUMLAH_r(@BUNGA_POTENSI[r]), JUMLAH_f(L1.12.BUNGA[f]))",
    fsli="Persediaan real estat – bunga dikapitalisasi", akun="K15_PERS_REAL_ESTAT")
RUM("BUNGA_KAP_R", 6, "Bunga dikapitalisasi per proyek", "Capitalised interest by project", "Rp", "MEMO",
    "JIKA(SAMA(JUMLAH_r(@BUNGA_POTENSI[r]), ~0), ~0, @BUNGA_KAP_TOTAL * @BUNGA_POTENSI[r] / JUMLAH_r(@BUNGA_POTENSI[r]))", "r")
CEK("CEK_KAP_BUNGA", "Cek bunga dikapitalisasi tidak melebihi bunga pinjaman", "Capitalised interest not above loan interest", "MIN(~0, JUMLAH_f(L1.12.BUNGA[f]) - @BUNGA_KAP_TOTAL)",
    cat="Negatif berarti bunga yang dikapitalisasi melebihi bunga pinjaman bulan ini")

# --- komisi pemasaran, garansi, nilai realisasi neto, iuran, kawasan
ASU("KOMISI_PCT_E", 8, "Porsi komisi pemasaran atas harga unit", "Marketing commission share of unit price", "%", "TARIF", "y", "R2C R-E",
    cat="Komisi dikapitalisasi sebagai biaya memperoleh kontrak; komisi lapis umum dikosongkan agar tidak ganda")
ASU("GARANSI_UNIT", 6, "Biaya garansi bangunan per unit diserahterimakan", "Building warranty cost per unit handed over", "Rp/unit", "TARIF", "y", "ACR F")
ASU("PAKAI_GARANSI_PCT", 6, "Porsi provisi garansi dipakai per bulan", "Monthly usage share of warranty provision", "%", "TARIF", "-", "ACR F")
ASU("NRV_UNIT", 6, "Nilai realisasi neto per unit", "Net realisable value per unit", "Rp/unit", "TARIF", "y", "INV I-G")
ASU("IURAN_UNIT", 3, "Iuran pengelolaan lingkungan per unit per bulan", "Estate management levy per unit per month", "Rp/unit", "TARIF", "y", "R2C R-F")
ASU("BEBAN_KAWASAN", 4, "Biaya pengelolaan kawasan belum serah", "Estate management cost before handover", "Rp", "ARUS", "r", "EXP E-E",
    akun="K15_BEBAN_KAWASAN", fsli="Beban pokok penjualan – pengelolaan kawasan")
RUM("KOMISI_TIMBUL", 8, "Komisi pemasaran timbul atas pesanan", "Commission incurred on bookings", "Rp", "MEMO", "@PESAN_EF[r,y] * @HARGA_BP[r,y] * @KOMISI_PCT_E[y]", "r,y")
RUM("AMORT_KOMISI", 8, "Amortisasi komisi saat serah atau batal", "Commission amortisation on handover or cancellation", "Rp", "ARUS",
    "(AWAL(@ASET_KOMISI[r,y]) + @KOMISI_TIMBUL[r,y]) * (@R_SERAH[r,y] + @R_BATAL[r,y])", "r,y", fsli="Beban penjualan – amortisasi komisi", akun="K15_AMORT_KOMISI")
RUM("ASET_KOMISI", 8, "Aset biaya memperoleh kontrak (komisi)", "Contract acquisition cost asset", "Rp", "SALDO", "AWAL(@ASET_KOMISI[r,y]) + @KOMISI_TIMBUL[r,y] - @AMORT_KOMISI[r,y]", "r,y",
    fsli="Aset biaya memperoleh kontrak", akun="K15_ASET_KOMISI")
RUM("BEBAN_GARANSI", 6, "Beban garansi bangunan", "Building warranty expense", "Rp", "ARUS", "@SERAH_UNIT[r,y] * @GARANSI_UNIT[y]", "r,y",
    fsli="Beban pokok penjualan – garansi bangunan", akun="K15_HPP_GARANSI")
RUM("PROVISI_GARANSI", 6, "Provisi garansi bangunan", "Building warranty provision", "Rp", "SALDO", "AWAL(@PROVISI_GARANSI[r]) + JUMLAH_y(@BEBAN_GARANSI[r,y]) - AWAL(@PROVISI_GARANSI[r]) * @PAKAI_GARANSI_PCT", "r",
    fsli="Provisi garansi bangunan", akun="K15_PROVISI_GARANSI")
RUM("CAD_TARGET", 6, "Cadangan penurunan nilai yang dibutuhkan", "Required inventory write-down allowance", "Rp", "MEMO", "@UNIT_JADI_BLM[r,y] * MAKS(~0, @BIAYA_UNIT[r,y] - @NRV_UNIT[y])", "r,y")
RUM("BEBAN_NRV_R", 6, "Beban penurunan nilai persediaan siap jual", "Write-down expense on completed stock", "Rp", "ARUS", "@CAD_TARGET[r,y] - AWAL(@CAD_NRV[r,y])", "r,y",
    fsli="Beban pokok – penurunan nilai persediaan", akun="BEBAN_NRV")
RUM("CAD_NRV", 6, "Cadangan penurunan nilai persediaan real estat", "Real estate write-down allowance", "Rp", "SALDO", "AWAL(@CAD_NRV[r,y]) + @BEBAN_NRV_R[r,y]", "r,y",
    fsli="Persediaan real estat – cadangan penurunan nilai", akun="K15_CAD_NRV")
RUM("PDPT_IURAN", 3, "Pendapatan iuran pengelolaan lingkungan", "Estate management levy income", "Rp", "ARUS", "(AWAL(@KUM_SERAH[r,y]) + @SERAH_UNIT[r,y]) * @IURAN_UNIT[y]", "r,y",
    fsli="Pendapatan iuran pengelolaan lingkungan", akun="K15_PDPT_IURAN")

# --- kas diterima, pajak final
RUM("PPH_FINAL_R", 3, "PPh final atas pendapatan nominal", "Final tax expense on nominal revenue", "Rp", "MEMO", "@PDPT_NOMINAL[r,y] * @TARIF_FINAL[y]", "r,y")
RUM("PPH_FINAL_BATAL", 3, "PPh final atas uang muka unit batal dilepas sebagai beban", "Final tax on cancelled advances released to expense", "Rp", "MEMO", "@UM_LEPAS_BATAL[r,y] * @TARIF_FINAL[y]", "r,y",
    cat="Dipilih beban, bukan piutang restitusi: pengembalian PPh final atas pembatalan tidak pasti dan tidak otomatis; bila restitusi dikabulkan, ubah menjadi piutang di lapis berikutnya")
RUM("PPH_FINAL_SETOR_R", 3, "PPh final disetor atas kas diterima", "Final tax paid on cash received", "Rp", "MEMO", "@KAS_DITERIMA[r,y] * @TARIF_FINAL[y]", "r,y")
RUM("KOREKSI_R", 3, "Pendapatan kena final dan biayanya yang dikeluarkan dari laba kena pajak biasa", "Final-taxed income and costs removed from ordinary taxable profit", "Rp", "MEMO",
    "@PDPT_NOMINAL[r,y] + @AKRESI_LEPAS_SERAH[r,y] - @AKRESI[r,y] - @HPP_PROPERTI[r,y] - @BEBAN_GARANSI[r,y] - @AMORT_KOMISI[r,y]", "r,y",
    cat="Batas: beban lain terkait penghasilan final (penurunan nilai, overhead tidak terserap, pengelolaan kawasan, beban jual dan umum) tetap dapat dikurangkan di pajak biasa; belum ada input porsi beban terkait final")

# --- pool overhead proyek
ASU("JAM_ORANG_R", 4, "Jam orang tim proyek", "Project team person-hours", "jam", "KUANTITAS", "r", "PAY P-D")
ASU("JAM_MESIN_R", 4, "Jam alat berat dan alat bantu proyek", "Project equipment hours", "jam", "KUANTITAS", "r", "FA FA-E")
ASU("LUAS_LOKASI", 4, "Luas lokasi proyek aktif", "Active project site area", "m²", "KUANTITAS", "r", "PRD PR-B")
ASU("KAP_NORMAL_M2", 4, "Luas lokasi aktif normal", "Normal active site area", "m²", "KUANTITAS", "-", "PRD PR-G")
RUM("VOL_OUTPUT_R", 4, "Unit mulai dan selesai dibangun", "Units started and completed", "unit", "KUANTITAS", "JUMLAH_y(@MULAI_UNIT[r,y] + @SELESAI_UNIT[r,y])", "r")
RUM("POOL_SDM_L", 4, "Pool SDM langsung proyek", "Direct site staff pool", "Rp", "SUBTOTAL", "(L1.9.BIAYA_SDM[k=LANGSUNG] * @PORSI_BERSAMA)", sifat="TETAP", basis="JAM_ORANG", fsli="Overhead proyek pengembangan")
RUM("POOL_SDM_TL", 4, "Pool SDM tidak langsung proyek", "Indirect site staff pool", "Rp", "SUBTOTAL", "(L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * @PORSI_BERSAMA)", sifat="SEMI", basis="JAM_ORANG", fsli="Overhead proyek pengembangan")
RUM("POOL_STAF", 4, "Pool staf proyek", "Project staff pool", "Rp", "SUBTOTAL", "(L1.9.BIAYA_SDM[k=STAF_PABRIK] * @PORSI_BERSAMA)", sifat="TETAP", basis="JAM_ORANG", fsli="Overhead proyek pengembangan")
RUM("POOL_PENY", 4, "Pool penyusutan alat dan fasilitas proyek", "Project depreciation pool", "Rp", "SUBTOTAL",
    "(L1.11.PENY_TUJUAN[u=PABRIK] * @PORSI_BERSAMA) + (L1.12.PENY_ROU_TUJUAN[u=PABRIK] * @PORSI_BERSAMA)", sifat="TETAP", basis="JAM_MESIN", fsli="Overhead proyek pengembangan")
for nm, lab, en, sf, bs, lk, ak in [
    ("PERIZINAN", "perizinan dan legalitas proyek", "project permits and legal", "TETAP", "VOL_OUTPUT", "EXP E-E", "K15_OVH_PERIZINAN"),
    ("KEAMANAN", "keamanan dan kebersihan lokasi", "site security and cleaning", "TETAP", "LUAS", "EXP E-E", "K15_OVH_KEAMANAN"),
    ("ASURANSI", "asuransi pekerjaan konstruksi", "construction works insurance", "TETAP", "LUAS", "ACR A", "K15_OVH_ASURANSI"),
    ("PEML_LOKASI", "pemeliharaan lokasi dan fasilitas sementara", "site and temporary facility upkeep", "SEMI", "LUAS", "FA FA-E", "K15_OVH_PEML_LOKASI")]:
    ASU(f"POOL_{nm}_DASAR", 4, f"Dasar biaya {lab}", f"Base cost of {en}", "Rp", "MEMO", "-", lk, sifat=sf, basis=bs, cat="Sumber: buku besar")
    RUM(f"POOL_{nm}", 4, f"Pool {lab}", f"Pool of {en}", "Rp", "ARUS", f"@POOL_{nm}_DASAR * L1.1.IDX_INFL", sifat=sf, basis=bs, fsli="Overhead proyek pengembangan", akun=ak)
RUM("POOL_NILAI", 4, "Nilai pool overhead proyek", "Project overhead pool value", "Rp", "SUBTOTAL",
    "SUSUN_g(@POOL_SDM_L, @POOL_SDM_TL, @POOL_STAF, @POOL_PENY, @POOL_PERIZINAN, @POOL_KEAMANAN, @POOL_ASURANSI, @POOL_PEML_LOKASI)", "g", fsli="Overhead proyek pengembangan")
RUM("POOL_TUNAI", 4, "Overhead proyek tunai", "Project cash overhead", "Rp", "SUBTOTAL", "@POOL_PERIZINAN + @POOL_KEAMANAN + @POOL_ASURANSI + @POOL_PEML_LOKASI", fsli="Overhead proyek pengembangan")
ASU("POOL_VAR_PCT", 4, "Porsi variabel pool", "Variable share of pool", "%", "TARIF", "g", "PRD PR-H")
RUM("POOL_VAR", 4, "Bagian variabel pool", "Variable part of pool", "Rp", "SUBTOTAL", "@POOL_NILAI[g] * @POOL_VAR_PCT[g]", "g", fsli="Overhead proyek pengembangan")
RUM("POOL_TETAP", 4, "Bagian tetap pool", "Fixed part of pool", "Rp", "SUBTOTAL", "@POOL_NILAI[g] - @POOL_VAR[g]", "g", fsli="Overhead proyek pengembangan")
RUM("FAKTOR_SERAP", 4, "Faktor serap biaya tetap menurut luas lokasi aktif", "Fixed cost absorption factor by active site area", "x", "TARIF", "MIN(~1, JUMLAH_r(@LUAS_LOKASI[r]) / @KAP_NORMAL_M2)")
RUM("TETAP_DISERAP", 4, "Biaya tetap diserap proyek", "Fixed cost absorbed by projects", "Rp", "SUBTOTAL", "@POOL_TETAP[g] * @FAKTOR_SERAP", "g", fsli="Overhead proyek pengembangan")
RUM("IDLE", 4, "Overhead proyek tidak terserap", "Unabsorbed project overhead", "Rp", "ARUS", "JUMLAH_g(@POOL_TETAP[g]) - JUMLAH_g(@TETAP_DISERAP[g])", sifat="TETAP",
    fsli="Beban pokok penjualan – overhead proyek tidak terserap", akun="K15_HPP_OVH_IDLE")
RUM("DRIVER_R", 4, "Penggerak alokasi pool ke proyek", "Pool allocation driver by project", "sesuai basis", "KUANTITAS",
    "PILIH_BASIS(@POOL_NILAI[g], @JAM_ORANG_R[r], @JAM_MESIN_R[r], @VOL_OUTPUT_R[r], @LUAS_LOKASI[r])", "g,r")
RUM("ALOKASI", 4, "Overhead pool dialokasikan ke proyek", "Pool overhead allocated to project", "Rp", "SUBTOTAL",
    "(@POOL_VAR[g] + @TETAP_DISERAP[g]) * @DRIVER_R[g,r] / JUMLAH_r(@DRIVER_R[g,r])", "g,r", fsli="Overhead proyek pengembangan")
RUM("OVH_KAPITAL", 4, "Overhead proyek dikapitalisasi ke real estat", "Project overhead capitalised to real estate", "Rp", "SUBTOTAL", "JUMLAH_g(@ALOKASI[g,r])", "r", fsli="Overhead proyek pengembangan")
CEK("CEK_ALOKASI", "Cek pool habis terbagi ke proyek dan overhead tidak terserap", "Pools fully allocated or expensed", "JUMLAH_g(@POOL_NILAI[g]) - JUMLAH_r(@OVH_KAPITAL[r]) - @IDLE")

# --- pembanding nyata (AKTUAL dan CEK)
AKT("SERAH_REGISTER", 16, "Unit serah terima menurut register berita acara", "Handover units per handover register", "unit", "KUANTITAS", "r,y", "R2C R-C", "Register berita acara serah terima")
CEK("CEK_SERAH_BA", "Cek unit serah terima model sama dengan register berita acara", "Handover units vs handover register", "@SERAH_UNIT[r,y] - @SERAH_REGISTER[r,y]", "r,y", sat="unit")
AKT("BIAYA_KARTU", 16, "Biaya proyek terkapitalisasi menurut kartu biaya proyek", "Capitalised project cost per project cost card", "Rp", "ARUS", "r", "EXP E-A", "Kartu biaya proyek",
    akun="K15_PERS_REAL_ESTAT", fsli="Persediaan real estat")
CEK("CEK_BIAYA_KARTU", "Cek biaya terkapitalisasi model sama dengan kartu biaya proyek", "Capitalised cost vs project cost card", "@BIAYA_TERJADI[r] - @BIAYA_KARTU[r]", "r")
AKT("PEN_UM_BANK", 16, "Uang muka masuk menurut rekening koran penampung", "Advances received per escrow bank statement", "Rp", "ARUS", "r,y", "TRS T-B", "Rekening koran penampung penjualan",
    akun="K15_LIAB_KONTRAK", fsli="Liabilitas kontrak – uang muka pembeli unit")
CEK("CEK_UM_BANK", "Cek uang muka model sama dengan rekening koran", "Down payment vs bank statement", "@PEN_UM[r,y] - @PEN_UM_BANK[r,y]", "r,y")
AKT("KPR_BANK", 16, "Pencairan KPR menurut rekening koran", "Mortgage disbursed per bank statement", "Rp", "ARUS", "r,y", "TRS T-B", "Rekening koran dan nota pencairan KPR",
    akun="KAS", fsli="Kas dari pencairan KPR")
CEK("CEK_KPR_BANK", "Cek pencairan KPR model sama dengan rekening koran", "Mortgage disbursed vs bank statement", "@KPR_CAIR[r,y] - @KPR_BANK[r,y]", "r,y")

# ----------------------------------------------------------------------------------------------
# ekspor ke antarmuka
# ----------------------------------------------------------------------------------------------
def EXP(k, lid, len_, sat, ars, rumus, dim="-", fsli="Antarmuka"):
    if sat != "Rp": fsli = ""
    R(T2, "L2.E11.IF_" + k, 0, lid, len_, sat, "RUMUS", ars, rumus=X(rumus), dim=dim, fsli=fsli)
SEL = "[r,y: @KANAL_Y=c]"
def PC(nm): return f"JUMLAH_r(JUMLAH_y(@{nm}[r,y: @KANAL_Y=c]))"
def SY(nm): return f"JUMLAH_r(JUMLAH_y(@{nm}[r,y]))"
EXP("PDPT_NETO", "Ekspor: pendapatan bersih per kanal", "Export: net revenue by channel", "Rp", "SUBTOTAL", PC("PDPT_PROPERTI"), "c")
EXP("DASAR_PIUTANG", "Ekspor: dasar tagihan per kanal", "Export: billing base by channel", "Rp", "SUBTOTAL", "(" + PC("TAGIHAN_SISA") + ") * (~1 - @PORSI_INTERNAL[c])", "c")
EXP("PDPT_SAMPINGAN", "Ekspor: pendapatan produk sampingan tunai", "Export: cash by-product revenue", "Rp", "SUBTOTAL", SY("PDPT_IURAN"))
EXP("VOL_JUAL", "Ekspor: unit terjual per kanal", "Export: units sold by channel", "unit", "KUANTITAS", PC("SERAH_UNIT"), "c")
EXP("HPP", "Ekspor: beban pokok penjualan total", "Export: total cost of revenue", "Rp", "SUBTOTAL",
    SY("HPP_PROPERTI") + " + " + SY("BEBAN_GARANSI") + " + " + SY("BEBAN_NRV_R") + " + @IDLE + JUMLAH_r(@BEBAN_KAWASAN[r])")
EXP("HPP_VAR", "Ekspor: bagian variabel beban pokok", "Export: variable part of cogs", "Rp", "SUBTOTAL", SY("HPP_PROPERTI") + " + " + SY("BEBAN_GARANSI"))
EXP("BELI", "Ekspor: pembelian bahan atau barang dagang", "Export: material or merchandise purchases", "Rp", "SUBTOTAL", "~0")
EXP("SALDO_PERSEDIAAN", "Ekspor: saldo persediaan", "Export: inventory balance", "Rp", "SUBTOTAL",
    "JUMLAH_r(@BANK_RP[r] + @KEMBANG_RP[r] + @RE_RP[r]) - " + SY("CAD_NRV"))
EXP("ASET_OPS_LAIN", "Ekspor: aset operasi lain", "Export: other operating assets", "Rp", "SUBTOTAL",
    "JUMLAH_r(@UM_LAHAN[r] + @UM_KONTR[r]) + " + SY("ASET_KONTRAK") + " + " + SY("ASET_KOMISI") + " + " + SY("KPR_TAHAN_SALDO"))
EXP("LIAB_OPS_LAIN", "Ekspor: liabilitas operasi lain", "Export: other operating liabilities", "Rp", "SUBTOTAL",
    SY("LIAB_KONTRAK") + " + " + SY("UTANG_REFUND") + " + JUMLAH_r(@UTANG_KONTRAKTOR[r] + @UTANG_RETENSI[r] + @PROVISI_GARANSI[r] + @TAKSIRAN_BIAYA[r])")
EXP("PL_LAIN", "Ekspor: laba rugi lain", "Export: other profit and loss", "Rp", "SUBTOTAL", SY("PDPT_HANGUS"))
EXP("OVH_TUNAI", "Ekspor: overhead tunai", "Export: cash overhead", "Rp", "SUBTOTAL", "@POOL_TUNAI + JUMLAH_r(@BEBAN_KAWASAN[r])")
EXP("BEBAN_JUAL_ENGINE", "Ekspor: beban penjualan khusus engine", "Export: engine-specific selling cost", "Rp", "SUBTOTAL", SY("AMORT_KOMISI"))
EXP("BEBAN_JUAL_NONKAS", "Ekspor: beban penjualan engine nonkas", "Export: non-cash engine selling cost", "Rp", "SUBTOTAL", SY("AMORT_KOMISI"))
EXP("DASAR_PPN", "Ekspor: dasar PPN keluaran menurut kas diterima per kanal", "Export: output VAT base on cash received by channel", "Rp", "SUBTOTAL", "(" + PC("KAS_DITERIMA") + ") * (~1 - @PORSI_INTERNAL[c])", "c")
EXP("UPAH_VARIABEL", "Ekspor: upah harian dan borongan", "Export: daily and piece-rate wages", "Rp", "SUBTOTAL", "~0")
EXP("HC_BUTUH", "Ekspor: kebutuhan operator", "Export: operator requirement", "orang", "KUANTITAS", "~0")
EXP("HC_HARIAN", "Ekspor: pekerja harian dan borongan", "Export: daily and piece workers", "orang", "KUANTITAS", "~0")
EXP("BEBAN_KEUANGAN", "Ekspor: beban keuangan lain", "Export: other finance cost", "Rp", "SUBTOTAL", SY("AKRESI"))
EXP("BUNGA_DIKAPITALISASI", "Ekspor: bunga dikapitalisasi ke persediaan", "Export: interest capitalised to inventory", "Rp", "SUBTOTAL", "@BUNGA_KAP_TOTAL")
EXP("PPH_FINAL_BEBAN", "Ekspor: beban PPh final", "Export: final tax expense", "Rp", "SUBTOTAL", SY("PPH_FINAL_R") + " + " + SY("PPH_FINAL_BATAL"))
EXP("PPH_FINAL_SETOR", "Ekspor: setoran PPh final", "Export: final tax paid", "Rp", "SUBTOTAL", SY("PPH_FINAL_SETOR_R"))
EXP("KOREKSI_FISKAL", "Ekspor: koreksi fiskal pendapatan final", "Export: fiscal adjustment for final-taxed income", "Rp", "SUBTOTAL", "~0 - " + SY("KOREKSI_R"))
EXP("DASAR_PPN_MASUKAN", "Ekspor: dasar PPN masukan kontraktor", "Export: contractor input VAT base", "Rp", "SUBTOTAL", "JUMLAH_r(@TAGIHAN_B[r] + @TAGIHAN_P[r])")
EXP("SDM_DISERAP", "Ekspor: SDM dan penyusutan diserap engine", "Export: staff and depreciation absorbed by engine", "Rp", "SUBTOTAL",
    "@PORSI_BERSAMA * (L1.9.BIAYA_SDM[k=LANGSUNG] + L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] + L1.9.BIAYA_SDM[k=STAF_PABRIK] + L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK])")
EXP("PDPT_INTERNAL", "Ekspor: pendapatan internal grup", "Export: group internal revenue", "Rp", "SUBTOTAL", "JUMLAH_c(@IF_PDPT_NETO[c] * @PORSI_INTERNAL[c])")

# ----------------------------------------------------------------------------------------------
def tulis():
    os.makedirs(BP, exist_ok=True)
    for tab, rows in ROWS.items():
        with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
        print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
    with open(os.path.join(BP, "akun-tambahan-K15.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
        for k in BARU: w.writerow(AKUN[k])
    print("akun baru", len(BARU))

# ==============================================================================================
# LAPIS 3 PRD-72: E11 (penjualan unit) + E5 (sewa berulang)
# ==============================================================================================
T3 = "L3-PRD-72"; P3 = "L3.PRD72"
def Y(t):
    t = re.sub(r"@([A-Z][A-Z0-9_]*)", r"L2.E11.\1", t)
    t = re.sub(r"%([A-Z][A-Z0-9_]*)", r"L2.E5.\1", t)
    t = re.sub(r"\^([A-Z][A-Z0-9_]*)", rf"{P3}.\1", t)
    return t.replace("~0", "L1.0.NOL").replace("~1", "L1.0.SATU").replace("~B", "L1.0.BULAN_PER_TAHUN")
def d(nm, lid, len_, dim, masuk, lk, cat):
    R(T3, f"{P3}.{nm}", 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)
def a(nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", fr="", sifat="", cat="", akun="", fsli="", bag=3):
    R(T3, f"{P3}.{nm}", bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=Y(masuk), ue=ue, fref=fr, sifat=sifat, cat=cat, akun=akun, fsli=fsli)
def f(nm, lid, len_, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", fsli="", cat="", akun="", bag=3):
    if sat == "Rp" and not fsli: fsli = "Analisis"
    R(T3, f"{P3}.{nm}", bag, lid, len_, sat, "RUMUS", ars, rumus=Y(rumus), dim=dim, langkah=lk, masuk=Y(masuk), ue=ue, fref=fr, fsli=fsli, cat=cat, akun=akun)
def k(nm, lid, len_, sat, ars, dim, lk, src, ue="", fr="", cat="", akun="", fsli=""):
    R(T3, f"{P3}.{nm}", 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fr, cat=cat, akun=akun, fsli=fsli)
def c(nm, lid, len_, rumus, dim, lk, tie="", cat="", sat="Rp"):
    R(T3, f"{P3}.{nm}", 16, lid, len_, sat, "CEK", "MEMO", rumus=Y(rumus), dim=dim, tie=tie, langkah=lk, cat=cat)

# --- dimensi
d("PROYEK", "Proyek dan tahap pengembangan", "Project and development phase", "r", "L2.E11.PROYEK", "PR-E2.1",
  "kluster rumah tapak tahap awal; kluster rumah tapak tahap lanjutan; kawasan apartemen dan ruko. Milik E11: tanah, bangun, biaya, penjualan, serah")
d("TIPE", "Tipe unit", "Unit type", "y", "L2.E11.TIPE", "PR-E2.1",
  "rumah tapak subsidi; rumah tapak komersial; unit apartemen; ruko. Milik E11: harga, luas, harga pokok, serah")
d("KANAL_E11", "Kelas penjualan unit dan sewa", "Unit sales and rental class", "c", "L2.E11.KANAL", "PR-E3.1",
  "penjualan rumah tapak; penjualan apartemen dan ruko; sewa ritel; sewa perkantoran. E11 memiliki kanal penjualan unit; E5 memiliki kanal sewa berulang")
d("UNIT_TIPE", "Zona ruang sewa", "Rental space zone", "t", "L2.E5.UNIT_TIPE", "PR-E7.1",
  "ruang sewa ritel; ruang sewa perkantoran. Milik E5: kapasitas luas sewa, tarif, okupansi")
d("KANAL_E5", "Kelas penjualan unit dan sewa (milik sewa)", "Sales and rental class (rental owner)", "c", "L2.E5.KANAL", "PR-E7.2",
  "penjualan rumah tapak; penjualan apartemen dan ruko; sewa ritel; sewa perkantoran. E5 memiliki kanal sewa berulang; kanal penjualan unit milik E11")
d("LAYANAN", "Layanan penyewa", "Tenant services", "q", "L2.E5.LAYANAN", "PR-E7.2", "service charge area bersama; parkir. Milik E5")
d("BAHAN_E5", "Bahan pemeliharaan gedung sewa", "Rental building supplies", "m", "L2.E5.BAHAN", "PR-E7.5", "bahan pemeliharaan gedung. Milik E5")
d("ENERGI_E5", "Energi area bersama", "Common area energy", "j", "L2.E5.JENIS_ENERGI", "PR-E7.5", "listrik area bersama. Milik E5")

# --- porsi biaya bersama E11 dan E5 (L1.9.CEK_SDM_BERSAMA)
a("PORSI_E11", "Porsi biaya bersama penjualan unit", "Share of shared cost borne by unit sales", "%", "TARIF", "-", "PR-E4.5", masuk="@PORSI_BERSAMA",
  cat="Basis jam tim proyek untuk SDM dan luas lokasi untuk penyusutan; sisanya dipikul sewa berulang")
f("PORSI_E5", "Porsi biaya bersama sewa berulang", "Share of shared cost borne by recurring rental", "%", "TARIF", "L1.0.SATU - L3.PRD72.PORSI_E11", "-", "PR-E7.5",
  masuk="%PORSI_BERSAMA", cat="Jumlah porsi E11 dan E5 utuh agar L1.9.CEK_SDM_BERSAMA terpenuhi")

# --- E1 perolehan lahan
a("KELAS_TIPE", "Kelas penjualan tiap tipe unit", "Sales class of each unit type", "teks", "TEKS", "y", "PR-E3.1", masuk="@KANAL_Y",
  cat="Isi dengan anggota kelas penjualan: tipe subsidi dan komersial ke penjualan rumah tapak, apartemen dan ruko ke kelas apartemen dan ruko")
a("LUAS_LAHAN_BELI", "Luas lahan diperoleh bulan ini", "Land area acquired this month", "m²", "KUANTITAS", "r", "PR-E1.1", masuk="@TANAH_BELI_M2", ue="land")
a("HARGA_LAHAN_M2", "Harga lahan per luas tanpa PPN", "Land price per area without VAT", "Rp/m²", "TARIF", "r", "PR-E1.1", masuk="@HARGA_TANAH_M2", ue="land",
  cat="Lahan tidak dikenai PPN; bea perolehan hak dibebankan terpisah")
a("BAYAR_UM_LAHAN_L3", "Termin uang muka lahan dibayar", "Land advance instalment paid", "Rp", "MEMO", "r", "PR-E1.2; PR-E1.3", masuk="@BAYAR_UM_LAHAN",
  cat="Uang muka dicatat sebagai aset sampai peralihan hak selesai")
a("TARIF_BPHTB", "Tarif bea perolehan hak atas tanah dan bangunan", "Land acquisition duty rate", "%", "TARIF", "-", "PR-E1.4", masuk="@BPHTB_PCT")
a("BIAYA_IZIN", "Biaya izin dan pembebasan lahan", "Land permit and clearance cost", "Rp", "MEMO", "r", "PR-E1.4", masuk="@IZIN_TANAH")
a("LAHAN_KE_KEMBANG", "Luas lahan siap dikembangkan dipindah dari cadangan", "Land area moved from bank to development", "m²", "KUANTITAS", "r", "PR-E1.5", masuk="@KE_KEMBANG_M2")

# --- E2 rencana, harga, anggaran
a("UNIT_PER_TIPE", "Jumlah unit per tipe dalam rencana tapak", "Units per type in site plan", "unit", "KUANTITAS", "r,y", "PR-E2.1", masuk="@UNIT_RENCANA", ue="area")
a("LUAS_BANGUNAN_TIPE", "Luas bangunan jual per tipe", "Saleable building area per type", "m²", "KUANTITAS", "y", "PR-E2.1", masuk="@LUAS_JUAL", ue="area")
a("LUAS_TANAH_TIPE", "Luas tanah per tipe", "Land area per type", "m²", "KUANTITAS", "y", "PR-E2.1", masuk="@LUAS_TANAH_UNIT")
a("HARGA_M2", "Harga jual per luas bangunan sebelum PPN", "Selling price per building area before VAT", "Rp/m²", "TARIF", "r,y", "PR-E2.4", ue="psm", cat="Daftar harga per tipe dan tahap peluncuran")
f("HARGA_UNIT_L3", "Harga unit sama dengan luas dikali harga per luas", "Unit price equals area times price per area", "Rp/unit", "TARIF", "^HARGA_M2[r,y] * ^LUAS_BANGUNAN_TIPE[y]", "r,y", "PR-E2.4",
  masuk="@HARGA_UNIT", ue="psm")
a("SISA_BIAYA_L3", "Sisa biaya proyek sampai selesai menurut RAB", "Remaining project cost per budget", "Rp", "MEMO", "r", "PR-E2.2", masuk="@SISA_BIAYA",
  cat="Estimasi biaya total menjadi dasar alokasi biaya ke tipe menurut nilai jual relatif per luas")
f("MARGIN_RENCANA", "Margin rencana proyek menurut nilai jual dan estimasi biaya", "Planned project margin", "%", "TARIF",
  "JIKA(SAMA(JUMLAH_r(JUMLAH_y(@NILAI_JUAL_REL[r,y])), ~0), ~0, (JUMLAH_r(JUMLAH_y(@NILAI_JUAL_REL[r,y])) - JUMLAH_r(@EST_BIAYA[r])) / JUMLAH_r(JUMLAH_y(@NILAI_JUAL_REL[r,y])))",
  "-", "PR-E2.5; PR-E2.3", cat="Margin = (nilai jual - estimasi biaya) / nilai jual")

# --- E3 pemasaran, uang muka, komisi, pembatalan, pajak final
a("PESAN_TIPE", "Unit dipesan per bulan", "Units booked per month", "unit", "KUANTITAS", "r,y", "PR-E3.1", masuk="@PESAN_UNIT", ue="sell")
a("PPJB_TIPE", "Unit masuk PPJB per bulan", "Units entering sale agreement per month", "unit", "KUANTITAS", "r,y", "PR-E3.2", masuk="@PPJB_UNIT")
a("BATAL_TIPE", "Unit dibatalkan per bulan", "Units cancelled per month", "unit", "KUANTITAS", "r,y", "PR-E3.6", masuk="@BATAL_UNIT", ue="mgmt")
a("SERAH_JADWAL", "Rencana serah terima per bulan", "Planned handover per month", "unit", "KUANTITAS", "r,y", "PR-E6.3", masuk="@SERAH_RENCANA")
a("TANDA_JADI_L3", "Tanda jadi per unit dipesan", "Booking fee per unit", "Rp/unit", "TARIF", "r,y", "PR-E3.1", masuk="@TANDA_JADI")
a("DP_PPJB", "Uang muka awal per unit saat PPJB", "Initial down payment per unit", "Rp/unit", "TARIF", "r,y", "PR-E3.2; PR-E3.3", masuk="@DP_AWAL")
a("CICILAN_DP", "Cicilan uang muka bulanan per unit", "Monthly down payment instalment per unit", "Rp/unit", "TARIF", "r,y", "PR-E3.3", masuk="@ANGSURAN")
a("KOMISI_PCT_L3", "Komisi pemasaran atas harga unit", "Marketing commission on unit price", "%", "TARIF", "y", "PR-E3.5", masuk="@KOMISI_PCT_E", ue="comm; fin",
  cat="Dikapitalisasi sebagai biaya memperoleh kontrak; komisi lapis umum dikosongkan agar tidak ganda")
a("PORSI_HANGUS", "Porsi uang pembeli hangus saat batal", "Forfeited share on cancellation", "%", "TARIF", "y", "PR-E3.2; PR-E3.6", masuk="@HANGUS_PCT")
a("BAYAR_REFUND_L3", "Porsi pengembalian dana dibayar per bulan", "Monthly refund payment share", "%", "TARIF", "-", "PR-E3.6", masuk="@BAYAR_REFUND_PCT")
a("TARIF_FINAL_L3", "Tarif PPh final pengalihan tanah dan bangunan", "Final tax rate on land and building transfer", "%", "TARIF", "y", "PR-E3.7; PR-E6.4", masuk="@TARIF_FINAL")
a("PORSI_INTERNAL_E11", "Porsi penjualan ke pihak internal grup", "Share of sales to group parties", "%", "TARIF", "c", "PR-E3.1", masuk="@PORSI_INTERNAL")

# --- E4 pembangunan
a("NILAI_KONTRAK_BANGUN", "Nilai kontrak bangunan tanpa PPN", "Building contract value without VAT", "Rp", "MEMO", "r", "PR-E4.1", masuk="@NILAI_KONTRAK_B", ue="con")
a("PROGRES_BANGUN", "Progres bangunan terverifikasi per bulan", "Certified building progress per month", "%", "TARIF", "r", "PR-E4.2", masuk="@PROGRES_B")
a("NILAI_KONTRAK_INFRA", "Nilai kontrak infrastruktur dan fasum tanpa PPN", "Infrastructure contract value without VAT", "Rp", "MEMO", "r", "PR-E4.1", masuk="@NILAI_KONTRAK_P", ue="infra")
a("PROGRES_INFRA", "Progres infrastruktur terverifikasi per bulan", "Certified infrastructure progress per month", "%", "TARIF", "r", "PR-E4.2", masuk="@PROGRES_P")
a("RETENSI_KONTRAKTOR", "Porsi retensi ditahan dari tagihan kontraktor", "Retention withheld from contractor billing", "%", "TARIF", "r", "PR-E4.3", masuk="@RETENSI_PCT")
a("UM_KONTRAKTOR_BAYAR", "Uang muka kontraktor dibayar", "Contractor advance paid", "Rp", "MEMO", "r", "PR-E4.3", masuk="@BAYAR_UM_KONTR")
a("POTONG_UM_KONTRAKTOR", "Porsi tagihan yang melunasi uang muka kontraktor", "Share of billing recouping contractor advance", "%", "TARIF", "r", "PR-E4.3", masuk="@POTONG_PCT")
a("HARI_BAYAR_KONTRAKTOR", "Hari utang kontraktor sebelum dibayar", "Days payable to contractors", "hari", "KUANTITAS", "r", "PR-E4.3", masuk="@HARI_BAYAR_KONTR")
a("LEPAS_RETENSI_L3", "Porsi retensi dibayar per bulan setelah masa pemeliharaan", "Monthly retention release share", "%", "TARIF", "-", "PR-E4.7; PR-E8.4", masuk="@LEPAS_RETENSI_PCT")
a("MULAI_BANGUN", "Unit mulai dibangun per bulan", "Units started per month", "unit", "KUANTITAS", "r,y", "PR-E4.4", masuk="@MULAI_UNIT")
a("SELESAI_BANGUN", "Unit selesai dibangun per bulan", "Units completed per month", "unit", "KUANTITAS", "r,y", "PR-E4.7", masuk="@SELESAI_UNIT")
a("AKTIF_BANGUN", "Porsi bulan pengembangan aktif untuk kapitalisasi bunga", "Active development share for interest capitalisation", "%", "TARIF", "r", "PR-E4.6", masuk="@AKTIF_PCT", ue="int")
a("JAM_TIM_PROYEK", "Jam orang tim proyek", "Project team person-hours", "jam", "KUANTITAS", "r", "PR-E4.5", masuk="@JAM_ORANG_R", ue="infra")
a("JAM_ALAT_PROYEK", "Jam alat proyek", "Project equipment hours", "jam", "KUANTITAS", "r", "PR-E4.5", masuk="@JAM_MESIN_R")
a("LUAS_LOKASI_AKTIF", "Luas lokasi proyek aktif", "Active project site area", "m²", "KUANTITAS", "r", "PR-E4.5", masuk="@LUAS_LOKASI")
a("LUAS_LOKASI_NORMAL", "Luas lokasi aktif normal", "Normal active site area", "m²", "KUANTITAS", "-", "PR-E4.5", masuk="@KAP_NORMAL_M2")
a("BIAYA_PERIZINAN_DASAR", "Biaya perizinan dan legalitas proyek dasar harga awal", "Project permit cost at base prices", "Rp", "MEMO", "-", "PR-E4.5", masuk="@POOL_PERIZINAN_DASAR")
a("BIAYA_KEAMANAN_DASAR", "Biaya keamanan lokasi dasar harga awal", "Site security cost at base prices", "Rp", "MEMO", "-", "PR-E4.5", masuk="@POOL_KEAMANAN_DASAR")
a("BIAYA_ASURANSI_CAR_DASAR", "Biaya asuransi pekerjaan dasar harga awal", "Works insurance at base prices", "Rp", "MEMO", "-", "PR-E4.5", masuk="@POOL_ASURANSI_DASAR")
a("BIAYA_PEML_LOKASI_DASAR", "Biaya pemeliharaan lokasi dasar harga awal", "Site upkeep at base prices", "Rp", "MEMO", "-", "PR-E4.5", masuk="@POOL_PEML_LOKASI_DASAR")

# --- E5 pengakuan pendapatan, E6 KPR dan serah, E8 garansi
a("SEPANJANG_L3", "Porsi penjualan diakui sepanjang waktu per proyek", "Over-time recognised share per project", "%", "TARIF", "r", "PR-E5.1", masuk="@SEPANJANG", ue="pct",
  cat="Bawaan kosong: pengakuan titik waktu saat serah; terisi hanya bila perjanjian memenuhi syarat sepanjang waktu")
a("TARIF_DISKONTO_L3", "Suku diskonto tahunan komponen pendanaan uang muka", "Annual discount rate on advances", "%", "TARIF", "-", "PR-E5.7", masuk="@TARIF_DISKONTO")
a("PORSI_UM_JAUH", "Porsi uang muka dengan jarak lebih dari setahun ke pengakuan", "Share of advances older than a year", "%", "TARIF", "r", "PR-E5.7", masuk="@PORSI_UM_PANJANG")
a("KPR_PORSI", "Porsi harga dibiayai KPR", "Mortgage-financed share of price", "%", "TARIF", "y", "PR-E6.1; PR-E6.2", masuk="@KPR_PCT")
a("TAHAN_BANK_PORSI", "Porsi pencairan KPR ditahan bank sampai sertifikat terbit", "Mortgage share held by bank until title", "%", "TARIF", "y", "PR-E6.5", masuk="@TAHAN_PCT")
a("LEPAS_TAHAN_L3", "Porsi dana ditahan bank dilepas per bulan", "Monthly release share of held funds", "%", "TARIF", "-", "PR-E6.5", masuk="@LEPAS_TAHAN_PCT")
a("GARANSI_PER_UNIT", "Biaya garansi bangunan per unit diserahterimakan", "Warranty cost per unit handed over", "Rp/unit", "TARIF", "y", "PR-E8.2", masuk="@GARANSI_UNIT", ue="war")
a("PAKAI_GARANSI_L3", "Porsi provisi garansi dipakai per bulan", "Monthly warranty provision usage", "%", "TARIF", "-", "PR-E8.2; PR-E8.1", masuk="@PAKAI_GARANSI_PCT")
a("IURAN_PER_UNIT", "Iuran pengelolaan lingkungan per unit per bulan", "Estate levy per unit per month", "Rp/unit", "TARIF", "y", "PR-E8.3", masuk="@IURAN_UNIT")
a("BEBAN_KAWASAN_L3", "Biaya pengelolaan kawasan sebelum serah", "Estate management cost before handover", "Rp", "ARUS", "r", "PR-E8.3", masuk="@BEBAN_KAWASAN",
  akun="K15_BEBAN_KAWASAN", fsli="Beban pokok penjualan – pengelolaan kawasan")
a("NRV_PER_UNIT", "Nilai realisasi neto per unit selesai belum terjual", "Net realisable value per completed unsold unit", "Rp/unit", "TARIF", "y", "PR-E8.4; PR-E5.5", masuk="@NRV_UNIT")

# --- E5 sewa berulang (properti sewa)
a("LUAS_SEWA", "Luas ruang sewa tersedia per zona", "Leasable area per zone", "unit", "KUANTITAS", "t", "PR-E7.1", masuk="%UNIT_FISIK", ue="rent",
  cat="Unit sewa dihitung per meter persegi")
a("LUAS_TUTUP_SEWA", "Luas ruang tidak dapat disewakan", "Unlettable area", "unit", "KUANTITAS", "t", "PR-E7.1", masuk="%UNIT_TUTUP")
a("HARI_TUTUP_SEWA", "Hari tidak tersedia dalam bulan", "Days unavailable in month", "hari", "KUANTITAS", "t", "PR-E7.2", masuk="%HARI_TUTUP")
f("PUTARAN_SEWA", "Putaran tunggal sewa per unit per hari", "Single rental turn per unit per day", "putaran/hari", "TARIF", "~1", "t", "PR-E7.1", masuk="%PUTARAN",
  cat="Sewa bulanan: ruang tersewa sepanjang hari kalender")
f("LUAS_PER_UNIT_SEWA", "Luas per unit sewa", "Area per rental unit", "m²", "KUANTITAS", "~1", "t", "PR-E7.1", masuk="%LUAS_UNIT")
a("LUAS_TERISI", "Luas ruang sewa terisi menurut kontrak", "Leased area per contract", "m²", "KUANTITAS", "t,c", "PR-E7.1; PR-E7.2", ue="rent")
f("PERMINTAAN_SEWA", "Permintaan sewa dalam unit-hari", "Rental demand in unit-days", "unit-waktu", "KUANTITAS", "^LUAS_TERISI[t,c] * L1.1.HARI_KAL", "t,c", "PR-E7.1; PR-E7.2",
  masuk="%PERMINTAAN", cat="Luas terisi dikali hari kalender bulan berjalan")
a("TARIF_SEWA_M2", "Tarif sewa per luas per bulan", "Rent per area per month", "Rp/unit", "TARIF", "t,c", "PR-E7.1", ue="rent")
f("TARIF_SEWA_HARI", "Tarif sewa per unit-hari", "Rent per unit-day", "Rp/unit-waktu", "TARIF", "^TARIF_SEWA_M2[t,c] / L1.1.HARI_KAL", "t,c", "PR-E7.1", masuk="%TARIF")
a("DISKON_SEWA", "Potongan sewa dan masa bebas sewa", "Rent discounts and free periods", "%", "TARIF", "t,c", "PR-E7.1", masuk="%DISKON_PCT")
a("INTENSITAS_SC", "Layanan per unit-hari terjual", "Service volume per unit-day sold", "satuan layanan/unit-waktu", "TARIF", "q,t", "PR-E7.2", masuk="%INTENSITAS")
a("TARIF_SC", "Tarif service charge dan parkir per satuan", "Service charge and parking rate", "Rp/satuan layanan", "TARIF", "q,c", "PR-E7.2", masuk="%TARIF_LAYANAN")
a("SEWA_DITERIMA_MUKA", "Sewa diterima di muka", "Rent received in advance", "Rp", "ARUS", "c", "PR-E7.2", masuk="%TERIMA_MUKA", akun="UM_JUAL", fsli="Sewa diterima di muka")
a("MASA_SEWA_MUKA", "Masa sewa yang dicakup pembayaran di muka", "Months covered by advance rent", "bulan", "KUANTITAS", "c", "PR-E7.2", masuk="%MASA_MUKA")
a("DEPOSIT_SEWA_TERIMA", "Deposit sewa diterima", "Rental deposit received", "Rp", "ARUS", "c", "PR-E7.3", masuk="%DEPOSIT_TERIMA", akun="K5_JAMINAN", fsli="Uang jaminan sewa")
a("DEPOSIT_SEWA_KEMBALI", "Deposit sewa dikembalikan", "Rental deposit returned", "Rp", "ARUS", "c", "PR-E7.3", masuk="%DEPOSIT_KEMBALI", akun="K5_JAMINAN", fsli="Uang jaminan sewa")
a("DEPOSIT_SEWA_POTONG", "Deposit sewa dipotong", "Rental deposit deducted", "Rp", "ARUS", "c", "PR-E7.3", masuk="%DEPOSIT_POTONG", akun="K5_JAMINAN", fsli="Uang jaminan sewa")
a("PEROLEHAN_PROPERTI_SEWA", "Perolehan properti investasi", "Investment property acquisition", "Rp", "ARUS", "-", "PR-E7.4", masuk="%CAPEX_PROPERTI", akun="K5_PROP_INV",
  fsli="Properti investasi – harga perolehan", cat="Pemindahan dari persediaan ke properti investasi saat penggunaan berubah belum dimodelkan (lihat PETA)")
a("LISTRIK_SEWA_DASAR", "Listrik area bersama dasar harga awal", "Common area power at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_LISTRIK_DASAR")
a("AIR_SEWA_DASAR", "Air area bersama dasar harga awal", "Common area water at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_AIR_DASAR")
a("PEML_ALAT_SEWA_DASAR", "Pemeliharaan lift dan mekanikal dasar harga awal", "Mechanical upkeep at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_PEML_ALAT_DASAR")
a("PEML_BANGUNAN_SEWA_DASAR", "Pemeliharaan bangunan sewa dasar harga awal", "Rental building upkeep at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_PEML_BANG_DASAR")
a("KEBERSIHAN_SEWA_DASAR", "Kebersihan dan keamanan area sewa dasar harga awal", "Rental area cleaning and security at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_KEBERSIHAN_DASAR")
a("MUTU_SEWA_DASAR", "Keselamatan gedung sewa dasar harga awal", "Rental building safety at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_MUTU_DASAR")
a("ASURANSI_SEWA_DASAR", "Asuransi gedung sewa dasar harga awal", "Rental building insurance at base prices", "Rp", "MEMO", "-", "PR-E7.5", masuk="%POOL_ASURANSI_DASAR")
a("OKUPANSI_NORMAL_SEWA", "Okupansi normal properti sewa", "Normal occupancy of rental property", "%", "TARIF", "-", "PR-E7.5", masuk="%OKUPANSI_NORMAL")

# --- baris tampilan pohon driver (UE) dan peta FSLI
f("V_PDPT_PROPERTI", "Pendapatan penjualan properti seluruh proyek", "Property sales revenue all projects", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@PDPT_PROPERTI[r,y]))", "-", "PR-E5.2",
  ue="rev", fr="F1", fsli="Pendapatan penjualan properti", cat="Bawaan titik waktu saat serah; mode sepanjang waktu per proyek lewat persentase penyelesaian")
f("V_HPP_PROPERTI", "Beban pokok penjualan properti seluruh proyek", "Property cost of sales all projects", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@HPP_PROPERTI[r,y]))", "-", "PR-E5.3; PR-E2.3",
  ue="cogs", fr="F2", fsli="Beban pokok penjualan properti")
f("V_PENDAPATAN_SEWA", "Pendapatan sewa dan service charge", "Rental and service charge revenue", "Rp", "MEMO", "JUMLAH_c(%IF_PDPT_NETO[c])", "-", "PR-E7.2",
  fr="F3", fsli="Pendapatan sewa dan service charge")
f("V_BEBAN_OPS_SEWA", "Beban operasi properti sewa", "Rental property operating cost", "Rp", "MEMO", "%IF_HPP", "-", "PR-E7.5", fr="F4", fsli="Beban operasi properti")
f("V_NOI_SEWA", "Pendapatan operasi neto properti sewa", "Net operating income of rental property", "Rp", "MEMO", "^V_PENDAPATAN_SEWA - ^V_BEBAN_OPS_SEWA", "-", "PR-E7.2; PR-E7.5",
  ue="rent", fsli="Analisis")
f("V_LABA_KOTOR", "Laba kotor penjualan unit ditambah operasi sewa", "Gross profit of unit sales plus rental operations", "Rp", "MEMO", "^V_PDPT_PROPERTI - ^V_HPP_PROPERTI + ^V_NOI_SEWA", "-", "PR-E5.2; PR-E5.3; PR-E7.5",
  ue="gm", fsli="Analisis")
f("V_HARGA_M2", "Harga rata-rata per luas jual", "Average price per saleable area", "Rp/m²", "TARIF",
  "JUMLAH_r(JUMLAH_y(@NILAI_JUAL_REL[r,y])) / JUMLAH_r(JUMLAH_y(@UNIT_RENCANA[r,y] * @LUAS_JUAL[y]))", "-", "PR-E2.4", ue="psm")
f("V_LUAS_JUAL", "Luas jual rencana", "Planned saleable area", "m²", "KUANTITAS", "JUMLAH_r(JUMLAH_y(@UNIT_RENCANA[r,y] * @LUAS_JUAL[y]))", "-", "PR-E2.1", ue="area")
f("V_TINGKAT_JUAL", "Tingkat penjualan terhadap unit tersedia", "Sell-through against available units", "%", "TARIF",
  "JIKA(SAMA(JUMLAH_r(JUMLAH_y(@UNIT_RENCANA[r,y])), ~0), ~0, JUMLAH_r(JUMLAH_y(@KUM_JUAL[r,y])) / JUMLAH_r(JUMLAH_y(@UNIT_RENCANA[r,y])))", "-", "PR-E3.1", ue="sell")
f("V_LAHAN_M2", "Biaya lahan per luas jual yang mulai dibangun", "Land cost per saleable area started", "Rp/m²", "TARIF",
  "JUMLAH_r(@KE_RE_RP[r]) / JUMLAH_r(JUMLAH_y(@MULAI_UNIT[r,y] * @LUAS_JUAL[y]))", "-", "PR-E1.4; PR-E1.5", ue="land")
f("V_KONSTRUKSI_M2", "Biaya konstruksi per luas jual yang mulai dibangun", "Construction cost per saleable area started", "Rp/m²", "TARIF",
  "JUMLAH_r(@TAGIHAN_B[r]) / JUMLAH_r(JUMLAH_y(@MULAI_UNIT[r,y] * @LUAS_JUAL[y]))", "-", "PR-E4.4", ue="con")
f("V_BERSAMA_M2", "Biaya bersama per luas jual yang mulai dibangun", "Shared cost per saleable area started", "Rp/m²", "TARIF",
  "JUMLAH_r(@TAGIHAN_P[r] + @OVH_KAPITAL[r]) / JUMLAH_r(JUMLAH_y(@MULAI_UNIT[r,y] * @LUAS_JUAL[y]))", "-", "PR-E4.5; PR-E2.3", ue="infra")
f("V_BUNGA_M2", "Bunga dikapitalisasi per luas jual yang mulai dibangun", "Capitalised interest per saleable area started", "Rp/m²", "TARIF",
  "@BUNGA_KAP_TOTAL / JUMLAH_r(JUMLAH_y(@MULAI_UNIT[r,y] * @LUAS_JUAL[y]))", "-", "PR-E4.6", ue="int", fr="F9")
f("V_KOMISI_UNIT", "Komisi per unit dipesan", "Commission per unit booked", "Rp/unit", "TARIF",
  "JUMLAH_r(JUMLAH_y(@KOMISI_TIMBUL[r,y])) / JUMLAH_r(JUMLAH_y(@PESAN_EF[r,y]))", "-", "PR-E3.5", ue="comm")
f("V_PCT_SELESAI", "Persentase penyelesaian seluruh proyek", "Overall completion percentage", "%", "TARIF",
  "JIKA(SAMA(JUMLAH_r(@EST_BIAYA[r]), ~0), ~0, JUMLAH_r(@KUM_BIAYA[r]) / JUMLAH_r(@EST_BIAYA[r]))", "-", "PR-E4.5", ue="pct")
f("V_PPH_FINAL", "Beban PPh final penjualan properti", "Final tax expense on property sales", "Rp", "MEMO", "@IF_PPH_FINAL_BEBAN", "-", "PR-E6.4; PR-E3.7",
  ue="tax", fr="F5", fsli="Beban pajak final atas penjualan properti")
f("V_MODAL_KERJA", "Modal kerja proyek", "Project working capital", "Rp", "MEMO",
  "JUMLAH_r(@BANK_RP[r] + @KEMBANG_RP[r] + @RE_RP[r]) + JUMLAH_r(JUMLAH_y(@ASET_KONTRAK[r,y])) - JUMLAH_r(JUMLAH_y(@LIAB_KONTRAK[r,y]))", "-", "PR-E3.4; PR-E4.4; PR-E5.4",
  ue="wc", fsli="Analisis")
f("V_GARANSI_UNIT", "Beban garansi per unit diserahterimakan", "Warranty cost per unit handed over", "Rp/unit", "TARIF",
  "JUMLAH_r(JUMLAH_y(@BEBAN_GARANSI[r,y])) / JUMLAH_r(JUMLAH_y(@SERAH_UNIT[r,y]))", "-", "PR-E8.2", ue="war")
f("V_PENDANAAN", "Beban pendanaan atas uang muka pembeli", "Financing cost on buyer advances", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@AKRESI[r,y]))", "-", "PR-E5.7",
  ue="fin", fr="F26", fsli="Beban bunga komponen pendanaan atas uang muka")
f("V_PENY_PROP_INV", "Penyusutan atau perubahan nilai wajar properti investasi", "Investment property depreciation or fair value change", "Rp", "MEMO", "%IF_PENY_LAIN", "-", "PR-E7.4",
  ue="cx", fr="F21", fsli="Beban penyusutan atau perubahan nilai wajar properti investasi",
  cat="Belum terisi: engine sewa belum memodelkan penyusutan atau nilai wajar; menunggu tambalan engine sewa oleh kartu lain")
f("V_PPH_FINAL_SEWA", "PPh final atas sewa tanah dan bangunan", "Final tax on rent", "Rp", "MEMO", "%IF_PPH_FINAL_BEBAN", "-", "PR-E7.6", fr="F20", fsli="Beban pajak final atas sewa",
  cat="Belum terisi: engine sewa belum memodelkan PPh final atas sewa; menunggu tambalan engine sewa oleh kartu lain")
f("V_IURAN_HANGUS", "Iuran pengelolaan dan uang hangus", "Estate levy and forfeited deposits", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@PDPT_IURAN[r,y] + @PDPT_HANGUS[r,y]))", "-", "PR-E8.3; PR-E3.6",
  ue="mgmt", fsli="Analisis")
f("V_UM_LAHAN", "Uang muka pembelian lahan", "Land purchase advance", "Rp", "MEMO", "JUMLAH_r(@UM_LAHAN[r])", "-", "PR-E1.3", fr="F6", fsli="Uang muka pembelian lahan")
f("V_PERS_LAHAN", "Persediaan lahan yang akan dikembangkan", "Land inventory to be developed", "Rp", "MEMO", "JUMLAH_r(@BANK_RP[r] + @KEMBANG_RP[r])", "-", "PR-E1.4; PR-E1.5",
  fr="F7", fsli="Persediaan lahan yang akan dikembangkan")
f("V_PERS_BANGUN", "Persediaan properti dalam pengembangan", "Property under development inventory", "Rp", "MEMO", "JUMLAH_r(@RE_RP[r])", "-", "PR-E4.4", fr="F8", fsli="Persediaan properti dalam pengembangan")
f("V_ASET_KOMISI", "Aset biaya memperoleh kontrak", "Contract acquisition cost asset", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@ASET_KOMISI[r,y]))", "-", "PR-E3.5", fr="F10", fsli="Aset biaya memperoleh kontrak")
f("V_ASET_KONTRAK", "Aset kontrak penjualan unit", "Contract asset from unit sales", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@ASET_KONTRAK[r,y]))", "-", "PR-E5.4", fr="F11", fsli="Aset kontrak (tagihan belum ditagih)")
f("V_LIAB_KONTRAK", "Liabilitas kontrak uang muka pembeli", "Contract liability buyer advances", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@LIAB_KONTRAK[r,y]))", "-", "PR-E3.3; PR-E3.4",
  fr="F12", fsli="Liabilitas kontrak (uang muka pembeli)")
f("V_UTANG_REFUND", "Utang pengembalian pembeli", "Buyer refund payable", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@UTANG_REFUND[r,y]))", "-", "PR-E3.6", fr="F13", fsli="Utang pengembalian pembeli")
f("V_UTANG_RETENSI", "Utang retensi kontraktor", "Contractor retention payable", "Rp", "MEMO", "JUMLAH_r(@UTANG_RETENSI[r])", "-", "PR-E4.3; PR-E8.4", fr="F14", fsli="Utang retensi kontraktor")
f("V_PIUTANG_PEMBELI", "Piutang pembeli unit", "Buyer receivables", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@TAGIHAN_SISA[r,y]))", "-", "PR-E6.2; PR-E6.6", fr="F15", fsli="Piutang pembeli unit")
f("V_DEPOSIT_SEWA", "Liabilitas uang jaminan sewa", "Rental deposit liability", "Rp", "MEMO", "JUMLAH_c(%SALDO_DEPOSIT[c])", "-", "PR-E7.3", fr="F16", fsli="Liabilitas uang jaminan sewa")
f("V_PROP_INV", "Properti investasi pada harga perolehan", "Investment property at cost", "Rp", "MEMO", "%SALDO_PROPERTI", "-", "PR-E7.4", fr="F17", fsli="Properti investasi")
f("V_PROVISI_GARANSI", "Provisi garansi bangunan", "Building warranty provision", "Rp", "MEMO", "JUMLAH_r(@PROVISI_GARANSI[r])", "-", "PR-E8.2", fr="F18", fsli="Provisi garansi bangunan")
f("V_PAJAK_FINAL_MUKA", "Pajak final dibayar di muka", "Final tax prepaid", "Rp", "MEMO", "L1.13.SALDO_PPH_FINAL", "-", "PR-E3.7; PR-E6.4", fr="F19", fsli="Pajak final dibayar di muka")
f("V_BEBAN_GARANSI", "Beban garansi bangunan", "Building warranty expense", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@BEBAN_GARANSI[r,y]))", "-", "PR-E8.2", fr="F22", fsli="Beban garansi bangunan")
f("V_AMORT_KOMISI", "Amortisasi biaya memperoleh kontrak", "Contract acquisition cost amortisation", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@AMORT_KOMISI[r,y]))", "-", "PR-E5.6", fr="F23", fsli="Amortisasi biaya memperoleh kontrak")
f("V_HANGUS", "Pendapatan uang hangus pembatalan", "Forfeited deposit income", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@PDPT_HANGUS[r,y]))", "-", "PR-E3.6", fr="F24", fsli="Pendapatan uang hangus pembatalan")
f("V_IURAN", "Pendapatan iuran pengelolaan lingkungan", "Estate management levy income", "Rp", "MEMO", "JUMLAH_r(JUMLAH_y(@PDPT_IURAN[r,y]))", "-", "PR-E8.3", fr="F25", fsli="Pendapatan iuran pengelolaan lingkungan")

f("V_MARGIN_PROYEK", "Margin proyek penjualan unit", "Unit sales project margin", "%", "TARIF",
  "JIKA(SAMA(JUMLAH_r(JUMLAH_y(@PDPT_PROPERTI[r,y])), ~0), ~0, (JUMLAH_r(JUMLAH_y(@PDPT_PROPERTI[r,y])) - JUMLAH_r(JUMLAH_y(@HPP_PROPERTI[r,y]))) / JUMLAH_r(JUMLAH_y(@PDPT_PROPERTI[r,y])))",
  "-", "PR-E8.5; PR-E8.4", cat="Margin akhir dan saldo tersisa per proyek dibaca dari persediaan dan liabilitas kontrak")

# --- pembanding aktual dan tie
k("PDPT_GL", "Pendapatan penjualan properti menurut buku besar", "Property sales revenue per ledger", "Rp", "ARUS", "-", "PR-E5.2", "Neraca saldo penjualan properti",
  akun="K15_PDPT_PROPERTI", fsli="Pendapatan penjualan properti")
c("CEK_PDPT_GL", "Cek pendapatan model sama dengan buku besar", "Revenue model vs ledger", "^V_PDPT_PROPERTI - ^PDPT_GL", "-", "PR-E5.2", tie="T1",
  cat="Selisih berarti unit atau tahap belum dimasukkan")
k("LIAB_KONTRAK_GL", "Saldo liabilitas kontrak menurut buku besar", "Contract liability balance per ledger", "Rp", "SALDO", "-", "PR-E3.4", "Neraca saldo liabilitas kontrak",
  akun="K15_LIAB_KONTRAK", fsli="Liabilitas kontrak")
c("CEK_LIAB_KONTRAK_GL", "Cek uang muka pembeli model sama dengan saldo buku besar", "Buyer advances model vs ledger balance", "^V_LIAB_KONTRAK - ^LIAB_KONTRAK_GL", "-", "PR-E3.4", tie="T2",
  cat="Selisih berarti penerimaan tidak terpetakan ke unit")
k("PERSEDIAAN_GL", "Persediaan real estat per proyek menurut buku besar", "Real estate inventory per project per ledger", "Rp", "SALDO", "r", "PR-E4.4", "Neraca saldo persediaan properti per proyek",
  akun="K15_PERS_REAL_ESTAT", fsli="Persediaan real estat")
c("CEK_PERSEDIAAN_GL", "Cek persediaan model sama dengan buku besar", "Inventory model vs ledger", "@KEMBANG_RP[r] + @RE_RP[r] - ^PERSEDIAAN_GL[r]", "r", "PR-E4.4", tie="T3",
  cat="Selisih berarti tagihan belum dicatat atau biaya salah proyek")
k("SERAH_KUM_BA", "Serah terima kumulatif menurut register berita acara", "Cumulative handover per handover register", "unit", "KUANTITAS", "r,y", "PR-E6.3", "Register berita acara serah terima dan daftar sertifikat")
c("CEK_SERAH_KUM", "Cek serah terima kumulatif model sama dengan register", "Cumulative handover model vs register", "@KUM_SERAH[r,y] - ^SERAH_KUM_BA[r,y]", "r,y", "PR-E6.3", tie="T4", sat="unit",
  cat="Selisih berarti unit diakui tanpa berita acara atau berita acara belum dicatat")
k("LUAS_TERISI_DAFTAR", "Luas terisi menurut daftar penyewa", "Occupied area per tenant register", "m²", "KUANTITAS", "-", "PR-E7.2", "Daftar penyewa dan faktur sewa")
c("CEK_LUAS_TERISI", "Cek luas terisi model sama dengan daftar penyewa", "Occupied area model vs tenant register",
  "JUMLAH_t(JUMLAH_c(%TERJUAL[t,c])) / L1.1.HARI_KAL - ^LUAS_TERISI_DAFTAR", "-", "PR-E7.2", tie="T5", sat="m²", cat="Selisih berarti unit terisi tidak ditagih")
k("KPR_MUTASI_BANK", "Penerimaan dari bank penyalur KPR menurut rekening koran", "Mortgage bank receipts per statement", "Rp", "ARUS", "-", "PR-E6.2", "Rekening koran penerimaan KPR",
  akun="KAS", fsli="Kas dari pencairan KPR")
c("CEK_KPR_MUTASI", "Cek KPR cair ditambah pelepasan dana ditahan sama dengan rekening koran", "Mortgage disbursed plus released funds vs statement",
  "JUMLAH_r(JUMLAH_y(@KPR_CAIR[r,y] + @PELEPASAN_TAHAN[r,y])) - ^KPR_MUTASI_BANK", "-", "PR-E6.2", tie="T6", cat="Selisih berarti pencairan belum dipetakan ke unit atau ditahan bank")
k("SETOR_FINAL_BUKTI", "PPh final disetor menurut bukti setor", "Final tax paid per payment slip", "Rp", "ARUS", "-", "PR-E3.7", "Bukti setor pajak",
  akun="UTANG_PPH_FINAL", fsli="Pajak final dibayar di muka")
c("CEK_SETOR_FINAL", "Cek setoran PPh final model sama dengan bukti setor", "Final tax paid model vs payment slip", "@IF_PPH_FINAL_SETOR - ^SETOR_FINAL_BUKTI", "-", "PR-E3.7", tie="T7",
  cat="Selisih berarti tarif atau dasar kas salah")

# ----------------------------------------------------------------------------------------------
def tulis():
    os.makedirs(BP, exist_ok=True)
    for tab, rows in ROWS.items():
        with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
        print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
    with open(os.path.join(BP, "akun-tambahan-K15.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
        for kk in BARU: w.writerow(AKUN[kk])
    print("akun baru", len(BARU))
tulis()

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"2":"kapasitas dan tanah","3":"harga, pendapatan, dan penjualan","4":"biaya dan pool","5":"bahan","6":"biaya proyek, garansi, dan nilai",
        "8":"penjualan","9":"SDM","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
BELUM_MAN = {
 "PR-E7.4": "penyusutan atau nilai wajar properti investasi belum ada di engine sewa berulang; perolehan dan saldo pada harga perolehan sudah terpetakan; menunggu tambalan engine sewa oleh kartu lain",
 "PR-E7.6": "PPh final atas sewa belum ada di engine sewa berulang (ekspor pajak final engine sewa masih kosong); menunggu tambalan engine sewa oleh kartu lain",
 "F20": "beban pajak final sewa: baris tampilan sudah merujuk ekspor engine sewa yang masih kosong; terisi setelah engine sewa ditambal",
 "F21": "penyusutan atau nilai wajar properti investasi: baris tampilan sudah merujuk ekspor penyusutan engine sewa yang masih kosong; terisi setelah engine sewa ditambal",
 "ue:cx": "simpul penyusutan atau nilai wajar properti investasi: baris tampilan merujuk ekspor engine sewa yang masih kosong; terisi setelah engine sewa ditambal",
}
CATATAN_SEBAGIAN = {
 "PR-E1.5": "sebagian: persediaan lahan untuk dijual terpetakan; pemindahan lahan ke properti investasi saat peruntukan berubah belum dimodelkan",
 "PR-E6.5": "dana KPR ditahan bank dicatat sebagai aset operasi lain; kandidat naik lapis menjadi kas dibatasi di lapis umum",
}
NONKEU = {
 "PR-E8.1": "jumlah keluhan dan jenis cacat adalah data layanan; dampak uangnya sudah lewat biaya garansi per unit dan porsi pemakaian provisi",
}
rows = ROWS[T3]; idx = {}
for r in rows:
    for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
    for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
    for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
fp = os.path.join(PETA, "PETA-PRD-72.csv")
rin = list(csv.DictReader(open(fp, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
for p in rin:
    rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
    if p["langkah"] in BELUM_MAN:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[p["langkah"]]
    elif rs:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = CATATAN_SEBAGIAN.get(p["langkah"], "")
        bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
        p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
    elif p["langkah"] in NONKEU:
        p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[p["langkah"]]
    else:
        p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris lapis khusus untuk langkah ini"; belum.append(p["langkah"])
with open(fp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
from collections import Counter
print("PETA PRD-72", len(rin), dict(Counter(p["status"] for p in rin)), "tanpa baris:", belum)
