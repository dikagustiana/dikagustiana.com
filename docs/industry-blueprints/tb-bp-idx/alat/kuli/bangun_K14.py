"""K14: engine E10 pendapatan berlangganan + paket OPS-74 (E10 + E8). Tanpa angka bisnis.
Menulis registry-L2-E10.csv, registry-L3-OPS-74.csv, akun-tambahan-K14.csv, dan PETA-OPS-74.csv.
Urutan: bangun_K14.py, tambal_engine.py hanya E10, rakit_paket.py, periksa_bp.py.
Pakai: python3 -I bangun_K14.py"""
import csv, glob, os, re

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = []

def A(kunci, nama, lapis, jenis): AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)
def AB(kunci, nama, jenis):
    A(kunci, nama, 2, jenis); BARU.append(kunci)

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

# akun yang sudah ada (usulan dasar dan kuli K1 sampai K12 yang sudah selesai)
_af = [os.path.join(BP, "akun-tb-usulan.csv")] + [os.path.join(BP, f"akun-tambahan-K{i}.csv") for i in range(1, 13)]
for f in _af:
    if os.path.exists(f):
        for a in csv.DictReader(open(f, encoding="utf-8")): A(a["kunci"], a["nama"], a["lapis"], a["jenis"])

# ---- daftar antarmuka (salinan IFK terbaru dari bangun_registry.py) ----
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

# ======================= AKUN BARU K14 =======================
AB("K14_PDPT_LANGGANAN","Pendapatan langganan – paket tetap berulang","pendapatan")
AB("K14_PDPT_PEMAKAIAN","Pendapatan langganan – pemakaian tarif berjenjang","pendapatan")
AB("K14_PDPT_KOMPENSASI","Pendapatan langganan – kompensasi tarif dari pemerintah","pendapatan")
AB("K14_PDPT_LISENSI","Pendapatan lisensi perpetual – alokasi harga","pendapatan")
AB("K14_PDPT_PEMELIHARAAN","Pendapatan pemeliharaan dan dukungan berulang","pendapatan")
AB("K14_PDPT_PERANGKAT","Pendapatan perangkat bundel – alokasi harga transaksi","pendapatan")
AB("K14_PDPT_AKTIVASI","Pendapatan aktivasi – diakui bertahap","pendapatan")
AB("K14_PDPT_KEDALUWARSA","Pendapatan saldo prabayar kedaluwarsa","pendapatan")
AB("K14_POT_DISKON","Potongan langganan – diskon dan promo","pendapatan")
AB("K14_POT_SLA","Potongan langganan – kredit SLA","pendapatan")
AB("K14_POT_BUNDEL","Potongan langganan – realisasi aset kontrak bundel","pendapatan")
AB("K14_HPP_PEMAKAIAN","Beban pokok langganan – biaya per pemakaian","beban")
AB("K14_HPP_DUKUNGAN","Beban pokok langganan – dukungan pelanggan","beban")
AB("K14_HPP_PASOKAN","Beban pokok langganan – pasokan dari engine lain","beban")
AB("K14_HPP_PERANGKAT","Beban pokok langganan – perangkat bundel terjual","beban")
AB("K14_PENY_PERANGKAT","Beban pokok langganan – penyusutan perangkat di lokasi pelanggan","beban")
AB("K14_AMORT_PL","Beban amortisasi perangkat lunak","beban")
AB("K14_BEBAN_GARANSI","Beban pokok langganan – garansi","beban")
AB("K14_HPP_PUNGUTAN","Beban pokok langganan – pungutan regulator atas pendapatan kotor","beban")
AB("K14_HPP_RUGI","Beban pokok langganan – kerugian kontrak","beban")
AB("K14_HPP_KARTU","Beban pokok langganan – kontrol kartu biaya","beban")
AB("K14_BEBAN_RD","Beban penelitian dan pengembangan","beban")
AB("K14_KOMISI_AMORT","Beban penjualan – amortisasi biaya memperoleh kontrak","beban")
AB("K14_KOMISI_PERP","Beban penjualan – komisi perpanjangan","beban")
AB("K14_OVH_PUSAT_DATA","Overhead layanan – pusat data dan kolokasi","beban")
AB("K14_OVH_KEAMANAN","Overhead layanan – keamanan siber dan kepatuhan","beban")
AB("K14_OVH_PEML_PLATFORM","Overhead layanan – pemeliharaan platform dan jaringan","beban")
AB("K14_OVH_ASURANSI","Overhead layanan – asuransi layanan dan tanggung gugat","beban")
AB("K14_PERS_PERANGKAT","Persediaan perangkat bundel","aset")
AB("K14_ASET_PERANGKAT","Aset tetap – perangkat di lokasi pelanggan, nilai buku (kelolaan engine)","aset")
AB("K14_ASET_PL_DEV","Aset takberwujud – perangkat lunak dalam pengembangan","aset")
AB("K14_ASET_PL_SIAP","Aset takberwujud – perangkat lunak siap pakai, nilai buku","aset")
AB("K14_ASET_KOMISI","Aset biaya memperoleh kontrak","aset")
AB("K14_ASET_BELUM_TAGIH","Aset kontrak – pendapatan langganan belum ditagih","aset")
AB("K14_ASET_BUNDEL","Aset kontrak – alokasi harga bundel perangkat","aset")
AB("K14_LIAB_MUKA","Liabilitas kontrak – pendapatan langganan diterima di muka","liabilitas")
AB("K14_LIAB_AKTIVASI","Liabilitas kontrak – pendapatan aktivasi ditangguhkan","liabilitas")
AB("K14_UTANG_PUNGUTAN","Utang pungutan regulator","liabilitas")
AB("K14_PROVISI_GARANSI","Provisi garansi langganan dan perangkat","liabilitas")
AB("K14_PROVISI_RUGI","Provisi kontrak merugi","liabilitas")

# ======================= ENGINE E10 =======================
T = "L2-E10"; E = "L2.E10"
def AS(nm, bag, lid, len_, sat, ars, dim, lk, src="", cat="", sifat="", akun="", fsli="", basis=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, src=src, cat=cat, sifat=sifat, akun=akun, fsli=fsli, basis=basis)
def RM(nm, bag, lid, len_, sat, ars, rumus, dim="-", fsli="", akun="", sifat="", basis="", cat="", lk=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, fsli=fsli, akun=akun, sifat=sifat, basis=basis, cat=cat, langkah=lk)
def CK(nm, bag, lid, len_, sat, rumus, dim="-", cat=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim=dim, cat=cat)
def AK(nm, bag, lid, len_, sat, ars, dim, src, akun="", fsli="", cat=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "AKTUAL", ars, dim=dim, src=src, akun=akun, fsli=fsli, cat=cat)
def DM(nm, bag, lid, len_, dim, lk, cat=""):
    R(T, f"{E}.{nm}", bag, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, langkah=lk, cat=cat)

L1S = "L1.0.SATU"; L1N = "L1.0.NOL"; HK = "L1.1.HARI_KAL"; BPT = "L1.0.BULAN_PER_TAHUN"

# ---- antarmuka (semua kunci) ----
ekspor_if(T, E, {
 "PDPT_NETO": f"JUMLAH_o({E}.PDPT_NETO[o,c])",
 "DASAR_PIUTANG": f"JUMLAH_o({E}.TAGIH[o,c]) * ({L1S} - {E}.PORSI_INTERNAL[c])",
 "PDPT_SAMPINGAN": L1N,
 "VOL_JUAL": f"JUMLAH_o({E}.PEL_TAGIH[o,c])",
 "HPP": f"JUMLAH_o({E}.HPP_O[o]) + JUMLAH_v({E}.HPP_PERANGKAT[v]) + {E}.BIAYA_PASOKAN + {E}.AMORT_PL + JUMLAH_v({E}.PENY_PERANGKAT[v]) + {E}.IDLE + {E}.VARIANS + {E}.BEBAN_RUGI_KONTRAK",
 "HPP_VAR": f"JUMLAH_o({E}.HPP_VAR_O[o]) + JUMLAH_v({E}.HPP_PERANGKAT[v]) + {E}.BIAYA_PASOKAN",
 "BELI": f"JUMLAH_v({E}.BELI_RP[v]) + {E}.BIAYA_PASOKAN",
 "SALDO_PERSEDIAAN": f"JUMLAH_v({E}.SALDO_PERANGKAT[v])",
 "ASET_OPS_LAIN": f"JUMLAH_o(JUMLAH_c({E}.ASET_BELUM_TAGIH[o,c] + {E}.ASET_BUNDEL[o,c] + {E}.ASET_KOMISI[o,c]))",
 "LIAB_OPS_LAIN": f"JUMLAH_o(JUMLAH_c({E}.SALDO_MUKA[o,c] + {E}.SALDO_AKTIVASI[o,c])) + {E}.SALDO_PUNGUTAN + {E}.SALDO_GARANSI + {E}.PROVISI_RUGI",
 "PL_LAIN": f"{L1N} - {E}.RD_TOTAL",
 "UPAH_VARIABEL": L1N,
 "HC_BUTUH": f"({E}.JAM_OPERASI + JUMLAH_h({E}.JAM_FASE[h])) / {E}.JAM_PRODUKTIF",
 "HC_HARIAN": L1N,
 "OVH_TUNAI": f"{E}.POOL_TUNAI + JUMLAH_o({E}.BIAYA_PAKAI_O[o] + {E}.BIAYA_DUKUNGAN[o])",
 "BEBAN_JUAL_ENGINE": f"JUMLAH_o(JUMLAH_c({E}.AMORT_KOMISI[o,c] + {E}.KOMISI_PERP[o,c]))",
 "BEBAN_JUAL_NONKAS": f"JUMLAH_o(JUMLAH_c({E}.AMORT_KOMISI[o,c]))",
 "SDM_DISERAP": f"{E}.PORSI_BERSAMA * (L1.9.BIAYA_SDM[k=LANGSUNG] + L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] + L1.9.BIAYA_SDM[k=STAF_PABRIK] + L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK])",
 "PDPT_INTERNAL": f"JUMLAH_c({E}.IF_PDPT_NETO[c] * {E}.PORSI_INTERNAL[c])",
 "DASAR_PPN": f"JUMLAH_o({E}.TAGIH[o,c] + {E}.TERIMA_MUKA[o,c]) * ({L1S} - {E}.PORSI_INTERNAL[c])",
 "BEBAN_KEUANGAN": L1N,
 "ASET_TETAP_LAIN": f"{E}.ASET_PL_DEV + {E}.ASET_PL_SIAP + JUMLAH_v({E}.ASET_PERANGKAT[v])",
 "CAPEX_LAIN": f"{E}.KAPITAL_TOTAL + JUMLAH_v({E}.CAPEX_PERANGKAT[v])",
 "PELEPASAN_LAIN": L1N, "LABA_LEPAS_LAIN": L1N,
 "PENY_LAIN": f"{E}.AMORT_PL + JUMLAH_v({E}.PENY_PERANGKAT[v])",
 "INVESTASI": L1N, "PDPT_INVESTASI_USAHA": L1N, "PDPT_INVESTASI_LAIN": L1N, "NONKAS_INVESTASI": L1N,
 "OCI_INVESTASI": L1N, "ARUS_INVESTASI_NETO": L1N, "PPH_FINAL_BEBAN": L1N, "PPH_FINAL_SETOR": L1N,
 "KOREKSI_FISKAL": L1N, "KAS_DIBATASI": L1N,
 "DASAR_PPN_MASUKAN": f"JUMLAH_v({E}.CAPEX_PERANGKAT[v])",
 "BUNGA_DIKAPITALISASI": L1N})

# ---- dimensi ----
DM("PAKET", 3, "Paket atau plan layanan", "Service package or plan", "o", "R2C R-A", "Anggota diisi lapis khusus; sebuah plan boleh memuat mode prabayar, pascabayar, atau pemakaian")
DM("KANAL", 3, "Kanal pendapatan", "Revenue channel", "c", "R2C R-A", "Posisi anggota harus sama dengan kanal engine lain dalam paket; engine ini hanya mengisi kanal miliknya dan mengekspor kosong untuk kanal engine lain")
DM("JENJANG", 3, "Jenjang tarif pemakaian", "Usage tariff tier", "t", "R2C R-B", "Urut dari volume terendah ke tertinggi")
DM("PERANGKAT", 6, "Jenis perangkat pelanggan", "Customer device type", "v", "INV I-B", "Perangkat bundel dijual atau dipasang dan dimiliki penyedia")
DM("SEGMEN", 2, "Segmen jaringan atau kapasitas layanan", "Network or service capacity segment", "w", "FA FA-B")
DM("JENIS_BIAYA", 5, "Jenis biaya per pemakaian", "Usage-based cost type", "y", "P2P C", "Mis. interkoneksi, bagi hasil konten, lisensi per pelanggan, server per pengguna")
DM("FASE", 9, "Fase kerja teknologi", "Technology work phase", "h", "PAY P-B", "Fase riset, pengembangan, dan pemeliharaan; jam operasi layanan dihitung terpisah")
DM("POOL", 4, "Pool biaya layanan", "Service cost pool", "g", "EXP E-A")

