"""K7: engine E7 proyek dan kontrak + lapis 3 OPS-46 (kontraktor). Tanpa angka bisnis.
Menulis registry-L2-E7.csv, registry-L3-OPS-46.csv, akun-tambahan-K7.csv, dan PETA-OPS-46.csv (versi tinjauan).
Pakai: python3 -I bangun_K7.py"""
import csv, json, os, re

BP = "/home/claude/kerja/bp"
PETA = "/home/claude/kerja/peta"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}
BARU = []   # kunci akun tambahan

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

for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    A(a["kunci"], a["nama"], a["lapis"], a["jenis"])
DASAR_AKUN = set(AKUN)
def AB(kunci, nama, jenis):
    A(kunci, nama, 2, jenis); BARU.append(kunci)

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

# ---------------- akun tambahan (lapis 2, engine E7) ----------------
AB("PDPT_KONSTRUKSI","Pendapatan usaha – jasa konstruksi","pendapatan")
AB("PERS_MATERIAL","Persediaan material proyek (belum terpasang)","aset")
AB("ASET_KONTRAK","Aset kontrak (tagihan bruto)","aset")
AB("LIAB_KONTRAK","Liabilitas kontrak (termin lebih tagih)","liabilitas")
AB("UM_KONTRAK","Uang muka kontrak diterima","liabilitas")
AB("PIUTANG_RETENSI","Piutang retensi","aset")
AB("HPP_BAHAN_KONTRAK","Beban pokok pendapatan – bahan","beban")
AB("HPP_SUBKON_KONTRAK","Beban pokok pendapatan – subkontraktor","beban")
AB("HPP_SEWA_ALAT_KONTRAK","Beban pokok pendapatan – sewa alat","beban")
AB("HPP_OVH_TUNDA","Beban pokok pendapatan – overhead lapangan tambahan akibat keterlambatan","beban")
AB("HPP_PEMELIHARAAN","Beban pokok pendapatan – pemeliharaan","beban")
AB("HPP_RUGI_KONTRAK","Beban pokok pendapatan – kerugian kontrak","beban")
AB("PROVISI_PEMELIHARAAN","Provisi biaya pemeliharaan","liabilitas")
AB("PROVISI_RUGI_KONTRAK","Provisi kerugian kontrak","liabilitas")
AB("VARIANS_KONTRAK","Beban pokok – biaya belum dibebankan ke proyek","beban")
AB("K7_HPP_MOBIL_DEMOB","Beban pokok pendapatan – mobilisasi dan demobilisasi kontrak","beban")
POOLS_TUNAI=[("KANTOR_LAP","Kantor lapangan dan direksi keet","Site office and field cabin","TETAP","LUAS","EXP E-B"),
    ("UTIL_LAP","Listrik, air, dan bahan bakar kerja lapangan","Site power, water, and fuel","SEMI","JAM_MESIN","EXP E-B"),
    ("PEML_ALAT","Pemeliharaan alat milik sendiri","Own equipment maintenance","SEMI","JAM_MESIN","FA FA-E"),
    ("KESELAMATAN","Keselamatan kerja dan lingkungan","Site safety and environment","TETAP","JAM_ORANG","EXP E-E"),
    ("ASURANSI_CAR","Asuransi pekerjaan konstruksi","Contractor all-risk insurance","TETAP","VOL_OUTPUT","ACR A"),
    ("PENGAMANAN","Pengamanan, kebersihan, dan pagar lokasi","Site security, cleaning, and fencing","TETAP","LUAS","EXP E-E"),
    ("UJI_MUTU","Pengujian mutu dan survei lapangan","Quality testing and site survey","SEMI","VOL_OUTPUT","PRD PR-F")]
for k,n,*_ in POOLS_TUNAI: AB("OVH_LAP_"+k,"Overhead lapangan – "+n.lower(),"beban")

# ======================= ENGINE E7 =======================
T="L2-E7"; E="L2.E7"
def ap(nm,bag,lid,len_,sat,ars,dim,lk,**kw): R(T,f"{E}.{nm}",bag,lid,len_,sat,"ASUMSI",ars,dim=dim,langkah=lk,**kw)
def fm(nm,bag,lid,len_,sat,ars,rumus,dim="-",**kw): R(T,f"{E}.{nm}",bag,lid,len_,sat,"RUMUS",ars,rumus=rumus,dim=dim,**kw)
def ck(nm,bag,lid,len_,rumus,dim="-",sat="Rp",**kw): R(T,f"{E}.{nm}",bag,lid,len_,sat,"CEK","MEMO",rumus=rumus,dim=dim,**kw)
def dm(nm,bag,lid,len_,dim,lk,cat): R(T,f"{E}.{nm}",bag,lid,len_,"daftar","DIMENSI","TEKS",dim=dim,langkah=lk,cat=cat)

ekspor_if(T,E,{
 "PDPT_NETO":f"JUMLAH_r({E}.PDPT_POC[r: {E}.PEMILIK=c])",
 "DASAR_PIUTANG":f"JUMLAH_r({E}.TAGIH_PIUTANG[r: {E}.PEMILIK=c])",
 "PDPT_SAMPINGAN":"L1.0.NOL","VOL_JUAL":"L1.0.NOL",
 "HPP":f"JUMLAH_r({E}.BIAYA_KONTRAK[r] + {E}.BEBAN_PEML[r] + {E}.BEBAN_RUGI[r]) + {E}.IDLE + {E}.VARIANS_BIAYA",
 "HPP_VAR":f"JUMLAH_r({E}.BIAYA_BAHAN_R[r] + {E}.BIAYA_SUBKON_SEWA[r] + {E}.UPAH_VAR_PROYEK[r] + {E}.OVH_VAR_PROYEK[r])",
 "BELI":f"JUMLAH_m({E}.BELI_RP[m]) + JUMLAH_r({E}.BIAYA_SUBKON_SEWA[r])",
 "SALDO_PERSEDIAAN":f"JUMLAH_m({E}.SALDO_MATERIAL[m])",
 "ASET_OPS_LAIN":f"JUMLAH_r({E}.ASET_KONTRAK[r] + {E}.RETENSI_SALDO[r])",
 "LIAB_OPS_LAIN":f"JUMLAH_r({E}.LIAB_KONTRAK[r] + {E}.UM_SALDO[r] + {E}.PROVISI_PEML[r] + {E}.RUGI_KONTRAK_SALDO[r])",
 "PL_LAIN":"L1.0.NOL","UPAH_VARIABEL":f"{E}.UPAH_VARIABEL","HC_BUTUH":f"{E}.HC_LAPANGAN","HC_HARIAN":f"{E}.HC_HARIAN",
 "OVH_TUNAI":f"{E}.POOL_TUNAI","BEBAN_JUAL_ENGINE":f"JUMLAH_c({E}.BEBAN_JUAL_LAIN[c])"})

# ---- dimensi
dm("PROYEK",3,"Proyek (kontrak)","Project (contract)","r","R2C R-D","Setiap kontrak menjadi anggota tersendiri; dimensi baru: r")
dm("ITEM",6,"Item pekerjaan RAP","Work item (budget line)","i","PRD PR-B","Setiap kelompok item RAP menjadi anggota tersendiri; dimensi baru: i")
dm("KANAL",3,"Kelas pemilik proyek","Owner class","c","R2C R-A","Kelas pelanggan pemberi kerja")
dm("BAHAN",5,"Material proyek","Project materials","m","PRD PR-B","Material utama menurut analisa harga satuan")
dm("SUMBER",2,"Sumber daya berkapasitas","Capacity resources","s","PRD PR-G","Kelompok alat, perancah, dan regu yang kapasitasnya terbatas")
dm("POOL",4,"Pool biaya lapangan","Site cost pool","g","PRD PR-H","Anggota mengikuti urutan SUSUN_g pada baris nilai pool")

# ---- 8. penjualan: tender
ap("NILAI_DITAWAR",8,"Nilai tender yang ditawar","Tender value bid","Rp","MEMO","c","R2C R-C",src="Register tender")
ap("NILAI_DILEWATI",8,"Nilai tender yang dilewati","Tender value passed","Rp","MEMO","c","R2C R-C",src="Register tender dilewati")
ap("WIN_RATE",8,"Tingkat menang tender","Tender win rate","%","TARIF","c","R2C R-C",src="Register tender",cat="Nilai menang dibagi nilai ditawar")
ap("TARIF_TELAAH",8,"Biaya dokumen dan telaah tender atas nilai paket","Tender document and review cost rate","%","TARIF","c","R2C R-C",sifat="VAR")
ap("TARIF_AWAL",8,"Biaya jaminan dan mobilisasi awal atas nilai menang","Guarantee and mobilisation cost rate on wins","%","TARIF","c","R2C R-D",sifat="VAR")
fm("NILAI_MENANG",8,"Nilai tender menang","Tender value won","Rp","MEMO",f"{E}.NILAI_DITAWAR[c] * {E}.WIN_RATE[c]","c",fsli="Analisis")
fm("BEBAN_JUAL_LAIN",8,"Beban tender dan jaminan","Tender and guarantee expense","Rp","ARUS",
   f"({E}.NILAI_DITAWAR[c] + {E}.NILAI_DILEWATI[c]) * {E}.TARIF_TELAAH[c] + {E}.NILAI_MENANG[c] * {E}.TARIF_AWAL[c]","c",
   sifat="VAR",fsli="Beban penjualan – tender dan jaminan",akun="JUAL_KHUSUS")

# ---- 3. kontrak, RAP, RAB
ap("PEMILIK",3,"Kelas pemilik per proyek","Owner class per project","teks","TEKS","r","R2C R-A",cat="Dipilih dari anggota kanal")
ap("BULAN_KONTRAK",3,"Bulan kontrak ditandatangani","Contract signing month","bulan","TEKS","r","R2C R-D")
ap("BULAN_FHO",3,"Bulan serah terima akhir (retensi cair)","Final handover month","bulan","TEKS","r","R2C R-D")
ap("VOL_RAP",3,"Volume item menurut RAP","Item volume per budget","satuan item","KUANTITAS","r,i","R2C R-D",src="Take-off dan BoQ")
ap("HARGA_RAP_BAHAN",5,"Harga bahan dalam analisa harga satuan","Material price in unit rate analysis","Rp/satuan","TARIF","m","P2P C",src="Daftar harga acuan")
ap("KOEF",5,"Koefisien bahan per satuan item","Material coefficient per item unit","satuan/unit","TARIF","i,m","PRD PR-B",src="Analisa harga satuan")
fm("RAP_BAHAN_UNIT",5,"Biaya bahan RAP per satuan item","Budget material cost per item unit","Rp/unit","TARIF",f"JUMLAH_m({E}.KOEF[i,m] * {E}.HARGA_RAP_BAHAN[m])","i")
ap("RAP_UPAH_UNIT",9,"Biaya upah dan subkon upah RAP per satuan item","Budget labour cost per item unit","Rp/unit","TARIF","r,i","PAY P-C",src="Analisa harga satuan")
ap("RAP_ALAT_UNIT",4,"Biaya alat RAP per satuan item","Budget equipment cost per item unit","Rp/unit","TARIF","r,i","P2P F",src="Analisa harga satuan")
fm("BIAYA_SATUAN_RAP",4,"Biaya langsung RAP per satuan item","Budget direct cost per item unit","Rp/unit","TARIF",f"{E}.RAP_BAHAN_UNIT[i] + {E}.RAP_UPAH_UNIT[r,i] + {E}.RAP_ALAT_UNIT[r,i]","r,i")
fm("RAP_LANGSUNG",4,"Anggaran biaya langsung per item","Budget direct cost per item","Rp","MEMO",f"{E}.VOL_RAP[r,i] * {E}.BIAYA_SATUAN_RAP[r,i]","r,i",fsli="Analisis")
ap("RAP_OVH",4,"Anggaran overhead lapangan proyek","Budget site overhead","Rp","MEMO","r","EXP E-A",src="RAP")
fm("RAP_TOTAL",4,"Anggaran biaya proyek (RAP)","Project cost budget","Rp","MEMO",f"JUMLAH_i({E}.RAP_LANGSUNG[r,i]) + {E}.RAP_OVH[r]","r",fsli="Analisis")
ap("MARKUP",3,"Markup penawaran atas RAB","Bid markup on estimate","%","TARIF","r","R2C R-B",cat="Margin atas RAB: (RAB dikurangi biaya rencana) dibagi RAB")
fm("NILAI_RAB",3,"Nilai RAB","Estimate value","Rp","MEMO",f"{E}.RAP_TOTAL[r] / (L1.0.SATU - {E}.MARKUP[r]) * (L1.0.SATU + L1.17.SKEN_HARGA)","r",fsli="Analisis")
ap("DISKON_NEGO",3,"Potongan negosiasi atas RAB","Negotiation discount on estimate","%","TARIF","r","R2C R-B")
ap("NILAI_KONTRAK_LANGSUNG",3,"Nilai kontrak awal langsung (kontrak bertarif atau lump sum)","Direct initial contract value (rate or lump-sum contract)","Rp","MEMO","r","R2C R-B",src="Register kontrak",
   cat="Mode nilai kontrak langsung: bila diisi, nilai kontrak awal memakai nilai ini dan tidak lewat RAB, markup, dan potongan negosiasi; kosong berarti RAB dikurangi potongan negosiasi")
