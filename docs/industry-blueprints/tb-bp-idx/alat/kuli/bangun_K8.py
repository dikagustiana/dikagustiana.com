"""Kuli K8: engine E8 (jam orang) dan lapis 3 untuk OPS-50, OPS-52, OPS-53, OPS-54.
Tanpa angka bisnis. Keluaran: registry-L2-E8.csv, registry-L3-<KODE>.csv, akun-tambahan-K8.csv, PETA-<KODE>.csv."""
import csv, json, os, re
BP = "/home/claude/kerja/bp"
PETA_IN = "/home/claude/alat/kuli/K8/peta_asli"
PETA_OUT = "/home/claude/kerja/peta"
SPEC = "/home/claude/kerja/spec56.json"

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}
BARU = {}

def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
    BARU[kunci] = AKUN[kunci]

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "",
        sumber_aktual=src, catatan=cat))

# akun yang sudah ada di usulan (tidak diubah)
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"])

# ---------------- akun baru milik engine E8 (nama khas jasa agar tidak bentrok dengan kuli lain) ----------------
A("K8_PDPT_JASA", "Pendapatan jasa jam orang – per lini jasa", 2, "pendapatan")
A("K8_POT_SLA", "Potongan SLA dan KPI jasa jam orang", 2, "pendapatan")
A("K8_PDPT_ULANG", "Pendapatan penagihan ulang biaya perjalanan jasa jam orang", 2, "pendapatan")
A("K8_ASET_KONTRAK", "Aset kontrak – pekerjaan jasa belum ditagih", 2, "aset")
A("K8_LIAB_MUKA", "Liabilitas kontrak – pendapatan jasa diterima di muka", 2, "liabilitas")
A("K8_UM_DINAS", "Uang muka dinas jasa", 2, "aset")
A("K8_UTANG_GAJI", "Utang gaji dan upah tenaga jasa", 2, "liabilitas")
A("K8_PERS_HABIS", "Persediaan reagen, material, dan perlengkapan habis pakai jasa", 2, "aset")
A("K8_HPP", "Beban pokok jasa – per lini jasa", 2, "beban")
A("K8_BENCH", "Beban pokok jasa – tenaga menganggur", 2, "beban")
A("K8_DINAS", "Beban pokok jasa – perjalanan dinas", 2, "beban")
A("K8_SUBKON", "Beban pokok jasa – subkontraktor", 2, "beban")
A("K8_LAIN", "Beban pokok jasa – biaya langsung lain", 2, "beban")
POOLS8 = [("PEML_ALAT", "Pemeliharaan dan kalibrasi peralatan", "Equipment maintenance and calibration", "SEMI", "JAM_MESIN", "FA FA-E"),
          ("KENDARAAN", "Kendaraan operasional", "Operational vehicles", "SEMI", "JAM_ORANG", "EXP E-F"),
          ("LISENSI", "Akreditasi dan lisensi layanan", "Accreditation and service licences", "TETAP", "VOL_OUTPUT", "EXP E-E"),
          ("UTIL_OPS", "Utilitas operasi", "Operations utilities", "SEMI", "JAM_MESIN", "EXP E-B"),
          ("ASURANSI_OPS", "Asuransi operasi dan tanggung gugat", "Operations and liability insurance", "TETAP", "JAM_ORANG", "ACR A"),
          ("PELATIHAN", "Pelatihan dan sertifikasi personel", "Staff training and certification", "TETAP", "JAM_ORANG", "PAY P-A"),
          ("PEML_FASILITAS", "Pemeliharaan fasilitas operasi", "Operations facility upkeep", "TETAP", "LUAS", "FA FA-E")]
for k, n, *_ in POOLS8: A("K8_OVH_" + k, "Overhead jasa jam orang – " + n.lower(), 2, "beban")

# ---------------- antarmuka (kontrak L2.IF) ----------------
IFK = [("PDPT_NETO", "Pendapatan bersih per kanal", "Net revenue by channel", "Rp", "SUBTOTAL", "c"),
    ("DASAR_PIUTANG", "Dasar tagihan per kanal", "Billing base by channel", "Rp", "SUBTOTAL", "c"),
    ("PDPT_SAMPINGAN", "Pendapatan produk sampingan tunai", "Cash by-product revenue", "Rp", "SUBTOTAL", "-"),
    ("VOL_JUAL", "Unit terjual per kanal", "Units sold by channel", "unit", "KUANTITAS", "c"),
    ("HPP", "Beban pokok penjualan total", "Total cost of revenue", "Rp", "SUBTOTAL", "-"),
    ("HPP_VAR", "Bagian variabel beban pokok", "Variable part of COGS", "Rp", "SUBTOTAL", "-"),
    ("BELI", "Pembelian bahan atau barang dagang", "Material or merchandise purchases", "Rp", "SUBTOTAL", "-"),
    ("SALDO_PERSEDIAAN", "Saldo persediaan", "Inventory balance", "Rp", "SUBTOTAL", "-"),
    ("ASET_OPS_LAIN", "Aset operasi lain dari engine", "Other operating assets", "Rp", "SUBTOTAL", "-"),
    ("LIAB_OPS_LAIN", "Liabilitas operasi lain dari engine", "Other operating liabilities", "Rp", "SUBTOTAL", "-"),
    ("PL_LAIN", "Laba rugi lain dari engine", "Other engine profit or loss", "Rp", "SUBTOTAL", "-"),
    ("UPAH_VARIABEL", "Upah harian dan borongan dari operasi", "Variable wages from operations", "Rp", "SUBTOTAL", "-"),
    ("HC_BUTUH", "Kebutuhan operator", "Operator requirement", "orang", "KUANTITAS", "-"),
    ("HC_HARIAN", "Pekerja harian dan borongan", "Daily and piece workers", "orang", "KUANTITAS", "-"),
    ("OVH_TUNAI", "Overhead tunai", "Cash overhead", "Rp", "SUBTOTAL", "-"),
    ("BEBAN_JUAL_ENGINE", "Beban penjualan khusus engine", "Engine-specific selling expenses", "Rp", "SUBTOTAL", "-")]
def ekspor_if(T, E, peta):
    for k, n, e, sat, ars, dim in IFK:
        R(T, f"{E}.IF_{k}", 0, "Ekspor: " + n.lower(), "Export: " + e.lower(), sat, "RUMUS", ars, peta[k], dim=dim, fsli=("Antarmuka" if sat == "Rp" else ""))

# ======================= ENGINE E8 (jam orang) =======================
T = "L2-E8"; E = "L2.E8"
ekspor_if(T, E, {
  "PDPT_NETO": f"JUMLAH_p({E}.PDPT_NETO[p,c])",
  "DASAR_PIUTANG": f"{E}.TAGIHAN[c]",
  "PDPT_SAMPINGAN": f"JUMLAH_p({E}.PDPT_TAGIH_DINAS[p])",
  "VOL_JUAL": f"JUMLAH_p({E}.VOL_JUAL_BP[p,c])",
  "HPP": f"JUMLAH_p({E}.HPP[p]) + {E}.IDLE + {E}.BENCH + {E}.VARIANS",
  "HPP_VAR": f"JUMLAH_p({E}.HPP_VAR[p])",
  "BELI": f"JUMLAH_m({E}.BELI_RP[m])",
  "SALDO_PERSEDIAAN": f"JUMLAH_m({E}.SALDO_BAHAN[m])",
  "ASET_OPS_LAIN": f"JUMLAH_c({E}.ASET_BELUM_TAGIH[c]) + {E}.UM_DINAS",
  "LIAB_OPS_LAIN": f"JUMLAH_c({E}.PDPT_MUKA[c]) + {E}.UTANG_GAJI",
  "PL_LAIN": "L1.0.NOL",
  "UPAH_VARIABEL": f"{E}.UPAH_VARIABEL",
  "HC_BUTUH": f"JUMLAH_r({E}.HC_BUTUH_R[r])",
  "HC_HARIAN": f"JUMLAH_r({E}.HC_HARIAN_R[r])",
  "OVH_TUNAI": f"{E}.POOL_TUNAI + JUMLAH_p({E}.BIAYA_DINAS[p]) + JUMLAH_p({E}.BIAYA_SUBKON[p]) + JUMLAH_p({E}.BIAYA_LAIN[p])",
  "BEBAN_JUAL_ENGINE": f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c])"})

# ---- dimensi ----
R(T, f"{E}.PERAN", 2, "Peran tenaga billable", "Billable workforce role", "daftar", "DIMENSI", "TEKS", dim="r", langkah="PAY P-A", cat="Anggota diisi lapis khusus; tiap peran punya kelompok jam sendiri")
R(T, f"{E}.JASA", 3, "Lini jasa", "Service line", "daftar", "DIMENSI", "TEKS", dim="p", langkah="R2C R-B", cat="Anggota diisi lapis khusus; tiap lini punya satuan layanan sendiri")
R(T, f"{E}.KANAL", 3, "Pelanggan, kontrak, atau lokasi", "Customer, contract, or site", "daftar", "DIMENSI", "TEKS", dim="c", langkah="R2C R-A", cat="Anggota diisi lapis khusus")
R(T, f"{E}.BAHAN", 5, "Bahan habis pakai dan perlengkapan", "Consumables and supplies", "daftar", "DIMENSI", "TEKS", dim="m", langkah="INV I-B", cat="Anggota diisi lapis khusus")
R(T, f"{E}.SUMBER_DAYA", 2, "Peralatan dan instrumen berkapasitas", "Capacity equipment and instruments", "daftar", "DIMENSI", "TEKS", dim="s", langkah="FA FA-B", cat="Anggota diisi lapis khusus; kosong bila layanan tidak memakai peralatan berkapasitas")
R(T, f"{E}.POOL", 4, "Pool biaya layanan", "Service cost pool", "daftar", "DIMENSI", "TEKS", dim="g", langkah="EXP E-A",
  cat="upah tidak langsung; gaji staf penyelia; penyusutan peralatan layanan; pemeliharaan dan kalibrasi peralatan; kendaraan operasional; akreditasi dan lisensi layanan; utilitas operasi; asuransi operasi dan tanggung gugat; pelatihan dan sertifikasi personel; pemeliharaan fasilitas operasi")

# ---- bagian 2: kapasitas orang dan alat ----
R(T, f"{E}.PORSI_PERAN", 2, "Porsi headcount langsung per peran", "Direct headcount share by role", "%", "ASUMSI", "TARIF", dim="r", langkah="PAY P-A", src="Data induk karyawan", cat="Jumlah porsi seluruh peran sama dengan seluruh headcount langsung")
R(T, f"{E}.HC_PERAN", 2, "Headcount bulanan per peran", "Monthly headcount by role", "orang", "RUMUS", "KUANTITAS", "L1.9.HC[k=LANGSUNG] * L2.E8.PORSI_PERAN[r]", dim="r")
R(T, f"{E}.HC_HARIAN_R", 2, "Pekerja harian dan pengganti per peran", "Daily and replacement workers by role", "orang", "ASUMSI", "KUANTITAS", dim="r", langkah="PAY P-C")
R(T, f"{E}.JAM_SHIFT", 2, "Jam kerja per orang per hari", "Working hours per person per day", "jam/hari", "ASUMSI", "TARIF", dim="r", langkah="PAY P-B")
R(T, f"{E}.HARI_ABSEN", 2, "Hari tidak hadir per orang (cuti, sakit, pelatihan)", "Absence days per person", "hari", "ASUMSI", "KUANTITAS", dim="r", langkah="PAY P-B")
R(T, f"{E}.JAM_TERSEDIA", 2, "Jam tersedia reguler", "Regular available hours", "jam", "RUMUS", "KUANTITAS", "(L2.E8.HC_PERAN[r] + L2.E8.HC_HARIAN_R[r]) * L2.E8.JAM_SHIFT[r] * (L1.1.HARI_KERJA - L2.E8.HARI_ABSEN[r])", dim="r")
R(T, f"{E}.JAM_LEMBUR", 2, "Jam lembur terencana", "Planned overtime hours", "jam", "ASUMSI", "KUANTITAS", dim="r", langkah="PAY P-B", cat="Biaya lembur dibayar lewat persentase lembur di lapis umum; di sini hanya menambah kapasitas")
R(T, f"{E}.JAM_KAPASITAS", 2, "Jam kapasitas termasuk lembur", "Capacity hours incl. overtime", "jam", "RUMUS", "KUANTITAS", "L2.E8.JAM_TERSEDIA[r] + L2.E8.JAM_LEMBUR[r]", dim="r")
R(T, f"{E}.JAM_HARIAN", 2, "Jam pekerja harian dan pengganti", "Daily and replacement worker hours", "jam", "RUMUS", "KUANTITAS", "L2.E8.HC_HARIAN_R[r] * L2.E8.JAM_SHIFT[r] * (L1.1.HARI_KERJA - L2.E8.HARI_ABSEN[r])", dim="r")
R(T, f"{E}.CEK_HC_PERAN", 2, "Cek headcount per peran habis terbagi", "Role headcount check", "orang", "CEK", "MEMO", "JUMLAH_r(L2.E8.HC_PERAN[r]) - L1.9.HC[k=LANGSUNG]", cat="Selisih berarti porsi peran tidak menutup headcount langsung")
R(T, f"{E}.UNIT_ALAT", 2, "Jumlah unit peralatan", "Equipment units", "unit", "ASUMSI", "KUANTITAS", dim="s", langkah="FA FA-B", src="Register aset")
R(T, f"{E}.JAM_OPERASI_ALAT", 2, "Jam operasi per unit per hari", "Operating hours per unit per day", "jam/hari", "ASUMSI", "TARIF", dim="s", langkah="FA FA-D")
R(T, f"{E}.HENTI_ALAT_PCT", 2, "Waktu henti, kalibrasi, dan perawatan alat", "Equipment downtime and calibration", "%", "ASUMSI", "TARIF", dim="s", langkah="FA FA-E", src="Log waktu henti")
R(T, f"{E}.JAM_ALAT_TERSEDIA", 2, "Jam alat tersedia", "Available equipment hours", "jam", "RUMUS", "KUANTITAS", "L2.E8.UNIT_ALAT[s] * L2.E8.JAM_OPERASI_ALAT[s] * L1.1.HARI_KERJA * (L1.0.SATU - L2.E8.HENTI_ALAT_PCT[s])", dim="s")
R(T, f"{E}.JAM_ALAT_UNIT", 2, "Jam alat per unit layanan", "Equipment hours per service unit", "jam/unit", "ASUMSI", "TARIF", dim="p,s", langkah="FA FA-D")
R(T, f"{E}.JAM_ALAT", 2, "Jam alat dibutuhkan", "Equipment hours required", "jam", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.VOL_KERJA_P[p] * L2.E8.JAM_ALAT_UNIT[p,s] * (L1.0.SATU + L2.E8.ULANG_PCT[p]))", dim="s")
R(T, f"{E}.JAM_ALAT_P", 2, "Jam alat per lini jasa", "Equipment hours by service line", "jam", "RUMUS", "KUANTITAS", "JUMLAH_s(L2.E8.VOL_KERJA_P[p] * L2.E8.JAM_ALAT_UNIT[p,s] * (L1.0.SATU + L2.E8.ULANG_PCT[p]))", dim="p")
R(T, f"{E}.UTIL_ALAT", 2, "Utilisasi alat", "Equipment utilisation", "%", "RUMUS", "TARIF", "L2.E8.JAM_ALAT[s] / L2.E8.JAM_ALAT_TERSEDIA[s]", dim="s")
R(T, f"{E}.CEK_KAP_ALAT", 2, "Cek kapasitas alat", "Equipment capacity check", "jam", "CEK", "MEMO", "MIN(L1.0.NOL, L2.E8.JAM_ALAT_TERSEDIA[s] - L2.E8.JAM_ALAT[s])", dim="s", cat="Negatif berarti beban kerja melebihi jam alat tersedia")

