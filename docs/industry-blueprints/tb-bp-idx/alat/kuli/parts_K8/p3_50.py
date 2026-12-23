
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
