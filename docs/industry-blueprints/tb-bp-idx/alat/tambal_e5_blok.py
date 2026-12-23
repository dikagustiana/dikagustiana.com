"""Tambal E5 (idempoten): blok konsesi (T8, T19, T3) dan blok pustaka konten (T16).
Menambah baris ke registry-L2-E5.csv, menyunting rumus ekspor E5 dengan SATU suku tambahan per kunci, dan menulis
akun-tambahan-K17.csv (akun blok). Netral bila tidak diisi: semua ASUMSI baru kosong dan semua pembagi dijaga KOSONG.
Urutan: setelah skrip kuli, sebelum tambal_engine.py. Aman dijalankan sebelum maupun sesudah tambal_engine.py.
Pakai: python3 -I tambal_e5_blok.py <folder bp>

Keputusan rancangan (tertulis di sini karena registry tidak boleh memuat angka):
 - Mode konsesi: PORSI_DIJAMIN menggerakkan jurnal (kosong = ASET_TAKBERWUJUD, seluruhnya = ASET_KEUANGAN, di antaranya
   = CAMPURAN). MODE_KONSESI menjadi label dan dijaga CEK_MODE_* supaya label dan porsi tidak saling bertentangan.
 - T8 TAKBERWUJUD: IF_CAPEX_LAIN memuat TAMBAH_HAK (bagian takberwujud dari pendapatan konstruksi, bunga dikapitalisasi, dan
   pengakuan kewajiban tetap kepada pemberi konsesi). Biaya konstruksi hanya di IF_HPP; IF_BELI tidak disentuh; PPN masukan
   lewat DASAR_PPN_MASUKAN; utang kontraktor (dengan PPN) di IF_LIAB_OPS_LAIN. Pendapatan konstruksi ikut IF_PDPT_NETO
   tetapi tidak ikut IF_DASAR_PIUTANG maupun IF_DASAR_PPN karena dasar keduanya dibaca dari PDPT_NETO_KANAL.
 - T8 ASET_KEUANGAN: piutang konsesi di IF_ASET_OPS_LAIN = awal + pendapatan konstruksi bagian dijamin + bunga efektif - penerimaan.
 - T3: BUNGA_KAPITAL masuk TAMBAH_HAK (aset) dan IF_BUNGA_DIKAPITALISASI (mengurangi beban keuangan di lapis 1); karena asetnya
   bertambah tanpa kas keluar bersamaan, jumlah itu juga ikut IF_CAPEX_LAIN; bunga tidak ikut DASAR_PPN_MASUKAN.
 - Pustaka konten (T16): aset di IF_ASET_OPS_LAIN, bukan IF_ASET_TETAP_LAIN. Alasan: biaya langsung produksi dan lisensi tayang
   dipakai habis dalam siklus operasi penayangan dan diamortisasi lewat beban pokok menurut pola tayang, jadi arus kasnya
   di operasi (perubahan modal kerja); lewat IF_ASET_TETAP_LAIN pengeluaran akan jatuh ke arus investasi dan amortisasinya
   harus dikembalikan lewat IF_PENY_LAIN. Amortisasi dan penurunan nilai konten tidak masuk IF_PENY_LAIN.
"""
import csv, os, sys

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
E = 'L2.E5.'
S, N = 'L1.0.SATU', 'L1.0.NOL'

# ---------------------------------------------------------------- akun (kunci, nama, lapis, jenis)
AKUN = [
 ("K17_HAK_KONSESI", "Hak pengusahaan konsesi", 2, "aset"),
 ("K17_PIUT_KONSESI", "Aset keuangan konsesi", 2, "aset"),
 ("K17_PIUT_KOMPENSASI", "Piutang kompensasi pemberi konsesi", 2, "aset"),
 ("K17_ASET_KONTEN", "Aset konten dan pustaka tayang", 2, "aset"),
 ("K17_UTANG_KONTRAKTOR", "Utang kontraktor pembangunan konsesi", 2, "liabilitas"),
 ("K17_LIAB_KONSESI", "Liabilitas konsesi kepada pemberi konsesi", 2, "liabilitas"),
 ("K17_UTANG_PEMBERI", "Utang bagi hasil kepada pemberi konsesi", 2, "liabilitas"),
 ("K17_PROVISI_PEML", "Provisi pemeliharaan besar konsesi", 2, "liabilitas"),
 ("K17_PDPT_KONSTRUKSI", "Pendapatan usaha – pendapatan konstruksi konsesi", 2, "pendapatan"),
 ("K17_PDPT_KOMPENSASI", "Pendapatan usaha – kompensasi dan subsidi pemberi konsesi", 2, "pendapatan"),
 ("K17_PDPT_BUNGA_EFEKTIF", "Pendapatan keuangan – bunga efektif aset keuangan konsesi", 2, "pendapatan"),
 ("K17_BEBAN_KONSTRUKSI", "Beban pokok pendapatan – beban konstruksi konsesi", 2, "beban"),
 ("K17_BEBAN_AMORT_HAK", "Beban pokok pendapatan – amortisasi hak konsesi", 2, "beban"),
 ("K17_BEBAN_BAGI_HASIL", "Beban pokok pendapatan – bagi hasil kepada pemberi konsesi", 2, "beban"),
 ("K17_BEBAN_PEML_PERIODIK", "Beban pokok pendapatan – pemeliharaan periodik konsesi", 2, "beban"),
 ("K17_BEBAN_LAYANAN_BAYAR", "Beban pokok pendapatan – biaya layanan pembayaran", 2, "beban"),
 ("K17_BEBAN_AMORT_KONTEN", "Beban pokok pendapatan – amortisasi konten tayang", 2, "beban"),
 ("K17_BEBAN_TURUN_KONTEN", "Beban pokok pendapatan – penurunan nilai konten tayang", 2, "beban"),
 ("K17_BEBAN_AKRESI_PROVISI", "Beban keuangan – akresi provisi pemeliharaan besar", 2, "beban"),
 ("K17_BEBAN_AKRESI_LIAB", "Beban keuangan – akresi liabilitas konsesi", 2, "beban"),
 ("K17_BEBAN_DENDA", "Beban denda pelayanan konsesi", 2, "beban"),
]
NAMA = {k: n for k, n, _, _ in AKUN}

