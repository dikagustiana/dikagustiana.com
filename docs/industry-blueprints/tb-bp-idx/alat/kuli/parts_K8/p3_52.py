
# ======================= LAPIS 3 OPS-52 alih daya tenaga kerja =======================
T = "L3-OPS-52"; F = "L3.OPS52"
KD = "OPS-52"
PT = "tenaga penempatan tetap"; PG = "tenaga pengganti dan harian"
R(T, f"{F}.JASA", 3, "Anggota lini penempatan", "Placement line members", "daftar", "DIMENSI", "TEKS", dim="p", masuk=f"{E}.JASA", langkah="OP-E1.1",
  cat="satpam; petugas kebersihan; pengemudi; tenaga administrasi; tenaga produksi dan gudang; promotor penjualan")
R(T, f"{F}.PERAN", 2, "Anggota peran tenaga", "Workforce role members", "daftar", "DIMENSI", "TEKS", dim="r", masuk=f"{E}.PERAN", langkah="OP-E3.2",
  cat=f"{PT}; {PG}")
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
R(T, f"{F}.UTANG_GAJI_BPJS", 15, "Utang gaji dan utang BPJS", "Payroll and BPJS payable", "Rp", "RUMUS", "MEMO", f"{E}.UTANG_GAJI", fref="F7", langkah="OP-E4.3", fsli="Utang gaji dan utang BPJS")

# --- aktual dan cek tie ---
R(T, f"{F}.ORANG_BULAN_GAJI_AKTUAL", 16, "Orang-bulan digaji per klien", "Paid person-months per client", "orang-bulan", "AKTUAL", "KUANTITAS", dim="c", langkah="OP-E4.3", src="Daftar gaji per klien")
R(T, f"{F}.CEK_ORANG_BULAN", 16, "Cek orang-bulan ditagih terhadap digaji", "Billed vs paid person-months check", "orang-bulan", "CEK", "MEMO", f"JUMLAH_p({E}.VOL_JUAL_BP[p,c]) - {F}.ORANG_BULAN_GAJI_AKTUAL[c]", dim="c", tie="T1", langkah="OP-E5.1",
  cat="Hanya bulan AKTUAL; selisih berarti orang digaji tapi tidak ditagih atau sebaliknya")
R(T, f"{F}.CEK_FEE", 16, "Cek markup kontrak terhadap markup aktual", "Contract vs actual markup check", "%", "CEK", "MEMO", f"{F}.MARKUP_FEE[p,c] - {E}.MARKUP_TENAGA[p]", dim="p,c", tie="T2", langkah="OP-E5.5")
R(T, f"{F}.CEK_THR", 16, "Cek akrual THR terhadap mutasi saldo", "THR accrual roll-forward check", "Rp", "CEK", "MEMO",
  "L1.9.THR[k=LANGSUNG] - (L1.9.UTANG_THR[k=LANGSUNG] - AWAL(L1.9.UTANG_THR[k=LANGSUNG]) + L1.9.BAYAR_THR[k=LANGSUNG])", tie="T3", langkah="OP-E4.2")

NONKEU[(KD, "OP-E3.1")] = "Jam masuk dan pulang adalah catatan absensi mentah; nilainya masuk lewat jam dibayar dan jam tertagih (OP-E3.2 dan OP-E3.5)"
NONKEU[(KD, "OP-E6.4")] = "Tingkat perpanjangan kontrak adalah rasio pemantauan; dampaknya masuk lewat headcount kontrak bulan berikutnya (OP-E1.1)"
EXTRA[(KD, "OP-E6.2")] = ["L1.9.BAYAR_PESANGON"]
CATATAN[(KD, "OP-E6.2")] = "Realisasi kompensasi diisi di baris pembayaran pesangon lapis umum"
CATATAN[(KD, "OP-E4.1")] = "Pajak penghasilan karyawan dipotong dari gaji dan tidak menjadi beban perusahaan"