fm("NILAI_KONTRAK_AWAL",3,"Nilai kontrak awal","Initial contract value","Rp","MEMO",f"JIKA(KOSONG({E}.NILAI_KONTRAK_LANGSUNG[r]), {E}.NILAI_RAB[r] * (L1.0.SATU - {E}.DISKON_NEGO[r]), {E}.NILAI_KONTRAK_LANGSUNG[r])","r",fsli="Analisis")
fm("MARGIN_RENCANA",3,"Margin rencana kontrak","Planned contract margin","%","TARIF",f"({E}.NILAI_KONTRAK_AWAL[r] - {E}.RAP_TOTAL[r]) / {E}.NILAI_KONTRAK_AWAL[r]","r")
fm("HARGA_KONTRAK",3,"Harga kontrak per satuan item","Contract price per item unit","Rp/unit","TARIF",f"{E}.NILAI_KONTRAK_AWAL[r] * {E}.BIAYA_SATUAN_RAP[r,i] / JUMLAH_i({E}.RAP_LANGSUNG[r,i])","r,i",cat="Nilai kontrak dibagi ke item menurut bobot biaya langsung RAP")

# ---- pekerjaan tambah kurang (VO)
ap("VOL_VO",3,"Volume pekerjaan tambah atau kurang dikerjakan","Variation volume executed","satuan item","KUANTITAS","r,i","R2C R-D",src="Instruksi perubahan")
ap("HARGA_VO",3,"Harga satuan VO bila berbeda dari kontrak","Variation unit price if different","Rp/unit","TARIF","r,i","R2C R-B",cat="Kosong berarti memakai harga kontrak")
fm("HARGA_VO_EFEKTIF",3,"Harga satuan VO yang dipakai","Variation unit price applied","Rp/unit","TARIF",f"JIKA(KOSONG({E}.HARGA_VO[r,i]), {E}.HARGA_KONTRAK[r,i], {E}.HARGA_VO[r,i])","r,i")
fm("NILAI_VO",3,"Nilai VO dikerjakan","Variation value executed","Rp","MEMO",f"JUMLAH_i({E}.VOL_VO[r,i] * {E}.HARGA_VO_EFEKTIF[r,i])","r",fsli="Analisis")
ap("VO_SAH_PCT",3,"Porsi VO dikerjakan yang sah tertulis","Share of executed variations confirmed in writing","%","TARIF","r","R2C R-D")
fm("NILAI_VO_SAH",3,"Nilai VO sah","Confirmed variation value","Rp","MEMO",f"{E}.NILAI_VO[r] * {E}.VO_SAH_PCT[r]","r",fsli="Analisis")
fm("VO_SAH_KUM",3,"Nilai VO sah kumulatif","Cumulative confirmed variations","Rp","MEMO",f"AWAL({E}.VO_SAH_KUM[r]) + {E}.NILAI_VO_SAH[r]","r",fsli="Analisis")
fm("NILAI_EFEKTIF",3,"Nilai kontrak efektif","Effective contract value","Rp","MEMO",f"{E}.NILAI_KONTRAK_AWAL[r] + {E}.VO_SAH_KUM[r]","r",fsli="Analisis")
fm("KONTRAK_BARU",3,"Kontrak baru bulan ini","New contract this month","Rp","MEMO",f"JIKA(SAMA(L1.1.PERIODE, {E}.BULAN_KONTRAK[r]), {E}.NILAI_KONTRAK_AWAL[r], L1.0.NOL)","r",fsli="Analisis")
fm("BUKU_PESANAN",3,"Buku pesanan","Order book","Rp","MEMO",f"AWAL({E}.BUKU_PESANAN[r]) + {E}.KONTRAK_BARU[r] + {E}.NILAI_VO_SAH[r] - {E}.PDPT_POC[r]","r",fsli="Analisis",cat="Buku awal ditambah kontrak baru dan VO sah, dikurangi pendapatan diakui")

# ---- 6. volume terpasang, progres, EAC, persentase penyelesaian
ap("KURVA_S_BULAN",6,"Porsi volume RAP item dikerjakan bulan ini (kurva S)","Share of budget volume executed this month","%","TARIF","r,i","R2C R-G",src="Jadwal pelaksanaan")
fm("KURVA_S_KUM",6,"Porsi kurva S kumulatif","Cumulative S-curve share","%","TARIF",f"AWAL({E}.KURVA_S_KUM[r,i]) + {E}.KURVA_S_BULAN[r,i]","r,i")
fm("VOL_TERPASANG",6,"Volume terpasang bulan ini","Installed volume this month","satuan item","KUANTITAS",f"{E}.VOL_RAP[r,i] * {E}.KURVA_S_BULAN[r,i] * (L1.0.SATU + L1.17.SKEN_VOL) + {E}.VOL_VO[r,i]","r,i")
fm("VOL_VO_KUM",6,"Volume VO kumulatif","Cumulative variation volume","satuan item","KUANTITAS",f"AWAL({E}.VOL_VO_KUM[r,i]) + {E}.VOL_VO[r,i]","r,i")
fm("EV_BULAN",6,"Nilai terpasang bulan ini menurut RAP","Installed value this month at budget","Rp","MEMO",f"JUMLAH_i({E}.VOL_TERPASANG[r,i] * {E}.BIAYA_SATUAN_RAP[r,i])","r",fsli="Analisis")
fm("EV_KUM",6,"Nilai terpasang kumulatif menurut RAP","Cumulative installed value at budget","Rp","MEMO",f"AWAL({E}.EV_KUM[r]) + {E}.EV_BULAN[r]","r",fsli="Analisis")
fm("BAC_KUM",6,"Anggaran biaya langsung termasuk VO dikerjakan","Direct budget including executed variations","Rp","MEMO",f"JUMLAH_i(({E}.VOL_RAP[r,i] + {E}.VOL_VO_KUM[r,i]) * {E}.BIAYA_SATUAN_RAP[r,i])","r",fsli="Analisis")
fm("PROGRES_KUM",6,"Progres fisik kumulatif","Cumulative physical progress","%","TARIF",f"{E}.EV_KUM[r] / {E}.BAC_KUM[r]","r")
ap("OVERRUN_SISA",6,"Kenaikan biaya sisa pekerjaan terhadap RAP","Cost overrun on remaining work","%","TARIF","r","R2C R-G",sifat="VAR",cat="Estimasi terbaru; kosong bila sisa pekerjaan sesuai RAP")
fm("SISA_LANGSUNG",6,"Sisa biaya langsung","Remaining direct cost","Rp","MEMO",f"({E}.BAC_KUM[r] - {E}.EV_KUM[r]) * (L1.0.SATU + {E}.OVERRUN_SISA[r])","r",fsli="Analisis")
fm("SISA_OVH",6,"Sisa overhead lapangan","Remaining site overhead","Rp","MEMO",f"{E}.RAP_OVH[r] * (L1.0.SATU - {E}.PROGRES_KUM[r])","r",fsli="Analisis")
ap("BIAYA_ENGINE_LAIN",6,"Biaya dari engine lain dalam paket yang dibebankan ke proyek bulan ini","Cost from other engines in the pack charged to project this month","Rp","MEMO","r","EXP E-A",
   cat="Memo: biaya milik engine lain (misalnya armada milik sendiri) yang dipakai proyek. Masuk BIAYA_KUM dan EAC untuk persentase penyelesaian, tidak masuk IF_HPP karena bebannya sudah ada di engine asal; diisi lapis khusus")
fm("BIAYA_KUM",6,"Biaya kontrak kumulatif","Cumulative contract cost","Rp","MEMO",f"AWAL({E}.BIAYA_KUM[r]) + {E}.BIAYA_KONTRAK[r] + {E}.BIAYA_ENGINE_LAIN[r]","r",fsli="Analisis",
   cat="Biaya kontrak di engine ini ditambah biaya dari engine lain dalam paket (BIAYA_ENGINE_LAIN); biaya engine lain hanya memengaruhi progres dan EAC, bebannya tidak masuk IF_HPP karena sudah ada di engine asal")
fm("EAC",6,"Estimasi biaya sampai selesai (EAC)","Estimate at completion","Rp","MEMO",f"{E}.BIAYA_KUM[r] + {E}.SISA_LANGSUNG[r] + {E}.SISA_OVH[r]","r",fsli="Analisis",cat="Biaya kumulatif sudah memuat biaya dari engine lain dalam paket; sisa mobilisasi dan demobilisasi yang belum terjadi belum masuk EAC")
fm("POC_KUM",6,"Persentase penyelesaian kumulatif","Cumulative percentage of completion","%","TARIF",f"JIKA(SAMA({E}.EAC[r], L1.0.NOL), L1.0.NOL, MIN(L1.0.SATU, {E}.BIAYA_KUM[r] / {E}.EAC[r]))","r")
fm("PDPT_KUM",3,"Pendapatan kumulatif menurut progres","Cumulative revenue by progress","Rp","MEMO",f"{E}.NILAI_EFEKTIF[r] * {E}.POC_KUM[r]","r",fsli="Analisis")
fm("PDPT_POC",3,"Pendapatan bulan ini menurut progres","Revenue this month by progress","Rp","ARUS",f"{E}.PDPT_KUM[r] - AWAL({E}.PDPT_KUM[r])","r",
   fsli="Pendapatan usaha – jasa konstruksi",akun="PDPT_KONSTRUKSI")
ap("OVH_TUNDA",4,"Overhead lapangan tambahan akibat keterlambatan","Extra site overhead from delay","Rp","ARUS","r","PRD PR-H",sifat="TETAP",
   fsli="Beban pokok pendapatan – overhead lapangan tambahan",akun="HPP_OVH_TUNDA",src="Laporan mingguan proyek")

