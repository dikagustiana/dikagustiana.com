"""K6: engine E6 armada dan trip + lapis 3 OPS-37, OPS-38, OPS-41. Tanpa angka bisnis."""
import csv, os
BP = "/home/claude/kerja/bp"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = {}
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = a
def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis); BARU[kunci] = AKUN[kunci]
def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

for k,n,l,j in [
 ("ARM_PDPT_DASAR","Pendapatan jasa armada – tarif dasar",2,"pendapatan"),
 ("ARM_PDPT_TAMBAHAN","Pendapatan jasa armada – tambahan dan penyesuaian BBM",2,"pendapatan"),
 ("ARM_PDPT_LEWAT","Pendapatan jasa armada – waktu tunggu dan denda",2,"pendapatan"),
 ("ARM_PDPT_KLAIM","Pendapatan lain – klaim asuransi dan penyewa",2,"pendapatan"),
 ("ARM_PERS_OPS","Persediaan BBM, ban, dan pelumas armada",2,"aset"),
 ("ARM_UM_OPS","Uang muka operasional (kasbon sopir)",2,"aset"),
 ("ARM_PIUTANG_KLAIM","Piutang klaim asuransi",2,"aset"),
 ("ARM_DOCKING","Aset tetap – biaya docking dan perawatan besar",2,"aset"),
 ("ARM_BBM","Beban pokok – BBM armada",2,"beban"),
 ("ARM_BAHAN_AWAT","Beban pokok – ban dan pelumas",2,"beban"),
 ("ARM_SERVIS","Beban pokok – servis dan suku cadang armada",2,"beban"),
 ("ARM_DARURAT","Beban pokok – perbaikan darurat dan kerusakan",2,"beban"),
 ("ARM_UJ","Beban pokok – uang jalan dan tol",2,"beban"),
 ("ARM_RUTE","Beban pokok – biaya rute pelabuhan dan agen",2,"beban"),
 ("ARM_TANGANI","Beban pokok – penanganan muatan",2,"beban"),
 ("ARM_SEWA_VENDOR","Beban pokok – sewa armada pihak ketiga",2,"beban"),
 ("ARM_AMORT_DOCKING","Beban pokok – penyusutan docking dan perawatan besar",2,"beban"),
 ("ARM_INPUT_LAIN","Beban pokok – input operasi armada lainnya",2,"beban"),
 ("ARM_ASET_UNIT","Aset tetap – unit armada baru (kelolaan engine), nilai buku",2,"aset"),
 ("ARM_PENY_UNIT","Beban pokok – penyusutan unit armada baru",2,"beban"),
 ("OVH_ARM_ASURANSI","Overhead armada – asuransi kendaraan dan kapal",2,"beban"),
 ("OVH_ARM_IZIN","Overhead armada – izin, uji berkala, dan pajak kendaraan",2,"beban"),
 ("OVH_ARM_BENGKEL","Overhead armada – pemeliharaan pool dan bengkel",2,"beban"),
 ("OVH_ARM_TELEMATIKA","Overhead armada – telematika",2,"beban"),
 ("OVH_ARM_UTILITAS","Overhead armada – utilitas pool",2,"beban"),
 ("OVH_ARM_RT","Overhead armada – rumah tangga pool",2,"beban")]:
    A(k,n,l,j)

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

# ======================= ENGINE E6 =======================
T="L2-E6"; E="L2.E6"
def X(id,bag,lid,len_,sat,tipe,ars,rumus="",**kw): R(T,f"{E}.{id}",bag,lid,len_,sat,tipe,ars,rumus,**kw)
ekspor_if(T,E,{"PDPT_NETO":f"JUMLAH_v({E}.PDPT_NETO[v,c])","DASAR_PIUTANG":f"JUMLAH_v({E}.PDPT_NETO[v,c])",
  "PDPT_SAMPINGAN":"L1.0.NOL","VOL_JUAL":f"JUMLAH_v({E}.VOL_BP[v,c])",
  "HPP":f"JUMLAH_v({E}.HPP[v]) + {E}.IDLE + {E}.VARIANS","HPP_VAR":f"JUMLAH_v({E}.HPP_VAR[v])",
  "BELI":f"JUMLAH_m({E}.BELI_RP[m])","SALDO_PERSEDIAAN":f"JUMLAH_m({E}.SALDO_BAHAN[m])",
  "ASET_OPS_LAIN":f"{E}.KASBON_SALDO + {E}.PIUTANG_KLAIM","LIAB_OPS_LAIN":"L1.0.NOL",
  "PL_LAIN":f"JUMLAH_v({E}.KLAIM_PULIH[v] + {E}.LABA_LEPAS[v])","UPAH_VARIABEL":f"{E}.UPAH_VARIABEL",
  "HC_BUTUH":f"JUMLAH_v({E}.HC_V[v])","HC_HARIAN":f"{E}.HC_HARIAN",
  "OVH_TUNAI":f"{E}.POOL_TUNAI + JUMLAH_v({E}.BEBAN_SERVIS[v] + {E}.BEBAN_UJ[v] + {E}.SEWA_VENDOR[v] + {E}.BEBAN_RUTE[v] + {E}.DARURAT[v] + {E}.BEBAN_TANGANI[v])",
  "BEBAN_JUAL_ENGINE":f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c])"})

X("IF_ASET_TETAP_LAIN",0,"Ekspor: aset tetap kelolaan engine (docking dan unit baru)","Export: engine-managed fixed assets (dry-dock and new units)","Rp","RUMUS","SUBTOTAL",f"JUMLAH_v({E}.DOCKING_SALDO[v] + {E}.ASET_UNIT_SALDO[v])",fsli="Antarmuka")
X("IF_CAPEX_LAIN",0,"Ekspor: pengeluaran aset tetap engine (bruto)","Export: engine capex (gross)","Rp","RUMUS","SUBTOTAL",f"JUMLAH_v({E}.DOCKING_BAYAR[v] + {E}.CAPEX_UNIT[v])",fsli="Antarmuka")
X("IF_PELEPASAN_LAIN",0,"Ekspor: hasil kas pelepasan aset engine","Export: cash proceeds from engine asset disposals","Rp","RUMUS","SUBTOTAL",f"JUMLAH_v({E}.LEPAS_KELOLA[v] * {E}.HASIL_LEPAS_UNIT[v])",fsli="Antarmuka",cat="Hasil kas (unit dilepas × hasil per unit), bukan nilai buku; masuk arus kas investasi lapis umum")
X("IF_LABA_LEPAS_LAIN",0,"Ekspor: laba (rugi) pelepasan aset engine","Export: gain (loss) on engine asset disposals","Rp","RUMUS","SUBTOTAL",f"JUMLAH_v({E}.LABA_LEPAS[v])",fsli="Antarmuka",cat="Tetap ikut IF_PL_LAIN; lapis umum mengeluarkannya dari arus kas operasi")
X("IF_PENY_LAIN",0,"Ekspor: penyusutan aset kelolaan engine","Export: engine-managed asset depreciation","Rp","RUMUS","SUBTOTAL",f"JUMLAH_v({E}.DOCKING_AMORT[v] + {E}.PENY_UNIT[v])",fsli="Antarmuka")
X("ARMADA",2,"Kelas armada","Fleet class","daftar","DIMENSI","TEKS",dim="v",langkah="FA FA-B",cat="Kelas atau kelompok armada: truk, kapal, atau kendaraan sewa; diisi lapis khusus")
X("KANAL",3,"Pelanggan, kontrak, atau jenis layanan","Customer, contract, or service type","daftar","DIMENSI","TEKS",dim="c",langkah="R2C R-A")
X("BAHAN_OPS",5,"Input operasi armada","Fleet operating inputs","daftar","DIMENSI","TEKS",dim="m",langkah="P2P A",cat="BBM, ban, pelumas, dan sejenisnya")
X("POOL",4,"Pool biaya armada","Fleet cost pool","daftar","DIMENSI","TEKS",dim="g",langkah="FA FA-D",
  cat="sdm tidak langsung; staf armada; penyusutan armada; asuransi armada; izin dan uji berkala; pemeliharaan pool; telematika; utilitas pool; rumah tangga pool")