# ---- bagian 2: kapasitas layanan ----
AS("MUATAN_PEL", 2, "Beban kapasitas per pelanggan", "Capacity load per customer", "satuan kapasitas/pelanggan", "TARIF", "o", "FA FA-B", src="Data penggunaan sistem", cat="Satuan kapasitas mengikuti jenis layanan: bandwidth, penyewa, atau volume")
AS("PORSI_SEGMEN", 2, "Porsi beban plan di segmen jaringan", "Plan load share by network segment", "%", "TARIF", "o,w", "FA FA-B")
AS("KAP_JARINGAN", 2, "Kapasitas segmen per bulan", "Segment capacity per month", "satuan kapasitas", "TARIF", "w", "FA FA-B", src="Spesifikasi jaringan atau server")
RM("BEBAN_JARINGAN", 2, "Beban segmen per bulan", "Segment load per month", "satuan kapasitas", "KUANTITAS", f"JUMLAH_o({E}.PEL_TAGIH_O[o] * {E}.MUATAN_PEL[o] * {E}.PORSI_SEGMEN[o,w])", "w")
RM("UTIL_JARINGAN", 2, "Utilisasi segmen", "Segment utilisation", "%", "TARIF", f"{E}.BEBAN_JARINGAN[w] / {E}.KAP_JARINGAN[w]", "w")
RM("UTIL_PENENTU", 2, "Utilisasi segmen penentu", "Bottleneck utilisation", "%", "TARIF", f"MAKS_w({E}.UTIL_JARINGAN[w])")
RM("PENENTU", 2, "Segmen penentu", "Bottleneck segment", "teks", "TEKS", f"ARGMAKS_w({E}.UTIL_JARINGAN[w])")
CK("CEK_KAP_JARINGAN", 2, "Cek beban tidak melebihi kapasitas segmen", "Segment load within capacity check", "satuan kapasitas", f"MIN({L1N}, {E}.KAP_JARINGAN[w] - {E}.BEBAN_JARINGAN[w])", "w", "Negatif berarti pelanggan terlayani melebihi kapasitas terpasang")

# ---- bagian 3: pelanggan, ARPU, pendapatan ----
AS("PEL_BARU", 3, "Pelanggan baru", "New customers", "pelanggan", "KUANTITAS", "o,c", "R2C R-C", src="Sistem billing dan CRM", cat="Pelanggan awal bulan pertama datang dari saldo pembuka register pelanggan")
RM("PEL_BARU_BP", 3, "Pelanggan baru setelah skenario", "New customers after scenario", "pelanggan", "KUANTITAS", f"{E}.PEL_BARU[o,c] * ({L1S} + L1.17.SKEN_VOL)", "o,c")
AS("CHURN_PCT", 3, "Tingkat berhenti per bulan", "Monthly churn rate", "%", "TARIF", "o", "R2C R-H", src="Sistem billing")
RM("BERHENTI", 3, "Pelanggan berhenti", "Churned customers", "pelanggan", "KUANTITAS", f"AWAL({E}.PEL_AKHIR[o,c]) * {E}.CHURN_PCT[o]", "o,c")
RM("PEL_AKHIR", 3, "Pelanggan akhir bulan", "Closing customers", "pelanggan", "KUANTITAS", f"AWAL({E}.PEL_AKHIR[o,c]) + {E}.PEL_BARU_BP[o,c] - {E}.BERHENTI[o,c]", "o,c", cat="Awal ditambah baru dikurangi berhenti")
AS("PORSI_AKTIF_BARU", 3, "Porsi bulan pelanggan baru ditagih", "Share of month new customers are billed", "%", "TARIF", "o", "R2C R-C")
RM("PEL_TAGIH", 3, "Pelanggan ditagih bulan ini", "Billed customers", "pelanggan", "KUANTITAS", f"AWAL({E}.PEL_AKHIR[o,c]) - {E}.BERHENTI[o,c] + {E}.PEL_BARU_BP[o,c] * {E}.PORSI_AKTIF_BARU[o]", "o,c")
RM("PEL_TAGIH_O", 3, "Pelanggan ditagih per plan", "Billed customers by plan", "pelanggan", "KUANTITAS", f"JUMLAH_c({E}.PEL_TAGIH[o,c])", "o")
AK("PEL_BILLING", 3, "Pelanggan aktif menurut sistem billing", "Active customers per billing system", "pelanggan", "KUANTITAS", "o,c", "Sistem billing akhir bulan")
CK("CEK_PEL_BILLING", 3, "Cek pelanggan model sama dengan sistem billing", "Model customers vs billing system", "pelanggan", f"{E}.PEL_AKHIR[o,c] - {E}.PEL_BILLING[o,c]", "o,c", "Hanya bulan aktual; selisih adalah pelanggan belum diaktifkan atau berhenti belum diproses")
AS("ARPU", 3, "Harga paket tetap per pelanggan per bulan", "Fixed plan fee per customer per month", "Rp/pelanggan", "TARIF", "o,c", "R2C R-B", src="Daftar harga paket")
RM("ARPU_BP", 3, "Harga paket setelah skenario", "Plan fee after scenario", "Rp/pelanggan", "TARIF", f"{E}.ARPU[o,c] * ({L1S} + L1.17.SKEN_HARGA)", "o,c")
AS("VOL_PEL", 3, "Pemakaian per pelanggan per bulan", "Usage per customer per month", "satuan/pelanggan", "KUANTITAS", "o,c", "R2C R-C", src="Meter pelanggan atau log pemakaian", cat="Isi hanya untuk plan mode pemakaian")
AS("BATAS_BAWAH", 3, "Batas bawah jenjang", "Tier lower bound", "satuan/pelanggan", "KUANTITAS", "o,t", "R2C R-B")
AS("BATAS_ATAS", 3, "Batas atas jenjang", "Tier upper bound", "satuan/pelanggan", "KUANTITAS", "o,t", "R2C R-B", cat="Kosong berarti tanpa batas pada jenjang tertinggi")
AS("TARIF_JENJANG", 3, "Tarif jenjang", "Tier tariff", "Rp/satuan", "TARIF", "o,t", "R2C R-B", src="Keputusan tarif")
RM("TARIF_PAKAI", 3, "Tagihan pemakaian per pelanggan", "Usage charge per customer", "Rp/pelanggan", "TARIF",
   f"JUMLAH_t({E}.TARIF_JENJANG[o,t] * MAKS({L1N}, MIN_BATAS({E}.VOL_PEL[o,c], {E}.BATAS_ATAS[o,t]) - {E}.BATAS_BAWAH[o,t])) * ({L1S} + L1.17.SKEN_HARGA)", "o,c",
   cat="Jumlah volume di tiap jenjang dikali tarif jenjang itu")
RM("VOL_TERTAGIH", 3, "Volume tertagih", "Billed volume", "satuan", "KUANTITAS", f"{E}.PEL_TAGIH[o,c] * {E}.VOL_PEL[o,c]", "o,c")
AS("KOMPENSASI_UNIT", 3, "Kompensasi tarif per satuan dari pemerintah", "Government tariff compensation per unit", "Rp/satuan", "TARIF", "o,c", "R2C R-B", cat="Dipakai bila tarif ditetapkan di bawah biaya; piutangnya mengikuti DSO kanal")
RM("PDPT_TETAP", 3, "Pendapatan paket tetap", "Fixed plan revenue", "Rp", "ARUS", f"{E}.PEL_TAGIH[o,c] * {E}.ARPU_BP[o,c]", "o,c", fsli="Pendapatan – langganan", akun="K14_PDPT_LANGGANAN")
RM("PDPT_PAKAI", 3, "Pendapatan pemakaian berjenjang", "Tiered usage revenue", "Rp", "ARUS", f"{E}.PEL_TAGIH[o,c] * {E}.TARIF_PAKAI[o,c]", "o,c", fsli="Pendapatan – pemakaian", akun="K14_PDPT_PEMAKAIAN")
RM("PDPT_KOMPENSASI", 3, "Pendapatan kompensasi tarif", "Tariff compensation revenue", "Rp", "ARUS", f"{E}.VOL_TERTAGIH[o,c] * {E}.KOMPENSASI_UNIT[o,c]", "o,c", fsli="Pendapatan – kompensasi tarif", akun="K14_PDPT_KOMPENSASI")
AS("LIS_BARU", 3, "Lisensi perpetual diserahkan", "Perpetual licences delivered", "unit", "KUANTITAS", "o,c", "R2C R-C", src="Catatan penyerahan kunci lisensi")
AS("HARGA_LISENSI", 3, "Harga lisensi hasil alokasi harga transaksi", "Licence price after transaction price allocation", "Rp/unit", "TARIF", "o,c", "R2C R-B", src="Memo alokasi harga transaksi")
RM("LIS_BARU_BP", 3, "Lisensi diserahkan setelah skenario", "Licences delivered after scenario", "unit", "KUANTITAS", f"{E}.LIS_BARU[o,c] * ({L1S} + L1.17.SKEN_VOL)", "o,c")
RM("HARGA_LISENSI_BP", 3, "Harga lisensi setelah skenario", "Licence price after scenario", "Rp/unit", "TARIF", f"{E}.HARGA_LISENSI[o,c] * ({L1S} + L1.17.SKEN_HARGA)", "o,c")
RM("LIS_TERPASANG", 3, "Lisensi terpasang akhir bulan", "Closing installed licences", "unit", "KUANTITAS", f"AWAL({E}.LIS_TERPASANG[o,c]) + {E}.LIS_BARU_BP[o,c]", "o,c")
RM("PDPT_LISENSI", 3, "Pendapatan lisensi saat penyerahan", "Licence revenue at delivery", "Rp", "ARUS", f"{E}.LIS_BARU_BP[o,c] * {E}.HARGA_LISENSI_BP[o,c]", "o,c", fsli="Pendapatan – lisensi", akun="K14_PDPT_LISENSI")
AS("PORSI_PEMELIHARAAN", 3, "Tarif pemeliharaan tahunan atas nilai lisensi terpasang", "Annual maintenance rate on installed licence value", "%", "TARIF", "o", "R2C R-B")
RM("PDPT_PEMELIHARAAN", 3, "Pendapatan pemeliharaan sepanjang periode dukungan", "Maintenance revenue over support period", "Rp", "ARUS",
   f"AWAL({E}.LIS_TERPASANG[o,c]) * {E}.HARGA_LISENSI_BP[o,c] * {E}.PORSI_PEMELIHARAAN[o] / {BPT}", "o,c", fsli="Pendapatan – pemeliharaan dan dukungan", akun="K14_PDPT_PEMELIHARAAN",
   cat="Nilai lisensi terpasang awal bulan dikali tarif tahunan dibagi bulan per tahun")

# diskon, kredit SLA
AS("DISKON_PCT", 3, "Diskon dan promo atas tagihan berulang", "Discount and promotion on recurring charges", "%", "TARIF", "o,c", "R2C R-B")
RM("DISKON", 3, "Diskon dan promo", "Discounts and promotions", "Rp", "ARUS", f"({E}.PDPT_TETAP[o,c] + {E}.PDPT_PAKAI[o,c]) * {E}.DISKON_PCT[o,c]", "o,c", fsli="Pendapatan – potongan", akun="K14_POT_DISKON")
AS("MENIT_HENTI", 3, "Menit henti layanan per bulan", "Service downtime minutes per month", "menit", "KUANTITAS", "o", "R2C R-H", src="Laporan ketersediaan")
AS("MENIT_TARGET", 3, "Menit henti yang masih dalam target SLA", "Downtime minutes allowed under SLA", "menit", "KUANTITAS", "o", "R2C R-H")
AS("TARIF_KREDIT", 3, "Kredit SLA per menit di atas target per pelanggan", "SLA credit per excess minute per customer", "Rp/menit/pelanggan", "TARIF", "o", "R2C R-H")
RM("KREDIT_SLA", 3, "Kredit SLA", "SLA credits", "Rp", "ARUS", f"MAKS({L1N}, {E}.MENIT_HENTI[o] - {E}.MENIT_TARGET[o]) * {E}.TARIF_KREDIT[o] * {E}.PEL_TAGIH[o,c]", "o,c", fsli="Pendapatan – kredit SLA", akun="K14_POT_SLA")