ap("MOBIL_DEMOB",4,"Biaya mobilisasi dan demobilisasi diakui bulan ini","Mobilisation and demobilisation cost recognised this month","Rp","ARUS","r","EXP E-A",sifat="TETAP",
   fsli="Beban pokok pendapatan – mobilisasi dan demobilisasi",akun="K7_HPP_MOBIL_DEMOB",src="Kartu biaya proyek",cat="Terpisah dari overhead keterlambatan; masuk biaya kontrak")

# ---- termin, uang muka, retensi, posisi kontrak
ap("TERMIN_PCT",3,"Porsi termin ditagih bulan ini atas nilai kontrak efektif","Billing share this month of effective value","%","TARIF","r","R2C R-F",src="Skema termin kontrak")
fm("TERMIN_BRUTO",3,"Termin bruto ditagih","Gross progress billing","Rp","MEMO",f"{E}.NILAI_EFEKTIF[r] * {E}.TERMIN_PCT[r]","r",fsli="Analisis")
fm("TERMIN_KUM",3,"Termin bruto kumulatif","Cumulative gross billing","Rp","MEMO",f"AWAL({E}.TERMIN_KUM[r]) + {E}.TERMIN_BRUTO[r]","r",fsli="Analisis")
ap("UM_PCT",3,"Porsi uang muka atas nilai kontrak awal","Advance share of initial contract value","%","TARIF","r","R2C R-D")
fm("UM_DITERIMA",3,"Uang muka diterima","Advance received","Rp","ARUS",f"JIKA(SAMA(L1.1.PERIODE, {E}.BULAN_KONTRAK[r]), {E}.NILAI_KONTRAK_AWAL[r] * {E}.UM_PCT[r], L1.0.NOL)","r",
   fsli="Liabilitas kontrak – uang muka",akun="UM_KONTRAK")
fm("POTONG_UM",3,"Pelunasan uang muka dari termin","Advance recouped from billing","Rp","ARUS",f"MIN(AWAL({E}.UM_SALDO[r]) + {E}.UM_DITERIMA[r], {E}.TERMIN_BRUTO[r] * {E}.UM_PCT[r])","r",
   fsli="Liabilitas kontrak – uang muka",akun="UM_KONTRAK")
fm("UM_SALDO",3,"Saldo uang muka kontrak","Advance balance","Rp","SALDO",f"AWAL({E}.UM_SALDO[r]) + {E}.UM_DITERIMA[r] - {E}.POTONG_UM[r]","r",
   fsli="Liabilitas kontrak – uang muka",akun="UM_KONTRAK")
ap("RETENSI_PCT",3,"Porsi retensi ditahan dari termin","Retention share withheld from billing","%","TARIF","r","R2C R-D")
fm("RETENSI_DITAHAN",3,"Retensi ditahan bulan ini","Retention withheld this month","Rp","ARUS",f"{E}.TERMIN_BRUTO[r] * {E}.RETENSI_PCT[r]","r",fsli="Piutang retensi",akun="PIUTANG_RETENSI")
fm("RETENSI_CAIR",3,"Retensi ditagih setelah serah terima akhir","Retention billed at final handover","Rp","ARUS",
   f"JIKA(SAMA(L1.1.PERIODE, {E}.BULAN_FHO[r]), AWAL({E}.RETENSI_SALDO[r]) + {E}.RETENSI_DITAHAN[r], L1.0.NOL)","r",fsli="Piutang retensi",akun="PIUTANG_RETENSI")
fm("RETENSI_SALDO",3,"Saldo piutang retensi","Retention receivable balance","Rp","SALDO",f"AWAL({E}.RETENSI_SALDO[r]) + {E}.RETENSI_DITAHAN[r] - {E}.RETENSI_CAIR[r]","r",fsli="Piutang retensi",akun="PIUTANG_RETENSI")
fm("TAGIH_NETO",3,"Termin neto ditagih setelah uang muka dan retensi","Net billing after advance and retention","Rp","MEMO",f"{E}.TERMIN_BRUTO[r] - {E}.POTONG_UM[r] - {E}.RETENSI_DITAHAN[r]","r",fsli="Analisis")
fm("TAGIH_PIUTANG",3,"Dasar piutang usaha: termin neto dan retensi yang ditagih","Receivable base: net billing and billed retention","Rp","MEMO",f"{E}.TAGIH_NETO[r] + {E}.RETENSI_CAIR[r]","r",fsli="Analisis",cat="Termin, bukan pendapatan")
fm("NETO_KONTRAK",3,"Posisi neto kontrak (memo, tanpa akun)","Net contract position (memo, no account)","Rp","MEMO",f"AWAL({E}.NETO_KONTRAK[r]) + {E}.PDPT_POC[r] - {E}.TERMIN_BRUTO[r]","r",
   fsli="Analisis",cat="Memo penentu pemisahan aset kontrak dan liabilitas kontrak; tidak punya akun sendiri. Positif berarti aset kontrak, negatif berarti termin lebih tagih")
fm("ASET_KONTRAK",3,"Aset kontrak (tagihan bruto)","Contract asset (unbilled work)","Rp","SALDO",f"MAKS(L1.0.NOL, AWAL({E}.NETO_KONTRAK[r]) + {E}.PDPT_POC[r] - {E}.TERMIN_BRUTO[r])","r",fsli="Aset kontrak",akun="ASET_KONTRAK")
fm("LIAB_KONTRAK",3,"Liabilitas kontrak (termin lebih tagih)","Contract liability (over-billing)","Rp","SALDO",f"MAKS(L1.0.NOL, L1.0.NOL - (AWAL({E}.NETO_KONTRAK[r]) + {E}.PDPT_POC[r] - {E}.TERMIN_BRUTO[r]))","r",fsli="Liabilitas kontrak",akun="LIAB_KONTRAK")
R(T,f"{E}.ASET_KONTRAK_GL",3,"Aset kontrak per proyek menurut GL","Contract asset per project per GL","Rp","AKTUAL","SALDO",dim="r",fsli="Aset kontrak",akun="ASET_KONTRAK",src="Neraca saldo per kode proyek")
R(T,f"{E}.LIAB_KONTRAK_GL",3,"Liabilitas kontrak per proyek menurut GL","Contract liability per project per GL","Rp","AKTUAL","SALDO",dim="r",fsli="Liabilitas kontrak",akun="LIAB_KONTRAK",src="Neraca saldo per kode proyek")
R(T,f"{E}.PDPT_GL",3,"Pendapatan konstruksi per proyek menurut GL","Construction revenue per project per GL","Rp","AKTUAL","ARUS",dim="r",fsli="Pendapatan usaha – jasa konstruksi",akun="PDPT_KONSTRUKSI",src="Neraca saldo per kode proyek")
ck("CEK_KONTRAK_NETO",16,"Cek posisi neto kontrak model (aset dikurangi liabilitas kontrak) vs GL","Net contract position model vs GL",
   f"(JUMLAH_r({E}.ASET_KONTRAK[r]) - JUMLAH_r({E}.LIAB_KONTRAK[r])) - (JUMLAH_r({E}.ASET_KONTRAK_GL[r]) - JUMLAH_r({E}.LIAB_KONTRAK_GL[r]))",
   cat="Hanya bulan AKTUAL; pembanding nyata, saldo GL aset dan liabilitas kontrak")
ck("CEK_TERMIN_KUM",16,"Cek termin kumulatif tidak melebihi nilai kontrak efektif","Cumulative billing not above effective contract value",
   f"MIN(L1.0.NOL, {E}.NILAI_EFEKTIF[r] - {E}.TERMIN_KUM[r])","r",cat="Negatif berarti penagihan melebihi nilai kontrak efektif")

# ---- provisi pemeliharaan dan kerugian kontrak
ap("GARANSI_PCT",6,"Porsi biaya pemeliharaan atas pendapatan","Maintenance cost share of revenue","%","TARIF","r","ACR F",sifat="VAR")
fm("BEBAN_PEML",6,"Beban pemeliharaan diakrual","Maintenance expense accrued","Rp","ARUS",f"{E}.PDPT_POC[r] * {E}.GARANSI_PCT[r]","r",
   sifat="VAR",fsli="Beban pokok pendapatan – pemeliharaan",akun="HPP_PEMELIHARAAN")
ap("BIAYA_PERBAIKAN",6,"Biaya perbaikan cacat dipakai dari provisi","Defect repair cost charged to provision","Rp","ARUS","r","ACR F",
   fsli="Provisi biaya pemeliharaan",akun="PROVISI_PEMELIHARAAN",src="Laporan perbaikan masa pemeliharaan")
fm("PROVISI_PEML",6,"Saldo provisi biaya pemeliharaan","Maintenance provision balance","Rp","SALDO",f"AWAL({E}.PROVISI_PEML[r]) + {E}.BEBAN_PEML[r] - {E}.BIAYA_PERBAIKAN[r]","r",
   fsli="Provisi biaya pemeliharaan",akun="PROVISI_PEMELIHARAAN")
fm("RUGI_TARGET",6,"Kerugian kontrak belum terealisasi","Unrealised contract loss","Rp","MEMO",f"MAKS(L1.0.NOL, {E}.EAC[r] - {E}.NILAI_EFEKTIF[r]) * (L1.0.SATU - {E}.POC_KUM[r])","r",fsli="Analisis",
   cat="Seluruh kerugian diakui segera; bagian yang sudah lewat progres sudah ada di margin")
fm("BEBAN_RUGI",6,"Beban kerugian kontrak","Contract loss expense","Rp","ARUS",f"{E}.RUGI_TARGET[r] - AWAL({E}.RUGI_KONTRAK_SALDO[r])","r",
   fsli="Beban pokok pendapatan – kerugian kontrak",akun="HPP_RUGI_KONTRAK")
fm("RUGI_KONTRAK_SALDO",6,"Saldo provisi kerugian kontrak","Contract loss provision balance","Rp","SALDO",f"AWAL({E}.RUGI_KONTRAK_SALDO[r]) + {E}.BEBAN_RUGI[r]","r",
   fsli="Provisi kerugian kontrak",akun="PROVISI_RUGI_KONTRAK")

