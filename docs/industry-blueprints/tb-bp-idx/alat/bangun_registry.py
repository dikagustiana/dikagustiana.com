"""Bangun registry BP v2: lapis 1 UMUM, antarmuka L2.IF, engine E2 (BOM), lapis 3 PRD-03.
Tanpa angka bisnis. Keluaran: registry-*.csv dan akun-tb-usulan.csv di folder argumen 1."""
import csv, os, sys

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}

def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "",
        sumber_aktual=src, catatan=cat))

for k,n,l,j in [
 ("KAS","Kas dan bank",1,"aset"),("PIUTANG_TALANGAN","Piutang dana talangan pelanggan",1,"aset"),("PIUTANG","Piutang usaha",1,"aset"),("CKPN","Cadangan kerugian piutang",1,"aset"),
 ("UM_BELI","Uang muka pembelian",1,"aset"),("PREPAID","Biaya dibayar di muka",1,"aset"),("PPH25","Pajak dibayar di muka – PPh 25",1,"aset"),
 ("PPN_MASUK","PPN masukan",1,"aset"),("ASET_TETAP","Aset tetap – harga perolehan per kelas",1,"aset"),
 ("AKUM","Akumulasi penyusutan per kelas",1,"aset"),("ADP","Aset dalam penyelesaian",1,"aset"),("ROU","Aset hak guna",1,"aset"),
 ("UTANG_USAHA","Utang usaha",1,"liabilitas"),("UTANG_LAIN","Utang lain-lain dan utang capex",1,"liabilitas"),
 ("UM_JUAL","Uang muka pelanggan",1,"liabilitas"),("AKRUAL","Beban akrual",1,"liabilitas"),("UTANG_THR","Utang THR",1,"liabilitas"),("UTANG_GAJI","Utang gaji dan upah",1,"liabilitas"),("UTANG_BPJS","Utang iuran BPJS",1,"liabilitas"),("ASET_PAJAK_TANGGUHAN","Aset (liabilitas) pajak tangguhan neto",1,"aset"),
 ("UTANG_BONUS","Utang bonus",1,"liabilitas"),("LIAB_IMBALAN","Liabilitas imbalan kerja",1,"liabilitas"),
 ("UTANG_PPH","Utang PPh badan",1,"liabilitas"),("UTANG_PPN","Utang PPN (PPN keluaran)",1,"liabilitas"),
 ("UTANG_BANK","Utang bank",1,"liabilitas"),("LIAB_SEWA","Liabilitas sewa",1,"liabilitas"),("PROVISI","Provisi",1,"liabilitas"),
 ("MODAL","Modal disetor",1,"ekuitas"),("AKUM_OCI","Penghasilan komprehensif lain – akumulasi",1,"ekuitas"),("UTANG_PPH_FINAL","Utang (dibayar di muka) PPh final",1,"liabilitas"),("PPH_FINAL","Beban pajak final",1,"beban"),("SELISIH_KURS","Laba (rugi) selisih kurs",1,"pendapatan"),("DERIVATIF","Aset (liabilitas) derivatif neto",1,"aset"),("DERIVATIF_LR","Laba (rugi) perubahan nilai wajar derivatif",1,"pendapatan"),("KAS_DIBATASI_LAIN","Kas dibatasi lain",1,"aset"),("SALDO_LABA","Saldo laba",1,"ekuitas"),
 ("GAJI_POKOK","Beban gaji per kelompok – gaji, tunjangan, lembur",1,"beban"),("UPAH_HARIAN","Beban gaji – upah harian dan borongan",1,"beban"),
 ("THR","Beban gaji per kelompok – THR",1,"beban"),("BONUS","Beban gaji per kelompok – bonus",1,"beban"),
 ("BPJS_KES","Beban gaji per kelompok – BPJS Kesehatan",1,"beban"),("BPJS_JHT","Beban gaji per kelompok – BPJS TK JHT",1,"beban"),
 ("BPJS_JKK","Beban gaji per kelompok – BPJS TK JKK",1,"beban"),("BPJS_JKM","Beban gaji per kelompok – BPJS TK JKM",1,"beban"),
 ("BPJS_JP","Beban gaji per kelompok – BPJS TK JP",1,"beban"),("IMBALAN","Beban imbalan kerja",1,"beban"),
 ("KIRIM","Beban penjualan – pengiriman",1,"beban"),("KOMISI","Beban penjualan – komisi",1,"beban"),
 ("PROMOSI","Beban penjualan – iklan dan promosi",1,"beban"),("LISTING","Beban penjualan – program dagang",1,"beban"),
 ("CKPN_BEBAN","Beban kerugian piutang",1,"beban"),("PENY","Beban penyusutan",1,"beban"),("PENY_ROU","Beban penyusutan aset hak guna",1,"beban"),
 ("BUNGA_SEWA","Beban bunga sewa",1,"beban"),("BUNGA_BANK","Beban bunga pinjaman bank",1,"beban"),("PDPT_BUNGA","Pendapatan bunga",1,"pendapatan"),
 ("LABA_JUAL_ASET","Laba rugi pelepasan aset tetap",1,"pendapatan"),("LAIN_LAIN","Pendapatan (beban) lain-lain",1,"pendapatan"),
 ("PROVISI_BEBAN","Beban provisi",1,"beban"),("PAJAK_KINI","Beban pajak kini",1,"beban"),("PAJAK_TANGGUHAN","Beban (manfaat) pajak tangguhan",1,"beban"),("JASA_MANAJEMEN","Beban jasa manajemen antarperusahaan",1,"beban"),
 ("ELIMINASI","Eliminasi antarperusahaan",1,"memo"),("MAP","Akun menurut pemetaan GL",1,"memo"),("AMORT_PREPAID","Beban amortisasi biaya dibayar di muka",1,"beban"),
 ("PENJUALAN","Penjualan – per produk",2,"pendapatan"),("POTONGAN","Potongan penjualan",2,"pendapatan"),("KLAIM","Klaim pelanggan",2,"pendapatan"),
 ("RETUR","Retur penjualan",2,"pendapatan"),("PDPT_SAMPINGAN","Penjualan produk sampingan dan produk KW",2,"pendapatan"),
 ("PERS_BAHAN","Persediaan bahan baku dan kemasan",2,"aset"),("PERS_WIP","Persediaan barang dalam proses",2,"aset"),
 ("PERS_JADI","Persediaan barang jadi",2,"aset"),("HPP","Beban pokok penjualan – per produk",2,"beban"),
 ("IDLE","Beban kapasitas menganggur",2,"beban"),("VARIANS","Varians produksi",2,"beban"),("AFKIR","Beban pokok – afkir dan kedaluwarsa",2,"beban"),
 ("ENERGI","Overhead – energi proses",2,"beban"),("JUAL_KHUSUS","Beban penjualan khusus engine",2,"beban"),
]:
    A(k,n,l,j)
GA=[("SEWA_KANTOR","Sewa kantor jangka pendek","Short-term office rent","LSE A"),("UTIL_KANTOR","Listrik dan air kantor","Office utilities","EXP E-B"),
    ("KOMUNIKASI","Telepon dan internet","Telephone and internet","EXP E-B"),("ATK","Alat tulis dan cetakan","Stationery and printing","EXP E-E"),
    ("PERJALANAN","Perjalanan dinas","Business travel","EXP E-C"),("PROFESIONAL","Jasa profesional","Professional fees","P2P F"),
    ("IZIN","Perizinan dan retribusi","Licences and levies","EXP E-E"),("ASURANSI","Asuransi non-pabrik","Non-factory insurance","ACR A"),
    ("TI","Langganan perangkat lunak dan TI","Software and IT subscriptions","ITGC G-E"),("PEML_KANTOR","Pemeliharaan kantor dan kendaraan","Office and vehicle upkeep","EXP E-E"),
    ("REPRESENTASI","Jamuan dan representasi","Entertainment","EXP E-E"),("SUMBANGAN","Sumbangan dan CSR","Donations and CSR","EXP E-E"),
    ("BANK","Biaya administrasi bank","Bank charges","TRS T-B"),("LAIN_UMUM","Beban umum lainnya","Other general expenses","EXP E-E")]
for k,n,_,_ in GA: A("GA_"+k,"Beban umum – "+n.lower(),1,"beban")
POOLS_TUNAI=[("LISTRIK","Listrik pabrik","Factory electricity","SEMI","JAM_MESIN","EXP E-B"),
    ("AIR","Air dan utilitas pabrik","Factory water and utilities","SEMI","JAM_MESIN","EXP E-B"),
    ("PEML_MESIN","Pemeliharaan mesin","Machinery maintenance","SEMI","JAM_MESIN","FA FA-E"),
    ("PEML_BANG","Pemeliharaan bangunan pabrik","Factory building maintenance","TETAP","LUAS","FA FA-E"),
    ("RT_PABRIK","Rumah tangga pabrik","Factory housekeeping","TETAP","JAM_ORANG","EXP E-E"),
    ("MUTU","Mutu, laboratorium, sanitasi","Quality, lab, sanitation","TETAP","VOL_OUTPUT","PRD PR-F"),
    ("ASURANSI_PABRIK","Asuransi pabrik","Factory insurance","TETAP","JAM_MESIN","ACR A")]
for k,n,*_ in POOLS_TUNAI: A("OVH_"+k,"Overhead pabrik – "+n.lower(),2,"beban")

# ======================= LAPIS 1 UMUM =======================
T="L1"
R(T,"L1.0.NOL",0,"Konstanta nol","Zero","-","KONSTANTA","MEMO",cat="Konstanta konversi, bukan asumsi bisnis")
R(T,"L1.0.SATU",0,"Konstanta satu","One","-","KONSTANTA","MEMO",cat="Persen disimpan sebagai pecahan")
R(T,"L1.0.BULAN_PER_TAHUN",0,"Bulan per tahun","Months per year","-","KONSTANTA","MEMO")
R(T,"L1.0.GRAM_PER_KG",0,"Gram per kilogram","Grams per kilogram","-","KONSTANTA","MEMO")

R(T,"L1.1.PERIODE",1,"Periode (bulan)","Period (month)","bulan","DIMENSI","TEKS",cat="Kolom waktu; tiap bulan bertanda AKTUAL atau BP")
R(T,"L1.1.STATUS",1,"Status periode","Period status","teks","ASUMSI","TEKS",langkah="FSCP FS-K",cat="AKTUAL sampai bulan tutup buku terakhir, BP sesudahnya; penjaga baris aktual, dibaca engine")
R(T,"L1.1.HARI_KAL",1,"Hari kalender","Calendar days","hari","RUMUS","KUANTITAS","HARI_DALAM_BULAN(L1.1.PERIODE)")
R(T,"L1.1.HARI_LIBUR",1,"Hari libur dan hari tidak bekerja","Non-working days","hari","ASUMSI","KUANTITAS",langkah="PAY P-B",cat="Kalender libur nasional dan kebijakan hari kerja; dibaca engine")
R(T,"L1.1.HARI_KERJA",1,"Hari kerja","Working days","hari","RUMUS","KUANTITAS","L1.1.HARI_KAL - L1.1.HARI_LIBUR")
R(T,"L1.1.INFLASI",1,"Inflasi bulanan","Monthly inflation","%","ASUMSI","TARIF",langkah="LAP L-B",cat="Proyeksi resmi atau konsensus")
R(T,"L1.1.IDX_INFL",1,"Indeks inflasi kumulatif","Inflation index","indeks","RUMUS","TARIF","INDEKS_KUMULATIF(L1.1.INFLASI)")
R(T,"L1.1.NAIK_UPAH",1,"Kenaikan upah minimum","Minimum wage adjustment","%","ASUMSI","TARIF",langkah="PAY P-D",cat="Diisi pada bulan berlakunya upah minimum")
R(T,"L1.1.IDX_UPAH",1,"Indeks upah kumulatif","Wage index","indeks","RUMUS","TARIF","INDEKS_KUMULATIF(L1.1.NAIK_UPAH)")
R(T,"L1.1.KURS",1,"Kurs Rp per USD","IDR per USD","Rp/USD","ASUMSI","TARIF",langkah="FSCP FS-E")

R(T,"L1.7.BIAYA_VAR",7,"Biaya variabel atas penjualan","Variable cost of sales","Rp","RUMUS","MEMO","L2.IF.HPP_VAR + JUMLAH_c(L1.8.KIRIM[c]) + JUMLAH_c(L1.8.KOMISI[c])",fsli="Analisis")
R(T,"L1.7.BIAYA_TETAP",7,"Biaya tetap dan semi tetap","Fixed and semi-fixed cost","Rp","RUMUS","MEMO","L1.15.HPP + L1.15.BEBAN_JUAL + L1.15.BEBAN_UMUM - L1.7.BIAYA_VAR",fsli="Analisis")
R(T,"L1.7.KONTRIBUSI",7,"Margin kontribusi","Contribution margin","Rp","RUMUS","MEMO","L1.15.PENDAPATAN - L1.7.BIAYA_VAR",fsli="Analisis")
R(T,"L1.7.RASIO_KONTRIB",7,"Rasio kontribusi","Contribution ratio","%","RUMUS","TARIF","L1.7.KONTRIBUSI / L1.15.PENDAPATAN")
R(T,"L1.7.BEP_RP",7,"Titik impas pendapatan","Break-even revenue","Rp","RUMUS","MEMO","L1.7.BIAYA_TETAP / L1.7.RASIO_KONTRIB",fsli="Analisis")
R(T,"L1.7.DOL",7,"Leverage operasi","Degree of operating leverage","x","RUMUS","TARIF","L1.7.KONTRIBUSI / L1.15.EBIT")
R(T,"L1.7.MOS",7,"Margin keamanan","Margin of safety","%","RUMUS","TARIF","(L1.15.PENDAPATAN - L1.7.BEP_RP) / L1.15.PENDAPATAN")