# bundel perangkat dan alokasi harga
AS("PERANGKAT_BARU", 3, "Perangkat per pelanggan baru", "Devices per new customer", "unit/pelanggan", "KUANTITAS", "o,v", "R2C R-C")
AS("PORSI_DIJUAL", 3, "Porsi perangkat dijual lewat bundel", "Share of devices sold in bundles", "%", "TARIF", "v", "R2C R-B", cat="Sisa perangkat dipasang di lokasi pelanggan dan dimiliki penyedia")
AS("BAYAR_PERANGKAT", 3, "Harga perangkat yang ditagih ke pelanggan", "Device price billed to customer", "Rp/unit", "TARIF", "o,v", "R2C R-B", src="Penawaran bundel")
AS("SSP_PERANGKAT", 3, "Harga jual berdiri sendiri perangkat", "Device stand-alone selling price", "Rp/unit", "TARIF", "v", "R2C R-B", src="Daftar harga perangkat")
AS("SSP_BERULANG", 3, "Harga jual berdiri sendiri layanan berulang selama komitmen", "Recurring service stand-alone price over commitment", "Rp/pelanggan", "TARIF", "o", "R2C R-B")
AS("KOMITMEN_KONTRAK", 3, "Imbalan layanan berulang selama masa komitmen", "Recurring consideration over commitment term", "Rp/pelanggan", "TARIF", "o", "R2C R-B", src="Kontrak berlangganan")
RM("ALOK_PERANGKAT", 3, "Harga perangkat hasil alokasi harga bundel", "Device price after bundle allocation", "Rp/unit", "TARIF",
   f"({E}.BAYAR_PERANGKAT[o,v] + {E}.KOMITMEN_KONTRAK[o]) * {E}.SSP_PERANGKAT[v] / ({E}.SSP_PERANGKAT[v] + {E}.SSP_BERULANG[o])", "o,v",
   cat="Harga transaksi bundel dibagi menurut harga jual berdiri sendiri perangkat dan layanan berulang")
RM("UNIT_BUNDEL", 3, "Perangkat bundel diserahkan", "Bundled devices delivered", "unit", "KUANTITAS", f"{E}.PEL_BARU_BP[o,c] * {E}.PERANGKAT_BARU[o,v] * {E}.PORSI_DIJUAL[v]", "o,c,v")
RM("PDPT_PERANGKAT", 3, "Pendapatan perangkat bundel pada penyerahan", "Bundled device revenue at delivery", "Rp", "ARUS", f"JUMLAH_v({E}.UNIT_BUNDEL[o,c,v] * {E}.ALOK_PERANGKAT[o,v])", "o,c", fsli="Pendapatan – perangkat bundel", akun="K14_PDPT_PERANGKAT")
RM("TAGIH_PERANGKAT", 3, "Perangkat bundel ditagih", "Bundled devices billed", "Rp", "SUBTOTAL", f"JUMLAH_v({E}.UNIT_BUNDEL[o,c,v] * {E}.BAYAR_PERANGKAT[o,v])", "o,c", fsli="Analisis")
AS("UMUR_PELANGGAN", 3, "Umur pelanggan rata-rata", "Average customer life", "bulan", "KUANTITAS", "o", "R2C R-H", cat="Dasar amortisasi aktivasi, aset kontrak bundel, dan biaya memperoleh kontrak")
RM("REALISASI_BUNDEL", 3, "Realisasi aset kontrak bundel mengurangi pendapatan berulang", "Bundle contract asset release against recurring revenue", "Rp", "ARUS", f"AWAL({E}.ASET_BUNDEL[o,c]) / {E}.UMUR_PELANGGAN[o]", "o,c", fsli="Pendapatan – potongan", akun="K14_POT_BUNDEL")
RM("ASET_BUNDEL", 3, "Aset kontrak bundel perangkat", "Bundle device contract asset", "Rp", "SALDO", f"AWAL({E}.ASET_BUNDEL[o,c]) + {E}.PDPT_PERANGKAT[o,c] - {E}.TAGIH_PERANGKAT[o,c] - {E}.REALISASI_BUNDEL[o,c]", "o,c", fsli="Aset kontrak", akun="K14_ASET_BUNDEL",
   cat="Pendapatan perangkat melebihi tagihan perangkat; saldo negatif berarti liabilitas kontrak bundel")

# aktivasi ditangguhkan
AS("BIAYA_AKTIVASI", 3, "Biaya aktivasi per pelanggan baru", "Activation fee per new customer", "Rp/pelanggan", "TARIF", "o,c", "R2C R-B")
RM("TAGIH_AKTIVASI", 3, "Biaya aktivasi ditagih", "Activation fees billed", "Rp", "SUBTOTAL", f"{E}.PEL_BARU_BP[o,c] * {E}.BIAYA_AKTIVASI[o,c]", "o,c", fsli="Analisis")
RM("PDPT_AKTIVASI", 3, "Pendapatan aktivasi diakui bertahap", "Activation revenue recognised over customer life", "Rp", "ARUS", f"AWAL({E}.SALDO_AKTIVASI[o,c]) / {E}.UMUR_PELANGGAN[o]", "o,c", fsli="Pendapatan – aktivasi", akun="K14_PDPT_AKTIVASI")
RM("SALDO_AKTIVASI", 3, "Pendapatan aktivasi ditangguhkan", "Deferred activation revenue", "Rp", "SALDO", f"AWAL({E}.SALDO_AKTIVASI[o,c]) + {E}.TAGIH_AKTIVASI[o,c] - {E}.PDPT_AKTIVASI[o,c]", "o,c", fsli="Liabilitas kontrak", akun="K14_LIAB_AKTIVASI")

# mode tagih: prabayar dan pascabayar
RM("PDPT_BERULANG", 3, "Pendapatan berulang neto sebelum mode tagih", "Recurring revenue net before billing mode", "Rp", "SUBTOTAL", f"{E}.PDPT_TETAP[o,c] + {E}.PDPT_PAKAI[o,c] - {E}.DISKON[o,c] - {E}.KREDIT_SLA[o,c] - {E}.REALISASI_BUNDEL[o,c]", "o,c", fsli="Pendapatan")
AS("PORSI_PRABAYAR", 3, "Porsi pendapatan berulang plan dibayar di muka", "Share of plan recurring revenue paid in advance", "%", "TARIF", "o", "R2C R-D", cat="Penuh berarti plan prabayar; kosong berarti plan pascabayar")
AS("HARI_MUKA", 3, "Hari cakupan saldo prabayar", "Prepaid coverage days", "hari", "KUANTITAS", "o", "R2C R-D")
RM("DIAKUI_MUKA", 3, "Pendapatan diakui dari saldo prabayar", "Revenue drawn from prepaid balance", "Rp", "SUBTOTAL", f"{E}.PDPT_BERULANG[o,c] * {E}.PORSI_PRABAYAR[o]", "o,c", fsli="Analisis")
AS("PORSI_KEDALUWARSA", 3, "Porsi saldo prabayar awal bulan yang kedaluwarsa", "Share of opening prepaid balance expiring", "%", "TARIF", "o", "R2C R-D", src="Kebijakan masa berlaku saldo")
RM("KEDALUWARSA", 3, "Pendapatan saldo prabayar kedaluwarsa", "Expired prepaid balance revenue", "Rp", "ARUS", f"AWAL({E}.SALDO_MUKA[o,c]) * {E}.PORSI_KEDALUWARSA[o]", "o,c", fsli="Pendapatan – saldo kedaluwarsa", akun="K14_PDPT_KEDALUWARSA")
RM("SALDO_TARGET_MUKA", 3, "Saldo prabayar yang dijaga", "Target prepaid balance", "Rp", "SUBTOTAL", f"{E}.DIAKUI_MUKA[o,c] * {E}.HARI_MUKA[o] / {HK}", "o,c", fsli="Analisis")
RM("TERIMA_MUKA", 3, "Kas diterima di muka dari pelanggan prabayar", "Cash received in advance from prepaid customers", "Rp", "SUBTOTAL", f"MAKS({L1N}, {E}.SALDO_TARGET_MUKA[o,c] - AWAL({E}.SALDO_MUKA[o,c]) + {E}.DIAKUI_MUKA[o,c] + {E}.KEDALUWARSA[o,c])", "o,c", fsli="Analisis",
   cat="Dasar PPN atas kas diterima; tidak ikut dasar piutang")
RM("SALDO_MUKA", 3, "Liabilitas kontrak prabayar", "Prepaid contract liability", "Rp", "SALDO", f"AWAL({E}.SALDO_MUKA[o,c]) + {E}.TERIMA_MUKA[o,c] - {E}.DIAKUI_MUKA[o,c] - {E}.KEDALUWARSA[o,c]", "o,c", fsli="Liabilitas kontrak", akun="K14_LIAB_MUKA")
AK("SALDO_MUKA_GL", 3, "Saldo diterima di muka menurut buku besar", "Prepaid balance per general ledger", "Rp", "SALDO", "-", "Buku besar liabilitas kontrak", akun="K14_LIAB_MUKA", fsli="Liabilitas kontrak")
CK("CEK_MUKA_GL", 3, "Cek saldo diterima di muka model sama dengan buku besar", "Prepaid balance model vs ledger", "Rp", f"JUMLAH_o(JUMLAH_c({E}.SALDO_MUKA[o,c])) - {E}.SALDO_MUKA_GL", "-", "Selisih adalah top-up belum dialokasikan atau kedaluwarsa belum diproses")
AS("HARI_BELUM_TAGIH", 3, "Hari pemakaian belum ditagih saat tutup bulan", "Unbilled usage days at month end", "hari", "KUANTITAS", "o", "R2C R-F")
RM("PDPT_PASCA", 3, "Pendapatan plan pascabayar", "Postpaid plan revenue", "Rp", "SUBTOTAL", f"{E}.PDPT_BERULANG[o,c] * ({L1S} - {E}.PORSI_PRABAYAR[o]) + {E}.PDPT_KOMPENSASI[o,c]", "o,c", fsli="Pendapatan")
RM("ASET_BELUM_TAGIH", 3, "Pendapatan pascabayar belum ditagih", "Unbilled postpaid revenue", "Rp", "SALDO", f"{E}.PDPT_PASCA[o,c] * {E}.HARI_BELUM_TAGIH[o] / {HK}", "o,c", fsli="Aset kontrak", akun="K14_ASET_BELUM_TAGIH")

RM("PDPT_KOTOR", 3, "Pendapatan kotor sebelum pengurang", "Gross revenue before deductions", "Rp", "SUBTOTAL",
   f"{E}.PDPT_TETAP[o,c] + {E}.PDPT_PAKAI[o,c] + {E}.PDPT_KOMPENSASI[o,c] + {E}.PDPT_LISENSI[o,c] + {E}.PDPT_PEMELIHARAAN[o,c] + {E}.PDPT_PERANGKAT[o,c] + {E}.PDPT_AKTIVASI[o,c] + {E}.KEDALUWARSA[o,c]", "o,c", fsli="Pendapatan – kotor")
RM("PDPT_NETO", 3, "Pendapatan bersih", "Net revenue", "Rp", "SUBTOTAL", f"{E}.PDPT_KOTOR[o,c] - {E}.DISKON[o,c] - {E}.KREDIT_SLA[o,c] - {E}.REALISASI_BUNDEL[o,c]", "o,c", fsli="Pendapatan")
RM("TAGIH", 3, "Tagihan terbit selain prabayar", "Invoices issued excluding prepaid", "Rp", "SUBTOTAL",
   f"{E}.PDPT_NETO[o,c] - {E}.DIAKUI_MUKA[o,c] - {E}.KEDALUWARSA[o,c] - ({E}.ASET_BELUM_TAGIH[o,c] - AWAL({E}.ASET_BELUM_TAGIH[o,c])) + ({E}.SALDO_AKTIVASI[o,c] - AWAL({E}.SALDO_AKTIVASI[o,c])) - ({E}.ASET_BUNDEL[o,c] - AWAL({E}.ASET_BUNDEL[o,c]))",
   "o,c", fsli="Analisis", cat="Dasar piutang hanya tagihan yang terbit; yang belum ditagih ada di aset kontrak dan yang dibayar di muka tidak ikut")
AK("PDPT_BILLING", 3, "Pendapatan berulang menurut sistem billing", "Recurring revenue per billing system", "Rp", "ARUS", "o,c", "Laporan pendapatan sistem billing", akun="K14_PDPT_LANGGANAN", fsli="Pendapatan – langganan")
CK("CEK_PDPT_BILLING", 3, "Cek pendapatan berulang model sama dengan sistem billing", "Recurring revenue model vs billing system", "Rp", f"{E}.PDPT_BERULANG[o,c] - {E}.PDPT_BILLING[o,c]", "o,c", "Hanya bulan aktual")

# ARR dan NRR
RM("ARR", 3, "Pendapatan berulang tahunan", "Annual recurring revenue", "Rp", "MEMO", f"{E}.PEL_AKHIR[o,c] * {E}.ARPU_BP[o,c] * {BPT}", "o,c", fsli="Analisis")
RM("ARR_AWAL", 3, "ARR awal bulan", "Opening ARR", "Rp", "MEMO", f"AWAL({E}.PEL_AKHIR[o,c]) * AWAL({E}.ARPU_BP[o,c]) * {BPT}", "o,c", fsli="Analisis")
RM("ARR_CHURN", 3, "ARR hilang karena berhenti", "ARR lost to churn", "Rp", "MEMO", f"{E}.BERHENTI[o,c] * AWAL({E}.ARPU_BP[o,c]) * {BPT}", "o,c", fsli="Analisis")
RM("ARR_EKSPANSI", 3, "Ekspansi neto ARR dari perubahan harga pada pelanggan bertahan", "Net ARR expansion on retained customers", "Rp", "MEMO", f"(AWAL({E}.PEL_AKHIR[o,c]) - {E}.BERHENTI[o,c]) * ({E}.ARPU_BP[o,c] - AWAL({E}.ARPU_BP[o,c])) * {BPT}", "o,c", fsli="Analisis")
RM("NRR", 3, "Retensi pendapatan neto", "Net revenue retention", "%", "TARIF", f"(JUMLAH_c({E}.ARR_AWAL[o,c]) - JUMLAH_c({E}.ARR_CHURN[o,c]) + JUMLAH_c({E}.ARR_EKSPANSI[o,c])) / JUMLAH_c({E}.ARR_AWAL[o,c])", "o")

