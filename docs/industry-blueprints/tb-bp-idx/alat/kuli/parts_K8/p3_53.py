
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
R(T, f"{F}.POTONGAN_KPI_RP", 3, "Potongan KPI", "KPI deduction", "Rp", "RUMUS", "SUBTOTAL", f"{F}.JAM_POS_KOSONG[p,c] * {F}.POTONGAN_PER_JAM[p,c]", dim="p,c", langkah="OP-E5.4", fsli="Pendapatan – potongan SLA dan KPI")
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