# ---- 5. material: pemakaian, pembelian, mutasi unit dan Rp
ap("SELISIH_PAKAI",5,"Selisih pemakaian (waste) terhadap koefisien","Usage variance (waste) vs coefficient","%","TARIF","m","INV I-H",sifat="VAR",src="Bon keluar material")
fm("PAKAI_STD",5,"Pemakaian standar","Standard usage","satuan","KUANTITAS",f"{E}.VOL_TERPASANG[r,i] * {E}.KOEF[i,m]","r,i,m")
fm("PAKAI",5,"Pemakaian rencana","Planned usage","satuan","KUANTITAS",f"{E}.PAKAI_STD[r,i,m] * (L1.0.SATU + {E}.SELISIH_PAKAI[m])","r,i,m")
fm("PAKAI_M",5,"Pemakaian per material","Usage by material","satuan","KUANTITAS",f"JUMLAH_r(JUMLAH_i({E}.PAKAI[r,i,m]))","m")
ap("HARGA_LOKAL",5,"Harga beli rupiah","Rupiah purchase price","Rp/satuan","TARIF","m","P2P C",src="Faktur pemasok",cat="Isi harga rupiah atau harga USD, bukan keduanya")
ap("HARGA_USD",5,"Harga beli USD","USD purchase price","USD/satuan","TARIF","m","P2P G")
fm("HARGA_BAHAN",5,"Harga material setelah kurs dan skenario","Material price","Rp/satuan","TARIF",f"({E}.HARGA_LOKAL[m] + {E}.HARGA_USD[m] * L1.1.KURS) * (L1.0.SATU + L1.17.SKEN_BAHAN)","m")
fm("VARIANS_HARGA",5,"Selisih harga beli terhadap harga RAP","Purchase price vs budget price","Rp/satuan","TARIF",f"{E}.HARGA_BAHAN[m] - {E}.HARGA_RAP_BAHAN[m]","m")
ap("DIO_BAHAN",5,"Hari stok material di gudang lapangan","Site material stock days","hari","KUANTITAS","m","INV I-C")
fm("STOK_TARGET",5,"Stok material target akhir bulan","Target closing material stock","satuan","KUANTITAS",f"BERIKUT({E}.PAKAI_M[m]) * {E}.DIO_BAHAN[m] / L1.1.HARI_KAL","m")
fm("BELI_UNIT",5,"Material diterima","Material received","satuan","KUANTITAS",f"MAKS(L1.0.NOL, {E}.PAKAI_M[m] + {E}.STOK_TARGET[m] - AWAL({E}.STOK_UNIT[m]))","m")
fm("STOK_UNIT",5,"Stok material akhir","Closing material stock","satuan","KUANTITAS",f"AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m] - {E}.PAKAI_M[m]","m")
fm("BELI_RP",5,"Nilai material diterima","Value of material received","Rp","ARUS",f"{E}.BELI_UNIT[m] * {E}.HARGA_BAHAN[m]","m",langkah="P2P D",fsli="Persediaan material proyek",akun="PERS_MATERIAL")
fm("HARGA_RATA",5,"Harga rata-rata tertimbang","Weighted average cost","Rp/satuan","TARIF",f"(AWAL({E}.SALDO_MATERIAL[m]) + {E}.BELI_RP[m]) / (AWAL({E}.STOK_UNIT[m]) + {E}.BELI_UNIT[m])","m")
fm("PAKAI_RP",5,"Nilai material terpasang","Value of material installed","Rp","ARUS",f"{E}.PAKAI_M[m] * {E}.HARGA_RATA[m]","m",fsli="Persediaan material proyek ke beban pokok",akun="PERS_MATERIAL")
fm("SALDO_MATERIAL",5,"Saldo persediaan material proyek","Project material inventory","Rp","SALDO",f"AWAL({E}.SALDO_MATERIAL[m]) + {E}.BELI_RP[m] - {E}.PAKAI_RP[m]","m",fsli="Persediaan material proyek",akun="PERS_MATERIAL")
ck("CEK_MUTASI_BAHAN",5,"Cek saldo material = unit × harga rata-rata","Material roll-forward check",f"{E}.SALDO_MATERIAL[m] - {E}.STOK_UNIT[m] * {E}.HARGA_RATA[m]","m")
R(T,f"{E}.PAKAI_GL",5,"Pemakaian material menurut GL","Material usage per GL","Rp","AKTUAL","ARUS",dim="m",fsli="Persediaan material proyek",akun="PERS_MATERIAL",src="Kartu stok lapangan dan GL")
ck("CEK_PAKAI_GL",5,"Cek pemakaian material kartu vs GL","Usage card vs GL check",f"{E}.PAKAI_RP[m] - {E}.PAKAI_GL[m]","m",cat="Hanya bulan AKTUAL")
fm("BIAYA_BAHAN",5,"Biaya material per proyek, item, dan material","Material cost by project, item, material","Rp","SUBTOTAL",f"{E}.PAKAI[r,i,m] * {E}.HARGA_RATA[m]","r,i,m",sifat="VAR",fsli="Beban pokok pendapatan – bahan")
fm("BIAYA_BAHAN_R",5,"Biaya material terpasang per proyek","Installed material cost by project","Rp","ARUS",f"JUMLAH_i(JUMLAH_m({E}.BIAYA_BAHAN[r,i,m]))","r",sifat="VAR",
   fsli="Beban pokok pendapatan – bahan",akun="HPP_BAHAN_KONTRAK")

# ---- 2. kapasitas sumber daya dan sewa alat, subkon
ap("UNIT_SD",2,"Jumlah unit sumber daya milik sendiri","Own resource units","unit","KUANTITAS","s","FA FA-B",src="Register aset")
ap("SHIFT",2,"Shift per hari","Shifts per day","shift","KUANTITAS","s","PRD PR-A")
ap("JAM_SHIFT",2,"Jam efektif per shift","Effective hours per shift","jam","KUANTITAS","s","PRD PR-G")
ap("HENTI_PCT",2,"Waktu henti dan cuaca","Downtime and weather","%","TARIF","s","PRD PR-G",src="Log alat dan laporan harian")
fm("JAM_TERSEDIA",2,"Jam sumber daya tersedia","Available resource hours","jam","KUANTITAS",f"L1.1.HARI_KERJA * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * {E}.UNIT_SD[s] * (L1.0.SATU - {E}.HENTI_PCT[s])","s")
ap("JAM_SD_UNIT",2,"Jam sumber daya per satuan item","Resource hours per item unit","jam/unit","TARIF","i,s","PRD PR-B")
fm("JAM_SD_RS",2,"Jam sumber daya dibutuhkan per proyek","Resource hours required by project","jam","KUANTITAS",f"JUMLAH_i({E}.VOL_TERPASANG[r,i] * {E}.JAM_SD_UNIT[i,s])","r,s")
fm("JAM_SD",2,"Jam sumber daya dibutuhkan","Resource hours required","jam","KUANTITAS",f"JUMLAH_r({E}.JAM_SD_RS[r,s])","s")
fm("JAM_MESIN_R",2,"Jam sumber daya per proyek","Resource hours by project","jam","KUANTITAS",f"JUMLAH_s({E}.JAM_SD_RS[r,s])","r")
ap("PORSI_SEWA",2,"Porsi jam dipenuhi dengan sewa","Share of hours met by rental","%","TARIF","s","P2P F",sifat="VAR")
ap("TARIF_SEWA",2,"Tarif sewa per jam","Rental rate per hour","Rp/jam","TARIF","s","P2P F",sifat="VAR",src="Kontrak sewa alat")
fm("JAM_SENDIRI",2,"Jam dipenuhi alat milik sendiri","Hours met by own resources","jam","KUANTITAS",f"{E}.JAM_SD[s] * (L1.0.SATU - {E}.PORSI_SEWA[s])","s")
fm("UTILISASI",2,"Utilisasi sumber daya","Resource utilisation","%","TARIF",f"{E}.JAM_SENDIRI[s] / {E}.JAM_TERSEDIA[s]","s")
fm("UTIL_PENENTU",2,"Utilisasi sumber daya penentu","Bottleneck utilisation","%","TARIF",f"MAKS_s({E}.UTILISASI[s])")
fm("PENENTU",2,"Sumber daya penentu","Bottleneck resource","teks","TEKS",f"ARGMAKS_s({E}.UTILISASI[s])")
ck("CEK_KAP",2,"Cek kapasitas sumber daya milik sendiri","Own resource capacity check",f"MIN(L1.0.NOL, {E}.JAM_TERSEDIA[s] - {E}.JAM_SENDIRI[s])","s",sat="jam",cat="Negatif berarti jam dibutuhkan melebihi kapasitas")
ap("PORSI_SUBKON",6,"Porsi pekerjaan item dikerjakan subkontraktor","Share of item work subcontracted","%","TARIF","r,i","P2P F",sifat="VAR")
ap("HARGA_SUBKON",6,"Harga opname subkon per satuan item","Subcontractor measured price per item unit","Rp/unit","TARIF","r,i","P2P F",sifat="VAR",src="Opname subkon")
fm("BIAYA_SUBKON",6,"Biaya subkon per item","Subcontract cost by item","Rp","ARUS",f"{E}.VOL_TERPASANG[r,i] * {E}.PORSI_SUBKON[r,i] * {E}.HARGA_SUBKON[r,i]","r,i",sifat="VAR",fsli="Beban pokok pendapatan – subkontraktor",akun="HPP_SUBKON_KONTRAK")
fm("BIAYA_SEWA_I",6,"Biaya sewa alat per item","Equipment rental by item","Rp","ARUS",f"JUMLAH_s({E}.VOL_TERPASANG[r,i] * {E}.JAM_SD_UNIT[i,s] * {E}.PORSI_SEWA[s] * {E}.TARIF_SEWA[s])","r,i",sifat="VAR",fsli="Beban pokok pendapatan – sewa alat",akun="HPP_SEWA_ALAT_KONTRAK")
fm("BIAYA_SUBKON_SEWA",6,"Biaya subkon dan sewa alat per proyek","Subcontract and rental cost by project","Rp","SUBTOTAL",f"JUMLAH_i({E}.BIAYA_SUBKON[r,i] + {E}.BIAYA_SEWA_I[r,i])","r",sifat="VAR",
   fsli="Beban pokok pendapatan – subkontraktor, sewa alat",cat="Jumlah arus berakun subkon dan sewa alat di tingkat item")

# ---- 9. tenaga kerja
ap("JAM_HARI_ORANG",9,"Jam efektif per orang per hari","Effective hours per person per day","jam","KUANTITAS","-","PAY P-B")
ap("JAM_ORANG_UNIT",9,"Jam orang per satuan item","Labour hours per item unit","jam/unit","TARIF","i","PAY P-B",src="Analisa harga satuan")
fm("JAM_ORANG",9,"Jam orang dibutuhkan","Labour hours required","jam","KUANTITAS",f"{E}.VOL_TERPASANG[r,i] * {E}.JAM_ORANG_UNIT[i] * (L1.0.SATU - {E}.PORSI_SUBKON[r,i])","r,i")
fm("JAM_ORANG_R",9,"Jam orang per proyek","Labour hours by project","jam","KUANTITAS",f"JUMLAH_i({E}.JAM_ORANG[r,i])","r")
fm("JAM_ORANG_I",9,"Jam orang per item","Labour hours by item","jam","KUANTITAS",f"JUMLAH_r({E}.JAM_ORANG[r,i])","i")
fm("JAM_ORANG_TOTAL",9,"Jam orang total","Total labour hours","jam","KUANTITAS",f"JUMLAH_r({E}.JAM_ORANG_R[r])")
fm("VOL_SENDIRI",9,"Volume dikerjakan sendiri per item","Self-performed volume by item","satuan item","KUANTITAS",f"JUMLAH_r({E}.VOL_TERPASANG[r,i] * (L1.0.SATU - {E}.PORSI_SUBKON[r,i]))","i")
fm("HC_LAPANGAN",9,"Kebutuhan tenaga lapangan","Site labour requirement","orang","KUANTITAS",f"{E}.JAM_ORANG_TOTAL / (L1.1.HARI_KERJA * {E}.JAM_HARI_ORANG)")
ap("HC_HARIAN",9,"Pekerja harian dan borongan","Daily and piece workers","orang","KUANTITAS","-","PAY P-C")
ck("CEK_JAM_ORANG",9,"Cek jam orang tersedia","Labour hours availability check",
   f"MIN(L1.0.NOL, (L1.9.HC[k=LANGSUNG] + {E}.HC_HARIAN) * {E}.JAM_HARI_ORANG * L1.1.HARI_KERJA - {E}.JAM_ORANG_TOTAL)",sat="jam")
ap("BASIS_UPAH",9,"Basis upah per item","Pay basis by item","teks","TEKS","i","PAY P-C",cat="JAM, BORONG, atau BULANAN")
ap("TARIF_BORONG",9,"Tarif borongan per satuan item","Piece rate per item unit","Rp/unit","TARIF","i","PAY P-C",sifat="VAR")
fm("UPAH_VARIABEL",9,"Upah harian dan borongan","Daily and piece wages","Rp","SUBTOTAL",
   f"(JUMLAH_i({E}.JAM_ORANG_I[i: {E}.BASIS_UPAH=JAM]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_i({E}.VOL_SENDIRI[i: {E}.BASIS_UPAH=BORONG] * {E}.TARIF_BORONG[i])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)",
   sifat="VAR",fsli="Gaji dan upah – upah harian",cat="Item BULANAN dibayar lewat L1.9.GAJI_BULANAN, tidak dihitung di sini")