ROWS = []   # baris blok, urutan tetap
def B(nm, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", langkah="", fsli="", akun="", cat="", id_=None):
    ROWS.append(dict(id=id_ or E + nm, lapis='2', bagian=str(bag), label_id=lid, label_en=len_, satuan=sat, tipe=tipe,
                     arus_saldo=ars, rumus=rumus, dimensi=dim, sifat='', basis_alokasi='', masuk_ke='', ue_node='',
                     fsli_ref='', tie_ref='', langkah=langkah, fsli=fsli,
                     akun_penampung=("TB:" + NAMA[akun]) if akun else '', sumber_aktual='', catatan=cat))
def X(n): return E + n

# ---------------------------------------------------------------- dimensi
B("KONSESI", 11, "Perjanjian konsesi", "Concession agreement", "daftar", "DIMENSI", "TEKS", dim="o", langkah="FA FA-C",
  cat="Anggota ditulis di lapis khusus; tiap anggota adalah perjanjian konsesi tersendiri dengan model akuntansinya sendiri")
B("JUDUL", 11, "Judul konten", "Content title", "daftar", "DIMENSI", "TEKS", dim="w", langkah="FA FA-B",
  cat="Anggota ditulis di lapis khusus; tiap anggota adalah judul atau paket lisensi tayang tersendiri")

# ---------------------------------------------------------------- model akuntansi dan konstruksi
B("MODE_KONSESI", 11, "Model akuntansi konsesi", "Concession accounting model", "teks", "ASUMSI", "TEKS", dim="o", langkah="FA FA-C",
  cat="ASET_TAKBERWUJUD: pengguna membayar dan hak diamortisasi; ASET_KEUANGAN: pemberi konsesi menjamin pembayaran dan piutang berbunga efektif; CAMPURAN: bagian dijamin sebagai aset keuangan, sisanya hak konsesi. Label ini dijaga CEK_MODE_TAKBERWUJUD dan CEK_MODE_KEUANGAN; yang menggerakkan jurnal adalah PORSI_DIJAMIN")
B("PORSI_DIJAMIN", 11, "Porsi nilai konstruksi yang dijamin pemberi konsesi", "Share of construction value guaranteed by grantor", "%", "ASUMSI", "TARIF", dim="o", langkah="FA FA-C",
  cat="Kosong untuk ASET_TAKBERWUJUD, seluruhnya untuk ASET_KEUANGAN, di antaranya untuk CAMPURAN; bagian dijamin menjadi piutang konsesi, sisanya hak konsesi")
B("BIAYA_KONSTRUKSI", 11, "Biaya konstruksi menurut sertifikat kemajuan", "Construction cost per progress certificate", "Rp", "ASUMSI", "ARUS", dim="o", langkah="FA FA-C",
  fsli="Beban pokok pendapatan – beban konstruksi", akun="K17_BEBAN_KONSTRUKSI",
  cat="Dibebankan sekali di beban pokok; tidak lewat pembelian bahan. Utang kontraktor dan PPN masukan dikelola blok ini")
B("MARGIN_KONSTRUKSI", 11, "Margin konstruksi atas biaya", "Construction margin on cost", "%", "ASUMSI", "TARIF", dim="o", langkah="FA FA-C",
  cat="Pendapatan konstruksi = biaya konstruksi ditambah margin; nilai wajar jasa konstruksi")
B("PDPT_KONSTRUKSI", 11, "Pendapatan konstruksi nonkas", "Non-cash construction revenue", "Rp", "RUMUS", "ARUS",
  X("BIAYA_KONSTRUKSI[o]") + " * (" + S + " + " + X("MARGIN_KONSTRUKSI[o]") + ")", dim="o", langkah="FA FA-C",
  fsli="Pendapatan konstruksi (nonkas)", akun="K17_PDPT_KONSTRUKSI",
  cat="Tidak ikut dasar tagihan maupun dasar PPN keluaran; lawannya hak konsesi atau piutang konsesi, bukan kas")
B("PORSI_KANAL_KONSTR", 3, "Porsi pendapatan konstruksi per kanal", "Construction revenue share by channel", "%", "ASUMSI", "TARIF", dim="c", langkah="R2C R-G",
  cat="Isi kanal khusus konstruksi seluruhnya; kanal itu tidak boleh punya tarif komisi di lapis umum")
B("PDPT_KONSTRUKSI_C", 3, "Pendapatan konstruksi per kanal", "Construction revenue by channel", "Rp", "RUMUS", "SUBTOTAL",
  "JUMLAH_o(" + X("PDPT_KONSTRUKSI[o]") + ") * " + X("PORSI_KANAL_KONSTR[c]"), dim="c", fsli="Pendapatan",
  cat="Masuk IF_PDPT_NETO, tidak masuk IF_DASAR_PIUTANG")
B("CEK_KANAL_KONSTR", 3, "Cek pendapatan konstruksi habis terbagi ke kanal", "Construction revenue channel split check", "Rp", "CEK", "MEMO",
  "JUMLAH_c(" + X("PDPT_KONSTRUKSI_C[c]") + ") - JUMLAH_o(" + X("PDPT_KONSTRUKSI[o]") + ")", cat="Selisih berarti porsi kanal tidak berjumlah seluruhnya")
B("HARI_BAYAR_KONTRAKTOR", 14, "Hari utang kontraktor konstruksi", "Construction contractor payable days", "hari", "ASUMSI", "KUANTITAS", langkah="P2P K")
B("UTANG_KONTRAKTOR", 14, "Utang kontraktor termasuk PPN", "Contractor payable incl. VAT", "Rp", "RUMUS", "SALDO",
  X("BIAYA_KONSTRUKSI[o]") + " * (" + S + " + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * " + X("HARI_BAYAR_KONTRAKTOR") + " / L1.1.HARI_KAL",
  dim="o", fsli="Utang kontraktor konsesi", akun="K17_UTANG_KONTRAKTOR",
  cat="Utang dikelola blok ini (IF_BELI tidak dipakai); PPN masukan lewat DASAR_PPN_MASUKAN")

# ---------------------------------------------------------------- bunga dikapitalisasi
B("TARIF_KAPITAL", 12, "Tingkat kapitalisasi bunga selama pembangunan", "Interest capitalisation rate during construction", "%", "ASUMSI", "TARIF", dim="o", langkah="TRS T-F",
  cat="Per tahun; kosong setelah aset siap dipakai atau bila bunga tidak dikapitalisasi")
B("BUNGA_KAPITAL", 12, "Bunga pinjaman dikapitalisasi ke hak konsesi", "Borrowing cost capitalised to concession right", "Rp", "RUMUS", "MEMO",
  "MIN(AWAL(" + X("SALDO_HAK[o]") + ") * " + X("TARIF_KAPITAL[o]") + " / L1.0.BULAN_PER_TAHUN, JUMLAH_f(L1.12.BUNGA[f]))", dim="o", fsli="Analisis",
  cat="Dasarnya saldo hak awal bulan; dibatasi bunga pinjaman lapis umum. Mengurangi beban keuangan lewat IF_BUNGA_DIKAPITALISASI dan menambah hak konsesi")
B("CEK_BUNGA_KAPITAL", 12, "Cek bunga dikapitalisasi tidak melebihi bunga pinjaman", "Capitalised interest within borrowing cost check", "Rp", "CEK", "MEMO",
  "MIN(" + N + ", JUMLAH_f(L1.12.BUNGA[f]) - JUMLAH_o(" + X("BUNGA_KAPITAL[o]") + "))", cat="Negatif berarti jumlah antarkonsesi melampaui bunga pinjaman")

# ---------------------------------------------------------------- hak konsesi dan amortisasi
B("KEWAJIBAN_KONSESI", 12, "Kewajiban pembayaran tetap diakui sebagai bagian hak", "Fixed payment obligation recognised with the right", "Rp", "ASUMSI", "ARUS", dim="o", langkah="LSE B",
  fsli="Liabilitas konsesi", akun="K17_LIAB_KONSESI",
  cat="Nilai kini pembayaran tetap kepada pemberi konsesi yang diakui bulan ini; lawannya hak konsesi, tanpa kas")
B("TAMBAH_HAK", 11, "Penambahan hak konsesi bulan ini", "Concession right additions in month", "Rp", "RUMUS", "MEMO",
  X("PDPT_KONSTRUKSI[o]") + " * (" + S + " - " + X("PORSI_DIJAMIN[o]") + ") + " + X("BUNGA_KAPITAL[o]") + " + " + X("KEWAJIBAN_KONSESI[o]"), dim="o", fsli="Analisis",
  cat="Bagian takberwujud dari pendapatan konstruksi, bunga dikapitalisasi, dan kewajiban tetap; seluruhnya masuk IF_CAPEX_LAIN (jurnal nonkas disajikan bruto)")
B("PORSI_LALIN", 3, "Porsi lalu lintas milik konsesi", "Traffic share of concession", "%", "ASUMSI", "TARIF", dim="o", langkah="R2C R-G",
  cat="Bagian unit-waktu terjual seluruh engine yang dikaitkan ke konsesi ini; kosong selama konstruksi")
B("LALIN_PERIODE", 3, "Lalu lintas periode ini milik konsesi", "Period traffic of concession", "unit-waktu", "RUMUS", "KUANTITAS",
  "JUMLAH_t(JUMLAH_c(" + X("TERJUAL[t,c]") + ")) * " + X("PORSI_LALIN[o]"), dim="o")
B("SISA_LALIN", 11, "Sisa lalu lintas proyeksi termasuk bulan ini", "Remaining projected traffic incl. current month", "unit-waktu", "ASUMSI", "KUANTITAS", dim="o", langkah="FA FA-D",
  cat="Dari proyeksi lalu lintas sisa masa konsesi pada awal bulan; kosong selama konstruksi sehingga amortisasi belum berjalan")
B("SISA_BULAN", 11, "Sisa bulan masa konsesi termasuk bulan ini", "Remaining concession months incl. current month", "bulan", "ASUMSI", "KUANTITAS", dim="o", langkah="FA FA-D",
  cat="Nilainya sebesar bulan tunggal hanya pada bulan terakhir masa konsesi; dipakai CEK saldo habis di akhir masa")
B("PORSI_GARIS_LURUS", 11, "Porsi amortisasi garis lurus atas sisa masa", "Straight-line share of amortisation over remaining term", "%", "ASUMSI", "TARIF", dim="o", langkah="FA FA-D",
  cat="Kosong = amortisasi menurut lalu lintas saja; penuh = garis lurus saja (nilai tercatat dibagi sisa bulan masa); di antaranya campuran. Hak dan izin tanpa pola lalu lintas memakai penuh")
B("AMORT_HAK", 11, "Amortisasi hak konsesi menurut lalu lintas atau garis lurus", "Concession right amortisation by traffic or straight line", "Rp", "RUMUS", "ARUS",
  "(AWAL(" + X("SALDO_HAK[o]") + ") + " + X("TAMBAH_HAK[o]") + ") * (" + X("PORSI_GARIS_LURUS[o]") + " * JIKA(KOSONG(" + X("SISA_BULAN[o]") + "), " + N + ", " + S + " / " + X("SISA_BULAN[o]") + ")"
  " + (" + S + " - " + X("PORSI_GARIS_LURUS[o]") + ") * JIKA(KOSONG(" + X("SISA_LALIN[o]") + "), " + N + ", MIN(" + S + ", " + X("LALIN_PERIODE[o]") + " / " + X("SISA_LALIN[o]") + ")))",
  dim="o", fsli="Beban pokok pendapatan – amortisasi hak konsesi", akun="K17_BEBAN_AMORT_HAK",
  cat="Nilai tercatat (awal bulan ditambah penambahan) dikali bauran porsi lalu lintas periode terhadap sisa lalu lintas proyeksi dan porsi garis lurus terhadap sisa bulan masa; ikut IF_HPP dan IF_PENY_LAIN")
B("SALDO_HAK", 11, "Saldo hak konsesi", "Concession right balance", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_HAK[o]") + ") + " + X("TAMBAH_HAK[o]") + " - " + X("AMORT_HAK[o]"), dim="o", fsli="Hak pengusahaan konsesi", akun="K17_HAK_KONSESI",
  cat="Termasuk hak dalam pengerjaan selama belum ada lalu lintas")