# ---- bagian 2: beban kerja jam orang ----
R(T, f"{E}.JAM_UNIT", 2, "Jam tertagih per unit layanan", "Billable hours per service unit", "jam/unit", "ASUMSI", "TARIF", dim="p,r", langkah="PAY P-G", src="Lembar waktu")
R(T, f"{E}.ULANG_PCT", 2, "Porsi pekerjaan ulang atau revisi", "Rework share", "%", "ASUMSI", "TARIF", dim="p", langkah="R2C R-H", src="Catatan pekerjaan ulang", cat="Menambah jam dan pemakaian bahan tanpa tambahan tagihan")
R(T, f"{E}.QC_PCT", 2, "Porsi jam mutu dan penyeliaan tidak tertagih", "Quality and supervision share", "%", "ASUMSI", "TARIF", dim="p", langkah="PAY P-G")
R(T, f"{E}.TUNGGU_PCT", 2, "Porsi jam tunggu dan perjalanan tidak tertagih", "Idle and travel time share", "%", "ASUMSI", "TARIF", dim="p", langkah="PAY P-B")
R(T, f"{E}.JAM_TERTAGIH", 2, "Jam tertagih", "Billable hours", "jam", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.VOL_JUAL_P[p] * L2.E8.JAM_UNIT[p,r])", dim="r")
R(T, f"{E}.JAM_BOCOR", 2, "Jam pekerjaan tanpa tagihan", "Hours on unbilled work", "jam", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.VOL_BOCOR_P[p] * L2.E8.JAM_UNIT[p,r])", dim="r")
R(T, f"{E}.JAM_ULANG", 2, "Jam pekerjaan ulang", "Rework hours", "jam", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.VOL_KERJA_P[p] * L2.E8.JAM_UNIT[p,r] * L2.E8.ULANG_PCT[p])", dim="r")
R(T, f"{E}.JAM_QC", 2, "Jam mutu dan penyeliaan", "Quality and supervision hours", "jam", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.VOL_KERJA_P[p] * L2.E8.JAM_UNIT[p,r] * L2.E8.QC_PCT[p])", dim="r")
R(T, f"{E}.JAM_TUNGGU", 2, "Jam tunggu dan perjalanan", "Idle and travel hours", "jam", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.VOL_KERJA_P[p] * L2.E8.JAM_UNIT[p,r] * L2.E8.TUNGGU_PCT[p])", dim="r")
R(T, f"{E}.JAM_NONTAGIH", 2, "Jam tidak tertagih", "Non-billable hours", "jam", "RUMUS", "KUANTITAS", "L2.E8.JAM_BOCOR[r] + L2.E8.JAM_ULANG[r] + L2.E8.JAM_QC[r] + L2.E8.JAM_TUNGGU[r]", dim="r")
R(T, f"{E}.JAM_DIBUTUHKAN", 2, "Jam dibutuhkan", "Hours required", "jam", "RUMUS", "KUANTITAS", "L2.E8.JAM_TERTAGIH[r] + L2.E8.JAM_NONTAGIH[r]", dim="r")
R(T, f"{E}.JAM_BENCH", 2, "Jam menganggur (bench)", "Bench hours", "jam", "RUMUS", "KUANTITAS", "MAKS(L1.0.NOL, L2.E8.JAM_KAPASITAS[r] - L2.E8.JAM_DIBUTUHKAN[r])", dim="r")
R(T, f"{E}.UTIL_TAGIH", 2, "Utilisasi tertagih", "Billable utilisation", "%", "RUMUS", "TARIF", "L2.E8.JAM_TERTAGIH[r] / L2.E8.JAM_TERSEDIA[r]", dim="r")
R(T, f"{E}.UTIL_TOTAL", 2, "Utilisasi total", "Total utilisation", "%", "RUMUS", "TARIF", "L2.E8.JAM_DIBUTUHKAN[r] / L2.E8.JAM_TERSEDIA[r]", dim="r")
R(T, f"{E}.UTIL_PENENTU", 2, "Utilisasi peran penentu", "Bottleneck role utilisation", "%", "RUMUS", "TARIF", "MAKS_r(L2.E8.UTIL_TOTAL[r])")
R(T, f"{E}.PENENTU", 2, "Peran penentu", "Bottleneck role", "teks", "RUMUS", "TEKS", "ARGMAKS_r(L2.E8.UTIL_TOTAL[r])")
R(T, f"{E}.CEK_JAM", 2, "Cek kapasitas jam orang", "Labour hour capacity check", "jam", "CEK", "MEMO", "MIN(L1.0.NOL, L2.E8.JAM_KAPASITAS[r] - L2.E8.JAM_DIBUTUHKAN[r])", dim="r", cat="Negatif berarti jam dibutuhkan melebihi kapasitas")
R(T, f"{E}.HC_BUTUH_R", 2, "Kebutuhan headcount per peran", "Headcount requirement by role", "orang", "RUMUS", "KUANTITAS", "L2.E8.JAM_DIBUTUHKAN[r] / (L2.E8.JAM_SHIFT[r] * (L1.1.HARI_KERJA - L2.E8.HARI_ABSEN[r]))", dim="r")
R(T, f"{E}.JAM_ORANG_P", 2, "Jam orang per lini jasa", "Labour hours by service line", "jam", "RUMUS", "KUANTITAS", "L2.E8.VOL_KERJA_P[p] * JUMLAH_r(L2.E8.JAM_UNIT[p,r]) * (L1.0.SATU + L2.E8.ULANG_PCT[p] + L2.E8.QC_PCT[p] + L2.E8.TUNGGU_PCT[p])", dim="p")
R(T, f"{E}.TERSERAP_PCT", 2, "Porsi kapasitas orang terserap", "Share of labour capacity absorbed", "%", "RUMUS", "TARIF", "MIN(L1.0.SATU, JUMLAH_r(L2.E8.JAM_DIBUTUHKAN[r]) / JUMLAH_r(L2.E8.JAM_KAPASITAS[r]))")
R(T, f"{E}.JAM_TERTAGIH_AKTUAL", 2, "Jam tertagih menurut rekap tagihan", "Billed hours per billing recap", "jam", "AKTUAL", "KUANTITAS", dim="r", src="Rekap tagihan dan lembar waktu")
R(T, f"{E}.JAM_DIBAYAR_AKTUAL", 2, "Jam dibayar menurut absensi dan penggajian", "Paid hours per attendance and payroll", "jam", "AKTUAL", "KUANTITAS", dim="r", src="Absensi dan payroll")
R(T, f"{E}.CEK_JAM_TAGIH", 2, "Cek jam tertagih model vs rekap tagihan", "Billed hours check", "jam", "CEK", "MEMO", "L2.E8.JAM_TERTAGIH[r] - L2.E8.JAM_TERTAGIH_AKTUAL[r]", dim="r", cat="Hanya bulan AKTUAL; selisih dijelaskan per kontrak")
R(T, f"{E}.CEK_JAM_BAYAR", 2, "Cek jam kapasitas vs jam dibayar", "Paid hours check", "jam", "CEK", "MEMO", "L2.E8.JAM_KAPASITAS[r] - L2.E8.JAM_DIBAYAR_AKTUAL[r]", dim="r", cat="Hanya bulan AKTUAL; selisih berarti jam dibayar tidak tercatat di model")