# --- mutasi unit dan kapasitas
X("UNIT_BELI",2,"Unit masuk armada","Units added","unit","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-A",src="Rencana pengadaan",cat="Mulai beroperasi bulan berikutnya")
X("UNIT_LEPAS",2,"Unit keluar armada","Units disposed","unit","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-F")
X("UNIT_LEPAS_KELOLA",11,"Unit kelolaan engine yang dilepas (input sendiri)","Engine-managed units disposed (own input)","unit","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-F",cat="Bagian dari UNIT_LEPAS yang berasal dari unit baru kelolaan engine; sisanya (unit lama) dilepas lewat register aset lapis umum. Diisi lapis khusus atau pemilik")
X("UNIT_AKHIR",2,"Unit armada akhir bulan","Closing fleet units","unit","RUMUS","KUANTITAS",f"AWAL({E}.UNIT_AKHIR[v]) + {E}.UNIT_BELI[v] - {E}.UNIT_LEPAS[v]",dim="v")
X("UNIT_TERSEDIA",2,"Unit tersedia bulan ini","Units in service","unit","RUMUS","KUANTITAS",f"AWAL({E}.UNIT_AKHIR[v])",dim="v")
X("UNIT_REGISTER",2,"Unit akhir menurut register aset","Closing units per asset register","unit","AKTUAL","KUANTITAS",dim="v",src="Register aset")
X("CEK_ARMADA",2,"Cek mutasi armada vs register","Fleet roll-forward check","unit","CEK","MEMO",f"{E}.UNIT_AKHIR[v] - {E}.UNIT_REGISTER[v]",dim="v",cat="Hanya bulan AKTUAL")
X("HARI_OFF",2,"Hari tidak siap per unit","Off-service days per unit","hari","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-E",cat="Servis terjadwal, docking, off-hire")
X("HARI_LIBUR_JALAN",2,"Hari libur yang tetap beroperasi","Holidays still operated","hari","ASUMSI","KUANTITAS",dim="v",langkah="PAY P-B")
X("HARI_SIAP",2,"Hari siap operasi per unit","Operable days per unit","hari","RUMUS","KUANTITAS",f"L1.1.HARI_KERJA + {E}.HARI_LIBUR_JALAN[v] - {E}.HARI_OFF[v]",dim="v")
X("UNIT_HARI_SIAP",2,"Unit-hari siap operasi","Available unit-days","unit-hari","RUMUS","KUANTITAS",f"{E}.UNIT_TERSEDIA[v] * {E}.HARI_SIAP[v]",dim="v",cat="Dasar JAM_MESIN untuk pool")
X("LAYANAN_HARI",2,"Layanan per unit-hari siap","Services per available unit-day","layanan/hari","ASUMSI","TARIF",dim="v",langkah="R2C R-C",cat="Trip, voyage, atau hari tersewa per unit-hari")
X("KAP_LAYANAN",2,"Kapasitas layanan per bulan","Monthly service capacity","layanan","RUMUS","KUANTITAS",f"{E}.UNIT_HARI_SIAP[v] * {E}.LAYANAN_HARI[v]",dim="v")
X("KAP_MUATAN",2,"Kapasitas muatan per layanan","Load capacity per service","satuan muatan","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-B",cat="Ton, TEU, atau kursi")
X("AWAK_UNIT",2,"Awak per unit siap","Crew per active unit","orang/unit","ASUMSI","TARIF",dim="v",langkah="PAY P-A")
X("HC_V",2,"Kebutuhan awak per kelas","Crew requirement by class","orang","RUMUS","KUANTITAS",f"{E}.UNIT_TERSEDIA[v] * {E}.AWAK_UNIT[v]",dim="v")
X("HC_HARIAN",2,"Pekerja harian dan borongan","Daily and piece workers","orang","ASUMSI","KUANTITAS",langkah="PAY P-C")
X("HARI_ORANG",2,"Orang-hari siap per kelas","Crew-days by class","orang-hari","RUMUS","KUANTITAS",f"{E}.HC_V[v] * {E}.HARI_SIAP[v]",dim="v",cat="Dasar JAM_ORANG untuk pool")
# --- volume, harga, pendapatan
X("VOL_LAYANAN",3,"Volume layanan","Service volume","layanan","ASUMSI","KUANTITAS",dim="v,c",langkah="R2C R-C",src="Order dan kontrak")
X("VOL_BP",3,"Volume layanan setelah skenario","Service volume after scenario","layanan","RUMUS","KUANTITAS",f"{E}.VOL_LAYANAN[v,c] * (L1.0.SATU + L1.17.SKEN_VOL)",dim="v,c")
X("SUBKON_PCT",3,"Porsi dilayani pihak ketiga","Share served by third parties","%","ASUMSI","TARIF",dim="v,c",langkah="P2P C")
X("VOL_SENDIRI",3,"Layanan dengan armada sendiri","Services by own fleet","layanan","RUMUS","KUANTITAS",f"{E}.VOL_BP[v,c] * (L1.0.SATU - {E}.SUBKON_PCT[v,c])",dim="v,c")
X("VOL_SUBKON",3,"Layanan oleh pihak ketiga","Services by third parties","layanan","RUMUS","KUANTITAS",f"{E}.VOL_BP[v,c] * {E}.SUBKON_PCT[v,c]",dim="v,c")
X("VOL_SENDIRI_V",3,"Layanan armada sendiri per kelas","Own-fleet services by class","layanan","RUMUS","KUANTITAS",f"JUMLAH_c({E}.VOL_SENDIRI[v,c])",dim="v")
X("VOL_JUAL_V",3,"Layanan terjual per kelas","Services sold by class","layanan","RUMUS","KUANTITAS",f"JUMLAH_c({E}.VOL_BP[v,c])",dim="v")
X("HARGA",3,"Tarif per layanan","Rate per service","Rp/layanan","ASUMSI","TARIF",dim="v,c",langkah="R2C R-B",src="Daftar tarif kontrak",cat="Terbuka tanpa PORSI_INTERNAL. Untuk operasi jasa tambang armada ini hanya melayani kontrak engine proyek (penjualan internal): HARGA, TAMBAHAN_UNIT, TARIF_JAM_LEWAT, VOL_LAYANAN pendapatan, dan pendapatan armada harus kosong; pendapatan diakui di engine proyek dan biaya armada masuk estimasi biaya akhir engine proyek lewat baris lapis khusus")
X("HARGA_BP",3,"Tarif setelah skenario","Rate after scenario","Rp/layanan","RUMUS","TARIF",f"{E}.HARGA[v,c] * (L1.0.SATU + L1.17.SKEN_HARGA)",dim="v,c")
X("PDPT_KOTOR",3,"Pendapatan tarif dasar","Base revenue","Rp","RUMUS","ARUS",f"{E}.VOL_BP[v,c] * {E}.HARGA_BP[v,c]",dim="v,c",fsli="Pendapatan – kotor",akun="ARM_PDPT_DASAR")
X("TAMBAHAN_UNIT",3,"Tambahan tarif per layanan","Surcharge per service","Rp/layanan","ASUMSI","TARIF",dim="v,c",langkah="R2C R-B",cat="Penyesuaian BBM atau tambahan lain")
X("PDPT_TAMBAHAN",3,"Pendapatan tambahan dan penyesuaian BBM","Surcharge revenue","Rp","RUMUS","ARUS",f"{E}.VOL_BP[v,c] * {E}.TAMBAHAN_UNIT[v,c]",dim="v,c",fsli="Pendapatan – tambahan",akun="ARM_PDPT_TAMBAHAN")
X("JAM_LEWAT",3,"Jam melewati waktu bebas per layanan","Hours beyond free time per service","jam/layanan","ASUMSI","TARIF",dim="v,c",langkah="R2C R-D",cat="Tunggu, laytime, atau keterlambatan pengembalian")
X("TARIF_JAM_LEWAT",3,"Tarif per jam melewati waktu bebas","Rate per excess hour","Rp/jam","ASUMSI","TARIF",dim="v,c",langkah="R2C R-B")
X("PDPT_LEWAT",3,"Pendapatan waktu tunggu dan denda","Waiting and penalty revenue","Rp","RUMUS","ARUS",f"{E}.VOL_BP[v,c] * {E}.JAM_LEWAT[v,c] * {E}.TARIF_JAM_LEWAT[v,c]",dim="v,c",fsli="Pendapatan – waktu tunggu dan denda",akun="ARM_PDPT_LEWAT")
X("DISKON_PCT",3,"Potongan kontrak","Contract discounts","%","ASUMSI","TARIF",dim="v,c",langkah="R2C R-B")
X("DISKON",3,"Potongan penjualan","Sales discounts","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[v,c] * {E}.DISKON_PCT[v,c]",dim="v,c",fsli="Pendapatan – potongan",akun="POTONGAN")
X("KLAIM_PCT",3,"Klaim pelanggan atas muatan","Customer claims rate","%","ASUMSI","TARIF",dim="v,c",langkah="R2C R-H")
X("KLAIM",3,"Klaim pelanggan","Customer claims","Rp","RUMUS","ARUS",f"{E}.PDPT_KOTOR[v,c] * {E}.KLAIM_PCT[v,c]",dim="v,c",fsli="Pendapatan – klaim",akun="KLAIM")
X("PDPT_NETO",3,"Pendapatan bersih","Net revenue","Rp","RUMUS","SUBTOTAL",f"{E}.PDPT_KOTOR[v,c] + {E}.PDPT_TAMBAHAN[v,c] + {E}.PDPT_LEWAT[v,c] - {E}.DISKON[v,c] - {E}.KLAIM[v,c]",dim="v,c",fsli="Pendapatan")
X("HARGA_NETO",3,"Pendapatan bersih per layanan","Net revenue per service","Rp/layanan","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[v,c]) / {E}.VOL_JUAL_V[v]",dim="v")
X("BEBAN_JUAL_LAIN",3,"Beban penjualan khusus","Engine-specific selling expense","Rp","ASUMSI","ARUS",dim="c",langkah="R2C R-E",fsli="Beban penjualan",akun="JUAL_KHUSUS",cat="Komisi agen atau biaya pemesanan bila ada")
# --- jarak dan muatan
X("JARAK_LAYANAN",5,"Aktivitas bermuatan per layanan","Loaded activity per service","satuan aktivitas/layanan","ASUMSI","TARIF",dim="v,c",langkah="FA FA-E",cat="Km, mil, atau hari layar per layanan")
X("KOSONG_PCT",5,"Porsi aktivitas tanpa muatan","Empty activity share","%","ASUMSI","TARIF",dim="v",langkah="FA FA-E",cat="Kaki kosong atau ballast, terhadap aktivitas total")
X("JARAK_MUAT",5,"Aktivitas bermuatan total","Total loaded activity","satuan aktivitas","RUMUS","KUANTITAS",f"JUMLAH_c({E}.VOL_SENDIRI[v,c] * {E}.JARAK_LAYANAN[v,c])",dim="v")
X("JARAK_TOTAL",5,"Aktivitas total termasuk kosong","Total activity incl. empty","satuan aktivitas","RUMUS","KUANTITAS",f"{E}.JARAK_MUAT[v] / (L1.0.SATU - {E}.KOSONG_PCT[v])",dim="v")
X("JARAK_KOSONG",5,"Aktivitas tanpa muatan","Empty activity","satuan aktivitas","RUMUS","KUANTITAS",f"{E}.JARAK_TOTAL[v] - {E}.JARAK_MUAT[v]",dim="v")
X("MUATAN_LAYANAN",3,"Muatan atau penumpang per layanan","Load per service","satuan muatan/layanan","ASUMSI","TARIF",dim="v,c",langkah="R2C R-C")
X("MUATAN_EFEKTIF",3,"Muatan efektif dibatasi kapasitas","Effective load capped by capacity","satuan muatan/layanan","RUMUS","TARIF",f"MIN({E}.MUATAN_LAYANAN[v,c], {E}.KAP_MUATAN[v])",dim="v,c")
X("TARIF_TANGANI",5,"Biaya penanganan per satuan muatan","Handling cost per load unit","Rp/satuan muatan","ASUMSI","TARIF",dim="v,c",langkah="P2P C")
X("BEBAN_TANGANI",5,"Beban penanganan muatan","Cargo handling expense","Rp","RUMUS","ARUS",f"JUMLAH_c({E}.VOL_SENDIRI[v,c] * {E}.MUATAN_EFEKTIF[v,c] * {E}.TARIF_TANGANI[v,c]) * L1.1.IDX_INFL",dim="v",sifat="VAR",fsli="Beban pokok – penanganan muatan",akun="ARM_TANGANI")
X("RUTE_LAYANAN",5,"Biaya rute per layanan","Route cost per service","Rp/layanan","ASUMSI","TARIF",dim="v,c",langkah="P2P C",cat="Pelabuhan, agen, atau biaya rute lain")
X("BEBAN_RUTE",5,"Beban biaya rute","Route expense","Rp","RUMUS","ARUS",f"JUMLAH_c({E}.VOL_SENDIRI[v,c] * {E}.RUTE_LAYANAN[v,c]) * L1.1.IDX_INFL",dim="v",sifat="VAR",fsli="Beban pokok – biaya rute",akun="ARM_RUTE")
X("UJ_LAYANAN",5,"Uang jalan per layanan","Trip allowance per service","Rp/layanan","ASUMSI","TARIF",dim="v,c",langkah="EXP E-C")
X("BEBAN_UJ",5,"Beban uang jalan dan tol","Trip allowance expense","Rp","RUMUS","ARUS",f"JUMLAH_c({E}.VOL_SENDIRI[v,c] * {E}.UJ_LAYANAN[v,c]) * L1.1.IDX_INFL",dim="v",sifat="VAR",fsli="Beban pokok – uang jalan dan tol",akun="ARM_UJ")
X("HARI_KASBON",5,"Hari uang jalan belum dipertanggungjawabkan","Days allowance outstanding","hari","ASUMSI","KUANTITAS",langkah="EXP E-C")
X("KASBON_SALDO",5,"Uang muka operasional","Operating advances","Rp","RUMUS","SALDO",f"JUMLAH_v({E}.BEBAN_UJ[v]) * {E}.HARI_KASBON / L1.1.HARI_KAL",fsli="Uang muka operasional",akun="ARM_UM_OPS")
X("TARIF_VENDOR",5,"Tarif pihak ketiga per layanan","Third-party rate per service","Rp/layanan","ASUMSI","TARIF",dim="v,c",langkah="P2P C")
X("SEWA_VENDOR",5,"Beban sewa armada pihak ketiga","Third-party hire expense","Rp","RUMUS","ARUS",f"JUMLAH_c({E}.VOL_SUBKON[v,c] * {E}.TARIF_VENDOR[v,c])",dim="v",sifat="VAR",fsli="Beban pokok – sewa armada pihak ketiga",akun="ARM_SEWA_VENDOR")
# --- input operasi (BBM, ban, pelumas) dan persediaannya
X("JENIS_INPUT",5,"Kelompok input operasi","Operating input group","teks","ASUMSI","TEKS",dim="m",langkah="P2P A",cat="BBM; PERAWATAN; LAIN")
X("STANDAR",5,"Pemakaian standar per satuan aktivitas","Standard usage per activity unit","satuan/aktivitas","ASUMSI","TARIF",dim="v,m",langkah="FA FA-E",src="Standar pabrikan dan data telematika")
X("SELISIH_PAKAI",5,"Selisih pemakaian terhadap standar","Usage variance to standard","%","ASUMSI","TARIF",dim="m",langkah="FA FA-E")
X("PAKAI_STD",5,"Pemakaian standar","Standard usage","satuan","RUMUS","KUANTITAS",f"{E}.JARAK_TOTAL[v] * {E}.STANDAR[v,m]",dim="v,m")
X("PAKAI",5,"Pemakaian rencana","Planned usage","satuan","RUMUS","KUANTITAS",f"{E}.PAKAI_STD[v,m] * (L1.0.SATU + {E}.SELISIH_PAKAI[m])",dim="v,m")
X("PAKAI_M",5,"Pemakaian per input","Usage by input","satuan","RUMUS","KUANTITAS",f"JUMLAH_v({E}.PAKAI[v,m])",dim="m")
X("HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/satuan","ASUMSI","TARIF",dim="m",langkah="P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
X("HARGA_USD",5,"Harga beli USD","USD purchase price","USD/satuan","ASUMSI","TARIF",dim="m",langkah="P2P G")
X("PORSI_ENERGI",5,"Porsi harga yang mengikuti harga energi","Energy-linked price share","%","ASUMSI","TARIF",dim="m",langkah="P2P C",cat="BBM penuh; input lain kosong")
X("HARGA_INPUT",5,"Harga input setelah kurs dan skenario","Input price","Rp/satuan","RUMUS","TARIF",f"({E}.HARGA_LOKAL[m] + {E}.HARGA_USD[m] * L1.1.KURS) * (L1.0.SATU + L1.17.SKEN_BAHAN * (L1.0.SATU - {E}.PORSI_ENERGI[m]) + L1.17.SKEN_ENERGI * {E}.PORSI_ENERGI[m])",dim="m")
X("DIO_INPUT",5,"Hari stok input","Input stock days","hari","ASUMSI","KUANTITAS",dim="m",langkah="INV I-C",cat="Termasuk ROB BBM di kapal")
X("STOK_TARGET",5,"Stok target akhir bulan","Target closing stock","satuan","RUMUS","KUANTITAS",f"BERIKUT({E}.PAKAI_M[m]) * {E}.DIO_INPUT[m] / L1.1.HARI_KAL",dim="m")
X("BELI_UNIT",5,"Pembelian input","Input purchases","satuan","RUMUS","KUANTITAS",f"MAKS(L1.0.NOL, {E}.PAKAI_M[m] + {E}.STOK_TARGET[m] - AWAL({E}.STOK_UNIT[m]))",dim="m")
X("STOK_UNIT",5,"Stok input akhir","Closing input stock","satuan","RUMUS","KUANTITAS",f"AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {E}.PAKAI_M[m]",dim="m")
X("BELI_RP",5,"Nilai pembelian input","Input purchase value","Rp","RUMUS","ARUS",f"{E}.BELI_UNIT[m] * {E}.HARGA_INPUT[m]",dim="m",langkah="P2P D",fsli="Persediaan BBM dan ban",akun="ARM_PERS_OPS")
X("HARGA_RATA",5,"Harga rata-rata tertimbang","Weighted average cost","Rp/satuan","RUMUS","TARIF",f"(AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m]) / (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m])",dim="m")
X("PAKAI_RP",5,"Nilai input dipakai","Input consumed","Rp","RUMUS","ARUS",f"{E}.PAKAI_M[m] * {E}.HARGA_RATA[m]",dim="m",fsli="Persediaan BBM dan ban ke beban pokok",akun="ARM_PERS_OPS")
X("SALDO_BAHAN",5,"Saldo persediaan input","Input inventory","Rp","RUMUS","SALDO",f"AWAL({E}.SALDO_BAHAN[m]) + {E}.BELI_RP[m] - {E}.PAKAI_RP[m]",dim="m",fsli="Persediaan BBM dan ban",akun="ARM_PERS_OPS")
X("CEK_MUTASI_BAHAN",5,"Cek saldo input = unit × harga rata-rata","Input roll-forward check","Rp","CEK","MEMO",f"{E}.SALDO_BAHAN[m] - {E}.STOK_UNIT[m] * {E}.HARGA_RATA[m]",dim="m")
X("PAKAI_GL",5,"Pemakaian input menurut GL","Input usage per GL","Rp","AKTUAL","ARUS",dim="m",fsli="Persediaan BBM dan ban ke beban pokok",akun="ARM_PERS_OPS",src="Kartu stok dan GL")
X("CEK_PAKAI_GL",5,"Cek pemakaian kartu vs GL","Usage card vs GL check","Rp","CEK","MEMO",f"{E}.PAKAI_RP[m] - {E}.PAKAI_GL[m]",dim="m",cat="Hanya bulan AKTUAL")
X("BIAYA_INPUT",5,"Biaya input per kelas","Input cost by class","Rp","RUMUS","SUBTOTAL",f"{E}.PAKAI[v,m] * {E}.HARGA_RATA[m]",dim="v,m",sifat="VAR",fsli="Beban pokok – bahan operasi")
X("BEBAN_BBM",5,"Beban BBM","Fuel expense","Rp","RUMUS","ARUS",f"JUMLAH_m({E}.BIAYA_INPUT[v,m: {E}.JENIS_INPUT=BBM])",dim="v",sifat="VAR",fsli="Beban pokok – BBM",akun="ARM_BBM")
X("BEBAN_INPUT_LAIN",5,"Beban input operasi lainnya","Other operating input expense","Rp","RUMUS","ARUS",f"JUMLAH_m({E}.BIAYA_INPUT[v,m: {E}.JENIS_INPUT=LAIN])",dim="v",sifat="VAR",fsli="Beban pokok – input operasi lainnya",akun="ARM_INPUT_LAIN",cat="Input yang kelompoknya bukan BBM atau PERAWATAN; supaya semua pemakaian yang mengkredit persediaan dibebankan")
X("CEK_PAKAI_BEBAN",5,"Cek pemakaian input = beban BBM, ban dan pelumas, dan input lain","Input usage vs expense check","Rp","CEK","MEMO",f"JUMLAH_m({E}.PAKAI_RP[m]) - JUMLAH_v({E}.BEBAN_BBM[v] + {E}.BEBAN_BAHAN_AWAT[v] + {E}.BEBAN_INPUT_LAIN[v])",cat="Selisih berarti ada input tanpa kelompok sehingga persediaan dikredit tanpa beban")
X("BEBAN_BAHAN_AWAT",5,"Beban ban dan pelumas","Tyre and lubricant expense","Rp","RUMUS","ARUS",f"JUMLAH_m({E}.BIAYA_INPUT[v,m: {E}.JENIS_INPUT=PERAWATAN])",dim="v",sifat="VAR",fsli="Beban pokok – ban dan pelumas",akun="ARM_BAHAN_AWAT")
# --- servis, kerusakan, klaim, docking
X("SERVIS_KM",5,"Servis dan suku cadang per satuan aktivitas","Service and parts per activity unit","Rp/satuan aktivitas","ASUMSI","TARIF",dim="v",langkah="FA FA-E",sifat="VAR")
X("SERVIS_BULAN_UNIT",5,"Servis tetap per unit per bulan","Fixed service per unit-month","Rp/unit","ASUMSI","TARIF",dim="v",langkah="FA FA-E",sifat="TETAP")
X("BEBAN_SERVIS",5,"Beban servis dan suku cadang","Service and parts expense","Rp","RUMUS","ARUS",f"({E}.JARAK_TOTAL[v] * {E}.SERVIS_KM[v] + {E}.UNIT_TERSEDIA[v] * {E}.SERVIS_BULAN_UNIT[v]) * L1.1.IDX_INFL",dim="v",sifat="SEMI",fsli="Beban pokok – servis dan suku cadang",akun="ARM_SERVIS")
X("DARURAT",5,"Biaya perbaikan darurat dan kerusakan","Emergency repair and damage cost","Rp","ASUMSI","ARUS",dim="v",langkah="FA FA-E",sifat="VAR",fsli="Beban pokok – perbaikan darurat",akun="ARM_DARURAT")
X("KLAIM_PULIH_PCT",14,"Porsi biaya kerusakan yang diklaim dan pulih","Recovered share of damage cost","%","ASUMSI","TARIF",dim="v",langkah="R2C R-H")
X("KLAIM_PULIH",14,"Klaim asuransi dan penyewa yang pulih","Recovered claims","Rp","RUMUS","ARUS",f"{E}.DARURAT[v] * {E}.KLAIM_PULIH_PCT[v]",dim="v",fsli="Pendapatan lain – klaim",akun="ARM_PDPT_KLAIM")
X("HARI_KLAIM",14,"Hari proses klaim sampai diterima","Claim settlement days","hari","ASUMSI","KUANTITAS",langkah="R2C R-H")
X("PIUTANG_KLAIM",14,"Piutang klaim asuransi","Insurance claims receivable","Rp","RUMUS","SALDO",f"JUMLAH_v({E}.KLAIM_PULIH[v]) * {E}.HARI_KLAIM / L1.1.HARI_KAL",fsli="Piutang klaim asuransi",akun="ARM_PIUTANG_KLAIM")
X("DOCKING_BAYAR",11,"Pengeluaran docking dan perawatan besar","Dry-dock and overhaul spend","Rp","ASUMSI","ARUS",dim="v",langkah="FA FA-C",fsli="Aset tetap – biaya docking",akun="ARM_DOCKING")
X("INTERVAL_DOCKING",11,"Interval manfaat docking","Dry-dock benefit period","bulan","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-B")
X("DOCKING_SISA_UMUR",11,"Sisa umur manfaat saldo awal docking","Remaining life of opening dry-dock balance","bulan","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-B",src="Register aset dan jadwal docking",cat="Saldo awal dari TB aktual diamortisasi garis lurus selama sisa umur ini; kosong berarti tidak diamortisasi (isi, jangan dibiarkan kosong bila ada saldo awal)")
X("DOCKING_BUKA_ASAL",11,"Saldo pembuka docking yang diamortisasi","Opening dry-dock balance under amortisation","Rp","RUMUS","MEMO",f"JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL({E}.DOCKING_SALDO[v]), AWAL({E}.DOCKING_BUKA_ASAL[v]))",dim="v",fsli="Analisis",cat="Menyimpan saldo pembuka model tetap sepanjang horizon")
X("DOCKING_BUKA_AWAL",11,"Sisa saldo pembuka docking awal bulan","Opening dry-dock balance remaining at month start","Rp","RUMUS","MEMO",f"JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL({E}.DOCKING_SALDO[v]), AWAL({E}.DOCKING_BUKA_AKHIR[v]))",dim="v",fsli="Analisis")
X("DOCKING_AMORT_BUKA",11,"Amortisasi saldo pembuka docking","Amortisation of opening dry-dock balance","Rp","RUMUS","ARUS",f"JIKA(KOSONG({E}.DOCKING_SISA_UMUR[v]), L1.0.NOL, MIN({E}.DOCKING_BUKA_AWAL[v], {E}.DOCKING_BUKA_ASAL[v] / {E}.DOCKING_SISA_UMUR[v]))",dim="v",sifat="TETAP",fsli="Beban pokok – penyusutan docking",akun="ARM_AMORT_DOCKING",cat="Garis lurus atas saldo pembuka dengan sisa umur; ikut DOCKING_AMORT")
X("DOCKING_BUKA_AKHIR",11,"Sisa saldo pembuka docking akhir bulan","Opening dry-dock balance remaining at month end","Rp","RUMUS","MEMO",f"{E}.DOCKING_BUKA_AWAL[v] - {E}.DOCKING_AMORT_BUKA[v]",dim="v",fsli="Analisis")
X("DOCKING_AMORT_BARU",11,"Penyusutan docking dari pengeluaran model","Amortisation of modelled dry-dock spend","Rp","RUMUS","ARUS",f"GARIS_LURUS({E}.DOCKING_BAYAR[v], {E}.INTERVAL_DOCKING[v], L1.1.PERIODE)",dim="v",sifat="TETAP",fsli="Beban pokok – penyusutan docking",akun="ARM_AMORT_DOCKING")
X("DOCKING_AMORT",11,"Penyusutan docking dan perawatan besar","Dry-dock amortisation","Rp","RUMUS","SUBTOTAL",f"{E}.DOCKING_AMORT_BARU[v] + {E}.DOCKING_AMORT_BUKA[v]",dim="v",sifat="TETAP",fsli="Beban pokok – penyusutan docking")
X("DOCKING_SALDO",11,"Saldo biaya docking dikapitalisasi","Capitalised dry-dock balance","Rp","RUMUS","SALDO",f"AWAL({E}.DOCKING_SALDO[v]) + {E}.DOCKING_BAYAR[v] - {E}.DOCKING_AMORT[v]",dim="v",fsli="Aset tetap – biaya docking",akun="ARM_DOCKING")
# --- capex dan pelepasan unit armada
X("HARGA_UNIT",11,"Harga perolehan per unit baru","Acquisition cost per new unit","Rp/unit","ASUMSI","TARIF",dim="v",langkah="FA FA-A",src="Penawaran diler atau galangan",cat="Pembelian unit armada baru; unit armada lama tetap di register aset lapis umum")
X("UMUR_UNIT",11,"Umur manfaat unit baru","Useful life of new units","bulan","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-B")
X("HASIL_LEPAS_UNIT",11,"Hasil pelepasan per unit","Disposal proceeds per unit","Rp/unit","ASUMSI","TARIF",dim="v",langkah="FA FA-F")
X("CAPEX_UNIT",11,"Pengeluaran pembelian unit armada","Fleet unit purchase spend","Rp","RUMUS","ARUS",f"{E}.UNIT_BELI[v] * {E}.HARGA_UNIT[v]",dim="v",fsli="Aset tetap – unit armada baru",akun="ARM_ASET_UNIT")
X("UNIT_KELOLA",11,"Unit baru yang dikelola engine","Engine-managed new units","unit","RUMUS","KUANTITAS",f"AWAL({E}.UNIT_KELOLA[v]) + {E}.UNIT_BELI[v] - {E}.LEPAS_KELOLA[v]",dim="v",cat="Hanya unit yang dibeli lewat engine; pelepasan unit armada lama dicatat di register aset lapis umum")
X("LEPAS_KELOLA",11,"Unit kelolaan engine yang dilepas","Engine-managed units disposed","unit","RUMUS","KUANTITAS",f"MIN({E}.UNIT_LEPAS_KELOLA[v], AWAL({E}.UNIT_KELOLA[v]))",dim="v",cat="Dibatasi unit kelolaan yang ada; tidak memakan unit lama milik register aset lapis umum")
X("UNIT_LEPAS_LAMA",11,"Unit lama dilepas lewat register aset","Legacy units disposed via asset register","unit","RUMUS","KUANTITAS",f"{E}.UNIT_LEPAS[v] - {E}.LEPAS_KELOLA[v]",dim="v",cat="Pelepasan unit lama dicatat di register aset lapis umum (BULAN_LEPAS, HASIL_JUAL); jangan dicatat di kedua tempat")
X("CEK_LEPAS_KELOLA",11,"Cek unit kelolaan dilepas tidak melebihi total unit dilepas","Managed disposals within total disposals check","unit","CEK","MEMO",f"MIN(L1.0.NOL, {E}.UNIT_LEPAS[v] - {E}.LEPAS_KELOLA[v])",dim="v",cat="Negatif berarti unit kelolaan dilepas lebih banyak daripada unit keluar armada")
X("BUKU_PER_UNIT",11,"Nilai buku rata-rata per unit kelolaan","Average book value per managed unit","Rp/unit","RUMUS","TARIF",f"JIKA(SAMA(AWAL({E}.UNIT_KELOLA[v]), L1.0.NOL), L1.0.NOL, AWAL({E}.ASET_UNIT_SALDO[v]) / AWAL({E}.UNIT_KELOLA[v]))",dim="v")
X("BUKU_LEPAS",11,"Nilai buku unit dilepas","Book value of units disposed","Rp","RUMUS","ARUS",f"{E}.LEPAS_KELOLA[v] * {E}.BUKU_PER_UNIT[v]",dim="v",fsli="Aset tetap – unit armada baru",akun="ARM_ASET_UNIT")
X("LABA_LEPAS",11,"Laba (rugi) pelepasan unit","Gain (loss) on unit disposal","Rp","RUMUS","ARUS",f"{E}.LEPAS_KELOLA[v] * {E}.HASIL_LEPAS_UNIT[v] - {E}.BUKU_LEPAS[v]",dim="v",fsli="Laba (rugi) pelepasan aset tetap",akun="LABA_JUAL_ASET")
X("UNIT_SISA_UMUR",11,"Sisa umur manfaat saldo awal unit kelolaan","Remaining life of opening managed-unit balance","bulan","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-B",src="Register aset",cat="Saldo awal unit kelolaan dari TB aktual diamortisasi garis lurus selama sisa umur ini; kosong berarti tidak disusutkan")
X("UNIT_BUKA_ASAL",11,"Saldo pembuka unit kelolaan yang disusutkan","Opening managed-unit balance under depreciation","Rp","RUMUS","MEMO",f"JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL({E}.ASET_UNIT_SALDO[v]), AWAL({E}.UNIT_BUKA_ASAL[v]))",dim="v",fsli="Analisis")
X("UNIT_BUKA_AWAL",11,"Sisa saldo pembuka unit kelolaan awal bulan","Opening managed-unit balance remaining at month start","Rp","RUMUS","MEMO",f"JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL({E}.ASET_UNIT_SALDO[v]), AWAL({E}.UNIT_BUKA_AKHIR[v]))",dim="v",fsli="Analisis")
X("PENY_UNIT_BUKA",11,"Penyusutan saldo pembuka unit kelolaan","Depreciation of opening managed-unit balance","Rp","RUMUS","ARUS",f"JIKA(KOSONG({E}.UNIT_SISA_UMUR[v]), L1.0.NOL, MIN({E}.UNIT_BUKA_AWAL[v], {E}.UNIT_BUKA_ASAL[v] / {E}.UNIT_SISA_UMUR[v], AWAL({E}.ASET_UNIT_SALDO[v]) - {E}.BUKU_LEPAS[v]))",dim="v",sifat="TETAP",fsli="Beban pokok – penyusutan unit baru",akun="ARM_PENY_UNIT",cat="Ikut PENY_UNIT; dibatasi nilai buku setelah pelepasan")
X("UNIT_BUKA_AKHIR",11,"Sisa saldo pembuka unit kelolaan akhir bulan","Opening managed-unit balance remaining at month end","Rp","RUMUS","MEMO",f"{E}.UNIT_BUKA_AWAL[v] - {E}.PENY_UNIT_BUKA[v]",dim="v",fsli="Analisis")
X("PENY_UNIT_BARU",11,"Penyusutan unit dari pembelian model","Depreciation of modelled unit purchases","Rp","RUMUS","ARUS",f"MIN(GARIS_LURUS({E}.CAPEX_UNIT[v], {E}.UMUR_UNIT[v], L1.1.PERIODE), AWAL({E}.ASET_UNIT_SALDO[v]) + {E}.CAPEX_UNIT[v] - {E}.BUKU_LEPAS[v] - {E}.PENY_UNIT_BUKA[v])",dim="v",sifat="TETAP",fsli="Beban pokok – penyusutan unit baru",akun="ARM_PENY_UNIT",cat="Dibatasi supaya saldo tidak negatif setelah pelepasan")
X("PENY_UNIT",11,"Penyusutan unit armada baru","New unit depreciation","Rp","RUMUS","SUBTOTAL",f"{E}.PENY_UNIT_BARU[v] + {E}.PENY_UNIT_BUKA[v]",dim="v",sifat="TETAP",fsli="Beban pokok – penyusutan unit baru")
X("ASET_UNIT_SALDO",11,"Nilai buku unit armada baru","Net book value of new units","Rp","RUMUS","SALDO",f"AWAL({E}.ASET_UNIT_SALDO[v]) + {E}.CAPEX_UNIT[v] - {E}.PENY_UNIT[v] - {E}.BUKU_LEPAS[v]",dim="v",fsli="Aset tetap – unit armada baru",akun="ARM_ASET_UNIT")
X("ASET_UNIT_GL",11,"Nilai buku unit armada baru menurut GL","New unit book value per GL","Rp","AKTUAL","SALDO",dim="v",fsli="Aset tetap – unit armada baru",akun="ARM_ASET_UNIT",src="Neraca saldo dan register aset")
X("CEK_ASET_UNIT",11,"Cek nilai buku unit baru model vs GL","New unit book value check","Rp","CEK","MEMO",f"{E}.ASET_UNIT_SALDO[v] - {E}.ASET_UNIT_GL[v]",dim="v",cat="Hanya bulan AKTUAL")
# --- upah awak
X("JAM_ORANG_LAYANAN",9,"Jam awak harian per layanan","Daily crew hours per service","jam/layanan","ASUMSI","TARIF",dim="v,c",langkah="PAY P-B")
X("PREMI_LAYANAN",9,"Premi atau borongan awak per layanan","Crew premium per service","Rp/layanan","ASUMSI","TARIF",dim="v,c",langkah="PAY P-C")
X("JAM_ORANG_HARIAN",9,"Jam awak harian total","Total daily crew hours","jam","RUMUS","KUANTITAS",f"JUMLAH_v(JUMLAH_c({E}.VOL_SENDIRI[v,c] * {E}.JAM_ORANG_LAYANAN[v,c]))")
X("UPAH_VARIABEL",9,"Upah harian dan borongan","Daily and piece wages","Rp","RUMUS","SUBTOTAL",
  f"({E}.JAM_ORANG_HARIAN * L1.9.TARIF_JAM_HARIAN + JUMLAH_v(JUMLAH_c({E}.VOL_SENDIRI[v,c] * {E}.PREMI_LAYANAN[v,c]))) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",
  sifat="VAR",fsli="Gaji dan upah – upah harian")
X("UPAH_ARMADA",9,"Upah awak per kelas","Crew cost by class","Rp","RUMUS","SUBTOTAL",f"L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.HC_V[v] / JUMLAH_v({E}.HC_V[v])",dim="v",fsli="Beban pokok – upah awak")
X("UPAH_VAR_ARMADA",9,"Upah variabel per kelas","Variable crew cost by class","Rp","RUMUS","SUBTOTAL",f"L1.9.UPAH_HARIAN[k=LANGSUNG] * {E}.HC_V[v] / JUMLAH_v({E}.HC_V[v])",dim="v",fsli="Beban pokok – upah awak")
# --- pool overhead
X("POOL_SDM_TL",4,"Upah tidak langsung","Indirect labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead armada")
X("POOL_STAF",4,"Gaji staf armada","Fleet staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead armada")
X("POOL_PENY",4,"Penyusutan armada","Fleet depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="JAM_MESIN",langkah="FA FA-D",fsli="Overhead armada",cat="Penyusutan armada lewat register aset bertujuan PABRIK")
X("PREMI_UNIT_TAHUN",4,"Premi asuransi per unit per tahun","Insurance premium per unit-year","Rp/unit","ASUMSI","TARIF",dim="v",langkah="ACR A",sifat="TETAP")
X("POOL_ASURANSI",4,"Asuransi armada","Fleet insurance","Rp","RUMUS","ARUS",f"JUMLAH_v({E}.UNIT_TERSEDIA[v] * {E}.PREMI_UNIT_TAHUN[v]) / L1.0.BULAN_PER_TAHUN * L1.1.IDX_INFL",sifat="TETAP",basis="JAM_MESIN",langkah="ACR A",fsli="Overhead armada",akun="OVH_ARM_ASURANSI")
POOLS=[("IZIN","Izin, uji berkala, dan pajak kendaraan","Licences, inspections, and vehicle taxes","TETAP","JAM_MESIN","EXP E-E","OVH_ARM_IZIN"),
 ("BENGKEL","Pemeliharaan pool dan bengkel","Pool and workshop upkeep","SEMI","JAM_MESIN","FA FA-E","OVH_ARM_BENGKEL"),
 ("TELEMATIKA","Telematika dan pelacakan","Telematics and tracking","TETAP","JAM_MESIN","ITGC G-E","OVH_ARM_TELEMATIKA"),
 ("UTILITAS","Utilitas pool","Pool utilities","SEMI","JAM_MESIN","EXP E-B","OVH_ARM_UTILITAS"),
 ("RT","Rumah tangga pool","Pool housekeeping","TETAP","JAM_ORANG","EXP E-E","OVH_ARM_RT")]
for k,n,en,sf,bs,lk,ak in POOLS:
    X(f"POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    f=f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL"+(" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="UTILITAS" else "")
    X(f"POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f,sifat=sf,basis=bs,langkah=lk,fsli="Overhead armada",akun=ak)
ids=["SDM_TL","STAF","PENY","ASURANSI"]+[k for k,*_ in POOLS]
X("POOL_NILAI",4,"Nilai pool","Pool value","Rp","RUMUS","SUBTOTAL","SUSUN_g("+", ".join(f"{E}.POOL_{k}" for k in ids)+")",dim="g",fsli="Overhead armada",cat="Anggota g mengikuti urutan ini")
X("POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","RUMUS","SUBTOTAL"," + ".join(f"{E}.POOL_{k}" for k in ["ASURANSI"]+[k for k,*_ in POOLS]),fsli="Overhead armada")
X("POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","ASUMSI","TARIF",dim="g",langkah="FA FA-D",cat="Kosong untuk pool TETAP")
X("POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]",dim="g",fsli="Overhead armada")
X("POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]",dim="g",fsli="Overhead armada")
X("HARI_JALAN",2,"Unit-hari terpakai","Utilised unit-days","unit-hari","RUMUS","KUANTITAS",f"{E}.VOL_SENDIRI_V[v] / {E}.LAYANAN_HARI[v]",dim="v")
X("UTILISASI",2,"Utilisasi armada per kelas","Fleet utilisation by class","%","RUMUS","TARIF",f"{E}.HARI_JALAN[v] / {E}.UNIT_HARI_SIAP[v]",dim="v")
X("UTIL_ARMADA",2,"Utilisasi armada keseluruhan","Overall fleet utilisation","%","RUMUS","TARIF",f"JUMLAH_v({E}.HARI_JALAN[v]) / JUMLAH_v({E}.UNIT_HARI_SIAP[v])")
X("KAP_NORMAL",4,"Utilisasi kapasitas normal","Normal capacity utilisation","%","ASUMSI","TARIF",langkah="FA FA-D",cat="Dasar pembebanan overhead tetap")
X("FAKTOR_SERAP",4,"Faktor serap overhead tetap","Fixed overhead absorption factor","x","RUMUS","TARIF",f"MIN(L1.0.SATU, {E}.UTIL_ARMADA / {E}.KAP_NORMAL)")
X("TETAP_DISERAP",4,"Overhead tetap diserap layanan","Fixed overhead absorbed","Rp","RUMUS","SUBTOTAL",f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP",dim="g",fsli="Overhead armada")
X("IDLE",4,"Beban kapasitas menganggur","Idle capacity cost","Rp","RUMUS","ARUS",f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])",sifat="TETAP",fsli="Beban pokok – kapasitas menganggur",akun="IDLE")
X("LUAS_ARMADA",4,"Luas area per kelas","Floor area by class","m²","ASUMSI","KUANTITAS",dim="v",langkah="FA FA-D")
X("DRIVER_ARMADA",4,"Driver alokasi per kelas","Allocation driver by class","sesuai basis","RUMUS","KUANTITAS",f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.HARI_ORANG[v], {E}.UNIT_HARI_SIAP[v], {E}.VOL_SENDIRI_V[v], {E}.LUAS_ARMADA[v])",dim="g,v")
X("ALOKASI",4,"Alokasi pool ke kelas","Pool allocated to class","Rp","RUMUS","SUBTOTAL",f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_ARMADA[g,v] / JUMLAH_v({E}.DRIVER_ARMADA[g,v])",dim="g,v",fsli="Overhead armada")
X("OVH_ARMADA",4,"Overhead per kelas","Overhead by class","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.ALOKASI[g,v])",dim="v",fsli="Overhead armada")
X("OVH_VAR_ARMADA",4,"Overhead variabel per kelas","Variable overhead by class","Rp","RUMUS","SUBTOTAL",f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_ARMADA[g,v] / JUMLAH_v({E}.DRIVER_ARMADA[g,v]))",dim="v",fsli="Overhead armada")
X("CEK_ALOKASI",4,"Cek alokasi habis","Allocation check","Rp","CEK","MEMO",f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_v({E}.OVH_ARMADA[v]) - {E}.IDLE")
X("HPP",6,"Beban pokok per kelas","Cost of revenue by class","Rp","RUMUS","SUBTOTAL",
  f"{E}.UPAH_ARMADA[v] + {E}.BEBAN_BBM[v] + {E}.BEBAN_BAHAN_AWAT[v] + {E}.BEBAN_INPUT_LAIN[v] + {E}.BEBAN_SERVIS[v] + {E}.DARURAT[v] + {E}.BEBAN_UJ[v] + {E}.BEBAN_RUTE[v] + {E}.BEBAN_TANGANI[v] + {E}.SEWA_VENDOR[v] + {E}.DOCKING_AMORT[v] + {E}.PENY_UNIT[v] + {E}.OVH_ARMADA[v]",
  dim="v",fsli="Beban pokok penjualan")
X("HPP_GL",6,"Beban pokok menurut GL","Cost of revenue per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok penjualan",akun="HPP",src="Neraca saldo")
X("VARIANS",6,"Selisih beban pokok aktual terhadap model","Actual cost variance to model","Rp","RUMUS","ARUS",f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.HPP_GL - JUMLAH_v({E}.HPP[v]) - {E}.IDLE, L1.0.NOL)",fsli="Beban pokok – varians",akun="VARIANS",cat="Hanya bulan AKTUAL; selisih dijelaskan per kelas")
X("HPP_VAR",6,"Bagian variabel beban pokok","Variable cost of revenue","Rp","RUMUS","SUBTOTAL",
  f"{E}.UPAH_VAR_ARMADA[v] + {E}.BEBAN_BBM[v] + {E}.BEBAN_BAHAN_AWAT[v] + {E}.BEBAN_INPUT_LAIN[v] + {E}.BEBAN_UJ[v] + {E}.BEBAN_RUTE[v] + {E}.BEBAN_TANGANI[v] + {E}.SEWA_VENDOR[v] + {E}.OVH_VAR_ARMADA[v]",dim="v",fsli="Analisis")
X("HPP_UNIT",6,"Beban pokok per layanan","Cost per service","Rp/layanan","RUMUS","TARIF",f"{E}.HPP[v] / {E}.VOL_JUAL_V[v]",dim="v")
X("MARGIN_LAYANAN",6,"Margin per layanan","Margin per service","Rp/layanan","RUMUS","TARIF",f"{E}.HARGA_NETO[v] - {E}.HPP_UNIT[v]",dim="v")
X("MARGIN_PCT",6,"Margin kotor","Gross margin","%","RUMUS","TARIF",f"{E}.MARGIN_LAYANAN[v] / {E}.HARGA_NETO[v]",dim="v")
X("PDPT_HARI",6,"Pendapatan per unit-hari siap","Revenue per available unit-day","Rp/unit-hari","RUMUS","TARIF",f"JUMLAH_c({E}.PDPT_NETO[v,c]) / {E}.UNIT_HARI_SIAP[v]",dim="v")
X("HPP_HARI",6,"Beban pokok per unit-hari siap","Cost per available unit-day","Rp/unit-hari","RUMUS","TARIF",f"{E}.HPP[v] / {E}.UNIT_HARI_SIAP[v]",dim="v")
X("MARGIN_HARI",6,"Margin per unit-hari siap","Margin per available unit-day","Rp/unit-hari","RUMUS","TARIF",f"{E}.PDPT_HARI[v] - {E}.HPP_HARI[v]",dim="v")
X("HARI_MENGANGGUR",2,"Unit-hari siap tidak terpakai","Idle available unit-days","unit-hari","RUMUS","KUANTITAS",f"{E}.UNIT_HARI_SIAP[v] - {E}.HARI_JALAN[v]",dim="v")
X("HARI_OFF_TOTAL",2,"Unit-hari tidak siap","Unavailable unit-days","unit-hari","RUMUS","KUANTITAS",f"{E}.UNIT_TERSEDIA[v] * {E}.HARI_OFF[v]",dim="v")
X("HARI_TUTUP",2,"Unit-hari libur tidak beroperasi","Closed unit-days","unit-hari","RUMUS","KUANTITAS",f"{E}.UNIT_TERSEDIA[v] * (L1.1.HARI_KAL - L1.1.HARI_KERJA - {E}.HARI_LIBUR_JALAN[v])",dim="v")
X("HARI_JALAN_AKTUAL",2,"Unit-hari beroperasi menurut log perjalanan","Operated unit-days per trip log","unit-hari","AKTUAL","KUANTITAS",dim="v",langkah="FA FA-E",src="Log perjalanan dan telematika")
X("CEK_HARI_UNIT",2,"Cek unit-hari beroperasi model vs log perjalanan","Operated unit-days vs trip log check","unit-hari","CEK","MEMO",f"{E}.HARI_JALAN[v] - {E}.HARI_JALAN_AKTUAL[v]",dim="v",cat="Hanya bulan AKTUAL; selisih berarti hari beroperasi menurut model tidak sama dengan log")
X("CEK_KAP",2,"Cek kapasitas layanan","Service capacity check","layanan","CEK","MEMO",f"MIN(L1.0.NOL, {E}.KAP_LAYANAN[v] - {E}.VOL_SENDIRI_V[v])",dim="v",cat="Negatif berarti layanan melebihi kapasitas armada sendiri")

# ======================= TULIS (lapis 3 ditambahkan oleh bagian berikut) =======================

# ======================= LAPIS 3 OPS-37 ANGKUTAN TRUK =======================
def lapis3(kode):
    global TAB, F
    TAB=f"L3-{kode}"; F=f"L3.{kode.replace('-','')}"
def Z(id,bag,lid,len_,sat,tipe,ars,rumus="",**kw): R(TAB,f"{F}.{id}",bag,lid,len_,sat,tipe,ars,rumus,**kw)
S="L2.E6"
lapis3("OPS-37")
Z("ARMADA",2,"Anggota kelas armada","Fleet class members","daftar","DIMENSI","TEKS",dim="v",masuk=f"{S}.ARMADA",langkah="OP-E2.1",cat="truk engkel; truk tronton; trailer kontainer; truk tangki")
Z("KANAL",3,"Anggota kontrak dan order","Contract and order members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{S}.KANAL",langkah="OP-E1.1",cat="kontrak dedicated; order spot; muatan balik")
Z("BAHAN",5,"Anggota input operasi","Operating input members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{S}.BAHAN_OPS",langkah="OP-E3.2",cat="solar; ban; pelumas")
Z("KELOMPOK_INPUT",5,"Kelompok input","Input group","teks","ASUMSI","TEKS",dim="m",masuk=f"{S}.JENIS_INPUT",langkah="OP-E3.2",cat="Solar masuk BBM; ban dan pelumas masuk PERAWATAN")
Z("PEMBELIAN_TRUK",2,"Truk baru masuk armada","New trucks added","unit","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.UNIT_BELI",langkah="OP-E2.1")
Z("PELEPASAN_TRUK",2,"Truk dilepas","Trucks disposed","unit","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.UNIT_LEPAS",langkah="OP-E2.1")
Z("SOPIR_PER_TRUK",2,"Sopir per truk","Drivers per truck","orang/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.AWAK_UNIT",langkah="OP-E2.1")
Z("TRIP_PER_HARI",2,"Trip per hari jalan","Trips per running day","trip/hari","ASUMSI","TARIF",dim="v",masuk=f"{S}.LAYANAN_HARI",langkah="OP-E2.1")
Z("HARI_LIBUR_OPERASI",2,"Hari libur yang tetap jalan","Holidays operated","hari","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.HARI_LIBUR_JALAN",langkah="OP-E2.1")
Z("HARI_SERVIS",2,"Hari truk tidak jalan karena servis","Service-off days","hari","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.HARI_OFF",langkah="OP-E7.3")
Z("VOL_TRIP",3,"Trip terjual","Trips sold","trip","ASUMSI","KUANTITAS",dim="v,c",masuk=f"{S}.VOL_LAYANAN",langkah="OP-E1.1",src="Order angkut")
Z("TONASE_TRIP",3,"Tonase per trip","Tonnage per trip","t/trip","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.MUATAN_LAYANAN",langkah="OP-E1.1; OP-E3.3")
Z("KAP_TONASE",2,"Kapasitas muat truk","Truck load capacity","t","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.KAP_MUATAN",langkah="OP-E3.3")
Z("JARAK_TRIP",5,"Jarak bermuatan per trip","Loaded distance per trip","km/trip","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.JARAK_LAYANAN",langkah="OP-E1.1; OP-E4.1")
Z("TARIF_TON",3,"Tarif per ton","Rate per tonne","Rp/t","ASUMSI","TARIF",dim="v,c",langkah="OP-E1.2")
Z("TARIF_TRIP_KONTRAK",3,"Tarif per trip kontrak","Contract rate per trip","Rp/trip","ASUMSI","TARIF",dim="v,c",langkah="OP-E1.2",cat="Diisi bila kontrak per trip; kosong bila per ton")
Z("HARGA_TRIP",3,"Tarif per trip","Rate per trip","Rp/trip","RUMUS","TARIF",f"JIKA(KOSONG({F}.TARIF_TRIP_KONTRAK[v,c]), {F}.TARIF_TON[v,c] * {S}.MUATAN_EFEKTIF[v,c], {F}.TARIF_TRIP_KONTRAK[v,c])",dim="v,c",masuk=f"{S}.HARGA",ue="rev",fref="F1",langkah="OP-E1.2; OP-E5.4")
Z("SURCHARGE_TRIP",3,"Surcharge BBM per trip","Fuel surcharge per trip","Rp/trip","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.TAMBAHAN_UNIT",langkah="OP-E1.4")
Z("SHARE_SURCHARGE",3,"Porsi BBM yang diteruskan ke pelanggan","Fuel pass-through share","%","RUMUS","TARIF",f"JUMLAH_c({S}.PDPT_TAMBAHAN[v,c]) / {S}.BEBAN_BBM[v]",dim="v",langkah="OP-E1.4")
Z("PORSI_VENDOR",3,"Porsi trip dengan truk vendor","Vendor trip share","%","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.SUBKON_PCT",langkah="OP-E2.4")
Z("TARIF_VENDOR_TRIP",5,"Tarif vendor per trip","Vendor rate per trip","Rp/trip","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.TARIF_VENDOR",ue="vend",fref="F4",langkah="OP-E2.4")
Z("MARGIN_VENDOR_TRIP",3,"Margin trip vendor","Vendor trip margin","Rp/trip","RUMUS","TARIF",f"{S}.HARGA_BP[v,c] - {S}.TARIF_VENDOR[v,c]",dim="v,c",langkah="OP-E2.4")
Z("UJ_TRIP",5,"Uang jalan dan tol per trip","Allowance and toll per trip","Rp/trip","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.UJ_LAYANAN",ue="uj",fref="F3",langkah="OP-E3.1")
Z("HARI_KASBON_SOPIR",14,"Hari kasbon belum dipertanggungjawabkan","Advance outstanding days","hari","ASUMSI","KUANTITAS",masuk=f"{S}.HARI_KASBON",fref="F7",langkah="OP-E3.1")
Z("KASBON_BUKU",14,"Saldo kasbon menurut buku","Advance balance per ledger","Rp","AKTUAL","SALDO",fsli="Uang muka operasional",akun="ARM_UM_OPS",langkah="OP-E3.1",src="Buku kasbon sopir")
Z("CEK_KASBON",14,"Cek kasbon model vs buku","Advance balance check","Rp","CEK","MEMO",f"{S}.KASBON_SALDO - {F}.KASBON_BUKU",tie="T3",langkah="OP-E3.1",cat="Harus kosong setelah trip ditutup")
Z("PREMI_SOPIR_TRIP",9,"Premi sopir per trip","Driver premium per trip","Rp/trip","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.PREMI_LAYANAN",langkah="OP-E3.1")
Z("UPAH_TRIP",9,"Upah sopir per trip","Driver cost per trip","Rp/trip","RUMUS","TARIF",f"{S}.UPAH_ARMADA[v] / {S}.VOL_JUAL_V[v]",dim="v",ue="drv",langkah="OP-E3.1")
Z("KONSUMSI_BBM",6,"Solar per km","Diesel per km","liter/km","ASUMSI","TARIF",dim="v",masuk=f"{S}.STANDAR[v,m=solar]",langkah="OP-E3.2; OP-E4.4")
Z("HARGA_SOLAR",6,"Harga solar","Diesel price","Rp/liter","ASUMSI","TARIF",masuk=f"{S}.HARGA_LOKAL[m=solar]",langkah="OP-E3.2")
Z("BBM_TRIP",6,"BBM per trip","Fuel per trip","Rp/trip","RUMUS","TARIF",f"{F}.JARAK_TRIP[v,c] / (L1.0.SATU - {S}.KOSONG_PCT[v]) * {S}.STANDAR[v,m=solar] * {S}.HARGA_RATA[m=solar]",dim="v,c",ue="fuel",fref="F2",langkah="OP-E3.2; OP-E4.4")
Z("LITER_VOUCHER",6,"Liter solar menurut voucher","Diesel litres per voucher","liter","AKTUAL","KUANTITAS",dim="v",langkah="OP-E4.4",src="Voucher BBM")
Z("KM_GPS",6,"Km menurut pelacak","Distance per tracker","km","AKTUAL","KUANTITAS",dim="v",langkah="OP-E4.1",src="Data pelacak GPS")
Z("CEK_BBM_KM",6,"Cek solar per km vs standar","Diesel per km check","liter/km","CEK","MEMO",f"{F}.LITER_VOUCHER[v] / {F}.KM_GPS[v] - {S}.STANDAR[v,m=solar]",dim="v",tie="T2",langkah="OP-E4.4")
Z("JAM_JALAN_TRIP",5,"Jam jalan per trip","Driving hours per trip","jam/trip","ASUMSI","TARIF",dim="v,c",langkah="OP-E4.1")
Z("JAM_HENTI_TRIP",5,"Jam henti per trip","Stop hours per trip","jam/trip","ASUMSI","TARIF",dim="v,c",langkah="OP-E4.1")
Z("JAM_AWAK_TRIP",9,"Jam awak per trip","Crew hours per trip","jam/trip","RUMUS","TARIF",f"{F}.JAM_JALAN_TRIP[v,c] + {F}.JAM_HENTI_TRIP[v,c]",dim="v,c",masuk=f"{S}.JAM_ORANG_LAYANAN",langkah="OP-E4.1")
Z("KECEPATAN",5,"Kecepatan rata-rata","Average speed","km/jam","RUMUS","TARIF",f"{F}.JARAK_TRIP[v,c] / {F}.JAM_JALAN_TRIP[v,c]",dim="v,c",langkah="OP-E4.1")
Z("DARURAT_JALAN",5,"Biaya darurat di jalan","On-road emergency cost","Rp","ASUMSI","ARUS",dim="v",masuk=f"{S}.DARURAT",langkah="OP-E4.3",fsli="Beban pokok – perbaikan darurat",akun="ARM_DARURAT")
Z("KLAIM_ASURANSI_PCT",14,"Porsi biaya darurat yang diklaim","Claimed share of emergency cost","%","ASUMSI","TARIF",dim="v",masuk=f"{S}.KLAIM_PULIH_PCT",langkah="OP-E4.3")
Z("HARI_KLAIM_ASURANSI",14,"Hari klaim asuransi cair","Insurance claim days","hari","ASUMSI","KUANTITAS",masuk=f"{S}.HARI_KLAIM",langkah="OP-E4.3")
Z("SUSUT_PCT",6,"Susut muatan","Cargo shrinkage","%","ASUMSI","TARIF",dim="v,c",langkah="OP-E5.1")
Z("PORSI_TANGGUNG",3,"Rasio klaim terhadap tarif per satuan susut","Claim ratio per shrinkage unit","x","ASUMSI","TARIF",dim="v,c",langkah="OP-E5.3")
Z("KLAIM_SUSUT_PCT",3,"Klaim susut terhadap pendapatan","Shrinkage claim ratio","%","RUMUS","TARIF",f"{F}.SUSUT_PCT[v,c] * {F}.PORSI_TANGGUNG[v,c]",dim="v,c",masuk=f"{S}.KLAIM_PCT",langkah="OP-E5.1; OP-E5.3")
Z("TON_BONGKAR",6,"Tonase bongkar per trip","Unloaded tonnage per trip","t/trip","RUMUS","TARIF",f"{F}.TONASE_TRIP[v,c] * (L1.0.SATU - {F}.SUSUT_PCT[v,c])",dim="v,c",langkah="OP-E5.1")
Z("LF",3,"Muatan terhadap kapasitas truk","Load factor","%","RUMUS","TARIF",f"{F}.TON_BONGKAR[v,c] / {S}.KAP_MUATAN[v]",dim="v,c",ue="lf",langkah="OP-E3.3; OP-E5.1")
Z("TRIP_FAKTUR",3,"Trip ditagih menurut faktur","Trips invoiced","trip","AKTUAL","KUANTITAS",dim="c",langkah="OP-E5.4",src="Faktur R2C")
Z("CEK_TRIP_FAKTUR",3,"Cek trip POD vs faktur","POD vs invoice trip check","trip","CEK","MEMO",f"JUMLAH_v({S}.VOL_BP[v,c]) - {F}.TRIP_FAKTUR[c]",dim="c",tie="T1",langkah="OP-E5.4; OP-E2.5")
Z("PIUTANG_POD",14,"Piutang trip POD belum tertagih","POD receivables","Rp","RUMUS","MEMO",f"JUMLAH_c(L1.14.PIUTANG[c])",fsli="Piutang usaha",fref="F8",langkah="OP-E5.4")
Z("ORDER_BALIK_PCT",3,"Porsi perjalanan balik yang dapat muatan","Backhaul loaded share","%","ASUMSI","TARIF",dim="v",langkah="OP-E6.1")
Z("PORSI_JARAK_BALIK",5,"Porsi jarak perjalanan balik","Return-leg distance share","%","ASUMSI","TARIF",dim="v",langkah="OP-E6.4")
Z("KOSONG_BALIK",5,"Porsi jarak kosong","Empty distance share","%","RUMUS","TARIF",f"{F}.PORSI_JARAK_BALIK[v] * (L1.0.SATU - {F}.ORDER_BALIK_PCT[v])",dim="v",masuk=f"{S}.KOSONG_PCT",langkah="OP-E6.4")
Z("KAKI_KOSONG",5,"Kaki kosong","Empty leg share","%","RUMUS","TARIF",f"{S}.JARAK_KOSONG[v] / {S}.JARAK_TOTAL[v]",dim="v",ue="empty",langkah="OP-E6.4")
Z("PDPT_PER_KM",3,"Pendapatan per km total","Revenue per total km","Rp/km","RUMUS","TARIF",f"JUMLAH_c({S}.PDPT_NETO[v,c]) / {S}.JARAK_TOTAL[v]",dim="v",langkah="OP-E6.5")
Z("BIAYA_SERVIS_EVENT",5,"Biaya per kejadian servis","Cost per service event","Rp/servis","ASUMSI","TARIF",dim="v",langkah="OP-E7.2")
Z("KM_INTERVAL_SERVIS",5,"Km antar servis","Km between services","km/servis","ASUMSI","TARIF",dim="v",langkah="OP-E7.1")
Z("SERVIS_KM",5,"Servis dan suku cadang per km","Service and parts per km","Rp/km","RUMUS","TARIF",f"{F}.BIAYA_SERVIS_EVENT[v] / {F}.KM_INTERVAL_SERVIS[v]",dim="v",masuk=f"{S}.SERVIS_KM",langkah="OP-E7.1; OP-E7.2")
Z("JUMLAH_BAN",5,"Ban terpasang per truk","Tyres per truck","ban/unit","ASUMSI","TARIF",dim="v",langkah="OP-E7.2")
Z("UMUR_BAN_KM",5,"Umur ban","Tyre life","km/ban","ASUMSI","TARIF",dim="v",langkah="OP-E7.2")
Z("BAN_PER_KM",5,"Ban per km","Tyres per km","ban/km","RUMUS","TARIF",f"{F}.JUMLAH_BAN[v] / {F}.UMUR_BAN_KM[v]",dim="v",masuk=f"{S}.STANDAR[v,m=ban]",langkah="OP-E7.2")
Z("HARGA_BAN",5,"Harga ban","Tyre price","Rp/ban","ASUMSI","TARIF",masuk=f"{S}.HARGA_LOKAL[m=ban]",langkah="OP-E7.2")
Z("BAN_KM",5,"Ban per km dalam rupiah","Tyre cost per km","Rp/km","RUMUS","TARIF",f"{S}.STANDAR[v,m=ban] * {S}.HARGA_RATA[m=ban]",dim="v",langkah="OP-E7.2")
Z("PENY_KM",11,"Penyusutan armada per km","Depreciation per km","Rp/km","RUMUS","TARIF",f"{S}.ALOKASI[g=penyusutan armada,v] / {S}.JARAK_TOTAL[v]",dim="v",fref="F6",langkah="OP-E7.4")
Z("MT_KM",5,"Ban, servis, penyusutan per km","Tyre, service, depreciation per km","Rp/km","RUMUS","TARIF",f"{F}.BAN_KM[v] + {S}.SERVIS_KM[v] + {F}.PENY_KM[v]",dim="v",ue="mt",fref="F5",langkah="OP-E7.2; OP-E7.4")
Z("BIAYA_TRIP",6,"Biaya per trip","Cost per trip","Rp/trip","RUMUS","TARIF",f"{S}.HPP_UNIT[v]",dim="v",ue="cost",langkah="OP-E5.4")
Z("MARGIN_TRIP",6,"Margin per trip","Trip margin","Rp/trip","RUMUS","TARIF",f"{S}.MARGIN_LAYANAN[v]",dim="v",ue="m",langkah="OP-E5.4")
Z("TRIP_PER_TRUK",2,"Trip per truk per bulan","Trips per truck-month","trip/unit","RUMUS","TARIF",f"{S}.VOL_SENDIRI_V[v] / {S}.UNIT_TERSEDIA[v]",dim="v",ue="eff",langkah="OP-E2.1; OP-E7.3")

# ======================= LAPIS 3 OPS-38 PELAYARAN DAN TONGKANG =======================
lapis3("OPS-38")
Z("ARMADA",2,"Anggota kelas kapal","Vessel class members","daftar","DIMENSI","TEKS",dim="v",masuk=f"{S}.ARMADA",langkah="OP-E2.1",cat="tug dan tongkang; kapal kontainer; kapal kargo umum")
Z("KANAL",3,"Anggota kontrak angkut","Freight contract members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{S}.KANAL",langkah="OP-E1.1",cat="kontrak angkut per ton; sewa berjangka per hari; voyage spot")
Z("BAHAN",5,"Anggota input operasi","Operating input members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{S}.BAHAN_OPS",langkah="OP-E2.3",cat="bunker; pelumas")
Z("KELOMPOK_INPUT",5,"Kelompok input","Input group","teks","ASUMSI","TEKS",dim="m",masuk=f"{S}.JENIS_INPUT",langkah="OP-E2.3",cat="Bunker masuk BBM; pelumas masuk PERAWATAN")
Z("PEMBELIAN_KAPAL",2,"Kapal baru masuk armada","Vessels added","unit","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.UNIT_BELI",langkah="OP-E2.1")
Z("PELEPASAN_KAPAL",2,"Kapal dilepas","Vessels disposed","unit","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.UNIT_LEPAS",langkah="OP-E2.1")
Z("AWAK_PER_KAPAL",2,"Awak per kapal","Crew per vessel","orang/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.AWAK_UNIT",langkah="OP-E2.1")
Z("HARI_LIBUR_OPERASI",2,"Hari libur yang tetap berlayar","Holidays operated","hari","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.HARI_LIBUR_JALAN",langkah="OP-E2.1")
Z("VOL_VOYAGE",3,"Voyage terjual","Voyages sold","voyage","ASUMSI","KUANTITAS",dim="v,c",masuk=f"{S}.VOL_LAYANAN",langkah="OP-E1.1",src="Kontrak angkut")
Z("TON_MUAT",3,"Tonase muat per voyage","Loaded tonnage per voyage","t/voyage","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.MUATAN_LAYANAN",langkah="OP-E1.1; OP-E3.2")
Z("KAP_TON",2,"Kapasitas muat kapal","Vessel load capacity","t","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.KAP_MUATAN",langkah="OP-E3.2")
Z("TARIF_TON",3,"Tarif per ton","Rate per tonne","Rp/t","ASUMSI","TARIF",dim="v,c",langkah="OP-E1.4")
Z("TARIF_SEWA_HARI",3,"Tarif sewa per hari","Charter rate per day","Rp/hari","ASUMSI","TARIF",dim="v,c",langkah="OP-E1.3",cat="Diisi untuk sewa berjangka; kosong untuk kontrak per ton")
Z("JAM_PER_HARI",2,"Jam per hari kalender","Hours per day","jam/hari","ASUMSI","TARIF",langkah="OP-E3.3",cat="Konversi jam ke hari")
Z("MIL_VOYAGE",5,"Mil per voyage","Miles per voyage","mil","ASUMSI","TARIF",dim="v,c",langkah="OP-E4.1")
Z("MIL_PER_HARI",5,"Mil per hari layar","Miles per sailing day","mil/hari","ASUMSI","TARIF",dim="v",langkah="OP-E4.1")
Z("HARI_LAYAR",5,"Hari layar per voyage","Sailing days per voyage","hari","RUMUS","TARIF",f"{F}.MIL_VOYAGE[v,c] / {F}.MIL_PER_HARI[v]",dim="v,c",masuk=f"{S}.JARAK_LAYANAN",langkah="OP-E4.1")
Z("BALLAST_PCT",5,"Porsi hari layar tanpa muatan","Ballast share of sailing","%","ASUMSI","TARIF",dim="v",masuk=f"{S}.KOSONG_PCT",langkah="OP-E4.1")
Z("JAM_NOR",5,"Jam dari NOR sampai mulai muat","Hours from NOR to loading start","jam","ASUMSI","TARIF",dim="v,c",langkah="OP-E3.1")
Z("JAM_MUAT",5,"Jam muat","Loading hours","jam","ASUMSI","TARIF",dim="v,c",langkah="OP-E3.3")
Z("JAM_TUNGGU",5,"Jam tunggu","Waiting hours","jam","ASUMSI","TARIF",dim="v,c",langkah="OP-E3.3")
Z("JAM_BONGKAR",5,"Jam bongkar","Discharge hours","jam","ASUMSI","TARIF",dim="v,c",langkah="OP-E5.2")
Z("JAM_TUNDA",5,"Jam tunda","Towing delay hours","jam","ASUMSI","TARIF",dim="v,c",langkah="OP-E4.3")
Z("HARI_PELABUHAN",5,"Hari pelabuhan per voyage","Port days per voyage","hari","RUMUS","TARIF",f"({F}.JAM_NOR[v,c] + {F}.JAM_MUAT[v,c] + {F}.JAM_TUNGGU[v,c] + {F}.JAM_BONGKAR[v,c]) / {F}.JAM_PER_HARI",dim="v,c",langkah="OP-E3.3")
Z("HARI_TUNDA",5,"Hari tunda per voyage","Delay days per voyage","hari","RUMUS","TARIF",f"{F}.JAM_TUNDA[v,c] / {F}.JAM_PER_HARI",dim="v,c",langkah="OP-E4.3")
Z("HARI_VOYAGE",5,"Hari voyage","Voyage days","hari","RUMUS","TARIF",f"{F}.HARI_LAYAR[v,c] + {F}.HARI_PELABUHAN[v,c] + {F}.HARI_TUNDA[v,c]",dim="v,c",ue="days",langkah="OP-E3.3; OP-E4.3")
Z("HARI_VOYAGE_RATA",5,"Hari voyage rata-rata tertimbang","Weighted average voyage days","hari","RUMUS","TARIF",f"JUMLAH_c({S}.VOL_SENDIRI[v,c] * {F}.HARI_VOYAGE[v,c]) / {S}.VOL_SENDIRI_V[v]",dim="v",langkah="OP-E2.2")
Z("VOYAGE_PER_HARI",2,"Voyage per hari kapal","Voyages per vessel-day","voyage/hari","RUMUS","TARIF",f"L1.0.SATU / {F}.HARI_VOYAGE_RATA[v]",dim="v",masuk=f"{S}.LAYANAN_HARI",langkah="OP-E2.2")
Z("HARGA_VOYAGE",3,"Freight atau sewa per voyage","Freight or hire per voyage","Rp/voyage","RUMUS","TARIF",f"JIKA(KOSONG({F}.TARIF_SEWA_HARI[v,c]), {F}.TARIF_TON[v,c] * {S}.MUATAN_EFEKTIF[v,c], {F}.TARIF_SEWA_HARI[v,c] * {F}.HARI_VOYAGE[v,c])",dim="v,c",masuk=f"{S}.HARGA",ue="fr",fref="F1",langkah="OP-E1.3; OP-E1.4; OP-E5.5")
Z("JAM_IZIN",3,"Laytime yang diizinkan","Allowed laytime","jam","ASUMSI","TARIF",dim="v,c",langkah="OP-E1.4")
Z("LAYTIME_PAKAI",3,"Laytime terpakai","Laytime used","jam","RUMUS","TARIF",f"{F}.JAM_NOR[v,c] + {F}.JAM_MUAT[v,c] + {F}.JAM_TUNGGU[v,c] + {F}.JAM_BONGKAR[v,c]",dim="v,c",langkah="OP-E5.2")
Z("JAM_LEWAT_LAYTIME",3,"Jam melewati laytime","Hours beyond laytime","jam","RUMUS","TARIF",f"MAKS(L1.0.NOL, {F}.LAYTIME_PAKAI[v,c] - {F}.JAM_IZIN[v,c])",dim="v,c",masuk=f"{S}.JAM_LEWAT",langkah="OP-E5.2")
Z("TARIF_DEM_HARI",3,"Tarif demurrage per hari","Demurrage rate per day","Rp/hari","ASUMSI","TARIF",dim="v,c",langkah="OP-E1.4")
Z("TARIF_DEM_JAM",3,"Tarif demurrage per jam","Demurrage rate per hour","Rp/jam","RUMUS","TARIF",f"{F}.TARIF_DEM_HARI[v,c] / {F}.JAM_PER_HARI",dim="v,c",masuk=f"{S}.TARIF_JAM_LEWAT",langkah="OP-E5.4")
Z("DEMURRAGE_VOYAGE",3,"Demurrage per voyage","Demurrage charge per voyage","Rp/voyage","RUMUS","TARIF",f"{S}.JAM_LEWAT[v,c] * {S}.TARIF_JAM_LEWAT[v,c]",dim="v,c",ue="dem",fref="F2",langkah="OP-E5.4")
Z("JAM_OFF_HIRE",2,"Jam off-hire per kapal per bulan","Off-hire hours per vessel-month","jam","ASUMSI","TARIF",dim="v",langkah="OP-E4.3")
Z("HARI_DOCKING",2,"Hari docking per kapal per bulan","Dry-dock days per vessel-month","hari","ASUMSI","TARIF",dim="v",langkah="OP-E6.2")
Z("HARI_TIDAK_SIAP",2,"Hari kapal tidak siap","Vessel unavailable days","hari","RUMUS","TARIF",f"{F}.JAM_OFF_HIRE[v] / {F}.JAM_PER_HARI + {F}.HARI_DOCKING[v]",dim="v",masuk=f"{S}.HARI_OFF",langkah="OP-E4.3; OP-E6.2")
Z("BBM_PER_HARI",6,"Bunker per hari layar","Bunker per sailing day","ton/hari","ASUMSI","TARIF",dim="v",masuk=f"{S}.STANDAR[v,m=bunker]",langkah="OP-E2.2; OP-E4.1")
Z("HARGA_BUNKER",6,"Harga bunker","Bunker price","Rp/ton","ASUMSI","TARIF",masuk=f"{S}.HARGA_LOKAL[m=bunker]",langkah="OP-E2.2")
Z("HARI_ROB",6,"Hari stok bunker di kapal","ROB days","hari","ASUMSI","KUANTITAS",dim="m",masuk=f"{S}.DIO_INPUT",langkah="OP-E2.3")
Z("PELABUHAN_VOYAGE",5,"Biaya pelabuhan dan agen per voyage","Port and agency cost per voyage","Rp/voyage","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.RUTE_LAYANAN",fref="F4",langkah="OP-E2.4; OP-E5.5")
Z("BBM_VOYAGE",6,"BBM per voyage","Fuel per voyage","Rp/voyage","RUMUS","TARIF",f"{F}.HARI_LAYAR[v,c] / (L1.0.SATU - {S}.KOSONG_PCT[v]) * {S}.STANDAR[v,m=bunker] * {S}.HARGA_RATA[m=bunker]",dim="v,c",fref="F3",langkah="OP-E2.4; OP-E4.1")
Z("BIAYA_VOYAGE",6,"Biaya voyage","Voyage cost","Rp/voyage","RUMUS","TARIF",f"{F}.BBM_VOYAGE[v,c] + {S}.RUTE_LAYANAN[v,c]",dim="v,c",ue="vc",langkah="OP-E2.4; OP-E4.1")
Z("SUSUT_PCT",6,"Susut muatan","Cargo shortage","%","ASUMSI","TARIF",dim="v,c",langkah="OP-E5.1")
Z("PORSI_TANGGUNG",3,"Rasio klaim terhadap freight per satuan susut","Claim ratio per shortage unit","x","ASUMSI","TARIF",dim="v,c",langkah="OP-E5.1")
Z("KLAIM_SUSUT_PCT",3,"Klaim susut terhadap pendapatan","Shortage claim ratio","%","RUMUS","TARIF",f"{F}.SUSUT_PCT[v,c] * {F}.PORSI_TANGGUNG[v,c]",dim="v,c",masuk=f"{S}.KLAIM_PCT",langkah="OP-E5.1")
Z("TON_BONGKAR",6,"Tonase bongkar per voyage","Discharged tonnage per voyage","t/voyage","RUMUS","TARIF",f"{F}.TON_MUAT[v,c] * (L1.0.SATU - {F}.SUSUT_PCT[v,c])",dim="v,c",langkah="OP-E5.1")
Z("SERVIS_BULAN_KAPAL",5,"Perawatan kapal per bulan","Vessel upkeep per month","Rp/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.SERVIS_BULAN_UNIT",langkah="OP-E6.3")
Z("PREMI_KAPAL",5,"Premi asuransi kapal per tahun","Hull insurance premium per year","Rp/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.PREMI_UNIT_TAHUN",langkah="OP-E6.3")
Z("ANGGARAN_DOCKING",11,"Anggaran docking","Dry-dock budget","Rp","ASUMSI","ARUS",dim="v",masuk=f"{S}.DOCKING_BAYAR",langkah="OP-E6.1",fsli="Aset tetap – biaya docking",akun="ARM_DOCKING")
Z("INTERVAL_DOCK",11,"Interval manfaat docking","Dry-dock interval","bulan","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.INTERVAL_DOCKING",langkah="OP-E6.3")
Z("DOCKING_DIKAPITALISASI",11,"Saldo docking dikapitalisasi","Capitalised dry-dock balance","Rp","RUMUS","MEMO",f"JUMLAH_v({S}.DOCKING_SALDO[v])",fsli="Aset tetap – kapal dan biaya docking",fref="F7",langkah="OP-E6.2")
Z("AWAK_HARI",9,"Gaji awak per hari kapal","Crew cost per vessel-day","Rp/unit-hari","RUMUS","TARIF",f"{S}.UPAH_ARMADA[v] / {S}.UNIT_HARI_SIAP[v]",dim="v",fref="F5",langkah="PAY P-A")
Z("PENY_HARI",11,"Penyusutan kapal dan docking per hari","Vessel and dock depreciation per day","Rp/unit-hari","RUMUS","TARIF",f"({S}.ALOKASI[g=penyusutan armada,v] + {S}.DOCKING_AMORT[v]) / {S}.UNIT_HARI_SIAP[v]",dim="v",fref="F6",langkah="OP-E6.3")
Z("BIAYA_KAPAL_HARI",6,"Biaya kapal per hari","Vessel cost per day","Rp/unit-hari","RUMUS","TARIF",f"({S}.UPAH_ARMADA[v] + {S}.BEBAN_SERVIS[v] + {S}.OVH_ARMADA[v] + {S}.DOCKING_AMORT[v]) / {S}.UNIT_HARI_SIAP[v]",dim="v",ue="kc",langkah="OP-E6.3")
Z("TCE_HARI",6,"TCE per hari voyage","TCE per voyage day","Rp/hari","RUMUS","TARIF",f"(JUMLAH_c({S}.PDPT_KOTOR[v,c] + {S}.PDPT_TAMBAHAN[v,c] + {S}.PDPT_LEWAT[v,c]) - {S}.BEBAN_BBM[v] - {S}.BEBAN_RUTE[v]) / {S}.HARI_JALAN[v]",dim="v",ue="tce",langkah="OP-E2.2; OP-E5.5")
Z("TCE_AKTUAL",6,"TCE aktual per hari","Actual TCE per day","Rp/hari","AKTUAL","TARIF",dim="v",langkah="OP-E4.4",src="Voyage account dan laporan noon")
Z("CEK_TCE",6,"Cek TCE estimasi vs aktual","TCE estimate vs actual check","Rp/hari","CEK","MEMO",f"{F}.TCE_HARI[v] - {F}.TCE_AKTUAL[v]",dim="v",langkah="OP-E4.4")
Z("UTIL_KALENDER",2,"Hari kapal bekerja terhadap kalender","Working days over calendar","%","RUMUS","TARIF",f"{S}.HARI_JALAN[v] / ({S}.UNIT_TERSEDIA[v] * L1.1.HARI_KAL)",dim="v",ue="util",langkah="OP-E4.3; OP-E6.2")
Z("MARGIN_HARI_KAPAL",6,"Margin per hari kapal","Margin per vessel-day","Rp/unit-hari","RUMUS","TARIF",f"{S}.MARGIN_HARI[v]",dim="v",ue="m",langkah="OP-E5.5")
Z("VOYAGE_FAKTUR",3,"Voyage ditagih menurut faktur","Voyages invoiced","voyage","AKTUAL","KUANTITAS",dim="c",langkah="OP-E5.5",src="Faktur R2C")
Z("CEK_VOYAGE_FAKTUR",3,"Cek voyage ditutup vs faktur","Closed vs invoiced voyage check","voyage","CEK","MEMO",f"JUMLAH_v({S}.VOL_BP[v,c]) - {F}.VOYAGE_FAKTUR[c]",dim="c",tie="T1",langkah="OP-E5.5")
Z("HARI_KERJA_AKTUAL",2,"Hari kapal bekerja menurut voyage account","Vessel working days per voyage account","unit-hari","AKTUAL","KUANTITAS",dim="v",langkah="OP-E4.1",src="Voyage account dan laporan noon")
Z("CEK_HARI_KAPAL",2,"Cek hari kapal bekerja model vs voyage account","Vessel working days vs voyage account check","unit-hari","CEK","MEMO",f"{S}.HARI_JALAN[v] - {F}.HARI_KERJA_AKTUAL[v]",dim="v",tie="T2",langkah="OP-E6.2")
Z("BBM_NOON",6,"Bunker terpakai menurut laporan noon","Bunker used per noon report","satuan","AKTUAL","KUANTITAS",dim="m",langkah="OP-E4.1",src="Laporan noon")
Z("CEK_BBM_NOON",6,"Cek bunker model vs noon","Bunker usage check","satuan","CEK","MEMO",f"{S}.PAKAI_M[m] - {F}.BBM_NOON[m]",dim="m",tie="T3",langkah="OP-E4.1")
Z("PIUTANG_VOYAGE",14,"Piutang voyage ditutup belum tertagih","Closed voyage receivables","Rp","RUMUS","MEMO","JUMLAH_c(L1.14.PIUTANG[c])",fsli="Piutang usaha",fref="F8",langkah="OP-E5.5")

# ======================= LAPIS 3 OPS-41 BUS DAN RENTAL MOBIL =======================
lapis3("OPS-41")
Z("ARMADA",2,"Anggota kelas unit","Unit class members","daftar","DIMENSI","TEKS",dim="v",masuk=f"{S}.ARMADA",langkah="OP-E1.1",cat="mobil penumpang; minibus dan van; bus pariwisata")
Z("KANAL",3,"Anggota jenis sewa","Rental type members","daftar","DIMENSI","TEKS",dim="c",masuk=f"{S}.KANAL",langkah="OP-E2.1",cat="kontrak korporat; sewa harian; sewa dengan sopir; shuttle karyawan")
Z("BAHAN",5,"Anggota input operasi","Operating input members","daftar","DIMENSI","TEKS",dim="m",masuk=f"{S}.BAHAN_OPS",langkah="OP-E3.1",cat="bahan bakar; ban; pelumas")
Z("KELOMPOK_INPUT",5,"Kelompok input","Input group","teks","ASUMSI","TEKS",dim="m",masuk=f"{S}.JENIS_INPUT",langkah="OP-E3.1",cat="Bahan bakar masuk BBM; ban dan pelumas masuk PERAWATAN")
Z("PEMBELIAN_UNIT",2,"Unit baru dibeli","Units purchased","unit","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.UNIT_BELI",langkah="OP-E1.1")
Z("HARGA_BELI_UNIT",11,"Harga beli per unit dari diler","Dealer purchase price per unit","Rp/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.HARGA_UNIT",langkah="OP-E1.2")
Z("UMUR_EKONOMIS",11,"Umur ekonomis unit baru","Economic life of new units","bulan","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.UMUR_UNIT",langkah="OP-E1.4")
Z("HARGA_JUAL_LEPAS",11,"Harga jual unit saat dilepas","Resale price per unit","Rp/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.HASIL_LEPAS_UNIT",langkah="OP-E7.2")
Z("UMUR_LEPAS",2,"Umur unit saat dilepas","Unit age at disposal","bulan","ASUMSI","KUANTITAS",dim="v",langkah="OP-E7.1")
Z("KM_LEPAS",2,"Km odometer saat dilepas","Odometer at disposal","km","ASUMSI","KUANTITAS",dim="v",langkah="OP-E7.1")
Z("KM_ODO_BULAN",2,"Km odometer per unit per bulan","Odometer km per unit-month","km","ASUMSI","KUANTITAS",dim="v",langkah="OP-E3.1")
Z("UMUR_EFEKTIF",2,"Umur sampai dilepas","Months to disposal","bulan","RUMUS","KUANTITAS",f"MIN({F}.UMUR_LEPAS[v], {F}.KM_LEPAS[v] / {F}.KM_ODO_BULAN[v])",dim="v",langkah="OP-E7.1")
Z("PELEPASAN_UNIT",2,"Unit dilepas per bulan","Units disposed per month","unit","RUMUS","KUANTITAS",f"{S}.UNIT_TERSEDIA[v] / {F}.UMUR_EFEKTIF[v]",dim="v",masuk=f"{S}.UNIT_LEPAS",langkah="OP-E7.1")
Z("CADANGAN_PCT",2,"Porsi unit cadangan","Reserve unit share","%","ASUMSI","TARIF",dim="v",langkah="OP-E5.3")
Z("PORSI_UNIT",3,"Porsi unit yang dijual ke tiap jenis sewa","Fleet share by rental type","%","ASUMSI","TARIF",dim="v,c",langkah="OP-E2.1")
Z("UNIT_JUAL",2,"Unit yang dapat disewakan","Rentable units","unit","RUMUS","KUANTITAS",f"{S}.UNIT_TERSEDIA[v] * (L1.0.SATU - {F}.CADANGAN_PCT[v])",dim="v",langkah="OP-E5.3")
Z("UNIT_TERSEWA",3,"Unit tersewa per jenis sewa","Rented units by type","unit","RUMUS","KUANTITAS",f"{F}.UNIT_JUAL[v] * {F}.PORSI_UNIT[v,c]",dim="v,c",langkah="OP-E2.1")
Z("DURASI_KONTRAK",3,"Durasi kontrak","Contract duration","bulan","ASUMSI","KUANTITAS",dim="c",langkah="OP-E2.1")
Z("HARI_JEDA",3,"Hari menganggur antar sewa","Idle days between rentals","hari","ASUMSI","KUANTITAS",dim="c",langkah="OP-E6.4")
Z("UTIL_KONTRAK",3,"Porsi hari tersewa dalam kontrak","Rented share within contract","%","RUMUS","TARIF",f"L1.0.SATU - {F}.HARI_JEDA[c] / ({F}.DURASI_KONTRAK[c] * L1.1.HARI_KAL)",dim="c",langkah="OP-E2.1; OP-E6.4")
Z("VOL_HARI_SEWA",3,"Hari unit tersewa","Rented unit-days","layanan","RUMUS","KUANTITAS",f"{F}.UNIT_TERSEWA[v,c] * L1.1.HARI_KAL * {F}.UTIL_KONTRAK[c]",dim="v,c",masuk=f"{S}.VOL_LAYANAN",ue="util",langkah="OP-E2.1; OP-E6.4")
Z("HARI_SERVIS",2,"Hari unit tidak siap karena servis","Service-off days","hari","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.HARI_OFF",langkah="OP-E5.4")
Z("HARI_LIBUR_OPERASI",2,"Hari libur yang tetap disewakan","Holidays rented","hari","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.HARI_LIBUR_JALAN",langkah="OP-E2.1")
Z("TARIF_BULAN",3,"Tarif sewa per unit per bulan","Monthly rate per unit","Rp/unit","ASUMSI","TARIF",dim="v,c",langkah="OP-E2.3")
Z("TARIF_HARI",3,"Tarif sewa per hari","Daily rate","Rp/hari","ASUMSI","TARIF",dim="v,c",langkah="OP-E2.4")
Z("HARGA_HARI",3,"Tarif per hari unit tersewa","Rate per rented unit-day","Rp/hari","RUMUS","TARIF",f"JIKA(KOSONG({F}.TARIF_HARI[v,c]), {F}.TARIF_BULAN[v,c] / L1.1.HARI_KAL, {F}.TARIF_HARI[v,c])",dim="v,c",masuk=f"{S}.HARGA",ue="rev",fref="F1",langkah="OP-E2.3; OP-E2.4")
Z("SOPIR_PER_UNIT",2,"Sopir per unit","Drivers per unit","orang/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.AWAK_UNIT",langkah="OP-E4.1")
Z("KURSI_UNIT",2,"Kursi per unit","Seats per unit","kursi","ASUMSI","KUANTITAS",dim="v",masuk=f"{S}.KAP_MUATAN",langkah="OP-E4.2")
Z("PENUMPANG_RATA",3,"Penumpang rata-rata per hari sewa","Average passengers per rental day","orang","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.MUATAN_LAYANAN",langkah="OP-E4.2")
Z("OKUPANSI",3,"Okupansi kursi","Seat occupancy","%","RUMUS","TARIF",f"{S}.MUATAN_EFEKTIF[v,c] / {S}.KAP_MUATAN[v]",dim="v,c",langkah="OP-E4.2")
Z("KM_PER_HARI",5,"Km per hari sewa","Km per rental day","km/hari","ASUMSI","TARIF",dim="v,c",langkah="OP-E4.2; OP-E6.1")
Z("PORSI_BBM_DITANGGUNG",5,"Porsi km yang BBM-nya ditanggung perusahaan","Share of km with fuel borne by operator","%","ASUMSI","TARIF",dim="c",langkah="OP-E4.2")
Z("KM_DITANGGUNG",5,"Km dengan biaya operasi ditanggung","Km with operating cost borne","km/hari","RUMUS","TARIF",f"{F}.KM_PER_HARI[v,c] * {F}.PORSI_BBM_DITANGGUNG[c]",dim="v,c",masuk=f"{S}.JARAK_LAYANAN",langkah="OP-E4.2")
Z("LITER_PER_KM",6,"Bahan bakar per km","Fuel per km","liter/km","ASUMSI","TARIF",dim="v",masuk=f"{S}.STANDAR[v,m=bahan bakar]",langkah="OP-E4.2")
Z("HARGA_BBM",6,"Harga bahan bakar","Fuel price","Rp/liter","ASUMSI","TARIF",masuk=f"{S}.HARGA_LOKAL[m=bahan bakar]",langkah="OP-E3.1")
Z("UJ_HARI",5,"Tol dan uang jalan per hari sewa","Toll and allowance per rental day","Rp/hari","ASUMSI","TARIF",dim="v,c",masuk=f"{S}.UJ_LAYANAN",langkah="OP-E4.2")
Z("BIAYA_OPERASI_KM",5,"Operasi (sopir, BBM, tol) per km","Operating cost per km","Rp/km","RUMUS","TARIF",f"({S}.BEBAN_BBM[v] + {S}.UPAH_ARMADA[v] + {S}.BEBAN_UJ[v]) / {S}.JARAK_TOTAL[v]",dim="v",ue="op",fref="F4",langkah="OP-E4.2; OP-E4.3")
Z("PREMI_UNIT",5,"Premi asuransi per unit per tahun","Insurance premium per unit-year","Rp/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.PREMI_UNIT_TAHUN",langkah="OP-E1.3")
Z("PREMI_BULAN",5,"Premi per unit per bulan","Premium per unit-month","Rp/unit","RUMUS","TARIF",f"{S}.PREMI_UNIT_TAHUN[v] / L1.0.BULAN_PER_TAHUN",dim="v",fref="F5",langkah="OP-E1.3")
Z("SERVIS_UNIT_BULAN",5,"Servis per unit per bulan","Service per unit-month","Rp/unit","ASUMSI","TARIF",dim="v",masuk=f"{S}.SERVIS_BULAN_UNIT",fref="F3",langkah="OP-E5.4")
Z("SERVIS_ASURANSI_BULAN",5,"Servis dan asuransi per unit per bulan","Service and insurance per unit-month","Rp/unit","RUMUS","TARIF",f"{S}.BEBAN_SERVIS[v] / {S}.UNIT_TERSEDIA[v] + {F}.PREMI_BULAN[v]",dim="v",ue="svc",langkah="OP-E1.3; OP-E5.4")
Z("KERUSAKAN",5,"Biaya perbaikan kerusakan","Damage repair cost","Rp","ASUMSI","ARUS",dim="v",masuk=f"{S}.DARURAT",langkah="OP-E6.1",fsli="Beban pokok – perbaikan darurat",akun="ARM_DARURAT")
Z("KLAIM_PULIH_L3",14,"Porsi kerusakan yang diklaim ke penyewa atau asuransi","Damage claimed share","%","ASUMSI","TARIF",dim="v",masuk=f"{S}.KLAIM_PULIH_PCT",langkah="OP-E6.3")
Z("HARI_KLAIM_L3",14,"Hari klaim sampai diterima","Claim settlement days","hari","ASUMSI","KUANTITAS",masuk=f"{S}.HARI_KLAIM",langkah="OP-E6.3")
Z("PENY_UNIT",11,"Penyusutan per unit per bulan","Depreciation per unit-month","Rp/unit","RUMUS","TARIF",f"{S}.ALOKASI[g=penyusutan armada,v] / {S}.UNIT_TERSEDIA[v]",dim="v",ue="dep",fref="F2",langkah="OP-E1.4")
Z("NILAI_BUKU_ARMADA",11,"Nilai buku kendaraan sewa","Net book value of rental fleet","Rp","RUMUS","MEMO","JUMLAH_a(L1.11.NILAI_BUKU[a])",fsli="Aset tetap – kendaraan sewa",fref="F7",langkah="OP-E1.2")
Z("LABA_LEPAS_ARMADA",11,"Laba pelepasan kendaraan","Fleet disposal gain","Rp","RUMUS","MEMO","JUMLAH_a(L1.11.LABA_JUAL[a])",fsli="Laba (rugi) pelepasan aset tetap",ue="disp",fref="F6",langkah="OP-E7.2; OP-E7.3")
Z("BIAYA_UNIT_HARI",6,"Biaya per unit-hari siap","Cost per available unit-day","Rp/unit-hari","RUMUS","TARIF",f"{S}.HPP_HARI[v]",dim="v",ue="cost",langkah="OP-E2.4")
Z("MARGIN_UNIT_HARI",6,"Margin per unit-hari siap","Margin per available unit-day","Rp/unit-hari","RUMUS","TARIF",f"{S}.MARGIN_HARI[v]",dim="v",ue="m",langkah="OP-E2.4")
Z("UTIL_SEWA",2,"Utilisasi hari tersewa","Rental utilisation","%","RUMUS","TARIF",f"{S}.UTILISASI[v]",dim="v",ue="util",langkah="OP-E3.2")
Z("HARI_CADANGAN",2,"Unit-hari cadangan","Reserve unit-days","unit-hari","RUMUS","KUANTITAS",f"{S}.UNIT_HARI_SIAP[v] * {F}.CADANGAN_PCT[v]",dim="v",langkah="OP-E5.3")
Z("HARI_MENGANGGUR_NETO",2,"Unit-hari menganggur di luar cadangan","Idle unit-days excluding reserve","unit-hari","RUMUS","KUANTITAS",f"{S}.HARI_MENGANGGUR[v] - {F}.HARI_CADANGAN[v]",dim="v",langkah="OP-E6.4")
Z("HARI_SEWA_AKTUAL",2,"Unit-hari tersewa menurut sistem rental","Rented unit-days per rental system","unit-hari","AKTUAL","KUANTITAS",dim="v",langkah="OP-E6.4",src="Sistem rental dan register status unit")
Z("CEK_HARI_UNIT_SEWA",2,"Cek unit-hari tersewa model vs sistem rental","Rented unit-days vs rental system check","unit-hari","CEK","MEMO",f"{S}.HARI_JALAN[v] - {F}.HARI_SEWA_AKTUAL[v]",dim="v",tie="T1",langkah="OP-E6.4")
Z("UNIT_STATUS_SEWA",3,"Unit berstatus tersewa menurut register","Units in rented status","unit","AKTUAL","KUANTITAS",dim="v",langkah="OP-E2.1",src="Register unit dan status")
Z("CEK_KONTRAK_UNIT",3,"Cek unit di kontrak aktif vs unit tersewa","Active contract units check","unit","CEK","MEMO",f"JUMLAH_c({F}.UNIT_TERSEWA[v,c]) - {F}.UNIT_STATUS_SEWA[v]",dim="v",tie="T2",langkah="OP-E2.1")
Z("CEK_MUTASI_ARMADA",2,"Cek mutasi armada vs register","Fleet roll-forward check","unit","CEK","MEMO",f"{S}.UNIT_AKHIR[v] - {S}.UNIT_REGISTER[v]",dim="v",tie="T3",langkah="OP-E1.1; OP-E7.1")

# ======================= PETA PER LANGKAH =======================
import re
NAMA_BAGIAN={2:"kapasitas",3:"harga dan pendapatan",4:"biaya dan pool",5:"bahan dan pemakaian",6:"hasil, reject, dan susut",9:"SDM dan upah",11:"aset tetap",14:"modal kerja",15:"laporan",16:"cek dan rekonsiliasi"}
EKSTRA={("OPS-41","OP-E1.2"):["L1.11.CAPEX","L1.11.HARGA_AWAL"],("OPS-41","OP-E7.2"):["L1.11.HASIL_JUAL"],
 ("OPS-41","OP-E1.4"):["L1.11.UMUR","L1.11.NILAI_SISA"],("OPS-37","OP-E2.1"):["L2.E6.UNIT_TERSEDIA"],
 ("OPS-38","OP-E2.1"):["L2.E6.UNIT_TERSEDIA"],("OPS-41","OP-E1.1"):["L2.E6.UNIT_AKHIR"]}
PETA="/home/claude/kerja/peta"
PEMETAAN={"OPS-37":"OPS-37-trucking","OPS-38":"OPS-38-shipping-and-barging","OPS-41":"OPS-41-bus-and-car-rental"}
def tulis_peta():
    for kode in PEMETAAN:
        pre=f"L3.{kode.replace('-','')}."
        l3=[r for r in ROWS[f"L3-{kode}"]]
        fn=os.path.join(PETA,f"PETA-{kode}.csv")
        rd=list(csv.DictReader(open(fn,encoding="utf-8"))); kol=list(rd[0].keys())
        for r in rd:
            lk=r["langkah"]; baris=[]
            for x in l3:
                toks=[t.strip() for t in x["langkah"].split(";")]
                if lk.startswith("ue:"): ok=lk[3:] in [t.strip() for t in x["ue_node"].split(";")]
                elif re.fullmatch(r"F\d+",lk): ok=lk in [t.strip() for t in x["fsli_ref"].split(";")]
                else: ok=lk in toks
                if ok: baris.append(x)
            ids=[x["id"] for x in baris]+EKSTRA.get((kode,lk),[])
            if ids:
                r["baris_bp"]="; ".join(ids); r["status"]="TERPETAKAN"
                bg=[x["bagian"] for x in baris if x["bagian"] in NAMA_BAGIAN] or []
                if r["halaman"]=="FSLI": r["bagian_bp"]=15; r["nama_bagian"]=NAMA_BAGIAN[15]
                elif bg: r["bagian_bp"]=bg[0]; r["nama_bagian"]=NAMA_BAGIAN[bg[0]]
                r["catatan"]=""
            else:
                r["baris_bp"]=""; r["status"]="BELUM"; r["catatan"]="Belum ada baris BP untuk langkah ini"
        with open(fn,"w",newline="",encoding="utf-8") as fh:
            w=csv.DictWriter(fh,fieldnames=kol); w.writeheader(); w.writerows(rd)
        from collections import Counter
        print("PETA",kode,dict(Counter(r["status"] for r in rd)))
def tulis():
    for tab,rows in ROWS.items():
        with open(os.path.join(BP,f"registry-{tab}.csv"),"w",newline="",encoding="utf-8") as fh:
            w=csv.DictWriter(fh,fieldnames=KOL); w.writeheader(); w.writerows(rows)
        print(tab,len(rows))
    with open(os.path.join(BP,"akun-tambahan-K6.csv"),"w",newline="",encoding="utf-8") as fh:
        w=csv.DictWriter(fh,fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader(); w.writerows(BARU.values())
    print("akun baru",len(BARU))
    tulis_peta()
if __name__=="__main__": tulis()