B("AKHIR_MASA", 11, "Penanda bulan terakhir masa konsesi", "Final concession month flag", "x", "RUMUS", "TARIF",
  "JIKA(SAMA(" + X("SISA_BULAN[o]") + ", " + S + "), " + S + ", " + N + ")", dim="o")
B("CEK_HAK_AKHIR", 11, "Cek saldo hak konsesi habis di akhir masa", "Concession right fully consumed at end of term check", "Rp", "CEK", "MEMO",
  X("SALDO_HAK[o]") + " * " + X("AKHIR_MASA[o]"), dim="o", cat="Tidak kosong berarti sisa lalu lintas proyeksi tidak sama dengan lalu lintas bulan terakhir")
B("CEK_HAK_NEGATIF", 11, "Cek nilai tercatat hak tidak negatif", "Right carrying amount non-negative check", "Rp", "CEK", "MEMO",
  "MIN(" + N + ", AWAL(" + X("SALDO_HAK[o]") + ") + " + X("TAMBAH_HAK[o]") + " - " + X("AMORT_HAK[o]") + ")", dim="o")
B("CEK_KOMISI_KANAL", 16, "Cek komisi lapis umum kosong pada kanal konstruksi dan kompensasi", "Commission empty on construction and compensation channels check", "Rp", "CEK", "MEMO",
  "JUMLAH_c(MIN(L1.8.KOMISI[c], " + X("PDPT_KONSTRUKSI_C[c]") + " + " + X("PDPT_KOMP_C[c]") + "))", dim="-",
  cat="Tidak kosong berarti persen komisi lapis umum terisi pada kanal yang pendapatannya dikelola blok konsesi; kosongkan persen komisi kanal itu")