# pungutan regulator
AS("PUNGUTAN_PCT", 3, "Pungutan regulator atas pendapatan kotor", "Regulator levy on gross revenue", "%", "TARIF", "c", "TAX T-B", sifat="VAR", src="Ketentuan regulator")
RM("PUNGUTAN", 3, "Beban pungutan regulator", "Regulator levy expense", "Rp", "ARUS", f"{E}.PDPT_KOTOR[o,c] * {E}.PUNGUTAN_PCT[c]", "o,c", fsli="Beban pokok – pungutan regulator", akun="K14_HPP_PUNGUTAN", sifat="VAR")
AS("HARI_BAYAR_PUNGUTAN", 3, "Hari pungutan belum disetor saat tutup bulan", "Days of levy unpaid at month end", "hari", "KUANTITAS", "-", "TAX T-D")
RM("SALDO_PUNGUTAN", 3, "Utang pungutan regulator", "Regulator levy payable", "Rp", "SALDO", f"JUMLAH_o(JUMLAH_c({E}.PUNGUTAN[o,c])) * {E}.HARI_BAYAR_PUNGUTAN / {HK}", "-", fsli="Liabilitas lain", akun="K14_UTANG_PUNGUTAN")

# ---- bagian 5/6: perangkat: persediaan bundel dan aset di lokasi pelanggan ----
RM("KEBUTUHAN_UNIT", 6, "Kebutuhan perangkat untuk pelanggan baru", "Device need for new customers", "unit", "KUANTITAS", f"JUMLAH_o(JUMLAH_c({E}.PEL_BARU_BP[o,c]) * {E}.PERANGKAT_BARU[o,v])", "v")
RM("UNIT_JUAL", 6, "Perangkat dijual lewat bundel", "Devices sold in bundles", "unit", "KUANTITAS", f"{E}.KEBUTUHAN_UNIT[v] * {E}.PORSI_DIJUAL[v]", "v")
RM("UNIT_PASANG", 6, "Perangkat dipasang dan dimiliki penyedia", "Devices installed and owned", "unit", "KUANTITAS", f"{E}.KEBUTUHAN_UNIT[v] * ({L1S} - {E}.PORSI_DIJUAL[v])", "v")
AS("HARGA_LOKAL", 6, "Harga beli perangkat rupiah", "Device purchase price in rupiah", "Rp/unit", "TARIF", "v", "P2P C", src="Faktur pemasok", cat="Isi harga rupiah atau harga USD, bukan keduanya")
AS("HARGA_USD", 6, "Harga beli perangkat USD", "Device purchase price in USD", "USD/unit", "TARIF", "v", "P2P G")
RM("HARGA_PERANGKAT", 6, "Harga beli perangkat setelah kurs dan skenario", "Device purchase price after FX and scenario", "Rp/unit", "TARIF", f"({E}.HARGA_LOKAL[v] + {E}.HARGA_USD[v] * L1.1.KURS) * ({L1S} + L1.17.SKEN_BAHAN)", "v")
AS("DIO_PERANGKAT", 6, "Hari stok perangkat", "Device stock days", "hari", "KUANTITAS", "v", "INV I-C")
RM("STOK_TARGET", 6, "Stok perangkat target akhir bulan", "Target closing device stock", "unit", "KUANTITAS", f"BERIKUT({E}.UNIT_JUAL[v]) * {E}.DIO_PERANGKAT[v] / {HK}", "v")
RM("BELI_UNIT", 6, "Pembelian perangkat bundel", "Bundle device purchases", "unit", "KUANTITAS", f"MAKS({L1N}, {E}.UNIT_JUAL[v] + {E}.STOK_TARGET[v] - AWAL({E}.STOK_UNIT[v]))", "v")
RM("STOK_UNIT", 6, "Stok perangkat akhir", "Closing device stock", "unit", "KUANTITAS", f"AWAL({E}.STOK_UNIT[v]) + {E}.BELI_UNIT[v] - {E}.UNIT_JUAL[v]", "v")
RM("BELI_RP", 6, "Nilai pembelian perangkat bundel", "Bundle device purchase value", "Rp", "ARUS", f"{E}.BELI_UNIT[v] * {E}.HARGA_PERANGKAT[v]", "v", fsli="Persediaan perangkat", akun="K14_PERS_PERANGKAT", lk="P2P D")
RM("HARGA_RATA", 6, "Harga rata-rata tertimbang perangkat", "Weighted average device cost", "Rp/unit", "TARIF", f"(AWAL({E}.SALDO_PERANGKAT[v]) + {E}.BELI_RP[v]) / (AWAL({E}.STOK_UNIT[v]) + {E}.BELI_UNIT[v])", "v")
RM("HPP_PERANGKAT", 6, "Beban pokok perangkat bundel terjual", "Cost of bundled devices sold", "Rp", "ARUS", f"{E}.UNIT_JUAL[v] * {E}.HARGA_RATA[v]", "v", fsli="Beban pokok – perangkat bundel", akun="K14_HPP_PERANGKAT", sifat="VAR")
RM("SALDO_PERANGKAT", 6, "Saldo persediaan perangkat", "Device inventory balance", "Rp", "SALDO", f"AWAL({E}.SALDO_PERANGKAT[v]) + {E}.BELI_RP[v] - {E}.HPP_PERANGKAT[v]", "v", fsli="Persediaan perangkat", akun="K14_PERS_PERANGKAT")
CK("CEK_MUTASI_PERANGKAT", 6, "Cek saldo perangkat = unit × biaya rata-rata", "Device roll-forward check", "Rp", f"{E}.SALDO_PERANGKAT[v] - {E}.STOK_UNIT[v] * {E}.HARGA_RATA[v]", "v")
AK("PERSEDIAAN_GL", 6, "Saldo persediaan perangkat menurut buku besar", "Device inventory per ledger", "Rp", "SALDO", "v", "Kartu stok dan buku besar", akun="K14_PERS_PERANGKAT", fsli="Persediaan perangkat")
CK("CEK_PERSEDIAAN_GL", 6, "Cek persediaan perangkat model sama dengan buku besar", "Device inventory model vs ledger", "Rp", f"{E}.SALDO_PERANGKAT[v] - {E}.PERSEDIAAN_GL[v]", "v", "Hanya bulan aktual")
AS("HARGA_PASANG", 6, "Biaya perolehan perangkat dipasang per unit", "Installed device cost per unit", "Rp/unit", "TARIF", "v", "FA FA-B", src="Faktur pemasok dan berita acara pasang")
AS("UMUR_PERANGKAT", 6, "Sisa umur rata-rata perangkat dipasang", "Average remaining life of installed devices", "bulan", "KUANTITAS", "v", "FA FA-D")
RM("CAPEX_PERANGKAT", 6, "Pengadaan perangkat dipasang", "Installed device capex", "Rp", "ARUS", f"{E}.UNIT_PASANG[v] * {E}.HARGA_PASANG[v] * ({L1S} + L1.17.SKEN_BAHAN)", "v", fsli="Aset tetap perangkat pelanggan", akun="K14_ASET_PERANGKAT", lk="FA FA-B",
   cat="Dibeli langsung dengan PPN masukan lewat dasar PPN masukan engine; tidak lewat register aset lapis umum")
RM("PENY_PERANGKAT", 6, "Penyusutan perangkat di lokasi pelanggan", "Customer-premises device depreciation", "Rp", "ARUS", f"AWAL({E}.ASET_PERANGKAT[v]) / {E}.UMUR_PERANGKAT[v]", "v", fsli="Beban pokok – penyusutan perangkat pelanggan", akun="K14_PENY_PERANGKAT", sifat="TETAP")
RM("ASET_PERANGKAT", 6, "Nilai buku perangkat di lokasi pelanggan", "Customer-premises device net book value", "Rp", "SALDO", f"AWAL({E}.ASET_PERANGKAT[v]) + {E}.CAPEX_PERANGKAT[v] - {E}.PENY_PERANGKAT[v]", "v", fsli="Aset tetap perangkat pelanggan", akun="K14_ASET_PERANGKAT")

# ---- bagian 4/9/11: SDM teknologi, kapitalisasi pengembangan (porsi pool SDM ke aset engine), amortisasi ----
RM("DASAR_SDM", 9, "Biaya SDM tenaga teknologi dan layanan yang dipikul engine", "Technology and service staff cost borne by engine", "Rp", "SUBTOTAL", "(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E10.PORSI_BERSAMA)", fsli="Biaya teknologi", sifat="SEMI", basis="JAM_ORANG", lk="PAY P-D",
   cat="Dipecah menurut jam kerja: kapitalisasi, beban penelitian dan pengembangan, sisanya pool layanan; tidak lewat register capex lapis umum")
AS("JAM_FASE", 9, "Jam tenaga teknologi per fase", "Technology staff hours by phase", "jam", "KUANTITAS", "h", "PAY P-B", src="Timesheet mingguan")
AS("JAM_OPERASI", 9, "Jam tenaga operasi layanan", "Service operations staff hours", "jam", "KUANTITAS", "-", "PAY P-B", src="Timesheet mingguan")
AS("JAM_PRODUKTIF", 9, "Jam produktif per orang per bulan", "Productive hours per person per month", "jam/orang", "KUANTITAS", "-", "PAY P-B")
RM("BIAYA_JAM", 9, "Biaya per jam tenaga teknologi", "Cost per technology hour", "Rp/jam", "TARIF", f"{E}.DASAR_SDM / ({E}.JAM_OPERASI + JUMLAH_h({E}.JAM_FASE[h]))", cat="Gaji beban penuh dibagi jam produktif")
AS("PORSI_KAPITAL", 9, "Porsi jam fase yang memenuhi syarat kapitalisasi", "Capitalisable share of phase hours", "%", "TARIF", "h", "PAY P-B", cat="Penuh pada fase pengembangan setelah tonggak kapitalisasi terpenuhi; kosong untuk riset dan pemeliharaan")
RM("KAPITAL", 9, "Biaya pengembangan dikapitalisasi", "Capitalised development cost", "Rp", "ARUS", f"{E}.JAM_FASE[h] * {E}.BIAYA_JAM * {E}.PORSI_KAPITAL[h]", "h", fsli="Aset takberwujud – perangkat lunak dalam pengembangan", akun="K14_ASET_PL_DEV", lk="PAY P-D")
RM("BEBAN_RD", 9, "Beban penelitian dan pengembangan", "Research and development expense", "Rp", "ARUS", f"{E}.JAM_FASE[h] * {E}.BIAYA_JAM * ({L1S} - {E}.PORSI_KAPITAL[h])", "h", fsli="Beban penelitian dan pengembangan", akun="K14_BEBAN_RD", sifat="SEMI", lk="PAY P-D")
RM("KAPITAL_TOTAL", 9, "Total biaya pengembangan dikapitalisasi", "Total capitalised development cost", "Rp", "SUBTOTAL", f"JUMLAH_h({E}.KAPITAL[h])", fsli="Aset takberwujud – perangkat lunak dalam pengembangan")
RM("RD_TOTAL", 9, "Total beban penelitian dan pengembangan", "Total R&D expense", "Rp", "SUBTOTAL", f"JUMLAH_h({E}.BEBAN_RD[h])", fsli="Beban penelitian dan pengembangan")
CK("CEK_KAPITAL", 9, "Cek kapitalisasi dan beban tidak melebihi biaya SDM", "Capitalisation and expense within staff cost check", "Rp", f"MIN({L1N}, {E}.DASAR_SDM - {E}.KAPITAL_TOTAL - {E}.RD_TOTAL)")
AS("PORSI_RILIS", 11, "Porsi perangkat lunak dalam pengembangan dirilis ke siap pakai", "Share of software in development released", "%", "TARIF", "-", "FA FA-C", cat="Diisi pada bulan rilis umum")
RM("RILIS", 11, "Pengalihan ke perangkat lunak siap pakai", "Transfer to software in use", "Rp", "SUBTOTAL", f"(AWAL({E}.ASET_PL_DEV) + {E}.KAPITAL_TOTAL) * {E}.PORSI_RILIS", fsli="Analisis")
AS("UMUR_MANFAAT", 11, "Umur manfaat perangkat lunak", "Software useful life", "bulan", "KUANTITAS", "-", "FA FA-D")
RM("AMORT_PL", 11, "Amortisasi perangkat lunak ke beban pokok", "Software amortisation to cost of revenue", "Rp", "ARUS", f"AWAL({E}.ASET_PL_SIAP) / {E}.UMUR_MANFAAT", fsli="Beban amortisasi perangkat lunak", akun="K14_AMORT_PL", sifat="TETAP")
RM("ASET_PL_DEV", 11, "Perangkat lunak dalam pengembangan", "Software under development", "Rp", "SALDO", f"AWAL({E}.ASET_PL_DEV) + {E}.KAPITAL_TOTAL - {E}.RILIS", fsli="Aset takberwujud – perangkat lunak dalam pengembangan", akun="K14_ASET_PL_DEV")
RM("ASET_PL_SIAP", 11, "Perangkat lunak siap pakai", "Software in use", "Rp", "SALDO", f"AWAL({E}.ASET_PL_SIAP) + {E}.RILIS - {E}.AMORT_PL", fsli="Aset takberwujud – perangkat lunak siap pakai", akun="K14_ASET_PL_SIAP")
AK("AMORT_GL", 11, "Amortisasi perangkat lunak menurut buku besar", "Software amortisation per ledger", "Rp", "ARUS", "-", "Buku besar beban amortisasi", akun="K14_AMORT_PL", fsli="Beban amortisasi perangkat lunak")
CK("CEK_AMORT_GL", 11, "Cek amortisasi model sama dengan buku besar", "Amortisation model vs ledger", "Rp", f"{E}.AMORT_PL - {E}.AMORT_GL", "-", "Hanya bulan aktual")