# ---- bagian 3: volume, harga, pendapatan ----
R(T, f"{E}.PERMINTAAN", 3, "Permintaan layanan", "Service demand", "unit", "ASUMSI", "KUANTITAS", dim="p,c", langkah="R2C R-C", src="Pesanan dan kontrak")
R(T, f"{E}.TOLAK_UNIT", 3, "Permintaan ditolak karena kapasitas", "Demand turned away", "unit", "ASUMSI", "KUANTITAS", dim="p,c", langkah="R2C R-C", cat="Pendapatan yang hilang karena antrean atau kapasitas")
R(T, f"{E}.VOL_JUAL", 3, "Volume dilayani dan ditagih", "Volume served and billed", "unit", "RUMUS", "KUANTITAS", "L2.E8.PERMINTAAN[p,c] - L2.E8.TOLAK_UNIT[p,c]", dim="p,c")
R(T, f"{E}.VOL_TAK_TAGIH", 3, "Volume dikerjakan tanpa tagihan", "Volume worked but not billed", "unit", "ASUMSI", "KUANTITAS", dim="p,c", langkah="R2C R-F", cat="Kebocoran tagihan: memakai jam dan bahan tetapi tidak menghasilkan pendapatan")
R(T, f"{E}.VOL_JUAL_BP", 3, "Volume setelah skenario", "Volume after scenario", "unit", "RUMUS", "KUANTITAS", "L2.E8.VOL_JUAL[p,c] * (L1.0.SATU + L1.17.SKEN_VOL)", dim="p,c")
R(T, f"{E}.VOL_JUAL_P", 3, "Unit ditagih per lini jasa", "Billed units by service line", "unit", "RUMUS", "KUANTITAS", "JUMLAH_c(L2.E8.VOL_JUAL_BP[p,c])", dim="p")
R(T, f"{E}.VOL_BOCOR_P", 3, "Unit tanpa tagihan per lini jasa", "Unbilled units by service line", "unit", "RUMUS", "KUANTITAS", "JUMLAH_c(L2.E8.VOL_TAK_TAGIH[p,c])", dim="p")
R(T, f"{E}.VOL_KERJA_P", 3, "Unit dikerjakan per lini jasa", "Units worked by service line", "unit", "RUMUS", "KUANTITAS", "L2.E8.VOL_JUAL_P[p] + L2.E8.VOL_BOCOR_P[p]", dim="p")
R(T, f"{E}.HARGA", 3, "Tarif per unit layanan", "Rate per service unit", "Rp/unit", "ASUMSI", "TARIF", dim="p,c", langkah="R2C R-B", src="Daftar harga dan kontrak")
R(T, f"{E}.HARGA_BP", 3, "Tarif setelah skenario", "Rate after scenario", "Rp/unit", "RUMUS", "TARIF", "L2.E8.HARGA[p,c] * (L1.0.SATU + L1.17.SKEN_HARGA)", dim="p,c")
R(T, f"{E}.PDPT_KOTOR", 3, "Pendapatan kotor jasa", "Gross service revenue", "Rp", "RUMUS", "ARUS", "L2.E8.VOL_JUAL_BP[p,c] * L2.E8.HARGA_BP[p,c]", dim="p,c", fsli="Pendapatan – kotor jasa", akun="K8_PDPT_JASA")
R(T, f"{E}.DISKON_PCT", 3, "Diskon kontrak", "Contract discount", "%", "ASUMSI", "TARIF", dim="p,c", langkah="R2C R-B")
R(T, f"{E}.DISKON", 3, "Potongan harga kontrak", "Contract discounts", "Rp", "RUMUS", "ARUS", "L2.E8.PDPT_KOTOR[p,c] * L2.E8.DISKON_PCT[p,c]", dim="p,c", fsli="Pendapatan – potongan", akun="POTONGAN")
R(T, f"{E}.POTONGAN_SLA_PCT", 3, "Potongan SLA dan KPI", "SLA and KPI deduction rate", "%", "ASUMSI", "TARIF", dim="p,c", langkah="R2C R-H", src="Penilaian kinerja bulanan")
R(T, f"{E}.POTONGAN_SLA", 3, "Potongan SLA dan KPI", "SLA and KPI deductions", "Rp", "RUMUS", "ARUS", "(L2.E8.PDPT_KOTOR[p,c] - L2.E8.DISKON[p,c]) * L2.E8.POTONGAN_SLA_PCT[p,c]", dim="p,c", fsli="Pendapatan – potongan SLA dan KPI", akun="K8_POT_SLA")
R(T, f"{E}.PDPT_NETO", 3, "Pendapatan bersih jasa", "Net service revenue", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.PDPT_KOTOR[p,c] - L2.E8.DISKON[p,c] - L2.E8.POTONGAN_SLA[p,c]", dim="p,c", fsli="Pendapatan")
R(T, f"{E}.HARGA_NETO", 3, "Tarif bersih per unit", "Net rate per unit", "Rp/unit", "RUMUS", "TARIF", "JUMLAH_c(L2.E8.PDPT_NETO[p,c]) / L2.E8.VOL_JUAL_P[p]", dim="p")
R(T, f"{E}.TAGIH_DINAS_PCT", 3, "Porsi biaya perjalanan ditagih ulang", "Share of travel cost re-billed", "%", "ASUMSI", "TARIF", dim="p", langkah="R2C R-F")
R(T, f"{E}.PDPT_TAGIH_DINAS", 3, "Pendapatan penagihan ulang biaya perjalanan", "Re-billed travel revenue", "Rp", "RUMUS", "ARUS", "L2.E8.BIAYA_DINAS[p] * L2.E8.TAGIH_DINAS_PCT[p]", dim="p", fsli="Pendapatan – penagihan ulang biaya", akun="K8_PDPT_ULANG", cat="Dianggap ditagih dan diakui di bulan yang sama")
R(T, f"{E}.HARI_BELUM_TAGIH", 3, "Hari pekerjaan selesai belum ditagih", "Days of unbilled completed work", "hari", "ASUMSI", "KUANTITAS", dim="c", langkah="R2C R-F")
R(T, f"{E}.ASET_BELUM_TAGIH", 3, "Aset kontrak – pekerjaan belum ditagih", "Contract asset – unbilled work", "Rp", "RUMUS", "SALDO", "JUMLAH_p(L2.E8.PDPT_NETO[p,c]) * L2.E8.HARI_BELUM_TAGIH[c] / L1.1.HARI_KAL", dim="c", fsli="Aset kontrak – pekerjaan belum ditagih", akun="K8_ASET_KONTRAK")
R(T, f"{E}.UM_KONTRAK_TERIMA", 3, "Uang muka kontrak diterima", "Contract advances received", "Rp", "ASUMSI", "ARUS", dim="c", langkah="R2C R-D", akun="K8_LIAB_MUKA")
R(T, f"{E}.DIAKUI_DARI_MUKA", 3, "Pendapatan diakui dari uang muka", "Revenue recognised from advances", "Rp", "RUMUS", "SUBTOTAL", "MIN(AWAL(L2.E8.PDPT_MUKA[c]) + L2.E8.UM_KONTRAK_TERIMA[c], JUMLAH_p(L2.E8.PDPT_NETO[p,c]))", dim="c", fsli="Liabilitas kontrak – pengakuan pendapatan")
R(T, f"{E}.PDPT_MUKA", 3, "Liabilitas kontrak – pendapatan diterima di muka", "Contract liability – deferred revenue", "Rp", "RUMUS", "SALDO", "AWAL(L2.E8.PDPT_MUKA[c]) + L2.E8.UM_KONTRAK_TERIMA[c] - L2.E8.DIAKUI_DARI_MUKA[c]", dim="c", fsli="Liabilitas kontrak – pendapatan diterima di muka", akun="K8_LIAB_MUKA")
R(T, f"{E}.TAGIHAN", 3, "Dasar tagihan ke pelanggan", "Billing base", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_p(L2.E8.PDPT_NETO[p,c]) - (L2.E8.ASET_BELUM_TAGIH[c] - AWAL(L2.E8.ASET_BELUM_TAGIH[c])) - L2.E8.DIAKUI_DARI_MUKA[c]", dim="c", fsli="Piutang usaha – dasar tagihan", cat="Pendapatan diakui dikurangi kenaikan pekerjaan belum ditagih dan bagian yang sudah dibayar di muka")
R(T, f"{E}.BEBAN_JUAL_LAIN", 3, "Beban penjualan khusus", "Engine-specific selling expense", "Rp", "ASUMSI", "ARUS", dim="c", langkah="R2C R-E", fsli="Beban penjualan", akun="JUAL_KHUSUS", cat="Diisi lapis khusus bila ada; selain itu kosong")
R(T, f"{E}.PDPT_GL", 3, "Pendapatan menurut buku besar", "Revenue per general ledger", "Rp", "AKTUAL", "ARUS", fsli="Pendapatan", akun="K8_PDPT_JASA", src="Neraca saldo")
R(T, f"{E}.CEK_PDPT_GL", 3, "Cek pendapatan model vs buku besar", "Revenue vs ledger check", "Rp", "CEK", "MEMO", "JUMLAH_p(JUMLAH_c(L2.E8.PDPT_NETO[p,c])) - L2.E8.PDPT_GL", cat="Hanya bulan AKTUAL")

# ---- bagian 5: bahan dan pemakaian ----
R(T, f"{E}.RESEP", 5, "Pemakaian standar per unit layanan", "Standard usage per service unit", "satuan/unit", "ASUMSI", "TARIF", dim="p,m", langkah="INV I-B", src="Standar pemakaian")
R(T, f"{E}.SELISIH_PAKAI", 5, "Selisih pemakaian dan kedaluwarsa", "Usage variance and expiry", "%", "ASUMSI", "TARIF", dim="m", langkah="INV I-H", src="Kartu stok")
R(T, f"{E}.PAKAI", 5, "Pemakaian rencana", "Planned usage", "satuan", "RUMUS", "KUANTITAS", "L2.E8.VOL_KERJA_P[p] * L2.E8.RESEP[p,m] * (L1.0.SATU + L2.E8.ULANG_PCT[p]) * (L1.0.SATU + L2.E8.SELISIH_PAKAI[m])", dim="p,m")
R(T, f"{E}.PAKAI_M", 5, "Pemakaian per bahan", "Usage by material", "satuan", "RUMUS", "KUANTITAS", "JUMLAH_p(L2.E8.PAKAI[p,m])", dim="m")
R(T, f"{E}.HARGA_LOKAL", 5, "Harga beli rupiah", "Rupiah purchase price", "Rp/satuan", "ASUMSI", "TARIF", dim="m", langkah="P2P C", src="Faktur pemasok", cat="Isi harga rupiah atau harga USD, bukan keduanya")
R(T, f"{E}.HARGA_USD", 5, "Harga beli USD", "USD purchase price", "USD/satuan", "ASUMSI", "TARIF", dim="m", langkah="P2P G")
R(T, f"{E}.HARGA_BAHAN", 5, "Harga bahan setelah kurs dan skenario", "Material price", "Rp/satuan", "RUMUS", "TARIF", "(L2.E8.HARGA_LOKAL[m] + L2.E8.HARGA_USD[m] * L1.1.KURS) * (L1.0.SATU + L1.17.SKEN_BAHAN)", dim="m")
R(T, f"{E}.DIO_BAHAN", 5, "Hari stok bahan", "Material stock days", "hari", "ASUMSI", "KUANTITAS", dim="m", langkah="INV I-C")
R(T, f"{E}.STOK_TARGET", 5, "Stok bahan target akhir bulan", "Target closing stock", "satuan", "RUMUS", "KUANTITAS", "BERIKUT(L2.E8.PAKAI_M[m]) * L2.E8.DIO_BAHAN[m] / L1.1.HARI_KAL", dim="m")
R(T, f"{E}.BELI_UNIT", 5, "Pembelian bahan", "Material purchases", "satuan", "RUMUS", "KUANTITAS", "MAKS(L1.0.NOL, L2.E8.PAKAI_M[m] + L2.E8.STOK_TARGET[m] - AWAL(L2.E8.STOK_UNIT[m]))", dim="m")
R(T, f"{E}.STOK_UNIT", 5, "Stok bahan akhir", "Closing material stock", "satuan", "RUMUS", "KUANTITAS", "AWAL(L2.E8.STOK_UNIT[m]) + L2.E8.BELI_UNIT[m] - L2.E8.PAKAI_M[m]", dim="m")
R(T, f"{E}.BELI_RP", 5, "Nilai pembelian bahan", "Purchase value", "Rp", "RUMUS", "ARUS", "L2.E8.BELI_UNIT[m] * L2.E8.HARGA_BAHAN[m]", dim="m", langkah="P2P D", fsli="Persediaan bahan habis pakai", akun="K8_PERS_HABIS")
R(T, f"{E}.HARGA_RATA", 5, "Harga rata-rata tertimbang", "Weighted average cost", "Rp/satuan", "RUMUS", "TARIF", "(AWAL(L2.E8.SALDO_BAHAN[m]) + L2.E8.BELI_RP[m]) / (AWAL(L2.E8.STOK_UNIT[m]) + L2.E8.BELI_UNIT[m])", dim="m")
R(T, f"{E}.PAKAI_RP", 5, "Nilai bahan dipakai", "Material consumed", "Rp", "RUMUS", "ARUS", "L2.E8.PAKAI_M[m] * L2.E8.HARGA_RATA[m]", dim="m", fsli="Persediaan bahan habis pakai ke beban pokok", akun="K8_PERS_HABIS")
R(T, f"{E}.SALDO_BAHAN", 5, "Saldo persediaan bahan habis pakai", "Consumables inventory", "Rp", "RUMUS", "SALDO", "AWAL(L2.E8.SALDO_BAHAN[m]) + L2.E8.BELI_RP[m] - L2.E8.PAKAI_RP[m]", dim="m", fsli="Persediaan bahan habis pakai", akun="K8_PERS_HABIS")
R(T, f"{E}.CEK_MUTASI_BAHAN", 5, "Cek saldo bahan = unit × harga rata-rata", "Material roll-forward check", "Rp", "CEK", "MEMO", "L2.E8.SALDO_BAHAN[m] - L2.E8.STOK_UNIT[m] * L2.E8.HARGA_RATA[m]", dim="m")
R(T, f"{E}.PAKAI_GL", 5, "Pemakaian bahan menurut buku besar", "Material usage per ledger", "Rp", "AKTUAL", "ARUS", dim="m", fsli="Persediaan bahan habis pakai", akun="K8_PERS_HABIS", src="Kartu stok dan buku besar")
R(T, f"{E}.CEK_PAKAI_GL", 5, "Cek pemakaian kartu vs buku besar per bahan", "Usage card vs ledger check", "Rp", "CEK", "MEMO", "L2.E8.PAKAI_RP[m] - L2.E8.PAKAI_GL[m]", dim="m", cat="Hanya bulan AKTUAL")
R(T, f"{E}.BIAYA_BAHAN", 5, "Biaya bahan per lini jasa", "Material cost by service line", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.PAKAI[p,m] * L2.E8.HARGA_RATA[m]", dim="p,m", sifat="VAR", fsli="Beban pokok jasa – bahan habis pakai")

# ---- bagian 6: biaya langsung lain ----
R(T, f"{E}.DINAS_UNIT", 6, "Satuan perjalanan per unit layanan", "Travel quantity per service unit", "satuan/unit", "ASUMSI", "TARIF", dim="p", langkah="EXP E-F")
R(T, f"{E}.TARIF_DINAS", 6, "Biaya perjalanan per satuan", "Travel cost per quantity", "Rp/satuan", "ASUMSI", "TARIF", dim="p", langkah="EXP E-F", src="Bukti perjalanan dinas")
R(T, f"{E}.BIAYA_DINAS", 6, "Biaya perjalanan dinas", "Business travel cost", "Rp", "RUMUS", "ARUS", "L2.E8.VOL_KERJA_P[p] * L2.E8.DINAS_UNIT[p] * L2.E8.TARIF_DINAS[p] * L1.1.IDX_INFL", dim="p", sifat="VAR", fsli="Beban pokok jasa – perjalanan dinas", akun="K8_DINAS")
R(T, f"{E}.HARI_UM_DINAS", 6, "Hari uang muka dinas belum dipertanggungjawabkan", "Days travel advances outstanding", "hari", "ASUMSI", "KUANTITAS", langkah="EXP E-D")
R(T, f"{E}.UM_DINAS", 6, "Uang muka dinas", "Travel advances", "Rp", "RUMUS", "SALDO", "JUMLAH_p(L2.E8.BIAYA_DINAS[p]) * L2.E8.HARI_UM_DINAS / L1.1.HARI_KAL", fsli="Uang muka dinas", akun="K8_UM_DINAS")
R(T, f"{E}.SUBKON_UNIT", 6, "Biaya subkontraktor per unit layanan", "Subcontractor cost per service unit", "Rp/unit", "ASUMSI", "TARIF", dim="p", langkah="P2P F", src="Tagihan subkontraktor")
R(T, f"{E}.BIAYA_SUBKON", 6, "Biaya subkontraktor", "Subcontractor cost", "Rp", "RUMUS", "ARUS", "L2.E8.VOL_KERJA_P[p] * L2.E8.SUBKON_UNIT[p] * L1.1.IDX_INFL", dim="p", sifat="VAR", fsli="Beban pokok jasa – subkontraktor", akun="K8_SUBKON")
R(T, f"{E}.BIAYA_LAIN", 6, "Biaya langsung lain", "Other direct cost", "Rp", "ASUMSI", "ARUS", dim="p", sifat="VAR", langkah="EXP E-E", akun="K8_LAIN", cat="Diisi lapis khusus, misalnya rekrutmen; selain itu kosong")

# ---- bagian 4: pool overhead ----
R(T, f"{E}.POOL_SDM_TL", 4, "Upah tidak langsung", "Indirect labour", "Rp", "RUMUS", "SUBTOTAL", "L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]", sifat="SEMI", basis="JAM_ORANG", langkah="PAY P-D", fsli="Overhead layanan")
R(T, f"{E}.POOL_STAF", 4, "Gaji staf penyelia", "Supervisory staff", "Rp", "RUMUS", "SUBTOTAL", "L1.9.BIAYA_SDM[k=STAF_PABRIK]", sifat="TETAP", basis="JAM_ORANG", langkah="PAY P-D", fsli="Overhead layanan")
R(T, f"{E}.POOL_PENY", 4, "Penyusutan peralatan layanan", "Service equipment depreciation", "Rp", "RUMUS", "SUBTOTAL", "L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]", sifat="TETAP", basis="JAM_MESIN", langkah="FA FA-D", fsli="Overhead layanan")
for k, n, en, sf, bs, lk in POOLS8:
    R(T, f"{E}.POOL_{k}_DASAR", 4, f"{n}, dasar harga awal", f"{en} base", "Rp", "ASUMSI", "MEMO", sifat=sf, basis=bs, langkah=lk, src="Buku besar", cat="Rata-rata aktual bulanan")
    R(T, f"{E}.POOL_{k}", 4, n, en, "Rp", "RUMUS", "ARUS", f"L2.E8.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k == "UTIL_OPS" else ""), sifat=sf, basis=bs, langkah=lk, fsli="Overhead layanan", akun="K8_OVH_" + k)
pool_ids = ["SDM_TL", "STAF", "PENY"] + [k for k, *_ in POOLS8]
R(T, f"{E}.POOL_NILAI", 4, "Nilai pool", "Pool value", "Rp", "RUMUS", "SUBTOTAL", "SUSUN_g(" + ", ".join(f"L2.E8.POOL_{k}" for k in pool_ids) + ")", dim="g", fsli="Overhead layanan", cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
R(T, f"{E}.POOL_TUNAI", 4, "Pool tunai", "Cash pools", "Rp", "RUMUS", "SUBTOTAL", " + ".join(f"L2.E8.POOL_{k}" for k, *_ in POOLS8), fsli="Overhead layanan")
R(T, f"{E}.POOL_VAR_PCT", 4, "Porsi variabel pool", "Variable share of pool", "%", "ASUMSI", "TARIF", dim="g", langkah="EXP E-A", cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap jam untuk SEMI")
R(T, f"{E}.POOL_VAR", 4, "Bagian variabel pool", "Variable pool", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.POOL_NILAI[g] * L2.E8.POOL_VAR_PCT[g]", dim="g", fsli="Overhead layanan")
R(T, f"{E}.POOL_TETAP", 4, "Bagian tetap pool", "Fixed pool", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.POOL_NILAI[g] - L2.E8.POOL_VAR[g]", dim="g", fsli="Overhead layanan")
R(T, f"{E}.KAP_NORMAL", 4, "Utilisasi kapasitas normal", "Normal capacity utilisation", "%", "ASUMSI", "TARIF", langkah="PAY P-G", cat="Dasar pembebanan overhead tetap ke layanan")
R(T, f"{E}.FAKTOR_SERAP", 4, "Faktor serap overhead tetap", "Fixed overhead absorption factor", "x", "RUMUS", "TARIF", "MIN(L1.0.SATU, L2.E8.UTIL_PENENTU / L2.E8.KAP_NORMAL)")
R(T, f"{E}.TETAP_DISERAP", 4, "Overhead tetap diserap layanan", "Fixed overhead absorbed", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.POOL_TETAP[g] * L2.E8.FAKTOR_SERAP", dim="g", fsli="Overhead layanan")
R(T, f"{E}.IDLE", 4, "Beban kapasitas menganggur", "Idle capacity cost", "Rp", "RUMUS", "ARUS", "JUMLAH_g(L2.E8.POOL_TETAP[g]) - JUMLAH_g(L2.E8.TETAP_DISERAP[g])", sifat="TETAP", fsli="Beban pokok – kapasitas menganggur", akun="IDLE", cat="Langsung ke beban pokok, tidak dibebankan ke lini jasa")
R(T, f"{E}.LUAS_JASA", 4, "Luas area per lini jasa", "Floor area by service line", "m²", "ASUMSI", "KUANTITAS", dim="p", langkah="FA FA-B")
R(T, f"{E}.DRIVER_PRODUK", 4, "Driver alokasi per lini jasa", "Allocation driver by service line", "sesuai basis", "RUMUS", "KUANTITAS", "PILIH_BASIS(L2.E8.POOL_NILAI[g], L2.E8.JAM_ORANG_P[p], L2.E8.JAM_ALAT_P[p], L2.E8.VOL_KERJA_P[p], L2.E8.LUAS_JASA[p])", dim="g,p", cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
R(T, f"{E}.ALOKASI", 4, "Alokasi pool ke lini jasa", "Pool allocated to service line", "Rp", "RUMUS", "SUBTOTAL", "(L2.E8.POOL_VAR[g] + L2.E8.TETAP_DISERAP[g]) * L2.E8.DRIVER_PRODUK[g,p] / JUMLAH_p(L2.E8.DRIVER_PRODUK[g,p])", dim="g,p", fsli="Overhead layanan")
R(T, f"{E}.OVH_PRODUK", 4, "Overhead per lini jasa", "Overhead by service line", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_g(L2.E8.ALOKASI[g,p])", dim="p", fsli="Overhead layanan")
R(T, f"{E}.OVH_VAR_PRODUK", 4, "Overhead variabel per lini jasa", "Variable overhead by service line", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_g(L2.E8.POOL_VAR[g] * L2.E8.DRIVER_PRODUK[g,p] / JUMLAH_p(L2.E8.DRIVER_PRODUK[g,p]))", dim="p", fsli="Overhead layanan")
R(T, f"{E}.CEK_ALOKASI", 4, "Cek alokasi habis", "Allocation check", "Rp", "CEK", "MEMO", "JUMLAH_g(L2.E8.POOL_NILAI[g]) - JUMLAH_p(L2.E8.OVH_PRODUK[p]) - L2.E8.IDLE")

# ---- bagian 9 dan 6: upah, biaya layanan, margin ----
R(T, f"{E}.UPAH_VARIABEL", 9, "Upah harian dan pengganti", "Daily and replacement wages", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_r(L2.E8.JAM_HARIAN[r]) * L1.9.TARIF_JAM_HARIAN * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)", sifat="VAR", fsli="Gaji dan upah – upah harian", cat="Tenaga bulanan dibayar lewat gaji bulanan di lapis umum, tidak dihitung di sini")
R(T, f"{E}.TERSERAP_UPAH", 9, "Upah langsung terserap", "Absorbed direct labour", "Rp", "RUMUS", "SUBTOTAL", "L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E8.TERSERAP_PCT", fsli="Beban pokok jasa – upah langsung")
R(T, f"{E}.BENCH", 9, "Beban tenaga menganggur", "Bench labour cost", "Rp", "RUMUS", "ARUS", "L1.9.BIAYA_SDM[k=LANGSUNG] * (L1.0.SATU - L2.E8.TERSERAP_PCT)", sifat="TETAP", fsli="Beban pokok jasa – tenaga menganggur", akun="K8_BENCH", cat="Biaya tenaga langsung yang tidak terserap jam kerja; langsung ke beban pokok")
R(T, f"{E}.UPAH_PRODUK", 9, "Upah langsung per lini jasa", "Direct labour by service line", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.TERSERAP_UPAH * L2.E8.JAM_ORANG_P[p] / JUMLAH_p(L2.E8.JAM_ORANG_P[p])", dim="p", fsli="Beban pokok jasa – upah langsung")
R(T, f"{E}.UPAH_VAR_PRODUK", 9, "Upah variabel per lini jasa", "Variable labour by service line", "Rp", "RUMUS", "SUBTOTAL", "L1.9.UPAH_HARIAN[k=LANGSUNG] * L2.E8.TERSERAP_PCT * L2.E8.JAM_ORANG_P[p] / JUMLAH_p(L2.E8.JAM_ORANG_P[p])", dim="p", fsli="Beban pokok jasa – upah langsung")
R(T, f"{E}.HARI_UTANG_GAJI", 9, "Hari gaji terutang akhir bulan", "Days of payroll outstanding", "hari", "ASUMSI", "KUANTITAS", langkah="PAY P-F")
R(T, f"{E}.UTANG_GAJI", 9, "Utang gaji dan upah harian", "Salary and daily wages payable", "Rp", "RUMUS", "SALDO", "(L1.9.GAJI_BULANAN[k=LANGSUNG] + L1.9.UPAH_HARIAN[k=LANGSUNG]) * L2.E8.HARI_UTANG_GAJI / L1.1.HARI_KAL", fsli="Utang gaji dan upah", akun="K8_UTANG_GAJI", cat="Hanya gaji bulanan dan upah harian langsung; utang BPJS belum dimodelkan (BELUM)")
R(T, f"{E}.BIAYA_LAYANAN", 6, "Biaya layanan per lini jasa", "Service cost by line", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_m(L2.E8.BIAYA_BAHAN[p,m]) + L2.E8.UPAH_PRODUK[p] + L2.E8.BIAYA_DINAS[p] + L2.E8.BIAYA_SUBKON[p] + L2.E8.BIAYA_LAIN[p] + L2.E8.OVH_PRODUK[p]", dim="p", fsli="Biaya layanan")
R(T, f"{E}.BIAYA_KARTU", 6, "Biaya layanan menurut kartu biaya", "Service cost per cost card", "Rp", "AKTUAL", "ARUS", dim="p", fsli="Beban pokok jasa", akun="K8_HPP", src="Kartu biaya layanan")
R(T, f"{E}.BIAYA_GL", 6, "Biaya layanan menurut buku besar", "Service cost per ledger", "Rp", "AKTUAL", "ARUS", fsli="Beban pokok jasa", akun="K8_HPP", src="Neraca saldo")
R(T, f"{E}.VARIANS", 6, "Varians biaya layanan", "Service cost variance", "Rp", "RUMUS", "ARUS", "JIKA(SAMA(L1.1.STATUS, AKTUAL), L2.E8.BIAYA_GL - JUMLAH_p(L2.E8.BIAYA_KARTU[p]), L1.0.NOL)", fsli="Beban pokok – varians", akun="VARIANS", cat="Masuk beban pokok lewat ekspor beban pokok; tidak ditiadakan oleh baris per lini")
R(T, f"{E}.HPP", 6, "Beban pokok jasa per lini jasa", "Cost of services by line", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.BIAYA_LAYANAN[p]", dim="p", fsli="Beban pokok jasa", cat="Jasa tidak bersediaan: biaya langsung menjadi beban pada bulan terjadi; varians kartu terhadap buku besar ditambahkan sekali saja di ekspor beban pokok, tidak dibagi ke lini")
R(T, f"{E}.HPP_VAR", 6, "Bagian variabel beban pokok jasa", "Variable cost of services", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_m(L2.E8.BIAYA_BAHAN[p,m]) + L2.E8.UPAH_VAR_PRODUK[p] + L2.E8.BIAYA_DINAS[p] + L2.E8.BIAYA_SUBKON[p] + L2.E8.OVH_VAR_PRODUK[p]", dim="p", fsli="Analisis")
R(T, f"{E}.BIAYA_UNIT", 6, "Biaya per unit ditagih", "Cost per billed unit", "Rp/unit", "RUMUS", "TARIF", "L2.E8.BIAYA_LAYANAN[p] / L2.E8.VOL_JUAL_P[p]", dim="p")
R(T, f"{E}.UPAH_UNIT", 6, "Upah langsung per unit ditagih", "Direct labour per billed unit", "Rp/unit", "RUMUS", "TARIF", "L2.E8.UPAH_PRODUK[p] / L2.E8.VOL_JUAL_P[p]", dim="p")
R(T, f"{E}.MARGIN_UNIT", 6, "Margin per unit", "Unit margin", "Rp/unit", "RUMUS", "TARIF", "L2.E8.HARGA_NETO[p] - L2.E8.BIAYA_UNIT[p]", dim="p")
R(T, f"{E}.MARGIN_PCT", 6, "Margin kotor", "Gross margin", "%", "RUMUS", "TARIF", "L2.E8.MARGIN_UNIT[p] / L2.E8.HARGA_NETO[p]", dim="p")
R(T, f"{E}.MARKUP_TENAGA", 6, "Markup atas biaya tenaga", "Markup over labour cost", "%", "RUMUS", "TARIF", "(L2.E8.HARGA_NETO[p] - L2.E8.UPAH_UNIT[p]) / L2.E8.UPAH_UNIT[p]", dim="p")
R(T, f"{E}.RASIO_BIAYA_SDM", 6, "Rasio biaya karyawan terhadap pendapatan", "Employee cost ratio", "%", "RUMUS", "TARIF", "L1.9.BIAYA_SDM[k=LANGSUNG] / JUMLAH_p(JUMLAH_c(L2.E8.PDPT_NETO[p,c]))")
R(T, f"{E}.BIAYA_SDM_GL", 6, "Biaya SDM langsung menurut buku besar", "Direct workforce cost per ledger", "Rp", "AKTUAL", "ARUS", fsli="Gaji dan upah", akun="GAJI_POKOK", src="Neraca saldo")
R(T, f"{E}.CEK_SDM_GL", 6, "Cek biaya SDM langsung model vs buku besar", "Workforce cost vs ledger check", "Rp", "CEK", "MEMO", "L1.9.BIAYA_SDM[k=LANGSUNG] - L2.E8.BIAYA_SDM_GL", cat="Hanya bulan AKTUAL; rekonsiliasi gaji terhadap tagihan")
R(T, f"{E}.UPAH_KARTU", 9, "Upah langsung per lini menurut kartu biaya", "Direct labour by line per cost card", "Rp", "AKTUAL", "ARUS", dim="p", fsli="Gaji dan upah", akun="GAJI_POKOK", src="Kartu biaya layanan")
R(T, f"{E}.CEK_UPAH", 9, "Cek upah langsung per lini model vs kartu biaya", "Direct labour by line model vs cost card check", "Rp", "CEK", "MEMO", "L2.E8.UPAH_PRODUK[p] - L2.E8.UPAH_KARTU[p]", dim="p", cat="Hanya bulan AKTUAL; selisih berarti pembagian jam atau serapan upah model berbeda dari kartu biaya")

# ======================= LAPIS 3 OPS-50 laboratorium =======================
EXTRA = {}; CATATAN = {}; NONKEU = {}; BELUM = {}
T = "L3-OPS-50"; F = "L3.OPS50"
KD = "OPS-50"
R(T, f"{F}.JASA", 3, "Anggota lini jasa uji", "Test service line members", "daftar", "DIMENSI", "TEKS", dim="p", masuk=f"{E}.JASA", langkah="OP-E1.1",
  cat="uji air dan lingkungan; uji pangan dan pakan; uji mikrobiologi; kalibrasi alat; pemeriksaan klinik rujukan")
R(T, f"{F}.PERAN", 2, "Anggota peran tenaga", "Workforce role members", "daftar", "DIMENSI", "TEKS", dim="r", masuk=f"{E}.PERAN", langkah="OP-E6.1",
  cat="analis laboratorium; petugas sampling; penyelia mutu")
R(T, f"{F}.INSTRUMEN", 2, "Anggota instrumen", "Instrument members", "daftar", "DIMENSI", "TEKS", dim="s", masuk=f"{E}.SUMBER_DAYA", langkah="OP-E4.1",
  cat="kromatograf gas; kromatograf cair; spektrometer serapan atom; spektrometer plasma; inkubator mikrobiologi")
R(T, f"{F}.BAHAN", 5, "Anggota bahan", "Material members", "daftar", "DIMENSI", "TEKS", dim="m", masuk=f"{E}.BAHAN", langkah="OP-E3.2",
  cat="reagen kimia; standar acuan; gas instrumen; kolom dan filter")
R(T, f"{F}.KANAL", 3, "Anggota pelanggan", "Customer members", "daftar", "DIMENSI", "TEKS", dim="c", masuk=f"{E}.KANAL", langkah="OP-E1.1",
  cat="kontrak korporasi; pelanggan per order; instansi pemerintah; klinik mitra")

# --- order, sampel, parameter ---
R(T, f"{F}.SAMPEL_MASUK", 3, "Sampel dikirim pelanggan", "Samples submitted", "sampel", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E1.1", src="Daftar order uji")
R(T, f"{F}.PARAM_PER_SAMPEL", 3, "Parameter per sampel", "Parameters per sample", "parameter/sampel", "ASUMSI", "TARIF", dim="p", ue="mix", langkah="OP-E1.1", src="Formulir order uji")
R(T, f"{F}.TOLAK_SAMPEL_PCT", 3, "Tingkat tolak sampel", "Sample rejection rate", "%", "ASUMSI", "TARIF", dim="p", langkah="OP-E2.4", src="Catatan penerimaan sampel")
R(T, f"{F}.SAMPEL_UJI", 3, "Sampel masuk antrean uji", "Samples queued for testing", "sampel", "RUMUS", "KUANTITAS",
  f"{F}.SAMPEL_MASUK[p,c] * (L1.0.SATU - {F}.TOLAK_SAMPEL_PCT[p])", dim="p,c", langkah="OP-E2.5")
R(T, f"{F}.VOL_UJI", 3, "Volume uji dalam parameter", "Test volume in parameters", "parameter", "RUMUS", "KUANTITAS",
  f"{F}.SAMPEL_UJI[p,c] * {F}.PARAM_PER_SAMPEL[p]", dim="p,c", masuk=f"{E}.PERMINTAAN[p,c]", langkah="OP-E2.5", cat="Volume uji = sampel × parameter per sampel; mengisi permintaan engine")
R(T, f"{F}.JAM_INSTRUMEN_TERSEDIA", 2, "Jam instrumen tersedia", "Instrument hours available", "jam", "RUMUS", "KUANTITAS", f"{E}.JAM_ALAT_TERSEDIA[s]", dim="s", langkah="OP-E1.2",
  cat="Jam per instrumen setelah waktu henti dan kalibrasi")
R(T, f"{F}.ORDER_TOLAK", 3, "Order ditolak karena kapasitas", "Orders turned away for capacity", "parameter", "ASUMSI", "KUANTITAS", dim="p,c", masuk=f"{E}.TOLAK_UNIT[p,c]", ue="tat", langkah="OP-E1.4", src="Catatan antrean dan penolakan")
R(T, f"{F}.NILAI_TOLAK", 3, "Nilai order ditolak", "Value of orders turned away", "Rp", "RUMUS", "MEMO", f"{F}.ORDER_TOLAK[p,c] * {E}.HARGA_BP[p,c]", dim="p,c", ue="tat", langkah="OP-E1.4", fsli="Analisis",
  cat="Pendapatan hilang yang tidak terlihat di laporan keuangan")
R(T, f"{F}.HARGA_PARAMETER", 3, "Harga per parameter", "Price per parameter", "Rp/parameter", "ASUMSI", "TARIF", dim="p,c", masuk=f"{E}.HARGA[p,c]", ue="prc", langkah="OP-E1.5", src="Daftar harga dan kontrak")
R(T, f"{F}.DISKON_KONTRAK", 3, "Diskon kontrak", "Contract discount", "%", "ASUMSI", "TARIF", dim="p,c", masuk=f"{E}.DISKON_PCT[p,c]", ue="prc", langkah="OP-E1.5")
R(T, f"{F}.PDPT_SAMPEL", 3, "Pendapatan per sampel", "Revenue per sample", "Rp/sampel", "RUMUS", "TARIF", f"{F}.PARAM_PER_SAMPEL[p] * {E}.HARGA_NETO[p]", dim="p", ue="rev", langkah="OP-E1.5; OP-E5.4")

# --- sampling ---
R(T, f"{F}.SAMPEL_PER_ORDER", 3, "Sampel per order", "Samples per order", "sampel/order", "ASUMSI", "TARIF", dim="p", langkah="OP-E2.1")
R(T, f"{F}.KM_PER_ORDER", 6, "Jarak perjalanan sampling per order", "Sampling travel distance per order", "km/order", "ASUMSI", "TARIF", dim="p", langkah="OP-E2.1")
R(T, f"{F}.JAM_SAMPLING_ORDER", 2, "Jam sampling per order", "Sampling hours per order", "jam/order", "ASUMSI", "TARIF", dim="p", langkah="OP-E2.1", src="Lembar kerja sampling")
R(T, f"{F}.BIAYA_KM", 6, "Biaya perjalanan per km", "Travel cost per km", "Rp/km", "ASUMSI", "TARIF", dim="p", sifat="VAR", masuk=f"{E}.TARIF_DINAS[p]", ue="smp", langkah="OP-E2.1", src="Bukti biaya perjalanan")
R(T, f"{F}.KM_PER_PARAM", 6, "Jarak sampling per parameter", "Sampling distance per parameter", "km/parameter", "RUMUS", "TARIF",
  f"{F}.KM_PER_ORDER[p] / ({F}.SAMPEL_PER_ORDER[p] * {F}.PARAM_PER_SAMPEL[p])", dim="p", masuk=f"{E}.DINAS_UNIT[p]", ue="smp", langkah="OP-E2.1")
R(T, f"{F}.JAM_SAMPLING_PARAM", 2, "Jam petugas sampling per parameter", "Sampling hours per parameter", "jam/parameter", "RUMUS", "TARIF",
  f"{F}.JAM_SAMPLING_ORDER[p] / ({F}.SAMPEL_PER_ORDER[p] * {F}.PARAM_PER_SAMPEL[p])", dim="p", masuk=f"{E}.JAM_UNIT[p,r=petugas sampling]", ue="smp", langkah="OP-E2.1")
R(T, f"{F}.BIAYA_SAMPLING_SAMPEL", 6, "Biaya perjalanan sampling per sampel", "Sampling travel cost per sample", "Rp/sampel", "RUMUS", "TARIF",
  f"{E}.BIAYA_DINAS[p] / JUMLAH_c({F}.SAMPEL_UJI[p,c])", dim="p", ue="smp", langkah="OP-E2.1", cat="Upah petugas sampling termasuk dalam upah per sampel lewat jam petugas")

# --- mutu: QC dan ulang ---
R(T, f"{F}.SAMPEL_BATCH", 2, "Sampel per batch", "Samples per batch", "sampel", "ASUMSI", "KUANTITAS", dim="p", langkah="OP-E3.1", src="Catatan batch")
R(T, f"{F}.SAMPEL_QC_BATCH", 2, "Sampel QC per batch", "QC samples per batch", "sampel", "ASUMSI", "KUANTITAS", dim="p", langkah="OP-E3.1", src="Catatan batch")
R(T, f"{F}.PORSI_QC", 2, "Porsi sampel QC", "QC sample share", "%", "RUMUS", "TARIF", f"{F}.SAMPEL_QC_BATCH[p] / {F}.SAMPEL_BATCH[p]", dim="p", masuk=f"{E}.QC_PCT[p]", ue="rpt", langkah="OP-E3.1",
  cat="Sampel QC tidak tertagih; mengisi porsi jam mutu engine")
R(T, f"{F}.ULANG_BATCH", 2, "Tingkat ulang batch", "Batch repeat rate", "%", "ASUMSI", "TARIF", dim="p", langkah="OP-E3.4", src="Catatan batch ulang")
R(T, f"{F}.ULANG_HASIL", 2, "Tingkat hasil diulang saat verifikasi", "Result repeat rate", "%", "ASUMSI", "TARIF", dim="p", langkah="OP-E5.1; OP-E5.3", src="Catatan verifikasi hasil")
R(T, f"{F}.ULANG_TOTAL", 2, "Porsi pekerjaan ulang total", "Total rework share", "%", "RUMUS", "TARIF", f"{F}.ULANG_BATCH[p] + {F}.ULANG_HASIL[p]", dim="p", masuk=f"{E}.ULANG_PCT[p]", ue="rpt", langkah="OP-E3.4; OP-E5.3",
  cat="Ulang menambah jam dan reagen tanpa tagihan")
R(T, f"{F}.JAM_VERIF_PARAM", 2, "Jam verifikasi penyelia per parameter", "Verification hours per parameter", "jam/parameter", "ASUMSI", "TARIF", dim="p", masuk=f"{E}.JAM_UNIT[p,r=penyelia mutu]", ue="lab", langkah="OP-E5.1", src="Lembar waktu")

# --- jam analis dan instrumen ---
R(T, f"{F}.JAM_PREP_SAMPEL", 2, "Jam preparasi analis per sampel", "Analyst preparation hours per sample", "jam/sampel", "ASUMSI", "TARIF", dim="p", langkah="OP-E3.2", src="Lembar waktu")
R(T, f"{F}.JAM_RUN_ANALIS", 2, "Jam analis saat run per parameter", "Analyst run hours per parameter", "jam/parameter", "ASUMSI", "TARIF", dim="p", langkah="OP-E4.1", src="Lembar waktu")
R(T, f"{F}.JAM_ANALIS_PARAM", 2, "Jam analis per parameter", "Analyst hours per parameter", "jam/parameter", "RUMUS", "TARIF",
  f"{F}.JAM_PREP_SAMPEL[p] / {F}.PARAM_PER_SAMPEL[p] + {F}.JAM_RUN_ANALIS[p]", dim="p", masuk=f"{E}.JAM_UNIT[p,r=analis laboratorium]", ue="lab", langkah="OP-E3.2; OP-E4.1")
R(T, f"{F}.JAM_RUN_PARAM", 2, "Jam instrumen run per parameter", "Instrument run hours per parameter", "jam/parameter", "ASUMSI", "TARIF", dim="p,s", masuk=f"{E}.JAM_ALAT_UNIT[p,s]", ue="iu", langkah="OP-E4.1", src="Log instrumen")
R(T, f"{F}.JAM_KALIBRASI", 2, "Jam kalibrasi instrumen per bulan", "Calibration hours per month", "jam", "ASUMSI", "KUANTITAS", dim="s", langkah="OP-E4.1", src="Log kalibrasi")
R(T, f"{F}.JAM_HENTI", 2, "Jam henti instrumen per bulan", "Instrument downtime hours", "jam", "ASUMSI", "KUANTITAS", dim="s", langkah="OP-E4.4", src="Log waktu henti")
R(T, f"{F}.HENTI_PCT", 2, "Porsi waktu henti dan kalibrasi", "Downtime and calibration share", "%", "RUMUS", "TARIF",
  f"({F}.JAM_KALIBRASI[s] + {F}.JAM_HENTI[s]) / ({E}.UNIT_ALAT[s] * {E}.JAM_OPERASI_ALAT[s] * L1.1.HARI_KERJA)", dim="s", masuk=f"{E}.HENTI_ALAT_PCT[s]", ue="iu", langkah="OP-E4.4",
  cat="Jam henti mengurangi kapasitas dan menunda waktu penyelesaian")
R(T, f"{F}.UTIL_INSTRUMEN", 2, "Utilisasi instrumen", "Instrument utilisation", "%", "RUMUS", "TARIF", f"{E}.UTIL_ALAT[s]", dim="s", ue="iu", langkah="OP-E4.1")
R(T, f"{F}.PENY_JAM_RUN", 6, "Penyusutan per jam instrumen", "Depreciation per instrument hour", "Rp/jam", "RUMUS", "TARIF", f"{E}.POOL_PENY / JUMLAH_s({E}.JAM_ALAT[s])", ue="dep", langkah="OP-E4.5")
R(T, f"{F}.PENY_SAMPEL", 6, "Penyusutan instrumen per sampel", "Instrument depreciation per sample", "Rp/sampel", "RUMUS", "TARIF",
  f"{E}.ALOKASI[g=penyusutan peralatan layanan,p] / JUMLAH_c({F}.SAMPEL_UJI[p,c])", dim="p", ue="dep", langkah="OP-E4.5")

# --- reagen dan bahan ---
R(T, f"{F}.REAGEN_PER_SAMPEL", 5, "Reagen per sampel", "Reagent per sample", "satuan/sampel", "ASUMSI", "TARIF", dim="p", langkah="OP-E3.2", src="Lembar pemakaian per batch")
R(T, f"{F}.REAGEN_PER_PARAM", 5, "Reagen per parameter", "Reagent per parameter", "satuan/parameter", "RUMUS", "TARIF", f"{F}.REAGEN_PER_SAMPEL[p] / {F}.PARAM_PER_SAMPEL[p]", dim="p", masuk=f"{E}.RESEP[p,m=reagen kimia]", ue="rg", langkah="OP-E3.2")
R(T, f"{F}.STANDAR_PER_PARAM", 5, "Standar acuan per parameter", "Reference standard per parameter", "satuan/parameter", "ASUMSI", "TARIF", dim="p", masuk=f"{E}.RESEP[p,m=standar acuan]", ue="rg", langkah="OP-E3.2")
R(T, f"{F}.INJEKSI_PER_PARAM", 5, "Injeksi per parameter", "Injections per parameter", "kali/parameter", "ASUMSI", "TARIF", dim="p", langkah="OP-E4.2", src="Log instrumen")
R(T, f"{F}.GAS_PER_INJEKSI", 5, "Gas per injeksi", "Gas per injection", "m³/kali", "ASUMSI", "TARIF", dim="p", langkah="OP-E4.2")
R(T, f"{F}.KOLOM_PER_INJEKSI", 5, "Pemakaian kolom per injeksi", "Column use per injection", "unit/kali", "ASUMSI", "TARIF", dim="p", langkah="OP-E4.2")
R(T, f"{F}.GAS_PER_PARAM", 5, "Gas per parameter", "Gas use per parameter", "m³/parameter", "RUMUS", "TARIF", f"{F}.INJEKSI_PER_PARAM[p] * {F}.GAS_PER_INJEKSI[p]", dim="p", masuk=f"{E}.RESEP[p,m=gas instrumen]", ue="rg", langkah="OP-E4.2")
R(T, f"{F}.KOLOM_PER_PARAM", 5, "Kolom dan filter per parameter", "Columns and filters per parameter", "unit/parameter", "RUMUS", "TARIF", f"{F}.INJEKSI_PER_PARAM[p] * {F}.KOLOM_PER_INJEKSI[p]", dim="p", masuk=f"{E}.RESEP[p,m=kolom dan filter]", ue="rg", langkah="OP-E4.2")
R(T, f"{F}.BIAYA_INJEKSI", 5, "Biaya bahan per injeksi", "Material cost per injection", "Rp/kali", "RUMUS", "TARIF",
  f"({E}.BIAYA_BAHAN[p,m=gas instrumen] + {E}.BIAYA_BAHAN[p,m=kolom dan filter]) / ({E}.VOL_KERJA_P[p] * {F}.INJEKSI_PER_PARAM[p])", dim="p", langkah="OP-E4.2")
R(T, f"{F}.KEDALUWARSA_REAGEN", 5, "Reagen kedaluwarsa atau rusak", "Expired or spoiled reagent", "%", "ASUMSI", "TARIF", dim="m", masuk=f"{E}.SELISIH_PAKAI[m]", langkah="OP-E3.3", src="Kartu stok reagen")
R(T, f"{F}.UMUR_STOK_REAGEN", 5, "Umur stok reagen", "Reagent stock age", "hari", "RUMUS", "KUANTITAS", f"{E}.DIO_BAHAN[m]", dim="m", langkah="OP-E3.3")
R(T, f"{F}.STOK_REAGEN_AKTUAL", 5, "Stok reagen akhir menurut kartu", "Closing reagent stock per card", "satuan", "AKTUAL", "KUANTITAS", dim="m", langkah="OP-E3.3", src="Kartu stok reagen")

# --- unit economics per sampel ---
R(T, f"{F}.UTIL_ANALIS", 2, "Utilisasi tertagih analis", "Analyst billable utilisation", "%", "RUMUS", "TARIF", f"{E}.UTIL_TAGIH[r]", dim="r", ue="util", langkah="OP-E6.2")
R(T, f"{F}.JAM_ULANG_QC", 2, "Jam ulang dan QC", "Rework and QC hours", "jam", "RUMUS", "KUANTITAS", f"{E}.JAM_ULANG[r] + {E}.JAM_QC[r]", dim="r", ue="rpt", langkah="OP-E5.3; OP-E6.2")
R(T, f"{F}.BIAYA_JAM_LANGSUNG", 9, "Biaya tenaga langsung per jam tersedia", "Direct labour cost per available hour", "Rp/jam", "RUMUS", "TARIF", f"L1.9.BIAYA_SDM[k=LANGSUNG] / JUMLAH_r({E}.JAM_TERSEDIA[r])", ue="lab", langkah="OP-E6.1")
R(T, f"{F}.UPAH_SAMPEL", 9, "Upah per sampel", "Labour per sample", "Rp/sampel", "RUMUS", "TARIF", f"{E}.UPAH_PRODUK[p] / JUMLAH_c({F}.SAMPEL_UJI[p,c])", dim="p", ue="lab", langkah="OP-E6.3")
R(T, f"{F}.REAGEN_SAMPEL", 5, "Reagen dan bahan per sampel", "Reagents and materials per sample", "Rp/sampel", "RUMUS", "TARIF", f"JUMLAH_m({E}.BIAYA_BAHAN[p,m]) / JUMLAH_c({F}.SAMPEL_UJI[p,c])", dim="p", ue="rg", langkah="OP-E3.2; OP-E4.2")
R(T, f"{F}.BIAYA_SAMPEL", 6, "Biaya per sampel", "Cost per sample", "Rp/sampel", "RUMUS", "TARIF", f"{E}.BIAYA_LAYANAN[p] / JUMLAH_c({F}.SAMPEL_UJI[p,c])", dim="p", ue="cost", langkah="OP-E6.3")
R(T, f"{F}.MARGIN_SAMPEL", 6, "Margin per sampel", "Margin per sample", "Rp/sampel", "RUMUS", "TARIF", f"{F}.PDPT_SAMPEL[p] - {F}.BIAYA_SAMPEL[p]", dim="p", ue="m", langkah="OP-E6.4")
R(T, f"{F}.MARGIN_PARAMETER", 6, "Margin per parameter", "Margin per test parameter", "Rp/parameter", "RUMUS", "TARIF", f"{E}.MARGIN_UNIT[p]", dim="p", langkah="OP-E6.4")
R(T, f"{F}.RASIO_BIAYA_KARYAWAN", 6, "Rasio biaya karyawan terhadap pendapatan", "Employee cost ratio", "%", "RUMUS", "TARIF", f"{E}.RASIO_BIAYA_SDM", langkah="OP-E6.4")

# --- peta FSLI ---
R(T, f"{F}.PDPT_JASA_UJI", 15, "Pendapatan usaha jasa pengujian", "Testing service revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c]))", fref="F1", langkah="OP-E1.5; OP-E5.4", fsli="Pendapatan usaha – jasa pengujian")
R(T, f"{F}.BEBAN_ANALIS", 15, "Beban pokok gaji dan tunjangan analis", "Analyst payroll cost of revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.UPAH_PRODUK[p])", fref="F2", langkah="OP-E6.1", fsli="Beban pokok pendapatan – gaji dan tunjangan analis")
R(T, f"{F}.BEBAN_REAGEN", 15, "Beban pokok reagen dan bahan habis pakai", "Reagent and consumables cost of revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p(JUMLAH_m({E}.BIAYA_BAHAN[p,m]))", fref="F3", langkah="OP-E3.2; OP-E4.2", fsli="Beban pokok pendapatan – reagen dan bahan habis pakai")
R(T, f"{F}.BEBAN_PENY_INSTRUMEN", 15, "Beban pokok penyusutan instrumen", "Instrument depreciation cost of revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.ALOKASI[g=penyusutan peralatan layanan,p])", fref="F4", langkah="OP-E4.5", fsli="Beban pokok pendapatan – penyusutan instrumen")
R(T, f"{F}.BEBAN_SAMPLING", 15, "Beban pokok biaya sampling", "Sampling cost of revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.BIAYA_DINAS[p])", fref="F5", langkah="OP-E2.1", fsli="Beban pokok pendapatan – biaya sampling")
R(T, f"{F}.PERS_REAGEN", 15, "Persediaan reagen dan bahan habis pakai", "Reagent and consumables inventory", "Rp", "RUMUS", "MEMO", f"JUMLAH_m({E}.SALDO_BAHAN[m])", fref="F6", langkah="OP-E3.3", fsli="Persediaan reagen dan bahan habis pakai")
R(T, f"{F}.PIUTANG_UJI", 15, "Piutang usaha jasa pengujian", "Testing trade receivables", "Rp", "RUMUS", "MEMO", "JUMLAH_c(L1.14.PIUTANG[c])", fref="F7", langkah="OP-E5.5", fsli="Piutang usaha")
R(T, f"{F}.PDPT_MUKA_UJI", 15, "Pendapatan diterima di muka", "Deferred test revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_c({E}.PDPT_MUKA[c])", fref="F8", langkah="OP-E5.5", fsli="Pendapatan diterima di muka",
  cat="Uang muka kontrak diakui sebagai pendapatan saat laporan hasil uji terbit, bukan saat kas masuk")

# --- aktual dan cek tie ---
R(T, f"{F}.NILAI_LHU_AKTUAL", 16, "Nilai order dengan LHU terbit menurut rekap order", "Value of issued reports per order recap", "Rp", "AKTUAL", "ARUS", dim="p", langkah="OP-E5.4", fsli="Pendapatan usaha – jasa pengujian", akun="K8_PDPT_JASA", src="Rekap order dengan LHU terbit")
R(T, f"{F}.CEK_PDPT_LHU", 16, "Cek pendapatan rekap order vs buku besar", "Order recap vs ledger revenue check", "Rp", "CEK", "MEMO", f"JUMLAH_p({F}.NILAI_LHU_AKTUAL[p]) - {E}.PDPT_GL", tie="T1", langkah="OP-E5.4",
  cat="Hanya bulan AKTUAL; selisih berarti LHU terbit belum ditagih atau tagihan tanpa LHU")
R(T, f"{F}.CEK_JAM_TUTUP", 16, "Cek jam tertagih, QC, ulang, dan menganggur terhadap jam dibayar", "Hour closure check", "jam", "CEK", "MEMO",
  f"{E}.JAM_TERTAGIH[r] + {E}.JAM_NONTAGIH[r] + {E}.JAM_BENCH[r] - {E}.JAM_DIBAYAR_AKTUAL[r]", dim="r", tie="T2", langkah="OP-E6.2", cat="Hanya bulan AKTUAL; selisih berarti jam tidak tercatat")
R(T, f"{F}.CEK_REAGEN", 16, "Cek pemakaian reagen terhadap mutasi stok", "Reagent roll-forward check", "satuan", "CEK", "MEMO",
  f"{E}.PAKAI_M[m] - (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {F}.STOK_REAGEN_AKTUAL[m])", dim="m", tie="T3", langkah="OP-E3.3", cat="Hanya bulan AKTUAL; selisih berarti reagen rusak, kedaluwarsa, atau tidak tercatat")
R(T, f"{F}.ORDER_SELESAI_AKTUAL", 3, "Order selesai uji", "Orders completed", "order", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E5.1", src="Catatan verifikasi hasil")
R(T, f"{F}.ORDER_TERBIT_AKTUAL", 3, "Order dengan LHU terbit", "Orders with issued report", "order", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E5.4", src="Register LHU")
R(T, f"{F}.ORDER_TEPAT_AKTUAL", 3, "Order terbit tepat waktu", "Orders issued on time", "order", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E5.4", src="Register LHU")
R(T, f"{F}.CEK_LHU_TERBIT", 16, "Cek order selesai terhadap LHU terbit", "Completed vs issued report check", "order", "CEK", "MEMO", f"{F}.ORDER_SELESAI_AKTUAL[p,c] - {F}.ORDER_TERBIT_AKTUAL[p,c]", dim="p,c", langkah="OP-E5.4", cat="Selisih berarti LHU tertunda, pendapatan belum diakui")
R(T, f"{F}.CEK_TAT", 16, "Cek order tepat waktu tidak melebihi order terbit", "On-time orders check", "order", "CEK", "MEMO", f"MIN(L1.0.NOL, {F}.ORDER_TERBIT_AKTUAL[p,c] - {F}.ORDER_TEPAT_AKTUAL[p,c])", dim="p,c", langkah="OP-E5.4")

NONKEU[(KD, "OP-E2.2")] = "Suhu dan waktu sejak sampling menentukan sampel diterima atau ditolak; dampak uangnya masuk lewat tingkat tolak sampel (OP-E2.4)"
CATATAN[(KD, "OP-E5.4")] = "TAT aktual (hari) dipantau di luar BP; ketepatan waktu dicek lewat CEK_TAT"
CATATAN[(KD, "OP-E1.2")] = "Kapasitas instrumen dihitung di engine (unit alat, jam operasi, waktu henti)"
CATATAN[(KD, "OP-E6.1")] = "Upah langsung berasal dari lapis umum SDM; baris ini hanya membagi per jam tersedia"
CATATAN[(KD, "F5")] = "Upah petugas sampling ada di F2 lewat jam peran petugas sampling; baris ini hanya perjalanan"

# ======================= LAPIS 3 OPS-52 alih daya tenaga kerja =======================
T = "L3-OPS-52"; F = "L3.OPS52"
KD = "OPS-52"
PT = "tenaga penempatan tetap"; PG = "tenaga pengganti dan harian"
R(T, f"{F}.JASA", 3, "Anggota lini penempatan", "Placement line members", "daftar", "DIMENSI", "TEKS", dim="p", masuk=f"{E}.JASA", langkah="OP-E1.1",
  cat="satpam; petugas kebersihan; pengemudi; tenaga administrasi; tenaga produksi dan gudang; promotor penjualan")
R(T, f"{F}.PERAN", 2, "Anggota peran tenaga", "Workforce role members", "daftar", "DIMENSI", "TEKS", dim="r", masuk=f"{E}.PERAN", langkah="OP-E3.2",
  cat=f"{PT}; {PG}")
R(T, f"{F}.PERALATAN", 2, "Anggota peralatan penunjang penempatan", "Placement support equipment members", "daftar", "DIMENSI", "TEKS", dim="s", masuk=f"{E}.SUMBER_DAYA", langkah="OP-E3.2",
  cat="peralatan pos dan komunikasi; kendaraan antar-jemput dan patroli")
R(T, f"{F}.JAM_ALAT_PENEMPATAN", 2, "Jam peralatan per orang-bulan ditempatkan", "Equipment hours per placed person-month", "jam/orang-bulan", "ASUMSI", "TARIF", dim="p,s", masuk=f"{E}.JAM_ALAT_UNIT[p,s]", langkah="OP-E3.2", src="Log pemakaian peralatan")
R(T, f"{F}.BAHAN", 5, "Anggota perlengkapan", "Supplies members", "daftar", "DIMENSI", "TEKS", dim="m", masuk=f"{E}.BAHAN", langkah="OP-E2.2",
  cat="seragam dan perlengkapan")
R(T, f"{F}.KANAL", 3, "Anggota klien", "Client members", "daftar", "DIMENSI", "TEKS", dim="c", masuk=f"{E}.KANAL", langkah="OP-E1.1",
  cat="klien manufaktur; klien perkantoran; klien ritel; klien jasa keuangan")

# --- kontrak, headcount, tarif ---
R(T, f"{F}.POS_KONTRAK", 3, "Posisi dan headcount kontrak", "Contracted positions", "orang", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E1.1", src="Kontrak per klien")
R(T, f"{F}.JAM_PER_SHIFT", 2, "Jam kerja per shift", "Hours per shift", "jam/shift", "ASUMSI", "TARIF", dim="p", langkah="OP-E1.1", src="Kontrak per klien")
R(T, f"{F}.SHIFT_PER_BULAN", 2, "Shift per orang per bulan", "Shifts per person per month", "shift", "ASUMSI", "KUANTITAS", dim="p", langkah="OP-E1.1", src="Jadwal pos")
R(T, f"{F}.JAM_ORANG_BULAN", 2, "Jam kerja per orang-bulan", "Hours per person-month", "jam/orang-bulan", "RUMUS", "TARIF", f"{F}.JAM_PER_SHIFT[p] * {F}.SHIFT_PER_BULAN[p]", dim="p", langkah="OP-E1.1")
R(T, f"{F}.PORSI_PENGGANTI", 2, "Porsi jam diisi tenaga pengganti", "Share of hours covered by replacements", "%", "ASUMSI", "TARIF", dim="p", langkah="OP-E3.2", src="Absensi dan penugasan pengganti")
R(T, f"{F}.JAM_TETAP_UNIT", 2, "Jam tenaga tetap per orang-bulan", "Fixed worker hours per person-month", "jam/orang-bulan", "RUMUS", "TARIF",
  f"{F}.JAM_ORANG_BULAN[p] * (L1.0.SATU - {F}.PORSI_PENGGANTI[p])", dim="p", masuk=f"{E}.JAM_UNIT[p,r={PT}]", langkah="OP-E1.1; OP-E3.2")
R(T, f"{F}.JAM_GANTI_UNIT", 2, "Jam tenaga pengganti per orang-bulan", "Replacement hours per person-month", "jam/orang-bulan", "RUMUS", "TARIF",
  f"{F}.JAM_ORANG_BULAN[p] * {F}.PORSI_PENGGANTI[p]", dim="p", masuk=f"{E}.JAM_UNIT[p,r={PG}]", langkah="OP-E3.2")
R(T, f"{F}.HC_PENGGANTI", 2, "Pekerja pengganti dan harian yang dibutuhkan", "Replacement workers needed", "orang", "RUMUS", "KUANTITAS",
  f"{E}.JAM_DIBUTUHKAN[r={PG}] / ({E}.JAM_SHIFT[r={PG}] * (L1.1.HARI_KERJA - {E}.HARI_ABSEN[r={PG}]))", masuk=f"{E}.HC_HARIAN_R[r={PG}]", langkah="OP-E3.2",
  cat="Pengganti dibayar per jam lewat upah harian di lapis umum")
R(T, f"{F}.BIAYA_ORANG", 3, "Biaya per orang per bulan menurut komponen kontrak", "Cost per person-month per contract", "Rp/orang-bulan", "ASUMSI", "TARIF", dim="p,c", ue="fee", langkah="OP-E1.2", src="Perhitungan tarif kontrak dari upah minimum lokasi")
R(T, f"{F}.MARKUP_FEE", 3, "Markup biaya layanan menurut kontrak", "Service fee markup per contract", "%", "ASUMSI", "TARIF", dim="p,c", ue="fee", langkah="OP-E1.2", src="Kontrak per klien")
R(T, f"{F}.ESKALASI_TARIF", 3, "Kenaikan tarif menurut klausul eskalasi", "Tariff escalation", "%", "ASUMSI", "TARIF", dim="c", ue="esc", langkah="OP-E1.5", src="Klausul eskalasi kontrak",
  cat="Diisi pada bulan berlakunya; jarak ke bulan kenaikan upah minimum di lapis umum adalah jeda eskalasi")
R(T, f"{F}.IDX_TARIF", 3, "Indeks tarif kumulatif", "Cumulative tariff index", "indeks", "RUMUS", "TARIF", f"INDEKS_KUMULATIF({F}.ESKALASI_TARIF[c])", dim="c", ue="esc", langkah="OP-E1.5")
R(T, f"{F}.HARGA_KONTRAK", 3, "Tarif per orang-bulan", "Rate per person-month", "Rp/orang-bulan", "RUMUS", "TARIF",
  f"{F}.BIAYA_ORANG[p,c] * (L1.0.SATU + {F}.MARKUP_FEE[p,c]) * {F}.IDX_TARIF[c]", dim="p,c", masuk=f"{E}.HARGA[p,c]", ue="fee", langkah="OP-E1.2; OP-E1.5")
R(T, f"{F}.POSISI_KOSONG_HARI", 3, "Posisi kosong dalam orang-hari", "Vacant position days", "orang-hari", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E2.4", src="Absensi dan rekap penempatan")
R(T, f"{F}.FILL_RATE", 3, "Tingkat terisi posisi", "Fill rate", "%", "RUMUS", "TARIF",
  f"L1.0.SATU - {F}.POSISI_KOSONG_HARI[p,c] / ({F}.POS_KONTRAK[p,c] * L1.1.HARI_KAL)", dim="p,c", ue="hc", langkah="OP-E2.4")
R(T, f"{F}.ORANG_BULAN", 3, "Orang ditempatkan dalam orang-bulan", "Deployed person-months", "orang-bulan", "RUMUS", "KUANTITAS",
  f"{F}.POS_KONTRAK[p,c] * {F}.FILL_RATE[p,c]", dim="p,c", masuk=f"{E}.PERMINTAAN[p,c]", ue="hc", langkah="OP-E2.3; OP-E2.4", cat="Headcount ditempatkan × tingkat terisi")

# --- rekrutmen, seragam, turnover ---
R(T, f"{F}.KANDIDAT_DIPROSES", 3, "Kandidat diproses", "Candidates processed", "orang", "ASUMSI", "KUANTITAS", dim="p", langkah="OP-E2.1", src="Catatan rekrutmen")
R(T, f"{F}.BIAYA_PER_KANDIDAT", 3, "Biaya per kandidat", "Cost per candidate", "Rp/orang", "ASUMSI", "TARIF", dim="p", langkah="OP-E2.1", src="Tagihan rekrutmen")
R(T, f"{F}.KELUAR_ORANG", 3, "Tenaga keluar atau ditarik", "Leavers", "orang", "ASUMSI", "KUANTITAS", dim="p", langkah="OP-E6.1", src="Catatan keluar per alasan")
R(T, f"{F}.PENAMBAHAN_ORANG", 3, "Penambahan tenaga untuk kontrak baru", "Net additions", "orang", "ASUMSI", "KUANTITAS", dim="p", langkah="OP-E2.1", src="Rencana penempatan")
R(T, f"{F}.DITERIMA_ORANG", 3, "Tenaga baru diterima", "New hires", "orang", "RUMUS", "KUANTITAS", f"{F}.KELUAR_ORANG[p] + {F}.PENAMBAHAN_ORANG[p]", dim="p", langkah="OP-E2.1", cat="Pengganti tenaga keluar ditambah penambahan")
R(T, f"{F}.BIAYA_REKRUT_ORANG", 3, "Biaya rekrutmen per orang diterima", "Recruitment cost per hire", "Rp/orang", "RUMUS", "TARIF",
  f"{F}.KANDIDAT_DIPROSES[p] * {F}.BIAYA_PER_KANDIDAT[p] / {F}.DITERIMA_ORANG[p]", dim="p", ue="rec", langkah="OP-E2.1")
R(T, f"{F}.BIAYA_REKRUT", 3, "Biaya rekrutmen", "Recruitment cost", "Rp", "RUMUS", "SUBTOTAL", f"{F}.DITERIMA_ORANG[p] * {F}.BIAYA_REKRUT_ORANG[p]", dim="p", masuk=f"{E}.BIAYA_LAIN[p]", ue="rec", langkah="OP-E2.1",
  fsli="Beban pokok jasa – rekrutmen", cat="Mengisi biaya langsung lain di engine")
R(T, f"{F}.SET_SERAGAM_ORANG", 5, "Set seragam per orang baru", "Uniform sets per new hire", "set/orang", "ASUMSI", "TARIF", dim="p", langkah="OP-E2.2", src="Catatan penerbitan seragam")
R(T, f"{F}.SERAGAM_UNIT", 5, "Seragam per orang-bulan", "Uniform sets per person-month", "set/orang-bulan", "RUMUS", "TARIF",
  f"{F}.DITERIMA_ORANG[p] * {F}.SET_SERAGAM_ORANG[p] / {E}.VOL_KERJA_P[p]", dim="p", masuk=f"{E}.RESEP[p,m=seragam dan perlengkapan]", ue="rec", langkah="OP-E2.2")
R(T, f"{F}.TURNOVER", 3, "Tingkat pergantian tenaga", "Turnover rate", "%", "RUMUS", "TARIF", f"{F}.KELUAR_ORANG[p] / JUMLAH_c({F}.POS_KONTRAK[p,c])", dim="p", langkah="OP-E6.1")

# --- lembur ---
R(T, f"{F}.JAM_LEMBUR_DIBAYAR", 2, "Jam lembur dibayar", "Overtime hours paid", "jam", "ASUMSI", "KUANTITAS", dim="r", masuk=f"{E}.JAM_LEMBUR[r]", langkah="OP-E3.2", src="Absensi dan lembur")
R(T, f"{F}.JAM_LEMBUR_TERTAGIH", 2, "Jam lembur tertagih", "Overtime hours billed", "jam", "ASUMSI", "KUANTITAS", dim="r", langkah="OP-E3.5", src="Rekap tagihan lembur")
R(T, f"{F}.JAM_LEMBUR_TAK_TAGIH", 2, "Jam lembur tidak tertagih", "Unbilled overtime hours", "jam", "RUMUS", "KUANTITAS", f"{F}.JAM_LEMBUR_DIBAYAR[r] - {F}.JAM_LEMBUR_TERTAGIH[r]", dim="r", ue="ot", langkah="OP-E3.4",
  cat="Menggerus margin; biaya lembur dibayar lewat persentase lembur di lapis umum")
R(T, f"{F}.CEK_LEMBUR", 16, "Cek lembur tertagih tidak melebihi lembur dibayar", "Overtime billing check", "jam", "CEK", "MEMO", f"MIN(L1.0.NOL, {F}.JAM_LEMBUR_DIBAYAR[r] - {F}.JAM_LEMBUR_TERTAGIH[r])", dim="r", langkah="OP-E3.5")
R(T, f"{F}.RASIO_JAM_TAGIH", 2, "Jam tertagih terhadap jam kapasitas", "Billed to paid hours", "%", "RUMUS", "TARIF", f"{E}.JAM_TERTAGIH[r] / {E}.JAM_KAPASITAS[r]", dim="r", langkah="OP-E3.5")

# --- biaya, SLA, billing ---
R(T, f"{F}.POTONGAN_SLA_PCT", 3, "Potongan SLA atas tagihan", "SLA deduction rate", "%", "ASUMSI", "TARIF", dim="p,c", masuk=f"{E}.POTONGAN_SLA_PCT[p,c]", ue="sla", langkah="OP-E5.2", src="Penilaian SLA klien")
R(T, f"{F}.POTONGAN_ORANG_BULAN", 3, "Potongan SLA per orang-bulan", "SLA deduction per person-month", "Rp/orang-bulan", "RUMUS", "TARIF", f"JUMLAH_c({E}.POTONGAN_SLA[p,c]) / {E}.VOL_JUAL_P[p]", dim="p", ue="sla", langkah="OP-E5.2")
R(T, f"{F}.BILLING_RATE", 3, "Billing rate efektif", "Effective billing rate", "Rp/orang-bulan", "RUMUS", "TARIF", f"{E}.HARGA_NETO[p]", dim="p", ue="br", langkah="OP-E5.1")
R(T, f"{F}.MARKUP_AKTUAL", 6, "Markup layanan aktual", "Actual service fee markup", "%", "RUMUS", "TARIF", f"{E}.MARKUP_TENAGA[p]", dim="p", ue="fee", langkah="OP-E5.5")
R(T, f"{F}.UPAH_ORANG_BULAN", 9, "Gaji, BPJS, dan lembur per orang-bulan", "Direct labour per person-month", "Rp/orang-bulan", "RUMUS", "TARIF", f"{E}.UPAH_UNIT[p]", dim="p", ue="wage", langkah="OP-E4.1")
R(T, f"{F}.AKRUAL_THR_ORANG", 9, "Akrual THR per orang per bulan", "THR accrual per person", "Rp/orang", "RUMUS", "TARIF", "L1.9.THR[k=LANGSUNG] / L1.9.HC[k=LANGSUNG]", ue="thr", langkah="OP-E4.2")
R(T, f"{F}.BIAYA_ORANG_BULAN", 6, "Biaya per orang-bulan", "Cost per person-month", "Rp/orang-bulan", "RUMUS", "TARIF", f"{E}.BIAYA_UNIT[p]", dim="p", ue="cost", langkah="OP-E5.5")
R(T, f"{F}.MARGIN_ORANG_BULAN", 6, "Margin per orang-bulan", "Margin per person-month", "Rp/orang-bulan", "RUMUS", "TARIF", f"{E}.MARGIN_UNIT[p]", dim="p", ue="m", langkah="OP-E5.5")
R(T, f"{F}.SELISIH_HARI_KAS", 14, "Selisih hari tagih terhadap hari bayar gaji", "Collection vs payroll day gap", "hari", "RUMUS", "KUANTITAS", f"L1.14.DSO[c] - {E}.HARI_UTANG_GAJI", dim="c", ue="wc", langkah="OP-E4.3; OP-E5.5",
  cat="Positif berarti gaji dibayar lebih dulu daripada uang klien masuk")

# --- peta FSLI ---
R(T, f"{F}.PDPT_ALIH_DAYA", 15, "Pendapatan usaha jasa alih daya", "Outsourcing service revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c]))", fref="F1", langkah="OP-E1.5; OP-E5.1", fsli="Pendapatan usaha – jasa alih daya")
R(T, f"{F}.BEBAN_GAJI_BPJS", 15, "Beban pokok gaji, BPJS, dan tunjangan", "Payroll and BPJS cost of revenue", "Rp", "RUMUS", "MEMO",
  "L1.9.GAJI_BULANAN[k=LANGSUNG] + L1.9.UPAH_HARIAN[k=LANGSUNG] + L1.9.KES[k=LANGSUNG] + L1.9.JHT[k=LANGSUNG] + L1.9.JKK[k=LANGSUNG] + L1.9.JKM[k=LANGSUNG] + L1.9.JP[k=LANGSUNG]",
  fref="F2", langkah="OP-E4.1", fsli="Beban pokok pendapatan – gaji, BPJS, dan tunjangan", cat="Pajak penghasilan karyawan dipotong dari gaji, bukan beban perusahaan")
R(T, f"{F}.BEBAN_THR", 15, "Beban pokok THR dan kompensasi", "THR and compensation cost of revenue", "Rp", "RUMUS", "MEMO", "L1.9.THR[k=LANGSUNG]", fref="F3", langkah="OP-E4.2", fsli="Beban pokok pendapatan – THR dan kompensasi PKWT")
R(T, f"{F}.BEBAN_SERAGAM", 15, "Beban pokok seragam dan perlengkapan", "Uniform cost of revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.BIAYA_BAHAN[p,m=seragam dan perlengkapan])", fref="F4", langkah="OP-E2.2", fsli="Beban pokok pendapatan – seragam dan perlengkapan")
R(T, f"{F}.PIUTANG_ALIH_DAYA", 15, "Piutang usaha jasa alih daya", "Outsourcing trade receivables", "Rp", "RUMUS", "MEMO", "JUMLAH_c(L1.14.PIUTANG[c])", fref="F5", langkah="OP-E5.5", fsli="Piutang usaha")
R(T, f"{F}.LIAB_IMBALAN_PENDEK", 15, "Liabilitas imbalan kerja jangka pendek", "Short-term employee benefit liability", "Rp", "RUMUS", "MEMO", "JUMLAH_k(L1.9.UTANG_THR[k]) + L1.9.LIAB_IMBALAN", fref="F6", langkah="OP-E4.2; OP-E6.2", fsli="Liabilitas imbalan kerja jangka pendek",
  cat="Realisasi kompensasi dicatat di baris pembayaran pesangon lapis umum")
R(T, f"{F}.UTANG_GAJI_BPJS", 15, "Utang gaji (utang BPJS belum tercakup)", "Payroll payable (BPJS payable not yet covered)", "Rp", "RUMUS", "MEMO", f"{E}.UTANG_GAJI", fref="F7", langkah="OP-E4.3", fsli="Utang gaji dan utang BPJS")

# --- aktual dan cek tie ---
R(T, f"{F}.ORANG_BULAN_GAJI_AKTUAL", 16, "Orang-bulan digaji per klien", "Paid person-months per client", "orang-bulan", "AKTUAL", "KUANTITAS", dim="c", langkah="OP-E4.3", src="Daftar gaji per klien")
R(T, f"{F}.CEK_ORANG_BULAN", 16, "Cek orang-bulan ditagih terhadap digaji", "Billed vs paid person-months check", "orang-bulan", "CEK", "MEMO", f"JUMLAH_p({E}.VOL_JUAL_BP[p,c]) - {F}.ORANG_BULAN_GAJI_AKTUAL[c]", dim="c", tie="T1", langkah="OP-E5.1",
  cat="Hanya bulan AKTUAL; selisih berarti orang digaji tapi tidak ditagih atau sebaliknya")
R(T, f"{F}.CEK_FEE", 16, "Cek markup kontrak terhadap markup aktual", "Contract vs actual markup check", "%", "CEK", "MEMO", f"{F}.MARKUP_FEE[p,c] - {E}.MARKUP_TENAGA[p]", dim="p,c", tie="T2", langkah="OP-E5.5")
R(T, f"{F}.UTANG_THR_AKTUAL", 16, "Utang THR menurut daftar akrual", "THR payable per accrual register", "Rp", "AKTUAL", "SALDO", dim="-", fsli="Utang THR", akun="UTANG_THR", langkah="OP-E4.2", src="Daftar akrual THR dan neraca saldo")
R(T, f"{F}.CEK_THR", 16, "Cek utang THR model terhadap daftar akrual", "THR payable model vs accrual register check", "Rp", "CEK", "MEMO", "JUMLAH_k(L1.9.UTANG_THR[k]) - "+f"{F}.UTANG_THR_AKTUAL", tie="T3", langkah="OP-E4.2", cat="Hanya bulan AKTUAL")

NONKEU[(KD, "OP-E3.1")] = "Jam masuk dan pulang adalah catatan absensi mentah; nilainya masuk lewat jam dibayar dan jam tertagih (OP-E3.2 dan OP-E3.5)"
NONKEU[(KD, "OP-E6.4")] = "Tingkat perpanjangan kontrak adalah rasio pemantauan; dampaknya masuk lewat headcount kontrak bulan berikutnya (OP-E1.1)"
EXTRA[(KD, "OP-E6.2")] = ["L1.9.BAYAR_PESANGON"]
CATATAN[(KD, "OP-E6.2")] = "Realisasi kompensasi diisi di baris pembayaran pesangon lapis umum"
CATATAN[(KD, "OP-E4.1")] = "Pajak penghasilan karyawan dipotong dari gaji dan tidak menjadi beban perusahaan"

# ======================= LAPIS 3 OPS-53 manajemen fasilitas =======================
T = "L3-OPS-53"; F = "L3.OPS53"
KD = "OPS-53"
TB = "pekerjaan tambahan"
R(T, f"{F}.JASA", 3, "Anggota lingkup layanan", "Service scope members", "daftar", "DIMENSI", "TEKS", dim="p", masuk=f"{E}.JASA", langkah="OP-E1.1",
  cat=f"kebersihan; keamanan; mekanikal elektrikal; taman; pest control; {TB}")
R(T, f"{F}.PERAN", 2, "Anggota peran tim lokasi", "Site team role members", "daftar", "DIMENSI", "TEKS", dim="r", masuk=f"{E}.PERAN", langkah="OP-E2.1",
  cat="petugas kebersihan; petugas keamanan; teknisi mekanikal elektrikal; petugas taman dan pest control")
R(T, f"{F}.PERALATAN", 2, "Anggota peralatan lokasi", "Site equipment members", "daftar", "DIMENSI", "TEKS", dim="s", masuk=f"{E}.SUMBER_DAYA", langkah="OP-E3.4",
  cat="mesin poles dan peralatan kebersihan; genset portabel dan peralatan teknik; kendaraan operasional lokasi")
R(T, f"{F}.BAHAN", 5, "Anggota material", "Material members", "daftar", "DIMENSI", "TEKS", dim="m", masuk=f"{E}.BAHAN", langkah="OP-E3.2",
  cat="bahan kimia kebersihan; material dan suku cadang")
R(T, f"{F}.KANAL", 3, "Anggota lokasi", "Site members", "daftar", "DIMENSI", "TEKS", dim="c", masuk=f"{E}.KANAL", langkah="OP-E1.1",
  cat="lokasi gedung perkantoran; lokasi pabrik; lokasi kawasan komersial")

# --- lingkup, kontrak, tarif ---
R(T, f"{F}.LUAS_DILAYANI", 3, "Luas area dilayani", "Area served", "m²", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E1.1", src="Lingkup kerja per lokasi", cat="Diisi untuk lingkup kontrak bulanan; kosong untuk pekerjaan tambahan")
R(T, f"{F}.ASET_DILAYANI", 3, "Jumlah aset dilayani", "Assets served", "aset", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E1.1", src="Daftar aset lokasi")
R(T, f"{F}.JAM_OPERASI_LOKASI", 2, "Jam operasi lokasi per hari", "Site operating hours per day", "jam/hari", "ASUMSI", "TARIF", dim="p", langkah="OP-E1.1", src="Lingkup kerja per lokasi")
R(T, f"{F}.ORDER_TAMBAHAN", 3, "Order pekerjaan tambahan masuk", "Extra work orders received", "order", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E4.1", src="Register order kerja", cat="Diisi hanya untuk lingkup pekerjaan tambahan")
R(T, f"{F}.VOL_LAYANAN", 3, "Volume layanan", "Service volume", "unit", "RUMUS", "KUANTITAS", f"{F}.LUAS_DILAYANI[p,c] + {F}.ORDER_TAMBAHAN[p,c]", dim="p,c", masuk=f"{E}.PERMINTAAN[p,c]", langkah="OP-E1.1; OP-E4.1",
  cat="Area dilayani per bulan untuk kontrak, jumlah order untuk pekerjaan tambahan")
R(T, f"{F}.BIAYA_DASAR_UNIT", 3, "Biaya dasar per satuan lingkup", "Base cost per scope unit", "Rp/unit", "ASUMSI", "TARIF", dim="p,c", ue="ctr", langkah="OP-E1.2", src="Perhitungan nilai kontrak", cat="Biaya orang dan material per satuan lingkup sebelum markup")
R(T, f"{F}.MARKUP_KONTRAK", 3, "Markup kontrak atau tarif tambahan", "Contract markup", "%", "ASUMSI", "TARIF", dim="p,c", langkah="OP-E1.2; OP-E1.5", src="Kontrak per lokasi")
R(T, f"{F}.HARGA_UNIT", 3, "Tarif per satuan lingkup", "Rate per scope unit", "Rp/unit", "RUMUS", "TARIF", f"{F}.BIAYA_DASAR_UNIT[p,c] * (L1.0.SATU + {F}.MARKUP_KONTRAK[p,c])", dim="p,c", masuk=f"{E}.HARGA[p,c]", langkah="OP-E1.2; OP-E1.5")
R(T, f"{F}.NILAI_KONTRAK", 3, "Nilai kontrak bulanan", "Monthly contract value", "Rp", "RUMUS", "MEMO", f"{F}.LUAS_DILAYANI[p,c] * {F}.HARGA_UNIT[p,c]", dim="p,c", ue="ctr", langkah="OP-E1.5", fsli="Analisis")

# --- tim, jam, produktivitas ---
R(T, f"{F}.PRODUKTIVITAS_M2", 2, "Produktivitas m² per orang per shift", "Area per person per shift", "m²/orang", "ASUMSI", "TARIF", dim="p,r", ue="prod", langkah="OP-E1.1", src="Standar produktivitas kerja",
  cat="Isi hanya pasangan lingkup dan peran yang relevan; kosong berarti tidak ada jam")
R(T, f"{F}.JAM_TEKNISI_ORDER", 2, "Jam teknisi per order tambahan", "Technician hours per extra order", "jam/order", "ASUMSI", "TARIF", dim="p,r", langkah="OP-E4.4", src="Laporan order kerja", cat="Diisi hanya untuk pekerjaan tambahan")
R(T, f"{F}.JAM_UNIT_LOKASI", 2, "Jam orang per satuan lingkup", "Labour hours per scope unit", "jam/unit", "RUMUS", "TARIF",
  f"JIKA(KOSONG({F}.PRODUKTIVITAS_M2[p,r]), L1.0.NOL, {F}.JAM_OPERASI_LOKASI[p] * L1.1.HARI_KERJA / {F}.PRODUKTIVITAS_M2[p,r]) + {F}.JAM_TEKNISI_ORDER[p,r]",
  dim="p,r", masuk=f"{E}.JAM_UNIT[p,r]", langkah="OP-E1.1; OP-E4.4", cat="Headcount kebutuhan = luas ÷ produktivitas; jam = headcount × jam operasi × hari kerja")
R(T, f"{F}.JAM_RENCANA_LOKASI", 2, "Jam orang rencana per lokasi", "Planned labour hours per site", "jam", "RUMUS", "KUANTITAS", f"JUMLAH_p({E}.JAM_ORANG_P[p] * {E}.VOL_JUAL_BP[p,c] / {E}.VOL_JUAL_P[p])", dim="c", langkah="OP-E2.1")
R(T, f"{F}.JAM_POS_KOSONG", 2, "Jam pos kosong", "Vacant post hours", "jam", "ASUMSI", "KUANTITAS", dim="p,c", ue="ot", langkah="OP-E2.4", src="Absensi dan checkpoint")
R(T, f"{F}.POTONGAN_PER_JAM", 3, "Potongan KPI per jam pos kosong", "KPI deduction per vacant hour", "Rp/jam", "ASUMSI", "TARIF", dim="p,c", langkah="OP-E2.4", src="Kontrak per lokasi")
R(T, f"{F}.JAM_LEMBUR_LOKASI", 2, "Jam lembur", "Overtime hours", "jam", "ASUMSI", "KUANTITAS", dim="r", masuk=f"{E}.JAM_LEMBUR[r]", ue="ot", langkah="OP-E2.4", src="Absensi dan lembur", cat="Lembur menambah biaya lewat persentase lembur di lapis umum")
R(T, f"{F}.JAM_ORANG_AKTUAL", 2, "Jam orang aktual per lokasi", "Actual labour hours per site", "jam", "AKTUAL", "KUANTITAS", dim="c", langkah="OP-E2.2; OP-E2.5", src="Absensi dan checkpoint per lokasi")
R(T, f"{F}.CEK_JAM_LOKASI", 16, "Cek jam rencana terhadap jam aktual per lokasi", "Planned vs actual site hours check", "jam", "CEK", "MEMO", f"{F}.JAM_RENCANA_LOKASI[c] - {F}.JAM_ORANG_AKTUAL[c]", dim="c", langkah="OP-E2.5", cat="Hanya bulan AKTUAL")

# --- KPI dan potongan ---
R(T, f"{F}.POTONGAN_KPI_RP", 3, "Potongan KPI", "KPI deduction", "Rp", "RUMUS", "SUBTOTAL", f"{F}.JAM_POS_KOSONG[p,c] * {F}.POTONGAN_PER_JAM[p,c]", dim="p,c", langkah="OP-E5.4", fsli="Analisis", cat="Nilai potongan hanya perantara; menjadi persen potongan engine, dan pembukuan di baris potongan SLA engine")
R(T, f"{F}.POTONGAN_KPI_PCT", 3, "Potongan KPI terhadap nilai kontrak", "KPI deduction ratio", "%", "RUMUS", "TARIF", f"{F}.POTONGAN_KPI_RP[p,c] / ({E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c])", dim="p,c", masuk=f"{E}.POTONGAN_SLA_PCT[p,c]", ue="pen", langkah="OP-E5.4")

# --- PPM, material, subkon, peralatan ---
R(T, f"{F}.TUGAS_PER_ASET", 3, "Tugas pemeliharaan terjadwal per aset", "Scheduled tasks per asset", "tugas/aset", "ASUMSI", "TARIF", dim="p", langkah="OP-E3.1", src="Jadwal pemeliharaan")
R(T, f"{F}.TUGAS_TERJADWAL", 3, "Tugas terjadwal", "Scheduled tasks", "tugas", "RUMUS", "KUANTITAS", f"{F}.ASET_DILAYANI[p,c] * {F}.TUGAS_PER_ASET[p]", dim="p,c", langkah="OP-E3.1")
R(T, f"{F}.PPM_SELESAI_AKTUAL", 3, "Tugas pemeliharaan selesai", "Completed maintenance tasks", "tugas", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E3.3", src="Laporan pemeliharaan terencana")
R(T, f"{F}.KEPATUHAN_PPM", 3, "Kepatuhan pemeliharaan terencana", "Planned maintenance compliance", "%", "RUMUS", "TARIF", f"{F}.PPM_SELESAI_AKTUAL[p,c] / {F}.TUGAS_TERJADWAL[p,c]", dim="p,c", langkah="OP-E3.3")
R(T, f"{F}.CEK_PPM", 16, "Cek tugas terjadwal terhadap yang selesai", "Scheduled vs completed tasks check", "tugas", "CEK", "MEMO", f"{F}.TUGAS_TERJADWAL[p,c] - {F}.PPM_SELESAI_AKTUAL[p,c]", dim="p,c", langkah="OP-E3.3", cat="Selisih berarti pemeliharaan tertunda dan berisiko potongan KPI")
R(T, f"{F}.MATERIAL_UNIT", 5, "Material per satuan lingkup", "Material per scope unit", "satuan/unit", "ASUMSI", "TARIF", dim="p,m", masuk=f"{E}.RESEP[p,m]", ue="mat", langkah="OP-E3.2; OP-E4.4", src="Pemakaian material per lokasi")
R(T, f"{F}.BIAYA_SUBKON_UNIT", 6, "Biaya subkontraktor per satuan lingkup", "Subcontractor cost per scope unit", "Rp/unit", "ASUMSI", "TARIF", dim="p", masuk=f"{E}.SUBKON_UNIT[p]", ue="sub", langkah="OP-E4.4", src="Tagihan subkontraktor")
R(T, f"{F}.JAM_ALAT_LINGKUP", 2, "Jam peralatan per satuan lingkup", "Equipment hours per scope unit", "jam/unit", "ASUMSI", "TARIF", dim="p,s", masuk=f"{E}.JAM_ALAT_UNIT[p,s]", ue="dep", langkah="OP-E3.4", src="Log pemakaian peralatan")
R(T, f"{F}.PENY_LOKASI", 6, "Penyusutan peralatan per lokasi", "Equipment depreciation per site", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.ALOKASI[g=penyusutan peralatan layanan,p] * {E}.VOL_JUAL_BP[p,c] / {E}.VOL_JUAL_P[p])", dim="c", ue="dep", langkah="OP-E3.4", fsli="Analisis")
R(T, f"{F}.MATERIAL_PER_M2", 5, "Material per m² per bulan", "Material per m² per month", "Rp/m²", "RUMUS", "TARIF", f"JUMLAH_p(JUMLAH_m({E}.BIAYA_BAHAN[p,m])) / JUMLAH_p(JUMLAH_c({F}.LUAS_DILAYANI[p,c]))", ue="mat", langkah="OP-E3.2")

# --- pekerjaan tambahan dan kebocoran ---
R(T, f"{F}.ORDER_TAK_TAGIH", 3, "Order tambahan selesai tanpa tagihan", "Extra orders without billing", "order", "ASUMSI", "KUANTITAS", dim="p,c", masuk=f"{E}.VOL_TAK_TAGIH[p,c]", ue="leak", langkah="OP-E4.5", src="Register order kerja")
R(T, f"{F}.BIAYA_TAK_TAGIH", 6, "Biaya order tambahan tanpa tagihan", "Cost of unbilled extra orders", "Rp", "RUMUS", "MEMO", f"{F}.ORDER_TAK_TAGIH[p=pekerjaan tambahan,c] * {E}.BIAYA_UNIT[p=pekerjaan tambahan]", dim="c", ue="leak", langkah="OP-E4.5", fsli="Analisis")
R(T, f"{F}.MARGIN_TAMBAHAN", 6, "Margin per order tambahan", "Margin per extra order", "Rp/order", "RUMUS", "TARIF", f"{E}.MARGIN_UNIT[p=pekerjaan tambahan]", ue="add", langkah="OP-E4.3")
R(T, f"{F}.ORDER_SELESAI_AKTUAL", 3, "Order tambahan selesai", "Completed extra orders", "order", "AKTUAL", "KUANTITAS", dim="c", langkah="OP-E4.4", src="Register order kerja")
R(T, f"{F}.CEK_ORDER_TAMBAHAN", 16, "Cek order selesai terhadap order ditagih dan tidak ditagih", "Extra order billing check", "order", "CEK", "MEMO",
  f"{F}.ORDER_SELESAI_AKTUAL[c] - ({E}.VOL_JUAL_BP[p=pekerjaan tambahan,c] + {E}.VOL_TAK_TAGIH[p=pekerjaan tambahan,c])", dim="c", tie="T2", langkah="OP-E4.4; OP-E4.5", cat="Hanya bulan AKTUAL; selisih berarti kebocoran tagihan yang belum dimodelkan")

# --- margin per lokasi ---
R(T, f"{F}.PDPT_LOKASI", 3, "Pendapatan per lokasi", "Revenue per site", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.PDPT_NETO[p,c])", dim="c", ue="rev", langkah="OP-E6.1", fsli="Analisis")
R(T, f"{F}.BIAYA_ORANG_LOKASI", 9, "Biaya orang per lokasi", "Labour cost per site", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.UPAH_PRODUK[p] * {E}.VOL_JUAL_BP[p,c] / {E}.VOL_JUAL_P[p])", dim="c", ue="ppl", langkah="OP-E2.5", fsli="Analisis")
R(T, f"{F}.BIAYA_LOKASI", 6, "Biaya langsung per lokasi", "Direct cost per site", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.BIAYA_LAYANAN[p] * {E}.VOL_JUAL_BP[p,c] / {E}.VOL_JUAL_P[p])", dim="c", ue="cost", langkah="OP-E6.3", fsli="Analisis")
R(T, f"{F}.MARGIN_LOKASI", 6, "Margin per lokasi", "Margin per site", "Rp", "RUMUS", "MEMO", f"{F}.PDPT_LOKASI[c] - {F}.BIAYA_LOKASI[c]", dim="c", ue="m", langkah="OP-E6.3", fsli="Analisis")
R(T, f"{F}.CEK_MARGIN_LOKASI", 16, "Cek jumlah margin lokasi terhadap laba kotor", "Site margin vs gross profit check", "Rp", "CEK", "MEMO", f"JUMLAH_c({F}.MARGIN_LOKASI[c]) - L1.15.LABA_KOTOR", tie="T1", langkah="OP-E6.3",
  cat="Selisih berarti biaya tidak terbebankan ke lokasi, yaitu tenaga menganggur, kapasitas menganggur, dan varians")
R(T, f"{F}.STOK_MATERIAL_AKTUAL", 5, "Stok material akhir menurut kartu", "Closing material stock per card", "satuan", "AKTUAL", "KUANTITAS", dim="m", langkah="OP-E3.2", src="Kartu stok material lokasi")
R(T, f"{F}.CEK_MATERIAL", 16, "Cek pemakaian material terhadap mutasi stok", "Material roll-forward check", "satuan", "CEK", "MEMO",
  f"{E}.PAKAI_M[m] - (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {F}.STOK_MATERIAL_AKTUAL[m])", dim="m", tie="T3", langkah="OP-E3.2", cat="Hanya bulan AKTUAL")

# --- peta FSLI ---
R(T, f"{F}.PDPT_KONTRAK", 15, "Pendapatan usaha jasa manajemen fasilitas", "Facility contract revenue", "Rp", "RUMUS", "MEMO",
  f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c])) - JUMLAH_c({E}.PDPT_NETO[p=pekerjaan tambahan,c])", fref="F1", langkah="OP-E1.5; OP-E6.1", fsli="Pendapatan usaha – jasa manajemen fasilitas (kontrak)")
R(T, f"{F}.PDPT_TAMBAHAN", 15, "Pendapatan usaha pekerjaan tambahan", "Extra work revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_c({E}.PDPT_NETO[p=pekerjaan tambahan,c])", fref="F2", langkah="OP-E4.3; OP-E6.1", fsli="Pendapatan usaha – pekerjaan tambahan")
R(T, f"{F}.BEBAN_TIM_LOKASI", 15, "Beban pokok gaji dan tunjangan tim lokasi", "Site team payroll cost", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.UPAH_PRODUK[p])", fref="F3", langkah="OP-E2.5", fsli="Beban pokok pendapatan – gaji dan tunjangan tim lokasi")
R(T, f"{F}.BEBAN_MATERIAL", 15, "Beban pokok material dan bahan kimia", "Material and chemicals cost", "Rp", "RUMUS", "MEMO", f"JUMLAH_p(JUMLAH_m({E}.BIAYA_BAHAN[p,m]))", fref="F4", langkah="OP-E3.2", fsli="Beban pokok pendapatan – material dan bahan kimia")
R(T, f"{F}.BEBAN_SUBKON", 15, "Beban pokok subkontraktor", "Subcontractor cost", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.BIAYA_SUBKON[p])", fref="F5", langkah="OP-E4.4", fsli="Beban pokok pendapatan – subkontraktor")
R(T, f"{F}.BEBAN_PENY_PERALATAN", 15, "Beban pokok penyusutan peralatan", "Equipment depreciation cost", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.ALOKASI[g=penyusutan peralatan layanan,p])", fref="F6", langkah="OP-E3.4", fsli="Beban pokok pendapatan – penyusutan peralatan")
R(T, f"{F}.PERS_MATERIAL", 15, "Persediaan material di lokasi", "Site material inventory", "Rp", "RUMUS", "MEMO", f"JUMLAH_m({E}.SALDO_BAHAN[m])", fref="F7", langkah="OP-E3.2", fsli="Persediaan material di lokasi")
R(T, f"{F}.PIUTANG_FM", 15, "Piutang usaha jasa manajemen fasilitas", "Facility trade receivables", "Rp", "RUMUS", "MEMO", "JUMLAH_c(L1.14.PIUTANG[c])", fref="F8", langkah="OP-E6.1; OP-E6.2", fsli="Piutang usaha")

NONKEU[(KD, "OP-E5.1")] = "Skor KPI per indikator adalah penilaian mutu; nilai uangnya hanya lewat potongan KPI (OP-E5.4)"
CATATAN[(KD, "OP-E4.1")] = "Waktu respons tidak dimodelkan sebagai baris; hanya jumlah order masuk"
CATATAN[(KD, "OP-E1.1")] = "Headcount kebutuhan dihitung di engine dari jam dibutuhkan (kebutuhan headcount per peran)"

# ======================= LAPIS 3 OPS-54 inspeksi dan pengujian =======================
T = "L3-OPS-54"; F = "L3.OPS54"
KD = "OPS-54"
R(T, f"{F}.JASA", 3, "Anggota lini jasa inspeksi", "Inspection service line members", "daftar", "DIMENSI", "TEKS", dim="p", masuk=f"{E}.JASA", langkah="OP-E1.1",
  cat="survei kargo; inspeksi teknis dan riksa uji keselamatan kerja; pengujian tanpa rusak; sertifikasi sistem")
R(T, f"{F}.PERAN", 2, "Anggota peran inspektur", "Inspector role members", "daftar", "DIMENSI", "TEKS", dim="r", masuk=f"{E}.PERAN", langkah="OP-E2.1",
  cat="inspektur lapangan; penyusun laporan dan reviewer")
R(T, f"{F}.ALAT_UJI", 2, "Anggota peralatan uji", "Test equipment members", "daftar", "DIMENSI", "TEKS", dim="s", masuk=f"{E}.SUMBER_DAYA", langkah="OP-E3.5",
  cat="alat ultrasonik; kalibrator; alat ukur lapangan")
R(T, f"{F}.BAHAN", 5, "Anggota bahan habis pakai uji", "Test consumable members", "daftar", "DIMENSI", "TEKS", dim="m", masuk=f"{E}.BAHAN", langkah="OP-E3.5",
  cat="bahan habis pakai pengujian")
R(T, f"{F}.KANAL", 3, "Anggota jenis penugasan", "Assignment type members", "daftar", "DIMENSI", "TEKS", dim="c", masuk=f"{E}.KANAL", langkah="OP-E1.1",
  cat="kontrak kerangka; penugasan sekali jalan")

# --- penugasan dan kapasitas ---
R(T, f"{F}.PENUGASAN", 3, "Penugasan diterima", "Assignments received", "penugasan", "ASUMSI", "KUANTITAS", dim="p,c", langkah="OP-E1.1", src="Register penugasan")
R(T, f"{F}.HARI_PER_PENUGASAN", 3, "Hari-inspektur per penugasan", "Inspector-days per assignment", "hari/penugasan", "ASUMSI", "TARIF", dim="p", langkah="OP-E1.2", src="Penawaran penugasan")
R(T, f"{F}.VOL_HARI", 3, "Volume hari-inspektur", "Inspector-day volume", "hari", "RUMUS", "KUANTITAS", f"{F}.PENUGASAN[p,c] * {F}.HARI_PER_PENUGASAN[p]", dim="p,c", masuk=f"{E}.PERMINTAAN[p,c]", langkah="OP-E1.1; OP-E1.2")
R(T, f"{F}.PENUGASAN_TOLAK", 3, "Penugasan ditolak karena inspektur tidak tersedia", "Assignments turned away for capacity", "penugasan", "ASUMSI", "KUANTITAS", dim="p,c", ue="cap", langkah="OP-E1.4", src="Catatan penolakan penugasan")
R(T, f"{F}.HARI_TOLAK", 3, "Hari-inspektur ditolak", "Inspector-days turned away", "hari", "RUMUS", "KUANTITAS", f"{F}.PENUGASAN_TOLAK[p,c] * {F}.HARI_PER_PENUGASAN[p]", dim="p,c", masuk=f"{E}.TOLAK_UNIT[p,c]", langkah="OP-E1.4")
R(T, f"{F}.NILAI_TOLAK", 3, "Nilai penugasan ditolak", "Value of assignments turned away", "Rp", "RUMUS", "MEMO", f"{F}.HARI_TOLAK[p,c] * {E}.HARGA_BP[p,c]", dim="p,c", ue="cap", langkah="OP-E1.4", fsli="Analisis",
  cat="Pendapatan hilang karena kapasitas inspektur; tidak terlihat di laporan keuangan")

# --- tarif ---
R(T, f"{F}.TARIF_HARI", 3, "Tarif per hari-inspektur", "Rate per inspector-day", "Rp/hari", "ASUMSI", "TARIF", dim="p,c", langkah="OP-E1.2; OP-E1.5", src="Penawaran dan kontrak")
R(T, f"{F}.JAM_TUNGGU_TAGIH", 3, "Jam tunggu tertagih per hari", "Billable waiting hours per day", "jam/hari", "ASUMSI", "TARIF", dim="p", ue="wait", langkah="OP-E3.3", src="Lembar kerja inspektur")
R(T, f"{F}.TARIF_TUNGGU_JAM", 3, "Tarif tunggu per jam", "Waiting rate per hour", "Rp/jam", "ASUMSI", "TARIF", dim="p,c", ue="wait", langkah="OP-E1.5", src="Kontrak")
R(T, f"{F}.HARGA_EFEKTIF", 3, "Harga per hari-inspektur termasuk tunggu tertagih", "Rate per day including billable waiting", "Rp/hari", "RUMUS", "TARIF",
  f"{F}.TARIF_HARI[p,c] + {F}.JAM_TUNGGU_TAGIH[p] * {F}.TARIF_TUNGGU_JAM[p,c]", dim="p,c", masuk=f"{E}.HARGA[p,c]", ue="rate", langkah="OP-E1.2; OP-E1.5")
R(T, f"{F}.POTONGAN_SLA_L3", 3, "Potongan tarif karena keterlambatan laporan", "Rate deduction for late reports", "%", "ASUMSI", "TARIF", dim="p,c", masuk=f"{E}.POTONGAN_SLA_PCT[p,c]", langkah="OP-E5.1", src="Kontrak")

# --- jam orang ---
R(T, f"{F}.JAM_LAPANGAN_HARI", 2, "Jam lapangan per hari-inspektur", "Field hours per inspector-day", "jam/hari", "ASUMSI", "TARIF", dim="p,r", langkah="OP-E3.1", src="Lembar kerja inspektur", cat="Isi hanya peran yang bekerja di lapangan")
R(T, f"{F}.JAM_PENYUSUNAN", 2, "Jam penyusunan laporan per penugasan", "Report drafting hours per assignment", "jam/penugasan", "ASUMSI", "TARIF", dim="p,r", langkah="OP-E4.1", src="Lembar kerja inspektur")
R(T, f"{F}.JAM_REVIEW", 2, "Jam review laporan per penugasan", "Report review hours per assignment", "jam/penugasan", "ASUMSI", "TARIF", dim="p,r", langkah="OP-E4.2", src="Lembar kerja reviewer")
R(T, f"{F}.JAM_UNIT_INSPEKSI", 2, "Jam orang per hari-inspektur", "Labour hours per inspector-day", "jam/hari", "RUMUS", "TARIF",
  f"{F}.JAM_LAPANGAN_HARI[p,r] + ({F}.JAM_PENYUSUNAN[p,r] + {F}.JAM_REVIEW[p,r]) / {F}.HARI_PER_PENUGASAN[p]", dim="p,r", masuk=f"{E}.JAM_UNIT[p,r]", langkah="OP-E3.1; OP-E4.1; OP-E4.2")
R(T, f"{F}.JAM_REVISI", 2, "Jam revisi per laporan", "Revision hours per report", "jam/penugasan", "ASUMSI", "TARIF", dim="p", ue="rev", langkah="OP-E4.4", src="Catatan revisi laporan")
R(T, f"{F}.REVISI_PCT", 2, "Porsi revisi terhadap jam penyusunan dan review", "Revision share of drafting and review", "%", "RUMUS", "TARIF",
  f"{F}.JAM_REVISI[p] / (JUMLAH_r({F}.JAM_PENYUSUNAN[p,r]) + JUMLAH_r({F}.JAM_REVIEW[p,r]))", dim="p", masuk=f"{E}.ULANG_PCT[p]", ue="rev", langkah="OP-E4.4")
R(T, f"{F}.PORSI_PERJALANAN", 2, "Porsi hari perjalanan terhadap hari tugas", "Travel day share of assignment days", "%", "ASUMSI", "TARIF", dim="p", ue="trv", langkah="OP-E2.3", src="Surat tugas dan jadwal perjalanan")
R(T, f"{F}.TUNGGU_TAK_TAGIH_PCT", 2, "Porsi jam tunggu tidak tertagih", "Non-billable waiting share", "%", "ASUMSI", "TARIF", dim="p", ue="wait", langkah="OP-E3.3", src="Lembar kerja inspektur")
R(T, f"{F}.TUNGGU_TOTAL_PCT", 2, "Porsi jam perjalanan dan tunggu tidak tertagih", "Travel and unbilled waiting share", "%", "RUMUS", "TARIF",
  f"{F}.PORSI_PERJALANAN[p] + {F}.TUNGGU_TAK_TAGIH_PCT[p]", dim="p", masuk=f"{E}.TUNGGU_PCT[p]", ue="trv", langkah="OP-E2.3; OP-E3.3")
R(T, f"{F}.UTIL_INSPEKTUR", 2, "Utilisasi tertagih inspektur", "Inspector billable utilisation", "%", "RUMUS", "TARIF", f"{E}.UTIL_TAGIH[r]", dim="r", ue="util", langkah="OP-E6.2")
R(T, f"{F}.JAM_TERSEDIA_AKTUAL", 2, "Jam tersedia dibayar menurut rekap HR", "Paid available hours per HR recap", "jam", "AKTUAL", "KUANTITAS", dim="r", langkah="OP-E6.1", src="Rekap HR")
R(T, f"{F}.CEK_JAM_TUTUP", 16, "Cek jam tertagih dan tidak tertagih terhadap jam tersedia", "Hour closure check", "jam", "CEK", "MEMO",
  f"{E}.JAM_TERTAGIH[r] + {E}.JAM_NONTAGIH[r] + {E}.JAM_BENCH[r] - {F}.JAM_TERSEDIA_AKTUAL[r]", dim="r", tie="T2", langkah="OP-E6.2", cat="Hanya bulan AKTUAL; selisih berarti jam tidak tercatat")

# --- perjalanan dinas, alat, bahan ---
R(T, f"{F}.BIAYA_DINAS_HARI", 6, "Biaya perjalanan dinas per hari-inspektur", "Travel cost per inspector-day", "Rp/hari", "ASUMSI", "TARIF", dim="p", sifat="VAR", masuk=f"{E}.TARIF_DINAS[p]", ue="exp", langkah="OP-E2.2", src="Bukti tiket, hotel, uang harian")
R(T, f"{F}.DINAS_PER_HARI", 6, "Satuan dinas per hari-inspektur", "Travel units per inspector-day", "satuan/hari", "ASUMSI", "TARIF", dim="p", masuk=f"{E}.DINAS_UNIT[p]", ue="exp", langkah="OP-E2.2", src="Surat tugas")
R(T, f"{F}.DINAS_TAGIH_PCT", 6, "Porsi biaya dinas ditagihkan", "Share of travel billed", "%", "ASUMSI", "TARIF", dim="p", masuk=f"{E}.TAGIH_DINAS_PCT[p]", ue="exp", langkah="OP-E5.3", src="Kontrak")
R(T, f"{F}.PERJALANAN_TAK_TAGIH", 6, "Perjalanan tidak tertagih", "Unbilled travel", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.BIAYA_DINAS[p] - {E}.PDPT_TAGIH_DINAS[p])", ue="exp", langkah="OP-E5.3", fsli="Analisis")
R(T, f"{F}.HARI_ALAT", 6, "Jam peralatan uji per hari-inspektur", "Test equipment hours per inspector-day", "jam/unit", "ASUMSI", "TARIF", dim="p,s", masuk=f"{E}.JAM_ALAT_UNIT[p,s]", ue="eq", langkah="OP-E3.5", src="Log pemakaian alat uji")
R(T, f"{F}.BAHAN_HARI", 5, "Bahan habis pakai per hari-inspektur", "Consumables per inspector-day", "satuan/unit", "ASUMSI", "TARIF", dim="p,m", masuk=f"{E}.RESEP[p,m]", ue="eq", langkah="OP-E3.5", src="Pemakaian bahan uji")
R(T, f"{F}.ALAT_PER_HARI", 6, "Biaya alat dan bahan per hari-inspektur", "Equipment and consumables cost per day", "Rp", "RUMUS", "MEMO",
  f"JUMLAH_p({E}.ALOKASI[g=penyusutan peralatan layanan,p] + JUMLAH_m({E}.BIAYA_BAHAN[p,m])) / JUMLAH_p(JUMLAH_c({E}.VOL_JUAL_BP[p,c]))", ue="eq", langkah="OP-E3.5", fsli="Analisis")

# --- margin ---
R(T, f"{F}.BIAYA_HARI_TAGIH", 6, "Biaya orang per hari-inspektur tertagih", "Labour cost per billed day", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.UPAH_PRODUK[p]) / JUMLAH_p(JUMLAH_c({E}.VOL_JUAL_BP[p,c]))", ue="cost", langkah="OP-E6.1", fsli="Analisis")
R(T, f"{F}.MARGIN_HARI", 6, "Margin per hari-inspektur", "Margin per inspector-day", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.MARGIN_UNIT[p] * JUMLAH_c({E}.VOL_JUAL_BP[p,c])) / JUMLAH_p(JUMLAH_c({E}.VOL_JUAL_BP[p,c]))", ue="m", langkah="OP-E6.3", fsli="Analisis")
R(T, f"{F}.RASIO_BIAYA_INSPEKTUR", 6, "Rasio biaya inspektur terhadap pendapatan", "Inspector cost to revenue ratio", "%", "RUMUS", "TARIF", f"{E}.RASIO_BIAYA_SDM", langkah="OP-E6.4")

# --- aktual dan tie ---
R(T, f"{F}.SELESAI_AKTUAL", 3, "Penugasan selesai di lapangan", "Assignments completed in field", "penugasan", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E3.4", src="Register penugasan")
R(T, f"{F}.TERBIT_AKTUAL", 3, "Penugasan dengan laporan terbit", "Assignments with issued report", "penugasan", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E5.1", src="Register laporan")
R(T, f"{F}.TERTUNDA_AKTUAL", 3, "Penugasan dengan laporan tertunda", "Assignments with delayed report", "penugasan", "AKTUAL", "KUANTITAS", dim="p,c", langkah="OP-E5.1", src="Register laporan")
R(T, f"{F}.CEK_LAPORAN", 16, "Cek penugasan selesai terhadap laporan terbit dan tertunda", "Completed vs issued and delayed check", "penugasan", "CEK", "MEMO",
  f"{F}.SELESAI_AKTUAL[p,c] - ({F}.TERBIT_AKTUAL[p,c] + {F}.TERTUNDA_AKTUAL[p,c])", dim="p,c", tie="T1", langkah="OP-E3.4; OP-E5.1", cat="Hanya bulan AKTUAL; laporan tertunda berarti pendapatan belum diakui")
R(T, f"{F}.UM_DIBERIKAN_AKTUAL", 16, "Uang muka dinas diberikan", "Travel advances issued", "Rp", "AKTUAL", "ARUS", langkah="OP-E2.2", fsli="Uang muka dinas", akun="K8_UM_DINAS", src="Bukti pengeluaran kas uang muka")
R(T, f"{F}.UM_PERTANGGUNGJAWAB_AKTUAL", 16, "Uang muka dinas dipertanggungjawabkan", "Travel advances settled", "Rp", "AKTUAL", "ARUS", langkah="OP-E5.3", fsli="Uang muka dinas", akun="K8_UM_DINAS", src="Laporan pertanggungjawaban dinas",
  cat="Dicatat sebagai arus bernilai positif dan dikurangkan pada cek")
R(T, f"{F}.CEK_UM_DINAS", 16, "Cek mutasi uang muka dinas terhadap saldo model", "Travel advance movement check", "Rp", "CEK", "MEMO",
  f"({F}.UM_DIBERIKAN_AKTUAL - {F}.UM_PERTANGGUNGJAWAB_AKTUAL) - ({E}.UM_DINAS - AWAL({E}.UM_DINAS))", tie="T3", langkah="OP-E2.2; OP-E5.3", cat="Hanya bulan AKTUAL; selisih berarti uang muka belum dipertanggungjawabkan")

# --- peta FSLI ---
R(T, f"{F}.PDPT_INSPEKSI", 15, "Pendapatan usaha jasa inspeksi dan pengujian", "Inspection and testing revenue", "Rp", "RUMUS", "MEMO",
  f"JUMLAH_p(JUMLAH_c({E}.PDPT_NETO[p,c])) + JUMLAH_p({E}.PDPT_TAGIH_DINAS[p])", fref="F1", langkah="OP-E5.1; OP-E5.2", fsli="Pendapatan usaha – jasa inspeksi dan pengujian")
R(T, f"{F}.BEBAN_INSPEKTUR", 15, "Beban pokok gaji dan tunjangan inspektur", "Inspector payroll cost", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.UPAH_PRODUK[p])", fref="F2", langkah="OP-E6.1", fsli="Beban pokok pendapatan – gaji dan tunjangan inspektur")
R(T, f"{F}.BEBAN_DINAS", 15, "Beban pokok perjalanan dinas", "Travel cost of revenue", "Rp", "RUMUS", "MEMO", f"JUMLAH_p({E}.BIAYA_DINAS[p])", fref="F3", langkah="OP-E2.2; OP-E5.3", fsli="Beban pokok pendapatan – perjalanan dinas")
R(T, f"{F}.BEBAN_ALAT_BAHAN", 15, "Beban pokok bahan dan penyusutan peralatan uji", "Test equipment and consumables cost", "Rp", "RUMUS", "MEMO",
  f"JUMLAH_p(JUMLAH_m({E}.BIAYA_BAHAN[p,m])) + JUMLAH_p({E}.ALOKASI[g=penyusutan peralatan layanan,p])", fref="F4", langkah="OP-E3.5", fsli="Beban pokok pendapatan – bahan dan penyusutan peralatan uji")
R(T, f"{F}.PIUTANG_INSPEKSI", 15, "Piutang usaha jasa inspeksi dan pengujian", "Inspection trade receivables", "Rp", "RUMUS", "MEMO", "JUMLAH_c(L1.14.PIUTANG[c])", fref="F5", langkah="OP-E5.2", fsli="Piutang usaha")
R(T, f"{F}.SALDO_UM_DINAS", 15, "Uang muka dinas", "Travel advances", "Rp", "RUMUS", "MEMO", f"{E}.UM_DINAS", fref="F6", langkah="OP-E2.2", fsli="Uang muka dinas")

NONKEU[(KD, "OP-E3.1")] = "Jam mulai menentukan jam tunggu; dampak uangnya masuk lewat jam tunggu tertagih dan tidak tertagih (OP-E3.3)"

# ======================= keluaran =======================
def tulis(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)

for tab, rows in ROWS.items():
    tulis(os.path.join(BP, f"registry-{tab}.csv"), KOL, rows)
    print(tab, len(rows))
tulis(os.path.join(BP, "akun-tambahan-K8.csv"), ["kunci", "nama", "lapis", "jenis"], list(BARU.values()))
print("akun baru", len(BARU))

# ======================= PETA =======================
NAMA_BAGIAN = {0: "antarmuka", 2: "kapasitas", 3: "volume, harga, dan pendapatan", 4: "biaya dan pool", 5: "bahan dan pemakaian",
               6: "biaya layanan dan margin", 9: "SDM dan upah", 11: "aset tetap", 14: "modal kerja", 15: "laporan", 16: "cek dan rekonsiliasi"}
IDX = {r["id"]: r for rows in ROWS.values() for r in rows}
for _r in csv.DictReader(open(os.path.join(BP, "registry-L1.csv"), encoding="utf-8")):
    IDX.setdefault(_r["id"], _r)
for kode, tab in [("OPS-50", "L3-OPS-50"), ("OPS-52", "L3-OPS-52"), ("OPS-53", "L3-OPS-53"), ("OPS-54", "L3-OPS-54")]:
    ref_rows = {}
    for r in ROWS[tab]:
        for tok in re.findall(r"OP-E\d+\.\d+", r["langkah"]): ref_rows.setdefault(tok, []).append(r["id"])
        for n in [x.strip() for x in r["ue_node"].split(";") if x.strip()]: ref_rows.setdefault("ue:" + n, []).append(r["id"])
        for f in [x.strip() for x in r["fsli_ref"].split(";") if x.strip()]: ref_rows.setdefault(f, []).append(r["id"])
    for (k2, ref), ids in EXTRA.items():
        if k2 == kode: ref_rows.setdefault(ref, []).extend(ids)
    inp = list(csv.DictReader(open(os.path.join(PETA_IN, f"PETA-{kode}.csv"), encoding="utf-8")))
    out = []; hit = {"TERPETAKAN": 0, "NONKEUANGAN": 0, "BELUM": 0}
    for r in inp:
        ref = r["langkah"]
        ids = []
        for i in ref_rows.get(ref, []):
            if i not in IDX: raise SystemExit(f"PETA {kode} {ref}: id tidak ada {i}")
            if i not in ids: ids.append(i)
        if ids:
            r["baris_bp"] = "; ".join(ids); r["status"] = "TERPETAKAN"
            bag = IDX[ids[0]]["bagian"]
            r["bagian_bp"] = str(bag); r["nama_bagian"] = NAMA_BAGIAN.get(int(bag), "lainnya")
            r["catatan"] = CATATAN.get((kode, ref), "")
        elif (kode, ref) in NONKEU:
            r["baris_bp"] = ""; r["status"] = "NONKEUANGAN"; r["bagian_bp"] = ""; r["nama_bagian"] = ""; r["catatan"] = NONKEU[(kode, ref)]
        elif (kode, ref) in BELUM:
            r["baris_bp"] = ""; r["status"] = "BELUM"; r["bagian_bp"] = ""; r["nama_bagian"] = ""; r["catatan"] = BELUM[(kode, ref)]
        else:
            raise SystemExit(f"PETA {kode} {ref}: tidak terpetakan dan tidak ada alasan")
        hit[r["status"]] += 1
        out.append(r)
    tulis(os.path.join(PETA_OUT, f"PETA-{kode}.csv"), list(inp[0].keys()), out)
    print("PETA", kode, hit)