# ---------------------------------------------------------------- aset keuangan konsesi
B("TARIF_EFEKTIF", 12, "Suku bunga efektif piutang konsesi", "Effective interest rate on concession receivable", "%", "ASUMSI", "TARIF", dim="o", langkah="FA FA-D", cat="Per tahun")
B("TAMBAH_PIUT", 11, "Penambahan piutang konsesi dari konstruksi", "Concession receivable additions from construction", "Rp", "RUMUS", "MEMO",
  X("PDPT_KONSTRUKSI[o]") + " * " + X("PORSI_DIJAMIN[o]"), dim="o", fsli="Analisis")
B("BUNGA_EFEKTIF", 12, "Pendapatan bunga efektif piutang konsesi", "Effective interest income on concession receivable", "Rp", "RUMUS", "ARUS",
  "AWAL(" + X("SALDO_PIUT_KONS[o]") + ") * " + X("TARIF_EFEKTIF[o]") + " / L1.0.BULAN_PER_TAHUN", dim="o",
  fsli="Pendapatan keuangan – bunga efektif aset keuangan konsesi", akun="K17_PDPT_BUNGA_EFEKTIF",
  cat="Keluar lewat IF_PL_LAIN (di atas laba usaha); piutangnya di IF_ASET_OPS_LAIN dan tidak ikut dasar tagihan")
B("TERIMA_KETERSEDIAAN", 11, "Pembayaran ketersediaan diterima", "Availability payments received", "Rp", "ASUMSI", "ARUS", dim="o", langkah="R2C R-I",
  fsli="Aset keuangan konsesi", akun="K17_PIUT_KONSESI", cat="Kas dari pemberi konsesi; mengurangi piutang konsesi, bukan pendapatan")
B("SALDO_PIUT_KONS", 11, "Saldo piutang konsesi", "Concession receivable balance", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_PIUT_KONS[o]") + ") + " + X("TAMBAH_PIUT[o]") + " + " + X("BUNGA_EFEKTIF[o]") + " - " + X("TERIMA_KETERSEDIAAN[o]"),
  dim="o", fsli="Aset keuangan konsesi", akun="K17_PIUT_KONSESI", cat="Awal ditambah pendapatan konstruksi bagian dijamin ditambah bunga efektif dikurangi penerimaan")
B("CEK_PIUT_AKHIR", 11, "Cek piutang konsesi habis di akhir masa", "Concession receivable fully collected at end of term check", "Rp", "CEK", "MEMO",
  X("SALDO_PIUT_KONS[o]") + " * " + X("AKHIR_MASA[o]"), dim="o")
B("CEK_MODE_TAKBERWUJUD", 11, "Cek model takberwujud tidak punya piutang konsesi", "Intangible model without concession receivable check", "Rp", "CEK", "MEMO",
  "JUMLAH_o(" + X("SALDO_PIUT_KONS[o: L2.E5.MODE_KONSESI=ASET_TAKBERWUJUD]") + ")", cat="Tidak kosong berarti porsi dijamin terisi pada konsesi berlabel ASET_TAKBERWUJUD")
B("CEK_MODE_KEUANGAN", 11, "Cek model keuangan tidak punya hak konsesi", "Financial asset model without concession right check", "Rp", "CEK", "MEMO",
  "JUMLAH_o(" + X("SALDO_HAK[o: L2.E5.MODE_KONSESI=ASET_KEUANGAN]") + ")",
  cat="Tidak kosong berarti porsi dijamin kurang dari seluruhnya atau ada kewajiban tetap pada konsesi berlabel ASET_KEUANGAN; telaah netting")