R(T,"L1.8.KIRIM_UNIT",8,"Biaya kirim per unit terjual","Delivery cost per unit","Rp/unit","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="R2C R-E")
R(T,"L1.8.KIRIM",8,"Beban pengiriman","Delivery expenses","Rp","RUMUS","ARUS","L2.IF.VOL_JUAL[c] * L1.8.KIRIM_UNIT[c]",dim="c",sifat="VAR",fsli="Beban penjualan – pengiriman",akun="KIRIM")
R(T,"L1.8.KOMISI_PCT",8,"Komisi penjualan","Sales commission","%","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="PAY P-D")
R(T,"L1.8.KOMISI",8,"Beban komisi","Commission expense","Rp","RUMUS","ARUS","L2.IF.PDPT_NETO[c] * L1.8.KOMISI_PCT[c]",dim="c",sifat="VAR",fsli="Beban penjualan – komisi",akun="KOMISI")
R(T,"L1.8.PROMOSI_DASAR",8,"Promosi dan iklan, dasar harga awal","Advertising base","Rp","ASUMSI","MEMO",sifat="TETAP",langkah="EXP E-A")
R(T,"L1.8.PROMOSI",8,"Promosi dan iklan","Advertising and promotion","Rp","RUMUS","ARUS","L1.8.PROMOSI_DASAR * L1.1.IDX_INFL",sifat="TETAP",fsli="Beban penjualan – promosi",akun="PROMOSI")
R(T,"L1.8.LISTING",8,"Biaya pajang dan listing","Listing and display fees","Rp","ASUMSI","ARUS",dim="c",sifat="SEMI",langkah="R2C R-B",fsli="Beban penjualan – program dagang",akun="LISTING",cat="Hanya bila tidak dipotong dari pendapatan")
R(T,"L1.8.SDM_JUAL",8,"Biaya SDM penjualan","Sales staff cost","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=JUAL]",sifat="TETAP",fsli="Beban penjualan – gaji")
R(T,"L1.8.PENY_JUAL",8,"Penyusutan aset penjualan","Selling depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=JUAL] + L1.12.PENY_ROU_TUJUAN[u=JUAL]",sifat="TETAP",fsli="Beban penjualan – penyusutan")
R(T,"L1.8.TOTAL",8,"Beban penjualan dan distribusi","Selling and distribution expenses","Rp","RUMUS","SUBTOTAL",
  "JUMLAH_c(L1.8.KIRIM[c]) + JUMLAH_c(L1.8.KOMISI[c]) + L1.8.PROMOSI + JUMLAH_c(L1.8.LISTING[c]) + L1.8.SDM_JUAL + L1.8.PENY_JUAL + L1.14.CKPN_BEBAN + L2.IF.BEBAN_JUAL_ENGINE",fsli="Beban penjualan")

R(T,"L1.9.KELOMPOK",9,"Kelompok SDM","Workforce group","daftar","DIMENSI","TEKS",dim="k",cat="LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM")
R(T,"L1.9.HC_DASAR",9,"Karyawan bulanan yang diisi langsung","Monthly-paid headcount entered directly","orang","ASUMSI","KUANTITAS",dim="k",langkah="PAY P-A",src="Data induk karyawan",cat="Pekerja harian dan borongan dihitung di blok engine")
R(T,"L1.9.HC_KHUSUS",9,"Karyawan bulanan yang dihitung lapis khusus","Monthly-paid headcount derived by specific layer","orang","ASUMSI","KUANTITAS",dim="k",langkah="PAY P-A",cat="diisi lapis khusus bila ada, mis. tenaga penjualan per rute atau teknisi per bengkel; kosong bila tidak ada")
R(T,"L1.9.HC",9,"Karyawan bulanan","Monthly-paid headcount","orang","RUMUS","KUANTITAS","L1.9.HC_DASAR[k] + L1.9.HC_KHUSUS[k]",dim="k")
R(T,"L1.9.GAJI_POKOK",9,"Gaji pokok per orang","Base pay per head","Rp/orang","ASUMSI","TARIF",dim="k",sifat="TETAP",langkah="PAY P-D")
R(T,"L1.9.TUNJANGAN",9,"Tunjangan tetap per orang","Fixed allowances per head","Rp/orang","ASUMSI","TARIF",dim="k",sifat="TETAP",langkah="PAY P-D")
R(T,"L1.9.LEMBUR_PCT",9,"Lembur terhadap gaji","Overtime share of pay","%","ASUMSI","TARIF",dim="k",sifat="SEMI",langkah="PAY P-B")
R(T,"L1.9.DASAR_UPAH",9,"Dasar upah per orang setelah indeks","Indexed pay per head","Rp/orang","RUMUS","TARIF","(L1.9.GAJI_POKOK[k] + L1.9.TUNJANGAN[k]) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",dim="k")
R(T,"L1.9.GAJI_BULANAN",9,"Gaji, tunjangan, dan lembur","Salaries, allowances, overtime","Rp","RUMUS","ARUS","L1.9.HC[k] * L1.9.DASAR_UPAH[k] * (L1.0.SATU + L1.9.LEMBUR_PCT[k])",dim="k",sifat="TETAP",fsli="Gaji dan upah",akun="GAJI_POKOK")
R(T,"L1.9.TARIF_JAM_HARIAN",9,"Tarif upah harian per jam","Daily worker hourly rate","Rp/jam","ASUMSI","TARIF",langkah="PAY P-C",sifat="VAR",cat="Hanya dibaca engine yang memakai pekerja harian")
R(T,"L1.9.UPAH_HARIAN",9,"Upah harian dan borongan","Daily and piece-rate wages","Rp","RUMUS","ARUS","JIKA(SAMA(k, LANGSUNG), L2.IF.UPAH_VARIABEL, L1.0.NOL)",dim="k",sifat="VAR",fsli="Gaji dan upah – upah harian",akun="UPAH_HARIAN",cat="Hanya kelompok LANGSUNG")
R(T,"L1.9.FAKTOR_THR",9,"THR dalam kelipatan gaji","THR multiple","x","ASUMSI","TARIF",dim="k",langkah="PAY P-D")
R(T,"L1.9.BULAN_THR",9,"Bulan pembayaran THR","THR payment month","bulan","ASUMSI","TEKS",langkah="PAY P-D")
R(T,"L1.9.THR",9,"Akrual THR","THR accrual","Rp","RUMUS","ARUS","L1.9.HC[k] * L1.9.DASAR_UPAH[k] * L1.9.FAKTOR_THR[k] / L1.0.BULAN_PER_TAHUN",dim="k",sifat="TETAP",fsli="Gaji dan upah – THR",akun="THR")
R(T,"L1.9.BAYAR_THR",9,"Pembayaran THR","THR paid","Rp","RUMUS","ARUS","JIKA(SAMA(BULAN_KE(L1.1.PERIODE), L1.9.BULAN_THR), AWAL(L1.9.UTANG_THR[k]) + L1.9.THR[k], L1.0.NOL)",dim="k",fsli="Arus kas operasi",akun="UTANG_THR")
R(T,"L1.9.HARI_BAYAR_GAJI",9,"Hari gaji dan upah belum dibayar pada akhir bulan","Days of payroll unpaid at month end","hari","ASUMSI","KUANTITAS",langkah="PAY P-E")
R(T,"L1.9.UTANG_GAJI",9,"Utang gaji dan upah","Payroll payable","Rp","RUMUS","SALDO","(L1.9.GAJI_BULANAN[k] + L1.9.UPAH_HARIAN[k]) * L1.9.HARI_BAYAR_GAJI / L1.1.HARI_KAL",dim="k",fsli="Utang gaji",akun="UTANG_GAJI",cat="Potongan PPh karyawan dan iuran bagian karyawan belum dipisah")
R(T,"L1.9.HARI_BAYAR_BPJS",9,"Hari iuran BPJS belum disetor pada akhir bulan","Days of social security unpaid at month end","hari","ASUMSI","KUANTITAS",langkah="PAY P-E")
R(T,"L1.9.UTANG_BPJS",9,"Utang iuran BPJS bagian perusahaan","Social security payable","Rp","RUMUS","SALDO","(L1.9.KES[k] + L1.9.JHT[k] + L1.9.JKK[k] + L1.9.JKM[k] + L1.9.JP[k]) * L1.9.HARI_BAYAR_BPJS / L1.1.HARI_KAL",dim="k",fsli="Utang BPJS",akun="UTANG_BPJS",cat="Pekerja harian dan borongan belum dihitung iurannya")
R(T,"L1.9.UTANG_THR",9,"Utang THR","THR payable","Rp","RUMUS","SALDO","AWAL(L1.9.UTANG_THR[k]) + L1.9.THR[k] - L1.9.BAYAR_THR[k]",dim="k",fsli="Beban akrual – THR",akun="UTANG_THR")
R(T,"L1.9.FAKTOR_BONUS",9,"Bonus dalam kelipatan gaji","Bonus multiple","x","ASUMSI","TARIF",dim="k",langkah="ACR E")
R(T,"L1.9.BULAN_BONUS",9,"Bulan pembayaran bonus","Bonus payment month","bulan","ASUMSI","TEKS",langkah="ACR E")
R(T,"L1.9.BONUS",9,"Akrual bonus","Bonus accrual","Rp","RUMUS","ARUS","L1.9.HC[k] * L1.9.DASAR_UPAH[k] * L1.9.FAKTOR_BONUS[k] / L1.0.BULAN_PER_TAHUN",dim="k",sifat="SEMI",fsli="Gaji dan upah – bonus",akun="BONUS")
R(T,"L1.9.BAYAR_BONUS",9,"Pembayaran bonus","Bonus paid","Rp","RUMUS","ARUS","JIKA(SAMA(BULAN_KE(L1.1.PERIODE), L1.9.BULAN_BONUS), AWAL(L1.9.UTANG_BONUS[k]) + L1.9.BONUS[k], L1.0.NOL)",dim="k",fsli="Arus kas operasi",akun="UTANG_BONUS")
R(T,"L1.9.UTANG_BONUS",9,"Utang bonus","Bonus payable","Rp","RUMUS","SALDO","AWAL(L1.9.UTANG_BONUS[k]) + L1.9.BONUS[k] - L1.9.BAYAR_BONUS[k]",dim="k",fsli="Beban akrual – bonus",akun="UTANG_BONUS")
for kode,nm,en in [("KES","BPJS Kesehatan","BPJS health"),("JHT","BPJS TK JHT","BPJS old-age savings"),("JKK","BPJS TK JKK","BPJS work accident"),("JKM","BPJS TK JKM","BPJS death"),("JP","BPJS TK JP","BPJS pension")]:
    R(T,f"L1.9.TARIF_{kode}",9,f"Tarif {nm} porsi pemberi kerja",f"{en} employer rate","%","ASUMSI","TARIF",langkah="PAY P-D",cat="Menurut peraturan; JKK menurut kelompok risiko")
    R(T,f"L1.9.BATAS_{kode}",9,f"Batas atas dasar iuran {nm}",f"{en} wage cap","Rp/orang","ASUMSI","TARIF",langkah="PAY P-D",cat="Kosong berarti tanpa batas (MIN_BATAS)")
    R(T,f"L1.9.{kode}",9,nm,en,"Rp","RUMUS","ARUS",f"L1.9.HC[k] * MIN_BATAS(L1.9.DASAR_UPAH[k], L1.9.BATAS_{kode}) * L1.9.TARIF_{kode}",dim="k",sifat="TETAP",fsli="Gaji dan upah – BPJS",akun="BPJS_"+kode,cat="Iuran pekerja harian belum dihitung (daftar belum selesai)")
R(T,"L1.9.IMBALAN_KERJA",9,"Beban imbalan pascakerja","Post-employment benefit expense","Rp","ASUMSI","ARUS",sifat="TETAP",langkah="PAY P-H",fsli="Beban umum – imbalan kerja",akun="IMBALAN",cat="Dari laporan aktuaria, dibagi per bulan")
R(T,"L1.9.BAYAR_PESANGON",9,"Pembayaran pesangon","Severance paid","Rp","ASUMSI","ARUS",langkah="PAY P-H",fsli="Liabilitas imbalan kerja",akun="LIAB_IMBALAN")
R(T,"L1.9.UKUR_ULANG",9,"Kerugian (keuntungan) pengukuran kembali imbalan kerja","Remeasurement loss (gain) on employee benefits","Rp","ASUMSI","ARUS",langkah="PAY P-H",fsli="Penghasilan komprehensif lain",akun="LIAB_IMBALAN",src="Laporan aktuaria",cat="Diisi pada bulan laporan aktuaria; positif menambah liabilitas dan mengurangi OCI")
R(T,"L1.9.LIAB_IMBALAN",9,"Liabilitas imbalan kerja","Employee benefit liability","Rp","RUMUS","SALDO","AWAL(L1.9.LIAB_IMBALAN) + L1.9.IMBALAN_KERJA - L1.9.BAYAR_PESANGON + L1.9.UKUR_ULANG",fsli="Liabilitas imbalan kerja",akun="LIAB_IMBALAN")
R(T,"L1.9.BIAYA_SDM",9,"Biaya SDM per kelompok","Workforce cost by group","Rp","RUMUS","SUBTOTAL",
  "L1.9.GAJI_BULANAN[k] + L1.9.UPAH_HARIAN[k] + L1.9.THR[k] + L1.9.BONUS[k] + L1.9.KES[k] + L1.9.JHT[k] + L1.9.JKK[k] + L1.9.JKM[k] + L1.9.JP[k]",dim="k",fsli="Gaji dan upah",
  cat="Jalur tunggal: LANGSUNG ke L2.E2.UPAH_PRODUK; TIDAK_LANGSUNG dan STAF_PABRIK ke pool; JUAL ke L1.8.SDM_JUAL; UMUM ke L1.10.SDM_UMUM")
R(T,"L1.9.CEK_SDM_BERSAMA",9,"Cek biaya bersama habis terbagi ke engine","Shared cost split check","Rp","CEK","MEMO","L2.IF.SDM_DISERAP - (L1.9.BIAYA_SDM[k=LANGSUNG] + L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] + L1.9.BIAYA_SDM[k=STAF_PABRIK] + L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK])",cat="Selisih berarti porsi biaya bersama antar-engine tidak utuh")
R(T,"L1.9.CEK_HC",9,"Cek operator cukup","Operator headcount check","orang","CEK","MEMO","MIN(L1.0.NOL, L1.9.HC[k=LANGSUNG] + L2.IF.HC_HARIAN - L2.IF.HC_BUTUH)",cat="Negatif berarti operator kurang")

R(T,"L1.10.DEPT",10,"Departemen","Department","daftar","DIMENSI","TEKS",dim="d",cat="Direksi; keuangan; SDM dan umum; TI; pengadaan")
R(T,"L1.10.TUJUAN",10,"Tujuan beban","Cost destination","daftar","DIMENSI","TEKS",dim="u",cat="PABRIK; JUAL; UMUM")
for k,n,en,lk in GA:
    R(T,f"L1.10.{k}_DASAR",10,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",dim="d",sifat="TETAP",langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    R(T,f"L1.10.{k}",10,n,en,"Rp","RUMUS","ARUS",f"L1.10.{k}_DASAR[d] * L1.1.IDX_INFL",dim="d",sifat="TETAP",fsli="Beban umum dan administrasi",akun="GA_"+k)
R(T,"L1.10.TOTAL_TUNAI",10,"Beban umum tunai","Cash general expenses","Rp","RUMUS","SUBTOTAL"," + ".join(f"JUMLAH_d(L1.10.{k}[d])" for k,*_ in GA),fsli="Beban umum dan administrasi")
R(T,"L1.10.SDM_UMUM",10,"Biaya SDM kantor","Office staff cost","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=UMUM]",sifat="TETAP",fsli="Beban umum – gaji")
R(T,"L1.10.PENY_UMUM",10,"Penyusutan aset kantor","Office depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=UMUM] + L1.12.PENY_ROU_TUJUAN[u=UMUM]",sifat="TETAP",fsli="Beban umum – penyusutan")
R(T,"L1.10.TOTAL",10,"Beban umum dan administrasi","General and administrative expenses","Rp","RUMUS","SUBTOTAL",
  "L1.10.TOTAL_TUNAI + L1.10.SDM_UMUM + L1.10.PENY_UMUM + L1.9.IMBALAN_KERJA + L1.12.PREPAID_AMORT + L1.18.ALOKASI_DITERIMA",fsli="Beban umum dan administrasi")

R(T,"L1.11.ASET",11,"Daftar aset","Asset register","daftar","DIMENSI","TEKS",dim="a",langkah="FA FA-B",src="Register aset",cat="Tiap aset berlabel kelas (tanah, bangunan, mesin, peralatan, kendaraan, inventaris kantor) yang menentukan akun per kelas")
R(T,"L1.11.TUJUAN",11,"Tujuan beban penyusutan","Depreciation destination","teks","ASUMSI","TEKS",dim="a",langkah="FA FA-D",cat="PABRIK, JUAL, UMUM")
R(T,"L1.11.TGL",11,"Tanggal perolehan aset lama","Acquisition date","tanggal","AKTUAL","TEKS",dim="a",src="Register aset")
R(T,"L1.11.HARGA_AWAL",11,"Harga perolehan saldo awal","Opening cost","Rp","AKTUAL","SALDO",dim="a",fsli="Aset tetap",akun="ASET_TETAP",src="Register aset; GL")
R(T,"L1.11.AKUM_AWAL",11,"Akumulasi penyusutan saldo awal","Opening accumulated depreciation","Rp","AKTUAL","SALDO",dim="a",fsli="Aset tetap",akun="AKUM",src="Register aset; GL")
R(T,"L1.11.UMUR",11,"Umur manfaat","Useful life","bulan","ASUMSI","KUANTITAS",dim="a",langkah="FA FA-B")
R(T,"L1.11.NILAI_SISA",11,"Nilai sisa","Residual value","Rp","ASUMSI","MEMO",dim="a",langkah="FA FA-B")
R(T,"L1.11.CAPEX",11,"Pembayaran capex","Capex paid","Rp","ASUMSI","ARUS",dim="a",langkah="FA FA-A",fsli="Aset dalam penyelesaian",akun="ADP")
R(T,"L1.11.BULAN_SIAP",11,"Bulan siap pakai","In-service month","bulan","ASUMSI","TEKS",dim="a",langkah="FA FA-C")
R(T,"L1.11.RIL",11,"Reklasifikasi ke aset tetap","Transfer to fixed assets","Rp","RUMUS","ARUS","JIKA(SAMA(L1.1.PERIODE, L1.11.BULAN_SIAP[a]), AWAL(L1.11.ADP[a]) + L1.11.CAPEX[a], L1.0.NOL)",dim="a",fsli="Aset tetap",akun="ASET_TETAP")
R(T,"L1.11.ADP",11,"Aset dalam penyelesaian","Construction in progress","Rp","RUMUS","SALDO","AWAL(L1.11.ADP[a]) + L1.11.CAPEX[a] - L1.11.RIL[a]",dim="a",fsli="Aset dalam penyelesaian",akun="ADP")
R(T,"L1.11.BULAN_LEPAS",11,"Bulan pelepasan","Disposal month","bulan","ASUMSI","TEKS",dim="a",langkah="FA FA-F")
R(T,"L1.11.HASIL_JUAL",11,"Hasil pelepasan","Disposal proceeds","Rp","ASUMSI","ARUS",dim="a",langkah="FA FA-F",fsli="Arus kas investasi",akun="KAS")
R(T,"L1.11.HARGA_LEPAS",11,"Harga perolehan dilepas","Cost disposed","Rp","RUMUS","ARUS","JIKA(SAMA(L1.1.PERIODE, L1.11.BULAN_LEPAS[a]), AWAL(L1.11.HARGA[a]), L1.0.NOL)",dim="a",fsli="Aset tetap",akun="ASET_TETAP")
R(T,"L1.11.HARGA",11,"Harga perolehan","Cost","Rp","RUMUS","SALDO","JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.11.HARGA_AWAL[a], AWAL(L1.11.HARGA[a])) + L1.11.RIL[a] - L1.11.HARGA_LEPAS[a]",dim="a",fsli="Aset tetap",akun="ASET_TETAP")
R(T,"L1.11.TGL_MULAI",11,"Tanggal mulai susut","Depreciation start","tanggal","RUMUS","TEKS","JIKA(KOSONG(L1.11.TGL[a]), L1.11.BULAN_SIAP[a], L1.11.TGL[a])",dim="a")
R(T,"L1.11.PENY",11,"Penyusutan","Depreciation","Rp","RUMUS","ARUS","JIKA(SAMA(L1.11.HARGA[a], L1.0.NOL), L1.0.NOL, GARIS_LURUS(L1.11.HARGA[a] - L1.11.NILAI_SISA[a], L1.11.UMUR[a], L1.11.TGL_MULAI[a]))",dim="a",sifat="TETAP",fsli="Beban penyusutan",akun="PENY")
R(T,"L1.11.AKUM_LEPAS",11,"Akumulasi dilepas","Accumulated depreciation disposed","Rp","RUMUS","ARUS","JIKA(SAMA(L1.1.PERIODE, L1.11.BULAN_LEPAS[a]), AWAL(L1.11.AKUM[a]), L1.0.NOL)",dim="a",fsli="Aset tetap",akun="AKUM")
R(T,"L1.11.AKUM",11,"Akumulasi penyusutan","Accumulated depreciation","Rp","RUMUS","SALDO","JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.11.AKUM_AWAL[a], AWAL(L1.11.AKUM[a])) + L1.11.PENY[a] - L1.11.AKUM_LEPAS[a]",dim="a",fsli="Aset tetap",akun="AKUM")
R(T,"L1.11.KAS_LEPAS",11,"Kas dari pelepasan aset","Cash proceeds from asset disposal","Rp","RUMUS","MEMO","JIKA(SAMA(L1.1.PERIODE, L1.11.BULAN_LEPAS[a]), L1.11.HASIL_JUAL[a], L1.0.NOL)",dim="a",fsli="Arus kas investasi – hasil pelepasan aset")
R(T,"L1.11.LABA_JUAL",11,"Laba (rugi) pelepasan","Gain (loss) on disposal","Rp","RUMUS","ARUS","JIKA(SAMA(L1.1.PERIODE, L1.11.BULAN_LEPAS[a]), L1.11.HASIL_JUAL[a] - L1.11.HARGA_LEPAS[a] + L1.11.AKUM_LEPAS[a], L1.0.NOL)",dim="a",fsli="Pendapatan (beban) lain-lain",akun="LABA_JUAL_ASET")
R(T,"L1.11.NILAI_BUKU",11,"Nilai buku","Net book value","Rp","RUMUS","SUBTOTAL","L1.11.HARGA[a] - L1.11.AKUM[a]",dim="a",fsli="Aset tetap – bersih")
R(T,"L1.11.PENY_TUJUAN",11,"Penyusutan menurut tujuan","Depreciation by destination","Rp","RUMUS","SUBTOTAL","JUMLAH_a(L1.11.PENY[a: L1.11.TUJUAN=u])",dim="u",fsli="Beban penyusutan")
R(T,"L1.11.CEK_PENY_TUJUAN",11,"Cek penyusutan habis terbagi ke tujuan","Depreciation destination check","Rp","CEK","MEMO","JUMLAH_u(L1.11.PENY_TUJUAN[u]) - JUMLAH_a(L1.11.PENY[a])",cat="Selisih berarti ada aset bertujuan di luar daftar tujuan")
R(T,"L1.11.PENY_GL",11,"Penyusutan menurut GL","Depreciation per GL","Rp","AKTUAL","ARUS",fsli="Beban penyusutan",akun="PENY",src="Neraca saldo")
R(T,"L1.11.CEK_PENY",11,"Cek penyusutan register vs GL","Depreciation check","Rp","CEK","MEMO","JUMLAH_a(L1.11.PENY[a]) - L1.11.PENY_GL",cat="Hanya bulan AKTUAL")

R(T,"L1.12.SEWA",12,"Kontrak sewa","Lease contracts","daftar","DIMENSI","TEKS",dim="l",langkah="LSE A")
R(T,"L1.12.TUJUAN_SEWA",12,"Tujuan beban sewa","Lease destination","teks","ASUMSI","TEKS",dim="l",langkah="LSE A",cat="PABRIK, JUAL, UMUM")
R(T,"L1.12.MULAI_SEWA",12,"Bulan mulai sewa","Lease start","bulan","ASUMSI","TEKS",dim="l",langkah="LSE B")
R(T,"L1.12.MASA_SEWA",12,"Masa sewa","Lease term","bulan","ASUMSI","KUANTITAS",dim="l",langkah="LSE B")
R(T,"L1.12.BAYAR_SEWA",12,"Pembayaran sewa","Lease payments","Rp","ASUMSI","ARUS",dim="l",langkah="LSE C",fsli="Liabilitas sewa",akun="LIAB_SEWA")
R(T,"L1.12.DISKONTO",12,"Suku bunga inkremental tahunan","Incremental borrowing rate","%","ASUMSI","TARIF",dim="l",langkah="LSE B")
R(T,"L1.12.ROU_AWAL",12,"Pengukuran awal aset hak guna","ROU initial measurement","Rp","RUMUS","MEMO","NILAI_KINI(L1.12.BAYAR_SEWA[l], L1.12.DISKONTO[l] / L1.0.BULAN_PER_TAHUN, L1.12.MASA_SEWA[l])",dim="l",fsli="Aset hak guna")
R(T,"L1.12.ROU_TAMBAH",12,"Penambahan sewa baru","New lease recognised","Rp","RUMUS","ARUS","JIKA(SAMA(L1.1.PERIODE, L1.12.MULAI_SEWA[l]), L1.12.ROU_AWAL[l], L1.0.NOL)",dim="l",fsli="Aset hak guna",akun="ROU")
R(T,"L1.12.PENY_ROU",12,"Penyusutan aset hak guna","ROU depreciation","Rp","RUMUS","ARUS","GARIS_LURUS(L1.12.ROU_AWAL[l], L1.12.MASA_SEWA[l], L1.12.MULAI_SEWA[l])",dim="l",sifat="TETAP",fsli="Beban penyusutan – ROU",akun="PENY_ROU")
R(T,"L1.12.PENY_ROU_TUJUAN",12,"Penyusutan ROU menurut tujuan","ROU depreciation by destination","Rp","RUMUS","SUBTOTAL","JUMLAH_l(L1.12.PENY_ROU[l: L1.12.TUJUAN_SEWA=u])",dim="u",fsli="Beban penyusutan – ROU")
R(T,"L1.12.CEK_ROU_TUJUAN",12,"Cek penyusutan ROU habis terbagi","ROU destination check","Rp","CEK","MEMO","JUMLAH_u(L1.12.PENY_ROU_TUJUAN[u]) - JUMLAH_l(L1.12.PENY_ROU[l])")
R(T,"L1.12.ROU",12,"Aset hak guna","Right-of-use asset","Rp","RUMUS","SALDO","AWAL(L1.12.ROU[l]) + L1.12.ROU_TAMBAH[l] - L1.12.PENY_ROU[l]",dim="l",fsli="Aset hak guna",akun="ROU")
R(T,"L1.12.BUNGA_SEWA",12,"Bunga liabilitas sewa","Lease interest","Rp","RUMUS","ARUS","AWAL(L1.12.LIAB_SEWA[l]) * L1.12.DISKONTO[l] / L1.0.BULAN_PER_TAHUN",dim="l",fsli="Beban keuangan – sewa",akun="BUNGA_SEWA")
R(T,"L1.12.POKOK_SEWA",12,"Porsi pokok pembayaran sewa","Lease principal paid","Rp","RUMUS","MEMO","L1.12.BAYAR_SEWA[l] - L1.12.BUNGA_SEWA[l]",dim="l",fsli="Arus kas pendanaan")
R(T,"L1.12.LIAB_SEWA",12,"Liabilitas sewa","Lease liability","Rp","RUMUS","SALDO","AWAL(L1.12.LIAB_SEWA[l]) + L1.12.ROU_TAMBAH[l] + L1.12.BUNGA_SEWA[l] - L1.12.BAYAR_SEWA[l] + L1.12.REVAL_SEWA[l]",dim="l",fsli="Liabilitas sewa",akun="LIAB_SEWA")
R(T,"L1.12.FASILITAS",12,"Fasilitas pinjaman","Loan facilities","daftar","DIMENSI","TEKS",dim="f",langkah="TRS T-E")
R(T,"L1.12.JENIS",12,"Jenis fasilitas","Facility type","teks","ASUMSI","TEKS",dim="f",langkah="TRS T-E",cat="BERJANGKA atau REVOLVER")
R(T,"L1.12.PLAFON",12,"Plafon fasilitas","Facility limit","Rp","ASUMSI","MEMO",dim="f",langkah="TRS T-E")
R(T,"L1.12.CAIR",12,"Pencairan pinjaman berjangka","Term drawdowns","Rp","ASUMSI","ARUS",dim="f",langkah="TRS T-E",fsli="Pinjaman bank",akun="UTANG_BANK")
R(T,"L1.12.ANGSURAN",12,"Angsuran pokok","Principal repayment","Rp","ASUMSI","ARUS",dim="f",langkah="TRS T-E",fsli="Pinjaman bank",akun="UTANG_BANK",cat="Dari jadwal angsuran perjanjian")
R(T,"L1.12.BUNGA_PCT",12,"Suku bunga tahunan","Annual interest rate","%","ASUMSI","TARIF",dim="f",langkah="TRS T-E")
R(T,"L1.12.BUNGA",12,"Beban bunga pinjaman","Loan interest","Rp","RUMUS","ARUS","AWAL(L1.12.PINJAMAN[f]) * L1.12.BUNGA_PCT[f] / L1.0.BULAN_PER_TAHUN",dim="f",fsli="Beban keuangan – bunga",akun="BUNGA_BANK",cat="Dari saldo awal bulan agar tidak sirkular")
R(T,"L1.12.KAS_MIN",12,"Saldo kas minimum","Minimum cash","Rp","ASUMSI","MEMO",langkah="TRS T-D")
R(T,"L1.12.KAS_SEBELUM_REVOLVER",12,"Kas sebelum tarikan rekening koran","Cash before revolver","Rp","RUMUS","MEMO","AWAL(L1.15.KAS) + L1.15.AK_OPERASI + L1.15.AK_INVESTASI + L1.15.AK_PENDANAAN_DASAR + L1.12.EFEK_KURS_KAS",fsli="Kas dan setara kas")
R(T,"L1.12.REVOLVER",12,"Tarikan (pelunasan) rekening koran","Revolver draw (repayment)","Rp","RUMUS","ARUS",
  "MIN(MAKS(L1.12.KAS_MIN - L1.12.KAS_SEBELUM_REVOLVER, L1.0.NOL - AWAL(L1.12.PINJAMAN[f: L1.12.JENIS=REVOLVER])), L1.12.PLAFON[f: L1.12.JENIS=REVOLVER] - AWAL(L1.12.PINJAMAN[f: L1.12.JENIS=REVOLVER]))",
  dim="f",fsli="Pinjaman bank – rekening koran",akun="UTANG_BANK",cat="Hanya baris fasilitas REVOLVER; fasilitas lain kosong")
R(T,"L1.12.PINJAMAN",12,"Saldo pinjaman","Loan balance","Rp","RUMUS","SALDO","AWAL(L1.12.PINJAMAN[f]) + L1.12.CAIR[f] - L1.12.ANGSURAN[f] + L1.12.REVOLVER[f] + L1.12.REVAL_PINJAMAN[f]",dim="f",fsli="Pinjaman bank",akun="UTANG_BANK")
R(T,"L1.12.FAKTOR_KURS",12,"Perubahan kurs bulan ini","Exchange rate change factor","%","RUMUS","TARIF","JIKA(SAMA(AWAL(L1.1.KURS), L1.0.NOL), L1.0.NOL, L1.1.KURS / AWAL(L1.1.KURS) - L1.0.SATU)",cat="Tanpa efek bila kurs tidak diisi")
R(T,"L1.12.PORSI_VALAS",12,"Porsi saldo pinjaman dalam valas","Foreign-currency share of loan","%","ASUMSI","TARIF",dim="f",langkah="TRS T-I",cat="Kosong untuk pinjaman Rupiah")
R(T,"L1.12.REVAL_PINJAMAN",12,"Revaluasi pinjaman valas","Revaluation of foreign-currency loans","Rp","RUMUS","ARUS","AWAL(L1.12.PINJAMAN[f]) * L1.12.PORSI_VALAS[f] * L1.12.FAKTOR_KURS",dim="f",fsli="Utang bank",akun="UTANG_BANK",cat="Nonkas; lawannya selisih kurs")
R(T,"L1.12.PORSI_VALAS_SEWA",12,"Porsi liabilitas sewa dalam valas","Foreign-currency share of lease liability","%","ASUMSI","TARIF",dim="l",langkah="LSE B",cat="Kosong untuk sewa Rupiah")
R(T,"L1.12.REVAL_SEWA",12,"Revaluasi liabilitas sewa valas","Revaluation of foreign-currency lease liabilities","Rp","RUMUS","ARUS","AWAL(L1.12.LIAB_SEWA[l]) * L1.12.PORSI_VALAS_SEWA[l] * L1.12.FAKTOR_KURS",dim="l",fsli="Liabilitas sewa",akun="LIAB_SEWA",cat="Nonkas; lawannya selisih kurs")
R(T,"L1.12.PORSI_KAS_VALAS",12,"Porsi kas dalam valas","Foreign-currency share of cash","%","ASUMSI","TARIF",langkah="TRS T-I")
R(T,"L1.12.EFEK_KURS_KAS",12,"Efek perubahan kurs atas kas","Effect of exchange rate on cash","Rp","RUMUS","ARUS","AWAL(L1.15.KAS) * L1.12.PORSI_KAS_VALAS * L1.12.FAKTOR_KURS",fsli="Kas dan bank",akun="KAS",cat="Masuk kas langsung, tidak lewat arus kas operasi")
R(T,"L1.12.SELISIH_KURS",12,"Laba (rugi) selisih kurs","Foreign exchange gain (loss)","Rp","RUMUS","ARUS","L1.12.EFEK_KURS_KAS - JUMLAH_f(L1.12.REVAL_PINJAMAN[f]) - JUMLAH_l(L1.12.REVAL_SEWA[l])",fsli="Laba (rugi) selisih kurs",akun="SELISIH_KURS",cat="Piutang dan utang valas tercermin di saldo modal kerja")
R(T,"L1.12.DERIVATIF_NW",12,"Nilai wajar derivatif neto","Net derivative fair value","Rp","ASUMSI","SALDO",langkah="TRS T-I",fsli="Aset (liabilitas) derivatif",akun="DERIVATIF",src="Konfirmasi bank atau laporan penilai",cat="Negatif berarti liabilitas; di luar modal kerja")
R(T,"L1.12.DERIVATIF_KAS",12,"Kas penyelesaian derivatif diterima (dibayar)","Derivative settlement cash","Rp","ASUMSI","ARUS",langkah="TRS T-I",fsli="Aset (liabilitas) derivatif",akun="DERIVATIF",cat="Klasifikasi arus kas operasi")
R(T,"L1.12.DERIVATIF_UBAH",12,"Perubahan nilai wajar derivatif","Change in derivative fair value","Rp","RUMUS","MEMO","L1.12.DERIVATIF_NW - AWAL(L1.12.DERIVATIF_NW) + L1.12.DERIVATIF_KAS",fsli="Analisis")
R(T,"L1.12.PORSI_LINDUNG",12,"Porsi efektif lindung nilai arus kas","Effective cash-flow hedge portion","%","ASUMSI","TARIF",langkah="TRS T-I",cat="Kosong bila derivatif bukan lindung nilai; reklasifikasi saat item dilindungi memengaruhi laba rugi belum dimodelkan")
R(T,"L1.12.DERIVATIF_LR",12,"Laba (rugi) nilai wajar derivatif ke laba rugi","Derivative fair value gain (loss) in profit or loss","Rp","RUMUS","ARUS","L1.12.DERIVATIF_UBAH * (L1.0.SATU - L1.12.PORSI_LINDUNG)",fsli="Laba (rugi) perubahan nilai wajar derivatif",akun="DERIVATIF_LR")
R(T,"L1.12.KAS_DIBATASI_LAIN",12,"Kas dibatasi lain","Other restricted cash","Rp","ASUMSI","SALDO",langkah="TRS T-A",fsli="Kas dibatasi",akun="KAS_DIBATASI_LAIN",src="Rekening koran",cat="Cadangan pembayaran utang, jaminan reklamasi, dana pemulihan, dana ditahan bank; mutasinya arus kas investasi")
R(T,"L1.12.CEK_BUNGA_KAPITAL",12,"Bunga dikapitalisasi melebihi bunga pinjaman","Capitalised interest above borrowing cost","Rp","CEK","MEMO","L2.IF.BUNGA_DIKAPITALISASI - MIN(L2.IF.BUNGA_DIKAPITALISASI, JUMLAH_f(L1.12.BUNGA[f]))")
R(T,"L1.12.PREPAID_BAYAR",12,"Pembayaran di muka","Prepayments made","Rp","ASUMSI","ARUS",langkah="ACR A",fsli="Biaya dibayar di muka",akun="PREPAID")
R(T,"L1.12.MASA_MANFAAT",12,"Masa manfaat pembayaran di muka","Prepayment period","bulan","ASUMSI","KUANTITAS",langkah="ACR B")
# A-03 (T-03, K-65): saldo pembuka biaya dibayar di muka diamortisasi garis lurus selama sisa masanya (kosong = MASA_MANFAAT)
R(T,"L1.12.SISA_MASA_AWAL",12,"Sisa masa saldo pembuka biaya dibayar di muka","Remaining period of opening prepaid","bulan","ASUMSI","KUANTITAS",langkah="ACR B",cat="Kosong berarti sama dengan masa manfaat pembayaran di muka")
R(T,"L1.12.MASA_AWAL_EF",12,"Masa amortisasi saldo pembuka","Opening prepaid period used","bulan","RUMUS","KUANTITAS","JIKA(KOSONG(L1.12.SISA_MASA_AWAL), L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL)")
R(T,"L1.12.PREPAID_AMORT_AWAL",12,"Amortisasi saldo pembuka biaya dibayar di muka","Opening prepaid amortisation","Rp","RUMUS","MEMO",
  "MIN(JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L1.12.PREPAID_SALDO), AWAL(L1.12.PREPAID_SISA_AWAL)), JIKA(BULAN_PERTAMA(L1.1.PERIODE), JIKA(L1.12.MASA_AWAL_EF, AWAL(L1.12.PREPAID_SALDO) / L1.12.MASA_AWAL_EF, L1.0.NOL), AWAL(L1.12.PREPAID_AMORT_AWAL)))",
  fsli="Analisis",cat="Cicilan tetap saldo pembuka dibagi masa, berhenti saat sisa habis; masuk L1.12.PREPAID_AMORT")
R(T,"L1.12.PREPAID_SISA_AWAL",12,"Sisa saldo pembuka belum diamortisasi","Opening prepaid remaining","Rp","RUMUS","MEMO",
  "JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L1.12.PREPAID_SALDO), AWAL(L1.12.PREPAID_SISA_AWAL)) - L1.12.PREPAID_AMORT_AWAL",fsli="Analisis")
R(T,"L1.12.PREPAID_AMORT",12,"Amortisasi biaya dibayar di muka","Prepaid amortisation","Rp","RUMUS","ARUS","GARIS_LURUS(L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.1.PERIODE) + L1.12.PREPAID_AMORT_AWAL",fsli="Beban umum – amortisasi",akun="AMORT_PREPAID")
R(T,"L1.12.PREPAID_SALDO",12,"Biaya dibayar di muka","Prepaid expenses","Rp","RUMUS","SALDO","AWAL(L1.12.PREPAID_SALDO) + L1.12.PREPAID_BAYAR - L1.12.PREPAID_AMORT",fsli="Biaya dibayar di muka",akun="PREPAID")
R(T,"L1.12.HARI_AKRUAL",12,"Hari beban belum ditagih","Days of expenses accrued","hari","ASUMSI","KUANTITAS",langkah="ACR C")
R(T,"L1.12.AKRUAL",12,"Beban akrual","Accrued expenses","Rp","RUMUS","SALDO","(L1.10.TOTAL_TUNAI + L2.IF.OVH_TUNAI) * L1.12.HARI_AKRUAL / L1.1.HARI_KAL",fsli="Beban akrual",akun="AKRUAL")
R(T,"L1.12.PROVISI_BEBAN",12,"Pembentukan provisi","Provision charge","Rp","ASUMSI","ARUS",langkah="ACR F",fsli="Beban lain-lain – provisi",akun="PROVISI_BEBAN")
R(T,"L1.12.PROVISI_PAKAI",12,"Pemakaian provisi","Provision used","Rp","ASUMSI","ARUS",langkah="ACR F",fsli="Provisi",akun="PROVISI")
R(T,"L1.12.PROVISI",12,"Provisi","Provisions","Rp","RUMUS","SALDO","AWAL(L1.12.PROVISI) + L1.12.PROVISI_BEBAN - L1.12.PROVISI_PAKAI",fsli="Provisi",akun="PROVISI")

R(T,"L1.13.TARIF_PPH",13,"Tarif PPh badan","Corporate tax rate","%","ASUMSI","TARIF",langkah="TAX T-H",cat="Termasuk fasilitas tarif bila memenuhi syarat")
R(T,"L1.13.KOREKSI",13,"Koreksi fiskal","Fiscal adjustments","Rp","ASUMSI","MEMO",langkah="TAX T-H",cat="Beban tidak dapat dikurangkan, penghasilan final")
R(T,"L1.13.RUGI_FISKAL_AWAL",13,"Rugi fiskal dapat dikompensasi","Tax losses brought forward","Rp","ASUMSI","MEMO",langkah="TAX T-H")
R(T,"L1.13.PPH_YTD",13,"PPh badan tahun berjalan","Year-to-date income tax","Rp","RUMUS","MEMO","MAKS(YTD(L1.15.LSP) + YTD(L1.13.KOREKSI) + YTD(L2.IF.KOREKSI_FISKAL) - L1.13.RUGI_FISKAL_AWAL, L1.0.NOL) * L1.13.TARIF_PPH",fsli="Beban pajak penghasilan")
R(T,"L1.13.PPH",13,"Beban PPh badan bulan ini","Income tax expense","Rp","RUMUS","ARUS","L1.13.PPH_YTD - SEBELUM_YTD(L1.13.PPH_YTD)",fsli="Beban pajak penghasilan",akun="PAJAK_KINI")
R(T,"L1.13.PPH25",13,"Angsuran PPh 25","Monthly tax instalment","Rp","ASUMSI","ARUS",langkah="TAX T-G",fsli="Pajak dibayar di muka",akun="PPH25")
R(T,"L1.13.BAYAR_PPH29",13,"Pelunasan PPh 29","Annual tax settlement","Rp","ASUMSI","ARUS",langkah="TAX T-H",fsli="Utang pajak",akun="UTANG_PPH")
R(T,"L1.13.PAJAK_TANGGUHAN_SALDO",13,"Aset (liabilitas) pajak tangguhan neto","Net deferred tax asset (liability)","Rp","ASUMSI","SALDO",langkah="TAX T-D",fsli="Aset pajak tangguhan",akun="ASET_PAJAK_TANGGUHAN",cat="Negatif berarti liabilitas; diisi dari rekonsiliasi beda temporer")
R(T,"L1.13.PAJAK_TANGGUHAN",13,"Beban (manfaat) pajak tangguhan","Deferred tax expense (benefit)","Rp","RUMUS","ARUS","AWAL(L1.13.PAJAK_TANGGUHAN_SALDO) - L1.13.PAJAK_TANGGUHAN_SALDO",fsli="Beban pajak penghasilan – tangguhan",akun="PAJAK_TANGGUHAN")
R(T,"L1.13.UTANG_PPH",13,"Utang (lebih bayar) PPh badan","Income tax payable","Rp","RUMUS","SALDO","AWAL(L1.13.UTANG_PPH) + L1.13.PPH - L1.13.PPH25 - L1.13.BAYAR_PPH29",fsli="Utang pajak",akun="UTANG_PPH",cat="Negatif berarti lebih bayar; pajak tangguhan belum dimodelkan")
R(T,"L1.13.PPH_FINAL",13,"Beban PPh final","Final income tax expense","Rp","RUMUS","ARUS","L2.IF.PPH_FINAL_BEBAN",fsli="Beban pajak final",akun="PPH_FINAL",cat="Dihitung engine menurut jenis penghasilan dan tarifnya")
R(T,"L1.13.SALDO_PPH_FINAL",13,"Utang (dibayar di muka) PPh final","Final tax payable (prepaid)","Rp","RUMUS","SALDO","AWAL(L1.13.SALDO_PPH_FINAL) + L2.IF.PPH_FINAL_BEBAN - L2.IF.PPH_FINAL_SETOR",fsli="Utang pajak final",akun="UTANG_PPH_FINAL",cat="Negatif berarti pajak final dibayar di muka (disetor atas kas sebelum pendapatan diakui)")
R(T,"L1.13.TARIF_PPN",13,"Tarif PPN","VAT rate","%","ASUMSI","TARIF",langkah="TAX T-B")
R(T,"L1.13.PORSI_KENA_PPN",13,"Porsi penjualan kena PPN","Share of sales subject to VAT","%","ASUMSI","TARIF",dim="c",langkah="TAX T-B")
R(T,"L1.13.PORSI_PPN_MASUKAN",13,"Porsi pembelian dengan PPN dapat dikreditkan","Share of purchases with creditable VAT","%","ASUMSI","TARIF",langkah="TAX T-C")
R(T,"L1.13.PPN_KELUARAN",13,"PPN keluaran","Output VAT","Rp","RUMUS","ARUS","(JUMLAH_c(L2.IF.DASAR_PPN[c] * L1.13.PORSI_KENA_PPN[c]) + L2.IF.PDPT_SAMPINGAN) * L1.13.TARIF_PPN",fsli="Utang PPN",akun="UTANG_PPN")
R(T,"L1.13.DASAR_BELI_LAIN",13,"Pembelian non-bahan kena PPN","Non-material purchases","Rp","RUMUS","SUBTOTAL","L1.10.TOTAL_TUNAI + L2.IF.OVH_TUNAI + JUMLAH_c(L1.8.KIRIM[c]) + L1.8.PROMOSI + JUMLAH_c(L1.8.LISTING[c]) + L2.IF.BEBAN_JUAL_ENGINE - L2.IF.BEBAN_JUAL_NONKAS",fsli="Dasar PPN masukan")
R(T,"L1.13.PPN_MASUKAN",13,"PPN masukan","Input VAT","Rp","RUMUS","ARUS","(L2.IF.BELI - L2.IF.PDPT_INTERNAL + L1.13.DASAR_BELI_LAIN + JUMLAH_a(L1.11.CAPEX[a]) + L2.IF.DASAR_PPN_MASUKAN) * L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN",fsli="PPN masukan",akun="PPN_MASUK")
R(T,"L1.13.SETOR_PPN",13,"Setoran PPN","VAT paid","Rp","RUMUS","ARUS","MAKS(AWAL(L1.13.SALDO_PPN), L1.0.NOL)",fsli="Utang PPN",akun="UTANG_PPN",cat="Saldo kurang bayar bulan lalu disetor bulan ini")
R(T,"L1.13.SALDO_PPN",13,"Saldo PPN kurang (lebih) bayar","Net VAT balance","Rp","RUMUS","SALDO","AWAL(L1.13.SALDO_PPN) + L1.13.PPN_KELUARAN - L1.13.PPN_MASUKAN - L1.13.SETOR_PPN",fsli="Utang PPN",akun="UTANG_PPN")
R(T,"L1.13.OCI_UKUR_ULANG",13,"OCI pengukuran kembali imbalan kerja","OCI from remeasurement","Rp","RUMUS","ARUS","L1.0.NOL - L1.9.UKUR_ULANG",fsli="Penghasilan komprehensif lain",akun="AKUM_OCI")
R(T,"L1.13.OCI_LINDUNG",13,"OCI lindung nilai arus kas","OCI from cash-flow hedges","Rp","RUMUS","ARUS","L1.12.DERIVATIF_UBAH * L1.12.PORSI_LINDUNG",fsli="Penghasilan komprehensif lain",akun="AKUM_OCI")
R(T,"L1.13.OCI",13,"Penghasilan komprehensif lain","Other comprehensive income","Rp","RUMUS","SUBTOTAL","L1.13.OCI_UKUR_ULANG + L1.13.OCI_LINDUNG + L2.IF.OCI_INVESTASI",fsli="Penghasilan komprehensif lain")
R(T,"L1.13.AKUM_OCI",13,"Akumulasi penghasilan komprehensif lain","Accumulated other comprehensive income","Rp","RUMUS","SALDO","AWAL(L1.13.AKUM_OCI) + L1.13.OCI",fsli="Penghasilan komprehensif lain – akumulasi",akun="AKUM_OCI",cat="Pemindahan ke saldo laba saat pelepasan investasi NW_OCI belum dimodelkan")
R(T,"L1.13.SETOR_MODAL",13,"Setoran modal","Capital injection","Rp","ASUMSI","ARUS",langkah="EQ A",fsli="Modal disetor",akun="MODAL")
R(T,"L1.13.DIVIDEN",13,"Dividen dibayar","Dividends paid","Rp","ASUMSI","ARUS",langkah="EQ C",fsli="Saldo laba",akun="SALDO_LABA")
R(T,"L1.13.MODAL",13,"Modal disetor","Share capital","Rp","RUMUS","SALDO","AWAL(L1.13.MODAL) + L1.13.SETOR_MODAL",fsli="Modal disetor",akun="MODAL")
R(T,"L1.13.SALDO_LABA",13,"Saldo laba","Retained earnings","Rp","RUMUS","SALDO","AWAL(L1.13.SALDO_LABA) + L1.15.LABA_BERSIH - L1.13.DIVIDEN",fsli="Saldo laba",akun="SALDO_LABA")

R(T,"L1.14.DSO",14,"Hari piutang","Days sales outstanding","hari","ASUMSI","KUANTITAS",dim="c",langkah="R2C R-J",src="Umur piutang")
R(T,"L1.14.PIUTANG",14,"Piutang usaha termasuk PPN","Trade receivables incl. VAT","Rp","RUMUS","SALDO","L2.IF.DASAR_PIUTANG[c] * (L1.0.SATU + L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN) * L1.14.DSO[c] / L1.1.HARI_KAL",dim="c",fsli="Piutang usaha",akun="PIUTANG")
R(T,"L1.14.CKPN_PCT",14,"Tingkat kerugian kredit","Expected credit loss rate","%","ASUMSI","TARIF",dim="c",langkah="R2C R-K")
R(T,"L1.14.CKPN_SALDO",14,"Cadangan kerugian piutang","Credit loss allowance","Rp","RUMUS","SALDO","L1.14.PIUTANG[c] * L1.14.CKPN_PCT[c]",dim="c",fsli="Piutang usaha – cadangan",akun="CKPN")
R(T,"L1.14.CKPN_BEBAN",14,"Beban kerugian piutang","Credit loss expense","Rp","RUMUS","ARUS","JUMLAH_c(L1.14.CKPN_SALDO[c]) - AWAL(JUMLAH_c(L1.14.CKPN_SALDO[c]))",fsli="Beban penjualan – kerugian piutang",akun="CKPN_BEBAN",cat="Penghapusan piutang mengurangi piutang dan cadangan bersamaan tanpa laba rugi, jadi tidak perlu akun sendiri; pemulihan piutang yang sudah dihapus belum dimodelkan")
R(T,"L1.14.TALANGAN",14,"Dana talangan atas nama pelanggan per bulan","Disbursements on behalf of customers","Rp","ASUMSI","MEMO",langkah="R2C R-J",src="Buku talangan",cat="Bukan pendapatan dan bukan beban; diisi lapis khusus lewat masuk_ke")
R(T,"L1.14.HARI_TAGIH_TALANGAN",14,"Hari tagih dana talangan","Days to recover disbursements","hari","ASUMSI","KUANTITAS",langkah="R2C R-J",cat="diisi lapis khusus bila ada lewat masuk_ke")
R(T,"L1.14.PIUTANG_TALANGAN",14,"Piutang dana talangan","Disbursement receivables","Rp","RUMUS","SALDO","L1.14.TALANGAN * L1.14.HARI_TAGIH_TALANGAN / L1.1.HARI_KAL",fsli="Piutang lain-lain",akun="PIUTANG_TALANGAN")
R(T,"L1.14.DPO_BAHAN",14,"Hari utang pemasok bahan","Supplier payable days","hari","ASUMSI","KUANTITAS",langkah="P2P K")
R(T,"L1.14.UTANG_BAHAN",14,"Utang usaha bahan termasuk PPN","Trade payables incl. VAT","Rp","RUMUS","SALDO","(L2.IF.BELI - L2.IF.PDPT_INTERNAL) * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * L1.14.DPO_BAHAN / L1.1.HARI_KAL",fsli="Utang usaha",akun="UTANG_USAHA")
R(T,"L1.14.DPO_LAIN",14,"Hari utang opex","Other payable days","hari","ASUMSI","KUANTITAS",langkah="P2P K")
R(T,"L1.14.UTANG_LAIN",14,"Utang opex termasuk PPN","Other payables incl. VAT","Rp","RUMUS","SALDO","L1.13.DASAR_BELI_LAIN * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * L1.14.DPO_LAIN / L1.1.HARI_KAL",fsli="Utang lain-lain",akun="UTANG_LAIN",cat="Capex dicatat saat dibayar, jadi tidak ada utang capex; akrual mencakup hari sebelum faktur, utang ini hari sesudah faktur")
R(T,"L1.14.UM_PELANGGAN",14,"Uang muka pelanggan","Customer advances","Rp","ASUMSI","SALDO",dim="c",langkah="R2C R-D",fsli="Uang muka pelanggan",akun="UM_JUAL")
R(T,"L1.14.UM_PEMASOK",14,"Uang muka pemasok","Supplier advances","Rp","ASUMSI","SALDO",langkah="P2P J",fsli="Uang muka pembelian",akun="UM_BELI")

R(T,"L1.15.LAIN_LAIN",15,"Pendapatan (beban) lain-lain lainnya","Other income (expense)","Rp","ASUMSI","ARUS",langkah="FSCP FS-B",fsli="Lain-lain",akun="LAIN_LAIN")
R(T,"L1.15.PDPT_BUNGA",15,"Pendapatan bunga","Interest income","Rp","ASUMSI","ARUS",langkah="TRS T-B",fsli="Pendapatan keuangan",akun="PDPT_BUNGA")
LR=[("PENDAPATAN","Pendapatan bersih","Net revenue","JUMLAH_c(L2.IF.PDPT_NETO[c]) + L2.IF.PDPT_SAMPINGAN - L2.IF.PDPT_INTERNAL","Pendapatan"),
   ("HPP","Beban pokok penjualan","Cost of revenue","L2.IF.HPP - L2.IF.PDPT_INTERNAL","Beban pokok penjualan"),
   ("LABA_KOTOR","Laba kotor","Gross profit","L1.15.PENDAPATAN - L1.15.HPP","Laba kotor"),
   ("BEBAN_JUAL","Beban penjualan","Selling expenses","L1.8.TOTAL","Beban penjualan"),
   ("BEBAN_UMUM","Beban umum dan administrasi","G&A expenses","L1.10.TOTAL","Beban umum dan administrasi"),
   ("LAIN","Pendapatan (beban) lain-lain","Other income (expense)","JUMLAH_a(L1.11.LABA_JUAL[a]) + L1.15.LAIN_LAIN - L1.12.PROVISI_BEBAN + L2.IF.PL_LAIN + L1.12.DERIVATIF_LR","Lain-lain"),
   ("EBIT","Laba usaha","Operating profit","L1.15.LABA_KOTOR - L1.15.BEBAN_JUAL - L1.15.BEBAN_UMUM + L1.15.LAIN + L2.IF.PDPT_INVESTASI_USAHA","Laba usaha"),
   ("PENY_TOTAL","Penyusutan","Depreciation","JUMLAH_a(L1.11.PENY[a]) + JUMLAH_l(L1.12.PENY_ROU[l]) + L2.IF.PENY_LAIN","Memo"),
   ("EBITDA","Laba usaha sebelum penyusutan (EBITDA)","EBITDA","L1.15.EBIT + L1.15.PENY_TOTAL","Memo"),
   ("KEUANGAN","Beban keuangan bersih","Net finance cost","JUMLAH_f(L1.12.BUNGA[f]) + JUMLAH_l(L1.12.BUNGA_SEWA[l]) + L2.IF.BEBAN_KEUANGAN - L2.IF.BUNGA_DIKAPITALISASI - L1.15.PDPT_BUNGA - L1.12.SELISIH_KURS","Beban keuangan"),
   ("LSP","Laba sebelum pajak","Profit before tax","L1.15.EBIT - L1.15.KEUANGAN + L2.IF.PDPT_INVESTASI_LAIN","Laba sebelum pajak"),
   ("LABA_BERSIH","Laba bersih","Net profit","L1.15.LSP - L1.13.PPH - L1.13.PAJAK_TANGGUHAN - L1.13.PPH_FINAL","Laba bersih"),
   ("LABA_KOMPREHENSIF","Laba komprehensif","Total comprehensive income","L1.15.LABA_BERSIH + L1.13.OCI","Laba komprehensif")]
for k,n,e,f,fs in LR: R(T,f"L1.15.{k}",15,n,e,"Rp","RUMUS","SUBTOTAL",f,fsli=fs)
NR=[("KAS","Kas dan setara kas","Cash","AWAL(L1.15.KAS) + L1.15.ARUS_KAS_BERSIH + L1.12.EFEK_KURS_KAS","SALDO","KAS"),
   ("MK_ASET","Aset modal kerja","Working capital assets","JUMLAH_c(L1.14.PIUTANG[c]) - JUMLAH_c(L1.14.CKPN_SALDO[c]) + L2.IF.SALDO_PERSEDIAAN + L2.IF.ASET_OPS_LAIN + L1.14.PIUTANG_TALANGAN + L1.14.UM_PEMASOK + L1.12.PREPAID_SALDO + MAKS(L1.0.NOL - L1.13.SALDO_PPH_FINAL, L1.0.NOL)","SUBTOTAL",""),
   ("MK_LIAB","Liabilitas modal kerja","Working capital liabilities","L1.14.UTANG_BAHAN + L1.14.UTANG_LAIN + JUMLAH_c(L1.14.UM_PELANGGAN[c]) + L1.12.AKRUAL + JUMLAH_k(L1.9.UTANG_THR[k]) + JUMLAH_k(L1.9.UTANG_GAJI[k]) + JUMLAH_k(L1.9.UTANG_BPJS[k]) + JUMLAH_k(L1.9.UTANG_BONUS[k]) + L1.9.LIAB_IMBALAN + L1.13.UTANG_PPH + L1.13.SALDO_PPN + MAKS(L1.13.SALDO_PPH_FINAL, L1.0.NOL) + L1.12.PROVISI + L2.IF.LIAB_OPS_LAIN","SUBTOTAL",""),
   ("TOTAL_ASET","Jumlah aset","Total assets","L1.15.KAS + L1.15.MK_ASET + JUMLAH_a(L1.11.NILAI_BUKU[a]) + JUMLAH_a(L1.11.ADP[a]) + JUMLAH_l(L1.12.ROU[l]) + L2.IF.ASET_TETAP_LAIN + L1.13.PAJAK_TANGGUHAN_SALDO + L2.IF.INVESTASI + L2.IF.KAS_DIBATASI + L1.12.KAS_DIBATASI_LAIN + L1.12.DERIVATIF_NW","SUBTOTAL",""),
   ("TOTAL_LIAB","Jumlah liabilitas","Total liabilities","L1.15.MK_LIAB + JUMLAH_f(L1.12.PINJAMAN[f]) + JUMLAH_l(L1.12.LIAB_SEWA[l])","SUBTOTAL",""),
   ("EKUITAS","Ekuitas","Equity","L1.13.MODAL + L1.13.SALDO_LABA + L1.13.AKUM_OCI","SUBTOTAL","")]
for k,n,e,f,ars,ak in NR: R(T,f"L1.15.{k}",15,n,e,"Rp","RUMUS",ars,f,fsli=n,akun=ak)
CF=[("AK_OPERASI","Arus kas operasi","Operating cash flow","L1.15.LABA_BERSIH + L1.15.PENY_TOTAL + L1.13.PAJAK_TANGGUHAN - JUMLAH_a(L1.11.LABA_JUAL[a]) - L2.IF.LABA_LEPAS_LAIN - (L1.15.MK_ASET - AWAL(L1.15.MK_ASET)) + (L1.15.MK_LIAB - AWAL(L1.15.MK_LIAB)) + L1.13.OCI_UKUR_ULANG - L2.IF.NONKAS_INVESTASI - (L2.IF.KAS_DIBATASI - AWAL(L2.IF.KAS_DIBATASI)) - L1.12.SELISIH_KURS - L1.12.DERIVATIF_LR + L1.12.DERIVATIF_KAS"),
    ("AK_INVESTASI","Arus kas investasi","Investing cash flow","JUMLAH_a(L1.11.KAS_LEPAS[a]) - JUMLAH_a(L1.11.CAPEX[a]) - L2.IF.CAPEX_LAIN + L2.IF.PELEPASAN_LAIN + L2.IF.ARUS_INVESTASI_NETO - (L1.12.KAS_DIBATASI_LAIN - AWAL(L1.12.KAS_DIBATASI_LAIN))"),
    ("AK_PENDANAAN_DASAR","Arus kas pendanaan sebelum rekening koran","Financing before revolver","JUMLAH_f(L1.12.CAIR[f]) - JUMLAH_f(L1.12.ANGSURAN[f]) - JUMLAH_l(L1.12.POKOK_SEWA[l]) + L1.13.SETOR_MODAL - L1.13.DIVIDEN"),
    ("AK_PENDANAAN","Arus kas pendanaan","Financing cash flow","L1.15.AK_PENDANAAN_DASAR + JUMLAH_f(L1.12.REVOLVER[f])"),
    ("ARUS_KAS_BERSIH","Arus kas bersih","Net cash flow","L1.15.AK_OPERASI + L1.15.AK_INVESTASI + L1.15.AK_PENDANAAN")]
for k,n,e,f in CF: R(T,f"L1.15.{k}",15,n,e,"Rp","RUMUS","SUBTOTAL",f,fsli="Laporan arus kas")
R(T,"L1.15.CEK_NERACA",15,"Cek neraca seimbang","Balance sheet check","Rp","CEK","MEMO","L1.15.TOTAL_ASET - L1.15.TOTAL_LIAB - L1.15.EKUITAS",cat="Kas dibentuk dari arus kas, pos lain dari jadwalnya; selisih berarti ada pos yang hilang")

R(T,"L1.16.MAP_GL",16,"Pemetaan akun GL ke baris BP","GL-to-BP mapping","daftar","DIMENSI","TEKS",dim="n",langkah="FSCP FS-A",src="Bagan akun",cat="Kunci: akun templat TB berlapis")
R(T,"L1.16.POSISI",16,"Posisi normal akun","Normal balance","teks","AKTUAL","TEKS",dim="n",src="Bagan akun",cat="DEBIT atau KREDIT")
R(T,"L1.16.AKTUAL_GL",16,"Saldo atau mutasi GL","GL actuals","Rp","AKTUAL","SALDO",dim="n",fsli="Semua pos menurut pemetaan",akun="MAP",src="Neraca saldo bulanan",cat="Akun penampung mengikuti L1.16.MAP_GL")
R(T,"L1.16.SELISIH",16,"Selisih aktual vs BP","Actual vs plan variance","Rp","RUMUS","MEMO","L1.16.AKTUAL_GL[n] - BARIS_BP(L1.16.MAP_GL[n])",dim="n",fsli="Analisis")
R(T,"L1.16.CEK_TB",16,"Cek neraca saldo seimbang","Trial balance check","Rp","CEK","MEMO","JUMLAH_n(L1.16.AKTUAL_GL[n: L1.16.POSISI=DEBIT]) - JUMLAH_n(L1.16.AKTUAL_GL[n: L1.16.POSISI=KREDIT])")
R(T,"L1.16.CEK_TERPETAKAN",16,"Akun GL belum dipetakan","Unmapped GL accounts","akun","CEK","MEMO","HITUNG_KOSONG(L1.16.MAP_GL)")

for k,n,e in [("VOL","Perubahan volume","Volume change"),("HARGA","Perubahan harga jual","Price change"),("BAHAN","Perubahan harga bahan","Material price change"),("ENERGI","Perubahan harga energi","Energy price change"),("UPAH","Perubahan upah","Wage change")]:
    R(T,f"L1.17.SKEN_{k}",17,n,e,"%","ASUMSI","TARIF",langkah="LAP L-B",cat="Kosong pada skenario dasar; hanya dibaca engine")

R(T,"L1.18.ENTITAS",18,"Entitas","Entity","daftar","DIMENSI","TEKS",dim="e",langkah="IC IC-A",cat="Opsional; model terpisah per entitas")
R(T,"L1.18.BIAYA_BERSAMA",18,"Biaya bersama grup","Group shared cost","Rp","ASUMSI","MEMO",langkah="IC IC-E")
R(T,"L1.18.PORSI_ENTITAS",18,"Porsi entitas ini","This entity's share","%","ASUMSI","TARIF",langkah="IC IC-E")
R(T,"L1.18.ALOKASI_DITERIMA",18,"Alokasi biaya bersama diterima","Shared cost allocated in","Rp","RUMUS","ARUS","L1.18.BIAYA_BERSAMA * L1.18.PORSI_ENTITAS",sifat="TETAP",basis="PENDAPATAN",fsli="Beban umum – jasa manajemen",akun="JASA_MANAJEMEN")

# ======================= ANTARMUKA (kontrak) =======================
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
# ======================= ENGINE E2 =======================
T="L2-E2"; E="L2.E2"
ekspor_if(T,E,{"PDPT_NETO":f"JUMLAH_p({E}.PDPT_NETO[p,c])","DASAR_PIUTANG":f"JUMLAH_p({E}.PDPT_NETO[p,c])",
  "PDPT_SAMPINGAN":f"JUMLAH_p({E}.PDPT_GRADE2[p])","VOL_JUAL":f"JUMLAH_p({E}.VOL_JUAL_BP[p,c])",
  "HPP":f"JUMLAH_p({E}.HPP[p]) + {E}.IDLE + {E}.VARIANS + JUMLAH_p({E}.AFKIR[p])","HPP_VAR":f"JUMLAH_p({E}.HPP_VAR[p])",
  "BELI":f"JUMLAH_m({E}.BELI_RP[m])","SALDO_PERSEDIAAN":f"JUMLAH_m({E}.SALDO_BAHAN[m]) + JUMLAH_p({E}.SALDO_WIP[p]) + JUMLAH_p({E}.SALDO_JADI[p])",
  "ASET_OPS_LAIN":"L1.0.NOL","LIAB_OPS_LAIN":"L1.0.NOL","PL_LAIN":"L1.0.NOL",
  "UPAH_VARIABEL":f"{E}.UPAH_VARIABEL","HC_BUTUH":f"JUMLAH_s({E}.HC_STASIUN[s])","HC_HARIAN":f"{E}.HC_HARIAN",
  "OVH_TUNAI":f"{E}.POOL_TUNAI + JUMLAH_p({E}.ENERGI[p])","BEBAN_JUAL_ENGINE":f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c])"})
R(T,f"{E}.STASIUN",2,"Stasiun produksi","Production station","daftar","DIMENSI","TEKS",dim="s",langkah="PRD PR-E",cat="Urutan anggota = urutan proses dari hulu ke hilir")
R(T,f"{E}.LINI",2,"Jumlah lini per stasiun","Lines per station","lini","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-G")
R(T,f"{E}.KAP_JAM",2,"Kapasitas per jam per lini","Rated capacity per line-hour","unit/jam","ASUMSI","TARIF",dim="s",langkah="PRD PR-G",src="Spesifikasi mesin")
R(T,f"{E}.JAM_SHIFT",2,"Jam efektif per shift","Effective hours per shift","jam","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-G")
R(T,f"{E}.SHIFT",2,"Shift per hari","Shifts per day","shift","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-A")
R(T,f"{E}.HENTI_PCT",2,"Waktu henti dan changeover","Downtime and changeover","%","ASUMSI","TARIF",dim="s",langkah="PRD PR-G",src="Log waktu henti")
R(T,f"{E}.JAM_TERSEDIA",2,"Jam mesin tersedia","Available machine hours","jam","RUMUS","KUANTITAS",f"L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.LINI[s] * (L1.0.SATU - {E}.HENTI_PCT[s])",dim="s")
R(T,f"{E}.KAP_BULAN",2,"Kapasitas per bulan","Monthly capacity","unit","RUMUS","KUANTITAS",f"{E}.JAM_TERSEDIA[s] * {E}.KAP_JAM[s]",dim="s")
R(T,f"{E}.CEK_KAP_UNIT",2,"Cek kapasitas unit per bulan","Unit capacity check","unit","CEK","MEMO",f"MIN(L1.0.NOL, {E}.KAP_BULAN[s] - JUMLAH_p({E}.INPUT_STASIUN[p,s]))",dim="s",cat="Pembanding kapasitas terpasang; jam mesin per produk dipakai untuk biaya")
R(T,f"{E}.INPUT_STASIUN",2,"Unit masuk stasiun","Units entering station","unit","RUMUS","KUANTITAS",f"{E}.VOL_PROD[p] / PRODUK_HILIR_s(L1.0.SATU - {E}.REJECT_PCT[p,s])",dim="p,s",cat="Output bagus dibagi hasil bagus semua stasiun dari s ke hilir")
R(T,f"{E}.OUTPUT_STASIUN",2,"Unit keluar stasiun","Units leaving station","unit","RUMUS","KUANTITAS",f"{E}.INPUT_STASIUN[p,s] * (L1.0.SATU - {E}.REJECT_PCT[p,s])",dim="p,s")
R(T,f"{E}.JAM_MESIN_UNIT",2,"Jam mesin per unit masuk","Machine hours per unit","jam/unit","ASUMSI","TARIF",dim="p,s",langkah="PRD PR-B")
R(T,f"{E}.JAM_MESIN",2,"Jam mesin dibutuhkan","Machine hours required","jam","RUMUS","KUANTITAS",f"JUMLAH_p({E}.INPUT_STASIUN[p,s] * {E}.JAM_MESIN_UNIT[p,s])",dim="s")
R(T,f"{E}.JAM_MESIN_P",2,"Jam mesin per produk","Machine hours by product","jam","RUMUS","KUANTITAS",f"JUMLAH_s({E}.INPUT_STASIUN[p,s] * {E}.JAM_MESIN_UNIT[p,s])",dim="p")
R(T,f"{E}.UTILISASI",2,"Utilisasi","Utilisation","%","RUMUS","TARIF",f"{E}.JAM_MESIN[s] / {E}.JAM_TERSEDIA[s]",dim="s")
R(T,f"{E}.UTIL_PENENTU",2,"Utilisasi stasiun penentu","Bottleneck utilisation","%","RUMUS","TARIF",f"MAKS_s({E}.UTILISASI[s])")
R(T,f"{E}.PENENTU",2,"Stasiun penentu","Bottleneck station","teks","RUMUS","TEKS",f"ARGMAKS_s({E}.UTILISASI[s])")
R(T,f"{E}.CEK_KAP",2,"Cek kapasitas mesin","Machine capacity check","jam","CEK","MEMO",f"MIN(L1.0.NOL, {E}.JAM_TERSEDIA[s] - {E}.JAM_MESIN[s])",dim="s",cat="Negatif berarti target melebihi kapasitas")
R(T,f"{E}.ORANG_PER_LINI",2,"Operator per lini per shift","Operators per line-shift","orang","ASUMSI","KUANTITAS",dim="s",langkah="PRD PR-A; PAY P-A")
R(T,f"{E}.HC_STASIUN",2,"Kebutuhan operator","Operator requirement","orang","RUMUS","KUANTITAS",f"{E}.ORANG_PER_LINI[s] * {E}.LINI[s] * {E}.SHIFT[s]",dim="s")
R(T,f"{E}.HC_HARIAN",2,"Pekerja harian dan borongan","Daily and piece workers","orang","ASUMSI","KUANTITAS",langkah="PAY P-C")
R(T,f"{E}.JAM_ORANG_UNIT",2,"Jam orang per unit masuk","Labour hours per unit","jam/unit","ASUMSI","TARIF",dim="p,s",langkah="PRD PR-H; PAY P-B")
R(T,f"{E}.JAM_ORANG",2,"Jam orang dibutuhkan","Labour hours required","jam","RUMUS","KUANTITAS",f"JUMLAH_p({E}.INPUT_STASIUN[p,s] * {E}.JAM_ORANG_UNIT[p,s])",dim="s")
R(T,f"{E}.JAM_ORANG_P",2,"Jam orang per produk","Labour hours by product","jam","RUMUS","KUANTITAS",f"JUMLAH_s({E}.INPUT_STASIUN[p,s] * {E}.JAM_ORANG_UNIT[p,s])",dim="p")
R(T,f"{E}.JAM_ORANG_TERSEDIA",2,"Jam orang tersedia","Labour hours available","jam","RUMUS","KUANTITAS",f"{E}.HC_STASIUN[s] * {E}.JAM_SHIFT[s] * L1.1.HARI_KERJA",dim="s")
R(T,f"{E}.CEK_JAM_ORANG",2,"Cek jam orang","Labour hours check","jam","CEK","MEMO",f"MIN(L1.0.NOL, {E}.JAM_ORANG_TERSEDIA[s] - {E}.JAM_ORANG[s])",dim="s")

R(T,f"{E}.PRODUK",3,"Produk","Product","daftar","DIMENSI","TEKS",dim="p",langkah="PRD PR-B")
R(T,f"{E}.KANAL",3,"Kanal atau pelanggan","Channel or customer","daftar","DIMENSI","TEKS",dim="c",langkah="R2C R-A")
R(T,f"{E}.VOL_JUAL",3,"Volume penjualan","Sales volume","unit","ASUMSI","KUANTITAS",dim="p,c",langkah="R2C R-C",src="Faktur penjualan",cat="Rata-rata aktual × pola musiman; target pelanggan bila ada kontrak")
R(T,f"{E}.VOL_JUAL_BP",3,"Volume penjualan setelah skenario","Sales volume after scenario","unit","RUMUS","KUANTITAS",f"{E}.VOL_JUAL[p,c] * (L1.0.SATU + L1.17.SKEN_VOL)",dim="p,c")
R(T,f"{E}.HARGA",3,"Harga jual daftar","List price","Rp/unit","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B",src="Daftar harga")
R(T,f"{E}.HARGA_BP",3,"Harga setelah skenario","Price after scenario","Rp/unit","RUMUS","TARIF",f"{E}.HARGA[p,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="p,c")
R(T,f"{E}.PDPT_KOTOR",3,"Pendapatan kotor","Gross revenue","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_BP[p,c] * {E}.HARGA_BP[p,c]",dim="p,c",fsli="Pendapatan – kotor",akun="PENJUALAN")
R(T,f"{E}.DISKON_PCT",3,"Potongan dan program dagang","Discounts and trade spend","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-B")
R(T,f"{E}.DISKON",3,"Potongan penjualan","Sales discounts","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[p,c] * {E}.DISKON_PCT[p,c]",dim="p,c",fsli="Pendapatan – potongan",akun="POTONGAN")
R(T,f"{E}.KLAIM_PCT",3,"Klaim pelanggan","Customer claims rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
R(T,f"{E}.KLAIM",3,"Klaim pelanggan","Customer claims","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[p,c] * {E}.KLAIM_PCT[p,c]",dim="p,c",fsli="Pendapatan – klaim",akun="KLAIM")
R(T,f"{E}.RETUR_PCT",3,"Retur penjualan","Sales return rate","%","ASUMSI","TARIF",dim="p,c",langkah="R2C R-H")
R(T,f"{E}.RETUR",3,"Retur penjualan","Sales returns","Rp","RUMUS","ARUS",f"({E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c]) * {E}.RETUR_PCT[p,c]",dim="p,c",fsli="Pendapatan – retur",akun="RETUR",cat="Barang retur dianggap rusak dan tidak kembali ke persediaan")
R(T,f"{E}.PDPT_NETO",3,"Pendapatan bersih","Net revenue","Rp","RUMUS","SUBTOTAL",f"{E}.PDPT_KOTOR[p,c] - {E}.DISKON[p,c] - {E}.KLAIM[p,c] - {E}.RETUR[p,c]",dim="p,c",fsli="Pendapatan")
R(T,f"{E}.VOL_JUAL_P",3,"Unit terjual per produk","Units sold by product","unit","RUMUS","KUANTITAS",f"JUMLAH_c({E}.VOL_JUAL_BP[p,c])",dim="p")
R(T,f"{E}.HARGA_NETO",3,"Harga bersih per unit","Net price per unit","Rp/unit","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[p,c]) / {E}.VOL_JUAL_P[p]",dim="p")
R(T,f"{E}.GRADE2_PCT",3,"Porsi reject yang terjual sebagai produk KW","Share of rejects sold as off-grade","%","ASUMSI","TARIF",dim="p",langkah="PRD PR-F")
R(T,f"{E}.NRV_GRADE2",3,"Harga bersih produk KW","Off-grade net price","Rp/unit","ASUMSI","TARIF",dim="p",langkah="R2C R-B")
R(T,f"{E}.PDPT_GRADE2",3,"Penjualan produk KW","Off-grade sales","Rp","RUMUS","ARUS",f"({E}.INPUT_UNIT[p] - {E}.VOL_PROD[p]) * {E}.GRADE2_PCT[p] * {E}.NRV_GRADE2[p]",dim="p",fsli="Pendapatan – produk sampingan",akun="PDPT_SAMPINGAN",cat="Dianggap terjual di bulan yang sama; biayanya tidak dipisah dari produk utama")
R(T,f"{E}.BEBAN_JUAL_LAIN",3,"Beban penjualan khusus","Engine-specific selling expense","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-E",fsli="Beban penjualan",akun="JUAL_KHUSUS",cat="Diisi lapis khusus bila ada; selain itu kosong")

R(T,f"{E}.POOL",4,"Pool biaya pabrik","Factory cost pool","daftar","DIMENSI","TEKS",dim="g",langkah="PRD PR-H")
R(T,f"{E}.POOL_SDM_TL",4,"Upah tidak langsung","Indirect labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead pabrik")
R(T,f"{E}.POOL_STAF",4,"Gaji staf pabrik","Factory staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead pabrik")
R(T,f"{E}.POOL_PENY",4,"Penyusutan pabrik","Factory depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="JAM_MESIN",langkah="FA FA-D",fsli="Overhead pabrik")
for k,n,en,sf,bs,lk in POOLS_TUNAI:
    R(T,f"{E}.POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    f=f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="LISTRIK" else "")
    R(T,f"{E}.POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f,sifat=sf,basis=bs,langkah=lk,fsli="Overhead pabrik",akun="OVH_"+k)
pool_ids=["SDM_TL","STAF","PENY"]+[k for k,*_ in POOLS_TUNAI]
R(T,f"{E}.POOL_NILAI",4,"Nilai pool","Pool value","Rp","RUMUS","SUBTOTAL","SUSUN_g("+", ".join(f"{E}.POOL_{k}" for k in pool_ids)+")",dim="g",fsli="Overhead pabrik",cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
R(T,f"{E}.POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","RUMUS","SUBTOTAL"," + ".join(f"{E}.POOL_{k}" for k,*_ in POOLS_TUNAI),fsli="Overhead pabrik")
R(T,f"{E}.POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","ASUMSI","TARIF",dim="g",langkah="PRD PR-H",cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap jam mesin untuk SEMI")
R(T,f"{E}.POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]",dim="g",fsli="Overhead pabrik")
R(T,f"{E}.POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]",dim="g",fsli="Overhead pabrik")
R(T,f"{E}.KAP_NORMAL",4,"Utilisasi kapasitas normal","Normal capacity utilisation","%","ASUMSI","TARIF",langkah="PRD PR-G",cat="Dasar pembebanan overhead tetap ke persediaan")
R(T,f"{E}.FAKTOR_SERAP",4,"Faktor serap overhead tetap","Fixed overhead absorption factor","x","RUMUS","TARIF",f"MIN(L1.0.SATU, {E}.UTIL_PENENTU / {E}.KAP_NORMAL)")
R(T,f"{E}.TETAP_DISERAP",4,"Overhead tetap diserap produk","Fixed overhead absorbed","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP",dim="g",fsli="Overhead pabrik")
R(T,f"{E}.IDLE",4,"Beban kapasitas menganggur","Idle capacity cost","Rp","RUMUS","ARUS",f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])",sifat="TETAP",fsli="Beban pokok – kapasitas menganggur",akun="IDLE",cat="Langsung ke beban pokok, tidak ke persediaan")
R(T,f"{E}.LUAS_PRODUK",4,"Luas area per produk","Floor area by product","m²","ASUMSI","KUANTITAS",dim="p",langkah="PRD PR-B")
R(T,f"{E}.DRIVER_PRODUK",4,"Driver alokasi per produk","Allocation driver by product","sesuai basis","RUMUS","KUANTITAS",f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.JAM_ORANG_P[p], {E}.JAM_MESIN_P[p], {E}.VOL_PROD[p], {E}.LUAS_PRODUK[p])",dim="g,p",cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
R(T,f"{E}.ALOKASI",4,"Alokasi pool ke produk","Pool allocated to product","Rp","RUMUS","SUBTOTAL",f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_PRODUK[g,p] / JUMLAH_p({E}.DRIVER_PRODUK[g,p])",dim="g,p",fsli="Overhead pabrik")
R(T,f"{E}.OVH_PRODUK",4,"Overhead per produk","Overhead by product","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.ALOKASI[g,p])",dim="p",fsli="Overhead pabrik")
R(T,f"{E}.OVH_VAR_PRODUK",4,"Overhead variabel per produk","Variable overhead by product","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_PRODUK[g,p] / JUMLAH_p({E}.DRIVER_PRODUK[g,p]))",dim="p",fsli="Overhead pabrik")
R(T,f"{E}.CEK_ALOKASI",4,"Cek alokasi habis","Allocation check","Rp","CEK","MEMO",f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_p({E}.OVH_PRODUK[p]) - {E}.IDLE")

R(T,f"{E}.BAHAN",5,"Bahan dan kemasan","Materials","daftar","DIMENSI","TEKS",dim="m",langkah="PRD PR-B")
R(T,f"{E}.RESEP",5,"Pemakaian standar per unit masuk","Standard usage per unit","satuan/unit","ASUMSI","TARIF",dim="p,m",langkah="PRD PR-B",src="Resep atau BOM")
R(T,f"{E}.REWORK_PCT",5,"Porsi rework menggantikan bahan baru","Rework reuse share","%","ASUMSI","TARIF",dim="p",langkah="PRD PR-D")
R(T,f"{E}.SELISIH_PAKAI",5,"Selisih pemakaian","Usage variance","%","ASUMSI","TARIF",dim="m",langkah="PRD PR-D",src="Kartu produksi")
# A-01 (T-01, K-25): titik pakai bahan per bahan; kosong = MASUK (perilaku lama: unit masuk stasiun pertama dikurangi rework)
R(T,f"{E}.BASIS_PAKAI",5,"Basis pemakaian bahan","Material usage basis","teks","ASUMSI","TEKS",dim="m",langkah="PRD PR-B",
  cat="MASUK, PROSES, atau BAGUS. MASUK: unit masuk stasiun pertama dikurangi rework (bawaan bila kosong); PROSES: unit keluar stasiun bertanda titik pakai proses, tanpa rework; BAGUS: produksi barang bagus, tanpa rework")
R(T,f"{E}.STASIUN_PROSES",5,"Stasiun titik pakai bahan proses","Process-material station","teks","ASUMSI","TEKS",dim="s",langkah="PRD PR-E",
  cat="YA; kosong berarti bukan titik pakai. Keluaran stasiun bertanda YA menjadi basis bahan PROSES (mis. minyak goreng)")
R(T,f"{E}.PAKAI_STD",5,"Pemakaian standar","Standard usage","satuan","RUMUS","KUANTITAS",f"{E}.RESEP[p,m] * JIKA(SAMA({E}.BASIS_PAKAI[m], BAGUS), {E}.VOL_PROD[p], JIKA(SAMA({E}.BASIS_PAKAI[m], PROSES), JUMLAH_s({E}.OUTPUT_STASIUN[p,s: {E}.STASIUN_PROSES=YA]), {E}.INPUT_UNIT[p] * (L1.0.SATU - {E}.REWORK_PCT[p])))",dim="p,m")
R(T,f"{E}.PAKAI",5,"Pemakaian rencana","Planned usage","satuan","RUMUS","KUANTITAS",f"{E}.PAKAI_STD[p,m] * (L1.0.SATU + {E}.SELISIH_PAKAI[m])",dim="p,m")
R(T,f"{E}.PAKAI_M",5,"Pemakaian per bahan","Usage by material","satuan","RUMUS","KUANTITAS",f"JUMLAH_p({E}.PAKAI[p,m])",dim="m")
R(T,f"{E}.HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/satuan","ASUMSI","TARIF",dim="m",langkah="P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
R(T,f"{E}.HARGA_USD",5,"Harga beli USD","USD purchase price","USD/satuan","ASUMSI","TARIF",dim="m",langkah="P2P G")
R(T,f"{E}.HARGA_BAHAN",5,"Harga bahan setelah kurs dan skenario","Material price","Rp/satuan","RUMUS","TARIF",f"({E}.HARGA_LOKAL[m] + {E}.HARGA_USD[m] * L1.1.KURS) * (L1.0.SATU + L1.17.SKEN_BAHAN)",dim="m")
R(T,f"{E}.DIO_BAHAN",5,"Hari stok bahan","Material stock days","hari","ASUMSI","KUANTITAS",dim="m",langkah="P2P A; INV I-C")
R(T,f"{E}.STOK_TARGET",5,"Stok bahan target akhir bulan","Target closing material stock","satuan","RUMUS","KUANTITAS",f"BERIKUT({E}.PAKAI_M[m]) * {E}.DIO_BAHAN[m] / L1.1.HARI_KAL",dim="m")
R(T,f"{E}.BELI_UNIT",5,"Pembelian bahan","Material purchases","satuan","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.PAKAI_M[m] + {E}.STOK_TARGET[m] - AWAL({E}.STOK_UNIT[m]))",dim="m")
R(T,f"{E}.STOK_UNIT",5,"Stok bahan akhir","Closing material stock","satuan","RUMUS","KUANTITAS",f"AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {E}.PAKAI_M[m]",dim="m")
R(T,f"{E}.BELI_RP",5,"Nilai pembelian bahan","Purchase value","Rp","RUMUS","ARUS",f"{E}.BELI_UNIT[m] * {E}.HARGA_BAHAN[m]",dim="m",langkah="P2P D",fsli="Persediaan bahan",akun="PERS_BAHAN")
R(T,f"{E}.HARGA_RATA",5,"Harga rata-rata tertimbang","Weighted average cost","Rp/satuan","RUMUS","TARIF",f"(AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m]) / (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m])",dim="m")
R(T,f"{E}.PAKAI_RP",5,"Nilai bahan dipakai","Material consumed","Rp","RUMUS","ARUS",f"{E}.PAKAI_M[m] * {E}.HARGA_RATA[m]",dim="m",fsli="Persediaan bahan ke barang dalam proses",akun="PERS_BAHAN")
R(T,f"{E}.SALDO_BAHAN",5,"Saldo persediaan bahan","Material inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m] - {E}.PAKAI_RP[m]",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN")
R(T,f"{E}.CEK_MUTASI_BAHAN",5,"Cek saldo bahan = unit × harga rata-rata","Material roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_BAHAN[m] - {E}.STOK_UNIT[m] * {E}.HARGA_RATA[m]",dim="m")
R(T,f"{E}.PAKAI_GL",5,"Pemakaian bahan menurut GL","Material usage per GL","Rp","AKTUAL","ARUS",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN",src="Kartu stok dan GL")
R(T,f"{E}.CEK_PAKAI_GL",5,"Cek pemakaian kartu vs GL per bahan","Usage card vs GL check","Rp","CEK","MEMO",f"{E}.PAKAI_RP[m] - {E}.PAKAI_GL[m]",dim="m",cat="Hanya bulan AKTUAL")
R(T,f"{E}.BIAYA_BAHAN",5,"Biaya bahan per produk","Material cost by product","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI[p,m] * {E}.HARGA_RATA[m]",dim="p,m",sifat="VAR",fsli="Beban pokok – bahan baku")

R(T,f"{E}.DIO_JADI",6,"Hari stok barang jadi","Finished goods days","hari","ASUMSI","KUANTITAS",dim="p",langkah="INV I-C")
R(T,f"{E}.STOK_JADI_TARGET",6,"Stok barang jadi target","Target finished goods stock","unit","RUMUS","KUANTITAS",f"BERIKUT({E}.VOL_JUAL_P[p]) * {E}.DIO_JADI[p] / L1.1.HARI_KAL",dim="p")
R(T,f"{E}.PENGHAPUSAN_PCT",6,"Persediaan jadi dihapus","Finished goods write-off rate","%","ASUMSI","TARIF",dim="p",langkah="INV I-H")
R(T,f"{E}.UNIT_HAPUS",6,"Unit barang jadi dihapus","Units written off","unit","RUMUS","KUANTITAS",f"AWAL({E}.STOK_JADI_UNIT[p]) * {E}.PENGHAPUSAN_PCT[p]",dim="p")
R(T,f"{E}.VOL_PROD",6,"Produksi barang bagus","Good output","unit","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.VOL_JUAL_P[p] + {E}.STOK_JADI_TARGET[p] + {E}.UNIT_HAPUS[p] - AWAL({E}.STOK_JADI_UNIT[p]))",dim="p",langkah="PRD PR-A")
R(T,f"{E}.STOK_JADI_UNIT",6,"Stok barang jadi akhir","Closing finished goods units","unit","RUMUS","KUANTITAS",f"AWAL({E}.STOK_JADI_UNIT[p]) + {E}.VOL_PROD[p] - {E}.VOL_JUAL_P[p] - {E}.UNIT_HAPUS[p]",dim="p")
R(T,f"{E}.REJECT_PCT",6,"Reject per stasiun","Reject rate by station","%","ASUMSI","TARIF",dim="p,s",langkah="PRD PR-E; PRD PR-F",src="Catatan reject")
R(T,f"{E}.INPUT_UNIT",6,"Input produksi setara unit","Production input in units","unit","RUMUS","KUANTITAS",f"PERTAMA_s({E}.INPUT_STASIUN[p,s])",dim="p",cat="Unit masuk stasiun pertama")
R(T,f"{E}.BASIS_UPAH",6,"Basis upah stasiun","Station pay basis","teks","ASUMSI","TEKS",dim="s",langkah="PAY P-C",cat="JAM, BORONG, atau BULANAN")
R(T,f"{E}.TARIF_BORONG",6,"Tarif borongan per unit keluar","Piece rate per unit","Rp/unit","ASUMSI","TARIF",dim="s",langkah="PAY P-C")
R(T,f"{E}.UPAH_VARIABEL",6,"Upah harian dan borongan","Daily and piece wages","Rp","RUMUS","SUBTOTAL",
  f"(JUMLAH_s({E}.JAM_ORANG[s: {E}.BASIS_UPAH=JAM]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s(JUMLAH_p({E}.OUTPUT_STASIUN[p,s: {E}.BASIS_UPAH=BORONG]) * {E}.TARIF_BORONG[s])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",
  sifat="VAR",fsli="Gaji dan upah – upah harian",cat="Stasiun BULANAN dibayar lewat L1.9.GAJI_BULANAN, tidak dihitung di sini")
# A-02 (T-02, K-33): upah jam dan borongan ditelusuri langsung ke produk; sisa SDM langsung yang dipikul engine (gaji bulanan,
# THR, bonus, BPJS) dialokasi menurut jam orang. Jumlah per produk tetap = BIAYA_SDM[LANGSUNG] x PORSI_BERSAMA (= IF_SDM_DISERAP bagian LANGSUNG).
# Rumus ditulis final (PORSI sudah eksplisit); tambal_engine.py mengecualikan baris ini.
R(T,f"{E}.UPAH_PRODUK",6,"Upah langsung per produk","Direct labour by product","Rp","RUMUS","SUBTOTAL",f"{E}.UPAH_VAR_PRODUK[p] + ((L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.PORSI_BERSAMA) - {E}.IF_UPAH_VARIABEL) * {E}.JAM_ORANG_P[p] / JUMLAH_p({E}.JAM_ORANG_P[p])",dim="p",fsli="Beban pokok – upah langsung",
  cat="Upah jam dan borongan terlusur per produk; sisa SDM langsung engine dialokasi menurut jam orang")
R(T,f"{E}.UPAH_VAR_PRODUK",6,"Upah variabel per produk","Variable labour by product","Rp","RUMUS","SUBTOTAL",f"(JUMLAH_s({E}.INPUT_STASIUN[p,s: {E}.BASIS_UPAH=JAM] * {E}.JAM_ORANG_UNIT[p,s]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s({E}.OUTPUT_STASIUN[p,s: {E}.BASIS_UPAH=BORONG] * {E}.TARIF_BORONG[s])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",dim="p",fsli="Analisis",
  cat="Jumlah per produk sama dengan UPAH_VARIABEL")
R(T,f"{E}.CEK_UPAH_UTUH",6,"Cek upah langsung per produk habis terbagi","Direct labour by product completeness check","Rp","CEK","MEMO",f"JUMLAH_p({E}.UPAH_PRODUK[p]) - (L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.PORSI_BERSAMA)",
  cat="Selisih berarti upah terlusur dan alokasi sisa tidak sama dengan SDM langsung yang dipikul engine")
R(T,f"{E}.JENIS_ENERGI",6,"Jenis energi proses","Process energy type","daftar","DIMENSI","TEKS",dim="j",langkah="PRD PR-E")
R(T,f"{E}.ENERGI_UNIT",6,"Energi per unit keluar stasiun","Energy per unit","satuan energi/unit","ASUMSI","TARIF",dim="p,s,j",langkah="PRD PR-E",src="Meter per lini")
R(T,f"{E}.HARGA_ENERGI",6,"Harga energi","Energy price","Rp/satuan","ASUMSI","TARIF",dim="j",langkah="P2P C")
R(T,f"{E}.ENERGI",6,"Biaya energi proses per produk","Process energy by product","Rp","RUMUS","ARUS",f"JUMLAH_s(JUMLAH_j({E}.OUTPUT_STASIUN[p,s] * {E}.ENERGI_UNIT[p,s,j] * {E}.HARGA_ENERGI[j])) * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_ENERGI)",dim="p",sifat="VAR",fsli="Beban pokok – energi",akun="ENERGI")
R(T,f"{E}.BIAYA_PROD",6,"Biaya produksi","Cost of production","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN[p,m]) + {E}.UPAH_PRODUK[p] + {E}.ENERGI[p] + {E}.OVH_PRODUK[p]",dim="p",fsli="Biaya produksi")
R(T,f"{E}.HARI_WIP",6,"Hari barang dalam proses","WIP days","hari","ASUMSI","KUANTITAS",dim="p",langkah="PRD PR-I")
R(T,f"{E}.SALDO_WIP",6,"Saldo barang dalam proses","Work in process","Rp","RUMUS","SALDO",f"{E}.BIAYA_PROD[p] * {E}.HARI_WIP[p] / L1.1.HARI_KAL",dim="p",fsli="Persediaan barang dalam proses",akun="PERS_WIP")
R(T,f"{E}.VARIANS_P",6,"Varians produksi per produk","Production variance by product","Rp","RUMUS","SUBTOTAL",f"{E}.VARIANS * {E}.BIAYA_PROD[p] / JUMLAH_p({E}.BIAYA_PROD[p])",dim="p",fsli="Beban pokok – varians",cat="Lawan varians: biaya yang masuk barang jadi berkurang sebesar varians")
R(T,f"{E}.BIAYA_SELESAI",6,"Biaya produk selesai","Cost of goods manufactured","Rp","RUMUS","ARUS",f"{E}.BIAYA_PROD[p] + AWAL({E}.SALDO_WIP[p]) - {E}.SALDO_WIP[p] - {E}.VARIANS_P[p]",dim="p",fsli="Persediaan barang jadi",akun="PERS_JADI")
R(T,f"{E}.HPP_UNIT",6,"Biaya rata-rata per unit barang jadi","Average cost per finished unit","Rp/unit","RUMUS","TARIF",f"(AWAL({E}.SALDO_JADI[p]) + {E}.BIAYA_SELESAI[p]) / (AWAL({E}.STOK_JADI_UNIT[p]) + {E}.VOL_PROD[p])",dim="p")
R(T,f"{E}.HPP",6,"Beban pokok penjualan per produk","COGS by product","Rp","RUMUS","ARUS",f"{E}.VOL_JUAL_P[p] * {E}.HPP_UNIT[p]",dim="p",fsli="Beban pokok penjualan",akun="HPP")
R(T,f"{E}.AFKIR",6,"Penghapusan barang jadi","Finished goods write-off","Rp","RUMUS","ARUS",f"{E}.UNIT_HAPUS[p] * {E}.HPP_UNIT[p]",dim="p",fsli="Beban pokok – afkir dan kedaluwarsa",akun="AFKIR")
R(T,f"{E}.SALDO_JADI",6,"Saldo barang jadi","Finished goods","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_JADI[p]) + {E}.BIAYA_SELESAI[p] - {E}.HPP[p] - {E}.AFKIR[p]",dim="p",fsli="Persediaan barang jadi",akun="PERS_JADI")
R(T,f"{E}.CEK_MUTASI_JADI",6,"Cek saldo jadi = unit × biaya rata-rata","Finished goods roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_JADI[p] - {E}.STOK_JADI_UNIT[p] * {E}.HPP_UNIT[p]",dim="p")
R(T,f"{E}.HPP_VAR",6,"Bagian variabel beban pokok","Variable COGS","Rp","RUMUS","SUBTOTAL",f"{E}.VOL_JUAL_P[p] * (JUMLAH_m({E}.BIAYA_BAHAN[p,m]) + {E}.UPAH_VAR_PRODUK[p] + {E}.ENERGI[p] + {E}.OVH_VAR_PRODUK[p]) / {E}.VOL_PROD[p]",dim="p",fsli="Analisis")
R(T,f"{E}.MARGIN_UNIT",6,"Laba kotor per unit","Gross profit per unit","Rp/unit","RUMUS","TARIF",f"{E}.HARGA_NETO[p] - {E}.HPP_UNIT[p]",dim="p")
R(T,f"{E}.MARGIN_PCT",6,"Margin kotor","Gross margin","%","RUMUS","TARIF",f"{E}.MARGIN_UNIT[p] / {E}.HARGA_NETO[p]",dim="p")
R(T,f"{E}.COGM_KARTU",6,"Biaya produksi menurut kartu biaya","COGM per cost card","Rp","AKTUAL","ARUS",dim="p",fsli="Biaya produksi",akun="PERS_WIP",src="Kartu biaya produksi")
R(T,f"{E}.COGM_GL",6,"Biaya produksi menurut GL","COGM per GL","Rp","AKTUAL","ARUS",fsli="Biaya produksi",akun="PERS_WIP",src="Neraca saldo")
R(T,f"{E}.VARIANS",6,"Varians produksi","Production variance","Rp","RUMUS","ARUS",f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.COGM_GL - JUMLAH_p({E}.COGM_KARTU[p]), L1.0.NOL)",fsli="Beban pokok – varians",akun="VARIANS")

# ======================= LAPIS 3 PRD-03 =======================
T="L3-PRD-03"; F="L3.PRD03"
R(T,f"{F}.PRODUK",3,"Anggota produk","Product members","daftar","DIMENSI","TEKS",dim="p",masuk=f"{E}.PRODUK",langkah="PR-E1.2",cat="Roti tawar; roti manis; kue dan cake; biskuit dan kukis; makanan ringan goreng. Satuan unit = pak")
R(T,f"{F}.STASIUN",2,"Anggota stasiun","Station members","daftar","DIMENSI","TEKS",dim="s",masuk=f"{E}.STASIUN",langkah="PR-E2.1; PR-E3.1; PR-E4.1; PR-E5.1",cat="timbang dan campur; fermentasi dan bentuk; oven; kemas")
R(T,f"{F}.BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="PR-E1.1",cat="Tepung terigu; gula; lemak dan margarin; minyak goreng; telur; ragi; bahan susu; bahan tambahan pangan; perisa; kemasan primer; karton; label")
R(T,f"{F}.KANAL",3,"Anggota kanal","Channel members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="PR-E7.2",cat="Ritel modern; pasar tradisional atau distributor; institusi dan horeka; daring")
R(T,f"{F}.JENIS_ENERGI",6,"Anggota energi","Energy members","daftar","DIMENSI","TEKS",dim="j",masuk=f"{E}.JENIS_ENERGI",langkah="PR-E4.1",cat="Gas; listrik")
R(T,f"{F}.BERAT_PAK",5,"Berat standar per pak","Standard pack weight","gram/pak","ASUMSI","TARIF",dim="p",langkah="PR-E1.1")
R(T,f"{F}.OVERWEIGHT",5,"Kelebihan berat","Overweight","%","ASUMSI","TARIF",dim="p",ue="rm",langkah="PR-E3.1",src="Sampel timbang")
R(T,f"{F}.SUSUT_MASAK",5,"Susut pemanggangan atau penggorengan","Bake or fry loss","%","ASUMSI","TARIF",dim="p",langkah="PR-E4.3")
R(T,f"{F}.BERAT_ADONAN_BATCH",5,"Berat adonan per batch","Dough weight per batch","kg","ASUMSI","KUANTITAS",dim="p",langkah="PR-E2.5")
R(T,f"{F}.TAKARAN_BATCH",5,"Takaran bahan adonan per batch","Dough ingredient per batch","satuan","ASUMSI","KUANTITAS",dim="p,m",langkah="PR-E1.1",src="Resep")
R(T,f"{F}.PAK_PER_BATCH",5,"Pak per batch sebelum reject","Packs per batch before reject","pak","RUMUS","KUANTITAS",f"{F}.BERAT_ADONAN_BATCH[p] * (L1.0.SATU - {F}.SUSUT_MASAK[p]) * L1.0.GRAM_PER_KG / ({F}.BERAT_PAK[p] * (L1.0.SATU + {F}.OVERWEIGHT[p]))",dim="p",ue="rm",langkah="PR-E3.4")
R(T,f"{F}.KELOMPOK_BAHAN",5,"Kelompok bahan","Material group","teks","ASUMSI","TEKS",dim="m",langkah="PR-E1.1",cat="ADONAN; MINYAK; KEMASAN")
# A-01 (K-25): ADONAN memakai unit masuk stasiun pertama x (1 - rework) = bawaan engine (tidak diisi, kosong = MASUK);
# MINYAK memakai unit keluar stasiun bertanda STASIUN_GORENG; KEMASAN memakai pak bagus
R(T,f"{F}.BASIS_PAKAI_KEMASAN",5,"Basis pemakaian bahan kelompok kemasan","Usage basis of packaging materials","teks","RUMUS","TEKS","BAGUS",dim="m",masuk=f"{E}.BASIS_PAKAI[m: {F}.KELOMPOK_BAHAN=KEMASAN]",langkah="PR-E5.2",
  cat="Kemasan dipakai per pak bagus")
R(T,f"{F}.BASIS_PAKAI_MINYAK",5,"Basis pemakaian bahan kelompok minyak","Usage basis of frying oil","teks","RUMUS","TEKS","PROSES",dim="m",masuk=f"{E}.BASIS_PAKAI[m: {F}.KELOMPOK_BAHAN=MINYAK]",langkah="PR-E4.2",
  cat="Minyak dipakai per unit keluar oven atau penggorengan")
R(T,f"{F}.STASIUN_GORENG",6,"Stasiun oven atau penggorengan sebagai titik pakai minyak","Frying station flag","teks","RUMUS","TEKS","YA",dim="s",masuk=f"{E}.STASIUN_PROSES[s=oven]",langkah="PR-E4.2")
R(T,f"{F}.RESEP_ADONAN",5,"Resep adonan per pak","Dough recipe per pack","satuan/pak","RUMUS","TARIF",f"{F}.TAKARAN_BATCH[p,m: {F}.KELOMPOK_BAHAN=ADONAN] / {F}.PAK_PER_BATCH[p]",dim="p,m",masuk=f"{E}.RESEP[p,m: {F}.KELOMPOK_BAHAN=ADONAN]",ue="rm",langkah="PR-E1.1; PR-E2.6",cat="Mengisi baris bahan adonan")
R(T,f"{F}.OIL_UPTAKE",5,"Minyak per kg hasil termasuk minyak buang","Oil per kg incl. discard","kg/kg","ASUMSI","TARIF",dim="p",ue="en",langkah="PR-E4.2",src="Liter tambah dan buang",cat="Hanya produk goreng")
R(T,f"{F}.MINYAK_PAK",5,"Minyak per pak","Oil per pack","kg/pak","RUMUS","TARIF",f"{F}.OIL_UPTAKE[p] * {F}.BERAT_PAK[p] / L1.0.GRAM_PER_KG",dim="p",masuk=f"{E}.RESEP[p,m=minyak goreng]",ue="en",langkah="PR-E4.2")
R(T,f"{F}.KEMASAN_PAK",5,"Kemasan per pak termasuk rusak","Packaging per pack incl. waste","lembar/pak","ASUMSI","TARIF",dim="p",masuk=f"{E}.RESEP[p,m=kemasan primer]",ue="pk",langkah="PR-E5.2")
R(T,f"{F}.GAS_UNIT",6,"Gas oven per kg hasil","Oven gas per kg","m³/kg","ASUMSI","TARIF",dim="p",ue="en",langkah="PR-E4.1")
R(T,f"{F}.GAS_PAK",6,"Gas per pak","Gas per pack","m³/pak","RUMUS","TARIF",f"{F}.GAS_UNIT[p] * {F}.BERAT_PAK[p] / L1.0.GRAM_PER_KG",dim="p",masuk=f"{E}.ENERGI_UNIT[p,s=oven,j=gas]",ue="en",langkah="PR-E4.1")
R(T,f"{F}.LISTRIK_UNIT",6,"Listrik lini per kg hasil","Line electricity per kg","kWh/kg","ASUMSI","TARIF",dim="p",ue="en",langkah="PR-E4.1")
R(T,f"{F}.LISTRIK_PAK",6,"Listrik per pak","Electricity per pack","kWh/pak","RUMUS","TARIF",f"{F}.LISTRIK_UNIT[p] * {F}.BERAT_PAK[p] / L1.0.GRAM_PER_KG",dim="p",masuk=f"{E}.ENERGI_UNIT[p,s=oven,j=listrik]",ue="en",langkah="PR-E4.1")
R(T,f"{F}.REJECT_OVEN",6,"Reject oven atau penggorengan","Oven or fryer reject","%","ASUMSI","TARIF",dim="p",masuk=f"{E}.REJECT_PCT[p,s=oven]",ue="rj",langkah="PR-E4.3")
R(T,f"{F}.REJECT_KEMAS",6,"Reject kemas (berat, seal)","Packing reject","%","ASUMSI","TARIF",dim="p",masuk=f"{E}.REJECT_PCT[p,s=kemas]",ue="rj",langkah="PR-E5.1")
R(T,f"{F}.TRIM_PCT",6,"Trim adonan dipakai ulang","Dough trim reused","%","ASUMSI","TARIF",dim="p",ue="rj",langkah="PR-E3.3")
R(T,f"{F}.REWORK_KEMAS",6,"Rework dari kemas dipakai ulang","Packing rework reused","%","ASUMSI","TARIF",dim="p",ue="rj",langkah="PR-E2.5; PR-E5.4")
R(T,f"{F}.REWORK",6,"Porsi rework dipakai ulang","Rework reuse share","%","RUMUS","TARIF",f"{F}.TRIM_PCT[p] + {F}.REWORK_KEMAS[p]",dim="p",masuk=f"{E}.REWORK_PCT",ue="rj",langkah="PR-E3.3; PR-E5.4",cat="Nilai rework = bahan baru yang dihemat")
R(T,f"{F}.KEBUTUHAN_BAHAN",5,"Kebutuhan bahan per bahan","Material requirement","satuan","RUMUS","KUANTITAS",f"{E}.PAKAI_M[m]",dim="m",langkah="PR-E1.3",cat="Dipakai untuk rencana beli dan tanda kekurangan bahan sebelum shift")
R(T,f"{F}.TRADE_SPEND",3,"Rasio program dagang","Trade spend ratio","%","ASUMSI","TARIF",dim="c",masuk=f"{E}.DISKON_PCT",ue="p",langkah="PR-E7.2",cat="Sama untuk semua produk di kanal itu")
R(T,f"{F}.RETUR_PASAR",3,"Retur pasar karena umur simpan","Stale market returns","%","ASUMSI","TARIF",dim="p,c",masuk=f"{E}.RETUR_PCT",ue="p",langkah="PR-E7.2",src="Pak retur per SKU per rute")
R(T,f"{F}.KEDALUWARSA",6,"Barang jadi kedaluwarsa di gudang","Expired stock rate","%","ASUMSI","TARIF",dim="p",masuk=f"{E}.PENGHAPUSAN_PCT",langkah="PR-E5.5; PR-E7.3",fref="F8")
R(T,f"{F}.UMUR_SIMPAN",6,"Umur simpan","Shelf life","hari","ASUMSI","KUANTITAS",dim="p",langkah="PR-E7.1")
R(T,f"{F}.CEK_UMUR",6,"Cek hari stok tidak melebihi umur simpan","Stock days vs shelf life","hari","CEK","MEMO",f"MIN(L1.0.NOL, {F}.UMUR_SIMPAN[p] - {E}.DIO_JADI[p])",dim="p")
R(T,f"{F}.BIAYA_RETUR_PAK",8,"Biaya tarik dan musnah per pak retur","Return handling cost per pack","Rp/pak","ASUMSI","TARIF",dim="c",sifat="VAR",langkah="PR-E7.3")
R(T,f"{F}.BIAYA_RETUR",8,"Beban penanganan retur","Return handling expense","Rp","RUMUS","SUBTOTAL",f"JUMLAH_p({E}.VOL_JUAL_BP[p,c] * {E}.RETUR_PCT[p,c]) * {F}.BIAYA_RETUR_PAK[c]",dim="c",masuk=f"{E}.BEBAN_JUAL_LAIN",sifat="VAR",langkah="PR-E7.3",fsli="Beban penjualan – retur")
R(T,f"{F}.HARGA_NETO_PAK",3,"Harga bersih per pak","Net price per pack","Rp/pak","RUMUS","TARIF",f"{E}.HARGA_NETO[p]",dim="p",ue="p",fref="F1",langkah="PR-E7.2")
R(T,f"{F}.BIAYA_PAK",6,"Biaya per pak","Cost per pack","Rp/pak","RUMUS","TARIF",f"{E}.HPP_UNIT[p]",dim="p",ue="c",fref="F4",langkah="PR-E5.6")
R(T,f"{F}.BAHAN_PAK",6,"Bahan per pak","Materials per pack","Rp/pak","RUMUS","TARIF",f"JUMLAH_m({E}.BIAYA_BAHAN[p,m]) / {E}.VOL_PROD[p]",dim="p",ue="rm",fref="F2;F5",langkah="PR-E2.6")
R(T,f"{F}.FAKTOR_REJECT",6,"Faktor reject","Reject factor","x","RUMUS","TARIF",f"{E}.INPUT_UNIT[p] / {E}.VOL_PROD[p]",dim="p",ue="rj",langkah="PR-E5.1")
R(T,f"{F}.ENERGI_PAK",6,"Energi dan minyak per pak","Energy and oil per pack","Rp/pak","RUMUS","TARIF",f"({E}.ENERGI[p] + {E}.BIAYA_BAHAN[p,m=minyak goreng]) / {E}.VOL_PROD[p]",dim="p",ue="en",fref="F7",langkah="PR-E4.4")
R(T,f"{F}.KEMAS_PAK_RP",5,"Biaya kemasan per pak","Packaging cost per pack","Rp/pak","RUMUS","TARIF",f"JUMLAH_m({E}.BIAYA_BAHAN[p,m: {F}.KELOMPOK_BAHAN=KEMASAN]) / {E}.VOL_PROD[p]",dim="p",ue="pk",langkah="PR-E5.2")
R(T,f"{F}.UPAH_PAK",6,"Upah per pak","Labour per pack","Rp/pak","RUMUS","TARIF",f"{E}.UPAH_PRODUK[p] / {E}.VOL_PROD[p]",dim="p",ue="lab",fref="F6",langkah="PR-E6.2")
R(T,f"{F}.OVH_PAK",6,"Overhead per pak","Overhead per pack","Rp/pak","RUMUS","TARIF",f"{E}.OVH_PRODUK[p] / {E}.VOL_PROD[p]",dim="p",ue="oh",fref="F7",langkah="PR-E6.3")
R(T,f"{F}.WIP_PAK",6,"Barang dalam proses per pak","WIP per pack","Rp/pak","RUMUS","TARIF",f"{E}.SALDO_WIP[p] / {E}.VOL_PROD[p]",dim="p",fref="F3",langkah="PR-E5.6")
R(T,f"{F}.OEE",2,"Utilisasi oven (OEE sederhana)","Oven utilisation","%","RUMUS","TARIF",f"{E}.UTILISASI[s=oven] * (L1.0.SATU - {F}.REJECT_OVEN[p])",dim="p",ue="oee",langkah="PR-E6.1")
R(T,f"{F}.MARGIN_PAK",6,"Margin kotor per pak","Gross margin per pack","Rp/pak","RUMUS","TARIF",f"{F}.HARGA_NETO_PAK[p] - {F}.BIAYA_PAK[p]",dim="p",ue="m",langkah="PR-E5.6")
R(T,f"{F}.TIMBANG_AKTUAL",5,"Bahan ditimbang aktual","Actual weighed material","satuan","AKTUAL","KUANTITAS",dim="m",langkah="PR-E2.2",src="Catatan timbang per batch")
R(T,f"{F}.CEK_RESEP",5,"Cek pemakaian vs resep","Usage vs recipe check","satuan","CEK","MEMO",f"JUMLAH_p({E}.PAKAI[p,m]) - {F}.TIMBANG_AKTUAL[m]",dim="m",tie="T1",langkah="PR-E2.6",cat="Hanya bulan AKTUAL; selisih dijelaskan per batch")
R(T,f"{F}.POTONG_AKTUAL",6,"Potong terbentuk aktual","Pieces formed","unit","AKTUAL","KUANTITAS",dim="p",langkah="PR-E3.4",src="Catatan produksi")
R(T,f"{F}.REJECT_AKTUAL",6,"Reject oven dan kemas aktual","Oven and packing rejects","unit","AKTUAL","KUANTITAS",dim="p",langkah="PR-E4.3; PR-E5.1",src="Catatan reject")
R(T,f"{F}.PAK_BAGUS_AKTUAL",6,"Pak bagus aktual","Good packs","unit","AKTUAL","KUANTITAS",dim="p",langkah="PR-E5.1",src="Catatan produksi")
R(T,f"{F}.CEK_POTONG",6,"Cek keseimbangan potong","Piece balance check","unit","CEK","MEMO",f"{F}.POTONG_AKTUAL[p] - {F}.REJECT_AKTUAL[p] - {F}.PAK_BAGUS_AKTUAL[p]",dim="p",tie="T2",langkah="PR-E5.1")
R(T,f"{F}.RETUR_R2C",3,"Retur per kanal menurut laporan penjualan","Returns per sales report","%","AKTUAL","TARIF",dim="p,c",langkah="PR-E7.2",src="Laporan R2C")
R(T,f"{F}.CEK_RETUR",3,"Cek retur model vs laporan","Return rate check","%","CEK","MEMO",f"{E}.RETUR_PCT[p,c] - {F}.RETUR_R2C[p,c]",dim="p,c",tie="T3",langkah="PR-E7.2")

out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for f in os.listdir(out):
    if f in ("registry-L1.csv","registry-L2-E2.csv","registry-L3-PRD-03.csv","akun-tb-usulan.csv","registry-L2-IF.csv"): os.remove(os.path.join(out,f))
for tab,rows in ROWS.items():
    with open(os.path.join(out,f"registry-{tab}.csv"),"w",newline="",encoding="utf-8") as fh:
        w=csv.DictWriter(fh,fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab,len(rows))
with open(os.path.join(out,"akun-tb-usulan.csv"),"w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader(); w.writerows(AKUN.values())
print("akun",len(AKUN))
