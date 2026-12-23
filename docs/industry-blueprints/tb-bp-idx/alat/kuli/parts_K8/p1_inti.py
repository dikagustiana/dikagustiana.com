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
A("K8_UTANG_GAJI", "Utang gaji dan BPJS tenaga jasa", 2, "liabilitas")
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
R(T, f"{E}.UTANG_GAJI", 9, "Utang gaji dan BPJS", "Payroll and BPJS payable", "Rp", "RUMUS", "SALDO", "(L1.9.GAJI_BULANAN[k=LANGSUNG] + L1.9.UPAH_HARIAN[k=LANGSUNG]) * L2.E8.HARI_UTANG_GAJI / L1.1.HARI_KAL", fsli="Utang gaji dan BPJS", akun="K8_UTANG_GAJI")
R(T, f"{E}.BIAYA_LAYANAN", 6, "Biaya layanan per lini jasa", "Service cost by line", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_m(L2.E8.BIAYA_BAHAN[p,m]) + L2.E8.UPAH_PRODUK[p] + L2.E8.BIAYA_DINAS[p] + L2.E8.BIAYA_SUBKON[p] + L2.E8.BIAYA_LAIN[p] + L2.E8.OVH_PRODUK[p]", dim="p", fsli="Biaya layanan")
R(T, f"{E}.BIAYA_KARTU", 6, "Biaya layanan menurut kartu biaya", "Service cost per cost card", "Rp", "AKTUAL", "ARUS", dim="p", fsli="Beban pokok jasa", akun="K8_HPP", src="Kartu biaya layanan")
R(T, f"{E}.BIAYA_GL", 6, "Biaya layanan menurut buku besar", "Service cost per ledger", "Rp", "AKTUAL", "ARUS", fsli="Beban pokok jasa", akun="K8_HPP", src="Neraca saldo")
R(T, f"{E}.VARIANS", 6, "Varians biaya layanan", "Service cost variance", "Rp", "RUMUS", "ARUS", "JIKA(SAMA(L1.1.STATUS, AKTUAL), L2.E8.BIAYA_GL - JUMLAH_p(L2.E8.BIAYA_KARTU[p]), L1.0.NOL)", fsli="Beban pokok – varians", akun="VARIANS")
R(T, f"{E}.VARIANS_P", 6, "Varians per lini jasa", "Variance by service line", "Rp", "RUMUS", "SUBTOTAL", "L2.E8.VARIANS * L2.E8.BIAYA_LAYANAN[p] / JUMLAH_p(L2.E8.BIAYA_LAYANAN[p])", dim="p", fsli="Beban pokok – varians", cat="Lawan varians: biaya per lini berkurang sebesar varians")
R(T, f"{E}.HPP", 6, "Beban pokok jasa per lini jasa", "Cost of services by line", "Rp", "RUMUS", "ARUS", "L2.E8.BIAYA_LAYANAN[p] - L2.E8.VARIANS_P[p]", dim="p", fsli="Beban pokok jasa", akun="K8_HPP", cat="Jasa tidak bersediaan: biaya langsung menjadi beban pada bulan terjadi")
R(T, f"{E}.HPP_VAR", 6, "Bagian variabel beban pokok jasa", "Variable cost of services", "Rp", "RUMUS", "SUBTOTAL", "JUMLAH_m(L2.E8.BIAYA_BAHAN[p,m]) + L2.E8.UPAH_VAR_PRODUK[p] + L2.E8.BIAYA_DINAS[p] + L2.E8.BIAYA_SUBKON[p] + L2.E8.OVH_VAR_PRODUK[p]", dim="p", fsli="Analisis")
R(T, f"{E}.BIAYA_UNIT", 6, "Biaya per unit ditagih", "Cost per billed unit", "Rp/unit", "RUMUS", "TARIF", "L2.E8.BIAYA_LAYANAN[p] / L2.E8.VOL_JUAL_P[p]", dim="p")
R(T, f"{E}.UPAH_UNIT", 6, "Upah langsung per unit ditagih", "Direct labour per billed unit", "Rp/unit", "RUMUS", "TARIF", "L2.E8.UPAH_PRODUK[p] / L2.E8.VOL_JUAL_P[p]", dim="p")
R(T, f"{E}.MARGIN_UNIT", 6, "Margin per unit", "Unit margin", "Rp/unit", "RUMUS", "TARIF", "L2.E8.HARGA_NETO[p] - L2.E8.BIAYA_UNIT[p]", dim="p")
R(T, f"{E}.MARGIN_PCT", 6, "Margin kotor", "Gross margin", "%", "RUMUS", "TARIF", "L2.E8.MARGIN_UNIT[p] / L2.E8.HARGA_NETO[p]", dim="p")
R(T, f"{E}.MARKUP_TENAGA", 6, "Markup atas biaya tenaga", "Markup over labour cost", "%", "RUMUS", "TARIF", "(L2.E8.HARGA_NETO[p] - L2.E8.UPAH_UNIT[p]) / L2.E8.UPAH_UNIT[p]", dim="p")
R(T, f"{E}.RASIO_BIAYA_SDM", 6, "Rasio biaya karyawan terhadap pendapatan", "Employee cost ratio", "%", "RUMUS", "TARIF", "L1.9.BIAYA_SDM[k=LANGSUNG] / JUMLAH_p(JUMLAH_c(L2.E8.PDPT_NETO[p,c]))")
R(T, f"{E}.BIAYA_SDM_GL", 6, "Biaya SDM langsung menurut buku besar", "Direct workforce cost per ledger", "Rp", "AKTUAL", "ARUS", fsli="Gaji dan upah", akun="GAJI_POKOK", src="Neraca saldo")
R(T, f"{E}.CEK_SDM_GL", 6, "Cek biaya SDM langsung model vs buku besar", "Workforce cost vs ledger check", "Rp", "CEK", "MEMO", "L1.9.BIAYA_SDM[k=LANGSUNG] - L2.E8.BIAYA_SDM_GL", cat="Hanya bulan AKTUAL; rekonsiliasi gaji terhadap tagihan")
R(T, f"{E}.CEK_UPAH", 6, "Cek upah langsung habis terbagi", "Direct labour split check", "Rp", "CEK", "MEMO", "L1.9.BIAYA_SDM[k=LANGSUNG] - JUMLAH_p(L2.E8.UPAH_PRODUK[p]) - L2.E8.BENCH")