# ---------------------------------------------------------------- bagi hasil
B("PCT_BAGI", 12, "Persentase bagi hasil kepada pemberi konsesi", "Revenue share to grantor", "%", "ASUMSI", "TARIF", dim="o", langkah="TAX T-C",
  cat="Atas pendapatan kapasitas kanal tarif dan komersial yang dikaitkan ke konsesi lewat PORSI_LALIN")
B("BAGI_HASIL", 12, "Bagi hasil dan hak konsesi", "Concession fee and revenue share", "Rp", "RUMUS", "ARUS",
  "JUMLAH_c(" + X("PDPT_NETO_KANAL[c]") + ") * " + X("PORSI_LALIN[o]") + " * " + X("PCT_BAGI[o]"), dim="o",
  fsli="Beban pokok pendapatan – bagi hasil kepada pemberi konsesi", akun="K17_BEBAN_BAGI_HASIL")
B("SETOR_BAGI", 12, "Bagi hasil disetor ke pemberi konsesi", "Revenue share remitted to grantor", "Rp", "RUMUS", "ARUS",
  "AWAL(" + X("SALDO_UTANG_BAGI[o]") + ")", dim="o", fsli="Utang bagi hasil kepada pemberi konsesi", akun="K17_UTANG_PEMBERI",
  cat="Disetor pada bulan berikutnya")
B("SALDO_UTANG_BAGI", 12, "Utang bagi hasil kepada pemberi konsesi", "Revenue share payable to grantor", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_UTANG_BAGI[o]") + ") + " + X("BAGI_HASIL[o]") + " - " + X("SETOR_BAGI[o]"), dim="o",
  fsli="Utang bagi hasil kepada pemberi konsesi", akun="K17_UTANG_PEMBERI")

# ---------------------------------------------------------------- liabilitas konsesi
B("TARIF_AKRESI_LIAB", 12, "Tingkat akresi liabilitas konsesi", "Concession liability accretion rate", "%", "ASUMSI", "TARIF", dim="o", langkah="LSE C", cat="Per tahun")
B("BAYAR_KONSESI", 12, "Pembayaran tetap kepada pemberi konsesi", "Fixed payments to grantor", "Rp", "ASUMSI", "ARUS", dim="o", langkah="LSE C",
  fsli="Liabilitas konsesi", akun="K17_LIAB_KONSESI", cat="Mengurangi liabilitas konsesi; disajikan di arus operasi lewat modal kerja (penyederhanaan)")
B("AKRESI_LIAB", 12, "Akresi liabilitas konsesi", "Concession liability accretion", "Rp", "RUMUS", "ARUS",
  "AWAL(" + X("SALDO_LIAB_KONS[o]") + ") * " + X("TARIF_AKRESI_LIAB[o]") + " / L1.0.BULAN_PER_TAHUN", dim="o",
  fsli="Beban keuangan – akresi liabilitas konsesi", akun="K17_BEBAN_AKRESI_LIAB", cat="Keluar lewat IF_BEBAN_KEUANGAN, di luar beban pokok")
B("SALDO_LIAB_KONS", 12, "Saldo liabilitas konsesi", "Concession liability balance", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_LIAB_KONS[o]") + ") + " + X("KEWAJIBAN_KONSESI[o]") + " + " + X("AKRESI_LIAB[o]") + " - " + X("BAYAR_KONSESI[o]"),
  dim="o", fsli="Liabilitas konsesi", akun="K17_LIAB_KONSESI")
B("CEK_LIAB_AKHIR", 12, "Cek liabilitas konsesi habis di akhir masa", "Concession liability fully settled at end of term check", "Rp", "CEK", "MEMO",
  X("SALDO_LIAB_KONS[o]") + " * " + X("AKHIR_MASA[o]"), dim="o")

# ---------------------------------------------------------------- provisi pemeliharaan besar
B("ESTIMASI_PEML", 12, "Estimasi biaya pemeliharaan besar siklus berjalan", "Major maintenance estimate for current cycle", "Rp", "ASUMSI", "MEMO", dim="o", langkah="ACR G",
  cat="Nilai kini pada awal siklus dari estimasi teknik; kosong bila tidak ada kewajiban pemeliharaan besar")
B("SIKLUS_BULAN", 12, "Panjang siklus pemeliharaan besar", "Major maintenance cycle length", "bulan", "ASUMSI", "KUANTITAS", dim="o", langkah="ACR G")
B("DISKONTO_PROVISI", 12, "Tingkat diskonto provisi", "Provision discount rate", "%", "ASUMSI", "TARIF", dim="o", langkah="ACR G", cat="Per tahun")
B("TAMBAH_PROVISI", 12, "Penambahan provisi pemeliharaan besar", "Major maintenance provision charge", "Rp", "RUMUS", "ARUS",
  "JIKA(KOSONG(" + X("SIKLUS_BULAN[o]") + "), " + N + ", " + X("ESTIMASI_PEML[o]") + " / " + X("SIKLUS_BULAN[o]") + ")", dim="o",
  fsli="Beban pokok pendapatan – pemeliharaan periodik", akun="K17_BEBAN_PEML_PERIODIK", cat="Diakumulasi merata sepanjang siklus")
B("AKRESI_PROVISI", 12, "Akresi provisi pemeliharaan besar", "Major maintenance provision accretion", "Rp", "RUMUS", "ARUS",
  "AWAL(" + X("SALDO_PROVISI[o]") + ") * " + X("DISKONTO_PROVISI[o]") + " / L1.0.BULAN_PER_TAHUN", dim="o",
  fsli="Beban keuangan – akresi provisi pemeliharaan besar", akun="K17_BEBAN_AKRESI_PROVISI", cat="Keluar lewat IF_BEBAN_KEUANGAN, di luar beban pokok")
B("PAKAI_PROVISI", 12, "Pekerjaan pemeliharaan besar dibayar", "Major maintenance work paid", "Rp", "ASUMSI", "ARUS", dim="o", langkah="ACR G",
  fsli="Provisi pemeliharaan besar", akun="K17_PROVISI_PEML", cat="Kas yang dibayar untuk pekerjaan; mengurangi provisi, bukan beban; ikut dasar PPN masukan")
