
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
