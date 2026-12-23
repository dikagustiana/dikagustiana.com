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
