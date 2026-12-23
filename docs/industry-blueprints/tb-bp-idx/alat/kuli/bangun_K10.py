"""K10: lapis 3 PRD-08, PRD-09, PRD-10 (engine E3 + E4). Tanpa angka bisnis. Tidak menulis engine."""
import csv, os, re
BP = "/home/claude/kerja/bp"; PETA_OUT = "/home/claude/kerja/peta"
PETA_IN = "/home/claude/alat/kuli/K10/peta_asli"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat","basis_alokasi",
       "masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
class S:
    """Pembangun baris untuk satu sub-industri."""
    def __init__(s, kode, sid):
        s.kode, s.sid, s.tab = kode, sid, "L3-" + kode; s.p = f"L3.{sid}."; ROWS[s.tab] = s.rows = []
        s.extra = {}; s.nonkeu = {}; s.belum = {}; s.cat = {}
    def add(s, nm, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", masuk="", ue="", fref="", tie="", lk="", fsli="", src="", cat="", sifat="", akun=""):
        s.rows.append(dict(id=s.p + nm, lapis="3", bagian=str(bag), label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
            rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi="", masuk_ke=masuk, ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=lk,
            fsli=fsli, akun_penampung=akun, sumber_aktual=src, catatan=cat))
    def dimensi(s, nm, dim, masuk, lid, len_, anggota, lk, cat_awal=""):
        s.add(nm, 2, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, lk=lk, cat=(cat_awal + "; " if cat_awal else "") + "; ".join(anggota))
    def pt(s, nm, lid, len_, sat, dim, masuk, lk, bag=2, ars="TARIF", ue="", src="", cat="", sifat=""):
        s.add(nm, bag, lid, len_, sat, "ASUMSI", ars, dim=dim, masuk=masuk, ue=ue, lk=lk, src=src, cat=cat, sifat=sifat)
    def fm(s, nm, bag, lid, len_, sat, ars, rumus, dim="-", lk="", masuk="", ue="", fref="", fsli="", cat=""):
        s.add(nm, bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, masuk=masuk, ue=ue, fref=fref, lk=lk, fsli=fsli, cat=cat)
    def cek(s, nm, lid, len_, sat, rumus, dim="-", lk="", tie="", cat=""):
        s.add(nm, 16, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim=dim, tie=tie, lk=lk, cat=cat)
    def sub(s, nm, bag, lid, len_, rumus, fref="", lk="", fsli="", ue="", cat=""):
        s.add(nm, bag, lid, len_, "Rp", "RUMUS", "SUBTOTAL", rumus=rumus, fref=fref, lk=lk, fsli=fsli, ue=ue, cat=cat)

E3, E4, L1 = "L2.E3.", "L2.E4.", "L1."
SATU = "L1.0.SATU"; GRAM = "L1.0.GRAM_PER_KG"; BLN = "L1.0.BULAN_PER_TAHUN"; HK = "L1.1.HARI_KAL"
def lst(*a): return list(a)

def bersama_internal(x, lk4, lk3, nama4, nama3, basis4, basis3, internal, lki):
    """Biaya bersama per engine dan transfer internal. internal = [(nama, anggota kanal E4 yang transfer)]."""
    P = x.p
    x.pt("PORSI_BERSAMA_E4", f"Porsi biaya bersama {nama4}", "Shared cost share of the biological cohort engine", "%", "-", E4+"PORSI_BERSAMA", lk4,
         cat="Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang dipikul engine kohort biologis. Basis: " + basis4)
    x.pt("PORSI_BERSAMA_E3", f"Porsi biaya bersama {nama3}", "Shared cost share of the yield conversion engine", "%", "-", E3+"PORSI_BERSAMA", lk3,
         cat="Porsi SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum yang dipikul engine konversi yield. Basis: " + basis3)
    x.cek("CEK_PORSI_BERSAMA", "Cek porsi biaya bersama semua engine menutup seluruh biaya", "Shared cost shares cover all cost check", "%",
          f"{P}PORSI_BERSAMA_E4 + {P}PORSI_BERSAMA_E3 - {SATU}", "-", lk3,
          cat="Jumlah porsi semua engine sama dengan seluruh biaya bersama; selisih berarti ada biaya tanpa pemikul atau terhitung berulang")
    for nm, lab, kanal in internal:
        x.fm("PORSI_INTERNAL_"+nm, 3, f"Porsi kanal transfer {lab} yang dieliminasi", "Intra-package share of the internal transfer channel", "%", "TARIF",
             SATU, "-", lki, masuk=f"{E4}PORSI_INTERNAL[c={kanal}]",
             cat="Seluruh kanal ini adalah transfer ke engine pengolah dalam paket; pendapatan, beban pokok, piutang, PPN, dan pembelian internalnya dieliminasi di lapis umum. Kuantitas keluar sama dengan masuk diperiksa oleh cek transfer")

def cek_transfer_rp(x, anggota, lk):
    """CEK nilai Rp transfer E4 ke E3: penjualan internal sisi jual lawan pembelian bahan internal sisi beli."""
    beli = " + ".join(f"{E3}BELI_RP[m={m}]" for m in anggota)
    x.cek("CEK_TRANSFER_RP", "Cek nilai transfer: penjualan internal engine kohort sama dengan pembelian bahan internal engine konversi",
          "Transfer value check: internal sales equal internal material purchases", "Rp",
          f"{E4}IF_PDPT_INTERNAL - ({beli})", "-", lk,
          cat="Sisi jual memakai HARGA dikali skenario harga dikurangi diskon, klaim, dan retur; sisi beli hanya bahan dari engine kohort sendiri, dengan HARGA_BAHAN dikali skenario bahan dibagi sisa berat setelah refaksi. "
              "Harga transfer dan harga bahan sendiri diisi rumus dari biaya per kg dengan faktor skenario dinetralkan, sehingga cek ini tanpa selisih juga saat skenario dipakai; syaratnya kanal transfer tanpa diskon, klaim, dan retur. Selisih berarti nilai keluar tidak sama dengan nilai masuk")

def catat(x, nm, teks):
    r = next(r for r in x.rows if r["id"] == x.p + nm)
    r["catatan"] = (r["catatan"] + "; " if r["catatan"] else "") + teks

PLANTASI = ("Keputusan tanaman perkebunan: tanaman belum menghasilkan dan tanaman menghasilkan dicatat lewat jalur aset biologis engine kohort biologis "
            "(baris saldo belum menghasilkan, saldo menghasilkan, dan amortisasi ke biaya hasil), bukan lewat register aset tetap lapis umum dan bukan lewat baris aset lapis khusus, "
            "karena saldo yang sama akan terhitung berulang. Akibatnya IF_ASET_TETAP_LAIN, IF_CAPEX_LAIN, dan IF_PENY_LAIN engine ini tetap kosong. "
            "BELUM lengkap: pengeluaran penanaman dan pemeliharaan tanaman belum menghasilkan masuk arus kas operasi lewat aset operasi lain, bukan arus kas investasi; "
            "kandidat naik lapis: engine kohort biologis mengekspor porsi kapitalisasinya ke IF_CAPEX_LAIN dan memisahkannya dari IF_ASET_OPS_LAIN")

# =====================================================================================
# PRD-08 perikanan dan pengolahan ikan
# =====================================================================================
x = S("PRD-08", "PRD08"); P = x.p
KH = ["kohort kolam udang intensif","kohort kolam udang tradisional","kohort kolam ikan"]
KD = ["kolam udang intensif","kolam udang tradisional","kolam ikan"]
BM4 = ["pakan pelet","kapur dan probiotik persiapan","obat dan kimia tambak"]
PR4 = ["udang panen segar","ikan panen segar"]
KC4 = ["pabrik pengolahan sendiri","pasar segar dan pengepul"]
ST3 = ["cuci dan potong kepala atau kupas","sortir ukuran","pembekuan","glazing dan kemas"]
IK3 = ["kepala dan kulit udang","tulang dan kepala ikan"]
PR3 = ["udang beku headless ukuran besar","udang beku headless ukuran kecil","udang beku kupas","fillet ikan beku"]
KC3 = ["pembeli ekspor","distributor dalam negeri"]
BM3 = ["udang segar tambak sendiri","udang segar pemasok","ikan segar tambak sendiri","ikan segar pemasok","karton dan kemasan","air dan es glazing"]
RAW8 = BM3[:4]
EN3 = ["listrik jaringan","bahan bakar genset"]
cat_e4 = "Dimiliki engine kohort biologis (L2.E4): pemeliharaan kolam sampai panen dan penjualan hasil segar. Hasil yang diolah pabrik sendiri lewat kanal transfer"
cat_e3 = "Dimiliki engine konversi yield (L2.E3): penerimaan bahan segar sampai produk beku dan penjualannya. Bahan dari tambak sendiri datang lewat transfer dari L2.E4"
x.dimensi("KOHORT",  "h", E4+"KOHORT", "Anggota kohort kolam", "Pond cohort members", KH, "PR-E1.1", cat_e4)
x.dimensi("KOLAM",   "s", E4+"KANDANG","Anggota kelas kolam", "Pond class members", KD, "PR-E1.1")
x.dimensi("BAHAN_T", "m", E4+"BAHAN",  "Anggota bahan tambak", "Farm input members", BM4, "PR-E2.1")
x.dimensi("PRODUK_T","p", E4+"PRODUK", "Anggota hasil panen segar", "Fresh harvest products", PR4, "PR-E3.2", "Hanya aliran panen; aliran uang hasil olah dimiliki L2.E3 sehingga anggota produk beku tidak ada di sini")
x.dimensi("KANAL_T", "c", E4+"KANAL",  "Anggota kanal hasil segar", "Fresh harvest channels", KC4, "PR-E3.2", "Kanal pabrik pengolahan sendiri hanya transfer harga pokok, bukan penjualan ke luar")
x.dimensi("TAHAP",   "s", E3+"STASIUN","Anggota tahap pabrik", "Plant stages", ST3, "PR-E4.1", cat_e3)
x.dimensi("IKUTAN",  "b", E3+"IKUTAN", "Anggota produk ikutan", "By-product members", IK3, "PR-E4.7")
x.dimensi("PRODUK_P","p", E3+"PRODUK", "Anggota produk beku", "Frozen products", PR3, "PR-E5.6")
x.dimensi("KANAL_P", "c", E3+"KANAL",  "Anggota kanal produk beku", "Frozen product channels", KC3, "PR-E6.3")
x.dimensi("BAHAN_P", "m", E3+"BAHAN",  "Anggota bahan pabrik", "Plant input members", BM3, "PR-E3.7")
x.dimensi("ENERGI",  "j", E3+"JENIS_ENERGI","Anggota jenis energi", "Energy types", EN3, "PR-E5.2")
# --- PR-E1
x.pt("LUAS_KOLAM","Luas kolam per kohort","Pond area per cohort","m²","h",E4+"LUAS_H","PR-E1.1",ars="KUANTITAS",src="Rencana siklus kolam")
x.pt("KEPADATAN","Kepadatan tebar rencana","Planned stocking density","ekor/m²","h","","PR-E1.1")
x.fm("TEBAR",2,"Benur atau bibit ditebar","Stocked count","ekor","KUANTITAS",f"{P}LUAS_KOLAM[h] * {P}KEPADATAN[h]","h","PR-E1.1",masuk=E4+"MASUK")
x.pt("KOLAM_KOHORT","Kelas kolam tempat kohort","Pond class of cohort","teks","h",E4+"KANDANG_H","PR-E1.1",ars="TEKS",cat="; ".join(KD))
x.pt("KOSONG_KOLAM","Hari kolam kosong dan dikeringkan","Pond idle and drying days","hari","s",E4+"HARI_KOSONG","PR-E1.1",ars="KUANTITAS")
x.pt("JML_KOLAM","Jumlah kolam per kelas","Ponds per class","unit","s",E4+"JML_KANDANG","PR-E1.1",ars="KUANTITAS")
x.pt("KAP_EKOR_KOLAM","Kapasitas ekor per kolam","Head capacity per pond","ekor/kolam","s",E4+"KAP_EKOR","PR-E1.1")
x.pt("PERSIAPAN_M2","Bahan persiapan kolam per luas","Pond preparation input per area","kg/m²","h,m","","PR-E1.2",cat="Diisi untuk anggota kapur dan probiotik persiapan")
x.fm("DOSIS_PERSIAPAN",5,"Bahan persiapan per ekor ditebar","Preparation input per stocked head","kg/ekor","TARIF",f"{P}PERSIAPAN_M2[h,m] / {P}KEPADATAN[h]","h,m","PR-E1.2",masuk=E4+"DOSIS_MASUK")
x.pt("HARGA_KAPUR","Harga kapur dan probiotik","Lime and probiotic price","Rp/kg","-",E4+"HARGA_LOKAL[m=kapur dan probiotik persiapan]","PR-E1.2")
x.pt("ABW_BENUR_G","Berat benur saat tebar","Seed weight at stocking","g","h","","PR-E1.3",ars="TARIF")
x.fm("BOBOT_BENUR",2,"Berat benur dalam kg","Seed weight in kg","kg/ekor","TARIF",f"{P}ABW_BENUR_G[h] / {GRAM}","h","PR-E1.3",masuk=E4+"BOBOT_MASUK")
x.pt("UMUR_PL","Umur benur saat tebar","Seed age at stocking","hari","h",E4+"UMUR_MASUK","PR-E1.3",ars="KUANTITAS")
x.pt("HARGA_BENUR","Harga benur per ekor","Seed price per head","Rp/ekor","h",E4+"HARGA_MASUK","PR-E1.3")
x.pt("BENUR_DITOLAK_PCT","Benur mati atau ditolak saat tiba","Seed dead or rejected on arrival","%","h",E4+"MATI_TIBA_PCT","PR-E1.3")
x.pt("PORSI_KAPITAL_KOLAM","Porsi biaya kolam dikapitalisasi","Pond cost capitalised share","%","h",E4+"PORSI_KAPITAL","PR-E1.6",cat="Penuh selama pemeliharaan")
x.fm("BIAYA_BENUR_EKOR",5,"Biaya benur per ekor tebar","Seed cost per stocked head","Rp/ekor","TARIF",f"{E4}BELI_MASUK[h] / {E4}MASUK[h]","h","PR-E1.6")
x.sub("BIAYA_BENUR",5,"Biaya benur kohort","Cohort seed cost",f"JUMLAH_h({E4}BELI_MASUK[h])","","PR-E1.6","Aset biologis – biaya benur")
# --- PR-E2
x.pt("FCR_RENCANA","Rasio konversi pakan rencana","Planned feed conversion ratio","kg/kg","h","","PR-E2.4")
x.pt("ADG_G","Pertambahan berat harian","Average daily gain","g/hari","h","","PR-E2.3")
x.fm("ADG_KG",2,"Pertambahan berat harian dalam kg","Daily gain in kg","kg/hari","TARIF",f"{P}ADG_G[h] / {GRAM}","h","PR-E2.3",masuk=E4+"ADG")
x.fm("KONS_PAKAN",5,"Pakan per ekor per hari","Feed per head-day","kg/ekor-hari","TARIF",f"{P}FCR_RENCANA[h] * {P}ADG_KG[h]","h","PR-E2.1",masuk=E4+"KONS_EKOR_HARI[m=pakan pelet]")
x.pt("OBAT_EKOR_HARI","Obat dan kimia per ekor per hari","Medicine and chemicals per head-day","kg/ekor-hari","h",E4+"KONS_EKOR_HARI[m=obat dan kimia tambak]","PR-E2.1")
x.pt("HARGA_PAKAN","Harga pakan pelet","Feed pellet price","Rp/kg","-",E4+"HARGA_LOKAL[m=pakan pelet]","PR-E2.1")
x.pt("HARGA_OBAT","Harga obat dan kimia tambak","Medicine and chemical price","Rp/kg","-",E4+"HARGA_LOKAL[m=obat dan kimia tambak]","PR-E2.1")
x.pt("DIO_BAHAN_TAMBAK","Hari stok bahan tambak","Farm input stock days","hari","m",E4+"DIO_BAHAN","PR-E2.1",ars="KUANTITAS")
x.pt("ORANG_PER_KOLAM","Teknisi per kolam","Technicians per pond","orang","s",E4+"ORANG_PER_KANDANG","PR-E2.1",ars="KUANTITAS")
x.pt("JAM_ORANG_KOLAM","Jam orang per ekor-hari","Labour hours per head-day","jam/ekor-hari","h",E4+"JAM_ORANG_EKOR_HARI","PR-E2.3")
x.pt("UNIT_AERATOR","Jumlah aerator","Aerator count","unit","-","","PR-E2.1",ars="KUANTITAS")
x.pt("DAYA_AERATOR","Daya per aerator","Power per aerator","kW/unit","-","","PR-E2.1")
x.pt("JAM_AERATOR","Jam aerator per bulan","Aerator hours per month","jam/unit","-","","PR-E2.1")
x.pt("TARIF_LISTRIK_TAMBAK","Tarif listrik tambak","Farm electricity tariff","Rp/kWh","-","","PR-E2.1")
x.add("LISTRIK_AERATOR",4,"Listrik aerator tambak per bulan","Farm aerator electricity per month","Rp","RUMUS","MEMO",
      f"{P}UNIT_AERATOR * {P}DAYA_AERATOR * {P}JAM_AERATOR * {P}TARIF_LISTRIK_TAMBAK",masuk=E4+"POOL_LISTRIK_DASAR",lk="PR-E2.1",fsli="Analisis",cat="Dasar harga awal pool listrik tambak")
x.pt("MORT_BULANAN","Mortalitas bulanan kolam","Monthly pond mortality","%","h",E4+"MORT_PCT","PR-E2.6")
x.pt("CULL_PANEN_DINI","Ekor dibuang atau dipanen dini karena penyakit","Culled or emergency harvested","%","h",E4+"CULL_PCT","PR-E2.6")
x.fm("FCR_BULAN",6,"Rasio konversi pakan bulan berjalan","Current feed conversion ratio","kg/kg","TARIF",f"{E4}PAKAI[h,m=pakan pelet] / {E4}PERTAMBAHAN_KG[h]","h","PR-E2.4",ue="fcr")
x.fm("SR_KOHORT",6,"Tingkat kelangsungan hidup kohort","Cohort survival rate","%","TARIF",f"{SATU} - {E4}DEPLESI_KUM[h]","h","PR-E2.4",ue="sr")
x.fm("BIOMASSA_KG",6,"Biomassa hidup kohort","Cohort live biomass","kg","KUANTITAS",f"{E4}KG_HIDUP[h]","h","PR-E2.3")
x.fm("BIAYA_KG_BIOMASSA",6,"Biaya per kg biomassa","Cost per kg biomass","Rp/kg","TARIF",f"{E4}BIO_BIAYA[h] / {E4}KG_HIDUP[h]","h","PR-E2.4")
x.fm("PROYEKSI_PANEN_KG",6,"Proyeksi bobot panen kohort","Projected harvest weight","kg","KUANTITAS",f"{E4}KG_HIDUP[h] + {E4}POP[h] * {E4}ADG[h] * L1.1.HARI_KAL","h","PR-E2.7")
x.fm("BIAYA_MORTALITAS_KG",6,"Beban mortalitas per kg panen","Mortality cost per harvested kg","Rp/kg","TARIF",f"{E4}KEMATIAN_RP[h] / {E4}PANEN_KG[h]","h","PR-E2.6")
x.sub("ASET_BIOLOGIS",6,"Aset biologis kolam","Pond biological assets",f"JUMLAH_h({E4}BIO_TOTAL[h])","F1","PR-E1.6; PR-E2.1; PR-E2.7","Aset biologis – udang dan ikan dalam pemeliharaan")
x.sub("BEBAN_KERUGIAN_BIO",6,"Kerugian aset biologis dan susut","Biological loss and shrinkage",
      f"JUMLAH_h({E4}KEMATIAN_RP[h]) + JUMLAH_p({E4}SUSUT_RP[p]) + JUMLAH_p({E3}AFKIR[p])","F8","PR-E2.6; PR-E6.3","Beban pokok – kerugian aset biologis dan susut")
# --- PR-E3
x.pt("PORSI_PANEN_KOLAM","Porsi populasi dipanen","Harvested population share","%","h",E4+"PORSI_PANEN","PR-E3.1")
x.fm("UKURAN_PANEN",6,"Ukuran panen","Harvest size","ekor/kg","TARIF",f"{SATU} / {E4}BOBOT[h]","h","PR-E3.1")
x.fm("BIAYA_KG_PANEN",6,"Biaya per kg panen","Cost per harvested kg","Rp/kg","TARIF",f"{E4}PANEN_RP[h] / {E4}PANEN_KG[h]","h","PR-E3.2",ue="own")
x.pt("BAURAN_PANEN_PRODUK","Bauran produk dari panen kohort","Product mix of cohort harvest","%","h,p",E4+"BAURAN_PANEN","PR-E3.2",cat="Kohort udang ke udang panen segar; kohort ikan ke ikan panen segar")
x.pt("PORSI_KANAL_PANEN","Porsi volume panen menurut kanal","Harvest volume share by channel","%","p,c",E4+"PORSI_KANAL","PR-E3.2",cat="Porsi ke pabrik sendiri harus sama dengan kebutuhan pabrik; selisih terlihat di cek transfer")
x.pt("HARGA_PASAR_SEGAR","Harga jual hasil segar di pasar","Fresh market price","Rp/kg","p",E4+"HARGA[c=pasar segar dan pengepul]","PR-E3.6")
x.pt("DIO_HASIL_SEGAR","Hari stok hasil segar","Fresh stock days","hari","p",E4+"DIO_STOK","PR-E3.2",ars="KUANTITAS")
x.pt("SUSUT_HASIL_SEGAR","Susut stok hasil segar","Fresh stock shrinkage","%","p",E4+"SUSUT_PCT","PR-E3.6")
for nm, jp, mb, pr in [("UDANG","udang","udang segar tambak sendiri","udang panen segar"),("IKAN","ikan","ikan segar tambak sendiri","ikan panen segar")]:
    x.fm("HARGA_TRANSFER_"+nm,6,f"Harga transfer {jp} panen ke pabrik",f"Transfer price of {jp} to plant","Rp/kg","TARIF",f"{E4}HPP_KG[p={pr}] / ({SATU} + L1.17.SKEN_HARGA)","-","PR-E3.2",
         masuk=f"{E4}HARGA[p={pr},c=pabrik pengolahan sendiri]",cat="Harga transfer = biaya rata-rata per kg dibagi faktor skenario harga, sehingga harga jual setelah faktor skenario harga sama dengan biaya per kg; tanpa laba antar-engine")
    x.fm("HARGA_BAHAN_SENDIRI_"+nm,5,f"Harga bahan {jp} dari tambak sendiri",f"Own-farm {jp} input price","Rp/kg","TARIF",f"{P}HARGA_TRANSFER_{nm} * ({SATU} + L1.17.SKEN_HARGA) * ({SATU} - {E3}REFAKSI_PCT[m={mb}]) / ({SATU} + L1.17.SKEN_BAHAN)","-","PR-E3.7",
         masuk=f"{E3}HARGA_LOKAL[m={mb}]",cat="Harga bahan sisi pabrik dari harga transfer dengan faktor skenario harga dinetralkan, dikali sisa berat setelah refaksi bahan sendiri dan dibagi faktor skenario bahan, sehingga setelah dibagi sisa berat dan dikali skenario bahan nilainya sama dengan biaya per kg; nilai keluar tambak sama dengan nilai masuk pabrik pada skenario apa pun")
    x.cek("CEK_TRANSFER_"+nm,f"Cek kuantitas transfer {jp}",f"{jp} transfer quantity check","kg",
          f"{E4}VOL_JUAL_BP[p={pr},c=pabrik pengolahan sendiri] - {E3}BELI_UNIT[m={mb}]","-","PR-E3.2",cat="Kuantitas keluar tambak sama dengan kuantitas masuk pabrik")
x.pt("HARGA_PEMASOK_UDANG","Harga udang segar dari pemasok","Supplier shrimp price","Rp/kg","-",E3+"HARGA_LOKAL[m=udang segar pemasok]","PR-E3.7")
x.pt("HARGA_PEMASOK_IKAN","Harga ikan segar dari pemasok","Supplier fish price","Rp/kg","-",E3+"HARGA_LOKAL[m=ikan segar pemasok]","PR-E3.7")
x.pt("REJECT_PEMASOK_PCT","Bahan reject dari pemasok","Supplier reject share","%","m",E3+"REFAKSI_PCT","PR-E3.4",cat="Diisi untuk anggota pemasok")
x.pt("PORSI_BAHAN_MASUK","Porsi bahan per unit masuk tahap pertama","Input share per first-stage unit","kg/kg","p,m",E3+"RESEP_MASUK","PR-E3.3",cat="Produk udang memakai bahan udang; fillet memakai bahan ikan; jumlah per produk menutup massa masuk")
x.pt("DIO_BAHAN_PABRIK","Hari stok bahan pabrik","Plant input stock days","hari","m",E3+"DIO_BAHAN","PR-E3.7",ars="KUANTITAS")
x.add("KG_TERIMA_TIMBANG",5,"Bahan segar diterima menurut timbangan","Fresh input received per weighbridge","kg","AKTUAL","KUANTITAS",dim="m",lk="PR-E3.3",src="Tiket timbang terima bahan baku")
x.cek("CEK_TERIMA","Cek bahan diterima vs rencana pembelian","Receipt vs purchase plan check","kg",f"{E3}BELI_UNIT[m] - {P}KG_TERIMA_TIMBANG[m]","m","PR-E3.3",cat="Hanya bulan AKTUAL")
x.fm("TERIMA_KG_SEGAR",5,"Bahan segar dibeli dan diterima","Fresh input purchased","kg","KUANTITAS"," + ".join(f"{E3}BELI_UNIT[m={m}]" for m in RAW8),"-","PR-E3.3")
x.sub("PERS_BAHAN_SEGAR",5,"Persediaan bahan segar","Fresh input inventory",
      " + ".join(f"{E3}SALDO_BAHAN[m={m}]" for m in RAW8) + f" + JUMLAH_p({E4}SALDO_HASIL[p])","F2","PR-E3.2; PR-E3.7","Persediaan bahan baku segar")
x.fm("BAHAN_SEGAR_KG",5,"Bahan segar per kg produk","Fresh input per product kg","Rp/kg","TARIF",
     "(" + " + ".join(f"{E3}BIAYA_BAHAN[p,m={m}]" for m in RAW8) + f") / {E3}VOL_PROD[p]","p","PR-E3.7",ue="rm")
# --- PR-E4
x.pt("ORANG_PER_LINI_TAHAP","Operator per lini per shift","Operators per line per shift","orang","s",E3+"ORANG_PER_LINI","PR-E4.1",ars="KUANTITAS")
x.pt("REND_TAHAP","Rendemen produk utama per tahap","Main product yield per stage","%","p,s",E3+"REND_PCT","PR-E4.2")
x.pt("JAM_ORANG_KG","Jam orang per kg masuk tahap","Labour hours per input kg","jam/kg","p,s",E3+"JAM_ORANG_UNIT","PR-E4.1")
x.pt("HARI_BDP","Hari barang dalam proses","Work-in-process days","hari","p",E3+"HARI_WIP","PR-E4.2",ars="KUANTITAS")
x.pt("BASIS_UPAH_TAHAP","Basis upah tahap","Stage wage basis","teks","s",E3+"BASIS_UPAH","PR-E4.4",ars="TEKS",cat="JAM atau BORONG")
x.pt("TARIF_BORONG_TAHAP","Upah borongan per kg keluar","Piece rate per output kg","Rp/kg","s",E3+"TARIF_BORONG","PR-E4.4")
x.fm("RENDEMEN_KUM",6,"Rendemen kumulatif","Cumulative yield","%","TARIF",f"{E3}VOL_PROD[p] / {E3}INPUT_UNIT[p]","p","PR-E4.2",ue="y")
x.fm("UPAH_KG",6,"Upah langsung per kg produk","Direct labour per product kg","Rp/kg","TARIF",f"{E3}UPAH_PRODUK[p] / {E3}VOL_PROD[p]","p","PR-E4.4",ue="lab")
x.fm("BAURAN_UKURAN",3,"Bauran ukuran dan produk terjual","Size and product mix sold","%","TARIF",f"{E3}VOL_JUAL_P[p] / JUMLAH_p({E3}VOL_JUAL_P[p])","p","PR-E4.3",ue="mix")
x.pt("KOEF_IKUTAN_TAHAP","Porsi produk ikutan dari input tahap","By-product share of stage input","%","p,b,s",E3+"KOEF_IKUTAN","PR-E4.7")
x.pt("HARGA_IKUTAN_L3","Harga jual produk ikutan","By-product price","Rp/kg","b",E3+"HARGA_IKUTAN","PR-E4.7")
x.pt("BIAYA_JUAL_IKUTAN","Biaya olah dan jual produk ikutan","By-product handling share","%","b",E3+"BIAYA_IKUTAN_PCT","PR-E4.7")
x.pt("DIO_IKUTAN_L3","Hari stok produk ikutan","By-product stock days","hari","b",E3+"DIO_IKUTAN","PR-E4.7",ars="KUANTITAS")
x.fm("KREDIT_IKUTAN_KG",6,"Kredit produk ikutan per kg produk","By-product credit per product kg","Rp/kg","TARIF",f"{E3}KREDIT_IKUTAN[p] / {E3}VOL_PROD[p]","p","PR-E4.7",ue="by")
x.sub("BEBAN_BAHAN_BAKU",6,"Beban bahan baku segar","Fresh raw material cost"," + ".join([f"JUMLAH_p({E3}BIAYA_BAHAN[p,m={m}])" for m in RAW8]),"F5","PR-E4.4","Beban pokok – bahan baku")
x.sub("BEBAN_UPAH_LANGSUNG",9,"Beban upah langsung pabrik","Plant direct labour",f"JUMLAH_p({E3}UPAH_PRODUK[p])","F6","PR-E4.4","Beban pokok – upah langsung")
x.sub("PERS_BDP",6,"Persediaan barang dalam proses","Work-in-process inventory",f"JUMLAH_p({E3}SALDO_WIP[p])","F3","PR-E4.2","Persediaan barang dalam proses")
x.sub("PDPT_BYPRODUCT",3,"Pendapatan produk ikutan","By-product revenue",f"JUMLAH_b({E3}PDPT_IKUTAN[b])","F9","PR-E4.7","Pendapatan lain – by-product")
# --- PR-E5
x.pt("LINI_TAHAP","Jumlah lini per tahap","Lines per stage","lini","s",E3+"LINI","PR-E5.1",ars="KUANTITAS")
x.pt("KAP_JAM_TAHAP","Kapasitas input per jam per lini","Input capacity per line-hour","kg/jam","s",E3+"KAP_JAM","PR-E5.1",ue="")
x.pt("SHIFT_TAHAP","Shift per hari","Shifts per day","shift","s",E3+"SHIFT","PR-E5.1",ars="KUANTITAS")
x.pt("JAM_SHIFT_TAHAP","Jam efektif per shift","Effective hours per shift","jam","s",E3+"JAM_SHIFT","PR-E5.1",ars="KUANTITAS")
x.pt("HENTI_TAHAP","Waktu henti dan ganti ukuran","Downtime and changeover","%","s",E3+"HENTI_PCT","PR-E5.1")
x.pt("JAM_MESIN_KG","Jam mesin per kg masuk tahap","Machine hours per input kg","jam/kg","p,s",E3+"JAM_MESIN_UNIT","PR-E5.1")
x.pt("ENERGI_KG","Energi per kg masuk tahap","Energy per input kg","kWh/kg","p,s,j",E3+"ENERGI_UNIT","PR-E5.2")
x.pt("HARGA_ENERGI_L3","Harga energi","Energy price","Rp/kWh","j",E3+"HARGA_ENERGI","PR-E5.2")
x.fm("ENERGI_KG_PRODUK",6,"Energi per kg produk","Energy cost per product kg","Rp/kg","TARIF",f"{E3}ENERGI[p] / {E3}VOL_PROD[p]","p","PR-E5.2",ue="en")
x.pt("GLAZING_PCT","Glazing terhadap berat kotor","Glaze share of gross weight","%","p","","PR-E5.3")
x.fm("GLAZING_PER_KG",5,"Es glazing per kg berat bersih","Glaze per net kg","kg/kg","TARIF",f"{P}GLAZING_PCT[p] / ({SATU} - {P}GLAZING_PCT[p])","p","PR-E5.3",masuk=E3+"RESEP_KELUAR[m=air dan es glazing]")
x.pt("KARTON_PER_KG","Karton per kg berat bersih","Cartons per net kg","karton/kg","p",E3+"RESEP_KELUAR[m=karton dan kemasan]","PR-E5.3")
x.pt("HARGA_KARTON","Harga karton dan kemasan","Carton price","Rp/karton","-",E3+"HARGA_LOKAL[m=karton dan kemasan]","PR-E5.3")
x.pt("HARGA_ES","Harga es glazing","Glaze ice price","Rp/kg","-",E3+"HARGA_LOKAL[m=air dan es glazing]","PR-E5.3")
x.fm("KEMASAN_GLAZING_KG",6,"Kemasan dan glazing per kg produk","Packing and glaze cost per product kg","Rp/kg","TARIF",
     f"({E3}BIAYA_BAHAN[p,m=karton dan kemasan] + {E3}BIAYA_BAHAN[p,m=air dan es glazing]) / {E3}VOL_PROD[p]","p","PR-E5.3",ue="pk")
x.sub("BEBAN_OVERHEAD",4,"Overhead pabrik dan kemasan","Plant overhead and packing",
      f"JUMLAH_p({E3}ENERGI[p] + {E3}OVH_PRODUK[p] + {E3}BIAYA_BAHAN[p,m=karton dan kemasan] + {E3}BIAYA_BAHAN[p,m=air dan es glazing])","F7","PR-E5.2; PR-E5.3","Beban pokok – overhead listrik, kemasan, penyusutan")
x.fm("BIAYA_KG",6,"Biaya per kg produk beku","Cost per frozen kg","Rp/kg","TARIF",f"{E3}HPP_UNIT[p]","p","PR-E5.6",ue="c")
x.sub("PERS_JADI",6,"Persediaan barang jadi beku","Frozen finished goods inventory",f"JUMLAH_p({E3}SALDO_JADI[p])","F4","PR-E5.6; PR-E6.4","Persediaan barang jadi beku")
x.cek("CEK_BIAYA_TAHAP","Cek biaya produksi model sama dengan kartu biaya lot","Model production cost vs lot cost card check","Rp",
      f"JUMLAH_p({E3}BIAYA_PROD[p]) - JUMLAH_p({E3}COGM_KARTU[p])","-","PR-E5.6","T3",cat="Hanya bulan AKTUAL; bahan, upah, energi, kemasan, dan overhead per lot dikurangi kredit ikutan dibandingkan dengan kartu biaya lot")
# --- PR-E6 dan penjualan
x.pt("DIO_JADI_L3","Hari stok barang jadi beku","Frozen stock days","hari","p",E3+"DIO_JADI","PR-E6.3",ars="KUANTITAS")
x.pt("SUSUT_COLD","Barang jadi dihapus atau susut di cold storage","Cold storage write-off","%","p",E3+"PENGHAPUSAN_PCT","PR-E6.3")
x.pt("VOL_JUAL_BEKU","Volume penjualan produk beku","Frozen sales volume","kg","p,c",E3+"VOL_JUAL","PR-E6.3",ars="KUANTITAS")
x.pt("HARGA_JUAL_BEKU","Harga jual per kg menurut ukuran","Selling price per kg by size","Rp/kg","p,c",E3+"HARGA","PR-E4.3",ue="p")
x.pt("POTONGAN_MUTU","Potongan mutu dan program dagang","Quality and trade deductions","%","p,c",E3+"DISKON_PCT","PR-E6.2")
x.fm("HARGA_BERSIH_KG",3,"Harga bersih per kg","Net price per kg","Rp/kg","TARIF",f"{E3}HARGA_NETO[p]","p","PR-E4.3")
x.fm("MARGIN_KG",6,"Margin per kg produk beku","Margin per frozen kg","Rp/kg","TARIF",f"{E3}MARGIN_UNIT[p]","p","PR-E5.6",ue="m")
x.fm("HARI_STOK",14,"Hari stok barang jadi","Finished stock days","hari","KUANTITAS",f"{E3}STOK_JADI_UNIT[p] / ({E3}VOL_JUAL_P[p] / L1.1.HARI_KAL)","p","PR-E6.3")
x.fm("MODAL_KERJA_PERS",14,"Modal kerja persediaan beku","Frozen inventory working capital","Rp","MEMO",f"{E3}STOK_JADI_UNIT[p] * {E3}HPP_UNIT[p]","p","PR-E6.4",ue="wc",fsli="Persediaan barang jadi beku")
# --- tie
x.cek("CEK_KOHORT_TUTUP","Cek saldo aset biologis kohort menurut model sama dengan neraca saldo","Cohort balance model vs trial balance check","Rp",
      f"JUMLAH_h({E4}BIO_BIAYA[h]) - {E4}BIO_GL","-","PR-E2.7","T1",cat="Hanya bulan AKTUAL; kohort ditutup tidak boleh menyisakan saldo di neraca saldo")
x.cek("CEK_MASSA_LOT","Cek kg diterima sama dengan produk, ikutan, dan susut","Lot mass balance check","kg",
      "(" + " + ".join(f"{E3}PAKAI_M[m={m}]" for m in RAW8) + f") - JUMLAH_p({E3}VOL_PROD[p]) - JUMLAH_p(JUMLAH_s({E3}SUSUT_UNIT[p,s]) + JUMLAH_b({E3}IKUTAN_UNIT[p,b]))","-","PR-E4.2","T2",cat="Berlaku bila selisih pakai dan proses ulang kosong")

# --- biaya bersama dan transfer internal
bersama_internal(x, "PR-E2.1", "PR-E4.1", "tambak", "pabrik pengolahan",
                 "jam orang teknisi kolam dan luas kolam", "jam orang lini pabrik dan jam mesin pembekuan",
                 [("PABRIK_SENDIRI", "hasil panen ke pabrik sendiri", "pabrik pengolahan sendiri")], "PR-E3.2")
cek_transfer_rp(x, ["udang segar tambak sendiri", "ikan segar tambak sendiri"], "PR-E3.2")
catat(x, "ASET_BIOLOGIS", "Tidak ada tanaman perkebunan di sub-industri ini; kolam dicatat sebagai aset biologis engine kohort biologis dan tidak memakai register aset tetap lapis umum")

# =====================================================================================
# PRD-09 perkebunan sawit
# =====================================================================================
x = S("PRD-09", "PRD09"); P = x.p
KH = ["blok tanaman belum menghasilkan","blok tanaman menghasilkan muda","blok tanaman menghasilkan prima","blok tanaman menghasilkan tua"]
KD = ["hamparan tanaman belum menghasilkan","hamparan tanaman menghasilkan"]
BM4 = ["pupuk","herbisida dan pestisida"]
PR4 = ["TBS panen kebun"]
KC4 = ["PKS sendiri","pabrik kelapa sawit pihak ketiga"]
ST3 = ["sterilisasi dan perontokan","pengepresan dan pemisahan inti","klarifikasi dan pemurnian minyak"]
IK3 = ["tandan kosong","inti sawit","cangkang"]
PR3 = ["CPO"]
KC3 = ["kilang dan pembeli domestik","pembeli ekspor"]
BM3 = ["TBS kebun sendiri","TBS plasma","TBS pihak ketiga","jasa angkut TBS","bahan kimia dan penolong PKS"]
EN3 = ["listrik jaringan","solar"]
cat_e4 = "Dimiliki engine kohort biologis (L2.E4): pembibitan, tanaman belum dan sudah menghasilkan, panen TBS, dan penjualan TBS ke luar"
cat_e3 = "Dimiliki engine konversi yield (L2.E3): penerimaan TBS, pengolahan di PKS, CPO, inti sawit, dan penjualannya. TBS kebun sendiri datang lewat transfer dari L2.E4"
x.dimensi("BLOK","h",E4+"KOHORT","Anggota blok tanaman menurut fase","Planting block members by phase",KH,"PR-E1.1",cat_e4)
x.dimensi("HAMPARAN","s",E4+"KANDANG","Anggota hamparan kebun","Estate tract members",KD,"PR-E3.1")
x.dimensi("BAHAN_K","m",E4+"BAHAN","Anggota bahan kebun","Estate input members",BM4,"PR-E2.1")
x.dimensi("PRODUK_K","p",E4+"PRODUK","Anggota hasil kebun","Estate output members",PR4,"PR-E3.5","Hanya TBS; aliran uang CPO dan inti dimiliki L2.E3")
x.dimensi("KANAL_K","c",E4+"KANAL","Anggota kanal TBS","FFB channels",KC4,"PR-E3.5","Kanal PKS sendiri hanya transfer harga pokok")
x.dimensi("TAHAP","s",E3+"STASIUN","Anggota tahap PKS","Mill stages",ST3,"PR-E5.1",cat_e3)
x.dimensi("IKUTAN","b",E3+"IKUTAN","Anggota produk ikutan PKS","Mill by-products",IK3,"PR-E5.4")
x.dimensi("PRODUK_M","p",E3+"PRODUK","Anggota produk PKS","Mill products",PR3,"PR-E5.4")
x.dimensi("KANAL_M","c",E3+"KANAL","Anggota kanal CPO","CPO channels",KC3,"PR-E6.2")
x.dimensi("BAHAN_M","m",E3+"BAHAN","Anggota bahan PKS","Mill input members",BM3,"PR-E4.5")
x.dimensi("ENERGI","j",E3+"JENIS_ENERGI","Anggota jenis energi PKS","Mill energy types",EN3,"PR-E5.1")
# --- PR-E1
x.pt("LUAS_BLOK","Luas blok","Block area","ha","h",E4+"LUAS_H","PR-E1.1",ars="KUANTITAS",src="Peta blok dan sensus pokok")
x.pt("POKOK_HA","Pokok per hektare","Palms per hectare","pokok/ha","h","","PR-E1.1")
x.pt("LUAS_TANAM","Luas ditanam bulan ini","Area planted this month","ha","h","","PR-E1.1",ars="KUANTITAS",cat="Kosong pada bulan tanpa penanaman")
x.fm("TANAM_POKOK",2,"Pokok ditanam","Palms planted","pokok","KUANTITAS",f"{P}LUAS_TANAM[h] * {P}POKOK_HA[h]","h","PR-E1.3",masuk=E4+"MASUK")
x.pt("UMUR_TANAM","Umur tanaman saat tercatat","Palm age when recorded","hari","h",E4+"UMUR_MASUK","PR-E1.1",ars="KUANTITAS")
x.pt("HAMPARAN_BLOK","Hamparan tempat blok","Tract of block","teks","h",E4+"KANDANG_H","PR-E1.1",ars="TEKS",cat="; ".join(KD))
x.pt("HARGA_BIBIT","Harga bibit siap tanam","Seedling price","Rp/pokok","h",E4+"HARGA_MASUK","PR-E1.2")
x.pt("AFKIR_BIBIT_PCT","Bibit mati atau diafkir saat tanam","Seedling loss at planting","%","h",E4+"MATI_TIBA_PCT","PR-E1.2")
x.pt("MORT_POKOK","Pokok mati per bulan","Monthly palm loss","%","h",E4+"MORT_PCT","PR-E1.1")
x.pt("PORSI_KAPITAL_BLOK","Porsi biaya dikapitalisasi","Capitalised cost share","%","h",E4+"PORSI_KAPITAL","PR-E1.4",cat="Penuh pada blok belum menghasilkan; kosong pada blok menghasilkan")
x.pt("PORSI_TM","Porsi pokok menghasilkan","Mature share","%","h",E4+"PORSI_PRODUKTIF","PR-E1.6",cat="Kosong pada blok belum menghasilkan; penuh pada blok menghasilkan")
x.pt("UMUR_EKONOMIS","Umur ekonomis tanaman","Economic life of palms","hari","h",E4+"UMUR_AFKIR","PR-E1.6",ars="KUANTITAS",cat="Dasar penyusutan tanaman menghasilkan")
x.pt("HK_HA_TAHUN","Hari kerja per hektare per tahun","Workdays per hectare per year","HK/ha","h","","PR-E1.3")
x.pt("JAM_PER_HK","Jam kerja per hari kerja","Hours per workday","jam","-","","PR-E1.3",ars="KUANTITAS")
x.fm("JAM_ORANG_POKOK",9,"Jam orang per pokok per hari","Labour hours per palm-day","jam/pokok-hari","TARIF",
     f"{P}HK_HA_TAHUN[h] * {P}JAM_PER_HK / {P}POKOK_HA[h] / {BLN} / L1.1.HARI_KAL","h","PR-E1.3",masuk=E4+"JAM_ORANG_EKOR_HARI")
x.fm("BIAYA_BIBIT_POKOK",6,"Biaya bibit per pokok","Seedling cost per palm","Rp/pokok","TARIF",f"{E4}BELI_MASUK[h] / {E4}MASUK[h]","h","PR-E1.2")
x.fm("BIAYA_TBM_HA",6,"Biaya tanaman belum menghasilkan kumulatif per hektare","Immature cost per hectare","Rp/ha","TARIF",f"{E4}BIO_BIAYA[h] / {P}LUAS_BLOK[h]","h","PR-E1.4",
     cat="Bunga pinjaman yang seharusnya dikapitalisasi belum dimodelkan; kandidat naik lapis")
x.fm("LUAS_TBM",2,"Luas belum menghasilkan","Immature area","ha","KUANTITAS",f"{P}LUAS_BLOK[h] * ({SATU} - {P}PORSI_TM[h])","h","PR-E1.4")
x.fm("LUAS_TM",2,"Luas menghasilkan","Mature area","ha","KUANTITAS",f"{P}LUAS_BLOK[h] * {P}PORSI_TM[h]","h","PR-E1.6")
x.sub("TBM_SALDO",6,"Tanaman belum menghasilkan","Immature plantings",f"JUMLAH_h({E4}BIO_BELUM[h])","F1","PR-E1.2; PR-E1.3; PR-E1.4","Tanaman belum menghasilkan")
x.sub("TM_SALDO",6,"Tanaman menghasilkan","Mature plantings",f"JUMLAH_h({E4}BIO_HASIL[h])","F2","PR-E1.6","Tanaman menghasilkan")
x.sub("TM_AMORT",6,"Penyusutan tanaman menghasilkan","Mature planting amortisation",f"JUMLAH_h({E4}AMORT[h])","F2","PR-E1.6","Penyusutan tanaman menghasilkan")
# --- PR-E2
x.pt("DOSIS_TAHUN","Dosis bahan per pokok per tahun","Annual dose per palm","kg/pokok","h,m","","PR-E2.1",cat="Pupuk dalam kg; herbisida dalam liter")
x.fm("KONS_BAHAN",5,"Pemakaian bahan per pokok per hari","Input use per palm-day","kg/pokok-hari","TARIF",f"{P}DOSIS_TAHUN[h,m] / {BLN} / L1.1.HARI_KAL","h,m","PR-E2.1",masuk=E4+"KONS_EKOR_HARI")
x.pt("HARGA_PUPUK","Harga pupuk","Fertiliser price","Rp/kg","-",E4+"HARGA_LOKAL[m=pupuk]","PR-E2.2")
x.pt("HARGA_HERBISIDA","Harga herbisida dan pestisida","Herbicide price","Rp/kg","-",E4+"HARGA_LOKAL[m=herbisida dan pestisida]","PR-E2.3")
x.pt("DIO_BAHAN_KEBUN","Hari stok bahan kebun","Estate input stock days","hari","m",E4+"DIO_BAHAN","PR-E2.2",ars="KUANTITAS")
x.sub("BEBAN_PEMELIHARAAN",5,"Beban pupuk dan pemeliharaan","Fertiliser and upkeep cost",f"JUMLAH_h({E4}PAKAI_RP_H[h])","F3","PR-E2.2; PR-E2.3","Beban pokok – pemupukan dan pemeliharaan")
x.fm("UPKEEP_HA",6,"Biaya pemeliharaan per hektare","Upkeep cost per hectare","Rp/ha","TARIF",f"({E4}PAKAI_RP_H[h] + {E4}UPAH_H[h]) / {P}LUAS_BLOK[h]","h","PR-E2.6",ue="up")
# --- PR-E3
x.pt("JML_ANCAK","Jumlah ancak panen","Harvest plots","unit","s",E4+"JML_KANDANG","PR-E3.1",ars="KUANTITAS")
x.pt("POKOK_ANCAK","Pokok per ancak","Palms per plot","pokok/ancak","s",E4+"KAP_EKOR","PR-E3.1")
x.pt("PEMANEN_ANCAK","Pemanen per ancak","Harvesters per plot","orang","s",E4+"ORANG_PER_KANDANG","PR-E3.1",ars="KUANTITAS")
x.pt("BORONG_RAWAT","Upah borongan perawatan per pokok-hari","Upkeep piece rate per palm-day","Rp/pokok-hari","s","","PR-E3.2")
x.pt("PREMI_JANJANG","Premi panen per janjang","Harvest premium per bunch","Rp/janjang","s","","PR-E3.2")
x.fm("JANJANG_RATA",2,"Janjang per pokok-hari rata-rata hamparan","Average bunches per palm-day","janjang/pokok-hari","TARIF",
     f"JUMLAH_h({E4}HASIL_UNIT[h: {E4}KANDANG_H=s]) / JUMLAH_h({E4}EKOR_HARI[h: {E4}KANDANG_H=s])","s","PR-E3.2")
x.fm("TARIF_UPAH_POKOK",9,"Upah borongan dan premi per pokok-hari","Piece rate and premium per palm-day","Rp/pokok-hari","TARIF",
     f"{P}BORONG_RAWAT[s] + {P}PREMI_JANJANG[s] * {P}JANJANG_RATA[s]","s","PR-E3.2",masuk=E4+"TARIF_UPAH_EKOR")
x.pt("JANJANG_POKOK_HARI","Janjang per pokok produktif per hari","Bunches per productive palm-day","janjang","h",E4+"HASIL_EKOR_HARI","PR-E3.4")
x.pt("BJR","Berat janjang rata-rata","Average bunch weight","kg/janjang","h",E4+"BERAT_HASIL","PR-E3.4")
x.pt("BAURAN_TBS","Bauran hasil menjadi TBS","Yield mix to FFB","%","h,p",E4+"BAURAN_HASIL","PR-E3.4",cat="Penuh untuk blok menghasilkan")
x.pt("PORSI_KANAL_TBS","Porsi TBS menurut kanal","FFB share by channel","%","p,c",E4+"PORSI_KANAL","PR-E3.5",cat="Kebun tanpa PKS menjual seluruh TBS ke pihak ketiga")
x.pt("HARGA_TBS_LUAR","Harga jual TBS ke pihak ketiga","FFB selling price","Rp/kg","p",E4+"HARGA[c=pabrik kelapa sawit pihak ketiga]","PR-E3.5")
x.pt("DIO_TBS_KEBUN","Hari stok TBS belum diolah","Unprocessed FFB stock days","hari","p",E4+"DIO_STOK","PR-E3.5",ars="KUANTITAS")
x.fm("HARGA_TRANSFER_TBS",6,"Harga transfer TBS ke PKS","FFB transfer price to mill","Rp/kg","TARIF",f"{E4}HPP_KG[p=TBS panen kebun] / ({SATU} + L1.17.SKEN_HARGA)","-","PR-E3.5",
     masuk=f"{E4}HARGA[p=TBS panen kebun,c=PKS sendiri]",cat="Harga transfer = biaya rata-rata per kg dibagi faktor skenario harga; tanpa laba antar-engine")
x.fm("HARGA_TBS_SENDIRI",5,"Harga bahan TBS kebun sendiri","Own FFB input price","Rp/kg","TARIF",f"{P}HARGA_TRANSFER_TBS * ({SATU} + L1.17.SKEN_HARGA) * ({SATU} - {E3}REFAKSI_PCT[m=TBS kebun sendiri]) / ({SATU} + L1.17.SKEN_BAHAN)","-","PR-E3.5",masuk=f"{E3}HARGA_LOKAL[m=TBS kebun sendiri]",
     cat="Harga transfer dengan faktor skenario harga dinetralkan, dikali sisa berat setelah refaksi bahan sendiri dan dibagi faktor skenario bahan; setelah dibagi sisa berat dan dikali skenario bahan nilainya sama dengan biaya per kg")
x.cek("CEK_TRANSFER_TBS","Cek kuantitas transfer TBS","FFB transfer quantity check","kg",
      f"{E4}VOL_JUAL_BP[p=TBS panen kebun,c=PKS sendiri] - {E3}BELI_UNIT[m=TBS kebun sendiri]","-","PR-E3.5",cat="TBS keluar kebun sama dengan TBS masuk PKS")
x.fm("HASIL_KG_HA",6,"Hasil TBS per hektare","FFB yield per hectare","kg/ha","TARIF",f"{E4}HASIL_KG[h] / {P}LUAS_TM[h]","h","PR-E3.5",ue="yld")
x.sub("BEBAN_PANEN_ANGKUT",9,"Beban panen dan angkut","Harvest and haul cost",
      f"JUMLAH_s({E4}EKOR_HARI_S[s] * {E4}TARIF_UPAH_EKOR[s]) + JUMLAH_p({E3}BIAYA_BAHAN[p,m=jasa angkut TBS])","F4","PR-E3.2; PR-E3.5","Beban pokok – panen dan angkut")
# --- PR-E4 pembelian TBS
x.pt("PORSI_BAHAN_MASUK","Porsi bahan per unit TBS masuk","Input share per unit of FFB","kg/kg","p,m",E3+"RESEP_MASUK","PR-E4.1",cat="Porsi TBS kebun sendiri, plasma, dan pihak ketiga menutup massa masuk; jasa angkut mengikuti TBS kebun sendiri")
for nm, jp, mb in [("PLASMA","plasma","TBS plasma"),("PIHAK3","pihak ketiga","TBS pihak ketiga")]:
    x.pt("HARGA_TBS_"+nm,f"Harga TBS {jp}",f"FFB price {jp}","Rp/kg","-","","PR-E4.5")
    x.pt("POTONGAN_"+nm,f"Potongan TBS {jp}",f"FFB deduction {jp}","%","-","","PR-E4.2")
    x.fm("HARGA_EFEKTIF_"+nm,5,f"Harga TBS {jp} setelah potongan",f"Net FFB price {jp}","Rp/kg","TARIF",f"{P}HARGA_TBS_{nm} * ({SATU} - {P}POTONGAN_{nm})","-","PR-E4.5",
         masuk=f"{E3}HARGA_LOKAL[m={mb}]",ue="buy")
x.pt("HARGA_ANGKUT","Tarif angkut TBS","Haulage rate","Rp/kg","-",E3+"HARGA_LOKAL[m=jasa angkut TBS]","PR-E3.5")
x.pt("HARGA_KIMIA_PKS","Harga bahan kimia dan penolong","Mill chemical price","Rp/kg","-",E3+"HARGA_LOKAL[m=bahan kimia dan penolong PKS]","PR-E5.7")
x.pt("DIO_BAHAN_PKS","Hari stok bahan PKS","Mill input stock days","hari","m",E3+"DIO_BAHAN","PR-E4.5",ars="KUANTITAS")
x.sub("PERS_TBS",5,"Persediaan TBS dan penolong","FFB and consumables inventory",
      " + ".join(f"{E3}SALDO_BAHAN[m={m}]" for m in BM3[:3]) + f" + JUMLAH_p({E4}SALDO_HASIL[p])","F5","PR-E4.5","Persediaan bahan baku TBS")
x.sub("UTANG_TBS",5,"Utang pemasok TBS","FFB supplier payable",
      f"({E3}BELI_RP[m=TBS plasma] + {E3}BELI_RP[m=TBS pihak ketiga]) * L1.14.DPO_BAHAN / L1.1.HARI_KAL","F5","PR-E4.5","Utang usaha pemasok TBS",cat="Sudah termasuk dalam utang bahan di lapis umum; baris ini analisis")
# --- PR-E5
x.pt("LINI_TAHAP","Jumlah lini per tahap","Lines per stage","lini","s",E3+"LINI","PR-E5.1",ars="KUANTITAS")
x.pt("KAP_JAM_TAHAP","Kapasitas TBS per jam per lini","FFB capacity per line-hour","kg/jam","s",E3+"KAP_JAM","PR-E5.1")
x.pt("SHIFT_TAHAP","Shift per hari","Shifts per day","shift","s",E3+"SHIFT","PR-E5.1",ars="KUANTITAS")
x.pt("JAM_SHIFT_TAHAP","Jam olah per shift","Processing hours per shift","jam","s",E3+"JAM_SHIFT","PR-E5.1",ars="KUANTITAS")
x.pt("HENTI_TAHAP","Waktu henti pabrik","Mill downtime","%","s",E3+"HENTI_PCT","PR-E5.2")
x.pt("JAM_MESIN_KG","Jam mesin per kg masuk tahap","Machine hours per input kg","jam/kg","p,s",E3+"JAM_MESIN_UNIT","PR-E5.1")
x.pt("ORANG_LINI","Operator per lini per shift","Operators per line per shift","orang","s",E3+"ORANG_PER_LINI","PR-E5.1",ars="KUANTITAS")
x.pt("KOEF_IKUTAN_TAHAP","Porsi produk ikutan dari input tahap","By-product share of stage input","%","b,s",E3+"KOEF_IKUTAN[p=CPO]","PR-E5.4")
x.pt("LOSS_TAHAP","Kehilangan minyak dan susut tahap","Oil loss and shrinkage per stage","%","s","","PR-E5.3",cat="Oil losses menurut titik kehilangan")
x.fm("REND_TAHAP",6,"Rendemen CPO per tahap","CPO yield per stage","%","TARIF",f"{SATU} - JUMLAH_b({P}KOEF_IKUTAN_TAHAP[b,s]) - {P}LOSS_TAHAP[s]","s","PR-E5.3",masuk=E3+"REND_PCT[p=CPO]")
x.pt("ENERGI_KG","Energi per kg TBS masuk tahap","Energy per input kg","kWh/kg","p,s,j",E3+"ENERGI_UNIT","PR-E5.7")
x.pt("HARGA_ENERGI_L3","Harga energi","Energy price","Rp/kWh","j",E3+"HARGA_ENERGI","PR-E5.7")
x.pt("HARGA_IKUTAN_L3","Harga jual produk ikutan","By-product price","Rp/kg","b",E3+"HARGA_IKUTAN","PR-E5.4")
x.pt("BIAYA_JUAL_IKUTAN","Biaya jual produk ikutan","By-product selling share","%","b",E3+"BIAYA_IKUTAN_PCT","PR-E5.4")
x.pt("DIO_IKUTAN_L3","Hari stok produk ikutan","By-product stock days","hari","b",E3+"DIO_IKUTAN","PR-E6.3",ars="KUANTITAS")
x.fm("OER",6,"Rendemen minyak terhadap TBS diolah","Oil extraction rate","%","TARIF",f"{E3}VOL_PROD[p] / {E3}INPUT_UNIT[p]","p","PR-E5.4",ue="oer")
x.fm("KER",6,"Rendemen inti terhadap TBS diolah","Kernel extraction rate","%","TARIF",f"{E3}VOL_IKUTAN[b=inti sawit] / {E3}INPUT_UNIT[p=CPO]","-","PR-E5.4")
x.fm("UTIL_PKS",2,"Utilisasi PKS tahap penentu","Mill bottleneck utilisation","%","TARIF",f"{E3}UTIL_PENENTU","-","PR-E5.1",ue="util")
x.fm("BIAYA_OLAH_KG",6,"Biaya olah per kg CPO","Processing cost per CPO kg","Rp/kg","TARIF",f"({E3}UPAH_PRODUK[p] + {E3}ENERGI[p] + {E3}OVH_PRODUK[p]) / {E3}VOL_PROD[p]","p","PR-E5.7",ue="mill")
x.sub("BEBAN_OLAH",4,"Beban pengolahan PKS","Mill processing cost",f"JUMLAH_p({E3}UPAH_PRODUK[p] + {E3}ENERGI[p] + {E3}OVH_PRODUK[p])","F6","PR-E5.7","Beban pokok – biaya pengolahan")
x.cek("CEK_CPO_SOUNDING","Cek CPO produksi sama dengan sounding tangki","CPO output vs tank sounding check","kg",f"{E3}VOL_PROD[p=CPO] - {P}CPO_SOUNDING","-","PR-E5.4","T2",cat="Hanya bulan AKTUAL; selisih berarti oil losses tak terukur atau sounding salah")
x.add("CPO_SOUNDING",16,"CPO menurut sounding tangki","CPO per tank sounding","kg","AKTUAL","KUANTITAS",lk="PR-E6.1",src="Sounding tangki timbun")
x.add("TBS_RESTAN_FISIK",5,"TBS restan akhir menurut hitung fisik","Closing FFB on hand per physical count","kg","AKTUAL","KUANTITAS",dim="m",lk="PR-E5.1",src="Berita acara hitung restan TBS di loading ramp")
x.cek("CEK_TBS_PKS","Cek restan TBS model sama dengan hitung fisik","Mill FFB on hand model vs physical count check","kg",
      f"{E3}STOK_UNIT[m] - {P}TBS_RESTAN_FISIK[m]","m","PR-E5.1","T1",cat="Hanya bulan AKTUAL; stok awal ditambah TBS kebun dan beli dikurangi TBS diolah dibandingkan dengan restan hasil hitung fisik")
# --- PR-E6 dan penjualan
x.pt("DIO_JADI_L3","Hari stok CPO di tangki","CPO tank stock days","hari","p",E3+"DIO_JADI","PR-E6.3",ars="KUANTITAS")
x.pt("SUSUT_TANGKI","Susut CPO di tangki","CPO tank loss","%","p",E3+"PENGHAPUSAN_PCT","PR-E6.3")
x.pt("VOL_JUAL_CPO","Volume penjualan CPO","CPO sales volume","kg","p,c",E3+"VOL_JUAL","PR-E6.3",ars="KUANTITAS")
x.pt("HARGA_CPO","Harga jual CPO","CPO selling price","Rp/kg","p,c",E3+"HARGA","PR-E6.2",ue="asp")
x.pt("POTONGAN_FFA","Premi atau diskon mutu FFA","FFA quality adjustment","%","p,c",E3+"DISKON_PCT","PR-E6.2")
x.fm("MARGIN_CPO",6,"Margin per kg CPO","Margin per CPO kg","Rp/kg","TARIF",f"{E3}MARGIN_UNIT[p]","p","PR-E6.4",ue="m")
x.fm("KREDIT_PK_KG",6,"Kredit inti per kg CPO","Kernel credit per CPO kg","Rp/kg","TARIF",f"{E3}KREDIT_IKUTAN[p] / {E3}VOL_PROD[p]","p","PR-E5.4",ue="pk")
x.fm("BIAYA_CPO_KG",6,"Biaya per kg CPO","Cost per CPO kg","Rp/kg","TARIF",f"{E3}HPP_UNIT[p]","p","PR-E6.4",ue="c")
x.fm("BIAYA_TBS_CPO",6,"Biaya TBS per kg CPO","FFB cost per CPO kg","Rp/kg","TARIF",
     "(" + " + ".join(f"{E3}BIAYA_BAHAN[p,m={m}]" for m in BM3[:3]) + f") / {E3}VOL_PROD[p]","p","PR-E4.5",ue="tbs")
x.fm("BIAYA_TBS_SENDIRI_KG",6,"Biaya TBS kebun sendiri per kg","Own FFB cost per kg","Rp/kg","TARIF",f"{E4}HPP_KG[p=TBS panen kebun]","-","PR-E3.5",ue="own")
x.fm("DA_CPO_KG",6,"Penyusutan dan amortisasi per kg CPO","D and A per CPO kg","Rp/kg","TARIF",f"(JUMLAH_h({E4}AMORT[h]) + L1.11.PENY_TUJUAN[u=PABRIK]) / {E3}VOL_PROD[p=CPO]","-","PR-E1.6",ue="da")
x.fm("HARI_STOK",14,"Hari stok CPO","CPO stock days","hari","KUANTITAS",f"{E3}STOK_JADI_UNIT[p] / ({E3}VOL_JUAL_P[p] / L1.1.HARI_KAL)","p","PR-E6.3")
x.sub("PERS_JADI",6,"Persediaan CPO dan inti","CPO and kernel inventory",f"JUMLAH_p({E3}SALDO_JADI[p]) + JUMLAH_b({E3}SALDO_IKUTAN[b])","F7","PR-E5.4; PR-E6.3; PR-E6.4","Persediaan barang jadi CPO dan inti")
x.sub("PENDAPATAN_USAHA",3,"Pendapatan CPO, inti, dan TBS luar","CPO, kernel and external FFB revenue",
      f"JUMLAH_p(JUMLAH_c({E3}PDPT_NETO[p,c])) + JUMLAH_b({E3}PDPT_IKUTAN[b]) + {E4}PDPT_NETO[p=TBS panen kebun,c=pabrik kelapa sawit pihak ketiga]","F8","PR-E6.3","Pendapatan usaha – CPO, inti, TBS")
x.cek("CEK_TBM_TM","Cek saldo tanaman belum dan sudah menghasilkan menurut model sama dengan neraca saldo","Immature plus mature plantings model vs trial balance check","Rp",
      f"JUMLAH_h({E4}BIO_BELUM[h] + {E4}BIO_HASIL[h] - {E4}ADJ_NW[h]) - {E4}BIO_GL","-","PR-E1.6","T3",cat="Hanya bulan AKTUAL; biaya blok yang beralih dari belum ke sudah menghasilkan tetap berada dalam saldo biaya perolehan di neraca saldo")

# --- biaya bersama, transfer internal, dan keputusan tanaman
bersama_internal(x, "PR-E1.3", "PR-E5.1", "kebun", "PKS",
                 "jam orang kerja per hektare dan luas blok", "jam orang operator PKS dan jam mesin olah",
                 [("PKS_SENDIRI", "TBS ke PKS sendiri", "PKS sendiri")], "PR-E3.5")
cek_transfer_rp(x, ["TBS kebun sendiri"], "PR-E3.5")
catat(x, "TBM_SALDO", PLANTASI)
catat(x, "TM_SALDO", "Mengikuti keputusan tanaman perkebunan pada baris tanaman belum menghasilkan")

# =====================================================================================
# PRD-10 karet, tebu, kakao
# =====================================================================================
x = S("PRD-10", "PRD10"); P = x.p
KH = ["blok karet belum menghasilkan","blok karet menghasilkan","petak tebu tanaman pertama","petak tebu keprasan","blok kakao menghasilkan"]
KD = ["hamparan karet","hamparan tebu","hamparan kakao"]
BM4 = ["pupuk","pestisida dan herbisida"]
PR4 = ["karet kering kebun","tebu tebang kebun","biji kakao basah kebun"]
KC4 = ["pabrik pengolahan sendiri","pembeli luar"]
ST3 = ["penggilingan dan pencucian karet","pengeringan karet","pengepresan dan kemas karet","penggilingan tebu dan ekstraksi nira","pemurnian dan kristalisasi gula","fermentasi kakao","pengeringan kakao"]
IK3 = ["tetes tebu","ampas dan blotong"]
PR3 = ["karet remah","gula kristal","biji kakao kering"]
KC3 = ["pembeli domestik","pembeli ekspor"]
BM3 = ["karet kebun sendiri","karet petani","tebu kebun sendiri","tebu rakyat","biji kakao basah kebun sendiri","biji kakao basah petani","jasa tebang dan angkut tebu","bahan penolong olah","kemasan dan karung"]
EN3 = ["bahan bakar dryer dan boiler","listrik jaringan"]
cat_e4 = "Dimiliki engine kohort biologis (L2.E4): kebun, petak tebu, sampai hasil panen atau sadap dan penjualannya ke luar. Populasi tebu dihitung dalam hektare"
cat_e3 = "Dimiliki engine konversi yield (L2.E3): pengolahan karet, gula, dan kakao serta penjualan produk olahan. Bahan kebun sendiri datang lewat transfer dari L2.E4"
x.dimensi("BLOK","h",E4+"KOHORT","Anggota kohort kebun dan petak","Plantation cohort members",KH,"PR-E1.1",cat_e4)
x.dimensi("HAMPARAN","s",E4+"KANDANG","Anggota hamparan","Tract members",KD,"PR-E1.1")
x.dimensi("BAHAN_K","m",E4+"BAHAN","Anggota bahan kebun","Estate input members",BM4,"PR-E1.2")
x.dimensi("PRODUK_K","p",E4+"PRODUK","Anggota hasil kebun","Estate outputs",PR4,"PR-E2.2","Hanya hasil mentah; aliran uang produk olahan dimiliki L2.E3")
x.dimensi("KANAL_K","c",E4+"KANAL","Anggota kanal hasil kebun","Estate channels",KC4,"PR-E2.2","Kanal pabrik pengolahan sendiri hanya transfer harga pokok")
x.dimensi("TAHAP","s",E3+"STASIUN","Anggota tahap pabrik","Plant stages",ST3,"PR-E3.2",cat_e3)
x.dimensi("IKUTAN","b",E3+"IKUTAN","Anggota produk samping","Side products",IK3,"PR-E5.5")
x.dimensi("PRODUK_P","p",E3+"PRODUK","Anggota produk olahan","Processed products",PR3,"PR-E3.7")
x.dimensi("KANAL_P","c",E3+"KANAL","Anggota kanal produk olahan","Processed channels",KC3,"PR-E3.4")
x.dimensi("BAHAN_P","m",E3+"BAHAN","Anggota bahan pabrik","Plant inputs",BM3,"PR-E2.3")
x.dimensi("ENERGI","j",E3+"JENIS_ENERGI","Anggota jenis energi","Energy types",EN3,"PR-E3.2")
# --- PR-E1
x.pt("LUAS_BLOK","Luas kohort","Cohort area","ha","h",E4+"LUAS_H","PR-E1.1",ars="KUANTITAS")
x.pt("KEPADATAN","Populasi per hektare","Population per hectare","populasi/ha","h","","PR-E1.1",cat="Pokok untuk karet dan kakao; hektare per hektare untuk tebu")
x.pt("LUAS_TANAM","Luas ditanam atau diprasi bulan ini","Area planted or ratooned","ha","h","","PR-E1.1",ars="KUANTITAS",cat="Keprasan ke- menentukan anggota kohort tebu")
x.fm("POPULASI_MASUK",2,"Populasi masuk kohort","Population entering cohort","populasi","KUANTITAS",f"{P}LUAS_TANAM[h] * {P}KEPADATAN[h]","h","PR-E1.1",masuk=E4+"MASUK")
x.pt("UMUR_TANAM","Umur saat tercatat","Age when recorded","hari","h",E4+"UMUR_MASUK","PR-E1.1",ars="KUANTITAS")
x.pt("HAMPARAN_BLOK","Hamparan tempat kohort","Tract of cohort","teks","h",E4+"KANDANG_H","PR-E1.1",ars="TEKS",cat="; ".join(KD))
x.pt("MORT_POPULASI","Populasi mati per bulan","Monthly population loss","%","h",E4+"MORT_PCT","PR-E1.3",cat="Luas terserang hama atau penyakit menjadi populasi hilang")
x.pt("PORSI_KAPITAL_BLOK","Porsi biaya dikapitalisasi","Capitalised cost share","%","h",E4+"PORSI_KAPITAL","PR-E1.2",cat="Penuh pada blok belum menghasilkan dan petak tebu sebelum panen")
x.pt("PORSI_PRODUKTIF_BLOK","Porsi populasi menghasilkan","Productive share","%","h",E4+"PORSI_PRODUKTIF","PR-E1.4",cat="Penuh pada karet dan kakao menghasilkan; kosong pada tebu")
x.pt("UMUR_EKONOMIS","Umur ekonomis kebun","Economic life","hari","h",E4+"UMUR_AFKIR","PR-E1.4",ars="KUANTITAS")
x.pt("HK_HA_TAHUN","Hari kerja per hektare per tahun","Workdays per hectare per year","HK/ha","h","","PR-E1.2")
x.pt("JAM_PER_HK","Jam kerja per hari kerja","Hours per workday","jam","-","","PR-E1.2",ars="KUANTITAS")
x.fm("JAM_ORANG_POPULASI",9,"Jam orang per populasi per hari","Labour hours per unit-day","jam/populasi-hari","TARIF",
     f"{P}HK_HA_TAHUN[h] * {P}JAM_PER_HK / {P}KEPADATAN[h] / {BLN} / L1.1.HARI_KAL","h","PR-E1.2",masuk=E4+"JAM_ORANG_EKOR_HARI")
x.pt("DOSIS_TAHUN","Dosis bahan per populasi per tahun","Annual dose per unit","kg/populasi","h,m","","PR-E1.2")
x.fm("KONS_BAHAN",5,"Pemakaian bahan per populasi per hari","Input use per unit-day","kg/populasi-hari","TARIF",f"{P}DOSIS_TAHUN[h,m] / {BLN} / L1.1.HARI_KAL","h,m","PR-E1.2",masuk=E4+"KONS_EKOR_HARI")
x.pt("HARGA_PUPUK","Harga pupuk","Fertiliser price","Rp/kg","-",E4+"HARGA_LOKAL[m=pupuk]","PR-E1.2")
x.pt("HARGA_PESTISIDA","Harga pestisida dan herbisida","Pesticide price","Rp/kg","-",E4+"HARGA_LOKAL[m=pestisida dan herbisida]","PR-E1.3")
x.pt("DIO_BAHAN_KEBUN","Hari stok bahan kebun","Estate input stock days","hari","m",E4+"DIO_BAHAN","PR-E1.2",ars="KUANTITAS")
x.pt("BIBIT_HARGA","Harga bibit atau bahan tanam per populasi","Planting stock price","Rp/populasi","h",E4+"HARGA_MASUK","PR-E1.1")
x.pt("TARGET_HASIL","Target hasil per populasi produktif per hari","Target yield per productive unit-day","satuan hasil","h",E4+"HASIL_EKOR_HARI","PR-E1.7",cat="Karet dalam kg basah; kakao dalam buah")
x.pt("BERAT_PER_HASIL","Berat per satuan hasil","Weight per yield unit","kg","h",E4+"BERAT_HASIL","PR-E2.2",cat="Karet diisi kadar karet kering; kakao diisi kg biji basah per buah")
x.pt("BAURAN_HASIL_KEBUN","Bauran hasil berulang menjadi produk","Recurring yield mix","%","h,p",E4+"BAURAN_HASIL","PR-E2.2")
x.pt("PERTUMBUHAN_TEBU","Pertambahan biomassa tebu per hari","Cane biomass gain per day","kg/ha","h",E4+"ADG","PR-E4.3")
x.pt("PORSI_TEBANG","Porsi petak ditebang","Cane area harvested share","%","h",E4+"PORSI_PANEN","PR-E4.1")
x.pt("BAURAN_TEBANG","Bauran hasil tebang menjadi produk","Harvest mix","%","h,p",E4+"BAURAN_PANEN","PR-E4.3")
x.sub("KEBUN_SALDO",6,"Tanaman belum dan sudah menghasilkan","Immature and mature plantings",f"JUMLAH_h({E4}BIO_BELUM[h] + {E4}BIO_HASIL[h])","F1","PR-E1.1; PR-E1.2","Tanaman belum menghasilkan dan tanaman menghasilkan")
x.sub("BEBAN_KEBUN",5,"Beban pemeliharaan kebun","Estate upkeep cost",f"JUMLAH_h({E4}PAKAI_RP_H[h])","F2","PR-E1.2","Beban pokok – pemeliharaan kebun")
x.fm("UPKEEP_HA",6,"Biaya pemeliharaan per hektare","Upkeep cost per hectare","Rp/ha","TARIF",f"({E4}PAKAI_RP_H[h] + {E4}UPAH_H[h]) / {P}LUAS_BLOK[h]","h","PR-E1.4")
x.fm("HASIL_KG_HA",6,"Hasil per hektare","Yield per hectare","kg/ha","TARIF",f"{E4}KG_OUT[h] / {P}LUAS_BLOK[h]","h","PR-E2.4",ue="yld")
# --- PR-E2/E4/E6 upah sadap, tebang, panen
x.pt("JML_PLOT","Jumlah hanca atau petak kerja","Work plots","unit","s",E4+"JML_KANDANG","PR-E2.1",ars="KUANTITAS")
x.pt("POPULASI_PLOT","Populasi per hanca atau petak","Population per plot","populasi","s",E4+"KAP_EKOR","PR-E2.1")
x.pt("PEKERJA_PLOT","Pekerja per hanca atau petak","Workers per plot","orang","s",E4+"ORANG_PER_KANDANG","PR-E2.1",ars="KUANTITAS")
x.pt("BORONG_RAWAT","Upah borongan perawatan per populasi-hari","Upkeep piece rate","Rp/populasi-hari","s","","PR-E2.2")
x.pt("PREMI_KG","Premi sadap, tebang, atau panen per kg","Tapping or harvest premium per kg","Rp/kg","s","","PR-E2.2")
x.fm("KG_RATA",2,"Hasil kg per populasi-hari rata-rata hamparan","Average kg per unit-day","kg/populasi-hari","TARIF",
     f"JUMLAH_h({E4}KG_OUT[h: {E4}KANDANG_H=s]) / JUMLAH_h({E4}EKOR_HARI[h: {E4}KANDANG_H=s])","s","PR-E2.2")
x.fm("TARIF_UPAH_POPULASI",9,"Upah borongan dan premi per populasi-hari","Piece rate and premium per unit-day","Rp/populasi-hari","TARIF",
     f"{P}BORONG_RAWAT[s] + {P}PREMI_KG[s] * {P}KG_RATA[s]","s","PR-E2.2",masuk=E4+"TARIF_UPAH_EKOR")
x.pt("PORSI_KANAL_KEBUN","Porsi hasil menurut kanal","Output share by channel","%","p,c",E4+"PORSI_KANAL","PR-E2.3")
x.pt("HARGA_JUAL_LUAR","Harga jual hasil kebun ke luar","External selling price of crop","Rp/kg","p",E4+"HARGA[c=pembeli luar]","PR-E2.3")
x.pt("DIO_HASIL_KEBUN","Hari stok hasil kebun","Crop stock days","hari","p",E4+"DIO_STOK","PR-E7.2",ars="KUANTITAS")
for nm, jp, pr, mb, lk in [("KARET","karet","karet kering kebun","karet kebun sendiri","PR-E2.3"),("TEBU","tebu","tebu tebang kebun","tebu kebun sendiri","PR-E4.3"),("KAKAO","kakao","biji kakao basah kebun","biji kakao basah kebun sendiri","PR-E6.2")]:
    x.fm("HARGA_TRANSFER_"+nm,6,f"Harga transfer {jp} ke pabrik",f"Transfer price of {jp}","Rp/kg","TARIF",f"{E4}HPP_KG[p={pr}] / ({SATU} + L1.17.SKEN_HARGA)","-",lk,
         masuk=f"{E4}HARGA[p={pr},c=pabrik pengolahan sendiri]",cat="Harga transfer = biaya rata-rata per kg dibagi faktor skenario harga; tanpa laba antar-engine")
    x.fm("HARGA_BAHAN_SENDIRI_"+nm,5,f"Harga bahan {jp} kebun sendiri",f"Own {jp} input price","Rp/kg","TARIF",f"{P}HARGA_TRANSFER_{nm} * ({SATU} + L1.17.SKEN_HARGA) * ({SATU} - {E3}REFAKSI_PCT[m={mb}]) / ({SATU} + L1.17.SKEN_BAHAN)","-",lk,masuk=f"{E3}HARGA_LOKAL[m={mb}]",ue="own",
         cat="Harga transfer dengan faktor skenario harga dinetralkan, dikali sisa berat setelah refaksi bahan sendiri dan dibagi faktor skenario bahan; setelah dibagi sisa berat dan dikali skenario bahan nilainya sama dengan biaya per kg")
    x.cek("CEK_TRANSFER_"+nm,f"Cek kuantitas transfer {jp}",f"{jp} transfer quantity check","kg",
          f"{E4}VOL_JUAL_BP[p={pr},c=pabrik pengolahan sendiri] - {E3}BELI_UNIT[m={mb}]","-",lk,cat="Kuantitas keluar kebun sama dengan kuantitas masuk pabrik")
# --- bahan pabrik dan harga beli petani
x.pt("PORSI_BAHAN_MASUK","Porsi bahan per unit masuk tahap pertama","Input share per first-stage unit","kg/kg","p,m",E3+"RESEP_MASUK","PR-E2.3",cat="Karet memakai bahan karet; gula memakai tebu dan jasa tebang angkut; kakao memakai biji basah; jumlah bahan baku per produk menutup massa masuk")
x.pt("KEMASAN_KG","Pemakaian kemasan per kg produk","Packing use per product kg","satuan/kg","p",E3+"RESEP_KELUAR[m=kemasan dan karung]","PR-E7.1")
x.pt("PENOLONG_KG","Bahan penolong per kg masuk","Aid material per input kg","kg/kg","p",E3+"RESEP_KELUAR[m=bahan penolong olah]","PR-E5.5")
x.pt("HARGA_BASAH_KARET","Harga lump atau lateks per kg basah","Wet rubber price","Rp/kg","-","","PR-E2.3")
x.pt("KKK_PCT","Kadar karet kering","Dry rubber content","%","-","","PR-E2.3")
x.fm("HARGA_KERING_KARET",5,"Harga per kg kering","Price per dry kg","Rp/kg","TARIF",f"{P}HARGA_BASAH_KARET / {P}KKK_PCT","-","PR-E2.3",masuk=E3+"HARGA_LOKAL[m=karet petani]",ue="buy")
x.pt("HARGA_BASAH_KAKAO","Harga biji basah dari petani","Wet cocoa price","Rp/kg","-",E3+"HARGA_LOKAL[m=biji kakao basah petani]","PR-E6.2",ue="buy")
x.pt("PORSI_PETANI","Porsi gula untuk petani tebu rakyat","Farmer sugar share","%","-","","PR-E5.4",ue="share")
x.pt("HARGA_GULA_REF","Harga gula acuan bagi hasil","Reference sugar price","Rp/kg","-","","PR-E5.4")
x.fm("REND_GULA",6,"Rendemen gula terhadap tebu giling","Sugar yield on cane","%","TARIF",f"{E3}VOL_PROD[p=gula kristal] / {E3}INPUT_UNIT[p=gula kristal]","-","PR-E5.3",ue="ren")
x.fm("HARGA_TEBU_RAKYAT",5,"Harga tebu rakyat dari bagi hasil","Farmer cane price from sharing","Rp/kg","TARIF",f"{P}PORSI_PETANI * {P}REND_GULA * {P}HARGA_GULA_REF","-","PR-E5.4",masuk=E3+"HARGA_LOKAL[m=tebu rakyat]",ue="buy")
x.pt("HARGA_JASA_TEBANG","Tarif tebang dan angkut tebu per kg","Cane cut and haul rate","Rp/kg","-",E3+"HARGA_LOKAL[m=jasa tebang dan angkut tebu]","PR-E4.3")
x.pt("HARGA_PENOLONG","Harga bahan penolong olah","Aid material price","Rp/kg","-",E3+"HARGA_LOKAL[m=bahan penolong olah]","PR-E5.5")
x.pt("HARGA_KEMASAN","Harga kemasan dan karung","Packing price","Rp/satuan","-",E3+"HARGA_LOKAL[m=kemasan dan karung]","PR-E7.1")
x.pt("DIO_BAHAN_PABRIK","Hari stok bahan pabrik","Plant input stock days","hari","m",E3+"DIO_BAHAN","PR-E2.3",ars="KUANTITAS")
x.sub("PERS_BAHAN_PETANI",5,"Persediaan bahan dari petani","Farmer-sourced input inventory",
      " + ".join(f"{E3}SALDO_BAHAN[m={m}]" for m in ["karet petani","tebu rakyat","biji kakao basah petani"]),"F4","PR-E2.3; PR-E6.2","Persediaan bahan baku")
x.sub("UTANG_PETANI",5,"Utang usaha petani","Farmer payable",
      f"({E3}BELI_RP[m=karet petani] + {E3}BELI_RP[m=biji kakao basah petani]) * L1.14.DPO_BAHAN / L1.1.HARI_KAL","F4","PR-E2.3; PR-E6.2","Utang usaha petani",cat="Sudah termasuk dalam utang bahan di lapis umum; baris ini analisis")
x.sub("UTANG_TEBU_RAKYAT",5,"Utang kepada petani tebu","Payable to cane farmers",f"{E3}BELI_RP[m=tebu rakyat] * L1.14.DPO_BAHAN / L1.1.HARI_KAL","F6","PR-E5.4","Utang kepada petani tebu bagi hasil gula",cat="Sudah termasuk dalam utang bahan di lapis umum; baris ini analisis")
# --- kapasitas dan proses pabrik
x.pt("LINI_TAHAP","Jumlah lini per tahap","Lines per stage","lini","s",E3+"LINI","PR-E3.1",ars="KUANTITAS")
x.pt("KAP_JAM_TAHAP","Kapasitas input per jam per lini","Input capacity per line-hour","kg/jam","s",E3+"KAP_JAM","PR-E5.1")
x.pt("SHIFT_TAHAP","Shift per hari","Shifts per day","shift","s",E3+"SHIFT","PR-E5.1",ars="KUANTITAS")
x.pt("JAM_SHIFT_TAHAP","Jam olah per shift","Processing hours per shift","jam","s",E3+"JAM_SHIFT","PR-E5.1",ars="KUANTITAS")
x.pt("HENTI_TAHAP","Waktu henti","Downtime","%","s",E3+"HENTI_PCT","PR-E5.1")
x.pt("JAM_MESIN_KG","Jam mesin per kg masuk tahap","Machine hours per input kg","jam/kg","p,s",E3+"JAM_MESIN_UNIT","PR-E6.3")
x.pt("ORANG_LINI","Operator per lini per shift","Operators per line per shift","orang","s",E3+"ORANG_PER_LINI","PR-E3.1",ars="KUANTITAS")
x.pt("REND_TAHAP","Rendemen per tahap","Stage yield","%","p,s",E3+"REND_PCT","PR-E3.7",cat="Kosong pada tahap yang tidak dilalui produk; karet menurut kadar karet kering dan susut olah, kakao menurut kadar air")
x.pt("KOEF_IKUTAN_TAHAP","Porsi produk samping dari input tahap","Side product share of stage input","%","p,b,s",E3+"KOEF_IKUTAN","PR-E5.5")
x.pt("HARGA_IKUTAN_L3","Harga jual produk samping","Side product price","Rp/kg","b",E3+"HARGA_IKUTAN","PR-E5.5")
x.pt("BIAYA_JUAL_IKUTAN","Biaya jual produk samping","Side product selling share","%","b",E3+"BIAYA_IKUTAN_PCT","PR-E5.5")
x.pt("DIO_IKUTAN_L3","Hari stok produk samping","Side product stock days","hari","b",E3+"DIO_IKUTAN","PR-E5.5",ars="KUANTITAS")
x.pt("ENERGI_KG","Energi per kg masuk tahap","Energy per input kg","satuan/kg","p,s,j",E3+"ENERGI_UNIT","PR-E3.2")
x.pt("HARGA_ENERGI_L3","Harga energi","Energy price","Rp/satuan","j",E3+"HARGA_ENERGI","PR-E3.2")
x.pt("DIO_JADI_L3","Hari stok barang jadi","Finished stock days","hari","p",E3+"DIO_JADI","PR-E7.2",ars="KUANTITAS")
x.pt("SUSUT_GUDANG","Susut barang jadi di gudang","Warehouse shrinkage","%","p",E3+"PENGHAPUSAN_PCT","PR-E7.2")
x.pt("VOL_JUAL_OLAHAN","Volume penjualan produk olahan","Processed sales volume","kg","p,c",E3+"VOL_JUAL","PR-E7.1",ars="KUANTITAS")
x.pt("HARGA_OLAHAN","Harga jual produk olahan","Processed selling price","Rp/kg","p,c",E3+"HARGA","PR-E3.4",ue="asp")
x.pt("POTONGAN_MUTU","Premi atau diskon mutu","Quality adjustment","%","p,c",E3+"DISKON_PCT","PR-E6.5")
x.fm("RENDEMEN_KUM",6,"Rendemen olah kumulatif","Cumulative processing yield","%","TARIF",f"{E3}VOL_PROD[p] / {E3}INPUT_UNIT[p]","p","PR-E3.7",ue="ren")
x.fm("BAHAN_KG",6,"Bahan per kg produk","Input cost per product kg","Rp/kg","TARIF",f"JUMLAH_m({E3}BIAYA_BAHAN[p,m]) / {E3}VOL_PROD[p]","p","PR-E3.7",ue="raw")
x.fm("BIAYA_OLAH_KG",6,"Biaya olah per kg produk","Processing cost per product kg","Rp/kg","TARIF",f"({E3}UPAH_PRODUK[p] + {E3}ENERGI[p] + {E3}OVH_PRODUK[p]) / {E3}VOL_PROD[p]","p","PR-E5.5",ue="olah")
x.fm("KREDIT_SAMPING_KG",6,"Kredit produk samping per kg","Side product credit per kg","Rp/kg","TARIF",f"{E3}KREDIT_IKUTAN[p] / {E3}VOL_PROD[p]","p","PR-E5.5",ue="by")
x.fm("BIAYA_KG",6,"Biaya per kg produk","Cost per product kg","Rp/kg","TARIF",f"{E3}HPP_UNIT[p]","p","PR-E3.7",ue="c")
x.fm("MARGIN_KG",6,"Margin per kg produk","Margin per product kg","Rp/kg","TARIF",f"{E3}MARGIN_UNIT[p]","p","PR-E3.7",ue="m")
x.fm("UTIL_PABRIK",2,"Utilisasi tahap penentu","Bottleneck utilisation","%","TARIF",f"{E3}UTIL_PENENTU","-","PR-E4.6",ue="util")
x.fm("DA_KG",6,"Penyusutan dan amortisasi per kg","D and A per kg","Rp/kg","TARIF",f"(JUMLAH_h({E4}AMORT[h]) + L1.11.PENY_TUJUAN[u=PABRIK]) / JUMLAH_p({E3}VOL_PROD[p])","-","PR-E1.4",ue="da")
x.fm("HARI_STOK",14,"Hari stok barang jadi","Finished stock days","hari","KUANTITAS",f"{E3}STOK_JADI_UNIT[p] / ({E3}VOL_JUAL_P[p] / L1.1.HARI_KAL)","p","PR-E7.2")
x.fm("MODAL_KERJA_PERS",14,"Modal kerja persediaan barang jadi","Finished goods working capital","Rp","MEMO",f"{E3}STOK_JADI_UNIT[p] * {E3}HPP_UNIT[p]","p","PR-E7.3",fsli="Persediaan barang jadi")
x.sub("BEBAN_SADAP_PANEN",9,"Beban sadap, tebang angkut, dan panen","Tapping, cutting, and harvest cost",
      f"JUMLAH_s({E4}EKOR_HARI_S[s] * {E4}TARIF_UPAH_EKOR[s]) + JUMLAH_p({E3}BIAYA_BAHAN[p,m=jasa tebang dan angkut tebu])","F3","PR-E2.2; PR-E4.3","Beban pokok – sadap, tebang angkut, panen")
x.sub("BEBAN_OLAH_ENERGI",4,"Beban pengolahan dan energi","Processing and energy cost",f"JUMLAH_p({E3}UPAH_PRODUK[p] + {E3}ENERGI[p] + {E3}OVH_PRODUK[p])","F5","PR-E3.2; PR-E5.5; PR-E6.4","Beban pokok – biaya pengolahan dan energi")
x.sub("PERS_JADI",6,"Persediaan barang jadi","Finished goods inventory",f"JUMLAH_p({E3}SALDO_JADI[p])","F7","PR-E3.7; PR-E5.4; PR-E6.6; PR-E7.3","Persediaan barang jadi karet, gula, biji kakao")
x.sub("PDPT_SAMPING",3,"Pendapatan tetes dan produk samping","Molasses and side product revenue",f"JUMLAH_b({E3}PDPT_IKUTAN[b])","F8","PR-E5.5","Pendapatan lain – tetes dan produk samping")
# --- cek
x.cek("CEK_KARET","Cek kg kering masuk sama dengan SIR dan susut olah","Dry rubber balance check","kg",
      f"{E3}INPUT_UNIT[p=karet remah] - {E3}VOL_PROD[p=karet remah] - JUMLAH_s({E3}SUSUT_UNIT[p=karet remah,s])","-","PR-E3.7","T1",cat="Per lot; stok barang dalam proses dihitung di engine")
x.add("GULA_PETANI",16,"Gula bagian petani","Farmer sugar share quantity","kg","RUMUS","KUANTITAS",rumus=f"{E3}PAKAI_M[m=tebu rakyat] * {P}REND_GULA",lk="PR-E5.4")
x.add("GULA_PABRIK",16,"Gula bagian pabrik","Mill sugar share quantity","kg","RUMUS","KUANTITAS",rumus=f"{E3}PAKAI_M[m=tebu kebun sendiri] * {P}REND_GULA",lk="PR-E5.4")
x.cek("CEK_GULA","Cek gula produksi sama dengan gula pabrik dan gula petani","Sugar split check","kg",f"{E3}VOL_PROD[p=gula kristal] - {P}GULA_PETANI - {P}GULA_PABRIK","-","PR-E5.4","T2")
x.cek("CEK_KAKAO","Cek rendemen kakao","Cocoa yield check","kg",
      f"{E3}VOL_PROD[p=biji kakao kering] - ({E3}PAKAI_M[m=biji kakao basah kebun sendiri] + {E3}PAKAI_M[m=biji kakao basah petani]) * {P}REND_TAHAP[p=biji kakao kering,s=fermentasi kakao] * {P}REND_TAHAP[p=biji kakao kering,s=pengeringan kakao]","-","PR-E6.4","T3",cat="Kg biji basah dikali rendemen kering sama dengan kg biji kering, selisih berarti stok atau susut")

# --- biaya bersama, transfer internal, dan keputusan tanaman
bersama_internal(x, "PR-E1.2", "PR-E3.1", "kebun dan petak", "pabrik pengolahan",
                 "jam orang per populasi dan luas hamparan", "jam orang lini dan jam mesin tahap",
                 [("PABRIK_SENDIRI", "ke pabrik pengolahan sendiri", "pabrik pengolahan sendiri")], "PR-E2.3")
cek_transfer_rp(x, ["karet kebun sendiri", "tebu kebun sendiri", "biji kakao basah kebun sendiri"], "PR-E2.3")
catat(x, "KEBUN_SALDO", PLANTASI)

# ======================= keluaran =======================
def tulis(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)
for tab, rows in ROWS.items():
    tulis(os.path.join(BP, f"registry-{tab}.csv"), KOL, rows); print(tab, len(rows))
tulis(os.path.join(BP, "akun-tambahan-K10.csv"), ["kunci","nama","lapis","jenis"], [])

# ======================= PETA =======================
NAMA_BAGIAN = {0:"antarmuka",2:"kapasitas",3:"volume, harga, dan pendapatan",4:"biaya dan pool",5:"bahan dan pemakaian",6:"biaya dan margin per produk",
               9:"SDM dan upah",11:"aset tetap",14:"modal kerja",15:"laporan",16:"cek dan rekonsiliasi"}
IDX = {r["id"]: r for rows in ROWS.values() for r in rows}
for _r in csv.DictReader(open(os.path.join(BP, "registry-L1.csv"), encoding="utf-8")): IDX.setdefault(_r["id"], _r)
for fn in os.listdir(BP):
    if re.fullmatch(r"registry-L2-E[34]\.csv", fn):
        for _r in csv.DictReader(open(os.path.join(BP, fn), encoding="utf-8")): IDX.setdefault(_r["id"], _r)
EXTRA = {}; CATATAN = {}; NONKEU = {}; BELUM = {}
def nk(k, ref, t): NONKEU[(k, ref)] = t
def bl(k, ref, t): BELUM[(k, ref)] = t
def ex(k, ref, ids, t=""):
    EXTRA[(k, ref)] = ids
    if t: CATATAN[(k, ref)] = t
# PRD-08
k = "PRD-08"
nk(k,"PR-E2.2","Kualitas air dipantau di luar BP; dampak uangnya masuk lewat mortalitas dan konversi pakan (PR-E2.4, PR-E2.6)")
nk(k,"PR-E6.1","Hitungan karton per lot adalah data persediaan fisik; dampak uangnya masuk lewat susut cold storage (PR-E6.3)")
nk(k,"PR-E6.2","Suhu cold storage dipantau di luar BP; dampak uangnya masuk lewat susut dan penghapusan (PR-E6.3)")
# PRD-09
k = "PRD-09"
nk(k,"PR-E3.3","Janjang per truk dan nomor SPB adalah dokumen angkut; nilainya masuk lewat berat TBS (PR-E3.4) dan tarif angkut (PR-E3.5)")
# PRD-10
k = "PRD-10"
ex(k,"PR-E3.3",["L2.E3.VOL_PROD"],"Kg SIR adalah volume produksi engine konversi yield")
nk(k,"PR-E4.2","Truk dan jam tebang adalah logistik; biayanya masuk lewat tarif tebang dan angkut (PR-E4.3)")
ex(k,"PR-E5.2",["L3.PRD10.REND_TAHAP"],"Pol nira dan kehilangan gula masuk lewat rendemen tahap giling dan pemurnian")
ex(k,"PR-E6.1",["L3.PRD10.TARGET_HASIL","L3.PRD10.BERAT_PER_HASIL"],"Buah dan kg biji basah masuk lewat hasil per pohon dan berat per buah")
for kode, tab in [("PRD-08","L3-PRD-08"),("PRD-09","L3-PRD-09"),("PRD-10","L3-PRD-10")]:
    ref_rows = {}
    for r in ROWS[tab]:
        for tok in re.findall(r"PR-E\d+\.\d+", r["langkah"]): ref_rows.setdefault(tok, []).append(r["id"])
        for n in [y.strip() for y in r["ue_node"].split(";") if y.strip()]: ref_rows.setdefault("ue:" + n, []).append(r["id"])
        for f in [y.strip() for y in r["fsli_ref"].split(";") if y.strip()]: ref_rows.setdefault(f, []).append(r["id"])
    for (k2, ref), ids in EXTRA.items():
        if k2 == kode: ref_rows.setdefault(ref, []).extend(ids)
    inp = list(csv.DictReader(open(os.path.join(PETA_IN, f"PETA-{kode}.csv"), encoding="utf-8")))
    out = []; hit = {"TERPETAKAN":0,"NONKEUANGAN":0,"BELUM":0}; kurang = []
    for r in inp:
        ref = r["langkah"]; ids = []
        for i in ref_rows.get(ref, []):
            if i not in IDX: raise SystemExit(f"PETA {kode} {ref}: id tidak ada {i}")
            if i not in ids: ids.append(i)
        if ids:
            r["baris_bp"] = "; ".join(ids); r["status"] = "TERPETAKAN"
            bag = IDX[ids[0]]["bagian"]; r["bagian_bp"] = str(bag); r["nama_bagian"] = NAMA_BAGIAN.get(int(bag), "lainnya")
            r["catatan"] = CATATAN.get((kode, ref), "")
        elif (kode, ref) in NONKEU:
            r.update(baris_bp="", status="NONKEUANGAN", bagian_bp="", nama_bagian="", catatan=NONKEU[(kode, ref)])
        elif (kode, ref) in BELUM:
            r.update(baris_bp="", status="BELUM", bagian_bp="", nama_bagian="", catatan=BELUM[(kode, ref)])
        else: kurang.append(ref); continue
        hit[r["status"]] += 1; out.append(r)
    if kurang: print("PETA", kode, "TANPA PEMETAAN:", kurang)
    else:
        tulis(os.path.join(PETA_OUT, f"PETA-{kode}.csv"), list(inp[0].keys()), out); print("PETA", kode, hit)