fm("UPAH_PROYEK",9,"Upah langsung per proyek","Direct labour by project","Rp","SUBTOTAL",f"JIKA(SAMA({E}.JAM_ORANG_TOTAL, L1.0.NOL), L1.0.NOL, L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.JAM_ORANG_R[r] / {E}.JAM_ORANG_TOTAL)","r",fsli="Beban pokok pendapatan – upah langsung")
fm("UPAH_VAR_PROYEK",9,"Upah variabel per proyek","Variable labour by project","Rp","SUBTOTAL",f"JIKA(SAMA({E}.JAM_ORANG_TOTAL, L1.0.NOL), L1.0.NOL, L1.9.UPAH_HARIAN[k=LANGSUNG] * {E}.JAM_ORANG_R[r] / {E}.JAM_ORANG_TOTAL)","r",fsli="Beban pokok pendapatan – upah langsung")
fm("UPAH_ITEM",9,"Upah langsung per proyek dan item","Direct labour by project and item","Rp","SUBTOTAL",f"JIKA(SAMA({E}.JAM_ORANG_TOTAL, L1.0.NOL), L1.0.NOL, L1.9.BIAYA_SDM[k=LANGSUNG] * {E}.JAM_ORANG[r,i] / {E}.JAM_ORANG_TOTAL)","r,i",fsli="Beban pokok pendapatan – upah langsung")
R(T,f"{E}.BIAYA_GL_UPAH",9,"Upah langsung menurut GL","Direct labour per GL","Rp","AKTUAL","ARUS",fsli="Gaji dan upah",akun="GAJI_POKOK",src="Neraca saldo",cat="Cermin akun beban gaji; berlaku bila paket hanya berisi engine ini")
ck("CEK_UPAH_ALOKASI",9,"Cek upah langsung dialokasi ke proyek vs GL","Direct labour allocated to projects vs GL",f"JUMLAH_r({E}.UPAH_PROYEK[r]) - {E}.BIAYA_GL_UPAH",
   cat="Hanya bulan AKTUAL; pembanding nyata, upah langsung di GL")