# ---- bagian 8: komisi inkremental dikapitalisasi ----
AS("KOMISI_UNIT", 8, "Komisi inkremental per pelanggan baru", "Incremental commission per new customer", "Rp/pelanggan", "TARIF", "o,c", "R2C R-E", src="Perhitungan komisi penjualan", cat="Hanya komisi yang timbul karena kontrak diperoleh")
RM("KOMISI_KAPITAL", 8, "Komisi dikapitalisasi", "Capitalised commission", "Rp", "ARUS", f"{E}.PEL_BARU_BP[o,c] * {E}.KOMISI_UNIT[o,c]", "o,c", fsli="Aset biaya memperoleh kontrak", akun="K14_ASET_KOMISI", lk="R2C R-E",
   cat="Kanal engine ini harus memakai L1.8.KOMISI_PCT kosong agar komisi tidak terbeban ganda; amortisasinya keluar lewat IF_BEBAN_JUAL_ENGINE")
RM("AMORT_KOMISI", 8, "Amortisasi biaya memperoleh kontrak selama umur pelanggan", "Contract acquisition cost amortisation over customer life", "Rp", "ARUS", f"AWAL({E}.ASET_KOMISI[o,c]) / {E}.UMUR_PELANGGAN[o]", "o,c", fsli="Beban penjualan – amortisasi komisi", akun="K14_KOMISI_AMORT", sifat="VAR",
   cat="Masuk beban penjualan lewat IF_BEBAN_JUAL_ENGINE; KOMISI_PCT kanal ini di L1.8 harus kosong")
RM("ASET_KOMISI", 8, "Aset biaya memperoleh kontrak", "Contract acquisition cost asset", "Rp", "SALDO", f"AWAL({E}.ASET_KOMISI[o,c]) + {E}.KOMISI_KAPITAL[o,c] - {E}.AMORT_KOMISI[o,c]", "o,c", fsli="Aset biaya memperoleh kontrak", akun="K14_ASET_KOMISI")
AS("PORSI_PERPANJANG", 8, "Porsi pelanggan awal yang memasuki perpanjangan", "Share of opening customers entering renewal", "%", "TARIF", "o", "R2C R-H")
AS("KOMISI_PERP_UNIT", 8, "Komisi perpanjangan per pelanggan", "Renewal commission per customer", "Rp/pelanggan", "TARIF", "o", "R2C R-E", cat="Komisi perpanjangan setara dibebankan langsung")
RM("KOMISI_PERP", 8, "Komisi perpanjangan dibebankan", "Renewal commission expensed", "Rp", "ARUS", f"AWAL({E}.PEL_AKHIR[o,c]) * {E}.PORSI_PERPANJANG[o] * {E}.KOMISI_PERP_UNIT[o]", "o,c", fsli="Beban penjualan – komisi perpanjangan", akun="K14_KOMISI_PERP", sifat="VAR")
AK("ASET_KOMISI_GL", 8, "Aset biaya memperoleh kontrak menurut buku besar", "Contract cost asset per ledger", "Rp", "SALDO", "-", "Buku besar aset biaya memperoleh kontrak", akun="K14_ASET_KOMISI", fsli="Aset biaya memperoleh kontrak")
CK("CEK_KOMISI_GL", 8, "Cek aset komisi model sama dengan buku besar", "Commission asset model vs ledger", "Rp", f"JUMLAH_o(JUMLAH_c({E}.ASET_KOMISI[o,c])) - {E}.ASET_KOMISI_GL", "-", "Hanya bulan aktual")

# ---- bagian 5/4: biaya per pemakaian, dukungan, pasokan, susut ----
AS("PAKAI_BIAYA", 5, "Pemakaian biaya per pelanggan per bulan", "Usage-based cost driver per customer", "satuan/pelanggan", "KUANTITAS", "o,y", "P2P C")
AS("HARGA_BIAYA", 5, "Harga biaya per pemakaian", "Usage-based cost price", "Rp/satuan", "TARIF", "y", "P2P C", sifat="VAR", src="Perjanjian interkoneksi, bagi hasil, atau pemasok")
RM("BIAYA_PAKAI", 5, "Biaya per pemakaian", "Usage-based cost", "Rp", "ARUS", f"{E}.PEL_TAGIH_O[o] * {E}.PAKAI_BIAYA[o,y] * {E}.HARGA_BIAYA[y] * ({L1S} + L1.17.SKEN_BAHAN)", "o,y", fsli="Beban pokok – biaya per pemakaian", akun="K14_HPP_PEMAKAIAN", sifat="VAR", lk="P2P D")
RM("BIAYA_PAKAI_O", 5, "Biaya per pemakaian per plan", "Usage-based cost by plan", "Rp", "SUBTOTAL", f"JUMLAH_y({E}.BIAYA_PAKAI[o,y])", "o", fsli="Beban pokok – biaya per pemakaian")
AS("TIKET_PER_PEL", 5, "Tiket dukungan per pelanggan per bulan", "Support tickets per customer per month", "tiket/pelanggan", "KUANTITAS", "o", "R2C R-H", src="Sistem tiket")
AS("BIAYA_TIKET", 5, "Biaya per tiket dukungan", "Cost per support ticket", "Rp/tiket", "TARIF", "o", "EXP E-A", sifat="VAR", src="Kontrak dukungan dan rekap tiket")
RM("BIAYA_DUKUNGAN", 5, "Biaya dukungan pelanggan", "Customer support cost", "Rp", "ARUS", f"{E}.PEL_TAGIH_O[o] * {E}.TIKET_PER_PEL[o] * {E}.BIAYA_TIKET[o] * L1.1.IDX_INFL", "o", fsli="Beban pokok – dukungan pelanggan", akun="K14_HPP_DUKUNGAN", sifat="VAR", lk="EXP E-A")
AS("VOL_DISTRIBUSI", 5, "Volume terdistribusi dari engine pasokan", "Distributed volume from supply engine", "satuan", "KUANTITAS", "-", "INV I-B", cat="Diisi lapis khusus dari engine lain dalam paket; kosong bila tidak ada pasokan")
AS("BIAYA_PASOKAN_UNIT", 5, "Biaya pasokan per satuan dari engine lain", "Supply cost per unit from other engine", "Rp/satuan", "TARIF", "-", "INV I-B", sifat="VAR", cat="Diisi lapis khusus dengan harga transfer; pembelian internal dieliminasi di lapis umum")
RM("BIAYA_PASOKAN", 5, "Biaya pasokan", "Supply cost", "Rp", "ARUS", f"{E}.VOL_DISTRIBUSI * {E}.BIAYA_PASOKAN_UNIT", fsli="Beban pokok – pasokan", akun="K14_HPP_PASOKAN", sifat="VAR", lk="P2P D")
RM("VOL_TERTAGIH_TOTAL", 5, "Volume tertagih seluruh plan", "Total billed volume", "satuan", "KUANTITAS", f"JUMLAH_o(JUMLAH_c({E}.VOL_TERTAGIH[o,c]))")
RM("SUSUT_JARINGAN", 5, "Susut jaringan menurut model", "Network loss per model", "satuan", "KUANTITAS", f"{E}.VOL_DISTRIBUSI - {E}.VOL_TERTAGIH_TOTAL")
RM("SUSUT_PCT", 5, "Susut jaringan terhadap volume terdistribusi", "Network loss share of distributed volume", "%", "TARIF", f"{E}.SUSUT_JARINGAN / {E}.VOL_DISTRIBUSI")
AK("SUSUT_METER", 5, "Susut jaringan menurut meter induk dan meter pelanggan", "Network loss per master and customer meters", "satuan", "KUANTITAS", "-", "Meter induk dan meter pelanggan")
CK("CEK_SUSUT", 5, "Cek susut model sama dengan meter", "Network loss model vs meters", "satuan", f"{E}.SUSUT_JARINGAN - {E}.SUSUT_METER", "-", "Hanya bulan aktual; selisih adalah pencurian, meter rusak, atau salah baca")

# ---- bagian 4: pool, kapasitas menganggur, alokasi ----
for k, n, en, sf, bs, lk in [("PUSAT_DATA","Pusat data dan kolokasi","Data centre and colocation","SEMI","JAM_MESIN","EXP E-B"),
        ("KEAMANAN","Keamanan siber dan kepatuhan","Cyber security and compliance","TETAP","JAM_ORANG","EXP E-E"),
        ("PEML_PLATFORM","Pemeliharaan platform dan jaringan","Platform and network maintenance","SEMI","VOL_OUTPUT","FA FA-E"),
        ("ASURANSI","Asuransi layanan dan tanggung gugat","Service and liability insurance","TETAP","JAM_MESIN","ACR A")]:
    R(T, f"{E}.POOL_{k}_DASAR", 4, f"{n}, dasar harga awal", f"{en}, base price", "Rp", "ASUMSI", "MEMO", sifat=sf, basis=bs, langkah=lk, src="Buku besar", cat="Rata-rata aktual bulanan")
    f = f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k == "PUSAT_DATA" else "")
    R(T, f"{E}.POOL_{k}", 4, n, en, "Rp", "RUMUS", "ARUS", rumus=f, sifat=sf, basis=bs, langkah=lk, fsli="Overhead layanan", akun="K14_OVH_" + k)
