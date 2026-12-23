"""Bangun K5: engine E5 kapasitas x waktu dan lapis khusus untuk OPS-40, OPS-43, OPS-48, OPS-51, OPS-55, OPS-56.
Tanpa angka bisnis. Menulis registry-L2-E5.csv, registry-L3-<KODE>.csv, akun-tambahan-K5.csv, dan PETA-<KODE>.csv."""
import csv, os, re, sys, json
from collections import defaultdict

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}
AKUN_BARU = {}

for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = dict(kunci=a["kunci"], nama=a["nama"], lapis=a["lapis"], jenis=a["jenis"])

ALIAS = {}
def A(kunci, nama, lapis, jenis):
    kb = "K5_" + kunci          # aturan perbaikan: kunci akun tambahan unik, berawalan K<n>_
    ALIAS[kunci] = kb
    AKUN[kb] = dict(kunci=kb, nama=nama, lapis=lapis, jenis=jenis)
    AKUN_BARU[kb] = AKUN[kb]

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    akun = ALIAS.get(akun, akun)
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli, akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "",
        sumber_aktual=src, catatan=cat))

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
    ("BEBAN_JUAL_ENGINE","Beban penjualan khusus engine","Engine-specific selling expenses","Rp","SUBTOTAL","-")]
def ekspor_if(T, E, peta):
    for k,n,e,sat,ars,dim in IFK:
        R(T,f"{E}.IF_{k}",0,"Ekspor: "+n.lower(),"Export: "+e.lower(),sat,"RUMUS",ars,peta[k],dim=dim,fsli=("Antarmuka" if sat=="Rp" else ""))

# ---------- akun baru milik engine E5 ----------
for k,n,j in [
 ("OPS_LISTRIK","Beban operasi – listrik dan energi fasilitas","beban"),
 ("OPS_AIR","Beban operasi – air dan utilitas fasilitas","beban"),
 ("OPS_PEML_ALAT","Beban operasi – pemeliharaan peralatan","beban"),
 ("OPS_PEML_BANG","Beban operasi – pemeliharaan bangunan dan area","beban"),
 ("OPS_KEBERSIHAN","Beban operasi – kebersihan dan keamanan","beban"),
 ("OPS_MUTU","Beban operasi – keselamatan dan mutu layanan","beban"),
 ("OPS_ASURANSI","Beban operasi – asuransi operasi","beban"),
 ("PDPT_LAYANAN","Pendapatan – layanan tambahan","pendapatan"),
 ("JAMINAN","Uang jaminan pelanggan","liabilitas"),
 ("UTANG_PUNGUT","Utang pungutan atas nama pihak ketiga","liabilitas"),
 ("ASET_KONTRAK","Aset kontrak – pendapatan belum ditagih","aset"),
 ("INSENTIF_TANGGUH","Insentif kontrak ditangguhkan","aset"),
 ("ASET_SEWA_GL","Aset sewa garis lurus – pendapatan diakui di atas tagihan","aset"),
 ("PROP_INV","Properti investasi – harga perolehan","aset")]:
    A(k,n,2,j)

# ======================= ENGINE E5 =======================
T="L2-E5"; E="L2.E5"
def X(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{E}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)

ekspor_if(T,E,{
 "PDPT_NETO":f"{E}.PDPT_NETO_KANAL[c]",
 "DASAR_PIUTANG":f"{E}.PDPT_NETO_KANAL[c] - {E}.DIAKUI_MUKA[c] - {E}.SELISIH_SEWA[c]",
 "PDPT_SAMPINGAN":"L1.0.NOL",
 "VOL_JUAL":f"JUMLAH_t({E}.TERJUAL[t,c])",
 "HPP":f"JUMLAH_t({E}.HPP_T[t]) + JUMLAH_q({E}.HPP_Q[q]) + {E}.IDLE + {E}.VARIANS",
 "HPP_VAR":f"JUMLAH_t({E}.HPP_VAR_T[t]) + JUMLAH_q({E}.HPP_VAR_Q[q])",
 "BELI":f"JUMLAH_m({E}.BELI_RP[m])",
 "SALDO_PERSEDIAAN":f"JUMLAH_m({E}.SALDO_BAHAN[m])",
 "ASET_OPS_LAIN":f"JUMLAH_c({E}.ASET_KONTRAK[c]) + JUMLAH_c({E}.SALDO_INSENTIF[c]) + JUMLAH_c({E}.SALDO_SEWA_GL[c])",
 "LIAB_OPS_LAIN":f"JUMLAH_c({E}.SALDO_MUKA[c]) + JUMLAH_c({E}.SALDO_DEPOSIT[c]) + JUMLAH_c({E}.SALDO_PUNGUT[c])",
 "PL_LAIN":f"JUMLAH_c({E}.PDPT_DEPOSIT[c])",
 "UPAH_VARIABEL":f"{E}.UPAH_VARIABEL",
 "HC_BUTUH":f"{E}.HC_BUTUH",
 "HC_HARIAN":f"{E}.HC_HARIAN",
 "OVH_TUNAI":f"{E}.POOL_TUNAI + JUMLAH_t({E}.ENERGI_T[t]) + JUMLAH_q({E}.ENERGI_Q[q])",
 "BEBAN_JUAL_ENGINE":f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c])"})

# dasar PPN keluaran: tagihan non-uang-muka ditambah uang muka yang diterima (PPN terutang saat uang muka diterima);
# bagian pendapatan yang berasal dari uang muka tidak dipajaki lagi saat diakui
X("IF_DASAR_PPN",0,"Ekspor: dasar PPN keluaran per kanal, termasuk uang muka diterima","Export: output VAT base by channel, incl. advances received","Rp","RUMUS","SUBTOTAL",f"({E}.PDPT_NETO_KANAL[c] - {E}.DIAKUI_MUKA[c] - {E}.SELISIH_SEWA[c] + {E}.TERIMA_MUKA[c]) * (L1.0.SATU - {E}.PORSI_INTERNAL[c])",dim="c",fsli="Antarmuka",cat="Dikali sisa setelah porsi internal, sama dengan IF_DASAR_PIUTANG; penjualan ke engine lain dalam paket dieliminasi di lapis umum")

# ---- dimensi ----
X("UNIT_TIPE",2,"Tipe unit kapasitas","Capacity unit type","daftar","DIMENSI","TEKS",dim="t",langkah="FA FA-B",cat="Anggota ditulis di lapis khusus; tiap anggota adalah jenis unit yang dijual per satuan waktu")
X("KANAL",3,"Segmen atau kanal pelanggan","Customer segment or channel","daftar","DIMENSI","TEKS",dim="c",langkah="R2C R-A",cat="Anggota ditulis di lapis khusus")
X("LAYANAN",3,"Lini layanan tambahan","Ancillary service line","daftar","DIMENSI","TEKS",dim="q",langkah="R2C R-B",cat="Anggota ditulis di lapis khusus; dijual menurut volume layanan, bukan menurut kapasitas")
X("BAHAN",5,"Bahan habis pakai","Consumable materials","daftar","DIMENSI","TEKS",dim="m",langkah="INV I-B",cat="Anggota ditulis di lapis khusus")
X("JENIS_ENERGI",6,"Jenis energi langsung","Direct energy type","daftar","DIMENSI","TEKS",dim="j",langkah="EXP E-B",cat="Anggota ditulis di lapis khusus")
X("POOL",4,"Pool biaya operasi","Operating cost pool","daftar","DIMENSI","TEKS",dim="g",langkah="EXP E-A",cat="Urutan mengikuti baris POOL_NILAI")

# ---- bagian 2: kapasitas ----
X("UNIT_FISIK",2,"Unit fisik tersedia","Physical units installed","unit","ASUMSI","KUANTITAS",dim="t",langkah="FA FA-B",src="Register aset dan daftar unit",cat="Posisi, kamar, meter dermaga, kursi, atau meter persegi sewa menurut anggota")
X("UNIT_TUTUP",2,"Unit tidak dapat dijual","Units out of service","unit","ASUMSI","KUANTITAS",dim="t",sifat="TETAP",langkah="FA FA-E",src="Perintah kerja perawatan",cat="Rusak, dalam perbaikan, atau dipakai sendiri")
X("UNIT_TERSEDIA",2,"Unit tersedia dijual","Units available for sale","unit","RUMUS","KUANTITAS",f"{E}.UNIT_FISIK[t] - {E}.UNIT_TUTUP[t]",dim="t")
X("HARI_TUTUP",2,"Hari tidak buka dalam bulan","Closed days in month","hari","ASUMSI","KUANTITAS",dim="t",langkah="FA FA-E",cat="Libur tutup, renovasi, atau musim sepi yang direncanakan")
X("HARI_JUAL",2,"Hari jual dalam bulan","Selling days in month","hari","RUMUS","KUANTITAS",f"L1.1.HARI_KAL - {E}.HARI_TUTUP[t]",dim="t")
X("PUTARAN",2,"Putaran jual per unit per hari","Selling turns per unit per day","putaran/hari","ASUMSI","TARIF",dim="t",langkah="R2C R-A",cat="Satuan waktu jual ditentukan lapis khusus; untuk sewa bulanan putaran diturunkan dari hari jual")
X("KAP_BULAN",2,"Kapasitas per bulan dalam unit-waktu","Monthly capacity in unit-time","unit-waktu","RUMUS","KUANTITAS",f"{E}.UNIT_TERSEDIA[t] * {E}.HARI_JUAL[t] * {E}.PUTARAN[t]",dim="t")
X("LUAS_UNIT",2,"Luas per unit","Floor area per unit","m²","ASUMSI","KUANTITAS",dim="t",langkah="FA FA-B",cat="Dasar alokasi pool berbasis luas")
X("LUAS_T",2,"Luas tersedia per tipe","Available area by type","m²","RUMUS","KUANTITAS",f"{E}.UNIT_TERSEDIA[t] * {E}.LUAS_UNIT[t]",dim="t")