# ---- 4. pool overhead lapangan
R(T,f"{E}.POOL_SDM_TL",4,"Upah tidak langsung lapangan","Indirect site labour","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]",sifat="SEMI",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead lapangan")
R(T,f"{E}.POOL_STAF",4,"Gaji staf proyek","Project staff","Rp","RUMUS","SUBTOTAL","L1.9.BIAYA_SDM[k=STAF_PABRIK]",sifat="TETAP",basis="JAM_ORANG",langkah="PAY P-D",fsli="Overhead lapangan")
R(T,f"{E}.POOL_PENY",4,"Penyusutan alat dan fasilitas lapangan","Site equipment and facility depreciation","Rp","RUMUS","SUBTOTAL","L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]",sifat="TETAP",basis="JAM_MESIN",langkah="FA FA-D",fsli="Overhead lapangan",cat="Tujuan PABRIK dibaca sebagai tujuan operasi lapangan")
for k,n,en,sf,bs,lk in POOLS_TUNAI:
    R(T,f"{E}.POOL_{k}_DASAR",4,f"{n}, dasar harga awal",f"{en} base","Rp","ASUMSI","MEMO",sifat=sf,basis=bs,langkah=lk,src="GL",cat="Rata-rata aktual bulanan")
    f=f"{E}.POOL_{k}_DASAR * L1.1.IDX_INFL" + (" * (L1.0.SATU + L1.17.SKEN_ENERGI)" if k=="UTIL_LAP" else "")
    R(T,f"{E}.POOL_{k}",4,n,en,"Rp","RUMUS","ARUS",f,sifat=sf,basis=bs,langkah=lk,fsli="Overhead lapangan",akun="OVH_LAP_"+k)
pool_ids=["SDM_TL","STAF","PENY"]+[k for k,*_ in POOLS_TUNAI]
fm("POOL_NILAI",4,"Nilai pool","Pool value","Rp","SUBTOTAL","SUSUN_g("+", ".join(f"{E}.POOL_{k}" for k in pool_ids)+")","g",fsli="Overhead lapangan",cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
fm("POOL_TUNAI",4,"Pool tunai","Cash pools","Rp","SUBTOTAL"," + ".join(f"{E}.POOL_{k}" for k,*_ in POOLS_TUNAI),fsli="Overhead lapangan")
ap("POOL_VAR_PCT",4,"Porsi variabel pool","Variable share of pool","%","TARIF","g","PRD PR-H",cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap jam sumber daya untuk SEMI")
fm("POOL_VAR",4,"Bagian variabel pool","Variable pool","Rp","SUBTOTAL",f"{E}.POOL_NILAI[g] * {E}.POOL_VAR_PCT[g]","g",fsli="Overhead lapangan")
fm("POOL_TETAP",4,"Bagian tetap pool","Fixed pool","Rp","SUBTOTAL",f"{E}.POOL_NILAI[g] - {E}.POOL_VAR[g]","g",fsli="Overhead lapangan")
ap("KAP_NORMAL",4,"Utilisasi kapasitas normal","Normal capacity utilisation","%","TARIF","-","PRD PR-G",cat="Dasar pembebanan overhead tetap ke proyek")
fm("FAKTOR_SERAP",4,"Faktor serap overhead tetap","Fixed overhead absorption factor","x","TARIF",f"MIN(L1.0.SATU, {E}.UTIL_PENENTU / {E}.KAP_NORMAL)")
fm("TETAP_DISERAP",4,"Overhead tetap diserap proyek","Fixed overhead absorbed","Rp","SUBTOTAL",f"{E}.POOL_TETAP[g] * {E}.FAKTOR_SERAP","g",fsli="Overhead lapangan")
fm("IDLE",4,"Beban kapasitas menganggur","Idle capacity cost","Rp","ARUS",f"JUMLAH_g({E}.POOL_TETAP[g]) - JUMLAH_g({E}.TETAP_DISERAP[g])",sifat="TETAP",
   fsli="Beban pokok – kapasitas menganggur",akun="IDLE",cat="Langsung ke beban pokok, tidak dibebankan ke proyek")
ap("LUAS_LOKASI",4,"Luas area kerja proyek","Project work area","m²","KUANTITAS","r","PRD PR-B")
fm("DRIVER_PROYEK",4,"Driver alokasi per proyek","Allocation driver by project","sesuai basis","KUANTITAS",
   f"PILIH_BASIS({E}.POOL_NILAI[g], {E}.JAM_ORANG_R[r], {E}.JAM_MESIN_R[r], {E}.EV_BULAN[r], {E}.LUAS_LOKASI[r])","g,r",cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber; output diukur dengan nilai terpasang menurut RAP")
fm("ALOKASI",4,"Alokasi pool ke proyek","Pool allocated to project","Rp","SUBTOTAL",f"({E}.POOL_VAR[g] + {E}.TETAP_DISERAP[g]) * {E}.DRIVER_PROYEK[g,r] / JUMLAH_r({E}.DRIVER_PROYEK[g,r])","g,r",fsli="Overhead lapangan")
fm("OVH_PROYEK",4,"Overhead lapangan per proyek","Site overhead by project","Rp","SUBTOTAL",f"JUMLAH_g({E}.ALOKASI[g,r])","r",fsli="Overhead lapangan")
fm("OVH_VAR_PROYEK",4,"Overhead variabel per proyek","Variable overhead by project","Rp","SUBTOTAL",f"JUMLAH_g({E}.POOL_VAR[g] * {E}.DRIVER_PROYEK[g,r] / JUMLAH_r({E}.DRIVER_PROYEK[g,r]))","r",fsli="Overhead lapangan")
ck("CEK_ALOKASI",4,"Cek alokasi habis","Allocation check",f"JUMLAH_g({E}.POOL_NILAI[g]) - JUMLAH_r({E}.OVH_PROYEK[r]) - {E}.IDLE")

# ---- biaya kontrak, margin, analisis per item
fm("BIAYA_ITEM",6,"Biaya langsung aktual per proyek dan item","Actual direct cost by project and item","Rp","SUBTOTAL",
   f"JUMLAH_m({E}.BIAYA_BAHAN[r,i,m]) + {E}.UPAH_ITEM[r,i] + {E}.BIAYA_SUBKON[r,i] + {E}.BIAYA_SEWA_I[r,i]","r,i",fsli="Beban pokok pendapatan")
fm("BIAYA_KONTRAK",6,"Biaya kontrak per proyek","Contract cost by project","Rp","SUBTOTAL",
   f"{E}.BIAYA_BAHAN_R[r] + {E}.UPAH_PROYEK[r] + {E}.BIAYA_SUBKON_SEWA[r] + {E}.OVH_PROYEK[r] + {E}.OVH_TUNDA[r] + {E}.MOBIL_DEMOB[r]","r",fsli="Beban pokok pendapatan",
   cat="Biaya engine ini: bahan, upah, subkon, sewa, overhead pool, overhead keterlambatan, mobilisasi dan demobilisasi; biaya dari engine lain ada di BIAYA_ENGINE_LAIN dan tidak masuk sini. Dasar biaya kumulatif untuk persentase penyelesaian; pemeliharaan dan kerugian kontrak tidak termasuk. Keputusan: tidak ada persediaan pekerjaan dalam proses per proyek; biaya langsung dibebankan ke beban pokok saat terjadi, material belum terpasang tetap di persediaan material proyek, dan pendapatan lebih awal atau lebih lambat dari penagihan ditampung aset dan liabilitas kontrak")
fm("MARGIN_PROYEK",6,"Laba kotor per proyek","Gross profit by project","Rp","MEMO",f"{E}.PDPT_POC[r] - {E}.BIAYA_KONTRAK[r] - {E}.BEBAN_PEML[r] - {E}.BEBAN_RUGI[r]","r",fsli="Analisis")
R(T,f"{E}.BIAYA_KARTU",6,"Biaya langsung proyek menurut kartu biaya proyek","Direct project cost per project cost card","Rp","AKTUAL","MEMO",dim="r",langkah="EXP E-A",src="Kartu biaya proyek",
  cat="Cakupan biaya langsung: bahan, upah, subkon, sewa alat, overhead tunda, mobilisasi dan demobilisasi; overhead pool dialokasi dan tidak dikartu")
R(T,f"{E}.BIAYA_GL_BAHAN",5,"Beban bahan kontrak menurut GL","Contract material cost per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok pendapatan – bahan",akun="HPP_BAHAN_KONTRAK",src="Neraca saldo")
R(T,f"{E}.BIAYA_GL_SUBKON",6,"Beban subkontraktor menurut GL","Subcontractor cost per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok pendapatan – subkontraktor",akun="HPP_SUBKON_KONTRAK",src="Neraca saldo")
R(T,f"{E}.BIAYA_GL_SEWA",6,"Beban sewa alat menurut GL","Equipment rental cost per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok pendapatan – sewa alat",akun="HPP_SEWA_ALAT_KONTRAK",src="Neraca saldo")
R(T,f"{E}.BIAYA_GL_MOBIL",4,"Beban mobilisasi dan demobilisasi menurut GL","Mobilisation and demobilisation cost per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok pendapatan – mobilisasi dan demobilisasi",akun="K7_HPP_MOBIL_DEMOB",src="Neraca saldo")
R(T,f"{E}.BIAYA_GL_TUNDA",4,"Overhead tambahan keterlambatan menurut GL","Delay overhead per GL","Rp","AKTUAL","ARUS",fsli="Beban pokok pendapatan – overhead lapangan tambahan",akun="HPP_OVH_TUNDA",src="Neraca saldo")
fm("BIAYA_GL",6,"Biaya langsung kontrak menurut GL (bahan, upah, subkon, sewa, tunda, mobilisasi)","Direct contract cost per GL","Rp","SUBTOTAL",
   f"{E}.BIAYA_GL_BAHAN + {E}.BIAYA_GL_UPAH + {E}.BIAYA_GL_SUBKON + {E}.BIAYA_GL_SEWA + {E}.BIAYA_GL_TUNDA + {E}.BIAYA_GL_MOBIL",fsli="Analisis",langkah="FSCP FS-D",
   cat="Jumlah baris GL berakun; pembanding varians terhadap kartu biaya proyek")
fm("VARIANS_BIAYA",6,"Biaya langsung di GL yang belum dibebankan ke proyek","Direct cost in GL not charged to projects","Rp","ARUS",f"JIKA(SAMA(L1.1.STATUS, AKTUAL), {E}.BIAYA_GL - JUMLAH_r({E}.BIAYA_KARTU[r]), L1.0.NOL)",
   fsli="Beban pokok – biaya belum dibebankan ke proyek",akun="VARIANS_KONTRAK",cat="Hanya bulan AKTUAL; pembanding GL berakun terhadap kartu; selisih masuk beban pokok, bukan biaya kumulatif proyek")
ck("CEK_BIAYA_ITEM",16,"Cek biaya langsung per item model vs biaya langsung di GL","Item direct cost model vs GL",
   f"JUMLAH_r(JUMLAH_i({E}.BIAYA_ITEM[r,i])) + JUMLAH_r({E}.OVH_TUNDA[r] + {E}.MOBIL_DEMOB[r]) - {E}.BIAYA_GL",cat="Hanya bulan AKTUAL; pembanding nyata, GL berakun")
ck("CEK_KURVA_S",16,"Cek volume terjadwal kurva S kumulatif tidak melebihi volume RAP","Cumulative S-curve volume not above budget volume",f"MIN(L1.0.NOL, {E}.VOL_RAP[r,i] - {E}.VOL_RAP[r,i] * {E}.KURVA_S_KUM[r,i])","r,i",sat="satuan item",cat="Negatif berarti jadwal melebihi seluruh volume RAP")

# ---- ekspor tambahan: dasar PPN termasuk uang muka
R(T,f"{E}.IF_DASAR_PPN",0,"Ekspor: dasar PPN keluaran per kanal (termin neto uang muka dan uang muka diterima)","Export: output VAT base by channel (incl. advances)","Rp","RUMUS","SUBTOTAL",
  rumus=f"JUMLAH_r({E}.UM_DITERIMA[r: {E}.PEMILIK=c] + {E}.TERMIN_BRUTO[r: {E}.PEMILIK=c] - {E}.POTONG_UM[r: {E}.PEMILIK=c]) * (L1.0.SATU - {E}.PORSI_INTERNAL[c])",dim="c",fsli="Antarmuka",
  cat="Uang muka diterima kena PPN saat diterima; termin bruto dikurangi pelunasan uang muka agar tidak ganda; retensi ikut faktur termin; pencairan retensi tidak kena PPN lagi")

# ======================= LAPIS 3 OPS-46 =======================
T3="L3-OPS-46"; F="L3.OPS46"
def a3(nm,bag,lid,len_,sat,ars,dim,lk,masuk="",ue="",fr="",sifat="",src="",cat="",akun=""):
    R(T3,f"{F}.{nm}",bag,lid,len_,sat,"ASUMSI",ars,dim=dim,sifat=sifat,masuk=masuk,ue=ue,fref=fr,langkah=lk,src=src,cat=cat,akun=akun)
def f3(nm,bag,lid,len_,sat,ars,rumus,dim,lk,masuk="",ue="",fr="",sifat="",fsli="",cat=""):
    R(T3,f"{F}.{nm}",bag,lid,len_,sat,"RUMUS",ars,rumus=rumus,dim=dim,sifat=sifat,masuk=masuk,ue=ue,fref=fr,langkah=lk,fsli=fsli,cat=cat)
def k3(nm,bag,lid,len_,sat,ars,dim,lk,src,ue="",fr="",cat="",masuk=""):
    R(T3,f"{F}.{nm}",bag,lid,len_,sat,"AKTUAL",ars,dim=dim,langkah=lk,ue=ue,fref=fr,src=src,cat=cat,masuk=masuk)
def c3(nm,bag,lid,len_,sat,rumus,dim,lk,tie="",cat=""):
    R(T3,f"{F}.{nm}",bag,lid,len_,sat,"CEK","MEMO",rumus=rumus,dim=dim,tie=tie,langkah=lk,cat=cat)
def d3(nm,bag,lid,len_,dim,masuk,lk,cat):
    R(T3,f"{F}.{nm}",bag,lid,len_,"daftar","DIMENSI","TEKS",dim=dim,masuk=masuk,langkah=lk,cat=cat)

d3("PROYEK",3,"Anggota proyek","Project members","r",f"{E}.PROYEK","OP-E2.5","gedung dan perumahan; sipil jalan dan jembatan; MEP dan interior; design and build")
d3("ITEM",6,"Anggota item pekerjaan","Work item members","i",f"{E}.ITEM","OP-E2.5","persiapan dan tanah; pondasi dan struktur; arsitektur dan finishing; mekanikal dan elektrikal; pekerjaan luar dan sipil")
d3("BAHAN",5,"Anggota material","Material members","m",f"{E}.BAHAN","OP-E3.2","semen dan beton siap pakai; baja tulangan; kayu dan bekisting; bata dan blok; keramik dan lapisan akhir; kabel dan pipa; aspal dan agregat; cat dan pelapis")
d3("SUMBER",2,"Anggota sumber daya","Resource members","s",f"{E}.SUMBER","OP-E4.1","alat gali dan angkut; alat angkat; perancah dan bekisting; regu tukang")
d3("KANAL",3,"Anggota kelas pemilik","Owner class members","c",f"{E}.KANAL","OP-E1.5","pemilik swasta; pemilik pemerintah; pengembang properti; kontraktor utama pemberi subkon")

# OP-E1 tender dan estimasi
a3("VOL_TAKEOFF",3,"Volume item dari take-off","Take-off volume by item","satuan item","KUANTITAS","r,i","OP-E1.1",masuk=f"{E}.VOL_RAP[r,i]",src="Take-off gambar dan BoQ")
a3("KOEF_AHS",5,"Koefisien bahan per satuan item (analisa harga satuan)","Material coefficient (unit rate analysis)","satuan/unit","TARIF","i,m","OP-E1.2",masuk=f"{E}.KOEF[i,m]",ue="mat",src="Analisa harga satuan")
a3("HARGA_AHS_BAHAN",5,"Harga bahan acuan RAB dan RAP","Reference material price","Rp/satuan","TARIF","m","OP-E1.2",masuk=f"{E}.HARGA_RAP_BAHAN[m]",src="Daftar harga acuan")
a3("AHS_UPAH",9,"Harga upah per satuan item (analisa harga satuan)","Labour rate per item unit","Rp/unit","TARIF","r,i","OP-E1.2",masuk=f"{E}.RAP_UPAH_UNIT[r,i]",ue="lab",src="Analisa harga satuan")
a3("AHS_ALAT",4,"Harga alat per satuan item (analisa harga satuan)","Equipment rate per item unit","Rp/unit","TARIF","r,i","OP-E1.2",masuk=f"{E}.RAP_ALAT_UNIT[r,i]",ue="sub",src="Analisa harga satuan")
a3("MARKUP_PENAWARAN",3,"Markup penawaran","Bid markup","%","TARIF","r","OP-E1.2",masuk=f"{E}.MARKUP[r]",ue="mk")
f3("MARGIN_RAB",3,"Margin rencana atas RAB","Planned margin on estimate","%","TARIF",f"({E}.NILAI_RAB[r] - {E}.RAP_TOTAL[r]) / {E}.NILAI_RAB[r]","r","OP-E1.2",ue="mk",cat="(RAB dikurangi biaya rencana) dibagi RAB")
a3("NILAI_DILEWATI_L3",3,"Nilai tender dilewati","Tender value passed","Rp","MEMO","c","OP-E1.4",masuk=f"{E}.NILAI_DILEWATI[c]",src="Register tender dilewati",sifat="VAR")
a3("NILAI_DITAWAR_L3",3,"Nilai penawaran dikirim","Tender value submitted","Rp","MEMO","c","OP-E1.5",masuk=f"{E}.NILAI_DITAWAR[c]",src="Register tender",sifat="VAR")
a3("WIN_RATE_L3",3,"Win rate tender","Tender win rate","%","TARIF","c","OP-E1.5",masuk=f"{E}.WIN_RATE[c]",ue="btb",cat="Nilai menang dibagi nilai ditawar")

# OP-E2 kontrak dan RAP
a3("PEMILIK_PROYEK",3,"Kelas pemilik per proyek","Owner class per project","teks","TEKS","r","OP-E2.1",masuk=f"{E}.PEMILIK[r]")
a3("BULAN_TANDA_KONTRAK",3,"Bulan kontrak ditandatangani","Contract signing month","bulan","TEKS","r","OP-E2.1",masuk=f"{E}.BULAN_KONTRAK[r]")
a3("SKEMA_TERMIN",3,"Skema termin: porsi ditagih per bulan","Billing scheme: share billed per month","%","TARIF","r","OP-E2.1",masuk=f"{E}.TERMIN_PCT[r]",ue="cash",src="Skema termin kontrak")
a3("UANG_MUKA_PCT",3,"Porsi uang muka","Advance share","%","TARIF","r","OP-E2.1",masuk=f"{E}.UM_PCT[r]",ue="cash")
a3("RETENSI_PCT_KONTRAK",3,"Porsi retensi","Retention share","%","TARIF","r","OP-E2.1",masuk=f"{E}.RETENSI_PCT[r]",ue="cash")
f3("NILAI_KONTRAK_EFEKTIF",3,"Nilai kontrak efektif (awal + VO sah)","Effective contract value (initial + confirmed variations)","Rp","MEMO",f"{E}.NILAI_EFEKTIF[r]","r","OP-E2.1",ue="rev",fsli="Analisis")
f3("BUKU_PESANAN_TOTAL",3,"Buku pesanan total","Total order book","Rp","MEMO",f"JUMLAH_r({E}.BUKU_PESANAN[r])","-","OP-E2.1",ue="ob",fsli="Analisis")
f3("BURN_RATE",3,"Laju pembakaran buku pesanan","Order book burn rate","%","TARIF",f"JUMLAH_r({E}.PDPT_POC[r]) / AWAL({F}.BUKU_PESANAN_TOTAL)","-","OP-E2.1",ue="ob",cat="Pendapatan bulan ini dibagi buku pesanan awal bulan")
f3("BOOK_TO_BILL",3,"Book to bill","Order intake to revenue ratio","x","TARIF",f"JUMLAH_r({E}.KONTRAK_BARU[r]) / JUMLAH_r({E}.PDPT_POC[r])","-","OP-E2.1",ue="btb",cat="Kontrak baru dibagi pendapatan")
f3("BIAYA_RAP_ITEM",4,"Anggaran biaya langsung per item","Budget direct cost by item","Rp","MEMO",f"{E}.RAP_LANGSUNG[r,i]","r,i","OP-E2.2",fsli="Analisis")
a3("RAP_OVH_L3",4,"Anggaran overhead lapangan proyek","Budget site overhead","Rp","MEMO","r","OP-E2.2",masuk=f"{E}.RAP_OVH[r]",ue="ovh",src="RAP",sifat="TETAP")
f3("ESTIMASI_BIAYA_TOTAL",4,"Estimasi total biaya kontrak menurut RAP","Total budgeted contract cost","Rp","MEMO",f"{E}.RAP_TOTAL[r]","r","OP-E2.2",ue="c",fsli="Analisis")
a3("POTONGAN_NEGOSIASI",3,"Potongan negosiasi atas RAB","Negotiation discount on estimate","%","TARIF","r","OP-E2.4",masuk=f"{E}.DISKON_NEGO[r]",ue="mk")
f3("MARGIN_RENCANA_KONTRAK",3,"Margin rencana kontrak terhadap RAP","Planned contract margin vs budget","%","TARIF",f"{E}.MARGIN_RENCANA[r]","r","OP-E2.4",ue="m")
f3("TURUN_MARGIN_RENCANA",3,"Penurunan margin rencana dari RAB ke kontrak","Planned margin drop from estimate to contract","%","TARIF",f"{F}.MARGIN_RAB[r] - {E}.MARGIN_RENCANA[r]","r","OP-E2.4",cat="Positif berarti margin turun")
c3("CEK_PIPA_KONTRAK",16,"Cek nilai menang tender = kontrak baru dicatat","Tender wins vs recorded contracts","Rp",f"JUMLAH_c({E}.NILAI_MENANG[c]) - JUMLAH_r({E}.KONTRAK_BARU[r])","-","OP-E2.1",cat="Selisih berarti kontrak belum tercatat atau tender menang belum diteken")

# OP-E3 pengadaan
a3("HARGA_BELI_MATERIAL",5,"Harga beli material","Material purchase price","Rp/satuan","TARIF","m","OP-E3.2",masuk=f"{E}.HARGA_LOKAL[m]",ue="mat",sifat="VAR",src="Faktur pemasok")
f3("VARIANS_HARGA_BELI",5,"Selisih harga beli terhadap harga satuan RAP","Purchase vs budget unit price","Rp/satuan","TARIF",f"{E}.VARIANS_HARGA[m]","m","OP-E3.2")
a3("HARI_STOK_LAPANGAN",5,"Hari stok material di lapangan","Site stock days","hari","KUANTITAS","m","OP-E3.2",masuk=f"{E}.DIO_BAHAN[m]",sifat="VAR")
f3("VOLUME_DITERIMA",5,"Volume material diterima","Material volume received","satuan","KUANTITAS",f"{E}.BELI_UNIT[m]","m","OP-E3.2")
f3("MATERIAL_BELUM_TERPASANG",5,"Persediaan material proyek belum terpasang","Material on site not yet installed","Rp","MEMO",f"JUMLAH_m({E}.SALDO_MATERIAL[m])","-","OP-E3.2",fr="F5",fsli="Persediaan material proyek")
f3("VOLUME_TERPASANG_MATERIAL",5,"Volume material terpasang","Installed material volume","satuan","KUANTITAS",f"{E}.PAKAI_M[m]","m","OP-E3.3",ue="mat")
a3("WASTE_PCT",5,"Waste material terhadap koefisien RAP","Material waste vs budget coefficient","%","TARIF","m","OP-E3.3",masuk=f"{E}.SELISIH_PAKAI[m]",ue="mat",sifat="VAR",src="Bon keluar material")
f3("BAHAN_TERPASANG_RP",5,"Beban bahan terpasang per proyek","Installed material cost by project","Rp","MEMO",f"{E}.BIAYA_BAHAN_R[r]","r","OP-E3.3",fr="F2",fsli="Beban pokok pendapatan – bahan")
a3("PORSI_SUBKON_L3",6,"Porsi pekerjaan item yang disubkonkan","Subcontracted share of item work","%","TARIF","r,i","OP-E3.4",masuk=f"{E}.PORSI_SUBKON[r,i]",ue="sub",sifat="VAR")
a3("HARGA_OPNAME_SUBKON",6,"Harga opname subkon per satuan item","Subcontractor measured price","Rp/unit","TARIF","r,i","OP-E3.4",masuk=f"{E}.HARGA_SUBKON[r,i]",ue="sub",sifat="VAR",src="Opname subkon")
a3("PORSI_ALAT_SEWA",2,"Porsi jam alat yang disewa","Share of equipment hours rented","%","TARIF","s","OP-E3.4",masuk=f"{E}.PORSI_SEWA[s]",ue="sub",sifat="VAR")
a3("TARIF_SEWA_ALAT",2,"Tarif sewa alat per jam","Equipment rental rate per hour","Rp/jam","TARIF","s","OP-E3.4",masuk=f"{E}.TARIF_SEWA[s]",ue="sub",sifat="VAR",src="Kontrak sewa alat")
f3("SUBKON_SEWA_PROYEK",6,"Beban subkontraktor dan sewa alat per proyek","Subcontract and rental cost by project","Rp","MEMO",f"{E}.BIAYA_SUBKON_SEWA[r]","r","OP-E3.4",fr="F4",fsli="Beban pokok pendapatan – subkontraktor, sewa alat")
f3("INDEKS_BIAYA_ITEM",6,"Biaya aktual per item dibagi RAP item","Actual item cost vs budget item","x","TARIF",f"{E}.BIAYA_ITEM[r,i] / ({E}.VOL_TERPASANG[r,i] * {E}.BIAYA_SATUAN_RAP[r,i])","r,i","OP-E3.4",ue="c")

# OP-E4 pelaksanaan
a3("HARI_ORANG_UNIT",9,"Hari orang per satuan item","Person-days per item unit","hari/unit","TARIF","i","OP-E4.1",ue="lab",sifat="VAR",src="Absensi tukang harian")
f3("JAM_ORANG_DARI_HARI",9,"Jam orang per satuan item","Labour hours per item unit","jam/unit","TARIF",f"{F}.HARI_ORANG_UNIT[i] * {E}.JAM_HARI_ORANG","i","OP-E4.1",masuk=f"{E}.JAM_ORANG_UNIT[i]",ue="lab",sifat="VAR")
f3("PRODUKTIVITAS_TENAGA",9,"Produktivitas tenaga: volume per hari orang","Labour productivity: volume per person-day","unit/hari","TARIF",f"L1.0.SATU / {F}.HARI_ORANG_UNIT[i]","i","OP-E4.1",ue="lab")
a3("BASIS_UPAH_ITEM",9,"Basis upah per item","Pay basis by item","teks","TEKS","i","OP-E4.1",masuk=f"{E}.BASIS_UPAH[i]",cat="JAM, BORONG, atau BULANAN")
a3("TARIF_BORONG_ITEM",9,"Tarif borongan per satuan item","Piece rate per item unit","Rp/unit","TARIF","i","OP-E4.1",masuk=f"{E}.TARIF_BORONG[i]",ue="lab",sifat="VAR")
f3("UPAH_LANGSUNG_PROYEK",9,"Beban upah langsung per proyek","Direct labour cost by project","Rp","MEMO",f"{E}.UPAH_PROYEK[r]","r","OP-E4.1",fr="F3",fsli="Beban pokok pendapatan – upah langsung")
k3("VOL_SELESAI_AKTUAL",6,"Volume selesai per item (aktual)","Completed volume by item (actual)","satuan item","KUANTITAS","r,i","OP-E4.2","Laporan harian dan opname")
a3("KURVA_S_RENCANA",6,"Porsi volume RAP dikerjakan bulan ini (kurva S rencana)","Planned S-curve share of budget volume","%","TARIF","r,i","OP-E4.3",masuk=f"{E}.KURVA_S_BULAN[r,i]",src="Jadwal pelaksanaan")
a3("VOL_VO_L3",3,"Volume VO tambah atau kurang dikerjakan","Variation volume executed","satuan item","KUANTITAS","r,i","OP-E6.1",masuk=f"{E}.VOL_VO[r,i]",ue="vo",src="Instruksi perubahan")
k3("PROGRES_OPNAME",6,"Progres fisik kumulatif menurut opname","Cumulative physical progress per measurement","%","TARIF","r","OP-E4.3","Berita acara opname mingguan")
f3("SELISIH_KURVA_S",6,"Selisih progres opname terhadap kurva S","Progress vs S-curve gap","%","TARIF",f"{F}.PROGRES_OPNAME[r] - {E}.PROGRES_KUM[r]","r","OP-E4.3",ue="ovh",cat="Negatif berarti terlambat; keterlambatan menambah overhead")
a3("MINGGU_TUNDA",6,"Minggu keterlambatan bulan ini","Delay weeks this month","minggu","KUANTITAS","r","OP-E4.3",src="Laporan mingguan proyek")
a3("BIAYA_PER_MINGGU",4,"Biaya overhead lapangan per minggu","Site overhead cost per week","Rp/minggu","TARIF","r","OP-E4.3",ue="ovh",sifat="TETAP",src="RAP")
f3("BIAYA_KETERLAMBATAN",4,"Overhead tambahan akibat keterlambatan","Extra overhead from delay","Rp","MEMO",f"{F}.MINGGU_TUNDA[r] * {F}.BIAYA_PER_MINGGU[r]","r","OP-E4.3",masuk=f"{E}.OVH_TUNDA[r]",ue="ovh",fsli="Beban pokok pendapatan – overhead lapangan tambahan")
a3("OVERRUN_SISA_L3",4,"Kenaikan biaya sisa pekerjaan terhadap RAP","Overrun on remaining work","%","TARIF","r","OP-E4.5",masuk=f"{E}.OVERRUN_SISA[r]",ue="c",sifat="VAR")
f3("EAC_PROYEK",4,"Estimasi biaya sampai selesai","Estimate at completion","Rp","MEMO",f"{E}.EAC[r]","r","OP-E4.5",fsli="Analisis")
f3("KERUGIAN_KONTRAK_DIAKUI",4,"Provisi kerugian kontrak diakui","Contract loss provision recognised","Rp","MEMO",f"{E}.RUGI_KONTRAK_SALDO[r]","r","OP-E4.5",fr="F8",fsli="Provisi kerugian kontrak")
f3("BIAYA_KUM_PROYEK",4,"Biaya kontrak kumulatif","Cumulative contract cost","Rp","MEMO",f"{E}.BIAYA_KUM[r]","r","OP-E4.6",fsli="Analisis")
f3("PROGRES_KUM_PROYEK",6,"Progres fisik kumulatif menurut model","Cumulative physical progress per model","%","TARIF",f"{E}.PROGRES_KUM[r]","r","OP-E4.6")
c3("CEK_VOL_SELESAI",16,"Cek volume model vs volume selesai aktual","Modelled vs actual completed volume","satuan item",f"{E}.VOL_TERPASANG[r,i] - {F}.VOL_SELESAI_AKTUAL[r,i]","r,i","OP-E4.2",cat="Hanya bulan AKTUAL")
c3("CEK_PROGRES",16,"Cek progres model vs opname","Modelled vs measured progress","%",f"{E}.PROGRES_KUM[r] - {F}.PROGRES_OPNAME[r]","r","OP-E4.3",cat="Hanya bulan AKTUAL")

# OP-E5 pendapatan
f3("POC_EAC",6,"Persentase penyelesaian (biaya kumulatif dibagi EAC)","Percentage of completion (cost to EAC)","%","TARIF",f"{E}.POC_KUM[r]","r","OP-E5.1")
f3("PDPT_JASA_KONSTRUKSI",3,"Pendapatan jasa konstruksi bulan ini","Construction revenue this month","Rp","MEMO",f"{E}.PDPT_POC[r]","r","OP-E5.2",fr="F1",fsli="Pendapatan usaha – jasa konstruksi")
f3("GAP_TAGIH",3,"Selisih pendapatan diakui dan termin ditagih","Revenue recognised vs billed gap","Rp","MEMO",f"{E}.NETO_KONTRAK[r]","r","OP-E5.3",ue="cash",fr="F6",fsli="Aset kontrak dan liabilitas kontrak – neto")
f3("PIUTANG_RETENSI_PROYEK",14,"Piutang retensi per proyek","Retention receivable by project","Rp","MEMO",f"{E}.RETENSI_SALDO[r]","r","OP-E5.4",fr="F7",fsli="Piutang retensi")
f3("TAGIH_UNTUK_PIUTANG",14,"Termin neto dan retensi ditagih (dasar piutang)","Net billing and billed retention (receivable base)","Rp","MEMO",f"{E}.TAGIH_PIUTANG[r]","r","OP-E5.4",fsli="Piutang usaha",cat="Hari piutang mengikuti L1.14.DSO per kelas pemilik")
f3("POSISI_KAS_PROYEK",14,"Posisi kas proyek: uang muka dikurangi aset kontrak dan retensi","Project cash position","Rp","MEMO",f"{E}.UM_SALDO[r] - ({E}.ASET_KONTRAK[r] + {E}.RETENSI_SALDO[r])","r","OP-E5.4",ue="cash",fsli="Analisis",cat="Piutang termin dihitung terpisah di L1.14 per kelas pemilik")
f3("MARGIN_KOTOR_PROYEK",3,"Margin kotor proyek","Project gross margin","%","TARIF",f"{E}.MARGIN_PROYEK[r] / {E}.PDPT_POC[r]","r","OP-E5.2",ue="m")

# OP-E6 VO
a3("HARGA_VO_BARU",3,"Harga satuan VO bila berbeda dari kontrak","Variation unit price if different","Rp/unit","TARIF","r,i","OP-E6.2",masuk=f"{E}.HARGA_VO[r,i]",ue="vo",src="Usulan VO",cat="Kosong berarti harga kontrak")
f3("MARGIN_VO",3,"Margin VO","Variation margin","%","TARIF",f"({E}.NILAI_VO[r] - JUMLAH_i({E}.VOL_VO[r,i] * {E}.BIAYA_SATUAN_RAP[r,i])) / {E}.NILAI_VO[r]","r","OP-E6.2",ue="vo")
a3("VO_SAH_PCT_L3",3,"Porsi VO sah tertulis sebelum dikerjakan","Share of variations confirmed in writing","%","TARIF","r","OP-E6.3",masuk=f"{E}.VO_SAH_PCT[r]",ue="vo",src="Instruksi perubahan tertulis")
f3("NILAI_KONTRAK_BERTAMBAH",3,"Nilai kontrak bertambah karena VO sah","Contract value added by confirmed variations","Rp","MEMO",f"{E}.NILAI_VO_SAH[r]","r","OP-E6.4",ue="rev",fsli="Pendapatan usaha – jasa konstruksi")
f3("BIAYA_VO_TANPA_PDPT",3,"Biaya VO tanpa pendapatan (kebocoran)","Variation cost without revenue (leakage)","Rp","MEMO",f"(L1.0.SATU - {E}.VO_SAH_PCT[r]) * JUMLAH_i({E}.VOL_VO[r,i] * {E}.BIAYA_SATUAN_RAP[r,i])","r","OP-E6.5",ue="vo",fsli="Analisis")

# OP-E7 serah terima
a3("CACAT_PHO",6,"Jumlah cacat pada daftar serah terima awal","Defects on handover list","unit","KUANTITAS","r","OP-E7.1",ue="war",src="Daftar cacat PHO")
a3("BIAYA_PER_CACAT",6,"Biaya perbaikan per cacat","Repair cost per defect","Rp/unit","TARIF","r","OP-E7.2",ue="war")
f3("BIAYA_PERBAIKAN_CACAT",6,"Biaya perbaikan cacat masa pemeliharaan","Defect repair cost in maintenance period","Rp","MEMO",f"{F}.CACAT_PHO[r] * {F}.BIAYA_PER_CACAT[r]","r","OP-E7.2",masuk=f"{E}.BIAYA_PERBAIKAN[r]",ue="war",fsli="Provisi biaya pemeliharaan")
a3("GARANSI_PCT_L3",6,"Biaya pemeliharaan dibagi nilai kontrak","Maintenance cost over contract value","%","TARIF","r","OP-E7.2",masuk=f"{E}.GARANSI_PCT[r]",ue="war",sifat="VAR")
f3("PROVISI_PEMELIHARAAN_PROYEK",6,"Provisi biaya pemeliharaan per proyek","Maintenance provision by project","Rp","MEMO",f"{E}.PROVISI_PEML[r]","r","OP-E7.2",fr="F8",fsli="Provisi biaya pemeliharaan")
a3("BULAN_SERAH_TERIMA_AKHIR",3,"Bulan serah terima akhir","Final handover month","bulan","TEKS","r","OP-E7.3",masuk=f"{E}.BULAN_FHO[r]")
f3("RETENSI_DICAIRKAN",14,"Retensi ditagih setelah serah terima akhir","Retention billed at final handover","Rp","MEMO",f"{E}.RETENSI_CAIR[r]","r","OP-E7.3",ue="cash",fr="F7",fsli="Piutang retensi")
f3("MARGIN_AKHIR",3,"Margin akhir proyek","Final project margin","%","TARIF",f"({E}.NILAI_EFEKTIF[r] - {E}.EAC[r]) / {E}.NILAI_EFEKTIF[r] - {E}.GARANSI_PCT[r]","r","OP-E7.3",ue="m")
f3("FADE_MARGIN",3,"Fade margin: margin akhir dikurangi margin rencana","Margin fade: final vs planned","%","TARIF",f"{F}.MARGIN_AKHIR[r] - {E}.MARGIN_RENCANA[r]","r","OP-E7.3",cat="Negatif berarti margin akhir di bawah rencana")

# tie
k3("BIAYA_GL_PROYEK",16,"Biaya langsung proyek menurut GL (kode proyek)","Project direct cost per GL (project code)","Rp","MEMO","r","OP-E3.4","GL per kode proyek dan kode item",cat="Mengisi kartu biaya proyek engine; sumber varians biaya belum dibebankan",masuk=f"{E}.BIAYA_KARTU[r]")
R(T3,f"{F}.CEK_BIAYA_PROYEK",16,"Cek biaya langsung per proyek menurut GL kode proyek vs model","Project direct cost per GL vs model","Rp","CEK","MEMO",
  rumus=f"{F}.BIAYA_GL_PROYEK[r] - ({E}.BIAYA_KONTRAK[r] - {E}.OVH_PROYEK[r])",dim="r",tie="T1",langkah="OP-E3.4; OP-E4.1",cat="Hanya bulan AKTUAL; pembanding nyata, overhead pool dialokasi dan tidak dibandingkan; biaya tanpa kode proyek masuk overhead kantor")
R(T3,f"{F}.CEK_PDPT_KUM",16,"Cek pendapatan kumulatif (biaya terhadap EAC) vs nilai pekerjaan terpasang menurut opname","Cumulative revenue (cost to EAC) vs measured work value","Rp","CEK","MEMO",
  rumus=f"{E}.PDPT_KUM[r] - {F}.NILAI_KONTRAK_EFEKTIF[r] * {F}.PROGRES_OPNAME[r]",dim="r",tie="T2",langkah="OP-E5.2",cat="Hanya bulan AKTUAL; pembanding nyata, progres fisik hasil opname lawan persentase biaya terhadap EAC; selisih berarti EAC atau opname perlu ditelaah")
R(T3,f"{F}.CEK_KONTRAK_NETO_L3",16,"Cek aset kontrak dikurangi liabilitas kontrak per proyek, model vs GL kode proyek","Net contract position per project, model vs GL","Rp","CEK","MEMO",
  rumus=f"({E}.ASET_KONTRAK[r] - {E}.LIAB_KONTRAK[r]) - ({E}.ASET_KONTRAK_GL[r] - {E}.LIAB_KONTRAK_GL[r])",dim="r",tie="T3",langkah="OP-E5.3",cat="Hanya bulan AKTUAL; pembanding nyata, saldo GL per proyek")
R(T3,f"{F}.CEK_MARGIN_LABA_KOTOR",16,"Cek Σ margin proyek model vs laba kotor dari GL (pendapatan dikurangi biaya langsung GL dan overhead dialokasi)","Project margin model vs GL gross profit","Rp","CEK","MEMO",
  rumus=f"JUMLAH_r({E}.MARGIN_PROYEK[r]) - (JUMLAH_r({E}.PDPT_GL[r]) - {E}.BIAYA_GL - JUMLAH_r({E}.OVH_PROYEK[r]) - JUMLAH_r({E}.BEBAN_PEML[r]) - JUMLAH_r({E}.BEBAN_RUGI[r]))",dim="-",tie="T4",langkah="OP-E7.3",cat="Hanya bulan AKTUAL; pembanding nyata, pendapatan dan biaya langsung di GL; selisih berarti biaya atau pendapatan belum dibukukan ke proyek")

# ======================= tulis =======================
os.makedirs(BP, exist_ok=True)
for tab,rows in ROWS.items():
    with open(os.path.join(BP,f"registry-{tab}.csv"),"w",newline="",encoding="utf-8") as fh:
        w=csv.DictWriter(fh,fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab,len(rows))
with open(os.path.join(BP,"akun-tambahan-K7.csv"),"w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for k in BARU: w.writerow(AKUN[k])
print("akun baru",len(BARU))

# ======================= PETA =======================
L3 = ROWS[T3]
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
peta_in = os.path.join(PETA,"PETA-OPS-46.csv")
rows_in = list(csv.DictReader(open(peta_in,encoding="utf-8")))
kolp = list(rows_in[0].keys())
NAMA = {"2":"kapasitas","3":"harga dan pendapatan","4":"biaya dan pool","5":"bahan dan pemakaian","6":"hasil, reject, dan susut",
        "8":"penjualan","9":"SDM dan upah","14":"modal kerja","15":"laporan","16":"cek dan rekonsiliasi"}
def peta_key(r):
    l = r["langkah"]
    return l
idx = {}
for r in L3:
    for t in toks(r["langkah"]): idx.setdefault(t,[]).append(r)
    for t in toks(r["ue_node"]): idx.setdefault("ue:"+t,[]).append(r)
    for t in toks(r["fsli_ref"]): idx.setdefault(t,[]).append(r)
out=[]; belum=[]
for p in rows_in:
    rs = idx.get(p["langkah"],[])
    # data ber-angka tanpa baris: tandai BELUM
    if rs:
        p["baris_bp"]="; ".join(x["id"] for x in rs)
        p["status"]="TERPETAKAN"
        bag = [x["bagian"] for x in rs if not x["tipe"]=="DIMENSI"] or [x["bagian"] for x in rs]
        b = str(max(sorted(set(bag)), key=bag.count))
        p["bagian_bp"]=b; p["nama_bagian"]=NAMA.get(b,p["nama_bagian"])
        p["catatan"]=""
    else:
        p["baris_bp"]=""; p["status"]="BELUM"; p["catatan"]="tidak ada baris L3 untuk langkah ini"
        belum.append(p["langkah"])
    out.append(p)
with open(peta_in,"w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=kolp); w.writeheader(); w.writerows(out)
print("PETA",len(out),"belum:",belum)