RM("POOL_SDM_OPS", 4, "Biaya SDM operasi layanan", "Service operations staff cost", "Rp", "SUBTOTAL", f"{E}.DASAR_SDM - {E}.KAPITAL_TOTAL - {E}.RD_TOTAL", fsli="Overhead layanan", sifat="SEMI", basis="JAM_ORANG", lk="PAY P-D", cat="Sisa biaya SDM setelah kapitalisasi dan beban penelitian dan pengembangan")
RM("POOL_SDM_TL", 4, "Upah tidak langsung", "Indirect labour", "Rp", "SUBTOTAL", "(L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E10.PORSI_BERSAMA)", fsli="Overhead layanan", sifat="SEMI", basis="JAM_ORANG", lk="PAY P-D")
RM("POOL_STAF", 4, "Gaji staf layanan", "Service staff", "Rp", "SUBTOTAL", "(L1.9.BIAYA_SDM[k=STAF_PABRIK] * L2.E10.PORSI_BERSAMA)", fsli="Overhead layanan", sifat="TETAP", basis="JAM_ORANG", lk="PAY P-D")
RM("POOL_PENY", 4, "Penyusutan fasilitas layanan", "Service facility depreciation", "Rp", "SUBTOTAL", "(L1.11.PENY_TUJUAN[u=PABRIK] * L2.E10.PORSI_BERSAMA) + (L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E10.PORSI_BERSAMA)", fsli="Overhead layanan", sifat="TETAP", basis="JAM_MESIN", lk="FA FA-D")
RM("POOL_NILAI", 4, "Nilai pool", "Pool value", "Rp", "SUBTOTAL", f"SUSUN_g({E}.POOL_SDM_OPS, {E}.POOL_SDM_TL, {E}.POOL_STAF, {E}.POOL_PENY, {E}.POOL_PUSAT_DATA, {E}.POOL_KEAMANAN, {E}.POOL_PEML_PLATFORM, {E}.POOL_ASURANSI)", "g", fsli="Overhead layanan", cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
RM("POOL_TUNAI", 4, "Pool tunai", "Cash pools", "Rp", "SUBTOTAL", f"{E}.POOL_PUSAT_DATA + {E}.POOL_KEAMANAN + {E}.POOL_PEML_PLATFORM + {E}.POOL_ASURANSI", fsli="Overhead layanan")
AS("POOL_VAR_PCT", 4, "Porsi variabel pool", "Variable share of pool", "%", "TARIF", "g", "EXP E-A", cat="Kosong untuk pool tetap; dari regresi biaya aktual terhadap driver untuk pool semi")
RM("POOL_VAR", 4, "Bagian variabel pool", "Variable pool", "Rp", "SUBTOTAL", f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]", "g", fsli="Overhead layanan")
RM("POOL_TETAP", 4, "Bagian tetap pool", "Fixed pool", "Rp", "SUBTOTAL", f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]", "g", fsli="Overhead layanan")
AS("KAP_NORMAL", 4, "Utilisasi kapasitas normal", "Normal capacity utilisation", "%", "TARIF", "-", "FA FA-B", cat="Dasar pembebanan overhead tetap ke plan")
RM("FAKTOR_SERAP", 4, "Faktor serap overhead tetap", "Fixed overhead absorption factor", "x", "TARIF", f"MIN({L1S}, {E}.UTIL_PENENTU / {E}.KAP_NORMAL)")
RM("TETAP_DISERAP", 4, "Overhead tetap diserap plan", "Fixed overhead absorbed", "Rp", "SUBTOTAL", f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP", "g", fsli="Overhead layanan")
RM("IDLE", 4, "Beban kapasitas menganggur", "Idle capacity cost", "Rp", "ARUS", f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])", fsli="Beban pokok – kapasitas menganggur", akun="IDLE", sifat="TETAP", cat="Langsung ke beban pokok")
AS("JAM_ORANG_PLAN", 4, "Jam tenaga layanan per plan", "Service staff hours by plan", "jam", "KUANTITAS", "o", "PAY P-B")
AS("JAM_MESIN_PLAN", 4, "Jam server atau kapasitas per plan", "Server or capacity hours by plan", "jam", "KUANTITAS", "o", "FA FA-D")
AS("LUAS_PLAN", 4, "Luas fasilitas per plan", "Facility area by plan", "m²", "KUANTITAS", "o", "FA FA-B")
RM("DRIVER_PLAN", 4, "Driver alokasi per plan", "Allocation driver by plan", "sesuai basis", "KUANTITAS", f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.JAM_ORANG_PLAN[o], {E}.JAM_MESIN_PLAN[o], {E}.PEL_TAGIH_O[o], {E}.LUAS_PLAN[o])", "g,o", cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
RM("ALOKASI", 4, "Alokasi pool ke plan", "Pool allocated to plan", "Rp", "SUBTOTAL", f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_PLAN[g,o] / JUMLAH_o({E}.DRIVER_PLAN[g,o])", "g,o", fsli="Overhead layanan")
RM("OVH_PLAN", 4, "Overhead per plan", "Overhead by plan", "Rp", "SUBTOTAL", f"JUMLAH_g({E}.ALOKASI[g,o])", "o", fsli="Overhead layanan")
RM("OVH_VAR_PLAN", 4, "Overhead variabel per plan", "Variable overhead by plan", "Rp", "SUBTOTAL", f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_PLAN[g,o] / JUMLAH_o({E}.DRIVER_PLAN[g,o]))", "o", fsli="Overhead layanan")
CK("CEK_ALOKASI", 4, "Cek alokasi habis", "Allocation check", "Rp", f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_o({E}.OVH_PLAN[o]) - {E}.IDLE")

# ---- bagian 6/7: garansi, provisi kontrak merugi, beban pokok per plan ----
AS("GARANSI_PCT", 6, "Tingkat klaim garansi atas penjualan lisensi dan perangkat", "Warranty claim rate on licence and device sales", "%", "TARIF", "o", "R2C R-H", sifat="VAR")
RM("BEBAN_GARANSI_PLAN", 6, "Beban garansi", "Warranty expense", "Rp", "ARUS", f"JUMLAH_c({E}.PDPT_LISENSI[o,c] + {E}.PDPT_PERANGKAT[o,c]) * {E}.GARANSI_PCT[o]", "o", fsli="Beban pokok – garansi", akun="K14_BEBAN_GARANSI", sifat="VAR")
AS("PORSI_SELESAI_GARANSI", 6, "Porsi saldo garansi awal bulan yang diselesaikan", "Share of opening warranty provision settled", "%", "TARIF", "-", "R2C R-H")
RM("PAKAI_GARANSI", 6, "Klaim garansi diselesaikan", "Warranty claims settled", "Rp", "SUBTOTAL", f"AWAL({E}.SALDO_GARANSI) * {E}.PORSI_SELESAI_GARANSI", fsli="Analisis")
RM("SALDO_GARANSI", 6, "Provisi garansi", "Warranty provision", "Rp", "SALDO", f"AWAL({E}.SALDO_GARANSI) + JUMLAH_o({E}.BEBAN_GARANSI_PLAN[o]) - {E}.PAKAI_GARANSI", fsli="Provisi garansi", akun="K14_PROVISI_GARANSI")
AS("BEBAN_RUGI_KONTRAK", 6, "Penambahan provisi kontrak merugi", "Onerous contract provision charge", "Rp", "ARUS", "-", "R2C R-H", fsli="Beban pokok – kerugian kontrak", akun="K14_HPP_RUGI", src="Laporan estimasi biaya hingga selesai", cat="Diakui seketika bila biaya yang tak terhindarkan melebihi nilai kontrak")
AS("PAKAI_RUGI_KONTRAK", 6, "Pemakaian provisi kontrak merugi", "Onerous contract provision used", "Rp", "ARUS", "-", "R2C R-H", fsli="Provisi kontrak merugi", akun="K14_PROVISI_RUGI", src="Laporan estimasi biaya hingga selesai")
RM("PROVISI_RUGI", 6, "Provisi kontrak merugi", "Onerous contract provision", "Rp", "SALDO", f"AWAL({E}.PROVISI_RUGI) + {E}.BEBAN_RUGI_KONTRAK - {E}.PAKAI_RUGI_KONTRAK", fsli="Provisi kontrak merugi", akun="K14_PROVISI_RUGI")
RM("PUNGUTAN_O", 6, "Pungutan regulator per plan", "Regulator levy by plan", "Rp", "SUBTOTAL", f"JUMLAH_c({E}.PUNGUTAN[o,c])", "o", fsli="Beban pokok – pungutan regulator")
RM("HPP_O", 6, "Beban pokok langsung per plan", "Direct cost of revenue by plan", "Rp", "SUBTOTAL", f"{E}.BIAYA_PAKAI_O[o] + {E}.BIAYA_DUKUNGAN[o] + {E}.OVH_PLAN[o] + {E}.PUNGUTAN_O[o] + {E}.BEBAN_GARANSI_PLAN[o]", "o", fsli="Beban pokok langganan", cat="Perangkat bundel, pasokan, amortisasi, dan penyusutan perangkat dihitung di tingkat engine")
RM("HPP_VAR_O", 6, "Bagian variabel beban pokok per plan", "Variable cost of revenue by plan", "Rp", "SUBTOTAL", f"{E}.BIAYA_PAKAI_O[o] + {E}.BIAYA_DUKUNGAN[o] + {E}.OVH_VAR_PLAN[o] + {E}.PUNGUTAN_O[o] + {E}.BEBAN_GARANSI_PLAN[o]", "o", fsli="Analisis")
RM("MARGIN_PEL", 6, "Laba kotor langsung per pelanggan", "Direct gross profit per customer", "Rp/pelanggan", "TARIF", f"(JUMLAH_c({E}.PDPT_NETO[o,c]) - {E}.HPP_O[o]) / {E}.PEL_TAGIH_O[o]", "o")
AK("BIAYA_GL", 6, "Beban pokok langganan menurut buku besar", "Cost of revenue per ledger", "Rp", "ARUS", "-", "Neraca saldo", akun="K14_HPP_KARTU", fsli="Beban pokok – kontrol kartu biaya")
AK("BIAYA_KARTU", 6, "Beban pokok menurut kartu biaya per plan", "Cost of revenue per cost card by plan", "Rp", "ARUS", "o", "Kartu biaya layanan", akun="K14_HPP_KARTU", fsli="Beban pokok – kontrol kartu biaya")
RM("VARIANS", 6, "Varians beban pokok", "Cost of revenue variance", "Rp", "ARUS", f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.BIAYA_GL - JUMLAH_o({E}.BIAYA_KARTU[o]), {L1N})", fsli="Beban pokok – varians", akun="VARIANS")

# ---- bagian 2/3: porsi bersama dan internal (isi sama dengan tambal_engine) ----
AS("PORSI_BERSAMA", 4, "Porsi biaya bersama yang dipikul engine ini", "Share of shared cost borne by this engine", "%", "TARIF", "-", "PRD PR-H",
   cat="SDM langsung, SDM pabrik, dan penyusutan pabrik di lapis umum; jumlah antar-engine paket harus penuh dan diperiksa L1.9.CEK_SDM_BERSAMA")
AS("PORSI_INTERNAL", 3, "Porsi penjualan ke engine lain dalam paket", "Share of sales to other engines in package", "%", "TARIF", "c", "IC IC-C",
   cat="Isi hanya untuk kanal transfer internal; dieliminasi dari pendapatan, beban pokok, piutang, dan PPN di lapis umum")

# =====================================================================================
# LAPIS 3 OPS-74 (perangkat lunak): E10 langganan dan lisensi + E8 implementasi
# =====================================================================================
class L3:
    def __init__(s, kode):
        s.kd = kode; s.T = "L3-" + kode; s.P = "L3." + kode.replace("-", "")
    def id(s, nm): return f"{s.P}.{nm}"
    def d(s, nm, lid, len_, dim, masuk, lk, cat):
        R(s.T, s.id(nm), 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat.replace(". Milik", "; Milik"))
    def a(s, nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", fr="", sifat="", cat="", akun="", fsli="", bag=3):
        R(s.T, s.id(nm), bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, sifat=sifat, cat=cat, akun=akun, fsli=fsli)
    def f(s, nm, lid, len_, sat, ars, rumus, dim, lk, masuk="", ue="", fr="", fsli="", cat="", akun="", bag=3):
        R(s.T, s.id(nm), bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, fsli=fsli, cat=cat, akun=akun)
    def k(s, nm, lid, len_, sat, ars, dim, lk, src, ue="", fr="", cat="", akun="", fsli=""):
        R(s.T, s.id(nm), 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fr, cat=cat, akun=akun, fsli=fsli)
    def c(s, nm, lid, len_, rumus, dim, lk, tie="", cat=""):
        R(s.T, s.id(nm), 16, lid, len_, "Rp", "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, langkah=lk, cat=cat)

Z = L3("OPS-74"); P = Z.P
E8 = "L2.E8"
KANAL_ALL = ("langganan perusahaan; langganan usaha kecil dan menengah; lisensi perpetual; pemeliharaan dan dukungan berulang; "
             "implementasi dan kustomisasi; dukungan berbayar berbasis jam")
Z.d("PAKET_E10","Paket langganan dan lisensi","Subscription and licence packages","o","L2.E10.PAKET","OP-E3.3",
    "paket langganan perusahaan; paket langganan usaha kecil dan menengah; paket lisensi perpetual dengan pemeliharaan. Milik engine langganan: seluruh pendapatan berulang, lisensi, dan pemeliharaan")
Z.d("KANAL_E10","Kanal pendapatan engine langganan","Subscription engine revenue channels","c","L2.E10.KANAL","OP-E3.3",
    KANAL_ALL + ". Milik engine langganan: kanal langganan, lisensi, dan pemeliharaan; kanal implementasi dan dukungan berbasis jam adalah milik engine implementasi dan dikosongkan di sini")
Z.d("JENJANG_E10","Jenjang tarif pemakaian","Usage tariff tiers","t","L2.E10.JENJANG","OP-E3.3","jenjang dasar; jenjang tambahan. Milik engine langganan")
Z.d("PERANGKAT_E10","Perangkat pendukung pelanggan","Customer support hardware","v","L2.E10.PERANGKAT","OP-E3.3","perangkat gerbang pelanggan; perangkat akses pelanggan. Milik engine langganan")
Z.d("SEGMEN_E10","Segmen kapasitas platform","Platform capacity segments","w","L2.E10.SEGMEN","OP-E5.1","kluster server utama; kluster penyewa bersama. Milik engine langganan")
Z.d("JENIS_BIAYA_E10","Jenis biaya per pemakaian","Usage-based cost types","y","L2.E10.JENIS_BIAYA","OP-E5.3",
    "hosting cloud per penyewa; lisensi pihak ketiga per pengguna; bagi hasil mitra; konektivitas dan interkoneksi. Milik engine langganan")
Z.d("FASE_E10","Fase kerja teknologi","Technology work phases","h","L2.E10.FASE","OP-E1.3","riset; pengembangan; pemeliharaan. Milik engine langganan")
Z.d("POOL_E10","Anggota pool biaya layanan","Service cost pool members","g","","OP-E5.3",
    "biaya SDM operasi layanan; upah tidak langsung; gaji staf layanan; penyusutan fasilitas layanan; pusat data dan kolokasi; keamanan siber dan kepatuhan; pemeliharaan platform dan jaringan; asuransi layanan dan tanggung gugat. Urutan sama dengan susunan pool engine langganan")
Z.d("PERAN_E8","Peran tenaga implementasi","Implementation staff roles","r","L2.E8.PERAN","OP-E4.1","konsultan implementasi; analis bisnis; manajer proyek. Milik engine implementasi")
Z.d("JASA_E8","Lini jasa implementasi","Implementation service lines","p","L2.E8.JASA","OP-E4.1","implementasi dan kustomisasi; dukungan berbayar berbasis jam. Milik engine implementasi: pendapatan dan biaya jam konsultan")
Z.d("KANAL_E8","Kanal pendapatan engine implementasi","Implementation engine revenue channels","c","L2.E8.KANAL","OP-E4.3",
    KANAL_ALL + ". Milik engine implementasi: kanal implementasi dan dukungan berbasis jam; kanal langganan, lisensi, dan pemeliharaan adalah milik engine langganan dan dikosongkan di sini")
Z.d("BAHAN_E8","Bahan proyek implementasi","Implementation project materials","m","L2.E8.BAHAN","OP-E4.2","lisensi alat bantu proyek. Milik engine implementasi")
Z.d("SUMBER_DAYA_E8","Sumber daya berkapasitas implementasi","Implementation capacity resources","s","L2.E8.SUMBER_DAYA","OP-E4.2","lingkungan uji dan staging. Milik engine implementasi")

# ---- langkah spec per nama baris (untuk isian otomatis dari ASUMSI engine) ----
ST10 = {"MUATAN_PEL":"OP-E5.1","PORSI_SEGMEN":"OP-E5.1","KAP_JARINGAN":"OP-E5.1","PEL_BARU":"OP-E3.5","CHURN_PCT":"OP-E8.3",
 "PORSI_AKTIF_BARU":"OP-E6.1","ARPU":"OP-E3.3","VOL_PEL":"OP-E5.1","BATAS_BAWAH":"OP-E3.3","BATAS_ATAS":"OP-E3.3","TARIF_JENJANG":"OP-E3.3",
 "KOMPENSASI_UNIT":"OP-E3.3","LIS_BARU":"OP-E6.3","HARGA_LISENSI":"OP-E3.3","PORSI_PEMELIHARAAN":"OP-E6.4","DISKON_PCT":"OP-E3.3",
 "MENIT_HENTI":"OP-E5.2","MENIT_TARGET":"OP-E5.2","TARIF_KREDIT":"OP-E5.4","PERANGKAT_BARU":"OP-E3.3","PORSI_DIJUAL":"OP-E3.3",
 "BAYAR_PERANGKAT":"OP-E3.3","SSP_PERANGKAT":"OP-E3.3","SSP_BERULANG":"OP-E3.3","KOMITMEN_KONTRAK":"OP-E3.2","UMUR_PELANGGAN":"OP-E8.4",
 "BIAYA_AKTIVASI":"OP-E6.1","PORSI_PRABAYAR":"OP-E6.2","HARI_MUKA":"OP-E6.2","PORSI_KEDALUWARSA":"OP-E6.2","HARI_BELUM_TAGIH":"OP-E6.1",
 "PUNGUTAN_PCT":"OP-E5.5","HARI_BAYAR_PUNGUTAN":"OP-E5.5","HARGA_LOKAL":"OP-E5.3","HARGA_USD":"OP-E5.3","DIO_PERANGKAT":"OP-E5.3",
 "HARGA_PASANG":"OP-E5.3","UMUR_PERANGKAT":"OP-E5.3","JAM_FASE":"OP-E1.3","JAM_OPERASI":"OP-E7.3","JAM_PRODUKTIF":"OP-E1.3",
 "PORSI_KAPITAL":"OP-E1.2; OP-E1.4","PORSI_RILIS":"OP-E2.4","UMUR_MANFAAT":"OP-E1.5","KOMISI_UNIT":"OP-E3.4","PORSI_PERPANJANG":"OP-E8.2",
 "KOMISI_PERP_UNIT":"OP-E8.4","PAKAI_BIAYA":"OP-E5.3","HARGA_BIAYA":"OP-E5.3","TIKET_PER_PEL":"OP-E7.1","BIAYA_TIKET":"OP-E7.2",
 "VOL_DISTRIBUSI":"OP-E5.1","BIAYA_PASOKAN_UNIT":"OP-E5.3","POOL_VAR_PCT":"OP-E5.5","KAP_NORMAL":"OP-E5.5","JAM_ORANG_PLAN":"OP-E4.2",
 "JAM_MESIN_PLAN":"OP-E5.1","LUAS_PLAN":"OP-E5.1","GARANSI_PCT":"OP-E7.4","PORSI_SELESAI_GARANSI":"OP-E7.4",
 "BEBAN_RUGI_KONTRAK":"OP-E4.4","PAKAI_RUGI_KONTRAK":"OP-E4.4","PORSI_BERSAMA":"OP-E1.3","PORSI_INTERNAL":"OP-E6.1"}
def st8(nm):
    if nm.startswith("POOL_"): return "OP-E5.3"
    if "SLA" in nm: return "OP-E4.3"
    if "TAGIH" in nm or "KONTRAK_TERIMA" in nm or "TALANGAN" in nm: return "OP-E4.5"
    if "JUAL_LAIN" in nm: return "OP-E3.4"
    if any(x in nm for x in ("ALAT","SHIFT","ABSEN","LEMBUR","HC_","BAHAN","RESEP","SELISIH","DIO","LUAS","KAP_","HARGA_LOKAL","HARGA_USD","HARI_UTANG","HARI_UM","BIAYA_LAIN","SUBKON","NORMAL")): return "OP-E4.2"
    return "OP-E4.1"

NOEXP = set()   # semua ASUMSI engine dipetakan ke lapis 3
def isi(rows, E_, suf, lbl_id, lbl_en, step):
    for r in rows:
        if r["tipe"] != "ASUMSI": continue
        nm = r["id"].split(".", 2)[2] if r["id"].count(".") >= 2 else r["id"].split(".")[-1]
        nm = r["id"][len(E_) + 1:]
        if nm in NOEXP: continue
        dim = r["dimensi"]
        sat = r["satuan"]; ars = r["arus_saldo"]
        if sat == "Rp": ars = "MEMO"
        masuk = f"{E_}.{nm}" + (f"[{dim}]" if dim not in ("-", "") else "")
        R(Z.T, f"{P}.{nm}_{suf}", 3, r["label_id"] + lbl_id, r["label_en"] + lbl_en, sat, "ASUMSI", ars, dim=dim, langkah=step(nm), masuk=masuk, cat=r["catatan"])

# E10: isi dari ASUMSI engine
isi(ROWS["L2-E10"], "L2.E10", "E10", " – engine langganan", " – subscription engine", lambda nm: ST10.get(nm, "OP-E6.1"))
# E8: baca registry yang sudah ada
_r8 = list(csv.DictReader(open(os.path.join(BP, "registry-L2-E8.csv"), encoding="utf-8")))
isi(_r8, "L2.E8", "E8", " – engine implementasi", " – implementation engine", st8)

# ---- cek bahwa PORSI_BERSAMA penuh ----
Z.c("CEK_PORSI_BERSAMA","Cek porsi biaya bersama kedua engine menutup seluruh biaya","Shared cost shares of both engines sum to full","L3.OPS74.PORSI_BERSAMA_E10 + L3.OPS74.PORSI_BERSAMA_E8 - L1.0.SATU","-","OP-E1.3; OP-E4.1",
    cat="Selisih berarti sebagian biaya SDM bersama tidak terbebani atau terbebani ganda; mendukung L1.9.CEK_SDM_BERSAMA")

# ---- peta UE dan FSLI ----
def SJ(x): return f"JUMLAH_o(JUMLAH_c(L2.E10.{x}[o,c]))"
def SO(x): return f"JUMLAH_o(L2.E10.{x}[o])"
def S8(x): return f"JUMLAH_p(JUMLAH_c(L2.E8.{x}[p,c]))"
HOSTING = "JUMLAH_o(L2.E10.BIAYA_PAKAI[o,y=hosting cloud per penyewa])"
Z.f("PDPT_LANGGANAN_TOTAL","Pendapatan langganan paket tetap dan pemakaian","Fixed and usage subscription revenue","Rp","SUBTOTAL",f"{SJ('PDPT_TETAP')} + {SJ('PDPT_PAKAI')} + {SJ('PDPT_KOMPENSASI')}","-","OP-E6.3",ue="sub",fr="F2",fsli="Pendapatan langganan")
Z.f("PDPT_LISENSI_TOTAL","Pendapatan lisensi saat penyerahan","Licence revenue at delivery","Rp","SUBTOTAL",SJ("PDPT_LISENSI"),"-","OP-E6.3",ue="lic",fr="F1",fsli="Pendapatan lisensi")
Z.f("PDPT_PEMELIHARAAN_TOTAL","Pendapatan pemeliharaan dan dukungan","Maintenance and support revenue","Rp","SUBTOTAL",SJ("PDPT_PEMELIHARAAN"),"-","OP-E6.4",ue="mnt",fr="F3",fsli="Pendapatan pemeliharaan dan dukungan")
Z.f("PDPT_IMPLEMENTASI_TOTAL","Pendapatan jasa implementasi","Implementation service revenue","Rp","SUBTOTAL",S8("PDPT_NETO"),"-","OP-E4.3",ue="svc",fr="F4",fsli="Pendapatan jasa implementasi")
Z.f("KREDIT_SLA_TOTAL","Kredit SLA yang mengurangi pendapatan","SLA credits reducing revenue","Rp","SUBTOTAL",f"{SJ('KREDIT_SLA')} + {S8('POTONGAN_SLA')}","-","OP-E5.4",ue="sla",fr="F5",fsli="Pengurang pendapatan – kredit SLA")
Z.f("PDPT_NETO_TOTAL","Pendapatan neto kedua engine","Net revenue of both engines","Rp","SUBTOTAL",f"{SJ('PDPT_NETO')} + {S8('PDPT_NETO')}","-","OP-E5.5",ue="rev",fsli="Pendapatan")
Z.f("ARR_TOTAL","Pendapatan berulang tahunan kanal langganan","Annual recurring revenue of subscription channels","Rp","MEMO",SJ("ARR"),"-","OP-E3.5",ue="arr",fsli="Analisis")
Z.f("NRR_TOTAL","Retensi pendapatan neto seluruh plan","Net revenue retention across plans","%","TARIF",f"({SJ('ARR_AWAL')} - {SJ('ARR_CHURN')} + {SJ('ARR_EKSPANSI')}) / {SJ('ARR_AWAL')}","-","OP-E8.5",ue="nrr")
Z.f("ARR_HILANG","ARR hilang karena berhenti","ARR lost to churn","Rp","MEMO",SJ("ARR_CHURN"),"-","OP-E8.3",fsli="Analisis")
Z.f("NILAI_PERPANJANG","Nilai perpanjangan komisi dan ARR","Renewal value","Rp","MEMO",SJ("KOMISI_PERP"),"-","OP-E8.2",fsli="Analisis")
Z.f("UTILISASI_KONSULTAN","Utilisasi konsultan implementasi","Implementation consultant utilisation","%","TARIF","JUMLAH_r(L2.E8.JAM_TERTAGIH[r]) / JUMLAH_r(L2.E8.JAM_TERSEDIA[r])","-","OP-E4.2",ue="util")
Z.f("ASET_KONTRAK_TOTAL","Aset kontrak proyek dan langganan","Contract assets of projects and subscriptions","Rp","SUBTOTAL",
    f"JUMLAH_c(L2.E8.ASET_BELUM_TAGIH[c]) + {SJ('ASET_BELUM_TAGIH')} + {SJ('ASET_BUNDEL')}","-","OP-E4.3; OP-E4.4",ue="poc",fr="F6",fsli="Aset kontrak")
Z.f("LIAB_KONTRAK_TOTAL","Liabilitas kontrak pendapatan diterima di muka","Contract liabilities from advance receipts","Rp","SUBTOTAL",f"{SJ('SALDO_MUKA')} + {SJ('SALDO_AKTIVASI')} + JUMLAH_c(L2.E8.PDPT_MUKA[c])","-","OP-E6.2; OP-E4.5; OP-E8.3",fr="F7",fsli="Liabilitas kontrak – pendapatan diterima di muka")
Z.f("PIUTANG_USAHA","Piutang usaha kedua engine","Trade receivables of both engines","Rp","MEMO","JUMLAH_c(L1.14.PIUTANG[c])","-","OP-E6.5",fr="F8",ue="dso",fsli="Piutang usaha")
Z.f("HARI_PIUTANG","Hari piutang terhadap pendapatan neto","Days sales outstanding on net revenue","hari","KUANTITAS","JUMLAH_c(L1.14.PIUTANG[c]) * L1.1.HARI_KAL / (L3.OPS74.PDPT_NETO_TOTAL)","-","OP-E6.5",cat="Pendekatan: piutang termasuk PPN, penyebut tanpa PPN")
Z.f("CADANGAN_KERUGIAN","Cadangan kerugian kredit ekspektasian","Expected credit loss allowance","Rp","MEMO","JUMLAH_c(L1.14.CKPN_SALDO[c])","-","OP-E6.5",fr="F9",fsli="Cadangan kerugian kredit ekspektasian",cat="Cadangan dihitung di lapis umum modal kerja")
Z.f("PL_DALAM_PENGEMBANGAN","Perangkat lunak dalam pengembangan","Software under development","Rp","MEMO","L2.E10.ASET_PL_DEV","-","OP-E1.4",fr="F10",fsli="Aset takberwujud – perangkat lunak dalam pengembangan")
Z.f("PL_SIAP_PAKAI","Perangkat lunak siap pakai","Software ready for use","Rp","MEMO","L2.E10.ASET_PL_SIAP","-","OP-E1.5; OP-E2.4",fr="F11",fsli="Aset takberwujud – perangkat lunak siap pakai")
Z.f("AMORT_PL_TOTAL","Amortisasi perangkat lunak","Software amortisation","Rp","SUBTOTAL","L2.E10.AMORT_PL","-","OP-E1.5",ue="amo",fr="F12",fsli="Beban amortisasi perangkat lunak")
Z.f("RD_BEBAN","Beban penelitian dan pengembangan","Research and development expense","Rp","SUBTOTAL","L2.E10.RD_TOTAL","-","OP-E7.3; OP-E1.4",ue="rd",fr="F13",fsli="Beban penelitian dan pengembangan")
Z.f("RASIO_KAPITALISASI","Rasio kapitalisasi biaya teknologi","Technology cost capitalisation ratio","%","TARIF","L2.E10.KAPITAL_TOTAL / (L2.E10.KAPITAL_TOTAL + L2.E10.RD_TOTAL)","-","OP-E1.4",ue="cap")
Z.f("BIAYA_HOSTING","Beban pendapatan hosting","Hosting cost of revenue","Rp","SUBTOTAL",HOSTING,"-","OP-E5.3",ue="host",fr="F14",fsli="Beban pendapatan – hosting")
Z.f("BIAYA_DUKUNGAN","Beban pendapatan dukungan pelanggan","Customer support cost of revenue","Rp","SUBTOTAL",SO("BIAYA_DUKUNGAN"),"-","OP-E7.2",ue="sup",fr="F15",fsli="Beban pendapatan – dukungan pelanggan")
Z.f("BIAYA_IMPLEMENTASI","Beban pendapatan jasa implementasi","Implementation cost of revenue","Rp","SUBTOTAL","JUMLAH_p(L2.E8.UPAH_PRODUK[p])","-","OP-E4.2",ue="isv",fr="F16",fsli="Beban pendapatan – jasa implementasi")
Z.f("ASET_KOMISI_TOTAL","Aset biaya memperoleh kontrak","Contract acquisition cost asset","Rp","SUBTOTAL",SJ("ASET_KOMISI"),"-","OP-E3.4; OP-E8.4",fr="F17",fsli="Aset biaya memperoleh kontrak")
Z.f("BEBAN_KOMISI_TOTAL","Beban komisi penjualan","Sales commission expense","Rp","SUBTOTAL",f"{SJ('AMORT_KOMISI')} + {SJ('KOMISI_PERP')}","-","OP-E8.4",ue="cac",fr="F18",fsli="Beban komisi penjualan")
Z.f("PROVISI_RUGI_TOTAL","Provisi kontrak merugi","Onerous contract provision","Rp","MEMO","L2.E10.PROVISI_RUGI","-","OP-E4.4",fr="F19",fsli="Provisi kontrak merugi",cat="Engine implementasi tidak memuat estimasi biaya hingga selesai; provisi diisi sebagai nilai langsung")
Z.f("PROVISI_GARANSI_TOTAL","Provisi garansi","Warranty provision","Rp","MEMO","L2.E10.SALDO_GARANSI","-","OP-E7.4",fr="F20",fsli="Provisi garansi")
Z.f("BEBAN_GARANSI_TOTAL","Beban garansi","Warranty expense","Rp","SUBTOTAL",SO("BEBAN_GARANSI_PLAN"),"-","OP-E7.4",ue="gar",fr="F21",fsli="Beban garansi")
Z.f("HPP_TOTAL","Harga pokok pendapatan kedua engine","Cost of revenue of both engines","Rp","SUBTOTAL","L2.E10.IF_HPP + L2.E8.IF_HPP","-","OP-E5.5",ue="hpp",fsli="Beban pokok pendapatan")
Z.f("MEMO_DI_LUAR_LABA_KOTOR","Biaya di luar laba kotor","Costs outside gross profit","Rp","MEMO","L2.E10.RD_TOTAL + L2.E10.IF_BEBAN_JUAL_ENGINE","-","OP-E7.3",ue="memo",fsli="Analisis",cat="Beban penelitian dan komisi tidak mengurangi laba kotor menurut peta UE")
Z.f("LABA_KOTOR_PEL","Laba kotor per pelanggan","Gross profit per customer","Rp/pelanggan","TARIF","(L3.OPS74.PDPT_NETO_TOTAL - L3.OPS74.HPP_TOTAL) / JUMLAH_o(L2.E10.PEL_TAGIH_O[o])","-","OP-E5.5",ue="g",fsli="Laba kotor")
Z.f("MARGIN_PEMELIHARAAN","Margin pemeliharaan","Maintenance margin","%","TARIF",f"({SJ('PDPT_PEMELIHARAAN')} - {SO('BIAYA_DUKUNGAN')}) / {SJ('PDPT_PEMELIHARAAN')}","-","OP-E7.5")
Z.f("TAGIHAN_TOTAL","Tagihan terbit kedua engine","Invoices issued by both engines","Rp","MEMO",f"{SJ('TAGIH')} + JUMLAH_c(L2.E8.TAGIHAN[c])","-","OP-E6.1; OP-E4.5",fsli="Analisis")
Z.f("TAGIHAN_TAHUNAN","Tagihan dibayar di muka untuk kanal berulang","Advance-billed recurring invoices","Rp","MEMO",SJ("TERIMA_MUKA"),"-","OP-E6.2",fsli="Analisis")

# ---- aktual dan cek tie T1..T6 ----
Z.k("LIAB_KONTRAK_TAGIHAN","Saldo liabilitas kontrak menurut tagihan sistem billing","Contract liability per billing invoices","Rp","SALDO","-","OP-E6.2","Sistem billing dan jadwal tagihan",akun="K14_LIAB_MUKA",fsli="Liabilitas kontrak")
Z.c("CEK_LIAB_KONTRAK","Cek liabilitas kontrak model sama dengan tagihan","Contract liability model vs invoices",f"{SJ('SALDO_MUKA')} + {SJ('SALDO_AKTIVASI')} - L3.OPS74.LIAB_KONTRAK_TAGIHAN","-","OP-E6.2; OP-E8.3","T1")
Z.k("ASET_KONTRAK_TONGGAK","Aset kontrak proyek menurut tagihan tonggak","Project contract asset per milestone invoices","Rp","SALDO","-","OP-E4.3","Daftar tagihan tonggak proyek",akun="K8_ASET_KONTRAK",fsli="Aset kontrak")
Z.c("CEK_ASET_KONTRAK","Cek aset kontrak proyek model sama dengan tagihan tonggak","Project contract asset model vs milestone invoices","JUMLAH_c(L2.E8.ASET_BELUM_TAGIH[c]) - L3.OPS74.ASET_KONTRAK_TONGGAK","-","OP-E4.3; OP-E4.4","T2")
Z.k("TAGIHAN_CLOUD","Biaya hosting menurut tagihan penyedia cloud","Hosting cost per cloud provider invoice","Rp","ARUS","-","OP-E5.3","Tagihan bulanan penyedia cloud",akun="K14_HPP_PEMAKAIAN",fsli="Beban pendapatan – hosting")
Z.c("CEK_HOSTING","Cek biaya hosting model sama dengan tagihan cloud","Hosting cost model vs cloud invoice",f"{HOSTING} - L3.OPS74.TAGIHAN_CLOUD","-","OP-E5.3","T3","Hanya bulan aktual")
Z.k("PL_DEV_GL","Perangkat lunak dalam pengembangan menurut buku besar","Software under development per ledger","Rp","SALDO","-","OP-E1.4","Buku besar aset takberwujud",akun="K14_ASET_PL_DEV",fsli="Aset takberwujud – perangkat lunak dalam pengembangan")
Z.k("PL_SIAP_GL","Perangkat lunak siap pakai menurut buku besar","Software ready for use per ledger","Rp","SALDO","-","OP-E1.5","Buku besar aset takberwujud",akun="K14_ASET_PL_SIAP",fsli="Aset takberwujud – perangkat lunak siap pakai")
Z.c("CEK_ASET_PL","Cek aset perangkat lunak model sama dengan buku besar","Software asset model vs ledger","L2.E10.ASET_PL_DEV + L2.E10.ASET_PL_SIAP - L3.OPS74.PL_DEV_GL - L3.OPS74.PL_SIAP_GL","-","OP-E1.4; OP-E1.5","T4","Hanya bulan aktual")
Z.k("PIUTANG_KONFIRMASI","Piutang usaha menurut konfirmasi pelanggan","Receivables per customer confirmation","Rp","SALDO","-","OP-E6.5","Subledger piutang dan surat konfirmasi",akun="PIUTANG",fsli="Piutang usaha")
Z.c("CEK_PIUTANG","Cek piutang model sama dengan konfirmasi","Receivables model vs confirmation","JUMLAH_c(L1.14.PIUTANG[c]) - L3.OPS74.PIUTANG_KONFIRMASI","-","OP-E6.5","T5","Hanya bulan aktual")
Z.k("PDPT_TIMESHEET","Pendapatan implementasi menurut timesheet terkonfirmasi","Implementation revenue per confirmed timesheets","Rp","ARUS","-","OP-E4.3","Timesheet yang telah dikonfirmasi manajer proyek",akun="K8_PDPT_JASA",fsli="Pendapatan jasa implementasi")
Z.c("CEK_PDPT_TIMESHEET","Cek pendapatan implementasi model sama dengan timesheet","Implementation revenue model vs timesheets",f"{S8('PDPT_NETO')} - L3.OPS74.PDPT_TIMESHEET","-","OP-E4.3; OP-E4.2","T6","Hanya bulan aktual")
Z.c("CEK_KEPEMILIKAN_KANAL","Cek kanal milik engine lain kosong","Channel ownership check",
    "JUMLAH_o(L2.E10.PDPT_NETO[o,c=implementasi dan kustomisasi]) + JUMLAH_o(L2.E10.PDPT_NETO[o,c=dukungan berbayar berbasis jam]) + JUMLAH_p(L2.E8.PDPT_NETO[p,c=langganan perusahaan]) + JUMLAH_p(L2.E8.PDPT_NETO[p,c=langganan usaha kecil dan menengah]) + JUMLAH_p(L2.E8.PDPT_NETO[p,c=lisensi perpetual]) + JUMLAH_p(L2.E8.PDPT_NETO[p,c=pemeliharaan dan dukungan berulang])",
    "-","OP-E3.5; OP-E4.3",cat="Harus kosong: pendapatan kanal langganan dan lisensi hanya di engine langganan, kanal implementasi hanya di engine implementasi")

# =====================================================================================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K14.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for k in BARU: w.writerow(AKUN[k])
print("akun baru", len(BARU))

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
NAMA = {"1":"kapasitas","2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil dan biaya perangkat",
        "8":"penjualan","9":"SDM dan upah","11":"aset tetap","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
NONKEU = {
 "OP-E2.1": "kapasitas jam dan poin cerita adalah metrik rekayasa; tidak menggerakkan uang pada templat ini",
 "OP-E2.2": "defek ditemukan dan ditutup adalah metrik mutu rekayasa",
 "OP-E2.3": "kasus uji lulus adalah metrik mutu rekayasa",
 "OP-E3.1": "nilai pipeline dan tingkat menang adalah data penjualan sebelum kontrak; pelanggan baru diisi langsung",
 "OP-E8.1": "daftar pelanggan berisiko adalah data pemantauan; dampaknya masuk lewat tingkat berhenti"}
BELUM_MAN = {
 "OP-E1.1": "estimasi jam dan biaya per rilis tidak dimodelkan; jam fase diisi langsung per bulan",
 "OP-E2.5": "varians jam aktual terhadap estimasi tidak dimodelkan karena estimasi jam per rilis tidak ada"}
rows = ROWS["L3-OPS-74"]; idx = {}
for r in rows:
    for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
    for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
    for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
fp = os.path.join(PETA, "PETA-OPS-74.csv")
rin = list(csv.DictReader(open(fp, encoding="utf-8"))); kolp = list(rin[0].keys()); belum = []
for p in rin:
    rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
    if p["langkah"] in BELUM_MAN:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[p["langkah"]]; belum.append(p["langkah"])
    elif p["langkah"] in NONKEU and not rs:
        p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[p["langkah"]]
    elif rs:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
        bag = [x["bagian"] for x in rs]; b = str(max(sorted(set(bag)), key=bag.count))
        p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
    else:
        p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
with open(fp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
print("PETA OPS-74", len(rin), "belum:", belum)