B("SALDO_PROVISI", 12, "Saldo provisi pemeliharaan besar", "Major maintenance provision balance", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_PROVISI[o]") + ") + " + X("TAMBAH_PROVISI[o]") + " + " + X("AKRESI_PROVISI[o]") + " - " + X("PAKAI_PROVISI[o]"),
  dim="o", fsli="Provisi pemeliharaan besar", akun="K17_PROVISI_PEML")
B("CEK_PROVISI", 12, "Cek pemakaian provisi tidak melebihi saldo tersedia", "Provision utilisation within available balance check", "Rp", "CEK", "MEMO",
  "MIN(" + N + ", AWAL(" + X("SALDO_PROVISI[o]") + ") + " + X("TAMBAH_PROVISI[o]") + " + " + X("AKRESI_PROVISI[o]") + " - " + X("PAKAI_PROVISI[o]") + ")", dim="o",
  cat="Negatif berarti pekerjaan melebihi provisi; selisihnya perlu diakui sebagai beban")

# ---------------------------------------------------------------- kompensasi pemberi konsesi, denda, biaya layanan pembayaran
B("KLAIM_KOMPENSASI", 3, "Klaim kompensasi dan subsidi diakui", "Compensation and subsidy claims recognised", "Rp", "ASUMSI", "ARUS", dim="o", langkah="R2C R-G",
  fsli="Pendapatan usaha – kompensasi dan subsidi", akun="K17_PDPT_KOMPENSASI",
  cat="Selisih tarif atau subsidi yang berhak ditagih ke pemberi konsesi; piutangnya dikelola blok ini, tidak lewat dasar tagihan")
B("PORSI_KANAL_KOMP", 3, "Porsi pendapatan kompensasi per kanal", "Compensation revenue share by channel", "%", "ASUMSI", "TARIF", dim="c", langkah="R2C R-G")
B("PDPT_KOMP_C", 3, "Pendapatan kompensasi per kanal", "Compensation revenue by channel", "Rp", "RUMUS", "SUBTOTAL",
  "JUMLAH_o(" + X("KLAIM_KOMPENSASI[o]") + ") * " + X("PORSI_KANAL_KOMP[c]"), dim="c", fsli="Pendapatan")
B("CEK_KANAL_KOMP", 3, "Cek pendapatan kompensasi habis terbagi ke kanal", "Compensation revenue channel split check", "Rp", "CEK", "MEMO",
  "JUMLAH_c(" + X("PDPT_KOMP_C[c]") + ") - JUMLAH_o(" + X("KLAIM_KOMPENSASI[o]") + ")")
B("TERIMA_KOMPENSASI", 3, "Kompensasi diterima kas", "Compensation received in cash", "Rp", "ASUMSI", "ARUS", dim="o", langkah="R2C R-I",
  fsli="Piutang kompensasi pemberi konsesi", akun="K17_PIUT_KOMPENSASI")
B("SALDO_PIUT_KOMP", 14, "Piutang kompensasi pemberi konsesi", "Grantor compensation receivable", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_PIUT_KOMP[o]") + ") + " + X("KLAIM_KOMPENSASI[o]") + " - " + X("TERIMA_KOMPENSASI[o]"), dim="o",
  fsli="Piutang kompensasi pemberi konsesi", akun="K17_PIUT_KOMPENSASI")
B("HARI_PELANGGARAN", 4, "Hari pelanggaran standar pelayanan", "Service standard breach days", "hari", "ASUMSI", "KUANTITAS", dim="o", langkah="ACR G")
B("DENDA_HARI", 4, "Denda per hari pelanggaran", "Penalty per breach day", "Rp/hari", "ASUMSI", "TARIF", dim="o", langkah="ACR G")
B("BEBAN_DENDA", 4, "Beban denda pelayanan", "Service penalty expense", "Rp", "RUMUS", "ARUS",
  X("HARI_PELANGGARAN[o]") + " * " + X("DENDA_HARI[o]"), dim="o", fsli="Beban denda pelayanan", akun="K17_BEBAN_DENDA",
  cat="Dibayar kas pada bulan terjadi; keluar lewat IF_PL_LAIN sebagai pengurang")
B("PCT_BIAYA_BAYAR", 4, "Biaya layanan pembayaran atas pendapatan kanal", "Payment service fee on channel revenue", "%", "ASUMSI", "TARIF", dim="c", langkah="P2P F",
  cat="Biaya penerbit uang elektronik atau penyelenggara pembayaran; kosong untuk kanal tunai")
B("BIAYA_PEMBAYARAN", 4, "Biaya layanan pembayaran", "Payment service fee", "Rp", "RUMUS", "ARUS",
  "JUMLAH_t(" + X("PDPT_NETO[t,c]") + ") * " + X("PCT_BIAYA_BAYAR[c]"), dim="c",
  fsli="Beban pokok pendapatan – biaya layanan pembayaran", akun="K17_BEBAN_LAYANAN_BAYAR",
  cat="Ikut IF_HPP dan IF_OVH_TUNAI sehingga akrual dan utang opex lapis umum mengikutinya")

# ---------------------------------------------------------------- pustaka konten (T16)
B("KAP_KONTEN", 11, "Biaya langsung konten dikapitalisasi", "Direct content cost capitalised", "Rp", "ASUMSI", "ARUS", dim="w", langkah="FA FA-B",
  fsli="Aset konten dan pustaka tayang", akun="K17_ASET_KONTEN", cat="Biaya langsung produksi atau lisensi per judul yang dibayar kas; ikut dasar PPN masukan")
B("TAYANG", 3, "Penayangan periode ini menurut pola tayang", "Airings in period per airing pattern", "satuan tayang", "ASUMSI", "KUANTITAS", dim="w", langkah="FA FA-D")
B("SISA_TAYANG", 11, "Sisa penayangan proyeksi termasuk bulan ini", "Remaining projected airings incl. current month", "satuan tayang", "ASUMSI", "KUANTITAS", dim="w", langkah="FA FA-D",
  cat="Dari jadwal tayang dan proyeksi pendapatan lisensi; kosong selama judul belum siap tayang")