# ---- bagian 3: permintaan, terjual, tarif, pendapatan ----
X("PERMINTAAN",3,"Permintaan dalam unit-waktu","Demand in unit-time","unit-waktu","ASUMSI","KUANTITAS",dim="t,c",langkah="R2C R-C",src="Catatan pemesanan dan permintaan ditolak",cat="Rata-rata aktual dikali pola musiman; termasuk permintaan yang akhirnya ditolak")
X("PERMINTAAN_BP",3,"Permintaan setelah skenario","Demand after scenario","unit-waktu","RUMUS","KUANTITAS",f"{E}.PERMINTAAN[t,c] * (L1.0.SATU + L1.17.SKEN_VOL)",dim="t,c")
X("MIN_TAGIH",3,"Minimum yang ditagih per kontrak","Contract minimum billed","unit-waktu","ASUMSI","KUANTITAS",dim="t,c",langkah="R2C R-B",src="Kontrak pelanggan",cat="Sewa area tetap atau minimum charge; kosong bila tidak ada")
X("TERJUAL",3,"Unit-waktu terjual","Unit-time sold","unit-waktu","RUMUS","KUANTITAS",f"{E}.PERMINTAAN_BP[t,c] * MIN(L1.0.SATU, {E}.KAP_BULAN[t] / JUMLAH_c({E}.PERMINTAAN_BP[t,c]))",dim="t,c",cat="Permintaan dipenuhi secara pro rata bila melebihi kapasitas")
X("TAGIH",3,"Unit-waktu ditagih","Unit-time billed","unit-waktu","RUMUS","KUANTITAS",f"MAKS({E}.TERJUAL[t,c], {E}.MIN_TAGIH[t,c])",dim="t,c")
X("DITOLAK",3,"Permintaan ditolak karena penuh","Demand turned away","unit-waktu","RUMUS","KUANTITAS",f"{E}.PERMINTAAN_BP[t,c] - {E}.TERJUAL[t,c]",dim="t,c")
X("OKUPANSI",2,"Okupansi per tipe","Occupancy by type","%","RUMUS","TARIF",f"JUMLAH_c({E}.TERJUAL[t,c]) / {E}.KAP_BULAN[t]",dim="t")
X("OKUPANSI_TOTAL",2,"Okupansi seluruh tipe","Total occupancy","%","RUMUS","TARIF",f"JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c])) / JUMLAH_t({E}.KAP_BULAN[t])")
X("TOLAK_PCT",3,"Porsi permintaan ditolak","Share of demand turned away","%","RUMUS","TARIF",f"JUMLAH_c({E}.DITOLAK[t,c]) / JUMLAH_c({E}.PERMINTAAN_BP[t,c])",dim="t")
X("CEK_KAP",2,"Cek tagihan tidak melebihi kapasitas","Billed units within capacity check","unit-waktu","CEK","MEMO",f"MIN(L1.0.NOL, {E}.KAP_BULAN[t] - JUMLAH_c({E}.TAGIH[t,c]))",dim="t",cat="Negatif berarti minimum kontrak melebihi kapasitas yang ada")
X("TARIF",3,"Tarif per unit-waktu","Rate per unit-time","Rp/unit-waktu","ASUMSI","TARIF",dim="t,c",langkah="R2C R-B",src="Daftar tarif dan kontrak")
X("TARIF_BP",3,"Tarif setelah skenario","Rate after scenario","Rp/unit-waktu","RUMUS","TARIF",f"{E}.TARIF[t,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="t,c")
X("PDPT_KOTOR",3,"Pendapatan kotor kapasitas","Gross capacity revenue","Rp","RUMUS","ARUS",f"{E}.TAGIH[t,c] * {E}.TARIF_BP[t,c]",dim="t,c",fsli="Pendapatan – kotor",akun="PENJUALAN")
X("DISKON_PCT",3,"Potongan dan program dagang","Discounts and trade programmes","%","ASUMSI","TARIF",dim="t,c",langkah="R2C R-B")
X("DISKON",3,"Potongan penjualan","Sales discounts","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[t,c] * {E}.DISKON_PCT[t,c]",dim="t,c",fsli="Pendapatan – potongan",akun="POTONGAN")
X("KLAIM_PCT",3,"Klaim pelanggan","Customer claims rate","%","ASUMSI","TARIF",dim="t,c",langkah="R2C R-H")
X("KLAIM",3,"Klaim pelanggan","Customer claims","Rp","RUMUS","ARUS",f"({E}.PDPT_KOTOR[t,c] - {E}.DISKON[t,c]) * {E}.KLAIM_PCT[t,c]",dim="t,c",fsli="Pendapatan – klaim",akun="KLAIM")
X("PDPT_NETO",3,"Pendapatan bersih kapasitas","Net capacity revenue","Rp","RUMUS","SUBTOTAL",f"{E}.PDPT_KOTOR[t,c] - {E}.DISKON[t,c] - {E}.KLAIM[t,c]",dim="t,c",fsli="Pendapatan")
X("TARIF_NETO",3,"Tarif bersih per unit-waktu terjual","Net rate per unit-time sold","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[t,c]) / JUMLAH_c({E}.TERJUAL[t,c])",dim="t")
X("REVPAR",3,"Pendapatan per unit-waktu tersedia","Revenue per available unit-time","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[t,c]) / {E}.KAP_BULAN[t]",dim="t")

# ---- layanan tambahan (q) ----
X("INTENSITAS",3,"Volume layanan per unit-waktu terjual","Service volume per unit-time sold","satuan layanan/unit-waktu","ASUMSI","TARIF",dim="q,t",langkah="R2C R-C",src="Catatan layanan per transaksi")
X("VOL_LAYANAN",3,"Volume layanan per kanal","Service volume by channel","satuan layanan","RUMUS","KUANTITAS",f"JUMLAH_t({E}.TERJUAL[t,c] * {E}.INTENSITAS[q,t])",dim="q,c")
X("VOL_LAYANAN_Q",3,"Volume layanan per lini","Service volume by line","satuan layanan","RUMUS","KUANTITAS",f"JUMLAH_c({E}.VOL_LAYANAN[q,c])",dim="q")
X("TARIF_LAYANAN",3,"Tarif layanan per satuan","Service rate per unit","Rp/satuan layanan","ASUMSI","TARIF",dim="q,c",langkah="R2C R-B",src="Daftar tarif layanan")
X("TARIF_LAYANAN_BP",3,"Tarif layanan setelah skenario","Service rate after scenario","Rp/satuan layanan","RUMUS","TARIF",f"{E}.TARIF_LAYANAN[q,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="q,c")
X("PDPT_LAYANAN",3,"Pendapatan layanan tambahan","Ancillary service revenue","Rp","RUMUS","ARUS",f"{E}.VOL_LAYANAN[q,c] * {E}.TARIF_LAYANAN_BP[q,c]",dim="q,c",fsli="Pendapatan – layanan tambahan",akun="PDPT_LAYANAN")
X("PDPT_NETO_KANAL",3,"Pendapatan bersih per kanal","Net revenue by channel","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t({E}.PDPT_NETO[t,c]) + JUMLAH_q({E}.PDPT_LAYANAN[q,c]) - {E}.INSENTIF_AMORT[c]",dim="c",fsli="Pendapatan")

# ---- bagian 14: pendapatan diterima di muka, deposit, pungutan, aset kontrak, insentif ----
X("TERIMA_MUKA",14,"Pembayaran diterima di muka","Advance payments received","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-D",fsli="Uang muka pelanggan",akun="UM_JUAL",src="Faktur dan penerimaan kas",cat="Sewa, uang pangkal, atau paket yang dibayar sebelum layanan diberikan")
X("MASA_MUKA",14,"Masa pengakuan pembayaran di muka","Recognition period for advances","bulan","ASUMSI","KUANTITAS",dim="c",langkah="R2C R-D",cat="Lama layanan yang dicakup pembayaran di muka")
X("DIAKUI_MUKA",14,"Pembayaran di muka diakui sebagai pendapatan","Advances recognised as revenue","Rp","RUMUS","ARUS",f"GARIS_LURUS({E}.TERIMA_MUKA[c], {E}.MASA_MUKA[c], L1.1.PERIODE)",dim="c",fsli="Uang muka pelanggan – diakui",akun="UM_JUAL")
X("SALDO_MUKA",14,"Pendapatan diterima di muka","Deferred revenue","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_MUKA[c]) + {E}.TERIMA_MUKA[c] - {E}.DIAKUI_MUKA[c]",dim="c",fsli="Uang muka pelanggan",akun="UM_JUAL")
X("CEK_MUKA",14,"Cek pengakuan tidak melebihi pendapatan kanal","Advance recognition cap check","Rp","CEK","MEMO",f"MIN(L1.0.NOL, {E}.PDPT_NETO_KANAL[c] - {E}.DIAKUI_MUKA[c])",dim="c")
X("DEPOSIT_TERIMA",14,"Deposit diterima","Deposits received","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-D",fsli="Uang jaminan pelanggan",akun="JAMINAN",src="Perjanjian dan bukti terima")
X("DEPOSIT_KEMBALI",14,"Deposit dikembalikan","Deposits refunded","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-D",fsli="Uang jaminan pelanggan",akun="JAMINAN")
X("DEPOSIT_POTONG",14,"Deposit dipotong atau hangus","Deposits forfeited","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-K",fsli="Uang jaminan pelanggan",akun="JAMINAN",cat="Kerusakan atau tunggakan yang dipotong dari deposit")
X("PDPT_DEPOSIT",14,"Pendapatan dari deposit dipotong","Income from forfeited deposits","Rp","RUMUS","ARUS",f"{E}.DEPOSIT_POTONG[c]",dim="c",fsli="Pendapatan lain-lain – deposit dipotong",akun="LAIN_LAIN")
X("SALDO_DEPOSIT",14,"Saldo uang jaminan pelanggan","Customer deposit balance","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_DEPOSIT[c]) + {E}.DEPOSIT_TERIMA[c] - {E}.DEPOSIT_KEMBALI[c] - {E}.DEPOSIT_POTONG[c]",dim="c",fsli="Uang jaminan pelanggan",akun="JAMINAN")
X("CEK_DEPOSIT",14,"Cek deposit tidak negatif","Deposit non-negative check","Rp","CEK","MEMO",f"MIN(L1.0.NOL, AWAL({E}.SALDO_DEPOSIT[c]) + {E}.DEPOSIT_TERIMA[c] - {E}.DEPOSIT_KEMBALI[c] - {E}.DEPOSIT_POTONG[c])",dim="c",cat="Negatif berarti pengembalian dan pemotongan melebihi deposit yang ada")
X("PUNGUT_PCT",14,"Pungutan atas nama pihak ketiga","Third-party levy rate","%","ASUMSI","TARIF",dim="c",langkah="TAX T-C",cat="Pajak daerah atau pungutan lain yang ditagih ke pelanggan dan disetor")
X("PUNGUT",14,"Pungutan ditagih","Levies billed","Rp","RUMUS","ARUS",f"JUMLAH_t({E}.PDPT_KOTOR[t,c] - {E}.DISKON[t,c]) * {E}.PUNGUT_PCT[c]",dim="c",fsli="Utang pungutan",akun="UTANG_PUNGUT")
X("SETOR_PUNGUT",14,"Pungutan disetor","Levies remitted","Rp","RUMUS","ARUS",f"AWAL({E}.SALDO_PUNGUT[c])",dim="c",fsli="Utang pungutan",akun="UTANG_PUNGUT",cat="Disetor pada bulan berikutnya")
X("SALDO_PUNGUT",14,"Utang pungutan","Levies payable","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_PUNGUT[c]) + {E}.PUNGUT[c] - {E}.SETOR_PUNGUT[c]",dim="c",fsli="Utang pungutan",akun="UTANG_PUNGUT")
X("HARI_BELUM_TAGIH",14,"Hari layanan selesai belum bernota","Days of service unbilled","hari","ASUMSI","KUANTITAS",dim="c",langkah="R2C R-F")
X("ASET_KONTRAK",14,"Pendapatan masih harus ditagih","Unbilled revenue","Rp","RUMUS","SALDO",f"JUMLAH_t({E}.PDPT_NETO[t,c]) * {E}.HARI_BELUM_TAGIH[c] / L1.1.HARI_KAL",dim="c",fsli="Aset kontrak",akun="ASET_KONTRAK")
X("TARIF_SELISIH",14,"Selisih tarif diakui terhadap tarif ditagih","Recognised minus billed rate","Rp/unit-waktu","ASUMSI","TARIF",dim="t,c",langkah="R2C R-B",cat="Kosong bila tarif ditagih sama dengan tarif diakui; positif bila pendapatan garis lurus melebihi tagihan")
X("SELISIH_SEWA",14,"Pendapatan diakui di atas tagihan","Revenue recognised above billing","Rp","RUMUS","ARUS",f"JUMLAH_t({E}.TAGIH[t,c] * {E}.TARIF_SELISIH[t,c]) * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="c",fsli="Aset sewa garis lurus",akun="ASET_SEWA_GL")
X("SALDO_SEWA_GL",14,"Aset sewa garis lurus","Straight-line rent asset","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_SEWA_GL[c]) + {E}.SELISIH_SEWA[c]",dim="c",fsli="Aset sewa garis lurus",akun="ASET_SEWA_GL")
X("INSENTIF_BAYAR",14,"Insentif kontrak dibayar","Contract incentives paid","Rp","ASUMSI","ARUS",dim="c",sifat="TETAP",langkah="R2C R-B",fsli="Insentif kontrak ditangguhkan",akun="INSENTIF_TANGGUH",cat="Kontribusi fit-out, komisi perantara, atau bebas sewa yang dikapitalisasi")
X("MASA_INSENTIF",14,"Masa amortisasi insentif","Incentive amortisation period","bulan","ASUMSI","KUANTITAS",dim="c",langkah="R2C R-B",cat="Sepanjang masa kontrak")
X("INSENTIF_AMORT",14,"Amortisasi insentif sebagai pengurang pendapatan","Incentive amortisation against revenue","Rp","RUMUS","ARUS",f"GARIS_LURUS({E}.INSENTIF_BAYAR[c], {E}.MASA_INSENTIF[c], L1.1.PERIODE)",dim="c",fsli="Pendapatan – potongan",akun="POTONGAN")
X("SALDO_INSENTIF",14,"Saldo insentif ditangguhkan","Deferred incentive balance","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_INSENTIF[c]) + {E}.INSENTIF_BAYAR[c] - {E}.INSENTIF_AMORT[c]",dim="c",fsli="Insentif kontrak ditangguhkan",akun="INSENTIF_TANGGUH")
X("CAPEX_PROPERTI",14,"Perolehan properti investasi","Investment property acquisitions","Rp","ASUMSI","ARUS",langkah="FA FA-C",fsli="Properti investasi",akun="PROP_INV",cat="Diisi lapis khusus (properti sewa); selain itu kosong")
X("SALDO_PROPERTI",14,"Saldo properti investasi pada harga perolehan","Investment property balance at cost","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_PROPERTI) + {E}.CAPEX_PROPERTI",fsli="Properti investasi",akun="PROP_INV",cat="Saldo awal dari neraca saldo pembuka; penyusutan bangunan tetap lewat pool penyusutan lapis umum")
X("IF_ASET_TETAP_LAIN",0,"Ekspor: saldo properti investasi kelolaan engine","Export: engine-managed investment property balance","Rp","RUMUS","SUBTOTAL",f"{E}.SALDO_PROPERTI",fsli="Antarmuka")
X("IF_CAPEX_LAIN",0,"Ekspor: perolehan properti investasi","Export: investment property acquisitions","Rp","RUMUS","SUBTOTAL",f"{E}.CAPEX_PROPERTI",fsli="Antarmuka")
X("PDPT_GL",3,"Pendapatan kapasitas menurut GL","Capacity revenue per GL","Rp","AKTUAL","ARUS",fsli="Pendapatan – kotor",akun="PENJUALAN",src="Neraca saldo")
X("CEK_PDPT_GL",3,"Cek pendapatan model vs GL","Revenue model vs GL check","Rp","CEK","MEMO",f"JUMLAH_t(JUMLAH_c({E}.PDPT_KOTOR[t,c])) - {E}.PDPT_GL",cat="Hanya bulan AKTUAL")
X("BEBAN_JUAL_LAIN",8,"Beban penjualan khusus","Engine-specific selling expense","Rp","ASUMSI","ARUS",dim="c",sifat="VAR",langkah="R2C R-E",fsli="Beban penjualan",akun="JUAL_KHUSUS",cat="Diisi lapis khusus bila ada; selain itu kosong")

# ---- SDM: jam orang dan upah ----
X("JAM_ORANG_UNIT",9,"Jam orang per unit-waktu terjual","Labour hours per unit-time sold","jam/unit-waktu","ASUMSI","TARIF",dim="t",sifat="VAR",langkah="PAY P-B",src="Jadwal kerja dan log pekerjaan")
X("JAM_ORANG_T",9,"Jam orang dibutuhkan per tipe","Labour hours required by type","jam","RUMUS","KUANTITAS",f"JUMLAH_c({E}.TERJUAL[t,c]) * {E}.JAM_ORANG_UNIT[t]",dim="t")
X("BASIS_UPAH",9,"Basis upah per tipe","Pay basis by type","teks","ASUMSI","TEKS",dim="t",langkah="PAY P-C",cat="JAM, BORONG, atau BULANAN")
X("TARIF_BORONG",9,"Tarif borongan per unit-waktu","Piece rate per unit-time","Rp/unit-waktu","ASUMSI","TARIF",dim="t",sifat="VAR",langkah="PAY P-C")
X("TARIF_BORONG_Q",9,"Tarif borongan per satuan layanan","Piece rate per service unit","Rp/satuan layanan","ASUMSI","TARIF",dim="q",sifat="VAR",langkah="PAY P-C")
X("JAM_ORANG_HARI",9,"Jam kerja per orang per hari kerja","Working hours per head per working day","jam/orang","ASUMSI","TARIF",langkah="PAY P-B",cat="Dikalikan hari kerja bulan itu untuk jam orang tersedia")
X("HC_HARIAN",9,"Pekerja harian dan borongan","Daily and piece workers","orang","ASUMSI","KUANTITAS",langkah="PAY P-C")
X("HC_BUTUH",9,"Kebutuhan operator","Operator requirement","orang","RUMUS","KUANTITAS",f"JUMLAH_t({E}.JAM_ORANG_T[t]) / ({E}.JAM_ORANG_HARI * L1.1.HARI_KERJA)")
X("JAM_ORANG_TERSEDIA",9,"Jam orang tersedia","Labour hours available","jam","RUMUS","KUANTITAS",f"(L1.9.HC[k=LANGSUNG] + {E}.HC_HARIAN) * {E}.JAM_ORANG_HARI * L1.1.HARI_KERJA")
X("CEK_JAM_ORANG",9,"Cek jam orang cukup","Labour hours check","jam","CEK","MEMO",f"MIN(L1.0.NOL, {E}.JAM_ORANG_TERSEDIA - JUMLAH_t({E}.JAM_ORANG_T[t]))")
X("UPAH_VARIABEL",9,"Upah harian dan borongan","Daily and piece wages","Rp","RUMUS","SUBTOTAL",
  f"(JUMLAH_t({E}.JAM_ORANG_T[t: {E}.BASIS_UPAH=JAM]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c: {E}.BASIS_UPAH=BORONG]) * {E}.TARIF_BORONG[t]) + JUMLAH_q({E}.VOL_LAYANAN_Q[q] * {E}.TARIF_BORONG_Q[q])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",
  sifat="VAR",fsli="Gaji dan upah – upah harian",cat="Tipe BULANAN dibayar lewat L1.9.GAJI_BULANAN, tidak dihitung di sini")
X("UPAH_T",9,"Upah langsung per tipe","Direct labour by type","Rp","RUMUS","SUBTOTAL",f"L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.JAM_ORANG_T[t] / JUMLAH_t({E}.JAM_ORANG_T[t])",dim="t",fsli="Beban pokok – upah langsung",cat="Upah borongan layanan ikut dialokasikan menurut jam orang tipe")
X("UPAH_VAR_T",9,"Upah variabel per tipe","Variable labour by type","Rp","RUMUS","SUBTOTAL",f"L1.9.UPAH_HARIAN[k=LANGSUNG] * {E}.JAM_ORANG_T[t] / JUMLAH_t({E}.JAM_ORANG_T[t])",dim="t",fsli="Beban pokok – upah langsung")

# ---- bagian 5: bahan ----
X("RESEP_UNIT",5,"Pemakaian bahan per unit-waktu terjual","Material usage per unit-time sold","satuan/unit-waktu","ASUMSI","TARIF",dim="t,m",sifat="VAR",langkah="INV I-B",src="Kartu stok dan standar pemakaian")
X("RESEP_LAYANAN",5,"Pemakaian bahan per satuan layanan","Material usage per service unit","satuan/satuan layanan","ASUMSI","TARIF",dim="q,m",sifat="VAR",langkah="INV I-B",src="Kartu stok dan standar pemakaian")
X("PAKAI_UNIT",5,"Pemakaian bahan menurut tipe","Material usage by type","satuan","RUMUS","KUANTITAS",f"JUMLAH_c({E}.TERJUAL[t,c]) * {E}.RESEP_UNIT[t,m]",dim="t,m")
X("PAKAI_LAYANAN",5,"Pemakaian bahan menurut layanan","Material usage by service","satuan","RUMUS","KUANTITAS",f"{E}.VOL_LAYANAN_Q[q] * {E}.RESEP_LAYANAN[q,m]",dim="q,m")
X("PAKAI_M",5,"Pemakaian per bahan","Usage by material","satuan","RUMUS","KUANTITAS",f"JUMLAH_t({E}.PAKAI_UNIT[t,m]) + JUMLAH_q({E}.PAKAI_LAYANAN[q,m])",dim="m")
X("HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/satuan","ASUMSI","TARIF",dim="m",langkah="P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
X("HARGA_USD",5,"Harga beli USD","USD purchase price","USD/satuan","ASUMSI","TARIF",dim="m",langkah="P2P G")
X("HARGA_BAHAN",5,"Harga bahan setelah kurs dan skenario","Material price","Rp/satuan","RUMUS","TARIF",f"({E}.HARGA_LOKAL[m] + {E}.HARGA_USD[m] * L1.1.KURS) * (L1.0.SATU + L1.17.SKEN_BAHAN)",dim="m")
X("DIO_BAHAN",5,"Hari stok bahan","Material stock days","hari","ASUMSI","KUANTITAS",dim="m",langkah="P2P A; INV I-C")
X("STOK_TARGET",5,"Stok bahan target akhir bulan","Target closing material stock","satuan","RUMUS","KUANTITAS",f"BERIKUT({E}.PAKAI_M[m]) * {E}.DIO_BAHAN[m] / L1.1.HARI_KAL",dim="m")
X("BELI_UNIT",5,"Pembelian bahan","Material purchases","satuan","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.PAKAI_M[m] + {E}.STOK_TARGET[m] - AWAL({E}.STOK_UNIT[m]))",dim="m")
X("STOK_UNIT",5,"Stok bahan akhir","Closing material stock","satuan","RUMUS","KUANTITAS",f"AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {E}.PAKAI_M[m]",dim="m")
X("BELI_RP",5,"Nilai pembelian bahan","Purchase value","Rp","RUMUS","ARUS",f"{E}.BELI_UNIT[m] * {E}.HARGA_BAHAN[m]",dim="m",langkah="P2P D",fsli="Persediaan bahan",akun="PERS_BAHAN")
X("HARGA_RATA",5,"Harga rata-rata tertimbang","Weighted average cost","Rp/satuan","RUMUS","TARIF",f"(AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m]) / (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m])",dim="m")
X("PAKAI_RP",5,"Nilai bahan dipakai","Material consumed","Rp","RUMUS","ARUS",f"{E}.PAKAI_M[m] * {E}.HARGA_RATA[m]",dim="m",fsli="Persediaan bahan ke beban pokok",akun="PERS_BAHAN")
X("SALDO_BAHAN",5,"Saldo persediaan bahan","Material inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m] - {E}.PAKAI_RP[m]",dim="m",fsli="Persediaan bahan",akun="PERS_BAHAN")
X("CEK_MUTASI_BAHAN",5,"Cek saldo bahan = unit × harga rata-rata","Material roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_BAHAN[m] - {E}.STOK_UNIT[m] * {E}.HARGA_RATA[m]",dim="m")
X("PAKAI_GL",5,"Pemakaian bahan menurut GL","Material usage per GL","Rp","AKTUAL","ARUS",dim="m",fsli="Persediaan bahan ke beban pokok",akun="PERS_BAHAN",src="Kartu stok dan GL")
X("CEK_PAKAI_GL",5,"Cek pemakaian kartu vs GL per bahan","Usage card vs GL check","Rp","CEK","MEMO",f"{E}.PAKAI_RP[m] - {E}.PAKAI_GL[m]",dim="m",cat="Hanya bulan AKTUAL")
X("BIAYA_BAHAN_T",5,"Biaya bahan menurut tipe","Material cost by type","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI_UNIT[t,m] * {E}.HARGA_RATA[m]",dim="t,m",sifat="VAR",fsli="Beban pokok – bahan")
X("BIAYA_BAHAN_Q",5,"Biaya bahan menurut layanan","Material cost by service","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI_LAYANAN[q,m] * {E}.HARGA_RATA[m]",dim="q,m",sifat="VAR",fsli="Beban pokok – bahan")

# ---- energi langsung ----
X("ENERGI_UNIT",6,"Energi per unit-waktu terjual","Energy per unit-time sold","satuan energi/unit-waktu","ASUMSI","TARIF",dim="t,j",sifat="VAR",langkah="EXP E-B",src="Meter per area")
X("ENERGI_UNIT_Q",6,"Energi per satuan layanan","Energy per service unit","satuan energi/satuan layanan","ASUMSI","TARIF",dim="q,j",sifat="VAR",langkah="EXP E-B",src="Meter per peralatan")
X("HARGA_ENERGI",6,"Harga energi","Energy price","Rp/satuan energi","ASUMSI","TARIF",dim="j",langkah="P2P C")
X("ENERGI_T",6,"Biaya energi langsung menurut tipe","Direct energy cost by type","Rp","RUMUS","ARUS",f"JUMLAH_j(JUMLAH_c({E}.TERJUAL[t,c]) * {E}.ENERGI_UNIT[t,j] * {E}.HARGA_ENERGI[j]) * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_ENERGI)",dim="t",sifat="VAR",fsli="Beban pokok – energi",akun="ENERGI")
X("ENERGI_Q",6,"Biaya energi langsung menurut layanan","Direct energy cost by service","Rp","RUMUS","ARUS",f"JUMLAH_j({E}.VOL_LAYANAN_Q[q] * {E}.ENERGI_UNIT_Q[q,j] * {E}.HARGA_ENERGI[j]) * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_ENERGI)",dim="q",sifat="VAR",fsli="Beban pokok – energi",akun="ENERGI")

# ---- bagian 4: pool, serapan, kapasitas menganggur, alokasi ----
POOLS_OPS=[("LISTRIK","Listrik dan energi fasilitas","Facility electricity and energy","SEMI","JAM_MESIN","EXP E-B","OPS_LISTRIK"),
 ("AIR","Air dan utilitas fasilitas","Facility water and utilities","SEMI","VOL_OUTPUT","EXP E-B","OPS_AIR"),
 ("PEML_ALAT","Pemeliharaan peralatan","Equipment maintenance","SEMI","JAM_MESIN","FA FA-E","OPS_PEML_ALAT"),
 ("PEML_BANG","Pemeliharaan bangunan dan area","Building and grounds maintenance","TETAP","LUAS","FA FA-E","OPS_PEML_BANG"),
 ("KEBERSIHAN","Kebersihan dan keamanan","Cleaning and security","TETAP","LUAS","EXP E-E","OPS_KEBERSIHAN"),
 ("MUTU","Keselamatan dan mutu layanan","Safety and service quality","TETAP","VOL_OUTPUT","EXP E-E","OPS_MUTU"),
 ("ASURANSI","Asuransi operasi","Operations insurance","TETAP","JAM_MESIN","ACR A","OPS_ASURANSI")]
X("POOL_SDM_TL",4,"Upah tidak langsung","Indirect labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead operasi")
X("POOL_STAF",4,"Gaji staf operasi","Operations staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead operasi")
X("POOL_PENY",4,"Penyusutan aset operasi","Operating asset depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="JAM_MESIN",langkah="FA FA-D",fsli="Overhead operasi")
for k,n,en,sf,bs,lk,ak in POOLS_OPS:
    X(f"POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    f=f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="LISTRIK" else "")
    X(f"POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f,sifat=sf,basis=bs,langkah=lk,fsli="Overhead operasi",akun=ak)
pool_ids=["SDM_TL","STAF","PENY"]+[k for k,*_ in POOLS_OPS]
X("POOL_NILAI",4,"Nilai pool","Pool value","Rp","RUMUS","SUBTOTAL","SUSUN_g("+", ".join(f"{E}.POOL_{k}" for k in pool_ids)+")",dim="g",fsli="Overhead operasi",cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
X("POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","RUMUS","SUBTOTAL"," + ".join(f"{E}.POOL_{k}" for k,*_ in POOLS_OPS),fsli="Overhead operasi")
X("POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","ASUMSI","TARIF",dim="g",langkah="EXP E-B",cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap jam alat untuk SEMI")
X("POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]",dim="g",fsli="Overhead operasi")
X("POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]",dim="g",fsli="Overhead operasi")
X("OKUPANSI_NORMAL",4,"Okupansi normal","Normal occupancy","%","ASUMSI","TARIF",langkah="LAP L-C",cat="Dasar pembebanan biaya tetap ke tipe unit; selisihnya menjadi kapasitas menganggur")
X("FAKTOR_SERAP",4,"Faktor serap biaya tetap","Fixed cost absorption factor","x","RUMUS","TARIF",f"MIN(L1.0.SATU, {E}.OKUPANSI_TOTAL / {E}.OKUPANSI_NORMAL)")
X("TETAP_DISERAP",4,"Biaya tetap diserap tipe unit","Fixed cost absorbed","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP",dim="g",fsli="Overhead operasi")
X("IDLE",4,"Beban kapasitas menganggur","Idle capacity cost","Rp","RUMUS","ARUS",f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])",sifat="TETAP",fsli="Beban pokok – kapasitas menganggur",akun="IDLE",cat="Langsung ke beban pokok, tidak dibebankan ke tipe unit")
X("JAM_ALAT_UNIT",4,"Jam alat per unit-waktu terjual","Equipment hours per unit-time sold","jam/unit-waktu","ASUMSI","TARIF",dim="t",sifat="SEMI",langkah="FA FA-E",src="Log jam alat")
X("JAM_MESIN_T",4,"Jam alat menurut tipe","Equipment hours by type","jam","RUMUS","KUANTITAS",f"JUMLAH_c({E}.TERJUAL[t,c]) * {E}.JAM_ALAT_UNIT[t]",dim="t")
X("VOL_OUTPUT_T",4,"Volume terjual menurut tipe","Volume sold by type","unit-waktu","RUMUS","KUANTITAS",f"JUMLAH_c({E}.TERJUAL[t,c])",dim="t")
X("DRIVER_T",4,"Driver alokasi per tipe","Allocation driver by type","sesuai basis","RUMUS","KUANTITAS",f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.JAM_ORANG_T[t], {E}.JAM_MESIN_T[t], {E}.VOL_OUTPUT_T[t], {E}.LUAS_T[t])",dim="g,t",cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
X("ALOKASI",4,"Alokasi pool ke tipe unit","Pool allocated to type","Rp","RUMUS","SUBTOTAL",f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_T[g,t] / JUMLAH_t({E}.DRIVER_T[g,t])",dim="g,t",fsli="Overhead operasi")
X("OVH_T",4,"Overhead menurut tipe","Overhead by type","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.ALOKASI[g,t])",dim="t",fsli="Overhead operasi")
X("OVH_VAR_T",4,"Overhead variabel menurut tipe","Variable overhead by type","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_T[g,t] / JUMLAH_t({E}.DRIVER_T[g,t]))",dim="t",fsli="Overhead operasi")
X("CEK_ALOKASI",4,"Cek alokasi habis","Allocation check","Rp","CEK","MEMO",f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_t({E}.OVH_T[t]) - {E}.IDLE")

# ---- bagian 6: beban pokok dan unit economics ----
X("BIAYA_OPS_GL",6,"Beban pokok operasi menurut GL","Operating cost of revenue per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok penjualan",akun="HPP",src="Neraca saldo")
X("VARIANS",6,"Varians biaya operasi","Operating cost variance","Rp","RUMUS","ARUS",f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.BIAYA_OPS_GL - JUMLAH_t({E}.HPP_T[t]) - JUMLAH_q({E}.HPP_Q[q]) - {E}.IDLE, L1.0.NOL)",fsli="Beban pokok – varians",akun="VARIANS",cat="Selisih beban pokok menurut GL terhadap model, hanya bulan AKTUAL")
X("HPP_T",6,"Beban pokok menurut tipe","Cost of revenue by type","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN_T[t,m]) + {E}.UPAH_T[t] + {E}.ENERGI_T[t] + {E}.OVH_T[t]",dim="t",fsli="Beban pokok penjualan",cat="Subtotal tanpa akun; komponennya sudah berakun (bahan lewat PERS_BAHAN, energi lewat ENERGI, upah lewat L1.9, overhead lewat pool)")
X("HPP_Q",6,"Beban pokok menurut layanan","Cost of revenue by service","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN_Q[q,m]) + {E}.ENERGI_Q[q]",dim="q",fsli="Beban pokok penjualan",cat="Subtotal tanpa akun; komponennya sudah berakun (bahan lewat PERS_BAHAN, energi lewat ENERGI)")
X("HPP_VAR_T",6,"Bagian variabel beban pokok menurut tipe","Variable cost of revenue by type","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN_T[t,m]) + {E}.UPAH_VAR_T[t] + {E}.ENERGI_T[t] + {E}.OVH_VAR_T[t]",dim="t",fsli="Analisis")
X("HPP_VAR_Q",6,"Bagian variabel beban pokok menurut layanan","Variable cost of revenue by service","Rp","RUMUS","SUBTOTAL",f"JUMLAH_m({E}.BIAYA_BAHAN_Q[q,m]) + {E}.ENERGI_Q[q]",dim="q",fsli="Analisis")
X("MARGIN_T",6,"Laba kotor per unit-waktu terjual","Gross profit per unit-time sold","Rp/unit-waktu","RUMUS","TARIF",f"{E}.TARIF_NETO[t] - {E}.HPP_T[t] / JUMLAH_c({E}.TERJUAL[t,c])",dim="t")
X("MARGIN_PCT",6,"Margin kotor per tipe","Gross margin by type","%","RUMUS","TARIF",f"{E}.MARGIN_T[t] / {E}.TARIF_NETO[t]",dim="t")
X("BIAYA_TERSEDIA",6,"Biaya per unit-waktu tersedia","Cost per available unit-time","Rp/unit-waktu","RUMUS","TARIF",f"{E}.HPP_T[t] / {E}.KAP_BULAN[t]",dim="t")
X("BIAYA_TERJUAL",6,"Biaya per unit-waktu terjual","Cost per unit-time sold","Rp/unit-waktu","RUMUS","TARIF",f"{E}.HPP_T[t] / JUMLAH_c({E}.TERJUAL[t,c])",dim="t")

# ======================= LAPIS 3 OPS-40 =======================
T="L3-OPS-40"; F="L3.OPS40"
def Y(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{F}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)
Y("UNIT_TIPE",2,"Anggota tipe posisi","Position type members","daftar","DIMENSI","TEKS",dim="t",masuk=f"{E}.UNIT_TIPE",langkah="OP-E4.1",cat="posisi palet kering; posisi palet dingin; posisi palet beku; area dedicated. Satuan waktu = hari")
Y("KANAL",3,"Anggota pelanggan","Customer members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="OP-E1.1",cat="pelanggan kontrak; pelanggan spot; pelanggan dedicated")
Y("LAYANAN",3,"Anggota layanan","Service members","daftar","DIMENSI","TEKS",dim="q",masuk=f"{E}.LAYANAN",langkah="OP-E1.4",cat="handling masuk; handling keluar; blasting; jasa tambahan")
Y("BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="OP-E4.4",cat="bahan pembungkus; refrigeran")
Y("JENIS_ENERGI",6,"Anggota energi","Energy members","daftar","DIMENSI","TEKS",dim="j",masuk=f"{E}.JENIS_ENERGI",langkah="OP-E4.2",cat="listrik")
# kapasitas
Y("POSISI_FISIK",2,"Posisi palet terpasang","Installed pallet positions","posisi","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.UNIT_FISIK",ue="occ",langkah="OP-E4.1",src="Denah rak dan daftar posisi")
Y("POSISI_TUTUP",2,"Posisi tidak dapat dipakai karena mesin pendingin","Positions lost to refrigeration faults","posisi","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.UNIT_TUTUP",langkah="OP-E4.4",src="Perintah kerja perbaikan mesin pendingin")
Y("LUAS_POSISI",2,"Luas per posisi palet","Floor area per pallet position","m²","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.LUAS_UNIT",langkah="OP-E4.1")
Y("PALET_DIMINTA",3,"Palet-hari diminta pelanggan","Pallet-days requested","palet-hari","ASUMSI","KUANTITAS",dim="t,c",masuk=f"{E}.PERMINTAAN",langkah="OP-E6.1",src="Catatan permintaan palet dan tanggal diminta")
# perputaran dan layanan
Y("LAMA_SIMPAN",3,"Lama simpan rata-rata","Average storage duration","hari","ASUMSI","KUANTITAS",dim="t",langkah="OP-E1.1; OP-E5.3",src="Kartu palet WMS")
Y("KG_PER_PALET",3,"Berat per palet","Weight per pallet","kg/palet","ASUMSI","TARIF",dim="t",langkah="OP-E2.1",src="Goods receipt note")
Y("RASIO_MASUK",3,"Palet masuk per palet-hari","Pallets received per pallet-day","palet/palet-hari","RUMUS","TARIF",f"L1.0.SATU / {F}.LAMA_SIMPAN[t]",dim="t",masuk=f"{E}.INTENSITAS[q=handling masuk,t]",ue="turn",langkah="OP-E2.1")
Y("RASIO_KELUAR",3,"Palet keluar per palet-hari","Pallets dispatched per pallet-day","palet/palet-hari","RUMUS","TARIF",f"L1.0.SATU / {F}.LAMA_SIMPAN[t]",dim="t",masuk=f"{E}.INTENSITAS[q=handling keluar,t]",ue="turn",langkah="OP-E5.1")
Y("PORSI_BLAST",3,"Porsi palet masuk yang dibekukan cepat","Share of inbound pallets blast frozen","%","ASUMSI","TARIF",dim="t",langkah="OP-E3.1")
Y("KG_BLAST_POSISI_HARI",3,"Kilogram blasting per palet-hari","Blast kilograms per pallet-day","kg/palet-hari","RUMUS","TARIF",f"{F}.RASIO_MASUK[t] * {F}.PORSI_BLAST[t] * {F}.KG_PER_PALET[t]",dim="t",masuk=f"{E}.INTENSITAS[q=blasting,t]",ue="blast",langkah="OP-E3.1; OP-E3.3")
Y("JASA_TAMBAHAN_POSISI",3,"Jasa tambahan per palet-hari","Value-added services per pallet-day","satuan/palet-hari","ASUMSI","TARIF",dim="t",masuk=f"{E}.INTENSITAS[q=jasa tambahan,t]",langkah="OP-E7.1")
Y("KG_BATCH",3,"Kilogram per batch blast","Kilograms per blast batch","kg","ASUMSI","KUANTITAS",langkah="OP-E3.1",src="Lembar blast")
Y("JAM_BATCH",3,"Jam per batch blast","Hours per blast batch","jam","ASUMSI","KUANTITAS",langkah="OP-E3.2",src="Lembar blast")
Y("KG_PER_JAM_BLAST",3,"Kilogram per jam blast","Kilograms per blast hour","kg/jam","RUMUS","TARIF",f"{F}.KG_BATCH / {F}.JAM_BATCH",langkah="OP-E3.2")
Y("JAM_BLAST_POSISI_HARI",6,"Jam ruang blast per palet-hari","Blast room hours per pallet-day","jam/palet-hari","RUMUS","TARIF",f"{F}.KG_BLAST_POSISI_HARI[t] / {F}.KG_PER_JAM_BLAST",dim="t",langkah="OP-E3.2")
Y("JAM_KOMPRESOR",6,"Jam kompresor per palet-hari","Compressor hours per pallet-day","jam/palet-hari","ASUMSI","TARIF",dim="t",sifat="SEMI",langkah="OP-E4.2",src="Log mesin pendingin")
Y("JAM_ALAT_GUDANG",6,"Jam alat per palet-hari","Equipment hours per pallet-day","jam/palet-hari","RUMUS","TARIF",f"{F}.JAM_KOMPRESOR[t] + {F}.JAM_BLAST_POSISI_HARI[t]",dim="t",masuk=f"{E}.JAM_ALAT_UNIT",langkah="OP-E4.2; OP-E3.2")
Y("JAM_ORANG_PALET",9,"Jam orang per palet handling","Labour hours per pallet handled","jam/palet","ASUMSI","TARIF",dim="t",langkah="OP-E5.1",src="Jadwal regu bongkar muat")
Y("JAM_ORANG_POSISI_HARI",9,"Jam orang per palet-hari","Labour hours per pallet-day","jam/palet-hari","RUMUS","TARIF",f"{F}.JAM_ORANG_PALET[t] * ({F}.RASIO_MASUK[t] + {F}.RASIO_KELUAR[t])",dim="t",masuk=f"{E}.JAM_ORANG_UNIT",langkah="OP-E5.1")
# tarif dan kontrak
Y("TARIF_PALET_HARI",3,"Tarif per palet-hari","Rate per pallet-day","Rp/palet-hari","ASUMSI","TARIF",dim="t,c",langkah="OP-E1.4",src="Kontrak jasa")
Y("SEWA_AREA_BULAN",3,"Sewa area tetap per posisi per bulan","Fixed area rent per position per month","Rp/posisi-bulan","ASUMSI","TARIF",dim="t,c",langkah="OP-E1.3",src="Kontrak sewa area")
Y("TARIF_EFEKTIF",3,"Tarif per palet-hari efektif","Effective rate per pallet-day","Rp/palet-hari","RUMUS","TARIF",f"{F}.TARIF_PALET_HARI[t,c] + {F}.SEWA_AREA_BULAN[t,c] / L1.1.HARI_KAL",dim="t,c",masuk=f"{E}.TARIF",ue="rate",langkah="OP-E1.3; OP-E1.4",cat="Sewa area dibagi hari kalender agar sebanding dengan tarif harian")
Y("MINIMUM_CHARGE",3,"Minimum charge dalam palet-hari","Minimum charge in pallet-days","palet-hari","ASUMSI","KUANTITAS",dim="t,c",langkah="OP-E7.3",src="Kontrak jasa")
Y("POSISI_SEWA_TETAP",3,"Posisi disewa tetap","Positions rented on fixed terms","posisi","ASUMSI","KUANTITAS",dim="t,c",langkah="OP-E1.3",src="Kontrak sewa area")
Y("MIN_EFEKTIF",3,"Minimum ditagih efektif","Effective minimum billed","palet-hari","RUMUS","KUANTITAS",f"{F}.MINIMUM_CHARGE[t,c] + {F}.POSISI_SEWA_TETAP[t,c] * {E}.HARI_JUAL[t]",dim="t,c",masuk=f"{E}.MIN_TAGIH",ue="rate",langkah="OP-E7.3; OP-E1.3")
Y("TARIF_HANDLING_MASUK",3,"Tarif handling masuk per palet","Inbound handling rate per pallet","Rp/palet","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=handling masuk,c]",langkah="OP-E2.1",src="Kontrak jasa")
Y("TARIF_HANDLING_KELUAR",3,"Tarif handling keluar per palet","Outbound handling rate per pallet","Rp/palet","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=handling keluar,c]",langkah="OP-E5.1",src="Kontrak jasa")
Y("TARIF_BLASTING",3,"Tarif blasting per kilogram","Blasting rate per kilogram","Rp/kg","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=blasting,c]",ue="blast",langkah="OP-E3.3",src="Kontrak jasa")
Y("TARIF_JASA_TAMBAHAN",3,"Tarif jasa tambahan","Value-added service rate","Rp/satuan","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=jasa tambahan,c]",langkah="OP-E7.1",src="Kontrak jasa")
Y("DISKON_KONTRAK",3,"Diskon kontrak","Contract discount","%","ASUMSI","TARIF",dim="t,c",masuk=f"{E}.DISKON_PCT",langkah="OP-E7.1")
# energi, bahan, klaim
Y("KWH_POSISI_HARI",6,"Listrik per palet-hari","Electricity per pallet-day","kWh/palet-hari","ASUMSI","TARIF",dim="t",sifat="VAR",masuk=f"{E}.ENERGI_UNIT[t,j=listrik]",ue="kwh",langkah="OP-E4.2",src="Meter listrik per ruang")
Y("KWH_PER_KG_BLAST",6,"Listrik ruang blast per kilogram","Blast room electricity per kilogram","kWh/kg","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.ENERGI_UNIT_Q[q=blasting,j=listrik]",langkah="OP-E3.3",src="Meter ruang blast")
Y("TARIF_LISTRIK",6,"Tarif listrik","Electricity price","Rp/kWh","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=listrik]",ue="kwh",langkah="OP-E4.2",src="Tagihan listrik")
Y("PEMBUNGKUS_PALET",5,"Bahan pembungkus per palet masuk","Wrapping material per inbound pallet","satuan/palet","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=handling masuk,m=bahan pembungkus]",langkah="OP-E2.1")
Y("REFRIGERAN_POSISI_HARI",5,"Refrigeran per palet-hari","Refrigerant per pallet-day","satuan/palet-hari","ASUMSI","TARIF",dim="t",sifat="VAR",masuk=f"{E}.RESEP_UNIT[t,m=refrigeran]",langkah="OP-E4.4")
Y("KLAIM_SUHU_PCT",3,"Klaim produk rusak karena suhu","Temperature damage claim rate","%","ASUMSI","TARIF",dim="t,c",ue="claim",langkah="OP-E4.4",src="Berita acara klaim")
Y("KLAIM_HILANG_PCT",3,"Klaim kehilangan karton","Cartons lost claim rate","%","ASUMSI","TARIF",dim="t,c",langkah="OP-E4.5",src="Hasil stock count")
Y("KLAIM_TOTAL_PCT",3,"Klaim total terhadap pendapatan","Total claim rate","%","RUMUS","TARIF",f"{F}.KLAIM_SUHU_PCT[t,c] + {F}.KLAIM_HILANG_PCT[t,c]",dim="t,c",masuk=f"{E}.KLAIM_PCT",ue="claim",langkah="OP-E4.4; OP-E4.5")
# aktual dan cek tie
Y("PALET_HARI_WMS",3,"Palet-hari menurut WMS","Pallet-days per WMS","palet-hari","AKTUAL","KUANTITAS",dim="t",langkah="OP-E4.1; OP-E2.5",src="Laporan okupansi harian WMS")
Y("CEK_PALET_HARI",3,"Cek palet-hari ditagih vs WMS","Billed pallet-days vs WMS check","palet-hari","CEK","MEMO",f"JUMLAH_c({E}.TERJUAL[t,c]) - {F}.PALET_HARI_WMS[t]",dim="t",tie="T1",langkah="OP-E7.1",cat="Hanya bulan AKTUAL; selisih berarti ada palet tersimpan tanpa tagihan")
Y("TARIF_RATA_TAGIH",3,"Tarif rata-rata menurut tagihan","Average rate per billing","Rp/palet-hari","AKTUAL","TARIF",dim="t",langkah="OP-E7.1",src="Rekap tagihan")
Y("CEK_PDPT_STORAGE",3,"Cek okupansi × kapasitas × tarif vs pendapatan","Occupancy times capacity times rate check","Rp","CEK","MEMO",f"JUMLAH_c({E}.PDPT_KOTOR[t,c]) - {E}.OKUPANSI[t] * {E}.KAP_BULAN[t] * {F}.TARIF_RATA_TAGIH[t]",dim="t",tie="T2",langkah="OP-E7.1",cat="Selisih dijelaskan efek minimum charge dan diskon")
Y("KWH_METER",6,"kWh menurut meter ruang","kWh per room meter","kWh","AKTUAL","KUANTITAS",dim="t",langkah="OP-E4.2",src="Meter listrik per ruang")
Y("KWH_PEMASOK_LISTRIK",6,"kWh menurut tagihan pemasok listrik","kWh per utility bill","kWh","AKTUAL","KUANTITAS",langkah="OP-E4.2",src="Tagihan listrik")
Y("CEK_KWH",6,"Cek kWh ruang vs tagihan","Room kWh vs bill check","kWh","CEK","MEMO",f"JUMLAH_t({F}.KWH_METER[t]) - {F}.KWH_PEMASOK_LISTRIK",tie="T3",langkah="OP-E4.2",cat="Selisih adalah beban bersama kantor")
Y("KARTON_SELISIH_FISIK",3,"Selisih karton menurut stock count","Carton variance per stock count","karton","AKTUAL","KUANTITAS",dim="t",langkah="OP-E4.5",src="Berita acara stock count")
Y("KARTON_SELISIH_SISTEM",3,"Selisih karton menurut sistem","Carton variance per system","karton","AKTUAL","KUANTITAS",dim="t",langkah="OP-E4.5",src="Saldo WMS")
Y("CEK_STOCK_COUNT",3,"Cek stock count vs saldo sistem","Stock count vs system check","karton","CEK","MEMO",f"{F}.KARTON_SELISIH_FISIK[t] - {F}.KARTON_SELISIH_SISTEM[t]",dim="t",langkah="OP-E4.5",cat="Selisih menjadi klaim kehilangan")
# unit economics (simpul ue_tree)
Y("MARGIN_PALET_HARI",6,"Margin per palet-hari","Margin per pallet-day","Rp/palet-hari","RUMUS","TARIF",f"{E}.MARGIN_T[t]",dim="t",ue="m",langkah="OP-E7.1")
Y("PDPT_PALET_HARI",3,"Pendapatan per palet-hari","Revenue per pallet-day","Rp/palet-hari","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c]))",ue="rev",langkah="OP-E7.1")
Y("OKUPANSI_GUDANG",2,"Okupansi posisi","Position occupancy","%","RUMUS","TARIF",f"{E}.OKUPANSI[t]",dim="t",ue="occ",langkah="OP-E4.1")
Y("PALET_HARI_DITOLAK",3,"Palet-hari ditolak karena penuh","Pallet-days turned away","palet-hari","RUMUS","KUANTITAS",f"{E}.DITOLAK[t,c]",dim="t,c",langkah="OP-E6.4")
Y("PDPT_HILANG",3,"Pendapatan hilang karena penuh","Revenue lost to full capacity","Rp","RUMUS","SUBTOTAL",f"{E}.DITOLAK[t,c] * {E}.TARIF_BP[t,c]",dim="t,c",ue="lost",langkah="OP-E6.4",fsli="Analisis")
Y("RASIO_TOLAK",3,"Permintaan ditolak terhadap total","Turned-away share of demand","%","RUMUS","TARIF",f"{E}.TOLAK_PCT[t]",dim="t",langkah="OP-E6.5")
Y("BIAYA_PALET_HARI",6,"Biaya per palet-hari","Cost per pallet-day","Rp/palet-hari","RUMUS","TARIF",f"{E}.BIAYA_TERJUAL[t]",dim="t",ue="cost",langkah="OP-E4.4")
Y("BIAYA_TETAP_PALET_HARI",6,"Biaya tetap per palet-hari","Fixed cost per pallet-day","Rp/palet-hari","RUMUS","TARIF",f"({E}.UPAH_T[t] + {E}.OVH_T[t] - {E}.OVH_VAR_T[t]) / JUMLAH_c({E}.TERJUAL[t,c])",dim="t",ue="fix",langkah="OP-E4.4")
Y("KLAIM_PALET_HARI",6,"Klaim per palet-hari","Claims per pallet-day","Rp/palet-hari","RUMUS","TARIF",f"JUMLAH_c({E}.KLAIM[t,c]) / JUMLAH_c({E}.TERJUAL[t,c])",dim="t",ue="claim",langkah="OP-E4.5")
# peta FSLI
Y("F_PDPT_SIMPAN",15,"Pendapatan jasa penyimpanan","Storage service revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t(JUMLAH_c({E}.PDPT_KOTOR[t,c]))",fref="F1",langkah="OP-E7.1",fsli="Pendapatan usaha – jasa penyimpanan")
Y("F_PDPT_HANDLING",15,"Pendapatan handling dan blasting","Handling and blasting revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_q(JUMLAH_c({E}.PDPT_LAYANAN[q,c]))",fref="F2",langkah="OP-E3.3; OP-E7.1",fsli="Pendapatan usaha – handling dan blasting")
Y("F_BEBAN_LISTRIK",15,"Beban pokok listrik","Electricity cost of revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t({E}.ENERGI_T[t]) + JUMLAH_q({E}.ENERGI_Q[q]) + {E}.POOL_LISTRIK",fref="F3",langkah="OP-E4.2",fsli="Beban pokok – listrik")
Y("F_BEBAN_TENAGA",15,"Beban pokok tenaga kerja gudang","Warehouse labour cost","Rp","RUMUS","SUBTOTAL",f"L1.9.BIAYA_SDM[k=LANGSUNG] + {E}.POOL_SDM_TL + {E}.POOL_STAF",fref="F4",langkah="OP-E5.1",fsli="Beban pokok – tenaga kerja gudang")
Y("F_BEBAN_PERBAIKAN",15,"Beban pokok perbaikan mesin pendingin","Refrigeration repair cost","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_PEML_ALAT",fref="F5",langkah="OP-E4.4",fsli="Beban pokok – perbaikan mesin pendingin")
Y("F_BEBAN_PENY",15,"Beban pokok penyusutan bangunan dan mesin","Building and plant depreciation","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_PENY",fref="F6",langkah="OP-E4.4",fsli="Beban pokok – penyusutan bangunan dan mesin")
Y("F_MUKA",15,"Pendapatan diterima di muka sewa area","Deferred area rent","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_MUKA[c])",fref="F7",langkah="OP-E1.3",fsli="Pendapatan diterima di muka (sewa area dibayar di depan)")
Y("F_PIUTANG",15,"Piutang usaha","Trade receivables","Rp","RUMUS","SUBTOTAL","JUMLAH_c(L1.14.PIUTANG[c])",fref="F8",langkah="OP-E7.4",fsli="Piutang usaha")

# ======================= LAPIS 3 OPS-43 =======================
T="L3-OPS-43"; F="L3.OPS43"
def Y(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{F}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)
DER="t=dermaga tambat"; ALT="t=alat bongkar muat"; LAP="t=lapangan penumpukan"
Y("UNIT_TIPE",2,"Anggota sumber daya terjual","Resource members","daftar","DIMENSI","TEKS",dim="t",masuk=f"{E}.UNIT_TIPE",langkah="OP-E1.2",cat="dermaga tambat; alat bongkar muat; lapangan penumpukan")
Y("KANAL",3,"Anggota pemilik barang","Cargo owner members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="OP-E1.1",cat="pemilik barang kontrak; pemilik barang spot")
Y("LAYANAN",3,"Anggota layanan","Service members","daftar","DIMENSI","TEKS",dim="q",masuk=f"{E}.LAYANAN",langkah="OP-E6.1",cat="jasa kapal; bongkar muat; timbang dan gerbang")
Y("BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="OP-E7.2",cat="air bersih; suku cadang alat")
Y("JENIS_ENERGI",6,"Anggota energi","Energy members","daftar","DIMENSI","TEKS",dim="j",masuk=f"{E}.JENIS_ENERGI",langkah="OP-E3.3",cat="solar")
# kapasitas dan ketersediaan
Y("KAPASITAS_FISIK",2,"Kapasitas fisik terpasang","Installed physical capacity","meter, unit alat, atau m²","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.UNIT_FISIK",ue="lf",langkah="OP-E2.4; OP-E3.1",src="Daftar dermaga, alat, dan lapangan")
Y("JAM_OPERASI_HARI",2,"Jam operasi per hari","Operating hours per day","jam/hari","ASUMSI","TARIF",dim="t",masuk=f"{E}.PUTARAN",langkah="OP-E1.5",src="Jadwal sandar harian")
Y("LUAS_PER_UNIT",2,"Luas per satuan kapasitas","Area per capacity unit","m²","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.LUAS_UNIT",langkah="OP-E4.2")
Y("JAM_TURUN_ALAT",2,"Jam alat turun karena perawatan","Equipment downtime hours","jam","ASUMSI","KUANTITAS",dim="t",langkah="OP-E7.1",src="Perintah kerja perawatan")
Y("JAM_HENTI_ALAT",2,"Jam alat berhenti saat operasi","Operating stoppage hours","jam","ASUMSI","KUANTITAS",dim="t",langkah="OP-E3.3",src="Catatan jam berhenti dan sebabnya")
Y("PORSI_HENTI_PELANGGAN",2,"Porsi jam berhenti karena pelanggan","Stoppage share due to customers","%","ASUMSI","TARIF",dim="t",langkah="OP-E3.5")
Y("JAM_HILANG_TERMINAL",2,"Jam hilang karena terminal","Hours lost to terminal causes","jam","RUMUS","KUANTITAS",f"{F}.JAM_HENTI_ALAT[t] * (L1.0.SATU - {F}.PORSI_HENTI_PELANGGAN[t])",dim="t",langkah="OP-E3.5")
Y("KETERSEDIAAN_FISIK",2,"Ketersediaan fisik","Physical availability","%","RUMUS","TARIF",f"L1.0.SATU - ({F}.JAM_TURUN_ALAT[t] + {F}.JAM_HILANG_TERMINAL[t]) / ({E}.HARI_JUAL[t] * {F}.JAM_OPERASI_HARI[t])",dim="t",langkah="OP-E7.3")
Y("KAPASITAS_TUTUP",2,"Kapasitas tidak siap","Capacity not ready","meter, unit alat, atau m²","RUMUS","KUANTITAS",f"{F}.KAPASITAS_FISIK[t] * (L1.0.SATU - {F}.KETERSEDIAAN_FISIK[t])",dim="t",masuk=f"{E}.UNIT_TUTUP",langkah="OP-E7.3; OP-E7.1")
Y("PRODUKTIVITAS_ALAT",3,"Produktivitas alat per jam","Equipment productivity per hour","ton/jam","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=bongkar muat,{ALT}]",langkah="OP-E3.2",src="Tally dan draft survey")
Y("KAP_EFEKTIF_TON",2,"Kapasitas efektif ton","Effective tonnage capacity","ton","RUMUS","KUANTITAS",f"{E}.KAP_BULAN[{ALT}] * {F}.PRODUKTIVITAS_ALAT",ue="cap",langkah="OP-E7.3")
# permintaan dan load factor
Y("JAM_DIMINTA",3,"Permintaan dalam satuan waktu","Requested time units","meter-jam, jam alat, atau m²-hari","ASUMSI","KUANTITAS",dim="t,c",masuk=f"{E}.PERMINTAAN",langkah="OP-E1.2",src="Permohonan sandar dan jadwal alat")
Y("JAM_DITOLAK",3,"Permintaan ditolak karena kapasitas","Requests turned away","meter-jam, jam alat, atau m²-hari","RUMUS","KUANTITAS",f"{E}.DITOLAK[t,c]",dim="t,c",langkah="OP-E1.4")
Y("RASIO_TOLAK",3,"Porsi permintaan tertolak","Turned-away share","%","RUMUS","TARIF",f"{E}.TOLAK_PCT[t]",dim="t",ue="rej",langkah="OP-E1.4")
Y("JAM_TUNGGU_KAPAL",3,"Jam tunggu kapal di luar","Vessel waiting hours","jam","AKTUAL","KUANTITAS",dim="t",langkah="OP-E1.4",src="Log kunjungan kapal")
Y("CEK_ANTREAN",3,"Cek jam tunggu vs permintaan ditolak","Waiting hours vs turned-away check","jam","CEK","MEMO",f"{F}.JAM_TUNGGU_KAPAL[t] - JUMLAH_c({E}.DITOLAK[t,c])",dim="t",langkah="OP-E1.4",cat="Sinyal kapasitas dermaga kurang; selisih ditelusuri ke log")
Y("JAM_DIJADWALKAN",3,"Jam dijadwalkan","Scheduled hours","meter-jam","AKTUAL","KUANTITAS",dim="t",langkah="OP-E1.5",src="Jadwal sandar harian")
Y("CEK_JADWAL",3,"Cek jadwal vs realisasi","Schedule vs actual check","meter-jam","CEK","MEMO",f"{F}.JAM_DIJADWALKAN[t] - JUMLAH_c({E}.TERJUAL[t,c])",dim="t",langkah="OP-E1.5")
Y("LOAD_FACTOR",2,"Faktor muat sumber daya","Resource load factor","%","RUMUS","TARIF",f"{E}.OKUPANSI[t]",dim="t",ue="lf",langkah="OP-E1.5; OP-E2.4")
Y("METER_JAM_TERPAKAI",2,"Meter-jam terpakai","Used capacity time","meter-jam, jam alat, atau m²-hari","RUMUS","KUANTITAS",f"JUMLAH_c({E}.TERJUAL[t,c])",dim="t",langkah="OP-E2.4")
# jasa kapal dan tambat
Y("METER_PER_KAPAL",3,"Meter dermaga per kapal","Berth metres per vessel","meter","ASUMSI","KUANTITAS",langkah="OP-E1.1",src="Permohonan sandar")
Y("GT_PER_METER",3,"GT kapal per meter dermaga","Vessel GT per berth metre","GT/meter","ASUMSI","TARIF",dim="t",langkah="OP-E1.1",src="Permohonan sandar")
Y("JAM_TAMBAT_KUNJUNGAN",3,"Jam tambat per kunjungan","Berth hours per call","jam","ASUMSI","KUANTITAS",langkah="OP-E2.1",src="Catatan waktu kapal")
Y("JAM_ETMAL",3,"Jam per etmal","Hours per etmal","jam","ASUMSI","KUANTITAS",langkah="OP-E2.3")
Y("KUNJUNGAN_PER_METER_JAM",3,"Kunjungan per meter-jam dermaga","Calls per berth metre-hour","kunjungan/meter-jam","RUMUS","TARIF",f"L1.0.SATU / ({F}.JAM_TAMBAT_KUNJUNGAN * {F}.METER_PER_KAPAL)",masuk=f"{E}.INTENSITAS[q=jasa kapal,{DER}]",langkah="OP-E2.2")
Y("TARIF_JASA_KAPAL",3,"Tarif jasa kapal per kunjungan","Vessel service rate per call","Rp/kunjungan","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=jasa kapal,c]",langkah="OP-E2.2",src="Kontrak jasa")
Y("AIR_PER_KUNJUNGAN",5,"Air bersih per kunjungan","Fresh water per call","ton/kunjungan","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=jasa kapal,m=air bersih]",langkah="OP-E2.2",src="Catatan layanan air")
Y("TARIF_TAMBAT",3,"Tarif tambat per GT per etmal","Berthing rate per GT per etmal","Rp/GT-etmal","ASUMSI","TARIF",dim="c",ue="tar",langkah="OP-E2.3",src="Kontrak jasa")
Y("TARIF_DERMAGA",3,"Tarif dermaga per meter-jam","Berth rate per metre-hour","Rp/meter-jam","RUMUS","TARIF",f"{F}.TARIF_TAMBAT[c] * {F}.GT_PER_METER[t] / {F}.JAM_ETMAL",dim="t,c",langkah="OP-E2.3")
Y("GT_ETMAL_LEMBAR",3,"GT-etmal menurut lembar waktu kapal","GT-etmal per vessel time sheet","GT-etmal","AKTUAL","KUANTITAS",dim="c",langkah="OP-E2.3",src="Lembar waktu kapal")
Y("CEK_TAMBAT",3,"Cek pendapatan tambat vs lembar waktu","Berthing revenue vs time sheet check","Rp","CEK","MEMO",f"{E}.PDPT_KOTOR[{DER},c] - {F}.GT_ETMAL_LEMBAR[c] * {F}.TARIF_TAMBAT[c]",dim="c",tie="T1",langkah="OP-E2.3",cat="Nota tanpa lembar waktu atau lembar waktu tanpa nota harus terlihat sebagai selisih")
# bongkar muat
Y("ORANG_PER_REGU",9,"Orang per regu alat","Crew size per equipment","orang","ASUMSI","KUANTITAS",langkah="OP-E3.1",src="Daftar regu")
Y("JAM_MEKANIK_PER_JAM",9,"Jam mekanik per jam alat","Mechanic hours per equipment hour","jam/jam alat","ASUMSI","TARIF",langkah="OP-E7.2",src="Perintah kerja")
Y("JAM_ORANG_ALAT",9,"Jam orang per jam alat","Labour hours per equipment hour","jam/jam alat","RUMUS","TARIF",f"{F}.ORANG_PER_REGU + {F}.JAM_MEKANIK_PER_JAM",masuk=f"{E}.JAM_ORANG_UNIT[{ALT}]",langkah="OP-E3.1; OP-E7.2")
Y("TARIF_BONGKAR_MUAT",3,"Tarif bongkar muat per ton","Handling rate per ton","Rp/ton","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=bongkar muat,c]",langkah="OP-E3.6",src="Kontrak jasa")
Y("TARIF_TKBM",9,"Upah TKBM per ton","Dock labour pay per ton","Rp/ton","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.TARIF_BORONG_Q[q=bongkar muat]",ue="tkbm",langkah="OP-E3.6",src="Perjanjian TKBM")
Y("SOLAR_PER_JAM",6,"Solar per jam alat","Diesel per equipment hour","liter/jam","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.ENERGI_UNIT[{ALT},j=solar]",langkah="OP-E3.3",src="Catatan BBM per alat")
Y("HARGA_SOLAR",6,"Harga solar","Diesel price","Rp/liter","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=solar]",langkah="OP-E3.3",src="Faktur BBM")
Y("BBM_PER_TON",6,"BBM per ton","Fuel cost per ton","Rp/ton","RUMUS","TARIF",f"{F}.SOLAR_PER_JAM / {F}.PRODUKTIVITAS_ALAT * {F}.HARGA_SOLAR",ue="fuel",langkah="OP-E3.3")
Y("SUKU_CADANG_PER_JAM",5,"Suku cadang per jam alat","Spare parts per equipment hour","satuan/jam alat","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_UNIT[{ALT},m=suku cadang alat]",langkah="OP-E7.2",src="Perintah kerja")
Y("HARGA_SUKU_CADANG",5,"Harga suku cadang","Spare part price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=suku cadang alat]",langkah="OP-E7.2",src="Faktur pemasok")
Y("TON_DITANGANI",3,"Ton ditangani","Tonnes handled","ton","RUMUS","KUANTITAS",f"{E}.VOL_LAYANAN_Q[q=bongkar muat]",ue="vol",langkah="OP-E3.6")
Y("BIAYA_PERAWATAN_TON",6,"Perawatan per ton","Maintenance cost per ton","Rp/ton","RUMUS","TARIF",f"{E}.BIAYA_BAHAN_T[{ALT},m=suku cadang alat] / {F}.TON_DITANGANI",ue="mnt",langkah="OP-E7.2")
Y("TON_TALLY",3,"Ton menurut tally","Tonnes per tally","ton","AKTUAL","KUANTITAS",dim="c",langkah="OP-E3.2",src="Tally dan draft survey")
Y("CEK_BONGKAR",3,"Cek ton nota vs tally","Invoice tonnes vs tally check","ton","CEK","MEMO",f"{E}.VOL_LAYANAN[q=bongkar muat,c] - {F}.TON_TALLY[c]",dim="c",tie="T2",langkah="OP-E3.2",cat="Ton di nota sama dengan ton tally atau draft survey")
# gerbang dan penumpukan
Y("TON_PER_TRUK",3,"Ton netto per truk","Net tonnes per truck","ton/truk","ASUMSI","KUANTITAS",langkah="OP-E5.2",src="Tiket timbang")
Y("TRUK_PER_JAM_ALAT",3,"Truk per jam alat","Trucks per equipment hour","truk/jam alat","RUMUS","TARIF",f"{F}.PRODUKTIVITAS_ALAT / {F}.TON_PER_TRUK",masuk=f"{E}.INTENSITAS[q=timbang dan gerbang,{ALT}]",langkah="OP-E5.2")
Y("TARIF_GERBANG",3,"Tarif timbang dan gerbang per truk","Weighbridge and gate rate per truck","Rp/truk","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=timbang dan gerbang,c]",langkah="OP-E5.2",src="Kontrak jasa")
Y("KEPADATAN_TUMPUK",3,"Kepadatan tumpukan","Stacking density","ton/m²","ASUMSI","TARIF",langkah="OP-E4.1",src="Catatan blok lapangan")
Y("DWELL_RATA",3,"Hari tumpuk rata-rata","Average dwell time","hari","ASUMSI","KUANTITAS",ue="dw",langkah="OP-E4.2",src="Kartu lot")
Y("TRUK_PER_M2_HARI",3,"Truk keluar per m²-hari lapangan","Trucks leaving per m²-day","truk/m²-hari","RUMUS","TARIF",f"{F}.KEPADATAN_TUMPUK / ({F}.DWELL_RATA * {F}.TON_PER_TRUK)",masuk=f"{E}.INTENSITAS[q=timbang dan gerbang,{LAP}]",langkah="OP-E5.2; OP-E4.2")
Y("HARI_BEBAS",3,"Masa tumpuk bebas","Free storage days","hari","ASUMSI","KUANTITAS",dim="c",langkah="OP-E4.2",src="Kontrak jasa")
Y("PORSI_HARI_BEBAS",3,"Porsi hari tumpuk bebas","Free-day share","%","RUMUS","TARIF",f"MIN(L1.0.SATU, {F}.HARI_BEBAS[c] / {F}.DWELL_RATA)",dim="c",langkah="OP-E4.2")
Y("PORSI_HARI_LANJUT",3,"Porsi hari tumpuk tarif lanjut","Higher-tier day share","%","ASUMSI","TARIF",dim="c",langkah="OP-E4.2")
Y("TARIF_TUMPUK_DASAR",3,"Tarif tumpuk tahap dasar","Base storage rate","Rp/m²-hari","ASUMSI","TARIF",dim="t,c",langkah="OP-E4.2",src="Kontrak jasa")
Y("TARIF_TUMPUK_LANJUT",3,"Tarif tumpuk tahap lanjut","Higher-tier storage rate","Rp/m²-hari","ASUMSI","TARIF",dim="t,c",langkah="OP-E4.2",src="Kontrak jasa")
Y("TARIF_TUMPUK_EFEKTIF",3,"Tarif tumpuk efektif per hari fisik","Effective storage rate per physical day","Rp/m²-hari","RUMUS","TARIF",f"(L1.0.SATU - {F}.PORSI_HARI_BEBAS[c]) * ((L1.0.SATU - {F}.PORSI_HARI_LANJUT[c]) * {F}.TARIF_TUMPUK_DASAR[t,c] + {F}.PORSI_HARI_LANJUT[c] * {F}.TARIF_TUMPUK_LANJUT[t,c])",dim="t,c",langkah="OP-E4.2",cat="Sel kosong pada tipe selain lapangan tidak menyumbang")
Y("TARIF_EFEKTIF",3,"Tarif efektif per satuan waktu","Effective rate per time unit","Rp/satuan waktu","RUMUS","TARIF",f"{F}.TARIF_DERMAGA[t,c] + {F}.TARIF_TUMPUK_EFEKTIF[t,c]",dim="t,c",masuk=f"{E}.TARIF",ue="tar",langkah="OP-E2.3; OP-E4.2")
Y("TON_MASUK_LAPANGAN",3,"Ton masuk lapangan","Tonnes received into yard","ton","RUMUS","KUANTITAS",f"{E}.TERJUAL[{LAP},c] * {F}.KEPADATAN_TUMPUK / {F}.DWELL_RATA",dim="c",langkah="OP-E4.1")
Y("TON_DITOLAK_LAPANGAN",3,"Ton ditolak lapangan penuh","Tonnes refused for yard capacity","ton","RUMUS","KUANTITAS",f"{E}.DITOLAK[{LAP},c] * {F}.KEPADATAN_TUMPUK / {F}.DWELL_RATA",dim="c",langkah="OP-E4.4")
Y("M2_HARI_LOT",3,"m²-hari menurut lot ditutup","m²-days per closed lot","m²-hari","AKTUAL","KUANTITAS",dim="c",langkah="OP-E5.3",src="Kartu lot")
Y("CEK_TUMPUK",3,"Cek hari tumpuk ditagih vs lot ditutup","Billed stacking days vs closed lots check","m²-hari","CEK","MEMO",f"{E}.TAGIH[{LAP},c] - {F}.M2_HARI_LOT[c]",dim="c",tie="T3",langkah="OP-E5.3",cat="Semua lot ditutup harus punya nota")
Y("DWELL_AKTUAL",3,"Hari tumpuk aktual per lot","Actual dwell per lot","hari","AKTUAL","KUANTITAS",langkah="OP-E5.3",src="Kartu lot")
Y("CEK_DWELL",3,"Cek dwell model vs aktual","Dwell model vs actual check","hari","CEK","MEMO",f"{F}.DWELL_RATA - {F}.DWELL_AKTUAL",langkah="OP-E5.3")
# diskon, klaim, dasar tagihan
Y("DISKON_NOTA",3,"Diskon nota terhadap tarif kontrak","Invoice discount vs contract rate","%","ASUMSI","TARIF",dim="t,c",masuk=f"{E}.DISKON_PCT",langkah="OP-E6.3")
Y("HARI_BELUM_NOTA",3,"Hari layanan selesai belum bernota","Days of service not yet invoiced","hari","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.HARI_BELUM_TAGIH",langkah="OP-E6.4")
Y("KLAIM_SUSUT_PCT",3,"Klaim susut atau kerusakan barang","Cargo shortage or damage claim rate","%","ASUMSI","TARIF",dim="t,c",masuk=f"{E}.KLAIM_PCT",langkah="OP-E4.5",src="Berita acara opname")
Y("SALDO_FISIK_LAPANGAN",3,"Saldo fisik lapangan","Physical yard balance","ton","AKTUAL","KUANTITAS",dim="c",langkah="OP-E4.5",src="Stock opname lapangan")
Y("SALDO_SISTEM_LAPANGAN",3,"Saldo sistem lapangan","System yard balance","ton","AKTUAL","KUANTITAS",dim="c",langkah="OP-E4.5",src="Sistem terminal")
Y("CEK_OPNAME",3,"Cek saldo fisik vs sistem","Physical vs system balance check","ton","CEK","MEMO",f"{F}.SALDO_FISIK_LAPANGAN[c] - {F}.SALDO_SISTEM_LAPANGAN[c]",dim="c",langkah="OP-E4.5",cat="Selisih menjadi klaim")
# lantai reporting jam dermaga
Y("JAM_DERMAGA_NOTA",3,"Meter-jam dermaga menurut nota","Berth metre-hours per invoice","meter-jam","AKTUAL","KUANTITAS",dim="t",langkah="OP-E2.4",src="Nota layanan")
Y("CEK_LOAD_FACTOR",3,"Cek load factor × kapasitas vs jam di nota","Load factor times capacity vs invoice check","meter-jam","CEK","MEMO",f"{E}.OKUPANSI[t] * {E}.KAP_BULAN[t] - {F}.JAM_DERMAGA_NOTA[t]",dim="t",tie="T4",langkah="OP-E1.5; OP-E2.4",cat="Jam dermaga di nota tidak melebihi jam kalender dermaga")
# unit economics
Y("YIELD_PER_TON",3,"Yield per ton","Yield per tonne","Rp/ton","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / {F}.TON_DITANGANI",ue="y",langkah="OP-E6.1")
Y("BIAYA_PER_TON",6,"Biaya per ton","Cost per tonne","Rp/ton","RUMUS","TARIF",f"(JUMLAH_t({E}.HPP_T[t]) + JUMLAH_q({E}.HPP_Q[q])) / {F}.TON_DITANGANI",ue="c",langkah="OP-E3.6")
Y("MARGIN_PER_TON",6,"Margin per ton","Margin per tonne","Rp/ton","RUMUS","TARIF",f"{F}.YIELD_PER_TON - {F}.BIAYA_PER_TON",ue="m",langkah="OP-E3.6")
Y("BIAYA_TETAP_TON",6,"Biaya tetap per ton","Fixed cost per tonne","Rp/ton","RUMUS","TARIF",f"(JUMLAH_t({E}.UPAH_T[t]) + JUMLAH_t({E}.OVH_T[t]) - JUMLAH_t({E}.OVH_VAR_T[t])) / {F}.TON_DITANGANI",ue="fix",langkah="OP-E7.3")
Y("DISKON_PER_TON",3,"Diskon per ton","Discount per tonne","Rp/ton","RUMUS","TARIF",f"JUMLAH_t(JUMLAH_c({E}.DISKON[t,c])) / {F}.TON_DITANGANI",ue="disc",langkah="OP-E6.3")
Y("PDPT_PER_METER_JAM",3,"Pendapatan per meter-jam dermaga tersedia","Revenue per available berth metre-hour","Rp/meter-jam","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / {E}.KAP_BULAN[{DER}]",langkah="OP-E6.4")
Y("SUSUT_PER_TON",6,"Klaim susut per ton","Claim cost per tonne","Rp/ton","RUMUS","TARIF",f"JUMLAH_c({E}.KLAIM[{LAP},c]) / {F}.TON_DITANGANI",langkah="OP-E4.5")
# peta FSLI
Y("F_TAMBAT",15,"Pendapatan jasa tambat","Berthing revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_KOTOR[{DER},c])",fref="F1",langkah="OP-E2.3",fsli="Pendapatan usaha – jasa tambat")
Y("F_BONGKAR",15,"Pendapatan bongkar muat","Handling revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=bongkar muat,c])",fref="F2",langkah="OP-E3.6",fsli="Pendapatan usaha – jasa bongkar muat")
Y("F_TUMPUK",15,"Pendapatan penumpukan","Storage revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_KOTOR[{LAP},c])",fref="F3",langkah="OP-E4.2",fsli="Pendapatan usaha – jasa penumpukan")
Y("F_KAPAL_GERBANG",15,"Pendapatan jasa kapal, timbang, dan gerbang","Vessel, weighbridge, and gate revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=jasa kapal,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=timbang dan gerbang,c])",fref="F4",langkah="OP-E2.2; OP-E5.2",fsli="Pendapatan usaha – jasa kapal, timbang, gerbang")
Y("F_BELUM_TAGIH",15,"Pendapatan masih harus ditagih","Unbilled revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.ASET_KONTRAK[c])",fref="F5",langkah="OP-E6.4",fsli="Pendapatan masih harus ditagih")
Y("F_BBM",15,"Beban pokok bahan bakar alat","Equipment fuel cost","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t({E}.ENERGI_T[t])",fref="F6",langkah="OP-E3.3",fsli="Beban pokok pendapatan – bahan bakar alat")
Y("F_TKBM",15,"Beban pokok upah TKBM dan sewa alat","Dock labour and equipment hire cost","Rp","RUMUS","SUBTOTAL",f"L1.9.UPAH_HARIAN[k=LANGSUNG] * ({E}.VOL_LAYANAN_Q[q=bongkar muat] * {E}.TARIF_BORONG_Q[q=bongkar muat] * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)) / {E}.UPAH_VARIABEL",fref="F7",langkah="OP-E3.6",fsli="Beban pokok pendapatan – upah TKBM, sewa alat",cat="Bagian TKBM dari upah harian dan borongan (L1.9.UPAH_HARIAN) menurut tarif borong per ton; sewa alat belum punya baris tersendiri")
Y("F_PERAWATAN",15,"Beban pokok perawatan dan suku cadang","Maintenance and spares cost","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_PEML_ALAT + JUMLAH_t({E}.BIAYA_BAHAN_T[{ALT},m=suku cadang alat])",fref="F8",langkah="OP-E7.2",fsli="Beban pokok pendapatan – perawatan dan suku cadang")
Y("F_PENY",15,"Beban pokok penyusutan dermaga dan alat","Berth and equipment depreciation","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_PENY",fref="F9",langkah="OP-E7.3",fsli="Beban pokok – penyusutan dermaga dan alat")
Y("F_KLAIM",15,"Beban klaim kehilangan atau kerusakan barang","Cargo loss or damage claims","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t(JUMLAH_c({E}.KLAIM[t,c]))",fref="F10",langkah="OP-E4.5",fsli="Beban klaim kehilangan atau kerusakan barang")

# ======================= LAPIS 3 OPS-48 =======================
T="L3-OPS-48"; F="L3.OPS48"
def Y(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{F}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)
KMR="t=kamar hotel"; RPT="t=ruang pertemuan"
Y("UNIT_TIPE",2,"Anggota sumber daya terjual","Resource members","daftar","DIMENSI","TEKS",dim="t",masuk=f"{E}.UNIT_TIPE",langkah="OP-E1.1",cat="kamar hotel; ruang pertemuan")
Y("KANAL",3,"Anggota kanal","Channel members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="OP-E1.4",cat="kanal langsung; kanal OTA; kanal korporat")
Y("LAYANAN",3,"Anggota layanan tambahan","Ancillary service members","daftar","DIMENSI","TEKS",dim="q",masuk=f"{E}.LAYANAN",langkah="OP-E4.2",cat="restoran; banquet; minibar dan laundry")
Y("BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="OP-E3.2",cat="amenities dan linen; bahan makanan dan minuman; suku cadang perbaikan")
Y("JENIS_ENERGI",6,"Anggota energi","Energy members","daftar","DIMENSI","TEKS",dim="j",masuk=f"{E}.JENIS_ENERGI",langkah="OP-E7.3",cat="listrik; air; gas")
# kapasitas dan out of order
Y("KAMAR_FISIK",2,"Kamar fisik atau ruang pertemuan terpasang","Physical rooms or meeting rooms","unit","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.UNIT_FISIK",ue="ooo",langkah="OP-E7.1",src="Daftar kamar dan ruang")
Y("HARI_OOO",2,"Hari out of order menurut perintah kerja","Out-of-order days per work order","unit-hari","ASUMSI","KUANTITAS",dim="t",langkah="OP-E7.1; OP-E3.3",src="Perintah kerja engineering")
Y("HARI_OOO_FO",2,"Hari out of order menurut front office","Out-of-order days per front office","unit-hari","AKTUAL","KUANTITAS",dim="t",langkah="OP-E7.4",src="Status kamar sistem front office")
Y("KAMAR_TUTUP",2,"Rata-rata kamar tidak tersedia","Average rooms unavailable","unit","RUMUS","KUANTITAS",f"{F}.HARI_OOO[t] / L1.1.HARI_KAL",dim="t",masuk=f"{E}.UNIT_TUTUP",langkah="OP-E7.1")
Y("RASIO_OOO",2,"Porsi kamar-malam out of order","Out-of-order share of room-nights","%","RUMUS","TARIF",f"{F}.HARI_OOO[t] / ({F}.KAMAR_FISIK[t] * L1.1.HARI_KAL)",dim="t",ue="ooo",langkah="OP-E7.1")
Y("CEK_OOO",2,"Cek hari out of order engineering vs front office","Out-of-order days engineering vs front office check","unit-hari","CEK","MEMO",f"{F}.HARI_OOO[t] - {F}.HARI_OOO_FO[t]",dim="t",tie="T4",langkah="OP-E7.4",cat="Kamar tutup di engineering tetapi masih dijual di front office terlihat sebagai selisih")
Y("PUTARAN_JUAL",2,"Malam atau sesi dijual per hari","Nights or sessions sold per day","putaran/hari","ASUMSI","TARIF",dim="t",masuk=f"{E}.PUTARAN",langkah="OP-E4.1",src="Kebijakan penjualan")
# permintaan, tarif, kanal
Y("MALAM_DIMINTA",3,"Malam atau sesi diminta","Nights or sessions requested","unit-waktu","ASUMSI","KUANTITAS",dim="t,c",masuk=f"{E}.PERMINTAAN",langkah="OP-E1.1; OP-E4.1",src="Log reservasi dan permintaan ditolak")
Y("MALAM_DITOLAK",3,"Malam ditolak","Denied nights","unit-waktu","RUMUS","KUANTITAS",f"{E}.DITOLAK[t,c]",dim="t,c",langkah="OP-E1.3")
Y("RASIO_TOLAK",3,"Porsi permintaan tertolak","Denied demand share","%","RUMUS","TARIF",f"{E}.TOLAK_PCT[t]",dim="t",ue="den",langkah="OP-E1.3")
Y("TARIF_BAR",3,"Tarif per unit-waktu per kanal","Rate per unit per channel","Rp/unit-waktu","ASUMSI","TARIF",dim="t,c",masuk=f"{E}.TARIF",ue="adr",langkah="OP-E1.4",src="Rate sheet per kanal")
Y("MALAM_TERJUAL",3,"Malam atau sesi terjual","Nights or sessions sold","unit-waktu","RUMUS","KUANTITAS",f"{E}.TERJUAL[t,c]",dim="t,c",langkah="OP-E2.1; OP-E2.4")
Y("MIX_KANAL",3,"Bauran kanal","Channel mix","%","RUMUS","TARIF",f"{E}.TERJUAL[{KMR},c] / JUMLAH_c({E}.TERJUAL[{KMR},c])",dim="c",ue="mixk",langkah="OP-E1.4")
Y("KAMAR_TERISI_HK",3,"Kamar terisi menurut status housekeeping","Occupied rooms per housekeeping status","unit-waktu","AKTUAL","KUANTITAS",dim="t",langkah="OP-E2.3; OP-E5.1",src="Laporan status kamar housekeeping")
Y("CEK_KAMAR_HK",3,"Cek kamar terjual vs status housekeeping","Rooms sold vs housekeeping status check","unit-waktu","CEK","MEMO",f"JUMLAH_c({E}.TERJUAL[t,c]) - {F}.KAMAR_TERISI_HK[t]",dim="t",tie="T1",langkah="OP-E2.3; OP-E5.1",cat="Kamar terisi tanpa folio atau folio tanpa kamar terisi menjadi selisih")
Y("OKUPANSI_KAMAR",3,"Okupansi menurut model","Occupancy per model","%","RUMUS","TARIF",f"{E}.OKUPANSI[t]",dim="t",ue="occ",langkah="OP-E2.4; OP-E4.1")
Y("ADR_AUDIT",3,"Tarif rata-rata menurut night audit","Average rate per night audit","Rp/unit-waktu","AKTUAL","TARIF",dim="t",langkah="OP-E5.4; OP-E5.5",src="Laporan harian night audit")
Y("CEK_ADR_AUDIT",3,"Cek tarif rata-rata model vs night audit","Model average rate vs night audit check","Rp/unit-waktu","CEK","MEMO",f"{E}.TARIF_NETO[t] - {F}.ADR_AUDIT[t]",dim="t",tie="T2",langkah="OP-E5.4; OP-E5.5",cat="Selisih besar menandakan diskon tidak sah atau posting salah")
Y("DISKON_POSTING",3,"Porsi tarif posting di bawah rate sheet","Posted rate below rate sheet share","%","ASUMSI","TARIF",dim="t,c",masuk=f"{E}.DISKON_PCT",ue="leak",langkah="OP-E5.3",src="Laporan pengecualian night audit")
Y("REVPAR_KAMAR",3,"Pendapatan per kamar tersedia","Revenue per available room","Rp/unit-waktu","RUMUS","TARIF",f"{E}.REVPAR[{KMR}]",ue="rp",langkah="OP-E5.5")
# no-show, uang muka, deposit
Y("NOSHOW_PCT",3,"Porsi malam no-show atau batal terlambat","No-show or late cancellation share","%","ASUMSI","TARIF",dim="c",langkah="OP-E2.5",src="Laporan no-show akhir hari")
Y("NOSHOW_TAGIH_PCT",3,"Porsi no-show yang ditagih","Billed share of no-shows","%","ASUMSI","TARIF",dim="c",langkah="OP-E2.5",src="Kebijakan pembatalan")
Y("NOSHOW_TAGIH",3,"No-show ditagih dari deposit","No-show charged from deposit","Rp","RUMUS","SUBTOTAL",f"{F}.NOSHOW_PCT[c] * {F}.NOSHOW_TAGIH_PCT[c] * JUMLAH_t({E}.PDPT_KOTOR[{KMR},c])",dim="c",masuk=f"{E}.DEPOSIT_POTONG",langkah="OP-E2.5",fsli="Antarmuka")
Y("PORSI_JAMINAN",3,"Porsi tagihan kamar yang dijamin deposit","Share of room billing secured by deposit","%","ASUMSI","TARIF",dim="c",langkah="OP-E1.5",src="Kebijakan jaminan")
Y("JAMINAN_TERIMA",3,"Deposit jaminan diterima","Guarantee deposits received","Rp","RUMUS","SUBTOTAL",f"{F}.PORSI_JAMINAN[c] * JUMLAH_t({E}.PDPT_KOTOR[{KMR},c])",dim="c",masuk=f"{E}.DEPOSIT_TERIMA",langkah="OP-E1.5",fsli="Antarmuka")
Y("JAMINAN_KEMBALI",3,"Deposit dikembalikan atau diterapkan ke folio","Deposits refunded or applied to folio","Rp","RUMUS","SUBTOTAL",f"{F}.JAMINAN_TERIMA[c] - {F}.NOSHOW_TAGIH[c]",dim="c",masuk=f"{E}.DEPOSIT_KEMBALI",langkah="OP-E6.3",fsli="Antarmuka")
Y("PORSI_MUKA",3,"Porsi tagihan dibayar di muka","Share of billing paid in advance","%","ASUMSI","TARIF",dim="c",langkah="OP-E1.5; OP-E4.1",src="Register uang muka")
Y("MUKA_TERIMA",3,"Uang muka tamu diterima","Guest advances received","Rp","RUMUS","SUBTOTAL",f"{F}.PORSI_MUKA[c] * JUMLAH_t({E}.PDPT_KOTOR[t,c])",dim="c",masuk=f"{E}.TERIMA_MUKA",langkah="OP-E1.5; OP-E4.1",fsli="Antarmuka")
Y("MASA_UANG_MUKA",3,"Bulan dari uang muka sampai tamu menginap","Months from advance to stay","bulan","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.MASA_MUKA",langkah="OP-E1.5",src="Register uang muka")
# komisi, pungutan
Y("KOMISI_KANAL",3,"Komisi kanal atas kamar","Channel commission on rooms","Rp","RUMUS","SUBTOTAL","L1.8.KOMISI[c]",dim="c",ue="adr",langkah="OP-E6.4",fsli="Antarmuka",cat="Komisi kanal dibukukan sekali, lewat L1.8.KOMISI (tarif di L1.8.KOMISI_PCT); tidak ada jalur kedua lewat BEBAN_JUAL_LAIN")
Y("ADR_BERSIH",3,"Tarif rata-rata bersih setelah komisi","Net average rate after commission","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_NETO[{KMR},c]) - JUMLAH_c({F}.KOMISI_KANAL[c])) / JUMLAH_c({E}.TERJUAL[{KMR},c])",ue="adr",langkah="OP-E6.4")
Y("TARIF_PB1",3,"Tarif pajak daerah atas jasa hotel","Local hotel tax rate","%","ASUMSI","TARIF",langkah="OP-E5.4",src="Peraturan daerah")
Y("TARIF_SC",3,"Tarif service charge","Service charge rate","%","ASUMSI","TARIF",langkah="OP-E5.4",src="Kebijakan hotel")
Y("PUNGUT_TOTAL",3,"Pajak dan service charge atas pendapatan kena","Tax and service charge on taxable revenue","%","RUMUS","TARIF",f"{F}.TARIF_PB1 + {F}.TARIF_SC",dim="c",masuk=f"{E}.PUNGUT_PCT",langkah="OP-E5.4")
# housekeeping dan biaya kamar
Y("KAMAR_PER_ATTENDANT",9,"Kamar per attendant per shift","Rooms per attendant per shift","unit/shift","ASUMSI","KUANTITAS",dim="t",langkah="OP-E3.1; OP-E3.4",src="Jadwal housekeeping")
Y("JAM_SHIFT",9,"Jam kerja per shift","Hours per shift","jam","ASUMSI","KUANTITAS",langkah="OP-E3.4",src="Jadwal housekeeping")
Y("JAM_ORANG_KAMAR",9,"Jam orang per kamar atau sesi terjual","Labour hours per room or session sold","jam/unit-waktu","RUMUS","TARIF",f"{F}.JAM_SHIFT / {F}.KAMAR_PER_ATTENDANT[t]",dim="t",masuk=f"{E}.JAM_ORANG_UNIT",langkah="OP-E3.4")
Y("AMENITI_KAMAR",5,"Amenities dan linen per kamar terjual","Amenities and linen per room sold","satuan/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_UNIT[{KMR},m=amenities dan linen]",langkah="OP-E3.2",src="Catatan pemakaian housekeeping")
Y("HARGA_AMENITI",5,"Harga amenities dan linen","Amenities and linen price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=amenities dan linen]",langkah="OP-E3.2",src="Faktur pemasok")
Y("KAMAR_SIAP_RUSAK",3,"Kamar rusak dilaporkan ke engineering","Damaged rooms reported to engineering","unit-hari","RUMUS","KUANTITAS",f"{F}.HARI_OOO[t]",dim="t",langkah="OP-E3.3")
Y("CPOR",6,"Biaya kamar per kamar terjual","Cost per occupied room","Rp/unit-waktu","RUMUS","TARIF",f"({E}.BIAYA_BAHAN_T[{KMR},m=amenities dan linen] + {E}.UPAH_T[{KMR}]) / JUMLAH_c({E}.TERJUAL[{KMR},c])",ue="cpor",langkah="OP-E3.2; OP-E3.4")
Y("MINIBAR_PER_KAMAR",3,"Transaksi minibar dan laundry per kamar terjual","Minibar and laundry items per room sold","satuan/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=minibar dan laundry,{KMR}]",langkah="OP-E3.2",src="Folio dan catatan minibar")
Y("TARIF_MINIBAR",3,"Tarif rata-rata minibar dan laundry","Average minibar and laundry rate","Rp/satuan","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=minibar dan laundry,c]",langkah="OP-E3.2",src="Daftar harga")
# F&B dan banquet
Y("COVER_PER_KAMAR",3,"Cover restoran per kamar terjual","Restaurant covers per room sold","cover/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=restoran,{KMR}]",langkah="OP-E4.2",src="Laporan POS")
Y("AVERAGE_CHECK",3,"Average check restoran","Restaurant average check","Rp/cover","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=restoran,c]",langkah="OP-E4.2",src="Laporan POS")
Y("PAX_PER_SESI",3,"Pax banquet per sesi terjual","Banquet pax per session sold","pax/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=banquet,{RPT}]",langkah="OP-E4.1",src="Order acara")
Y("HARGA_PER_PAX",3,"Harga banquet per pax","Banquet price per pax","Rp/pax","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=banquet,c]",langkah="OP-E4.1",src="Penawaran acara")
Y("UTILISASI_RUANG",3,"Utilisasi ruang pertemuan","Meeting room utilisation","%","RUMUS","TARIF",f"{E}.OKUPANSI[{RPT}]",langkah="OP-E4.1")
Y("RESEP_COVER",5,"Bahan makanan dan minuman per cover","Food and beverage materials per cover","satuan/cover","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=restoran,m=bahan makanan dan minuman]",langkah="OP-E4.3",src="Resep standar")
Y("RESEP_PAX",5,"Bahan makanan dan minuman per pax banquet","Materials per banquet pax","satuan/pax","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=banquet,m=bahan makanan dan minuman]",langkah="OP-E4.3",src="Resep standar")
Y("HARGA_BAHAN_FNB",5,"Harga bahan makanan dan minuman","Food and beverage material price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=bahan makanan dan minuman]",langkah="OP-E4.3",src="Faktur pemasok")
Y("BAHAN_TEORITIS",5,"Pemakaian bahan teoritis","Theoretical material usage","satuan","RUMUS","KUANTITAS",f"{E}.PAKAI_LAYANAN[q=restoran,m=bahan makanan dan minuman] + {E}.PAKAI_LAYANAN[q=banquet,m=bahan makanan dan minuman]",langkah="OP-E4.3")
Y("BAHAN_OPNAME",5,"Pemakaian bahan aktual menurut opname","Actual material usage per count","satuan","AKTUAL","KUANTITAS",langkah="OP-E4.4",src="Opname dapur dan bar mingguan")
Y("CEK_FOOD_COST",5,"Cek pemakaian bahan teoritis vs opname","Theoretical vs counted usage check","satuan","CEK","MEMO",f"{F}.BAHAN_TEORITIS - {F}.BAHAN_OPNAME",langkah="OP-E4.4",tie="T3",cat="Selisih menunjukkan waste atau kebocoran")
Y("FOOD_COST_PCT",5,"Food cost menurut model","Food cost per model","%","RUMUS","TARIF",f"({E}.BIAYA_BAHAN_Q[q=restoran,m=bahan makanan dan minuman] + {E}.BIAYA_BAHAN_Q[q=banquet,m=bahan makanan dan minuman]) / (JUMLAH_c({E}.PDPT_LAYANAN[q=restoran,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=banquet,c]))",ue="fb",langkah="OP-E4.3; OP-E4.4")
Y("MARGIN_FNB_KAMAR",6,"Margin F&B per kamar tersedia","F&B margin per available room","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_LAYANAN[q=restoran,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=banquet,c]) - {E}.BIAYA_BAHAN_Q[q=restoran,m=bahan makanan dan minuman] - {E}.BIAYA_BAHAN_Q[q=banquet,m=bahan makanan dan minuman]) / {E}.KAP_BULAN[{KMR}]",ue="fb",langkah="OP-E4.2")
# energi dan perawatan
Y("LISTRIK_KAMAR",6,"Listrik per kamar terjual","Electricity per room sold","kWh/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.ENERGI_UNIT[{KMR},j=listrik]",langkah="OP-E7.3",src="Meter listrik harian")
Y("AIR_KAMAR",6,"Air per kamar terjual","Water per room sold","m³/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.ENERGI_UNIT[{KMR},j=air]",langkah="OP-E7.3",src="Meter air harian")
Y("GAS_KAMAR",6,"Gas per kamar terjual","Gas per room sold","kg/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.ENERGI_UNIT[{KMR},j=gas]",langkah="OP-E7.3",src="Meter gas harian")
Y("HARGA_LISTRIK",6,"Tarif listrik","Electricity price","Rp/kWh","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=listrik]",langkah="OP-E7.3",src="Tagihan utilitas")
Y("HARGA_AIR",6,"Tarif air","Water price","Rp/m³","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=air]",langkah="OP-E7.3",src="Tagihan utilitas")
Y("HARGA_GAS",6,"Harga gas","Gas price","Rp/kg","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=gas]",langkah="OP-E7.3",src="Faktur gas")
Y("SUKU_CADANG_KAMAR",5,"Suku cadang per kamar terjual","Spare parts per room sold","satuan/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_UNIT[{KMR},m=suku cadang perbaikan]",langkah="OP-E7.2",src="Perintah kerja")
Y("HARGA_SUKU_CADANG",5,"Harga suku cadang","Spare part price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=suku cadang perbaikan]",langkah="OP-E7.2",src="Faktur pemasok")
Y("ENERGI_KAMAR_TERSEDIA",6,"Energi per kamar tersedia","Energy per available room","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_t({E}.ENERGI_T[t]) / {E}.KAP_BULAN[{KMR}]",ue="en",langkah="OP-E7.3")
# unit economics
Y("BIAYA_OPS_KAMAR",6,"Biaya operasi per kamar tersedia","Operating cost per available room","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_t({E}.HPP_T[t]) + JUMLAH_q({E}.HPP_Q[q]) + {E}.IDLE + JUMLAH_c({F}.KOMISI_KANAL[c])) / {E}.KAP_BULAN[{KMR}]",ue="c",langkah="OP-E5.5")
Y("LABA_OPS_KAMAR",6,"Laba operasi per kamar tersedia","Operating profit per available room","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / {E}.KAP_BULAN[{KMR}] - {F}.BIAYA_OPS_KAMAR",ue="g",langkah="OP-E5.5")
Y("BIAYA_TETAP_KAMAR",6,"Biaya tetap per kamar tersedia","Fixed cost per available room","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_g({E}.POOL_TETAP[g]) / {E}.KAP_BULAN[{KMR}]",ue="fix",langkah="OP-E7.2")
# peta FSLI
Y("F_KAMAR",15,"Pendapatan kamar","Room revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_NETO[{KMR},c])",fref="F1",langkah="OP-E5.4; OP-E6.1",fsli="Pendapatan usaha – kamar")
Y("F_FNB",15,"Pendapatan makanan, minuman, dan banquet","Food, beverage, and banquet revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=restoran,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=banquet,c]) + JUMLAH_c({E}.PDPT_NETO[{RPT},c])",fref="F2",langkah="OP-E4.2; OP-E6.1",fsli="Pendapatan usaha – makanan dan minuman, banquet")
Y("F_LAIN",15,"Pendapatan lain minibar, laundry, no-show","Other revenue minibar, laundry, no-show","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=minibar dan laundry,c]) + JUMLAH_c({E}.PDPT_DEPOSIT[c])",fref="F3",langkah="OP-E3.2; OP-E2.5",fsli="Pendapatan lain – minibar, laundry, no-show")
Y("F_UANG_MUKA",15,"Uang muka tamu","Guest advances","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_MUKA[c]) + JUMLAH_c({E}.SALDO_DEPOSIT[c])",fref="F4",langkah="OP-E1.5; OP-E4.1",fsli="Uang muka tamu")
Y("F_CITY_LEDGER",15,"Piutang city ledger","City ledger receivables","Rp","RUMUS","SUBTOTAL","L1.14.PIUTANG[c=kanal OTA] + L1.14.PIUTANG[c=kanal korporat]",fref="F5",langkah="OP-E6.4",fsli="Piutang usaha – city ledger")
Y("F_FNB_BEBAN",15,"Beban pokok makanan dan minuman","Food and beverage cost","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI_RP[m=bahan makanan dan minuman]",fref="F6",langkah="OP-E4.4",fsli="Beban pokok – makanan dan minuman")
Y("F_AMENITI_KOMISI",15,"Beban pokok amenities, laundry, komisi","Amenities, laundry, commission cost","Rp","RUMUS","SUBTOTAL",f"{E}.BIAYA_BAHAN_T[{KMR},m=amenities dan linen] + JUMLAH_c({F}.KOMISI_KANAL[c])",fref="F7",langkah="OP-E3.2; OP-E6.4",fsli="Beban pokok – amenities, laundry, komisi kanal")
Y("F_ENERGI_PEML",15,"Beban energi dan pemeliharaan","Energy and maintenance cost","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t({E}.ENERGI_T[t]) + {E}.POOL_PEML_ALAT + {E}.POOL_PEML_BANG + {E}.BIAYA_BAHAN_T[{KMR},m=suku cadang perbaikan]",fref="F8",langkah="OP-E7.2; OP-E7.3",fsli="Beban energi; Beban pemeliharaan")
Y("F_PUNGUT",15,"Utang pajak daerah dan service charge","Local tax and service charge payable","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_PUNGUT[c])",fref="F9",langkah="OP-E5.4",fsli="Utang pajak daerah atas jasa hotel dan service charge")

# ======================= LAPIS 3 OPS-51 =======================
T="L3-OPS-51"; F="L3.OPS51"
def Y(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{F}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)
KRS="t=kursi kelas"; ASR="t=tempat tidur asrama"
Y("UNIT_TIPE",2,"Anggota sumber daya terjual","Resource members","daftar","DIMENSI","TEKS",dim="t",masuk=f"{E}.UNIT_TIPE",langkah="OP-E1.1",cat="kursi kelas; tempat tidur asrama")
Y("KANAL",3,"Anggota kategori siswa","Student category members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="OP-E2.1",cat="siswa reguler; siswa beasiswa")
Y("LAYANAN",3,"Anggota kegiatan berbayar","Paid activity members","daftar","DIMENSI","TEKS",dim="q",masuk=f"{E}.LAYANAN",langkah="OP-E5.1",cat="ekstrakurikuler; katering; buku dan seragam")
Y("BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="OP-E5.3",cat="bahan katering; buku dan seragam")
# kapasitas
Y("ROMBEL_AKTIF",2,"Rombongan belajar berjalan","Existing classes","rombel","ASUMSI","KUANTITAS",langkah="OP-E1.1",src="Data rombel tahun ajaran")
Y("ROMBEL_TAMBAHAN",2,"Rombongan belajar tambahan yang dibuka","Additional classes opened","rombel","ASUMSI","KUANTITAS",langkah="OP-E1.4",src="Keputusan pembukaan rombel")
Y("KURSI_PER_ROMBEL",2,"Kursi per rombongan belajar","Seats per class","kursi/rombel","ASUMSI","KUANTITAS",langkah="OP-E1.1",src="Ketentuan rasio kelas")
Y("KURSI_FISIK",2,"Kursi kelas terpasang","Installed class seats","kursi","RUMUS","KUANTITAS",f"({F}.ROMBEL_AKTIF + {F}.ROMBEL_TAMBAHAN) * {F}.KURSI_PER_ROMBEL",masuk=f"{E}.UNIT_FISIK[{KRS}]",ue="occ",langkah="OP-E1.1; OP-E1.4")
Y("KAMAR_ASRAMA",2,"Kamar asrama","Dormitory rooms","kamar","ASUMSI","KUANTITAS",langkah="OP-E5.1",src="Daftar kamar asrama")
Y("BED_PER_KAMAR",2,"Tempat tidur per kamar asrama","Beds per dormitory room","tempat tidur/kamar","ASUMSI","KUANTITAS",langkah="OP-E5.1",src="Daftar kamar asrama")
Y("BED_ASRAMA",2,"Tempat tidur asrama","Dormitory beds","tempat tidur","RUMUS","KUANTITAS",f"{F}.KAMAR_ASRAMA * {F}.BED_PER_KAMAR",masuk=f"{E}.UNIT_FISIK[{ASR}]",langkah="OP-E5.1")
Y("PUTARAN_BULAN",2,"Satuan waktu bulanan","Monthly time unit","putaran/hari","RUMUS","TARIF",f"L1.0.SATU / {E}.HARI_JUAL[t]",dim="t",masuk=f"{E}.PUTARAN",langkah="OP-E1.2")
# siswa: lanjut, baru, keluar
Y("SISWA_AWAL",3,"Siswa aktif awal tahun ajaran","Students at start of year","siswa","ASUMSI","KUANTITAS",dim="c",langkah="OP-E6.1",src="Sistem akademik")
Y("LULUS_PCT",3,"Porsi siswa lulus","Graduating share","%","ASUMSI","TARIF",dim="c",langkah="OP-E6.1",src="Keputusan kenaikan kelas")
Y("KELUAR_PCT",3,"Porsi siswa mutasi keluar","Withdrawing share","%","ASUMSI","TARIF",dim="c",langkah="OP-E6.2",src="Catatan mutasi dan alasannya")
Y("SISWA_BISA_LANJUT",3,"Siswa yang dapat melanjutkan","Students eligible to continue","siswa","RUMUS","KUANTITAS",f"{F}.SISWA_AWAL[c] * (L1.0.SATU - {F}.LULUS_PCT[c])",dim="c",langkah="OP-E6.1")
Y("SISWA_LANJUT",3,"Siswa lanjut ke tahun berikutnya","Continuing students","siswa","RUMUS","KUANTITAS",f"{F}.SISWA_BISA_LANJUT[c] * (L1.0.SATU - {F}.KELUAR_PCT[c])",dim="c",langkah="OP-E6.2; OP-E6.4")
Y("RETENSI",3,"Retensi siswa","Student retention","%","RUMUS","TARIF",f"{F}.SISWA_LANJUT[c] / {F}.SISWA_BISA_LANJUT[c]",dim="c",ue="ret",langkah="OP-E6.2")
Y("PENDAFTAR",3,"Pendaftar PPDB","Admission applicants","siswa","ASUMSI","KUANTITAS",dim="c",langkah="OP-E2.1",src="Sistem PPDB")
Y("PORSI_LAYAK",3,"Porsi pendaftar layak diterima","Share of applicants accepted","%","ASUMSI","TARIF",dim="c",langkah="OP-E2.2",src="Hasil tes dan wawancara")
Y("KONVERSI",3,"Konversi daftar ulang","Re-registration conversion","%","ASUMSI","TARIF",dim="c",ue="conv",langkah="OP-E2.1",src="Daftar ulang lunas")
Y("SISWA_BARU",3,"Siswa baru aktif","New active students","siswa","RUMUS","KUANTITAS",f"{F}.PENDAFTAR[c] * {F}.PORSI_LAYAK[c] * {F}.KONVERSI[c]",dim="c",langkah="OP-E2.1; OP-E2.6")
Y("SISWA_DIMINTA",3,"Siswa diminta menurut kapasitas","Students demanded","siswa","RUMUS","KUANTITAS",f"{F}.SISWA_LANJUT[c] + {F}.SISWA_BARU[c]",dim="c",masuk=f"{E}.PERMINTAAN[{KRS},c]",langkah="OP-E1.1; OP-E6.4")
Y("DITOLAK_KAPASITAS",3,"Pendaftar layak ditolak karena kuota","Qualified applicants turned away","siswa","RUMUS","KUANTITAS",f"{E}.DITOLAK[{KRS},c]",dim="c",langkah="OP-E2.4")
Y("RASIO_TOLAK",3,"Porsi ditolak karena kapasitas","Turned-away share","%","RUMUS","TARIF",f"{E}.TOLAK_PCT[{KRS}]",ue="rej",langkah="OP-E2.4")
Y("KUOTA_PPDB",3,"Kuota PPDB menurut keputusan resmi","Official admission quota","siswa","AKTUAL","KUANTITAS",langkah="OP-E1.5",src="Surat keputusan daya tampung")
Y("CEK_KUOTA",3,"Cek kuota model vs keputusan resmi","Model quota vs official quota check","siswa","CEK","MEMO",f"({E}.UNIT_TERSEDIA[{KRS}] - JUMLAH_c({F}.SISWA_LANJUT[c])) - {F}.KUOTA_PPDB",tie="T2",langkah="OP-E1.5; OP-E6.4",cat="Kursi kosong awal sama dengan kuota yang diterbitkan")
Y("SISWA_SISTEM",3,"Siswa aktif menurut sistem akademik","Active students per academic system","siswa","AKTUAL","KUANTITAS",langkah="OP-E3.1; OP-E2.6",src="Sistem akademik")
Y("CEK_SISWA",3,"Cek siswa ditagih vs sistem akademik","Billed vs enrolled students check","siswa","CEK","MEMO",f"JUMLAH_c({E}.TERJUAL[{KRS},c]) - {F}.SISWA_SISTEM",tie="T1",langkah="OP-E3.1; OP-E2.6",cat="Siswa aktif tanpa tagihan atau tagihan tanpa siswa aktif menjadi selisih")
Y("OKUPANSI_KURSI",3,"Okupansi kursi","Seat occupancy","%","RUMUS","TARIF",f"{E}.OKUPANSI[{KRS}]",ue="occ",langkah="OP-E2.6")
Y("OKUPANSI_ASRAMA",3,"Okupansi asrama","Dormitory occupancy","%","RUMUS","TARIF",f"{E}.OKUPANSI[{ASR}]",langkah="OP-E5.1")
# tarif, SPP, uang pangkal
Y("TARIF_SPP",3,"SPP per siswa per bulan","Tuition per student per month","Rp/unit-waktu","ASUMSI","TARIF",dim="c",langkah="OP-E1.2",src="Surat keputusan tarif")
Y("UANG_PANGKAL",3,"Uang pangkal per siswa baru","Entry fee per new student","Rp/siswa","ASUMSI","TARIF",dim="c",langkah="OP-E1.2; OP-E2.5",src="Surat keputusan tarif")
Y("TAHUN_STUDI",3,"Tahun studi jenjang","Years of study","tahun","ASUMSI","KUANTITAS",langkah="OP-E2.5",src="Kebijakan pengakuan")
Y("UP_BULAN",3,"Uang pangkal per siswa per bulan","Entry fee per student per month","Rp/unit-waktu","RUMUS","TARIF",f"{F}.UANG_PANGKAL[c] / ({F}.TAHUN_STUDI * L1.0.BULAN_PER_TAHUN)",dim="c",ue="up",langkah="OP-E2.5; OP-E6.3")
Y("TARIF_EFEKTIF",3,"Tarif efektif per kursi per bulan","Effective rate per seat per month","Rp/unit-waktu","RUMUS","TARIF",f"{F}.TARIF_SPP[c] + {F}.UP_BULAN[c]",dim="c",masuk=f"{E}.TARIF[{KRS},c]",langkah="OP-E1.2")
Y("POTONGAN_PCT",3,"Potongan saudara dan beasiswa","Sibling and scholarship discount","%","ASUMSI","TARIF",dim="c",masuk=f"{E}.DISKON_PCT[{KRS},c]",langkah="OP-E3.1",src="Daftar penerima potongan")
Y("TARIF_ASRAMA",3,"Biaya asrama per tempat tidur per bulan","Dormitory fee per bed per month","Rp/unit-waktu","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF[{ASR},c]",langkah="OP-E5.1",src="Surat keputusan tarif")
Y("PENGHUNI_ASRAMA",3,"Penghuni asrama","Dormitory residents","siswa","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.PERMINTAAN[{ASR},c]",langkah="OP-E5.1",src="Daftar penghuni")
Y("SPP_BRUTO",3,"SPP bruto","Gross tuition","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.TAGIH[{KRS},c] * {F}.TARIF_SPP[c])",langkah="OP-E3.1",fsli="Antarmuka")
Y("SPP_EFEKTIF",3,"SPP efektif per siswa","Effective tuition per student","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[{KRS},c] * {F}.TARIF_SPP[c] / {F}.TARIF_EFEKTIF[c]) / JUMLAH_c({E}.TERJUAL[{KRS},c])",ue="spp",langkah="OP-E3.5")
Y("UANG_PANGKAL_TERIMA",3,"Uang pangkal diterima dari siswa baru","Entry fees received","Rp","RUMUS","SUBTOTAL",f"{F}.UANG_PANGKAL[c] * {F}.SISWA_BARU[c]",dim="c",masuk=f"{E}.TERIMA_MUKA",langkah="OP-E2.5",fsli="Antarmuka")
Y("MASA_PANGKAL",3,"Bulan pengakuan uang pangkal","Months of entry fee recognition","bulan","RUMUS","KUANTITAS",f"{F}.TAHUN_STUDI * L1.0.BULAN_PER_TAHUN",masuk=f"{E}.MASA_MUKA",dim="c",langkah="OP-E6.3")
# piutang
Y("SISWA_LUNAS",3,"Siswa dengan SPP lunas","Students fully paid","siswa","AKTUAL","KUANTITAS",langkah="OP-E3.2",src="Rekonsiliasi virtual account")
Y("SISWA_MENUNGGAK",3,"Siswa menunggak lebih dari batas","Students in long arrears","siswa","AKTUAL","KUANTITAS",langkah="OP-E3.4",src="Daftar umur piutang SPP")
Y("CEK_LUNAS",3,"Cek siswa aktif = lunas + menunggak","Active = paid + arrears check","siswa","CEK","MEMO",f"JUMLAH_c({E}.TERJUAL[{KRS},c]) - {F}.SISWA_LUNAS - {F}.SISWA_MENUNGGAK",langkah="OP-E3.2; OP-E3.4")
Y("PORSI_MENUNGGAK",3,"Porsi siswa menunggak","Arrears share of students","%","RUMUS","TARIF",f"{F}.SISWA_MENUNGGAK / JUMLAH_c({E}.TERJUAL[{KRS},c])",langkah="OP-E3.4",cat="Dasar usulan penghapusan dan cadangan di lapis umum")
# guru
Y("JAM_PELAJARAN_ROMBEL",9,"Jam pelajaran per rombel per bulan","Lesson hours per class per month","jam/rombel-bulan","ASUMSI","KUANTITAS",langkah="OP-E4.1",src="Struktur kurikulum dan jadwal")
Y("JAM_GURU_BUTUH",9,"Jam guru dibutuhkan","Teacher hours needed","jam","RUMUS","KUANTITAS",f"({F}.ROMBEL_AKTIF + {F}.ROMBEL_TAMBAHAN) * {F}.JAM_PELAJARAN_ROMBEL",langkah="OP-E4.1")
Y("JAM_ORANG_SISWA",9,"Jam guru per kursi per bulan","Teacher hours per seat per month","jam/unit-waktu","RUMUS","TARIF",f"{F}.JAM_PELAJARAN_ROMBEL / {F}.KURSI_PER_ROMBEL",masuk=f"{E}.JAM_ORANG_UNIT[{KRS}]",langkah="OP-E4.1")
Y("JAM_MENGAJAR_CATAT",9,"Jam mengajar tercatat","Recorded teaching hours","jam","AKTUAL","KUANTITAS",langkah="OP-E4.2",src="Presensi guru per jam pelajaran")
Y("CEK_JAM_GURU",9,"Cek jam guru dibutuhkan vs tercatat","Required vs recorded teaching hours check","jam","CEK","MEMO",f"{F}.JAM_GURU_BUTUH - {F}.JAM_MENGAJAR_CATAT",tie="T3",langkah="OP-E4.1; OP-E4.2",cat="Selisih berarti jam kosong atau jam pengganti tidak tercatat")
Y("JAM_LEBIH",9,"Jam lebih dan pengganti per rombel","Overtime and substitute hours per class","jam/rombel-bulan","ASUMSI","KUANTITAS",sifat="VAR",langkah="OP-E4.3",src="Presensi guru")
Y("HONOR_JAM",9,"Honor per jam lebih","Overtime pay per hour","Rp/jam","ASUMSI","TARIF",sifat="VAR",langkah="OP-E4.3",src="Keputusan honor")
Y("HONOR_PER_KURSI",9,"Honor jam lebih per kursi per bulan","Overtime pay per seat per month","Rp/unit-waktu","RUMUS","TARIF",f"{F}.JAM_LEBIH * {F}.HONOR_JAM / {F}.KURSI_PER_ROMBEL",masuk=f"{E}.TARIF_BORONG[{KRS}]",langkah="OP-E4.3")
Y("GURU_FTE",9,"Guru setara penuh waktu","Full-time equivalent teachers","orang","RUMUS","KUANTITAS","L1.9.HC[k=LANGSUNG]",langkah="OP-E4.4")
Y("SISWA_PER_GURU",9,"Siswa per guru","Students per teacher","siswa/orang","RUMUS","TARIF",f"JUMLAH_c({E}.TERJUAL[{KRS},c]) / {F}.GURU_FTE",ue="ratio",langkah="OP-E4.4")
Y("BIAYA_GURU_KURSI",9,"Biaya guru per kursi","Teacher cost per seat","Rp/unit-waktu","RUMUS","TARIF",f"({E}.UPAH_T[{KRS}] + JUMLAH_c({E}.TERJUAL[{KRS},c]) * {F}.HONOR_PER_KURSI) / {E}.UNIT_TERSEDIA[{KRS}]",ue="tch",langkah="OP-E4.3; OP-E4.4")
# kegiatan
Y("PARTISIPASI_EKSTRA",3,"Peserta ekstrakurikuler per siswa","Extracurricular participants per student","peserta/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=ekstrakurikuler,{KRS}]",langkah="OP-E5.1",src="Pendaftaran kegiatan")
Y("PARTISIPASI_KATERING",3,"Peserta katering per siswa","Catering participants per student","peserta/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=katering,{KRS}]",langkah="OP-E5.1",src="Pendaftaran kegiatan")
Y("PEMBELIAN_BUKU",3,"Paket buku dan seragam per siswa","Book and uniform sets per student","paket/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=buku dan seragam,{KRS}]",langkah="OP-E5.1",src="Pemesanan koperasi")
Y("TARIF_EKSTRA",3,"Biaya ekstrakurikuler per peserta","Extracurricular fee per participant","Rp/peserta","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=ekstrakurikuler,c]",langkah="OP-E5.2",src="Surat keputusan tarif")
Y("TARIF_KATERING",3,"Biaya katering per peserta","Catering fee per participant","Rp/peserta","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=katering,c]",langkah="OP-E5.2",src="Surat keputusan tarif")
Y("TARIF_BUKU",3,"Harga paket buku dan seragam","Book and uniform set price","Rp/paket","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=buku dan seragam,c]",langkah="OP-E5.2",src="Daftar harga koperasi")
Y("PELATIH_PER_PESERTA",9,"Honor pelatih luar per peserta","External coach pay per participant","Rp/peserta","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.TARIF_BORONG_Q[q=ekstrakurikuler]",langkah="OP-E5.3",src="Perjanjian pelatih")
Y("BAHAN_PER_PORSI",5,"Bahan katering per peserta","Catering materials per participant","satuan/peserta","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=katering,m=bahan katering]",langkah="OP-E5.3",src="Resep katering")
Y("HARGA_BAHAN_KATERING",5,"Harga bahan katering","Catering material price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=bahan katering]",langkah="OP-E5.3",src="Faktur pemasok")
Y("BUKU_PER_PAKET",5,"Isi paket per set","Items per set","satuan/paket","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=buku dan seragam,m=buku dan seragam]",langkah="OP-E5.3",src="Daftar paket")
Y("HARGA_BUKU",5,"Harga beli buku dan seragam","Book and uniform cost","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=buku dan seragam]",langkah="OP-E5.3",src="Faktur penerbit dan penjahit")
Y("MARGIN_KEGIATAN",3,"Margin kegiatan per siswa","Activity margin per student","Rp/siswa","RUMUS","TARIF",f"(JUMLAH_q(JUMLAH_c({E}.PDPT_LAYANAN[q,c])) - JUMLAH_q({E}.HPP_Q[q])) / JUMLAH_c({E}.TERJUAL[{KRS},c])",ue="ex",langkah="OP-E5.4")
# unit economics
Y("PDPT_PER_KURSI",3,"Pendapatan per kursi tersedia","Revenue per available seat","Rp/unit-waktu","RUMUS","TARIF",f"{E}.REVPAR[{KRS}]",ue="rev",langkah="OP-E3.1")
Y("PDPT_PER_SISWA",3,"Pendapatan per siswa per tahun","Revenue per student per year","Rp/siswa","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / JUMLAH_c({E}.TERJUAL[{KRS},c]) * L1.0.BULAN_PER_TAHUN",ue="ps",langkah="OP-E3.5")
Y("BIAYA_PER_KURSI",6,"Biaya per kursi tersedia","Cost per available seat","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_t({E}.HPP_T[t]) + JUMLAH_q({E}.HPP_Q[q]) + {E}.IDLE) / JUMLAH_t({E}.UNIT_TERSEDIA[t])",ue="cost",langkah="OP-E4.4")
Y("MARGIN_KURSI_TAHUN",3,"Margin per kursi tersedia per tahun","Margin per available seat per year","Rp/kursi-tahun","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / JUMLAH_t({E}.UNIT_TERSEDIA[t]) - {F}.BIAYA_PER_KURSI) * L1.0.BULAN_PER_TAHUN",ue="m",langkah="OP-E4.4")
Y("PENYUSUTAN_KURSI",6,"Penyusutan gedung per kursi","Building depreciation per seat","Rp/unit-waktu","RUMUS","TARIF",f"{E}.POOL_PENY / JUMLAH_t({E}.UNIT_TERSEDIA[t])",ue="dep",langkah="OP-E1.1")
# peta FSLI
Y("F_SPP",15,"Pendapatan SPP","Tuition revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_NETO[{KRS},c] * {F}.TARIF_SPP[c] / {F}.TARIF_EFEKTIF[c])",fref="F1",langkah="OP-E3.1",fsli="Pendapatan usaha – SPP")
Y("F_PANGKAL",15,"Pendapatan uang pangkal diakui","Entry fee revenue recognised","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.DIAKUI_MUKA[c])",fref="F2",langkah="OP-E6.3",fsli="Pendapatan usaha – uang pangkal")
Y("F_KEGIATAN",15,"Pendapatan kegiatan, katering, asrama, buku, seragam","Activity, catering, dormitory, book, uniform revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_q(JUMLAH_c({E}.PDPT_LAYANAN[q,c])) + JUMLAH_c({E}.PDPT_NETO[{ASR},c])",fref="F3",langkah="OP-E5.2",fsli="Pendapatan usaha – kegiatan, katering, asrama, buku dan seragam")
Y("F_GURU",15,"Beban gaji dan honor guru","Teacher salary and honorarium cost","Rp","RUMUS","SUBTOTAL",f"{E}.UPAH_T[{KRS}] + JUMLAH_c({E}.TERJUAL[{KRS},c]) * {F}.HONOR_PER_KURSI",fref="F4",langkah="OP-E4.3",fsli="Beban pokok pendapatan – gaji dan honor guru")
Y("F_BEBAN_KEGIATAN",15,"Beban kegiatan dan katering","Activity and catering cost","Rp","RUMUS","SUBTOTAL",f"JUMLAH_q(JUMLAH_m({E}.BIAYA_BAHAN_Q[q,m])) + {E}.VOL_LAYANAN_Q[q=ekstrakurikuler] * {E}.TARIF_BORONG_Q[q=ekstrakurikuler]",fref="F5",langkah="OP-E5.3",fsli="Beban pokok pendapatan – kegiatan dan katering")
Y("F_MUKA_PANGKAL",15,"Uang pangkal diterima di muka","Entry fees received in advance","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_MUKA[c])",fref="F6",langkah="OP-E2.5",fsli="Pendapatan diterima di muka – uang pangkal")
Y("F_PIUTANG_SPP",15,"Piutang SPP","Tuition receivables","Rp","RUMUS","SUBTOTAL","JUMLAH_c(L1.14.PIUTANG[c])",fref="F7",langkah="OP-E3.4",fsli="Piutang SPP dan cadangan kerugian piutang")
Y("F_GEDUNG",15,"Penyusutan gedung dan ruang kelas","Building and classroom depreciation","Rp","RUMUS","SUBTOTAL","JUMLAH_a(L1.11.NILAI_BUKU[a])",fref="F8",langkah="OP-E1.1",fsli="Aset tetap – gedung dan ruang kelas")

# ======================= LAPIS 3 OPS-55 =======================
T="L3-OPS-55"; F="L3.OPS55"
def Y(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{F}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)
PGJ="t=kuota pengunjung"; VEN="t=slot venue"
FNB="m=bahan makanan minuman"; MER="m=stok merchandise"; KIM="m=bahan kimia kolam"
Y("UNIT_TIPE",2,"Anggota sumber daya terjual","Resource members","daftar","DIMENSI","TEKS",dim="t",masuk=f"{E}.UNIT_TIPE",langkah="OP-E1.1",cat="kuota pengunjung; slot venue")
Y("KANAL",3,"Anggota kanal tiket","Ticket channel members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="OP-E2.1",cat="kanal loket; kanal online; kanal agen")
Y("LAYANAN",3,"Anggota belanja pengunjung","Visitor spend members","daftar","DIMENSI","TEKS",dim="q",masuk=f"{E}.LAYANAN",langkah="OP-E4.1",cat="makanan dan minuman; merchandise; wahana berbayar")
Y("BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="OP-E4.2",cat="bahan makanan minuman; stok merchandise; bahan kimia kolam")
Y("JENIS_ENERGI",6,"Anggota energi","Energy members","daftar","DIMENSI","TEKS",dim="j",masuk=f"{E}.JENIS_ENERGI",langkah="OP-E6.2",cat="listrik; air")
# kapasitas dan kalender
Y("KAP_HARIAN",2,"Kapasitas pengunjung aman per hari","Safe daily visitor capacity","orang","ASUMSI","KUANTITAS",masuk=f"{E}.UNIT_FISIK[{PGJ}]",ue="occ",langkah="OP-E1.1",src="Izin operasi dan studi antrean")
Y("SLOT_HARIAN",2,"Slot venue per hari","Venue slots per day","slot","ASUMSI","KUANTITAS",masuk=f"{E}.UNIT_FISIK[{VEN}]",langkah="OP-E2.4",src="Kalender venue")
Y("HARI_TUTUP_OPS",2,"Hari tutup menurut kalender","Closed days per calendar","hari","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.HARI_TUTUP",langkah="OP-E1.3",src="Kalender operasi")
Y("PUTARAN_HARI",2,"Putaran jual per hari","Sales cycles per day","putaran/hari","ASUMSI","TARIF",dim="t",masuk=f"{E}.PUTARAN",langkah="OP-E1.1",src="Kebijakan penjualan")
Y("KAP_WAHANA_JAM",2,"Kapasitas wahana per jam","Ride capacity per hour","orang/jam","ASUMSI","TARIF",langkah="OP-E1.1",src="Spesifikasi wahana")
Y("SIKLUS_JAM",2,"Siklus wahana per jam","Ride cycles per hour","siklus/jam","ASUMSI","TARIF",langkah="OP-E3.2",src="Catatan operator wahana")
Y("PENUMPANG_SIKLUS",2,"Penumpang per siklus","Passengers per cycle","orang/siklus","ASUMSI","TARIF",langkah="OP-E3.2",src="Catatan operator wahana")
Y("JAM_OPERASI_WAHANA",2,"Jam operasi wahana per hari","Ride operating hours per day","jam/hari","ASUMSI","KUANTITAS",langkah="OP-E3.2",src="Jadwal operasi")
Y("THROUGHPUT_WAHANA",2,"Throughput wahana per hari","Ride throughput per day","orang/hari","RUMUS","KUANTITAS",f"{F}.SIKLUS_JAM * {F}.PENUMPANG_SIKLUS * {F}.JAM_OPERASI_WAHANA",langkah="OP-E3.2")
Y("CEK_KAP_WAHANA",2,"Cek kapasitas harian tidak melebihi kemampuan wahana","Daily capacity within ride capability check","orang/hari","CEK","MEMO",f"MIN(L1.0.NOL, MIN({F}.THROUGHPUT_WAHANA, {F}.KAP_WAHANA_JAM * {F}.JAM_OPERASI_WAHANA) - {F}.KAP_HARIAN)",tie="T2",langkah="OP-E1.1; OP-E3.2",cat="Kapasitas harian ditetapkan dari izin dan antrean, tidak boleh melampaui kemampuan wahana")
# permintaan, harga, kanal
Y("PENGUNJUNG_DIMINTA",3,"Pengunjung diminta per kanal","Visitors requested by channel","orang-hari","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.PERMINTAAN[{PGJ},c]",langkah="OP-E2.1",src="Penjualan tiket per kanal")
Y("SLOT_DIMINTA",3,"Slot venue diminta","Venue slots requested","slot-hari","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.PERMINTAAN[{VEN},c]",langkah="OP-E2.4",src="Buku pemesanan venue")
Y("HARGA_TIKET",3,"Harga tiket dasar per kanal","Base ticket price by channel","Rp/unit-waktu","ASUMSI","TARIF",dim="c",langkah="OP-E1.2",src="Daftar harga")
Y("PREMI_MUSIM",3,"Porsi harga musim ramai","Peak season premium","%","ASUMSI","TARIF",dim="c",langkah="OP-E1.2",src="Kalender harga musiman")
Y("HARGA_EFEKTIF",3,"Harga tiket efektif per pengunjung","Effective ticket price","Rp/unit-waktu","RUMUS","TARIF",f"{F}.HARGA_TIKET[c] * (L1.0.SATU + {F}.PREMI_MUSIM[c])",dim="c",masuk=f"{E}.TARIF[{PGJ},c]",langkah="OP-E1.2")
Y("DISKON_PAKET",3,"Diskon paket rombongan dan terusan","Group and pass discount","%","ASUMSI","TARIF",dim="c",masuk=f"{E}.DISKON_PCT[{PGJ},c]",langkah="OP-E1.2",src="Kebijakan paket")
Y("TARIF_VENUE",3,"Tarif sewa venue per slot","Venue rental per slot","Rp/unit-waktu","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF[{VEN},c]",langkah="OP-E2.4",src="Kontrak sewa venue")
Y("PENGUNJUNG_DITOLAK",3,"Permintaan ditolak karena kapasitas","Demand turned away at capacity","orang-hari","RUMUS","KUANTITAS",f"{E}.DITOLAK[{PGJ},c]",dim="c",langkah="OP-E2.3")
Y("SLOT_DITOLAK",3,"Slot venue ditolak","Venue slots turned away","slot-hari","RUMUS","KUANTITAS",f"{E}.DITOLAK[{VEN},c]",dim="c",langkah="OP-E2.3")
Y("RASIO_TOLAK",3,"Porsi permintaan ditolak","Turned-away share","%","RUMUS","TARIF",f"{E}.TOLAK_PCT[{PGJ}]",ue="rej",langkah="OP-E2.3")
Y("OKUPANSI_HARIAN",3,"Okupansi harian","Daily occupancy","%","RUMUS","TARIF",f"{E}.OKUPANSI[{PGJ}]",ue="occ",langkah="OP-E3.1")
Y("OKUPANSI_VENUE",3,"Okupansi slot venue","Venue slot occupancy","%","RUMUS","TARIF",f"{E}.OKUPANSI[{VEN}]",langkah="OP-E2.4")
Y("PENGUNJUNG_HARI",3,"Pengunjung per hari buka","Visitors per open day","orang/hari","RUMUS","TARIF",f"JUMLAH_c({E}.TERJUAL[{PGJ},c]) / {E}.HARI_JUAL[{PGJ}]",ue="vis",langkah="OP-E3.1")
Y("PENGUNJUNG_GERBANG",3,"Pengunjung menurut pemindaian gerbang","Visitors per gate scan","orang-hari","AKTUAL","KUANTITAS",langkah="OP-E3.5; OP-E5.2",src="Rekap pengunjung per jam dan per pintu")
Y("CEK_GERBANG",3,"Cek tiket terjual vs pengunjung terpindai","Tickets sold vs scanned visitors check","orang-hari","CEK","MEMO",f"JUMLAH_c({E}.TERJUAL[{PGJ},c]) - {F}.PENGUNJUNG_GERBANG",tie="T1",langkah="OP-E5.2; OP-E3.5",cat="Selisih tiket dan gerbang diselidiki bersama petugas gerbang")
# komisi, uang muka, no-show, kompensasi
Y("KOMISI_AGEN",3,"Komisi agen","Agent commission","Rp","RUMUS","SUBTOTAL","L1.8.KOMISI[c]",dim="c",langkah="OP-E2.5",fsli="Antarmuka",cat="Komisi agen dibukukan sekali, lewat L1.8.KOMISI (tarif di L1.8.KOMISI_PCT); tidak ada jalur kedua lewat BEBAN_JUAL_LAIN")
Y("TIKET_NETO",3,"Harga tiket neto setelah komisi","Net ticket price after commission","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_NETO[{PGJ},c]) - JUMLAH_c({F}.KOMISI_AGEN[c])) / JUMLAH_c({E}.TERJUAL[{PGJ},c])",ue="tix",langkah="OP-E2.5")
Y("PORSI_MUKA",3,"Porsi penjualan dibayar di muka","Share of sales paid in advance","%","ASUMSI","TARIF",dim="c",langkah="OP-E2.4",src="Register tiket online dan uang muka venue")
Y("MUKA_TERIMA",3,"Penerimaan di muka tiket online dan venue","Advance receipts online tickets and venues","Rp","RUMUS","SUBTOTAL",f"{F}.PORSI_MUKA[c] * JUMLAH_t({E}.PDPT_KOTOR[t,c])",dim="c",masuk=f"{E}.TERIMA_MUKA",langkah="OP-E2.4",fsli="Antarmuka")
Y("MASA_TIKET_MUKA",3,"Bulan dari pembelian sampai kunjungan","Months from purchase to visit","bulan","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.MASA_MUKA",langkah="OP-E2.4",src="Register tiket online")
Y("AKUI_TIKET_ONLINE",3,"Tiket online diakui saat dikunjungi","Online tickets recognised on visit","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.DIAKUI_MUKA[c])",langkah="OP-E5.5",fsli="Antarmuka")
Y("NOSHOW_PCT",3,"Porsi tiket online tidak dipakai","Unused online ticket share","%","ASUMSI","TARIF",dim="c",langkah="OP-E3.1",src="Pemindaian tiket")
Y("TIKET_HANGUS",3,"Tiket online hangus diakui pendapatan","Expired online tickets recognised","Rp","RUMUS","SUBTOTAL",f"{F}.NOSHOW_PCT[c] * JUMLAH_t({E}.PDPT_KOTOR[{PGJ},c])",dim="c",masuk=f"{E}.DEPOSIT_POTONG",langkah="OP-E3.1",fsli="Antarmuka")
Y("TIKET_HANGUS_TERIMA",3,"Penerimaan tiket yang kemudian hangus","Receipts of tickets that later expire","Rp","RUMUS","SUBTOTAL",f"{F}.TIKET_HANGUS[c]",dim="c",masuk=f"{E}.DEPOSIT_TERIMA",langkah="OP-E3.1",fsli="Antarmuka")
Y("JAM_HENTI_WAHANA",3,"Jam henti wahana","Ride stoppage hours","jam","ASUMSI","KUANTITAS",langkah="OP-E3.4",src="Catatan henti wahana")
Y("KOMPENSASI_PCT",3,"Porsi tiket dikompensasi saat wahana berhenti","Ticket share compensated during stoppage","%","ASUMSI","TARIF",dim="c",langkah="OP-E3.4",src="Catatan kompensasi pengunjung")
Y("RASIO_HENTI",3,"Porsi jam operasi wahana yang berhenti","Ride stoppage share","%","RUMUS","TARIF",f"{F}.JAM_HENTI_WAHANA / ({F}.JAM_OPERASI_WAHANA * {E}.HARI_JUAL[{PGJ}])",langkah="OP-E3.4")
Y("KLAIM_HENTI",3,"Porsi pendapatan tiket dikompensasi","Compensated ticket revenue share","%","RUMUS","TARIF",f"{F}.KOMPENSASI_PCT[c] * {F}.RASIO_HENTI",dim="c",masuk=f"{E}.KLAIM_PCT[{PGJ},c]",langkah="OP-E3.4")
# belanja, bahan, stok
Y("BELANJA_FNB",3,"Transaksi makanan dan minuman per pengunjung","F&B transactions per visitor","transaksi/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=makanan dan minuman,{PGJ}]",langkah="OP-E4.1",src="POS dan kartu cashless")
Y("BELANJA_MERCH",3,"Transaksi merchandise per pengunjung","Merchandise transactions per visitor","transaksi/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=merchandise,{PGJ}]",langkah="OP-E4.1",src="POS dan kartu cashless")
Y("BELANJA_WAHANA",3,"Wahana berbayar per pengunjung","Paid rides per visitor","transaksi/unit-waktu","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=wahana berbayar,{PGJ}]",langkah="OP-E4.1",src="POS dan kartu cashless")
Y("CHECK_FNB",3,"Nilai rata-rata transaksi makanan dan minuman","Average F&B ticket","Rp/transaksi","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=makanan dan minuman,c]",langkah="OP-E4.1",src="POS")
Y("CHECK_MERCH",3,"Nilai rata-rata transaksi merchandise","Average merchandise ticket","Rp/transaksi","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=merchandise,c]",langkah="OP-E4.1",src="POS")
Y("TARIF_WAHANA_TAMBAHAN",3,"Harga wahana berbayar","Paid ride price","Rp/transaksi","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=wahana berbayar,c]",langkah="OP-E4.1",src="Daftar harga")
Y("RESEP_FNB",5,"Bahan makanan dan minuman per transaksi","F&B materials per transaction","satuan/transaksi","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=makanan dan minuman,{FNB}]",langkah="OP-E4.2",src="Resep standar")
Y("RESEP_MERCH",5,"Stok merchandise per transaksi","Merchandise stock per transaction","satuan/transaksi","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_LAYANAN[q=merchandise,{MER}]",langkah="OP-E4.2",src="Daftar produk")
Y("HARGA_FNB",5,"Harga bahan makanan dan minuman","F&B material price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[{FNB}]",langkah="OP-E4.2",src="Faktur pemasok")
Y("HARGA_MERCH",5,"Harga beli merchandise","Merchandise purchase price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[{MER}]",langkah="OP-E4.2",src="Faktur pemasok")
Y("KIMIA_PENGUNJUNG",5,"Bahan kimia kolam per pengunjung","Pool chemicals per visitor","kg/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.RESEP_UNIT[{PGJ},{KIM}]",langkah="OP-E6.2",src="Catatan dosis kimia")
Y("HARGA_KIMIA",5,"Harga bahan kimia","Chemical price","Rp/kg","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[{KIM}]",langkah="OP-E6.2",src="Faktur pemasok")
Y("STOK_OPNAME",5,"Stok akhir outlet menurut opname","Outlet closing stock per count","satuan","AKTUAL","KUANTITAS",langkah="OP-E4.2; OP-E4.3",src="Opname stok outlet")
Y("CEK_STOK",5,"Cek stok model vs opname outlet","Model stock vs count check","satuan","CEK","MEMO",f"{E}.STOK_UNIT[{FNB}] - {F}.STOK_OPNAME",tie="T3",langkah="OP-E4.3",cat="Selisih stok ditelusuri ke bahan terpakai yang tidak tercatat")
Y("FOOD_COST_PCT",5,"Food cost menurut model","Food cost per model","%","RUMUS","TARIF",f"{E}.BIAYA_BAHAN_Q[q=makanan dan minuman,{FNB}] / JUMLAH_c({E}.PDPT_LAYANAN[q=makanan dan minuman,c])",langkah="OP-E4.2")
Y("MARGIN_BELANJA",3,"Margin belanja per pengunjung","Spend margin per visitor","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_q(JUMLAH_c({E}.PDPT_LAYANAN[q,c])) - JUMLAH_q(JUMLAH_m({E}.BIAYA_BAHAN_Q[q,m]))) / JUMLAH_c({E}.TERJUAL[{PGJ},c])",ue="sp",langkah="OP-E4.3")
Y("PDPT_PER_PENGUNJUNG",3,"Pendapatan per pengunjung","Revenue per visitor","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_NETO[{PGJ},c]) + JUMLAH_q(JUMLAH_c({E}.PDPT_LAYANAN[q,c]))) / JUMLAH_c({E}.TERJUAL[{PGJ},c])",langkah="OP-E5.2")
# biaya tetap
Y("HARIAN_LEPAS",9,"Pekerja harian lepas per hari ramai","Daily casual workers on peak days","orang","ASUMSI","KUANTITAS",masuk=f"{E}.HC_HARIAN",langkah="OP-E6.1",src="Jadwal staf")
Y("JAM_ORANG_PENGUNJUNG",9,"Jam staf per pengunjung","Staff hours per visitor","jam/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.JAM_ORANG_UNIT[{PGJ}]",langkah="OP-E6.1",src="Jadwal staf")
Y("JAM_ORANG_SLOT",9,"Jam staf per slot venue","Staff hours per venue slot","jam/unit-waktu","ASUMSI","TARIF",sifat="VAR",masuk=f"{E}.JAM_ORANG_UNIT[{VEN}]",langkah="OP-E2.4",src="Jadwal staf acara")
Y("LISTRIK_TETAP",6,"Listrik fasilitas bulanan","Monthly facility electricity","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_LISTRIK_DASAR",langkah="OP-E6.2",src="GL")
Y("AIR_TETAP",6,"Air fasilitas bulanan","Monthly facility water","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_AIR_DASAR",langkah="OP-E6.2",src="GL")
Y("PERAWATAN_WAHANA",6,"Perawatan preventif wahana bulanan","Monthly preventive ride maintenance","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_PEML_ALAT_DASAR",langkah="OP-E6.2",src="GL")
Y("ASURANSI_WAHANA",6,"Asuransi wahana dan pengunjung","Ride and visitor insurance","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_ASURANSI_DASAR",langkah="OP-E6.3",src="GL")
Y("STAF_PER_PENGUNJUNG",9,"Staf per pengunjung","Staff per visitor","orang/orang","RUMUS","TARIF",f"(L1.9.HC[k=LANGSUNG] + {E}.HC_HARIAN) / {F}.PENGUNJUNG_HARI",ue="staff",langkah="OP-E6.1")
Y("UTILITAS_PEML",6,"Utilitas dan perawatan","Utilities and maintenance","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_LISTRIK + {E}.POOL_AIR + {E}.POOL_PEML_ALAT + {E}.POOL_PEML_BANG + JUMLAH_t({E}.BIAYA_BAHAN_T[t,{KIM}])",ue="util",langkah="OP-E6.2",fsli="Antarmuka")
Y("UTILITAS_HARI",6,"Utilitas dan perawatan per hari buka","Utilities per open day","Rp/hari","RUMUS","TARIF",f"{F}.UTILITAS_PEML / {E}.HARI_JUAL[{PGJ}]",langkah="OP-E6.2")
Y("PENYUSUTAN_HARI",6,"Penyusutan per hari buka","Depreciation per open day","Rp/hari","RUMUS","TARIF",f"{E}.POOL_PENY / {E}.HARI_JUAL[{PGJ}]",ue="dep",langkah="OP-E6.3")
Y("BIAYA_TETAP_HARI",6,"Biaya tetap per hari buka","Fixed cost per open day","Rp/hari","RUMUS","TARIF",f"JUMLAH_g({E}.POOL_TETAP[g]) / {E}.HARI_JUAL[{PGJ}]",ue="fix",langkah="OP-E6.4")
Y("MARGIN_PENGUNJUNG",3,"Margin kontribusi per pengunjung","Contribution margin per visitor","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_NETO_KANAL[c]) - JUMLAH_t({E}.HPP_VAR_T[t]) - JUMLAH_q({E}.HPP_VAR_Q[q])) / JUMLAH_c({E}.TERJUAL[{PGJ},c])",langkah="OP-E6.4")
Y("PENGUNJUNG_IMPAS",3,"Pengunjung impas per hari","Break-even visitors per day","orang/hari","RUMUS","TARIF",f"{F}.BIAYA_TETAP_HARI / {F}.MARGIN_PENGUNJUNG",langkah="OP-E6.4")
Y("NOI_HARI",3,"NOI per hari buka","NOI per open day","Rp/hari","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / {E}.HARI_JUAL[{PGJ}] - {F}.BIAYA_TETAP_HARI",ue="m",langkah="OP-E6.4")
Y("MARGIN_VENUE",3,"Margin venue","Venue margin","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_NETO[{VEN},c]) - {E}.HPP_T[{VEN}]",ue="ven",langkah="OP-E2.4",fsli="Antarmuka")
# peta FSLI
Y("F_TIKET",15,"Pendapatan tiket","Ticket revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_NETO[{PGJ},c])",fref="F1",langkah="OP-E2.1; OP-E5.5",fsli="Pendapatan usaha – tiket")
Y("F_BELANJA",15,"Pendapatan F&B, merchandise, dan wahana berbayar","F&B, merchandise, and paid ride revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_q(JUMLAH_c({E}.PDPT_LAYANAN[q,c]))",fref="F2",langkah="OP-E4.1",fsli="Pendapatan usaha – F&B dan merchandise")
Y("F_VENUE",15,"Pendapatan sewa venue","Venue rental revenue","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_NETO[{VEN},c])",fref="F3",langkah="OP-E2.4",fsli="Pendapatan usaha – sewa venue")
Y("F_HPP_FNB",15,"Beban pokok F&B dan merchandise","F&B and merchandise cost","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI_RP[{FNB}] + {E}.PAKAI_RP[{MER}]",fref="F4",langkah="OP-E4.2",fsli="Beban pokok penjualan – F&B dan merchandise")
Y("F_BIAYA_TETAP",15,"Beban gaji, utilitas, perawatan, penyusutan","Payroll, utilities, maintenance, depreciation","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t({E}.UPAH_T[t]) + {F}.UTILITAS_PEML + {E}.POOL_PENY",fref="F5",langkah="OP-E6.1; OP-E6.2; OP-E6.3",fsli="Beban pokok pendapatan – gaji, utilitas, perawatan, penyusutan")
Y("F_KOMISI",15,"Beban komisi agen","Agent commission expense","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({F}.KOMISI_AGEN[c])",fref="F6",langkah="OP-E2.5",fsli="Beban penjualan – komisi agen")
Y("F_MUKA",15,"Pendapatan diterima di muka tiket online dan venue","Advance revenue online tickets and venues","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_MUKA[c])",fref="F7",langkah="OP-E2.4; OP-E5.5",fsli="Pendapatan diterima di muka – tiket online dan uang muka venue")
Y("F_PERSEDIAAN",15,"Persediaan F&B dan merchandise","F&B and merchandise inventory","Rp","RUMUS","SUBTOTAL",f"{E}.SALDO_BAHAN[{FNB}] + {E}.SALDO_BAHAN[{MER}]",fref="F8",langkah="OP-E4.2",fsli="Persediaan F&B dan merchandise")

# ======================= LAPIS 3 OPS-56 =======================
T="L3-OPS-56"; F="L3.OPS56"
def Y(id, bag, lid, len_, sat, tipe, ars, rumus="", **kw):
    R(T, f"{F}.{id}", bag, lid, len_, sat, tipe, ars, rumus, **kw)
RTL="t=zona ritel"
Y("UNIT_TIPE",2,"Anggota zona sewa","Leasing zone members","daftar","DIMENSI","TEKS",dim="t",masuk=f"{E}.UNIT_TIPE",langkah="OP-E1.1",cat="zona ritel; zona kantor")
Y("KANAL",3,"Anggota kategori penyewa","Tenant category members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{E}.KANAL",langkah="OP-E2.1",cat="penyewa anchor; penyewa lini; penyewa kantor")
Y("LAYANAN",3,"Anggota pendapatan pendukung","Ancillary income members","daftar","DIMENSI","TEKS",dim="q",masuk=f"{E}.LAYANAN",langkah="OP-E4.1",cat="service charge; pemulihan utilitas; sewa bagi hasil omzet; parkir; area promosi")
Y("BAHAN",5,"Anggota bahan","Material members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{E}.BAHAN",langkah="OP-E5.1",cat="bahan perawatan gedung")
Y("JENIS_ENERGI",6,"Anggota energi","Energy members","daftar","DIMENSI","TEKS",dim="j",masuk=f"{E}.JENIS_ENERGI",langkah="OP-E4.2",cat="listrik; air")
# NLA dan kapasitas
Y("NLA",2,"Luas sewa bersih per zona","Net lettable area by zone","m²","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.UNIT_FISIK",ue="occ",langkah="OP-E1.1",src="Daftar unit")
Y("NLA_DAFTAR",2,"Luas sewa menurut daftar unit","Net lettable area per unit list","m²","AKTUAL","KUANTITAS",dim="t",langkah="OP-E1.1",src="Daftar unit dan denah")
Y("CEK_NLA",2,"Cek luas sewa model vs daftar unit","Model area vs unit list check","m²","CEK","MEMO",f"{E}.UNIT_FISIK[t] - {F}.NLA_DAFTAR[t]",dim="t",tie="T1",langkah="OP-E1.1",cat="Selisih berarti unit belum terdaftar atau luas berubah")
Y("M2_TIDAK_DISEWA",2,"Luas tidak dapat disewakan","Area not available for lease","m²","ASUMSI","KUANTITAS",dim="t",masuk=f"{E}.UNIT_TUTUP",langkah="OP-E1.1",src="Status unit dalam renovasi atau dipesan sendiri")
Y("PUTARAN_BULAN",2,"Satuan waktu bulanan","Monthly time unit","putaran/hari","RUMUS","TARIF",f"L1.0.SATU / {E}.HARI_JUAL[t]",dim="t",masuk=f"{E}.PUTARAN",langkah="OP-E1.1")
# permintaan: calon penyewa, serah terima, habis sewa
Y("M2_DIMINTA",3,"Luas diminta calon dan penyewa berjalan","Area demanded by prospects and tenants","m²-bulan","ASUMSI","KUANTITAS",dim="t,c",langkah="OP-E2.1; OP-E3.5",src="Daftar calon penyewa dan perjanjian aktif")
Y("M2_BARU",3,"Luas perjanjian baru dan perpanjangan","Area of new and renewed leases","m²","ASUMSI","KUANTITAS",dim="t,c",langkah="OP-E2.5; OP-E7.3",src="Perjanjian sewa")
Y("HARI_TERLAMBAT",3,"Hari serah terima atau fit-out terlambat","Handover or fit-out delay days","hari","ASUMSI","KUANTITAS",dim="c",langkah="OP-E3.4",src="Berita acara serah terima")
Y("M2_HABIS",3,"Luas habis sewa","Area expiring","m²","ASUMSI","KUANTITAS",dim="t,c",langkah="OP-E1.3; OP-E7.1",src="Jadwal habis sewa")
Y("M2_DIPERPANJANG",3,"Luas diperpanjang","Area renewed","m²","ASUMSI","KUANTITAS",dim="t,c",langkah="OP-E7.2",src="Perjanjian perpanjangan")
Y("HARI_KOSONG",3,"Hari kosong sampai penyewa baru","Vacant days until new tenant","hari","ASUMSI","KUANTITAS",dim="c",ue="vac",langkah="OP-E7.4",src="Berita acara pengembalian unit")
Y("RETENSI",3,"Retensi penyewa","Tenant retention","%","RUMUS","TARIF",f"JUMLAH_t({F}.M2_DIPERPANJANG[t,c]) / JUMLAH_t({F}.M2_HABIS[t,c])",dim="c",ue="ret",langkah="OP-E7.2; OP-E7.5")
Y("M2_TUNDA",3,"Luas tertunda karena serah terima atau fit-out","Area delayed by handover or fit-out","m²-bulan","RUMUS","KUANTITAS",f"{F}.M2_BARU[t,c] * {F}.HARI_TERLAMBAT[c] / L1.1.HARI_KAL",dim="t,c",langkah="OP-E3.4")
Y("M2_KOSONG",3,"Luas kosong antara penyewa lama dan baru","Area vacant between tenants","m²-bulan","RUMUS","KUANTITAS",f"({F}.M2_HABIS[t,c] - {F}.M2_DIPERPANJANG[t,c]) * {F}.HARI_KOSONG[c] / L1.1.HARI_KAL",dim="t,c",langkah="OP-E7.4")
Y("M2_PERMINTAAN",3,"Luas disewa menurut rencana","Area leased per plan","m²-bulan","RUMUS","KUANTITAS",f"{F}.M2_DIMINTA[t,c] - {F}.M2_TUNDA[t,c] - {F}.M2_KOSONG[t,c]",dim="t,c",masuk=f"{E}.PERMINTAAN",langkah="OP-E3.5")
Y("M2_DITOLAK",3,"Luas tidak terpenuhi karena kapasitas","Area unmet for capacity","m²-bulan","RUMUS","KUANTITAS",f"{E}.DITOLAK[t,c]",dim="t,c",langkah="OP-E2.1")
Y("OKUPANSI_MODEL",3,"Okupansi menurut model","Occupancy per model","%","RUMUS","TARIF",f"{E}.OKUPANSI[t]",dim="t",ue="occ",langkah="OP-E3.5; OP-E7.5")
Y("OKUPANSI_AKHIR",3,"Okupansi akhir bulan menurut daftar unit","Month-end occupancy per unit list","%","AKTUAL","TARIF",dim="t",langkah="OP-E7.5",src="Daftar unit")
Y("CEK_OKUPANSI",3,"Cek okupansi model vs akhir bulan","Model vs month-end occupancy check","%","CEK","MEMO",f"{E}.OKUPANSI[t] - {F}.OKUPANSI_AKHIR[t]",dim="t",tie="T2",langkah="OP-E7.5",cat="Selisih wajar terbatas pada unit serah terima di tengah bulan")
# tarif dan sewa efektif
Y("TARIF_ACUAN",3,"Tarif acuan per m² per bulan","Reference rate per m² per month","Rp/unit-waktu","ASUMSI","TARIF",dim="t,c",langkah="OP-E1.2",src="Daftar tarif acuan zona")
Y("TARIF_LAMA",3,"Tarif sewa berjalan","Existing lease rate","Rp/unit-waktu","ASUMSI","TARIF",dim="t,c",langkah="OP-E7.3",src="Perjanjian aktif")
Y("TARIF_BARU",3,"Tarif sepakat perjanjian baru","Agreed new lease rate","Rp/unit-waktu","ASUMSI","TARIF",dim="t,c",langkah="OP-E2.2; OP-E7.3",src="Perjanjian sewa")
Y("PORSI_BARU",3,"Porsi luas terisi dengan tarif baru","Share of area at new rate","%","ASUMSI","TARIF",dim="t,c",langkah="OP-E7.3",src="Perjanjian sewa")
Y("MASA_SEWA",3,"Masa sewa","Lease term","bulan","ASUMSI","KUANTITAS",dim="c",langkah="OP-E2.2",src="Perjanjian sewa")
Y("BULAN_BEBAS",3,"Bulan bebas sewa","Rent-free months","bulan","ASUMSI","KUANTITAS",dim="c",langkah="OP-E2.2",src="Perjanjian sewa")
Y("TARIF_BERLAKU",3,"Tarif campuran lama dan baru","Blended existing and new rate","Rp/unit-waktu","RUMUS","TARIF",f"{F}.TARIF_LAMA[t,c] * (L1.0.SATU - {F}.PORSI_BARU[t,c]) + {F}.TARIF_BARU[t,c] * {F}.PORSI_BARU[t,c]",dim="t,c",langkah="OP-E7.3")
Y("SEWA_EFEKTIF",3,"Sewa efektif garis lurus setelah bebas sewa","Straight-line effective rent after free months","Rp/unit-waktu","RUMUS","TARIF",f"{F}.TARIF_BERLAKU[t,c] * ({F}.MASA_SEWA[c] - {F}.BULAN_BEBAS[c]) / {F}.MASA_SEWA[c]",dim="t,c",masuk=f"{E}.TARIF",ue="rr",langkah="OP-E2.2")
Y("PORSI_BEBAS_BERJALAN",3,"Porsi luas dalam masa bebas sewa bulan ini","Share of area in rent-free period this month","%","ASUMSI","TARIF",dim="t,c",langkah="OP-E2.2",src="Jadwal perjanjian sewa")
Y("TARIF_TAGIH",3,"Tarif ditagih per m² per bulan","Billed rate per m² per month","Rp/unit-waktu","RUMUS","TARIF",f"{F}.TARIF_BERLAKU[t,c] * (L1.0.SATU - {F}.PORSI_BEBAS_BERJALAN[t,c])",dim="t,c",langkah="OP-E2.2",cat="Tarif tagih mengikuti perjanjian, tanpa tagihan pada bulan bebas sewa; terpisah dari tarif diakui garis lurus")
Y("TARIF_SELISIH_SEWA",3,"Tarif diakui dikurangi tarif ditagih","Recognised rate minus billed rate","Rp/unit-waktu","RUMUS","TARIF",f"{F}.SEWA_EFEKTIF[t,c] - {F}.TARIF_TAGIH[t,c]",dim="t,c",masuk=f"{E}.TARIF_SELISIH",langkah="OP-E2.2",cat="Positif pada masa bebas sewa (aset sewa garis lurus naik); negatif setelahnya (aset turun)")
Y("REVERSION",3,"Reversi sewa saat perpanjangan","Rental reversion","%","RUMUS","TARIF",f"{F}.TARIF_BARU[t,c] / {F}.TARIF_LAMA[t,c] - L1.0.SATU",dim="t,c",ue="rev",langkah="OP-E7.3")
Y("DISKON_SEWA",3,"Potongan sewa luar kebijakan","Out-of-policy rent concession","%","ASUMSI","TARIF",dim="t,c",masuk=f"{E}.DISKON_PCT",langkah="OP-E2.2")
Y("BATAS_ZONA",3,"Batas minimum sewa efektif zona","Zone minimum effective rent","Rp/unit-waktu","AKTUAL","TARIF",dim="t",langkah="OP-E2.2",src="Kebijakan tarif zona")
Y("CEK_BATAS_ZONA",3,"Cek sewa efektif terhadap batas zona","Effective rent vs zone floor check","Rp/unit-waktu","CEK","MEMO",f"MIN(L1.0.NOL, {F}.SEWA_EFEKTIF[t,c] - {F}.BATAS_ZONA[t])",dim="t,c",langkah="OP-E2.2",cat="Sewa di bawah batas zona hanya untuk pengecualian anchor yang tercatat")
Y("CEK_ACUAN",3,"Cek sewa efektif terhadap tarif acuan","Effective rent vs reference rate check","Rp/unit-waktu","CEK","MEMO",f"{F}.SEWA_EFEKTIF[t,c] - {F}.TARIF_ACUAN[t,c]",dim="t,c",langkah="OP-E1.2",cat="Selisih terhadap tarif acuan adalah dasar average rental rate target")
# insentif, deposit, uang muka
Y("FITOUT_PER_M2",3,"Kontribusi fit-out pemilik per m²","Owner fit-out contribution per m²","Rp/m²","ASUMSI","TARIF",dim="c",ue="inc",langkah="OP-E3.2",src="Perjanjian sewa")
Y("INSENTIF_BARU",3,"Kontribusi fit-out dibayar","Fit-out contributions paid","Rp","RUMUS","SUBTOTAL",f"{F}.FITOUT_PER_M2[c] * JUMLAH_t({F}.M2_BARU[t,c])",dim="c",masuk=f"{E}.INSENTIF_BAYAR",langkah="OP-E3.2",fsli="Antarmuka")
Y("MASA_INSENTIF_SEWA",3,"Bulan amortisasi insentif","Incentive amortisation months","bulan","RUMUS","KUANTITAS",f"{F}.MASA_SEWA[c]",dim="c",masuk=f"{E}.MASA_INSENTIF",langkah="OP-E3.2")
Y("DEPOSIT_BULAN",3,"Deposit dalam bulan sewa","Deposit in months of rent","bulan","ASUMSI","KUANTITAS",dim="c",langkah="OP-E2.2",src="Perjanjian sewa")
Y("DEPOSIT_MASUK",3,"Deposit diterima dari perjanjian baru","Deposits received on new leases","Rp","RUMUS","SUBTOTAL",f"{F}.DEPOSIT_BULAN[c] * JUMLAH_t({F}.M2_BARU[t,c] * {F}.SEWA_EFEKTIF[t,c])",dim="c",masuk=f"{E}.DEPOSIT_TERIMA",langkah="OP-E2.5",fsli="Antarmuka")
Y("POTONG_PCT",3,"Porsi deposit dipotong karena kerusakan","Deposit deducted for damage share","%","ASUMSI","TARIF",dim="c",langkah="OP-E7.4",src="Berita acara pengembalian unit")
Y("DEPOSIT_KELUAR",3,"Deposit unit yang diserahkan kembali","Deposits on returned units","Rp","RUMUS","SUBTOTAL",f"{F}.DEPOSIT_BULAN[c] * JUMLAH_t(({F}.M2_HABIS[t,c] - {F}.M2_DIPERPANJANG[t,c]) * {F}.SEWA_EFEKTIF[t,c])",dim="c",langkah="OP-E7.4",fsli="Antarmuka")
Y("DEPOSIT_DIKEMBALIKAN",3,"Deposit dikembalikan setelah potongan","Deposits refunded after deduction","Rp","RUMUS","SUBTOTAL",f"{F}.DEPOSIT_KELUAR[c] * (L1.0.SATU - {F}.POTONG_PCT[c])",dim="c",masuk=f"{E}.DEPOSIT_KEMBALI",langkah="OP-E7.4",fsli="Antarmuka")
Y("DEPOSIT_DIPOTONG",3,"Deposit dipotong menjadi pendapatan","Deposits deducted to income","Rp","RUMUS","SUBTOTAL",f"{F}.DEPOSIT_KELUAR[c] * {F}.POTONG_PCT[c]",dim="c",masuk=f"{E}.DEPOSIT_POTONG",langkah="OP-E7.4",fsli="Antarmuka")
Y("PORSI_MUKA",3,"Porsi sewa dibayar di muka","Share of rent paid in advance","%","ASUMSI","TARIF",dim="c",langkah="OP-E2.5",src="Perjanjian sewa")
Y("MUKA_SEWA",3,"Sewa dibayar di muka","Rent paid in advance","Rp","RUMUS","SUBTOTAL",f"{F}.PORSI_MUKA[c] * JUMLAH_t({E}.PDPT_KOTOR[t,c])",dim="c",masuk=f"{E}.TERIMA_MUKA",langkah="OP-E2.5",fsli="Antarmuka")
Y("BULAN_MUKA",3,"Bulan sewa dibayar di muka","Months of rent paid ahead","bulan","ASUMSI","KUANTITAS",dim="c",masuk=f"{E}.MASA_MUKA",langkah="OP-E2.5",src="Perjanjian sewa")
Y("KOMISI_PCT",3,"Komisi agen sewa","Leasing agent commission rate","%","ASUMSI","TARIF",dim="c",langkah="OP-E2.1; OP-E2.5",src="Perjanjian agen")
Y("KOMISI_AGEN",3,"Komisi agen atas perjanjian baru","Agent commission on new leases","Rp","RUMUS","SUBTOTAL",f"{F}.KOMISI_PCT[c] * {F}.MASA_SEWA[c] * JUMLAH_t({F}.M2_BARU[t,c] * {F}.SEWA_EFEKTIF[t,c])",dim="c",masuk=f"{E}.BEBAN_JUAL_LAIN",ue="inc",langkah="OP-E2.5",fsli="Antarmuka",cat="Komisi sewa baru berbasis nilai sewa selama masa sewa, bukan pendapatan bulanan; L1.8.KOMISI_PCT kanal itu harus kosong supaya komisi tidak terhitung ganda")
# service charge, utilitas, bagi hasil, parkir, promosi
Y("PORSI_SC",3,"Porsi luas terisi dikenai service charge","Share of leased area charged service charge","%","ASUMSI","TARIF",dim="t",masuk=f"{E}.INTENSITAS[q=service charge,t]",langkah="OP-E4.1",src="Perjanjian sewa")
Y("TARIF_SC",3,"Service charge per m² per bulan","Service charge per m² per month","Rp/m²-bulan","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=service charge,c]",langkah="OP-E1.2; OP-E4.1",src="Daftar tarif service charge")
Y("PEMAKAIAN_LISTRIK",6,"Pemakaian listrik penyewa per m²","Tenant electricity use per m²","kWh/m²-bulan","ASUMSI","TARIF",dim="t",masuk=f"{E}.INTENSITAS[q=pemulihan utilitas,t]",langkah="OP-E4.2",src="Meter per unit")
Y("PEMAKAIAN_LISTRIK_BIAYA",6,"Listrik penyewa dalam biaya","Tenant electricity in cost","kWh/m²-bulan","RUMUS","TARIF",f"{F}.PEMAKAIAN_LISTRIK[t]",dim="t",masuk=f"{E}.ENERGI_UNIT[t,j=listrik]",langkah="OP-E4.2")
Y("PEMAKAIAN_AIR",6,"Pemakaian air penyewa per m²","Tenant water use per m²","m³/m²-bulan","ASUMSI","TARIF",dim="t",sifat="VAR",masuk=f"{E}.ENERGI_UNIT[t,j=air]",langkah="OP-E4.2",src="Meter per unit")
Y("HARGA_PEMASOK_LISTRIK",6,"Tarif listrik dari pemasok","Utility electricity price","Rp/kWh","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=listrik]",langkah="OP-E5.1",src="Tagihan pemasok listrik")
Y("HARGA_AIR",6,"Tarif air dari pemasok","Utility water price","Rp/m³","ASUMSI","TARIF",masuk=f"{E}.HARGA_ENERGI[j=air]",langkah="OP-E5.1",src="Tagihan air")
Y("TARIF_PEMULIHAN",6,"Tarif pemulihan listrik ke penyewa","Electricity recovery rate to tenants","Rp/kWh","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=pemulihan utilitas,c]",langkah="OP-E4.2",src="Perjanjian sewa")
Y("KWH_METER",6,"kWh penyewa menurut meter unit","Tenant kWh per unit meters","kWh","AKTUAL","KUANTITAS",langkah="OP-E4.2",src="Pembacaan meter per unit")
Y("CEK_METER",6,"Cek kWh model vs meter unit","Model kWh vs unit meters check","kWh","CEK","MEMO",f"JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c]) * {F}.PEMAKAIAN_LISTRIK[t]) - {F}.KWH_METER",tie="T3",langkah="OP-E4.2",cat="Selisih berarti meter rusak atau unit tanpa pembacaan")
Y("KWH_PEMASOK_LISTRIK",6,"kWh menurut tagihan pemasok listrik gedung","Building kWh per utility bill","kWh","AKTUAL","KUANTITAS",langkah="OP-E5.1",src="Tagihan pemasok listrik")
Y("CEK_PEMULIHAN",6,"Cek kWh penyewa tidak melebihi tagihan pemasok listrik","Tenant kWh within utility bill check","kWh","CEK","MEMO",f"MIN(L1.0.NOL, {F}.KWH_PEMASOK_LISTRIK - JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c]) * {F}.PEMAKAIAN_LISTRIK[t]))",tie="T4",langkah="OP-E5.1; OP-E5.2",cat="Pemakaian penyewa yang ditagih tidak boleh melebihi pemakaian gedung")
Y("OMZET_M2",3,"Omzet penyewa per m² per bulan","Tenant sales per m² per month","Rp/unit-waktu","ASUMSI","TARIF",dim="c",langkah="OP-E4.3",src="Laporan omzet penyewa")
Y("PERSEN_OMZET",3,"Persentase bagi hasil omzet","Turnover rent percentage","%","ASUMSI","TARIF",dim="c",langkah="OP-E4.3",src="Perjanjian sewa")
Y("TOR_PER_M2",3,"Sewa bagi hasil omzet per m²","Turnover rent per m²","Rp/m²-bulan","RUMUS","TARIF",f"MAKS(L1.0.NOL, {F}.OMZET_M2[c] * {F}.PERSEN_OMZET[c] - {F}.SEWA_EFEKTIF[t,c])",dim="t,c",ue="to",langkah="OP-E4.3")
Y("TOR_TARIF",3,"Turnover rent sebagai tarif layanan","Turnover rent as service rate","Rp/m²-bulan","RUMUS","TARIF",f"{F}.TOR_PER_M2[{RTL},c]",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=sewa bagi hasil omzet,c]",langkah="OP-E4.3")
Y("PORSI_TOR",3,"Porsi luas terisi dengan bagi hasil","Share of leased area on turnover rent","%","ASUMSI","TARIF",masuk=f"{E}.INTENSITAS[q=sewa bagi hasil omzet,{RTL}]",langkah="OP-E4.3",src="Perjanjian sewa")
Y("KENDARAAN_M2",3,"Kendaraan per m² terisi per bulan","Vehicles per leased m² per month","kendaraan/unit-waktu","ASUMSI","TARIF",dim="t",masuk=f"{E}.INTENSITAS[q=parkir,t]",langkah="OP-E6.1",src="Rekap parkir")
Y("TARIF_PARKIR",3,"Pendapatan parkir per kendaraan","Parking income per vehicle","Rp/kendaraan","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=parkir,c]",langkah="OP-E6.1",src="Rekap parkir")
Y("ATRIUM_TERJUAL",3,"Hari atrium dan area pameran terjual","Atrium and exhibition days sold","hari","ASUMSI","KUANTITAS",langkah="OP-E6.2",src="Buku pemesanan atrium")
Y("ATRIUM_INTENSITAS",3,"Hari atrium per m² terisi","Atrium days per leased m²","hari/unit-waktu","RUMUS","TARIF",f"{F}.ATRIUM_TERJUAL / JUMLAH_c({E}.TERJUAL[{RTL},c])",masuk=f"{E}.INTENSITAS[q=area promosi,{RTL}]",langkah="OP-E6.2")
Y("TARIF_ATRIUM",3,"Tarif sewa area promosi per hari","Promotion area rate per day","Rp/hari","ASUMSI","TARIF",dim="c",masuk=f"{E}.TARIF_LAYANAN[q=area promosi,c]",langkah="OP-E6.2",src="Daftar tarif")
Y("ATRIUM_OKUPANSI",3,"Okupansi atrium","Atrium occupancy","%","RUMUS","TARIF",f"{F}.ATRIUM_TERJUAL / {E}.HARI_JUAL[{RTL}]",langkah="OP-E6.2")
# biaya gedung
Y("LISTRIK_GEDUNG",6,"Listrik area bersama bulanan","Monthly common area electricity","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_LISTRIK_DASAR",langkah="OP-E5.1",src="GL")
Y("AIR_GEDUNG",6,"Air area bersama bulanan","Monthly common area water","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_AIR_DASAR",langkah="OP-E5.1",src="GL")
Y("PERAWATAN_ME",6,"Perawatan mekanikal dan elektrikal bulanan","Monthly M&E maintenance","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_PEML_ALAT_DASAR",langkah="OP-E5.1",src="GL")
Y("PERAWATAN_BANGUNAN",6,"Perawatan bangunan bulanan","Monthly building maintenance","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_PEML_BANG_DASAR",langkah="OP-E5.1",src="GL")
Y("KEBERSIHAN_KEAMANAN",6,"Kontrak kebersihan dan keamanan bulanan","Monthly cleaning and security contracts","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_KEBERSIHAN_DASAR",langkah="OP-E5.1",src="Kontrak")
Y("ASURANSI_GEDUNG",6,"Asuransi gedung bulanan","Monthly building insurance","Rp","ASUMSI","MEMO",masuk=f"{E}.POOL_ASURANSI_DASAR",langkah="OP-E5.1",src="GL")
Y("PERAWATAN_PER_M2",5,"Bahan perawatan per m² terisi","Maintenance materials per leased m²","satuan/unit-waktu","ASUMSI","TARIF",dim="t",sifat="VAR",masuk=f"{E}.RESEP_UNIT[t,m=bahan perawatan gedung]",langkah="OP-E5.1",src="Perintah kerja")
Y("HARGA_PERAWATAN",5,"Harga bahan perawatan","Maintenance material price","Rp/satuan","ASUMSI","TARIF",masuk=f"{E}.HARGA_LOKAL[m=bahan perawatan gedung]",langkah="OP-E5.1",src="Faktur pemasok")
Y("BIAYA_OPS_GEDUNG",6,"Biaya operasi gedung","Building operating cost","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_LISTRIK + {E}.POOL_AIR + {E}.POOL_PEML_ALAT + {E}.POOL_PEML_BANG + {E}.POOL_KEBERSIHAN + JUMLAH_t({E}.ENERGI_T[t]) + JUMLAH_t(JUMLAH_m({E}.BIAYA_BAHAN_T[t,m]))",ue="opx",langkah="OP-E5.1",fsli="Antarmuka")
Y("OPX_M2",6,"Biaya operasi per m² NLA","Operating cost per m² NLA","Rp/unit-waktu","RUMUS","TARIF",f"{F}.BIAYA_OPS_GEDUNG / JUMLAH_t({E}.UNIT_TERSEDIA[t])",ue="opx",langkah="OP-E5.1")
Y("RASIO_PEMULIHAN",6,"Rasio pemulihan biaya","Cost recovery ratio","%","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_LAYANAN[q=service charge,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=pemulihan utilitas,c])) / {F}.BIAYA_OPS_GEDUNG",ue="rec",langkah="OP-E5.2")
Y("PEROLEHAN_PROPERTI",3,"Perolehan atau pengembangan properti investasi","Investment property acquisitions or development","Rp","ASUMSI","MEMO",masuk=f"{E}.CAPEX_PROPERTI",langkah="OP-E5.5",src="Register aset dan kontrak pengembangan")
Y("NILAI_PROPERTI",3,"Nilai tercatat properti investasi pada harga perolehan","Investment property carrying value at cost","Rp","RUMUS","MEMO",f"{E}.SALDO_PROPERTI",langkah="OP-E5.5",fsli="Properti investasi",cat="Harga perolehan bangunan; pembanding NOI dan penyusutan, bukan hasil penilaian; akunnya dipegang SALDO_PROPERTI engine")
Y("CEK_NILAI",3,"Cek nilai properti melebihi penyusutan setahun","Property value above annual depreciation check","Rp","CEK","MEMO",f"MIN(L1.0.NOL, {F}.NILAI_PROPERTI - {E}.POOL_PENY * L1.0.BULAN_PER_TAHUN)",langkah="OP-E5.5")
Y("NOI_BULAN",3,"NOI bulanan","Monthly NOI","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) - {F}.BIAYA_OPS_GEDUNG",langkah="OP-E5.5",fsli="Antarmuka")
Y("IMPLIED_CAP",3,"Tingkat kapitalisasi tersirat","Implied cap rate","%","RUMUS","TARIF",f"{F}.NOI_BULAN * L1.0.BULAN_PER_TAHUN / {F}.NILAI_PROPERTI",ue="cap",langkah="OP-E5.5")
Y("NOI_M2",3,"NOI per m² NLA per bulan","NOI per m² NLA per month","Rp/unit-waktu","RUMUS","TARIF",f"{F}.NOI_BULAN / JUMLAH_t({E}.UNIT_TERSEDIA[t])",ue="m",langkah="OP-E4.6")
Y("PDPT_M2_TERISI",3,"Pendapatan per m² terisi","Revenue per leased m²","Rp/unit-waktu","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO_KANAL[c]) / JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c]))",langkah="OP-E4.6")
Y("PDPT_PENDUKUNG_M2",3,"Pendapatan pendukung per m² NLA","Ancillary income per m² NLA","Rp/unit-waktu","RUMUS","TARIF",f"(JUMLAH_c({E}.PDPT_LAYANAN[q=parkir,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=area promosi,c])) / JUMLAH_t({E}.UNIT_TERSEDIA[t])",ue="anc",langkah="OP-E6.3")
Y("M2_MENUNGGAK",3,"Luas penyewa menunggak melebihi batas","Area of tenants in long arrears","m²","AKTUAL","KUANTITAS",langkah="OP-E4.5",src="Daftar umur piutang")
Y("CEK_TUNGGAKAN",3,"Cek luas menunggak tidak melebihi luas terisi","Arrears area within leased area check","m²","CEK","MEMO",f"MIN(L1.0.NOL, JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c])) - {F}.M2_MENUNGGAK)",langkah="OP-E4.5")
Y("PORSI_MENUNGGAK",3,"Porsi luas terisi dengan tunggakan","Share of leased area in arrears","%","RUMUS","TARIF",f"{F}.M2_MENUNGGAK / JUMLAH_t(JUMLAH_c({E}.TERJUAL[t,c]))",langkah="OP-E4.5",cat="Dasar usulan cadangan di lapis umum")
Y("PENYUSUTAN_PROPERTI",6,"Penyusutan bangunan","Building depreciation","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_PENY",langkah="OP-E5.5",fsli="Antarmuka")
# peta FSLI
Y("F_SEWA",15,"Pendapatan sewa garis lurus","Straight-line rental income","Rp","RUMUS","SUBTOTAL",f"JUMLAH_t(JUMLAH_c({E}.PDPT_NETO[t,c]))",fref="F1",langkah="OP-E4.1; OP-E3.5",fsli="Pendapatan usaha – sewa (garis lurus, termasuk bebas sewa)")
Y("F_SC",15,"Pendapatan service charge","Service charge income","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=service charge,c])",fref="F2",langkah="OP-E4.1",fsli="Pendapatan usaha – service charge")
Y("F_UTILITAS",15,"Pendapatan pemulihan utilitas","Utility recovery income","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=pemulihan utilitas,c])",fref="F3",langkah="OP-E4.2",fsli="Pendapatan usaha – pemulihan utilitas")
Y("F_TOR",15,"Pendapatan sewa bagi hasil omzet","Turnover rent income","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=sewa bagi hasil omzet,c])",fref="F4",langkah="OP-E4.3",fsli="Pendapatan usaha – sewa bagi hasil omzet")
Y("F_PARKIR",15,"Pendapatan parkir dan area promosi","Parking and promotion area income","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.PDPT_LAYANAN[q=parkir,c]) + JUMLAH_c({E}.PDPT_LAYANAN[q=area promosi,c])",fref="F5",langkah="OP-E6.1; OP-E6.2",fsli="Pendapatan usaha – parkir dan area promosi")
Y("F_BEBAN_GEDUNG",15,"Beban operasi gedung","Building operating cost","Rp","RUMUS","SUBTOTAL",f"{F}.BIAYA_OPS_GEDUNG",fref="F6",langkah="OP-E5.1",fsli="Beban pokok pendapatan – utilitas, kebersihan, keamanan, perawatan")
Y("F_PROPERTI",15,"Insentif sewa ditangguhkan","Deferred lease incentives","Rp","RUMUS","SUBTOTAL",f"{F}.NILAI_PROPERTI + JUMLAH_c({E}.SALDO_INSENTIF[c])",fref="F7",langkah="OP-E3.2; OP-E5.5",fsli="Properti investasi dan insentif sewa")
Y("F_JAMINAN",15,"Uang jaminan penyewa","Tenant deposits","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_DEPOSIT[c])",fref="F8",langkah="OP-E2.5; OP-E7.4",fsli="Uang jaminan penyewa")
Y("F_MUKA",15,"Sewa diterima di muka","Rent received in advance","Rp","RUMUS","SUBTOTAL",f"JUMLAH_c({E}.SALDO_MUKA[c])",fref="F9",langkah="OP-E2.5",fsli="Pendapatan diterima di muka – sewa")
Y("F_PIUTANG",15,"Piutang sewa dan cadangan","Rent receivables and allowance","Rp","RUMUS","SUBTOTAL","JUMLAH_c(L1.14.PIUTANG[c])",fref="F10",langkah="OP-E4.5; OP-E4.1",fsli="Piutang usaha dan cadangan kerugian piutang")

# ======================= CATATAN PETA MANUAL =======================
CATATAN_MANUAL = {
 ("OPS-40","OP-E2.2"): ("NONKEUANGAN","suhu produk hanya syarat mutu penerimaan; tidak menggerakkan uang atau kuantitas layanan"),
 ("OPS-43","OP-E5.1"): ("NONKEUANGAN","nomor dokumen dan lot hanya untuk penelusuran; bukan uang atau kuantitas"),
 ("OPS-55","OP-E5.1"): ("BELUM","setoran kasir per metode bayar belum punya baris; butuh akun kas per metode di lapis umum, jadi kandidat naik lapis"),
 ("OPS-56","OP-E3.1"): ("NONKEUANGAN","tanggal serah terima dan meter awal hanya dokumen serah terima; meter awal dipakai sebagai pembanding pada cek meter OP-E4.2"),
}

# ======================= TULIS BERKAS =======================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows))
with open(os.path.join(BP, "akun-tambahan-K5.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader(); w.writerows(AKUN_BARU.values())
print("akun baru", len(AKUN_BARU))

# ======================= PETA =======================
PETA_DIR = "/home/claude/kerja/peta"
CATATAN_MANUAL = globals().get("CATATAN_MANUAL", {})   # {(kode, langkah): (status, catatan)}
NAMA_BAGIAN = {}
for fn in os.listdir(PETA_DIR):
    if fn.startswith("PETA-") and fn.endswith(".csv"):
        for r_ in csv.DictReader(open(os.path.join(PETA_DIR, fn), encoding="utf-8")):
            if r_.get("bagian_bp") and r_.get("nama_bagian"):
                NAMA_BAGIAN[r_["bagian_bp"]] = r_["nama_bagian"]
for tab, rows in ROWS.items():
    if not tab.startswith("L3-OPS-"): continue
    kode = tab[3:]
    fn = os.path.join(PETA_DIR, f"PETA-{kode}.csv")
    asli = list(csv.DictReader(open(fn, encoding="utf-8")))
    kol = list(asli[0].keys())
    per_langkah, per_ue, per_f = {}, {}, {}
    for r_ in rows:
        for tok in [t_.strip() for t_ in r_["langkah"].split(";") if t_.strip()]:
            per_langkah.setdefault(tok, []).append(r_)
        if r_["ue_node"]: per_ue.setdefault(r_["ue_node"], []).append(r_)
        if r_["fsli_ref"]: per_f.setdefault(r_["fsli_ref"], []).append(r_)
    hasil, belum = [], []
    for p in asli:
        lk = p["langkah"]
        if lk.startswith("ue:"): m_ = per_ue.get(lk[3:], [])
        elif lk.startswith("F") and lk[1:].isdigit(): m_ = per_f.get(lk, [])
        else: m_ = per_langkah.get(lk, [])
        m_ = [x for x in m_ if x["tipe"] != "DIMENSI"] or m_
        if m_:
            p["baris_bp"] = "; ".join(x["id"] for x in m_)
            bag = sorted({x["bagian"] for x in m_}, key=lambda z: int(z))
            if not p["bagian_bp"] or p["bagian_bp"] not in {str(b) for b in bag}:
                p["bagian_bp"] = str(bag[0])
            p["nama_bagian"] = NAMA_BAGIAN.get(p["bagian_bp"], p["nama_bagian"])
            p["status"] = "TERPETAKAN"
            p["catatan"] = ""
        else:
            st, ct = CATATAN_MANUAL.get((kode, lk), ("BELUM", "belum ada baris di lapis khusus untuk langkah ini"))
            p["baris_bp"] = ""; p["status"] = st; p["catatan"] = ct
            belum.append((lk, st))
        hasil.append(p)
    with open(fn, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(hasil)
    print("PETA", kode, len(hasil), "belum:", belum)