B("AMORT_KONTEN", 11, "Amortisasi konten menurut pola tayang", "Content amortisation per airing pattern", "Rp", "RUMUS", "ARUS",
  "JIKA(KOSONG(" + X("SISA_TAYANG[w]") + "), " + N + ", (AWAL(" + X("SALDO_KONTEN[w]") + ") + " + X("KAP_KONTEN[w]") + ") * MIN(" + S + ", " + X("TAYANG[w]") + " / " + X("SISA_TAYANG[w]") + "))",
  dim="w", fsli="Beban pokok pendapatan – amortisasi konten tayang", akun="K17_BEBAN_AMORT_KONTEN",
  cat="Nilai tercatat dikali penayangan periode dibagi sisa penayangan proyeksi; ikut IF_HPP, tidak ikut IF_PENY_LAIN")
B("NILAI_PULIH", 11, "Nilai terpulihkan judul", "Recoverable amount of title", "Rp", "ASUMSI", "MEMO", dim="w", langkah="FA FA-I",
  cat="Kosong bila tidak ada indikasi penurunan nilai; bila terisi, nilai tercatat di atasnya diturunkan")
B("PENURUNAN_KONTEN", 11, "Penurunan nilai konten", "Content impairment", "Rp", "RUMUS", "ARUS",
  "JIKA(KOSONG(" + X("NILAI_PULIH[w]") + "), " + N + ", MAKS(" + N + ", AWAL(" + X("SALDO_KONTEN[w]") + ") + " + X("KAP_KONTEN[w]") + " - " + X("AMORT_KONTEN[w]") + " - " + X("NILAI_PULIH[w]") + "))",
  dim="w", fsli="Beban pokok pendapatan – penurunan nilai konten tayang", akun="K17_BEBAN_TURUN_KONTEN",
  cat="Pembalikan penurunan nilai belum dimodelkan")
B("SALDO_KONTEN", 11, "Saldo pustaka konten", "Content library balance", "Rp", "RUMUS", "SALDO",
  "AWAL(" + X("SALDO_KONTEN[w]") + ") + " + X("KAP_KONTEN[w]") + " - " + X("AMORT_KONTEN[w]") + " - " + X("PENURUNAN_KONTEN[w]"),
  dim="w", fsli="Aset konten dan pustaka tayang", akun="K17_ASET_KONTEN", cat="Keluar lewat IF_ASET_OPS_LAIN; alasan pilihan ada di kepala alat tambal")
B("CEK_KONTEN", 11, "Cek nilai tercatat konten tidak negatif", "Content carrying amount non-negative check", "Rp", "CEK", "MEMO",
  "MIN(" + N + ", AWAL(" + X("SALDO_KONTEN[w]") + ") + " + X("KAP_KONTEN[w]") + " - " + X("AMORT_KONTEN[w]") + " - " + X("PENURUNAN_KONTEN[w]") + ")", dim="w")

# ---------------------------------------------------------------- jumlah blok ke antarmuka
def SUB(nm, rumus, lid, len_, fsli, cat=""):
    B(nm, 0, lid, len_, "Rp", "RUMUS", "SUBTOTAL", rumus, fsli=fsli, cat=cat)
o = lambda *ns: "JUMLAH_o(" + " + ".join(X(n + "[o]") for n in ns) + ")"
w = lambda *ns: "JUMLAH_w(" + " + ".join(X(n + "[w]") for n in ns) + ")"
SUB("BLOK_HPP", o("BIAYA_KONSTRUKSI", "AMORT_HAK", "BAGI_HASIL", "TAMBAH_PROVISI") + " + " + w("AMORT_KONTEN", "PENURUNAN_KONTEN") + " + JUMLAH_c(" + X("BIAYA_PEMBAYARAN[c]") + ")",
    "Blok konsesi dan konten: beban pokok", "Concession and content block: cost of revenue", "Beban pokok penjualan", "Dijumlahkan ke IF_HPP")
SUB("BLOK_HPP_VAR", o("BAGI_HASIL") + " + JUMLAH_c(" + X("BIAYA_PEMBAYARAN[c]") + ")",
    "Blok konsesi: bagian variabel beban pokok", "Concession block: variable cost of revenue", "Beban pokok penjualan", "Dijumlahkan ke IF_HPP_VAR")
SUB("BLOK_OVH_TUNAI", "JUMLAH_c(" + X("BIAYA_PEMBAYARAN[c]") + ")", "Blok konsesi: overhead tunai", "Concession block: cash overhead", "Antarmuka", "Dijumlahkan ke IF_OVH_TUNAI")
SUB("BLOK_ASET_OPS", o("SALDO_PIUT_KONS", "SALDO_PIUT_KOMP") + " + " + w("SALDO_KONTEN"),
    "Blok konsesi dan konten: aset operasi lain", "Concession and content block: other operating assets", "Aset operasi lain", "Dijumlahkan ke IF_ASET_OPS_LAIN")
SUB("BLOK_LIAB_OPS", o("UTANG_KONTRAKTOR", "SALDO_UTANG_BAGI", "SALDO_LIAB_KONS", "SALDO_PROVISI"),
    "Blok konsesi: liabilitas operasi lain", "Concession block: other operating liabilities", "Liabilitas operasi lain", "Dijumlahkan ke IF_LIAB_OPS_LAIN")
SUB("BLOK_PL_LAIN", o("BUNGA_EFEKTIF") + " - " + o("BEBAN_DENDA"),
    "Blok konsesi: laba rugi lain", "Concession block: other profit or loss", "Pendapatan (beban) lain-lain", "Dijumlahkan ke IF_PL_LAIN")
SUB("BLOK_BEBAN_KEU", o("AKRESI_LIAB", "AKRESI_PROVISI"), "Blok konsesi: beban keuangan", "Concession block: finance cost", "Beban keuangan", "Menjadi IF_BEBAN_KEUANGAN")
SUB("BLOK_ASET_TETAP", o("SALDO_HAK"), "Blok konsesi: aset tetap lain", "Concession block: other fixed assets", "Aset tetap lain", "Dijumlahkan ke IF_ASET_TETAP_LAIN")
SUB("BLOK_CAPEX", o("TAMBAH_HAK"), "Blok konsesi: penambahan hak", "Concession block: right additions", "Antarmuka", "Dijumlahkan ke IF_CAPEX_LAIN")
SUB("BLOK_PENY", o("AMORT_HAK"), "Blok konsesi: amortisasi hak", "Concession block: right amortisation", "Antarmuka", "Menjadi IF_PENY_LAIN")
SUB("BLOK_BUNGA_KAP", o("BUNGA_KAPITAL"), "Blok konsesi: bunga dikapitalisasi", "Concession block: capitalised interest", "Antarmuka", "Menjadi IF_BUNGA_DIKAPITALISASI")
SUB("BLOK_PPN_MASUKAN", o("BIAYA_KONSTRUKSI", "PAKAI_PROVISI") + " + " + w("KAP_KONTEN"),
    "Blok konsesi dan konten: dasar PPN masukan", "Concession and content block: input VAT base", "Antarmuka", "Menjadi bagian IF_DASAR_PPN_MASUKAN; bunga dan margin konstruksi tidak ikut")

# ---------------------------------------------------------------- penyuntingan ekspor: (kunci, suku tambahan, label dasar untuk baris yang belum ada)
PLUS = {
 'PDPT_NETO': (X('PDPT_KONSTRUKSI_C[c]') + ' + ' + X('PDPT_KOMP_C[c]'), 'KONSTRUKSI_C'),
 'HPP': (X('BLOK_HPP'), 'BLOK_HPP'),
 'HPP_VAR': (X('BLOK_HPP_VAR'), 'BLOK_HPP_VAR'),
 'OVH_TUNAI': (X('BLOK_OVH_TUNAI'), 'BLOK_OVH_TUNAI'),
 'ASET_OPS_LAIN': (X('BLOK_ASET_OPS'), 'BLOK_ASET_OPS'),
 'LIAB_OPS_LAIN': (X('BLOK_LIAB_OPS'), 'BLOK_LIAB_OPS'),
 'PL_LAIN': (X('BLOK_PL_LAIN'), 'BLOK_PL_LAIN'),
 'ASET_TETAP_LAIN': (X('BLOK_ASET_TETAP'), 'BLOK_ASET_TETAP'),
 'CAPEX_LAIN': (X('BLOK_CAPEX'), 'BLOK_CAPEX'),
}
GANTI = {  # kunci yang bawaannya L1.0.NOL atau turunan: diganti penuh
 'BEBAN_KEUANGAN': X('BLOK_BEBAN_KEU'),
 'PENY_LAIN': X('BLOK_PENY'),
 'BUNGA_DIKAPITALISASI': X('BLOK_BUNGA_KAP'),
 'DASAR_PPN_MASUKAN': X('CAPEX_PROPERTI') + ' + ' + X('BLOK_PPN_MASUKAN'),
}
META = {  # baris ekspor yang mungkin belum ada sebelum tambal_engine.py
 'BEBAN_KEUANGAN': ('Rp', 'Ekspor: beban keuangan dari engine', 'Export: engine finance cost'),
 'PENY_LAIN': ('Rp', 'Ekspor: penyusutan dan amortisasi aset engine', 'Export: engine depreciation and amortisation'),
 'BUNGA_DIKAPITALISASI': ('Rp', 'Ekspor: bunga pinjaman yang dikapitalisasi engine', 'Export: interest capitalised by engine'),
 'DASAR_PPN_MASUKAN': ('Rp', 'Ekspor: dasar PPN masukan engine tanpa utang lapis umum', 'Export: engine input VAT base'),
}

def main(bp):
    f = os.path.join(bp, 'registry-L2-E5.csv')
    rd = csv.DictReader(open(f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
    assert kol == KOL, 'kolom E5 tidak sesuai skema'
    idx = {r['id']: i for i, r in enumerate(rows)}
    for b in ROWS:
        r = {k: b.get(k, '') for k in kol}
        if r['id'] in idx: rows[idx[r['id']]] = r
        else: idx[r['id']] = len(rows); rows.append(r)
    for k, (plus, tag) in PLUS.items():
        i = E + 'IF_' + k
        assert i in idx, f'ekspor {i} tidak ada'
        r = rows[idx[i]]
        if tag not in r['rumus']: r['rumus'] = r['rumus'] + ' + ' + plus
    for k, rm in GANTI.items():
        i = E + 'IF_' + k
        if i not in idx:
            sat, li, le = META[k]
            r = {c: '' for c in kol}
            r.update(id=i, lapis='2', bagian='0', label_id=li, label_en=le, satuan=sat, tipe='RUMUS', arus_saldo='SUBTOTAL', rumus=rm, dimensi='-', fsli='Antarmuka')
            idx[i] = len(rows); rows.append(r)
        else:
            rows[idx[i]]['rumus'] = rm
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w_ = csv.DictWriter(fh, fieldnames=kol); w_.writeheader(); w_.writerows(rows)
    with open(os.path.join(bp, 'akun-tambahan-K17.csv'), 'w', newline='', encoding='utf-8') as fh:
        w_ = csv.DictWriter(fh, fieldnames=['kunci', 'nama', 'lapis', 'jenis']); w_.writeheader()
        for k, n, l, j in AKUN: w_.writerow(dict(kunci=k, nama=n, lapis=l, jenis=j))
    print('E5 ditambal blok konsesi dan konten:', len(ROWS), 'baris blok,', sum(1 for b in ROWS if b['tipe'] == 'ASUMSI'), 'ASUMSI,', len(AKUN), 'akun')

if __name__ == '__main__':
    main(sys.argv[1])
