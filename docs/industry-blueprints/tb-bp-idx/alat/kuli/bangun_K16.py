"""Kuli K16: engine E12 (agen dan dana titipan) dan lapis 3 OPS-67 (agen perjalanan), beserta peta langkah.
Tanpa angka bisnis. Keluaran:
  registry-L2-E12.csv, registry-L3-OPS-67.csv, akun-tambahan-K16.csv  (folder bp)
  PETA-OPS-67.csv                                                      (folder peta)
Pakai: python3 -I bangun_K16.py   (lalu tambal_engine.py E12, rakit_paket.py, periksa_bp.py)"""
import csv, os, re

BP = "/home/claude/kerja/bp"
PETA_DIR = "/home/claude/kerja/peta"

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}
AKUN = {}
BARU = {}

def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis)

def AB(kunci, nama, jenis):
    """Akun baru milik K16 (lapis 2); awalan kunci K16_ dan nama khas agar tidak bentrok dengan kuli lain."""
    assert kunci.startswith("K16_"), kunci
    A(kunci, nama, 2, jenis); BARU[kunci] = AKUN[kunci]

def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))

# akun yang sudah ada di usulan (tidak diubah)
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    A(a["kunci"], a["nama"], a["lapis"], a["jenis"])
_NAMA_LAIN = set()
for _f in sorted(os.listdir(BP)):
    if _f.startswith("akun-tambahan-") and _f != "akun-tambahan-K16.csv":
        for a in csv.DictReader(open(os.path.join(BP, _f), encoding="utf-8")): _NAMA_LAIN.add(a["nama"])

# ---------------- akun baru milik E12 ----------------
AB("K16_PDPT_KOMISI", "Pendapatan komisi dan take rate – peran agen", "pendapatan")
AB("K16_PDPT_INSENTIF", "Pendapatan insentif volume dari pemasok – peran agen", "pendapatan")
AB("K16_PDPT_LAYANAN", "Pendapatan biaya layanan dan perubahan – peran agen", "pendapatan")
AB("K16_PDPT_PAKET", "Pendapatan penjualan paket – peran prinsipal", "pendapatan")
AB("K16_PDPT_POIN", "Pendapatan poin loyalitas kedaluwarsa", "pendapatan")
AB("K16_POT_PROMO", "Pengurang pendapatan – promo dan insentif kepada pelanggan", "pendapatan")
AB("K16_POT_KOMISI_BATAL", "Pengurang pendapatan – komisi batal", "pendapatan")
AB("K16_POT_REFUND_PRINS", "Pengurang pendapatan – refund paket peran prinsipal", "pendapatan")
AB("K16_HPP_BLOK", "Beban pokok – blok kuota terjual", "beban")
AB("K16_HPP_HANGUS", "Beban pokok – blok kuota tidak terjual (hangus)", "beban")
AB("K16_HPP_TUR", "Beban pokok – biaya tur dan akomodasi", "beban")
AB("K16_HPP_PIHAK3", "Beban pokok – biaya pihak ketiga (visa, asuransi)", "beban")
AB("K16_HPP_PAYMENT", "Beban pokok – biaya pembayaran", "beban")
AB("K16_HPP_KOMP", "Beban pokok – kompensasi pelanggan", "beban")
AB("K16_HPP_SELISIH", "Beban pokok – selisih tarif pemasok", "beban")
AB("K16_HPP_FRAUD", "Beban pokok – kerugian penipuan dan chargeback", "beban")
AB("K16_BEBAN_PROMO", "Beban pemasaran – promo dan insentif di luar pengurang pendapatan", "beban")
AB("K16_PERS_BLOK", "Persediaan blok kuota (kursi, kamar, paket)", "aset")
AB("K16_KAS_TITIPAN", "Kas dibatasi – rekening penampung dana titipan", "aset")
AB("K16_DEPOSIT_PEMASOK", "Uang muka dan deposit ke pemasok", "aset")
AB("K16_PIUT_REFUND", "Piutang refund dari pemasok", "aset")
AB("K16_UM_PEMANDU", "Uang muka operasional – pemandu", "aset")
AB("K16_DANA_TITIPAN", "Dana titipan pelanggan", "liabilitas")
AB("K16_UTANG_PEMASOK", "Utang pemasok dan merchant", "liabilitas")
AB("K16_UTANG_BIAYA", "Utang pemasok biaya langsung dan blok (termasuk PPN)", "liabilitas")
AB("K16_UM_PELANGGAN", "Uang muka pelanggan – paket dan perjalanan", "liabilitas")
AB("K16_DANA_JAMAAH", "Dana jamaah ibadah – titipan jangka panjang", "liabilitas")
AB("K16_UTANG_PUNGUTAN", "Utang pungutan dan pajak tiket", "liabilitas")
AB("K16_LIAB_POIN", "Liabilitas poin loyalitas", "liabilitas")
AB("K16_LIAB_DOMPET", "Saldo dompet pelanggan", "liabilitas")
POOLS12 = [("SISTEM", "Sistem reservasi dan distribusi", "Reservation and distribution systems", "SEMI", "VOL_OUTPUT", "ITGC G-E"),
           ("PUSAT_LAYANAN", "Pusat layanan pelanggan", "Customer service centre", "SEMI", "JAM_ORANG", "EXP E-E"),
           ("GATEWAY", "Biaya tetap gerbang pembayaran dan bank", "Payment gateway and bank fixed fees", "TETAP", "VOL_OUTPUT", "TRS T-B"),
           ("PLATFORM", "Pemeliharaan platform dan konten", "Platform and content upkeep", "TETAP", "JAM_MESIN", "ITGC G-E"),
           ("JAMINAN", "Asuransi dan jaminan usaha perjalanan", "Travel business insurance and bonds", "TETAP", "VOL_OUTPUT", "ACR A"),
           ("RUANG", "Utilitas dan perawatan ruang layanan", "Service area utilities and upkeep", "TETAP", "LUAS", "EXP E-B")]
for k, n, *_ in POOLS12: AB("K16_OVH_" + k, "Overhead agen perjalanan – " + n.lower(), "beban")
for _k, _a in BARU.items():
    if _a["nama"] in _NAMA_LAIN: raise SystemExit("nama akun bentrok dengan berkas akun lain: " + _a["nama"])

# ---------------- antarmuka (kontrak L2.IF, salinan IFK terbaru dari bangun_registry.py) ----------------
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
    """Semua 37 kunci wajib ada di peta (tidak ada yang terlewat)."""
    ada = {k for k, *_ in IFK}
    kurang = ada - set(peta); lebih = set(peta) - ada
    if kurang or lebih: raise SystemExit(f"ekspor_if: kurang {sorted(kurang)} lebih {sorted(lebih)}")
    for k, n, e, sat, ars, dim in IFK:
        R(T, f"{E}.IF_{k}", 0, "Ekspor: " + n.lower(), "Export: " + e.lower(), sat, "RUMUS", ars, peta[k], dim=dim, fsli=("Antarmuka" if sat == "Rp" else ""))

# ======================= ENGINE E12 (agen dan dana titipan) =======================
T = "L2-E12"; E = "L2.E12"
def X(s): return s.replace("@", E + ".")
def AS(nm, lid, len_, sat, ars, dim, lk, bag=3, sifat="", src="", cat="", akun="", fsli=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "ASUMSI", ars, dim=dim, sifat=sifat, langkah=lk, src=src, cat=cat, akun=akun, fsli=fsli)
def FM(nm, lid, len_, sat, ars, rumus, dim="-", bag=3, sifat="", fsli="", akun="", cat="", lk="", basis=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "RUMUS", ars, rumus=X(rumus), dim=dim, sifat=sifat, basis=basis, fsli=fsli, akun=akun, cat=cat, langkah=lk)
def AK(nm, lid, len_, sat, ars, dim, src, bag=16, akun="", fsli="", cat=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "AKTUAL", ars, dim=dim, src=src, akun=akun, fsli=fsli, cat=cat)
def CK(nm, lid, len_, sat, rumus, dim="-", bag=16, cat=""):
    R(T, f"{E}.{nm}", bag, lid, len_, sat, "CEK", "MEMO", rumus=X(rumus), dim=dim, cat=cat)

SK = "L1.0.SATU"; NL = "L1.0.NOL"; HK = "L1.1.HARI_KAL"

# ---- antarmuka ----
ekspor_if(T, E, {
  "PDPT_NETO": "@PDPT_NETO[c]",
  "DASAR_PIUTANG": "@TAGIH_KREDIT[c] * (L1.0.SATU - @PORSI_INTERNAL[c])",
  "PDPT_SAMPINGAN": NL,
  "VOL_JUAL": "@VOL_JUAL_BP[c]",
  "HPP": "JUMLAH_c(@BIAYA_LANGSUNG[c]) + @IDLE",
  "HPP_VAR": "JUMLAH_c(@HPP_BLOK_RP[c] + @BIAYA_TUR[c] + @BIAYA_PIHAK3[c] + @BIAYA_PEMBAYARAN[c] + @BIAYA_KOMPENSASI[c] + @BIAYA_SELISIH[c] + @KERUGIAN_FRAUD[c] + @UPAH_VAR_KANAL[c] + @OVH_VAR_KANAL[c])",
  "BELI": NL,
  "SALDO_PERSEDIAAN": "JUMLAH_c(@SALDO_BLOK[c])",
  "ASET_OPS_LAIN": "JUMLAH_c(@DEPOSIT[c] + @PIUT_REFUND[c] + @UM_PEMANDU[c])",
  "LIAB_OPS_LAIN": "JUMLAH_c(@DANA_TITIPAN[c] + @UTANG_PEMASOK[c] + @UTANG_BIAYA[c] + @UM_PELANGGAN[c] + @DANA_JAMAAH[c] + @UTANG_PUNGUTAN[c] + @LIAB_POIN[c] + @LIAB_DOMPET[c])",
  "PL_LAIN": NL,
  "UPAH_VARIABEL": "@UPAH_VARIABEL",
  "HC_BUTUH": "@HC_BUTUH_E",
  "HC_HARIAN": "@HC_HARIAN",
  "OVH_TUNAI": "@POOL_TUNAI",
  "BEBAN_JUAL_ENGINE": "JUMLAH_c(@BEBAN_PROMO[c] + @BEBAN_JUAL_LAIN[c])",
  "BEBAN_JUAL_NONKAS": "JUMLAH_c(@BEBAN_PROMO[c])",
  "SDM_DISERAP": "@PORSI_BERSAMA * (L1.9.BIAYA_SDM[k=LANGSUNG] + L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] + L1.9.BIAYA_SDM[k=STAF_PABRIK] + L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK])",
  "PDPT_INTERNAL": "JUMLAH_c(@PDPT_NETO[c] * @PORSI_INTERNAL[c])",
  "DASAR_PPN": "(@KOMISI_NETO[c: @PERAN=AGEN] + @LAYANAN[c: @PERAN=AGEN] + @NILAI_TAGIH[c: @PERAN=PRINSIPAL]) * (L1.0.SATU - @PORSI_INTERNAL[c])",
  "BEBAN_KEUANGAN": NL, "ASET_TETAP_LAIN": NL, "CAPEX_LAIN": NL, "PELEPASAN_LAIN": NL, "LABA_LEPAS_LAIN": NL, "PENY_LAIN": NL,
  "INVESTASI": NL, "PDPT_INVESTASI_USAHA": NL, "PDPT_INVESTASI_LAIN": NL, "NONKAS_INVESTASI": NL, "OCI_INVESTASI": NL,
  "ARUS_INVESTASI_NETO": NL, "PPH_FINAL_BEBAN": NL, "PPH_FINAL_SETOR": NL, "KOREKSI_FISKAL": NL,
  "KAS_DIBATASI": "@KAS_DIBATASI_TOTAL",
  "DASAR_PPN_MASUKAN": "@DASAR_BELI_E",
  "BUNGA_DIKAPITALISASI": NL})
# peta ekspor di atas memakai '@' dan harus dinormalkan setelah ekspor_if menulis baris
for _r in ROWS[T]:
    _r["rumus"] = X(_r["rumus"])

# ---- dimensi ----
R(T, f"{E}.KANAL", 3, "Kanal atau pemasok (lini jual)", "Channel or supplier line", "daftar", "DIMENSI", "TEKS", dim="c", langkah="R2C R-A",
  cat="Anggota diisi lapis khusus; tiap anggota punya peran, pelanggan menurut kontrak, dan pemasoknya sendiri")
R(T, f"{E}.JENIS_PERAN", 3, "Peran pengakuan pendapatan", "Revenue recognition role", "daftar", "DIMENSI", "TEKS", dim="w", langkah="R2C R-B",
  cat="AGEN; PRINSIPAL")
R(T, f"{E}.KOMPONEN", 6, "Komponen biaya langsung per unit", "Direct cost component per unit", "daftar", "DIMENSI", "TEKS", dim="m", langkah="P2P F",
  cat="Anggota diisi lapis khusus; komponen biaya tur yang dibayar ke pihak ketiga per unit terjual")
R(T, f"{E}.POOL", 4, "Pool biaya layanan agen", "Agency service cost pool", "daftar", "DIMENSI", "TEKS", dim="g", langkah="EXP E-A",
  cat="upah tidak langsung; gaji staf layanan; penyusutan ruang dan peralatan layanan; sistem reservasi dan distribusi; pusat layanan pelanggan; biaya tetap gerbang pembayaran dan bank; pemeliharaan platform dan konten; asuransi dan jaminan usaha perjalanan; utilitas dan perawatan ruang layanan")

# ---- atribut kanal ----
AS("PERAN", "Peran per kanal atau pemasok", "Role per channel or supplier", "teks", "TEKS", "c", "R2C R-B",
   cat="AGEN: pendapatan neto sebesar komisi atau take rate; PRINSIPAL: pendapatan bruto dengan beban pokok. Ditetapkan per kontrak menurut PSAK 115; selektor peran membuat baris hanya terisi di kanal berperan itu")
AS("PELANGGAN_KONTRAK", "Pelanggan menurut kontrak", "Customer per contract", "teks", "TEKS", "c", "R2C R-B",
   cat="PENGGUNA: pengguna akhir adalah pelanggan, sehingga promo kepadanya mengurangi pendapatan; MERCHANT: pelanggan adalah merchant atau pemasok, sehingga hanya insentif kepada merchant mengurangi pendapatan dan promo ke pengguna menjadi beban pemasaran")

# ---- bagian 2: kapasitas ----
AS("KUOTA_MAKS", "Kuota blok maksimum menurut kontrak per bulan", "Contracted block quota ceiling per month", "unit", "KUANTITAS", "c", "P2P A", bag=2, src="Kontrak pemasok",
   cat="Batas pembelian blok; hanya kanal berperan PRINSIPAL")
AS("JAM_LAYANAN_UNIT", "Jam layanan per unit terjual", "Service hours per unit sold", "jam/unit", "TARIF", "c", "PAY P-B", bag=2, src="Lembar waktu staf layanan")
AS("JAM_KERJA_ORANG", "Jam kerja per orang per hari", "Working hours per person per day", "jam/hari", "TARIF", "-", "PAY P-B", bag=2)
AS("HC_HARIAN", "Pemandu dan tenaga lepas harian", "Daily freelance guides and staff", "orang", "KUANTITAS", "-", "PAY P-C", bag=2)
AS("PORSI_BERSAMA", "Porsi biaya bersama yang dipikul engine ini", "Share of shared cost borne by this engine", "%", "TARIF", "-", "PRD PR-H", bag=4,
   cat="SDM langsung, SDM pabrik, dan penyusutan pabrik di lapis umum; isi penuh bila paket hanya berisi engine ini; jumlah antar-engine diperiksa L1.9.CEK_SDM_BERSAMA")
AS("PORSI_INTERNAL", "Porsi penjualan ke engine lain dalam paket", "Share of sales to other engines in package", "%", "TARIF", "c", "IC IC-C",
   cat="Isi hanya untuk kanal transfer internal; dieliminasi dari pendapatan, beban pokok, piutang, dan PPN di lapis umum")
FM("JAM_PROSES", "Jam layanan dibutuhkan per kanal", "Service hours required by channel", "jam", "KUANTITAS", "@VOL_JUAL_BP[c] * @JAM_LAYANAN_UNIT[c]", dim="c", bag=2)
FM("JAM_TERSEDIA", "Jam layanan tersedia", "Available service hours", "jam", "KUANTITAS",
   "(L1.9.HC[k=LANGSUNG] * @PORSI_BERSAMA + @HC_HARIAN) * @JAM_KERJA_ORANG * L1.1.HARI_KERJA", bag=2)
FM("HC_BUTUH_E", "Kebutuhan staf layanan", "Service staff requirement", "orang", "KUANTITAS",
   "JUMLAH_c(@JAM_PROSES[c]) / (@JAM_KERJA_ORANG * L1.1.HARI_KERJA)", bag=2)
FM("UTIL_LAYANAN", "Utilisasi jam layanan", "Service hour utilisation", "%", "TARIF", "JUMLAH_c(@JAM_PROSES[c]) / @JAM_TERSEDIA", bag=2)
CK("CEK_KAP_STAF", "Cek kapasitas jam layanan", "Service hour capacity check", "jam",
   "MIN(L1.0.NOL, @JAM_TERSEDIA - JUMLAH_c(@JAM_PROSES[c]))", bag=2, cat="Negatif berarti beban layanan melebihi jam tersedia")

# ---- bagian 3: volume, nilai transaksi bruto, harga ----
AS("VOL_JUAL", "Unit terjual (tiket, kamar-malam, peserta, dokumen)", "Units sold (tickets, room-nights, participants, documents)", "unit", "KUANTITAS", "c", "R2C R-C",
   src="Laporan sistem reservasi", cat="Dihitung pada saat terbit atau berangkat; sama untuk peran agen dan prinsipal")
FM("VOL_JUAL_BP", "Unit terjual setelah skenario", "Units sold after scenario", "unit", "KUANTITAS", "@VOL_JUAL[c] * (L1.0.SATU + L1.17.SKEN_VOL)", dim="c")
AS("HARGA", "Nilai transaksi per unit", "Transaction value per unit", "Rp/unit", "TARIF", "c", "R2C R-B", src="Daftar harga pemasok dan harga paket",
   cat="Harga yang dibayar pelanggan sebelum promo, tanpa pungutan pihak ketiga dan tanpa biaya layanan")
FM("HARGA_BP", "Nilai transaksi per unit setelah skenario", "Transaction value per unit after scenario", "Rp/unit", "TARIF", "@HARGA[c] * (L1.0.SATU + L1.17.SKEN_HARGA)", dim="c")
FM("GTV", "Nilai transaksi bruto (GTV)", "Gross transaction value (GTV)", "Rp", "MEMO", "@VOL_JUAL_BP[c] * @HARGA_BP[c]", dim="c", fsli="Analisis",
   cat="Ukuran skala, bukan pendapatan; pendapatan agen hanya bagian komisinya")
FM("GTV_A", "Nilai transaksi bruto peran agen", "Gross transaction value, agent role", "Rp", "MEMO", "@GTV[c: @PERAN=AGEN]", dim="c", fsli="Analisis",
   cat="Terisi hanya di kanal berperan AGEN")
FM("GTV_P", "Nilai transaksi bruto peran prinsipal", "Gross transaction value, principal role", "Rp", "MEMO", "@GTV[c: @PERAN=PRINSIPAL]", dim="c", fsli="Analisis",
   cat="Terisi hanya di kanal berperan PRINSIPAL")
FM("VOL_A", "Unit terjual peran agen", "Units sold, agent role", "unit", "KUANTITAS", "@VOL_JUAL_BP[c: @PERAN=AGEN]", dim="c")
FM("VOL_P", "Unit terjual peran prinsipal", "Units sold, principal role", "unit", "KUANTITAS", "@VOL_JUAL_BP[c: @PERAN=PRINSIPAL]", dim="c")
FM("GTV_PERAN", "Nilai transaksi bruto menurut peran", "Gross transaction value by role", "Rp", "MEMO", "JUMLAH_c(@GTV[c: @PERAN=w])", dim="w", fsli="Analisis")
FM("PDPT_PERAN", "Pendapatan neto menurut peran", "Net revenue by role", "Rp", "MEMO", "JUMLAH_c(@PDPT_NETO[c: @PERAN=w])", dim="w", fsli="Analisis")
FM("TAKE_NETO_PERAN", "Pendapatan neto terhadap nilai transaksi bruto menurut peran", "Net revenue to GTV by role", "%", "TARIF", "@PDPT_PERAN[w] / @GTV_PERAN[w]", dim="w")

# ---- pendapatan peran agen ----
AS("TAKE_RATE", "Tingkat komisi atau take rate", "Commission or take rate", "%", "TARIF", "c", "R2C R-B", src="Kontrak komisi pemasok dan merchant")
FM("KOMISI", "Komisi dan take rate", "Commission and take rate", "Rp", "ARUS", "@GTV_A[c] * @TAKE_RATE[c]", dim="c", fsli="Pendapatan – komisi dan take rate", akun="K16_PDPT_KOMISI")
AS("INSENTIF_PCT", "Insentif volume dari pemasok", "Volume incentive from supplier", "%", "TARIF", "c", "R2C R-B", src="Kontrak insentif pemasok")
FM("INSENTIF", "Insentif volume dari pemasok", "Supplier volume incentive", "Rp", "ARUS", "@GTV_A[c] * @INSENTIF_PCT[c]", dim="c", fsli="Pendapatan – insentif volume pemasok", akun="K16_PDPT_INSENTIF")
AS("LAYANAN_UNIT", "Biaya layanan dan perubahan per unit", "Service and amendment fee per unit", "Rp/unit", "TARIF", "c", "R2C R-B")
FM("LAYANAN", "Biaya layanan dan perubahan", "Service and amendment fees", "Rp", "ARUS", "@VOL_A[c] * @LAYANAN_UNIT[c]", dim="c", fsli="Pendapatan – biaya layanan dan perubahan", akun="K16_PDPT_LAYANAN")
# ---- pendapatan peran prinsipal ----
FM("PAKET", "Penjualan paket bruto", "Gross package sales", "Rp", "ARUS", "@GTV_P[c]", dim="c", fsli="Pendapatan – penjualan paket", akun="K16_PDPT_PAKET")

# ---- refund dan komisi batal ----
AS("REFUND_PCT", "Tingkat pembatalan dan refund terhadap nilai transaksi", "Cancellation and refund rate", "%", "TARIF", "c", "R2C R-H", src="Register pembatalan")
FM("REFUND_GTV", "Nilai transaksi yang direfund", "Transaction value refunded", "Rp", "MEMO", "@GTV[c] * @REFUND_PCT[c]", dim="c", fsli="Analisis")
FM("REFUND_A", "Refund peran agen", "Refunds, agent role", "Rp", "MEMO", "@REFUND_GTV[c: @PERAN=AGEN]", dim="c", fsli="Analisis",
   cat="Mengurangi dana titipan dan utang pemasok, bukan pendapatan")
FM("REFUND_P", "Refund peran prinsipal", "Refunds, principal role", "Rp", "MEMO", "@REFUND_GTV[c: @PERAN=PRINSIPAL]", dim="c", fsli="Analisis")
AS("PORSI_KOMISI_BALIK", "Porsi komisi yang dibalik pemasok atas pembatalan", "Share of commission reversed on cancellation", "%", "TARIF", "c", "R2C R-H", src="Syarat batal kontrak")
FM("KOMISI_BATAL", "Komisi batal", "Reversed commission", "Rp", "ARUS", "@REFUND_A[c] * @TAKE_RATE[c] * @PORSI_KOMISI_BALIK[c]", dim="c",
   fsli="Pengurang pendapatan – komisi batal", akun="K16_POT_KOMISI_BATAL", cat="Hanya komisi batal yang mengurangi pendapatan atas refund peran agen")
FM("REFUND_PRINS", "Refund paket peran prinsipal", "Package refunds, principal role", "Rp", "ARUS", "@REFUND_P[c]", dim="c",
   fsli="Pengurang pendapatan – refund paket prinsipal", akun="K16_POT_REFUND_PRINS")

# ---- promo, insentif, dan poin loyalitas ----
AS("PROMO_PCT", "Promo kepada pengguna akhir", "Promotions to end users", "%", "TARIF", "c", "R2C R-B", src="Rencana promo")
FM("PROMO_DASAR", "Promo kepada pengguna akhir", "Promotions to end users", "Rp", "MEMO", "@GTV[c] * @PROMO_PCT[c]", dim="c", fsli="Analisis",
   cat="Dibayar dari kas operasi sendiri, tidak lewat dana titipan")
AS("POIN_PCT", "Poin loyalitas diterbitkan terhadap nilai transaksi", "Loyalty points issued to GTV", "%", "TARIF", "c", "R2C R-B")
FM("POIN_TERBIT", "Poin loyalitas diterbitkan", "Loyalty points issued", "Rp", "ARUS", "@GTV[c] * @POIN_PCT[c]", dim="c", fsli="Liabilitas poin loyalitas", akun="K16_LIAB_POIN",
   cat="Nilai poin menjadi liabilitas; lawannya mengikuti aturan promo menurut pelanggan kontrak")
AS("INSENTIF_MITRA_PCT", "Insentif dibayar kepada merchant atau mitra", "Incentives paid to merchants or partners", "%", "TARIF", "c", "R2C R-B", src="Kontrak mitra")
FM("INSENTIF_MITRA", "Insentif dibayar kepada merchant atau mitra", "Incentives paid to merchants or partners", "Rp", "MEMO", "@GTV[c] * @INSENTIF_MITRA_PCT[c]", dim="c", fsli="Analisis")
FM("PROMO_PENGGUNA", "Imbalan kepada pengguna akhir (promo dan poin)", "Consideration to end users (promotions and points)", "Rp", "MEMO", "@PROMO_DASAR[c] + @POIN_TERBIT[c]", dim="c", fsli="Analisis")
FM("ELIGIBLE", "Imbalan kepada pelanggan menurut kontrak", "Consideration payable to the contractual customer", "Rp", "MEMO",
   "@PROMO_PENGGUNA[c: @PELANGGAN_KONTRAK=PENGGUNA] + @INSENTIF_MITRA[c: @PELANGGAN_KONTRAK=MERCHANT]", dim="c", fsli="Analisis",
   cat="Hanya imbalan kepada pelanggan menurut kontrak yang boleh mengurangi pendapatan")
AS("TEBUS_POIN_PCT", "Poin ditebus per bulan terhadap saldo awal", "Monthly point redemption rate on opening balance", "%", "TARIF", "c", "R2C R-H", src="Data program loyalitas")
AS("HANGUS_POIN_PCT", "Poin kedaluwarsa per bulan terhadap saldo awal", "Monthly point expiry rate on opening balance", "%", "TARIF", "c", "R2C R-H", src="Data program loyalitas")
FM("POIN_TEBUS", "Poin ditebus", "Points redeemed", "Rp", "ARUS", "AWAL(@LIAB_POIN[c]) * @TEBUS_POIN_PCT[c]", dim="c", fsli="Liabilitas poin loyalitas", akun="K16_LIAB_POIN", bag=14)
FM("POIN_HANGUS", "Poin kedaluwarsa", "Points expired", "Rp", "ARUS", "AWAL(@LIAB_POIN[c]) * @HANGUS_POIN_PCT[c]", dim="c", fsli="Liabilitas poin loyalitas", akun="K16_LIAB_POIN", bag=14)
FM("LIAB_POIN", "Liabilitas poin loyalitas", "Loyalty points liability", "Rp", "SALDO", "AWAL(@LIAB_POIN[c]) + @POIN_TERBIT[c] - @POIN_TEBUS[c] - @POIN_HANGUS[c]", dim="c",
   fsli="Liabilitas poin loyalitas", akun="K16_LIAB_POIN", bag=14)
FM("PDPT_POIN", "Pendapatan dari poin kedaluwarsa", "Revenue from expired points", "Rp", "ARUS", "@POIN_HANGUS[c]", dim="c",
   fsli="Pendapatan – poin kedaluwarsa", akun="K16_PDPT_POIN", cat="Poin ditebus mengurangi liabilitas poin melawan kas lewat perubahan liabilitas operasi lain, bukan pendapatan")
FM("PDPT_SEBELUM_PROMO", "Pendapatan sebelum imbalan kepada pelanggan", "Revenue before consideration to customers", "Rp", "SUBTOTAL",
   "@KOMISI[c] + @INSENTIF[c] + @LAYANAN[c] + @PAKET[c] + @PDPT_POIN[c] - @KOMISI_BATAL[c] - @REFUND_PRINS[c]", dim="c", fsli="Pendapatan")
FM("PENGURANG_PROMO", "Pengurang pendapatan: promo dan insentif kepada pelanggan", "Revenue reduction for consideration to customers (floored so revenue is not negative)", "Rp", "ARUS",
   "MIN(@ELIGIBLE[c], MAKS(L1.0.NOL, @PDPT_SEBELUM_PROMO[c]))", dim="c", fsli="Pengurang pendapatan – promo dan insentif kepada pelanggan", akun="K16_POT_PROMO",
   cat="Tidak boleh membuat pendapatan kanal negatif")
FM("BEBAN_PROMO", "Beban pemasaran: kelebihan promo dan insentif di luar pengurang pendapatan", "Marketing expense: promotions and incentives beyond the revenue reduction", "Rp", "ARUS",
   "@PROMO_PENGGUNA[c] + @INSENTIF_MITRA[c] - @PENGURANG_PROMO[c]", dim="c", fsli="Beban penjualan – promo dan insentif", akun="K16_BEBAN_PROMO",
   cat="Promo kepada pihak yang bukan pelanggan kontrak, ditambah kelebihan di atas pendapatan kanal")
FM("PDPT_NETO", "Pendapatan neto", "Net revenue", "Rp", "SUBTOTAL", "@PDPT_SEBELUM_PROMO[c] - @PENGURANG_PROMO[c]", dim="c", fsli="Pendapatan")
FM("TAKE_NETO", "Pendapatan neto terhadap nilai transaksi bruto", "Net revenue to GTV", "%", "TARIF", "@PDPT_NETO[c] / @GTV[c]", dim="c")
AS("BEBAN_JUAL_LAIN", "Beban penjualan khusus", "Engine-specific selling expense", "Rp", "ARUS", "c", "R2C R-E", fsli="Beban penjualan", akun="JUAL_KHUSUS",
   cat="Diisi lapis khusus bila ada; selain itu kosong")

# ---- bagian 14: dompet, pungutan, uang muka, dana jamaah ----
AS("DOMPET_PCT", "Porsi transaksi dibayar lewat dompet", "Share of transactions paid by wallet", "%", "TARIF", "c", "R2C R-D", bag=14)
AS("HARI_DOMPET", "Hari rata-rata saldo dompet mengendap", "Average days wallet balance stays", "hari", "KUANTITAS", "c", "R2C R-D", bag=14)
FM("LIAB_DOMPET", "Saldo dompet pelanggan", "Customer wallet balance", "Rp", "SALDO", "@GTV[c] * @DOMPET_PCT[c] * @HARI_DOMPET[c] / L1.1.HARI_KAL", dim="c", bag=14,
   fsli="Saldo dompet pelanggan", akun="K16_LIAB_DOMPET", cat="Liabilitas kepada pemegang dompet; belum dimasukkan ke kas dibatasi")
AS("PUNGUTAN_PCT", "Pungutan pihak ketiga dan pajak tiket terhadap nilai transaksi", "Third-party levies and ticket taxes to GTV", "%", "TARIF", "c", "TAX T-B", bag=14,
   src="Tarif pungutan dan pajak tiket", cat="Dipungut dari pelanggan atau merchant atas nama pihak lain; bukan pendapatan")
FM("PUNGUTAN", "Pungutan dan pajak tiket dipungut", "Levies and ticket taxes collected", "Rp", "ARUS", "@GTV[c] * @PUNGUTAN_PCT[c]", dim="c", bag=14, fsli="Utang pungutan dan pajak tiket", akun="K16_UTANG_PUNGUTAN")
AS("HARI_SETOR_PUNGUTAN", "Hari pungutan ditahan sebelum disetor", "Days levies are held before remittance", "hari", "KUANTITAS", "c", "TAX T-B", bag=14)
FM("SETOR_PUNGUTAN", "Pungutan dan pajak tiket disetor", "Levies and ticket taxes remitted", "Rp", "ARUS",
   "MAKS(L1.0.NOL, AWAL(@UTANG_PUNGUTAN[c]) + @PUNGUTAN[c] - @PUNGUTAN[c] * @HARI_SETOR_PUNGUTAN[c] / L1.1.HARI_KAL)", dim="c", bag=14, fsli="Utang pungutan dan pajak tiket", akun="K16_UTANG_PUNGUTAN")
FM("UTANG_PUNGUTAN", "Utang pungutan dan pajak tiket", "Levies and ticket taxes payable", "Rp", "SALDO", "AWAL(@UTANG_PUNGUTAN[c]) + @PUNGUTAN[c] - @SETOR_PUNGUTAN[c]", dim="c", bag=14,
   fsli="Utang pungutan dan pajak tiket", akun="K16_UTANG_PUNGUTAN")
AS("HARI_MUKA", "Hari pelanggan membayar sebelum keberangkatan", "Days customers pay before departure", "hari", "KUANTITAS", "c", "R2C R-D", bag=14, src="Jadwal pembayaran pesanan")
FM("UM_PELANGGAN", "Uang muka pelanggan atas keberangkatan berikutnya", "Customer advances for coming departures", "Rp", "SALDO", "BERIKUT(@GTV_P[c]) * @HARI_MUKA[c] / L1.1.HARI_KAL", dim="c", bag=14,
   fsli="Uang muka pelanggan", akun="K16_UM_PELANGGAN", cat="Hanya peran prinsipal; pada peran agen dana pelanggan masuk dana titipan")
AS("SETORAN_JAMAAH", "Setoran tabungan jamaah ibadah", "Pilgrim savings deposits", "Rp", "ARUS", "c", "R2C R-D", bag=14, fsli="Dana jamaah ibadah", akun="K16_DANA_JAMAAH", src="Buku tabungan jamaah")
AS("PORSI_JAMAAH", "Porsi harga paket dibayar dari dana jamaah", "Share of package price paid from pilgrim funds", "%", "TARIF", "c", "R2C R-D", bag=14)
FM("JAMAAH_DIPAKAI", "Dana jamaah dipakai saat keberangkatan", "Pilgrim funds applied at departure", "Rp", "ARUS", "MIN(AWAL(@DANA_JAMAAH[c]) + @SETORAN_JAMAAH[c], @GTV_P[c] * @PORSI_JAMAAH[c])", dim="c", bag=14,
   fsli="Dana jamaah ibadah", akun="K16_DANA_JAMAAH")
FM("DANA_JAMAAH", "Dana jamaah ibadah (titipan jangka panjang)", "Pilgrim funds (long-term deposits)", "Rp", "SALDO", "AWAL(@DANA_JAMAAH[c]) + @SETORAN_JAMAAH[c] - @JAMAAH_DIPAKAI[c]", dim="c", bag=14,
   fsli="Dana jamaah ibadah", akun="K16_DANA_JAMAAH")

# ---- bagian 14: dana titipan, utang pemasok, kas dibatasi ----
AS("PORSI_KREDIT", "Porsi nilai tagihan kepada pelanggan korporat berkredit", "Share of billings to corporate credit customers", "%", "TARIF", "c", "R2C R-F", bag=14, src="Syarat kredit pelanggan korporat")
FM("NILAI_TAGIH", "Nilai ditagihkan kepada pelanggan (setelah refund, termasuk biaya layanan)", "Value billed to customers (net of refunds, incl. service fees)", "Rp", "SUBTOTAL",
   "@GTV[c] - @REFUND_GTV[c] + @LAYANAN[c]", dim="c", fsli="Piutang usaha – dasar tagihan", bag=14)
FM("TAGIH_KREDIT", "Tagihan kepada pelanggan korporat berkredit", "Billings to corporate credit customers", "Rp", "SUBTOTAL", "@NILAI_TAGIH[c] * @PORSI_KREDIT[c]", dim="c", fsli="Piutang usaha – dasar tagihan", bag=14,
   cat="Hanya nilai yang ditagihkan dan belum dibayar; diekspor ke dasar piutang")
FM("PENERIMAAN", "Penerimaan tunai dari pelanggan", "Cash receipts from customers", "Rp", "MEMO", "(@GTV[c] + @LAYANAN[c]) * (L1.0.SATU - @PORSI_KREDIT[c])", dim="c", fsli="Analisis", bag=14)
FM("KOMISI_NETO", "Komisi dan insentif neto setelah komisi batal", "Net commission and incentives after reversals", "Rp", "MEMO", "@KOMISI[c] + @INSENTIF[c] - @KOMISI_BATAL[c]", dim="c", fsli="Analisis", bag=14)
FM("TERIMA_T", "Dana pelanggan diterima (dana titipan)", "Customer funds received (client money)", "Rp", "ARUS", "@GTV_A[c] * (L1.0.SATU - @PORSI_KREDIT[c])", dim="c", bag=14,
   fsli="Dana titipan pelanggan", akun="K16_DANA_TITIPAN")
FM("KOMISI_T", "Komisi dipotong dari dana titipan", "Commission deducted from client money", "Rp", "ARUS", "@KOMISI_NETO[c] * (L1.0.SATU - @PORSI_KREDIT[c])", dim="c", bag=14,
   fsli="Dana titipan pelanggan", akun="K16_DANA_TITIPAN")
FM("REFUND_BAYAR", "Refund dibayar kepada pelanggan", "Refunds paid to customers", "Rp", "MEMO", "@REFUND_A[c] * (L1.0.SATU - @PORSI_KREDIT[c])", dim="c", fsli="Analisis", bag=14,
   cat="Keluar dari rekening penampung; atas penjualan kredit refund berupa nota kredit")
AS("HARI_REFUND", "Hari menunggu kredit refund dari pemasok", "Days waiting for supplier refund credit", "hari", "KUANTITAS", "c", "P2P I", bag=14, src="Laporan refund menunggu")
FM("PIUT_REFUND", "Piutang refund dari pemasok", "Refunds receivable from suppliers", "Rp", "SALDO", "@REFUND_BAYAR[c] * @HARI_REFUND[c] / L1.1.HARI_KAL", dim="c", bag=14,
   fsli="Piutang refund dari pemasok", akun="K16_PIUT_REFUND", cat="Refund sudah dibayar ke pelanggan tetapi belum dikreditkan pemasok")
FM("REFUND_KONFIRM", "Refund dikonfirmasi pemasok (mengurangi dana titipan)", "Refunds confirmed by suppliers (reducing client money)", "Rp", "ARUS",
   "AWAL(@PIUT_REFUND[c]) + @REFUND_BAYAR[c] - @PIUT_REFUND[c]", dim="c", bag=14, fsli="Dana titipan pelanggan", akun="K16_DANA_TITIPAN")
AS("HARI_TITIP", "Hari dana titipan tertahan sebelum disetor ke pemasok", "Days client money is held before settlement", "hari", "KUANTITAS", "c", "P2P I", bag=14, src="Jadwal settlement pemasok")
FM("SETOR_T", "Setoran ke pemasok dari dana titipan", "Settlement to suppliers from client money", "Rp", "ARUS",
   "MAKS(L1.0.NOL, AWAL(@DANA_TITIPAN[c]) + @TERIMA_T[c] - @REFUND_KONFIRM[c] - @KOMISI_T[c] - (@TERIMA_T[c] - @KOMISI_T[c]) * @HARI_TITIP[c] / L1.1.HARI_KAL)", dim="c", bag=14,
   fsli="Dana titipan pelanggan", akun="K16_DANA_TITIPAN")
FM("DANA_TITIPAN", "Dana titipan pelanggan", "Customer client money", "Rp", "SALDO", "AWAL(@DANA_TITIPAN[c]) + @TERIMA_T[c] - @SETOR_T[c] - @REFUND_KONFIRM[c] - @KOMISI_T[c]", dim="c", bag=14,
   fsli="Dana titipan pelanggan", akun="K16_DANA_TITIPAN", cat="Mutasi: awal ditambah terima, dikurangi setor ke pemasok, refund, dan komisi dipotong")
FM("BARU_K", "Kewajiban baru ke pemasok atas penjualan kredit", "New supplier obligations on credit sales", "Rp", "ARUS",
   "(@GTV_A[c] - @REFUND_A[c] - @KOMISI_NETO[c]) * @PORSI_KREDIT[c]", dim="c", bag=14, fsli="Utang pemasok dan merchant", akun="K16_UTANG_PEMASOK",
   cat="Nilai terbit dikurangi komisi dan refund atas bagian yang belum dibayar pelanggan")
AS("HARI_UTANG_PEMASOK", "Hari utang pemasok atas penjualan kredit", "Supplier payable days on credit sales", "hari", "KUANTITAS", "c", "P2P K", bag=14, src="Syarat bayar pemasok")
FM("SETOR_K", "Setoran ke pemasok dari kas operasi", "Settlement to suppliers from operating cash", "Rp", "ARUS",
   "MAKS(L1.0.NOL, AWAL(@UTANG_PEMASOK[c]) + @BARU_K[c] - @BARU_K[c] * @HARI_UTANG_PEMASOK[c] / L1.1.HARI_KAL)", dim="c", bag=14, fsli="Utang pemasok dan merchant", akun="K16_UTANG_PEMASOK")
FM("UTANG_PEMASOK", "Utang pemasok dan merchant", "Supplier and merchant payables", "Rp", "SALDO", "AWAL(@UTANG_PEMASOK[c]) + @BARU_K[c] - @SETOR_K[c]", dim="c", bag=14,
   fsli="Utang pemasok dan merchant", akun="K16_UTANG_PEMASOK")
FM("SETOR_TOTAL", "Penyelesaian ke pemasok seluruhnya", "Total settlement to suppliers", "Rp", "MEMO", "@SETOR_T[c] + @SETOR_K[c]", dim="c", fsli="Analisis", bag=14)
AS("PORSI_PENAMPUNG", "Porsi arus dana titipan lewat rekening penampung", "Share of client money flows through escrow account", "%", "TARIF", "c", "TRS T-A", bag=14, src="Perjanjian rekening penampung",
   cat="Penuh bila mode rekening penampung; kosong bila mode tanpa penampung, dan dana mengambang tetap kas biasa")
FM("KAS_DIBATASI_E", "Kas dibatasi di rekening penampung", "Restricted cash in escrow account", "Rp", "SALDO",
   "AWAL(@KAS_DIBATASI_E[c]) + @PORSI_PENAMPUNG[c] * (@TERIMA_T[c] - @SETOR_T[c] - @REFUND_BAYAR[c] - @KOMISI_T[c] + @SETORAN_JAMAAH[c] - @JAMAAH_DIPAKAI[c])", dim="c", bag=14,
   fsli="Kas dibatasi", akun="K16_KAS_TITIPAN", cat="Mutasi kas penampung; bukan bagian modal kerja dan bukan kas")
FM("KAS_DIBATASI_TOTAL", "Kas dibatasi dana titipan", "Restricted client money cash", "Rp", "SUBTOTAL", "JUMLAH_c(@KAS_DIBATASI_E[c])", fsli="Kas dibatasi", bag=14)

# ---- bagian 5: blok kuota (peran prinsipal) ----
FM("UNIT_PAKAI", "Unit blok dipakai (berangkat atau menginap)", "Block units used", "unit", "KUANTITAS", "@VOL_P[c] * (L1.0.SATU - @REFUND_PCT[c])", dim="c", bag=5,
   cat="Unit yang dibatalkan kembali ke blok")
AS("HANGUS_PCT", "Porsi stok blok awal yang hangus tidak terjual", "Share of opening block stock expiring unsold", "%", "TARIF", "c", "INV I-H", bag=5, src="Papan inventori blok")
AS("HARI_STOK_BLOK", "Hari stok blok target akhir bulan", "Target block stock days", "hari", "KUANTITAS", "c", "INV I-C", bag=5)
AS("HARGA_BELI", "Harga beli blok per unit (tarif net)", "Block purchase price per unit (net rate)", "Rp/unit", "TARIF", "c", "P2P C", bag=5, sifat="VAR", src="Kontrak pemasok")
FM("HARGA_BELI_BP", "Harga beli blok setelah skenario", "Block purchase price after scenario", "Rp/unit", "TARIF", "@HARGA_BELI[c] * (L1.0.SATU + L1.17.SKEN_BAHAN)", dim="c", bag=5)
FM("UNIT_HANGUS", "Unit blok hangus", "Block units expired", "unit", "KUANTITAS", "AWAL(@STOK_UNIT[c]) * @HANGUS_PCT[c]", dim="c", bag=5)
FM("STOK_TARGET", "Stok blok target akhir bulan", "Target closing block stock", "unit", "KUANTITAS", "BERIKUT(@UNIT_PAKAI[c]) * @HARI_STOK_BLOK[c] / L1.1.HARI_KAL", dim="c", bag=5)
FM("BELI_UNIT", "Pembelian blok", "Block purchases", "unit", "KUANTITAS", "MAKS(L1.0.NOL, @UNIT_PAKAI[c] + @UNIT_HANGUS[c] + @STOK_TARGET[c] - AWAL(@STOK_UNIT[c]))", dim="c", bag=5)
FM("STOK_UNIT", "Stok blok akhir", "Closing block stock", "unit", "KUANTITAS", "AWAL(@STOK_UNIT[c]) + @BELI_UNIT[c] - @UNIT_PAKAI[c] - @UNIT_HANGUS[c]", dim="c", bag=5)
FM("BELI_BLOK_RP", "Nilai pembelian blok", "Block purchase value", "Rp", "ARUS", "@BELI_UNIT[c] * @HARGA_BELI_BP[c]", dim="c", bag=5, lk="P2P D",
   fsli="Persediaan blok kuota", akun="K16_PERS_BLOK", cat="Utangnya dikelola engine (tidak lewat pembelian lapis umum); PPN masukan lewat dasar PPN masukan engine")
FM("HARGA_RATA", "Harga rata-rata tertimbang blok", "Weighted average block cost", "Rp/unit", "TARIF",
   "(AWAL(@SALDO_BLOK[c]) + @BELI_BLOK_RP[c]) / (AWAL(@STOK_UNIT[c]) + @BELI_UNIT[c])", dim="c", bag=5)
FM("HPP_BLOK_RP", "Beban pokok blok terjual", "Cost of block units sold", "Rp", "ARUS", "@UNIT_PAKAI[c] * @HARGA_RATA[c]", dim="c", bag=5, sifat="VAR",
   fsli="Beban pokok – blok kuota terjual", akun="K16_HPP_BLOK")
FM("HANGUS_RP", "Kerugian blok hangus", "Expired block loss", "Rp", "ARUS", "@UNIT_HANGUS[c] * @HARGA_RATA[c]", dim="c", bag=5,
   fsli="Beban pokok – blok kuota tidak terjual", akun="K16_HPP_HANGUS")
FM("SALDO_BLOK", "Saldo persediaan blok", "Block inventory balance", "Rp", "SALDO", "AWAL(@SALDO_BLOK[c]) + @BELI_BLOK_RP[c] - @HPP_BLOK_RP[c] - @HANGUS_RP[c]", dim="c", bag=5,
   fsli="Persediaan blok kuota", akun="K16_PERS_BLOK")
CK("CEK_MUTASI_BLOK", "Cek saldo blok = unit × harga rata-rata", "Block roll-forward check", "Rp", "@SALDO_BLOK[c] - @STOK_UNIT[c] * @HARGA_RATA[c]", dim="c", bag=5)
CK("CEK_KUOTA", "Cek pembelian blok terhadap kuota kontrak", "Block purchases against contract quota", "unit", "MIN(L1.0.NOL, @KUOTA_MAKS[c] - @BELI_UNIT[c])", dim="c", bag=2,
   cat="Negatif berarti kebutuhan blok melebihi kuota kontrak")
AS("PORSI_DEPOSIT", "Porsi pembelian blok dilunasi dari deposit", "Share of block purchases settled from deposits", "%", "TARIF", "c", "P2P J", bag=5)
AS("DEPOSIT_BAYAR", "Deposit dibayar ke pemasok", "Deposits paid to suppliers", "Rp", "ARUS", "c", "P2P J", bag=5, fsli="Uang muka dan deposit ke pemasok", akun="K16_DEPOSIT_PEMASOK", src="Bukti pembayaran deposit")
FM("DEPOSIT_PAKAI", "Deposit dipakai melunasi pembelian blok", "Deposits applied to block purchases", "Rp", "ARUS", "MIN(AWAL(@DEPOSIT[c]) + @DEPOSIT_BAYAR[c], @BELI_BLOK_RP[c] * @PORSI_DEPOSIT[c])", dim="c", bag=5,
   fsli="Uang muka dan deposit ke pemasok", akun="K16_DEPOSIT_PEMASOK")
FM("DEPOSIT", "Uang muka dan deposit ke pemasok", "Supplier advances and deposits", "Rp", "SALDO", "AWAL(@DEPOSIT[c]) + @DEPOSIT_BAYAR[c] - @DEPOSIT_PAKAI[c]", dim="c", bag=5,
   fsli="Uang muka dan deposit ke pemasok", akun="K16_DEPOSIT_PEMASOK")

# ---- bagian 6: biaya langsung ----
AS("BIAYA_UNIT", "Biaya tur per unit menurut komponen", "Tour cost per unit by component", "Rp/unit", "TARIF", "c,m", "P2P F", bag=6, sifat="VAR", src="Tagihan penyedia darat dan akomodasi")
FM("BIAYA_TUR", "Biaya tur dan akomodasi", "Tour and accommodation cost", "Rp", "ARUS",
   "JUMLAH_m(@BIAYA_UNIT[c,m]) * @UNIT_PAKAI[c] * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_BAHAN)", dim="c", bag=6, sifat="VAR",
   fsli="Beban pokok – biaya tur dan akomodasi", akun="K16_HPP_TUR")
AS("PIHAK3_UNIT", "Biaya pihak ketiga per unit (visa, asuransi, dokumen)", "Third-party cost per unit (visa, insurance, documents)", "Rp/unit", "TARIF", "c", "P2P F", bag=6, sifat="VAR", src="Tagihan pihak ketiga")
FM("BIAYA_PIHAK3", "Biaya pihak ketiga", "Third-party costs", "Rp", "ARUS", "@VOL_JUAL_BP[c] * @PIHAK3_UNIT[c] * L1.1.IDX_INFL", dim="c", bag=6, sifat="VAR",
   fsli="Beban pokok – biaya pihak ketiga (visa, asuransi)", akun="K16_HPP_PIHAK3")
AS("KARTU_PCT", "Biaya kartu dan gerbang pembayaran terhadap penerimaan", "Card and gateway fee on receipts", "%", "TARIF", "c", "TRS T-B", bag=6, sifat="VAR", src="Laporan settlement kartu")
FM("BIAYA_PEMBAYARAN", "Biaya pembayaran", "Payment processing cost", "Rp", "ARUS", "@PENERIMAAN[c] * @KARTU_PCT[c]", dim="c", bag=6, sifat="VAR",
   fsli="Beban pokok – biaya pembayaran", akun="K16_HPP_PAYMENT")
AS("KOMP_PCT", "Kompensasi keluhan terhadap nilai transaksi", "Complaint compensation to GTV", "%", "TARIF", "c", "R2C R-H", bag=6, sifat="VAR", src="Register keluhan")
FM("BIAYA_KOMPENSASI", "Kompensasi pelanggan", "Customer compensation", "Rp", "ARUS", "@GTV[c] * @KOMP_PCT[c]", dim="c", bag=6, sifat="VAR",
   fsli="Beban pokok – kompensasi pelanggan", akun="K16_HPP_KOMP")
AS("SELISIH_PCT", "Selisih tarif pemasok terhadap nilai transaksi agen", "Supplier tariff difference to agent GTV", "%", "TARIF", "c", "P2P J", bag=6, sifat="VAR", src="Rekonsiliasi settlement")
FM("BIAYA_SELISIH", "Selisih tarif pemasok", "Supplier tariff difference", "Rp", "ARUS", "@GTV_A[c] * @SELISIH_PCT[c]", dim="c", bag=6, sifat="VAR",
   fsli="Beban pokok – selisih tarif pemasok", akun="K16_HPP_SELISIH", cat="Ditanggung kas operasi saat penyelesaian")
AS("FRAUD_PCT", "Kerugian penipuan dan chargeback terhadap nilai transaksi", "Fraud and chargeback losses to GTV", "%", "TARIF", "c", "R2C R-H", bag=6, sifat="VAR", src="Laporan chargeback")
FM("KERUGIAN_FRAUD", "Kerugian penipuan dan chargeback", "Fraud and chargeback losses", "Rp", "ARUS", "@GTV[c] * @FRAUD_PCT[c]", dim="c", bag=6, sifat="VAR",
   fsli="Beban pokok – kerugian penipuan dan chargeback", akun="K16_HPP_FRAUD")
AS("HARI_KASBON", "Hari kasbon pemandu belum dipertanggungjawabkan", "Days guide advances outstanding", "hari", "KUANTITAS", "c", "EXP E-D", bag=6)
FM("UM_PEMANDU", "Uang muka operasional pemandu", "Guide operating advances", "Rp", "SALDO", "@BIAYA_TUR[c] * @HARI_KASBON[c] / L1.1.HARI_KAL", dim="c", bag=6,
   fsli="Uang muka operasional – pemandu", akun="K16_UM_PEMANDU")
AS("HARI_UTANG_BIAYA", "Hari utang kepada pemasok blok dan biaya langsung", "Payable days to block and direct cost suppliers", "hari", "KUANTITAS", "c", "P2P K", bag=14, src="Syarat bayar pemasok")
FM("UTANG_BIAYA", "Utang pemasok blok dan biaya langsung (termasuk PPN)", "Block and direct cost payables (incl. VAT)", "Rp", "SALDO",
   "(@BELI_BLOK_RP[c] - @DEPOSIT_PAKAI[c] + @BIAYA_TUR[c] + @BIAYA_PIHAK3[c]) * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * @HARI_UTANG_BIAYA[c] / L1.1.HARI_KAL", dim="c", bag=14,
   fsli="Utang pemasok biaya langsung dan blok", akun="K16_UTANG_BIAYA")
FM("DASAR_BELI_E", "Dasar PPN masukan pembelian engine", "Engine input VAT base", "Rp", "SUBTOTAL", "JUMLAH_c(@BELI_BLOK_RP[c] + @BIAYA_TUR[c] + @BIAYA_PIHAK3[c])", fsli="Dasar PPN masukan", bag=14)

# ---- bagian 9: upah langsung ----
FM("UPAH_VARIABEL", "Upah pemandu dan tenaga lepas harian", "Daily freelance guide wages", "Rp", "SUBTOTAL",
   "@HC_HARIAN * @JAM_KERJA_ORANG * L1.1.HARI_KERJA * L1.9.TARIF_JAM_HARIAN * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)", bag=9, sifat="VAR", fsli="Gaji dan upah – upah harian",
   cat="Tenaga bulanan dibayar lewat gaji bulanan di lapis umum, tidak dihitung di sini")
FM("UPAH_KANAL", "Upah layanan langsung per kanal", "Direct service labour by channel", "Rp", "SUBTOTAL",
   "L1.9.BIAYA_SDM[k=LANGSUNG] * @JAM_PROSES[c] / JUMLAH_c(@JAM_PROSES[c])", dim="c", bag=9, fsli="Upah layanan langsung")
FM("UPAH_VAR_KANAL", "Upah variabel per kanal", "Variable labour by channel", "Rp", "SUBTOTAL",
   "@UPAH_VARIABEL * @JAM_PROSES[c] / JUMLAH_c(@JAM_PROSES[c])", dim="c", bag=9, fsli="Upah layanan langsung")

# ---- bagian 4: pool overhead ----
R(T, f"{E}.POOL_SDM_TL", 4, "Upah tidak langsung", "Indirect labour", "Rp", "RUMUS", "SUBTOTAL", X("L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]"), sifat="SEMI", basis="JAM_ORANG", langkah="PAY P-D", fsli="Overhead layanan")
R(T, f"{E}.POOL_STAF", 4, "Gaji staf layanan", "Service staff salaries", "Rp", "RUMUS", "SUBTOTAL", X("L1.9.BIAYA_SDM[k=STAF_PABRIK]"), sifat="TETAP", basis="JAM_ORANG", langkah="PAY P-D", fsli="Overhead layanan")
R(T, f"{E}.POOL_PENY", 4, "Penyusutan ruang dan peralatan layanan", "Service area and equipment depreciation", "Rp", "RUMUS", "SUBTOTAL",
  X("L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]"), sifat="TETAP", basis="LUAS", langkah="FA FA-D", fsli="Overhead layanan")
for k, n, en, sf, bs, lk in POOLS12:
    R(T, f"{E}.POOL_{k}_DASAR", 4, f"{n}, dasar harga awal", f"{en} base", "Rp", "ASUMSI", "MEMO", sifat=sf, basis=bs, langkah=lk, src="Buku besar", cat="Rata-rata aktual bulanan")
    R(T, f"{E}.POOL_{k}", 4, n, en, "Rp", "RUMUS", "ARUS", X(f"@POOL_{k}_DASAR * L1.1.IDX_INFL"), sifat=sf, basis=bs, langkah=lk, fsli="Overhead layanan", akun="K16_OVH_" + k)
_pool_ids = ["SDM_TL", "STAF", "PENY"] + [k for k, *_ in POOLS12]
R(T, f"{E}.POOL_NILAI", 4, "Nilai pool", "Pool value", "Rp", "RUMUS", "SUBTOTAL", X("SUSUN_g(" + ", ".join(f"@POOL_{k}" for k in _pool_ids) + ")"), dim="g", fsli="Overhead layanan",
  cat="Anggota g mengikuti urutan ini; sifat dan basis dibaca dari baris sumbernya")
FM("POOL_TUNAI", "Pool tunai", "Cash pools", "Rp", "SUBTOTAL", " + ".join(f"@POOL_{k}" for k, *_ in POOLS12), fsli="Overhead layanan", bag=4)
AS("POOL_VAR_PCT", "Porsi variabel pool", "Variable share of pool", "%", "TARIF", "g", "EXP E-A", bag=4, cat="Kosong untuk pool TETAP; dari regresi biaya aktual terhadap volume untuk SEMI")
FM("POOL_VAR", "Bagian variabel pool", "Variable pool", "Rp", "SUBTOTAL", "@POOL_NILAI[g] * @POOL_VAR_PCT[g]", dim="g", fsli="Overhead layanan", bag=4)
FM("POOL_TETAP", "Bagian tetap pool", "Fixed pool", "Rp", "SUBTOTAL", "@POOL_NILAI[g] - @POOL_VAR[g]", dim="g", fsli="Overhead layanan", bag=4)
AS("KAP_NORMAL", "Utilisasi kapasitas layanan normal", "Normal service capacity utilisation", "%", "TARIF", "-", "PAY P-G", bag=4, cat="Dasar pembebanan overhead tetap ke kanal")
FM("FAKTOR_SERAP", "Faktor serap overhead tetap", "Fixed overhead absorption factor", "x", "TARIF", "MIN(L1.0.SATU, @UTIL_LAYANAN / @KAP_NORMAL)", bag=4)
FM("TETAP_DISERAP", "Overhead tetap diserap kanal", "Fixed overhead absorbed by channels", "Rp", "SUBTOTAL", "@POOL_TETAP[g] * @FAKTOR_SERAP", dim="g", fsli="Overhead layanan", bag=4)
FM("IDLE", "Beban kapasitas layanan menganggur", "Idle service capacity cost", "Rp", "ARUS", "JUMLAH_g(@POOL_TETAP[g]) - JUMLAH_g(@TETAP_DISERAP[g])", bag=4, sifat="TETAP",
   fsli="Beban pokok – kapasitas menganggur", akun="IDLE", cat="Langsung ke beban pokok, tidak dibebankan ke kanal")
AS("JAM_SISTEM_UNIT", "Jam pemrosesan sistem per unit terjual", "System processing hours per unit sold", "jam/unit", "TARIF", "c", "ITGC G-E", bag=4)
AS("LUAS_KANAL", "Luas ruang layanan per kanal", "Service floor area by channel", "m²", "KUANTITAS", "c", "FA FA-B", bag=4)
FM("JAM_SISTEM", "Jam sistem per kanal", "System hours by channel", "jam", "KUANTITAS", "@VOL_JUAL_BP[c] * @JAM_SISTEM_UNIT[c]", dim="c", bag=4)
FM("DRIVER", "Driver alokasi per kanal", "Allocation driver by channel", "sesuai basis", "KUANTITAS",
   "PILIH_BASIS(@POOL_NILAI[g], @JAM_PROSES[c], @JAM_SISTEM[c], @VOL_JUAL_BP[c], @LUAS_KANAL[c])", dim="g,c", bag=4, cat="Basis per pool dibaca dari kolom basis_alokasi baris sumber")
FM("ALOKASI", "Alokasi pool ke kanal", "Pool allocated to channel", "Rp", "SUBTOTAL", "(@POOL_VAR[g] + @TETAP_DISERAP[g]) * @DRIVER[g,c] / JUMLAH_c(@DRIVER[g,c])", dim="g,c", fsli="Overhead layanan", bag=4)
FM("OVH_KANAL", "Overhead per kanal", "Overhead by channel", "Rp", "SUBTOTAL", "JUMLAH_g(@ALOKASI[g,c])", dim="c", fsli="Overhead layanan", bag=4)
FM("OVH_VAR_KANAL", "Overhead variabel per kanal", "Variable overhead by channel", "Rp", "SUBTOTAL", "JUMLAH_g(@POOL_VAR[g] * @DRIVER[g,c] / JUMLAH_c(@DRIVER[g,c]))", dim="c", fsli="Overhead layanan", bag=4)
CK("CEK_ALOKASI", "Cek alokasi habis", "Allocation check", "Rp", "JUMLAH_g(@POOL_NILAI[g]) - JUMLAH_c(@OVH_KANAL[c]) - @IDLE", bag=4)

# ---- bagian 6: biaya langsung per kanal dan margin ----
FM("BIAYA_LANGSUNG", "Biaya langsung per kanal", "Direct cost by channel", "Rp", "SUBTOTAL",
   "@HPP_BLOK_RP[c] + @HANGUS_RP[c] + @BIAYA_TUR[c] + @BIAYA_PIHAK3[c] + @BIAYA_PEMBAYARAN[c] + @BIAYA_KOMPENSASI[c] + @BIAYA_SELISIH[c] + @KERUGIAN_FRAUD[c] + @UPAH_KANAL[c] + @OVH_KANAL[c]",
   dim="c", bag=6, fsli="Beban pokok pendapatan")
FM("LABA_KOTOR_KANAL", "Laba kotor per kanal", "Gross profit by channel", "Rp", "MEMO", "@PDPT_NETO[c] - @BIAYA_LANGSUNG[c]", dim="c", bag=6, fsli="Analisis")
FM("MARGIN_UNIT", "Laba kotor per unit terjual", "Gross profit per unit sold", "Rp/unit", "TARIF", "@LABA_KOTOR_KANAL[c] / @VOL_JUAL_BP[c]", dim="c", bag=6)

# ---- bagian 16: pembanding aktual dan cek ----
AK("GTV_SISTEM_AKTUAL", "Nilai terbitan bruto menurut laporan sistem reservasi", "Gross issued value per reservation system report", "Rp", "ARUS", "c",
   "Laporan sistem reservasi", akun="K16_UTANG_PEMASOK", fsli="Utang pemasok dan merchant", cat="Nilai bruto sebelum komisi dipotong; dicermin ke akun yang menampung kewajiban atas terbitan")
CK("CEK_GTV", "Cek nilai transaksi bruto model vs laporan sistem", "GTV model vs system report check", "Rp", "@GTV[c] - @GTV_SISTEM_AKTUAL[c]", dim="c",
   cat="Hanya bulan AKTUAL; selisih berarti terbitan belum tercatat atau harga tidak sama")
AK("SETOR_BANK_TITIPAN_AKTUAL", "Penyelesaian ke pemasok menurut rekening koran penampung", "Supplier settlement per escrow bank statement", "Rp", "ARUS", "c",
   "Rekening koran rekening penampung", akun="K16_DANA_TITIPAN", fsli="Dana titipan pelanggan")
CK("CEK_SETOR_TITIPAN", "Cek setoran dana titipan model vs rekening koran", "Client money settlement vs bank statement check", "Rp", "@SETOR_T[c] - @SETOR_BANK_TITIPAN_AKTUAL[c]", dim="c",
   cat="Hanya bulan AKTUAL; selisih berarti dana tersangkut atau belum disetel")
AK("SETOR_BANK_OPERASI_AKTUAL", "Penyelesaian ke pemasok menurut rekening koran operasional", "Supplier settlement per operating bank statement", "Rp", "ARUS", "c",
   "Rekening koran operasional", akun="K16_UTANG_PEMASOK", fsli="Utang pemasok dan merchant")
CK("CEK_SETOR_KREDIT", "Cek setoran atas penjualan kredit model vs rekening koran", "Credit sales settlement vs bank statement check", "Rp", "@SETOR_K[c] - @SETOR_BANK_OPERASI_AKTUAL[c]", dim="c",
   cat="Hanya bulan AKTUAL")
AK("SALDO_PENAMPUNG_AKTUAL", "Saldo rekening penampung menurut rekening koran", "Escrow account balance per bank statement", "Rp", "SALDO", "-",
   "Rekening koran rekening penampung", akun="K16_KAS_TITIPAN", fsli="Kas dibatasi")
CK("CEK_PENAMPUNG_BANK", "Cek kas dibatasi model vs saldo rekening penampung", "Restricted cash vs escrow balance check", "Rp", "@KAS_DIBATASI_TOTAL - @SALDO_PENAMPUNG_AKTUAL",
   cat="Hanya bulan AKTUAL; selisih berarti dana pelanggan di luar rekening penampung atau komisi terlambat dipindah")
CK("CEK_TITIPAN_STRUKTUR", "Cek kas dibatasi vs dana titipan, piutang refund, dan dana jamaah", "Restricted cash vs client money structure check", "Rp",
   "@KAS_DIBATASI_E[c] - @PORSI_PENAMPUNG[c] * (@DANA_TITIPAN[c] - @PIUT_REFUND[c] + @DANA_JAMAAH[c])", dim="c",
   cat="Selisih berarti saldo pembuka penampung tidak sama dengan dana titipan atau ada aliran penampung tanpa lawan")
AK("KONFIRMASI_PEMASOK_AKTUAL", "Saldo menurut konfirmasi pemasok", "Balance per supplier confirmation", "Rp", "SALDO", "c",
   "Konfirmasi saldo dari pemasok", akun="K16_UTANG_PEMASOK", fsli="Utang pemasok dan merchant")
CK("CEK_UTANG_KONFIRMASI", "Cek kewajiban ke pemasok model vs konfirmasi pemasok", "Supplier obligations vs confirmation check", "Rp",
   "@DANA_TITIPAN[c] + @UTANG_PEMASOK[c] - @KONFIRMASI_PEMASOK_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL; selisih dijelaskan sebelum penutupan")
AK("KOMISI_NOTA_AKTUAL", "Komisi dan insentif menurut nota pemasok dan buku besar", "Commission and incentives per supplier notes and ledger", "Rp", "ARUS", "c",
   "Nota komisi dan insentif pemasok; buku besar", akun="K16_PDPT_KOMISI", fsli="Pendapatan – komisi dan take rate")
CK("CEK_KOMISI_NOTA", "Cek komisi model vs nota pemasok", "Commission model vs supplier notes check", "Rp", "@KOMISI[c] + @INSENTIF[c] - @KOMISI_NOTA_AKTUAL[c]", dim="c",
   cat="Hanya bulan AKTUAL; selisih berarti komisi tidak ditagih atau tarif salah")
AK("UM_GL_AKTUAL", "Uang muka pelanggan menurut buku besar", "Customer advances per ledger", "Rp", "SALDO", "c", "Neraca saldo", akun="K16_UM_PELANGGAN", fsli="Uang muka pelanggan")
CK("CEK_UM_GL", "Cek uang muka pelanggan model vs buku besar", "Customer advances vs ledger check", "Rp", "@UM_PELANGGAN[c] - @UM_GL_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL")
AK("PIUT_REFUND_GL_AKTUAL", "Piutang refund menurut buku besar", "Refund receivable per ledger", "Rp", "SALDO", "c", "Neraca saldo dan konfirmasi pemasok", akun="K16_PIUT_REFUND", fsli="Piutang refund dari pemasok")
CK("CEK_PIUT_REFUND", "Cek piutang refund model vs buku besar", "Refund receivable vs ledger check", "Rp", "@PIUT_REFUND[c] - @PIUT_REFUND_GL_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL")
AK("STOK_BLOK_GL_AKTUAL", "Persediaan blok menurut opname dan buku besar", "Block inventory per count and ledger", "Rp", "SALDO", "c", "Papan inventori blok dan neraca saldo", akun="K16_PERS_BLOK", fsli="Persediaan blok kuota")
CK("CEK_STOK_BLOK_GL", "Cek persediaan blok model vs buku besar", "Block inventory vs ledger check", "Rp", "@SALDO_BLOK[c] - @STOK_BLOK_GL_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL; selisih berarti kuota hangus belum diakui")
AK("DEPOSIT_KONFIRMASI_AKTUAL", "Deposit menurut konfirmasi pemasok", "Deposits per supplier confirmation", "Rp", "SALDO", "c", "Konfirmasi saldo dari pemasok", akun="K16_DEPOSIT_PEMASOK", fsli="Uang muka dan deposit ke pemasok")
CK("CEK_DEPOSIT", "Cek deposit model vs konfirmasi pemasok", "Deposits vs supplier confirmation check", "Rp", "@DEPOSIT[c] - @DEPOSIT_KONFIRMASI_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL")
AK("TIKET_TERBIT_AKTUAL", "Unit terbit menurut sistem reservasi", "Units issued per reservation system", "unit", "KUANTITAS", "c", "Laporan sistem reservasi")
AK("TIKET_SETEL_AKTUAL", "Unit menurut faktur settlement pemasok", "Units per supplier settlement invoice", "unit", "KUANTITAS", "c", "Faktur settlement pemasok")
CK("CEK_TIKET", "Cek unit terbit vs unit disetel", "Issued vs settled units check", "unit", "@TIKET_TERBIT_AKTUAL[c] - @TIKET_SETEL_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL; selisih berarti unit belum dilaporkan ke settlement")
CK("CEK_VOL_SISTEM", "Cek unit model vs unit terbit di sistem", "Model units vs system issued units check", "unit", "@VOL_JUAL_BP[c] - @TIKET_TERBIT_AKTUAL[c]", dim="c", cat="Hanya bulan AKTUAL")


# ======================= LAPIS 3 OPS-67 (agen perjalanan) =======================
TL = "L3-OPS-67"; P3 = "L3.OPS67"
def Li(nm): return f"{P3}.{nm}"
def d(nm, lid, len_, dim, masuk, lk, cat):
    R(TL, Li(nm), 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=masuk, langkah=lk, cat=cat)
def a(nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", fr="", cat="", bag=3, src=""):
    R(TL, Li(nm), bag, lid, len_, sat, "ASUMSI", ars, dim=dim, langkah=lk, masuk=masuk, ue=ue, fref=fr, cat=cat, src=src)
def f(nm, lid, len_, sat, ars, rumus, dim, lk, ue="", fr="", cat="", bag=3, fsli="Analisis"):
    R(TL, Li(nm), bag, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, langkah=lk, ue=ue, fref=fr, fsli=(fsli if sat == "Rp" else ""), cat=cat)
def k(nm, lid, len_, sat, ars, dim, lk, src, masuk="", cat=""):
    R(TL, Li(nm), 16, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, masuk=masuk, src=src, cat=cat)
def c(nm, lid, len_, sat, rumus, lk, tie, cat=""):
    R(TL, Li(nm), 16, lid, len_, sat, "CEK", "MEMO", rumus=rumus, dim="-", langkah=lk, tie=tie, cat=cat)
ME = "L2.E12."

d("KANAL", "Kanal dan pemasok", "Channels and suppliers", "c", ME + "KANAL", "OP-E1.1",
  "tiket pesawat; hotel dan akomodasi darat; paket tur grup; visa dan dokumen perjalanan; perjalanan ibadah; korporat berkredit.")
d("PERAN", "Peran pengakuan pendapatan", "Revenue recognition roles", "w", ME + "JENIS_PERAN", "OP-E7.1", "AGEN; PRINSIPAL")
d("KOMPONEN", "Komponen biaya tur", "Tour cost components", "m", ME + "KOMPONEN", "OP-E4.3",
  "akomodasi dan hotel; transportasi darat; makan dan tiket masuk; pemandu dan tip; transfer dan perlengkapan")
d("POOL", "Pool biaya layanan agen", "Agency service cost pools", "g", ME + "POOL", "OP-E4.1",
  "upah tidak langsung; gaji staf layanan; penyusutan ruang dan peralatan layanan; sistem reservasi dan distribusi; pusat layanan pelanggan; biaya tetap gerbang pembayaran dan bank; pemeliharaan platform dan konten; asuransi dan jaminan usaha perjalanan; utilitas dan perawatan ruang layanan")

# --- peran dan pelanggan menurut kontrak
a("PERAN_KANAL", "Peran per kanal menurut penilaian prinsipal atau agen", "Role per channel from principal-or-agent assessment", "teks", "TEKS", "c", "OP-E7.1", ME + "PERAN[c]",
  cat="Nilai AGEN atau PRINSIPAL per kanal; paket tur grup dan perjalanan ibadah umumnya prinsipal bila agen menanggung risiko dan menetapkan harga; kebijakan pemilik menentukan")
a("PELANGGAN_KONTRAK_KANAL", "Pelanggan menurut kontrak per kanal", "Customer per contract by channel", "teks", "TEKS", "c", "OP-E7.1", ME + "PELANGGAN_KONTRAK[c]",
  cat="Nilai PENGGUNA atau MERCHANT per kanal; menentukan apakah promo mengurangi pendapatan atau menjadi beban pemasaran")
# --- kontrak pemasok dan blok (OP-E1)
a("KUOTA_BLOK", "Kuota blok maksimum menurut kontrak", "Contracted block quota ceiling", "unit", "KUANTITAS", "c", "OP-E1.1", ME + "KUOTA_MAKS[c]", src="Kontrak pemasok", cat="Hanya kanal berperan prinsipal")
a("HARGA_BELI_NET", "Tarif net blok dari pemasok", "Net block rate from supplier", "Rp/unit", "TARIF", "c", "OP-E1.1", ME + "HARGA_BELI[c]")
a("PORSI_DEPOSIT_BLOK", "Porsi pembelian blok dilunasi dari deposit", "Share of block purchases settled by deposit", "%", "TARIF", "c", "OP-E1.2", ME + "PORSI_DEPOSIT[c]", ue="dep", fr="F14")
a("HARI_STOK_BLOK_L3", "Hari stok blok target", "Target block stock days", "hari", "KUANTITAS", "c", "OP-E1.4", ME + "HARI_STOK_BLOK[c]", ue="blk")
a("HANGUS_BLOK_PCT", "Porsi blok awal yang hangus tidak terjual", "Share of opening block expiring unsold", "%", "TARIF", "c", "OP-E1.5", ME + "HANGUS_PCT[c]", ue="blk", fr="F8")
# --- penawaran dan pemesanan (OP-E2)
a("JAM_LAYANAN_PENAWARAN", "Jam staf per unit untuk penawaran dan pemesanan", "Staff hours per unit for quotation and booking", "jam/unit", "TARIF", "c", "OP-E2.2", ME + "JAM_LAYANAN_UNIT[c]")
a("PROMO_PENGGUNA_PCT", "Promo kepada pengguna akhir", "Promotions to end users", "%", "TARIF", "c", "OP-E2.2", ME + "PROMO_PCT[c]")
a("POIN_TERBIT_PCT", "Poin loyalitas diterbitkan terhadap nilai transaksi", "Loyalty points issued to GTV", "%", "TARIF", "c", "OP-E2.2", ME + "POIN_PCT[c]")
a("HARGA_JUAL_UNIT", "Nilai transaksi per unit pada penawaran", "Transaction value per unit in quotation", "Rp/unit", "TARIF", "c", "OP-E2.3", ME + "HARGA[c]", ue="gb")
a("VOL_PESANAN", "Unit pesanan terkonfirmasi", "Confirmed booking units", "unit", "KUANTITAS", "c", "OP-E2.4", ME + "VOL_JUAL[c]", ue="gb")
f("NILAI_BRUTO_PESANAN", "Nilai penjualan bruto per kanal", "Gross bookings by channel", "Rp", "MEMO", ME + "GTV[c]", "c", "OP-E2.4; OP-E2.5", ue="gb",
  cat="Ukuran skala untuk rekap pesanan; bukan pendapatan")
# --- pembayaran pelanggan dan dokumen (OP-E3)
a("DOMPET_PCT_L3", "Porsi transaksi dibayar lewat dompet", "Share paid by wallet", "%", "TARIF", "c", "OP-E3.1", ME + "DOMPET_PCT[c]")
a("HARI_DOMPET_L3", "Hari saldo dompet mengendap", "Days wallet balance stays", "hari", "KUANTITAS", "c", "OP-E3.1", ME + "HARI_DOMPET[c]")
a("HARI_MUKA_BAYAR", "Hari pelanggan membayar sebelum berangkat", "Days customers pay before departure", "hari", "KUANTITAS", "c", "OP-E3.1; OP-E7.4", ME + "HARI_MUKA[c]", fr="F11")
a("PORSI_JAMAAH_L3", "Porsi harga paket dibayar dari dana jamaah", "Share of package paid from pilgrim funds", "%", "TARIF", "c", "OP-E3.1", ME + "PORSI_JAMAAH[c]", fr="F18")
a("BIAYA_KARTU_PCT", "Biaya kartu dan gerbang pembayaran", "Card and gateway fee", "%", "TARIF", "c", "OP-E3.2", ME + "KARTU_PCT[c]", ue="pay", fr="F6")
k("TIKET_TERBIT", "Unit terbit menurut sistem reservasi", "Units issued per reservation system", "unit", "KUANTITAS", "c", "OP-E3.3", "Laporan sistem reservasi", ME + "TIKET_TERBIT_AKTUAL[c]")
a("PIHAK3_PER_UNIT", "Biaya visa dan asuransi per unit", "Visa and insurance cost per unit", "Rp/unit", "TARIF", "c", "OP-E3.4", ME + "PIHAK3_UNIT[c]", fr="F7")
a("PORSI_KREDIT_KORPORAT", "Porsi tagihan kepada pelanggan korporat berkredit", "Share billed to corporate credit customers", "%", "TARIF", "c", "OP-E3.5", ME + "PORSI_KREDIT[c]", fr="F17",
  cat="Hanya nilai yang ditagihkan menjadi dasar piutang usaha; syarat bayar mengikuti lapis umum")
a("PORSI_PENAMPUNG_L3", "Porsi dana titipan melalui rekening penampung", "Share of client money through escrow", "%", "TARIF", "c", "OP-E3.6", ME + "PORSI_PENAMPUNG[c]", ue="float",
  cat="Penuh bila mode rekening penampung; kosong bila tanpa penampung")
a("FRAUD_PCT_L3", "Kerugian penipuan dan chargeback", "Fraud and chargeback losses", "%", "TARIF", "c", "OP-E3.6", ME + "FRAUD_PCT[c]")
# --- tur (OP-E4)
a("PEMANDU_HARIAN", "Pemandu dan tenaga lepas harian", "Daily freelance guides", "orang", "KUANTITAS", "-", "OP-E4.1", ME + "HC_HARIAN")
a("HARI_KASBON_L3", "Hari kasbon pemandu belum dipertanggungjawabkan", "Days guide advance outstanding", "hari", "KUANTITAS", "c", "OP-E4.2", ME + "HARI_KASBON[c]", fr="F15")
a("BIAYA_TUR_KOMPONEN", "Biaya tur per unit menurut komponen", "Tour cost per unit by component", "Rp/unit", "TARIF", "c,m", "OP-E4.3", ME + "BIAYA_UNIT[c,m]", ue="tour", fr="F5")
a("KOMP_KELUHAN_PCT", "Kompensasi keluhan terhadap nilai transaksi", "Complaint compensation to GTV", "%", "TARIF", "c", "OP-E4.5", ME + "KOMP_PCT[c]", fr="F9")
f("BIAYA_TUR_PER_UNIT", "Biaya tur per peserta", "Tour cost per participant", "Rp/unit", "TARIF",
  f"JUMLAH_c({ME}BIAYA_TUR[c]) / JUMLAH_c({ME}UNIT_PAKAI[c])", "-", "OP-E4.3; OP-E4.4", ue="tour", fr="F5", cat="Kanal tanpa peserta tidak menambah pembilang maupun penyebut")
f("TITIK_IMPAS_UNIT", "Titik impas unit: overhead tetap dibagi margin per unit", "Break-even units: fixed overhead over margin per unit", "unit", "KUANTITAS",
  f"JUMLAH_g({ME}POOL_TETAP[g]) / (JUMLAH_c({ME}LABA_KOTOR_KANAL[c]) / JUMLAH_c({ME}VOL_JUAL_BP[c]))", "-", "OP-E4.4", ue="be",
  cat="Memakai pool tetap layanan sebagai biaya tetap; biaya tetap tiap tur terpisah belum dimodelkan")
# --- settlement dan komisi (OP-E5)
k("TIKET_DISETEL", "Unit menurut faktur settlement pemasok", "Units per supplier settlement invoice", "unit", "KUANTITAS", "c", "OP-E5.1; OP-E5.2", "Faktur settlement pemasok", ME + "TIKET_SETEL_AKTUAL[c]")
a("PUNGUTAN_TIKET_PCT", "Pajak tiket dan pungutan pihak ketiga", "Ticket taxes and third-party levies", "%", "TARIF", "c", "OP-E5.2", ME + "PUNGUTAN_PCT[c]", fr="F19")
a("HARI_SETOR_PUNGUTAN_L3", "Hari pungutan ditahan sebelum disetor", "Days levies held before remittance", "hari", "KUANTITAS", "c", "OP-E5.2", ME + "HARI_SETOR_PUNGUTAN[c]")
a("TAKE_RATE_KONTRAK", "Tingkat komisi atau take rate kontrak", "Contract commission or take rate", "%", "TARIF", "c", "OP-E5.3", ME + "TAKE_RATE[c]", ue="com", fr="F1")
a("INSENTIF_VOLUME_PCT", "Insentif volume dari pemasok", "Supplier volume incentive", "%", "TARIF", "c", "OP-E5.3", ME + "INSENTIF_PCT[c]", ue="com")
a("INSENTIF_MITRA_L3", "Insentif dibayar kepada merchant atau mitra", "Incentives paid to merchants or partners", "%", "TARIF", "c", "OP-E5.3", ME + "INSENTIF_MITRA_PCT[c]")
a("SELISIH_TARIF_L3", "Selisih tarif pemasok", "Supplier tariff difference", "%", "TARIF", "c", "OP-E5.4", ME + "SELISIH_PCT[c]", fr="F10")
a("HARI_UTANG_PEMASOK_L3", "Hari utang pemasok atas penjualan kredit", "Supplier payable days on credit sales", "hari", "KUANTITAS", "c", "OP-E5.5", ME + "HARI_UTANG_PEMASOK[c]", fr="F13")
a("HARI_TITIP_L3", "Hari dana titipan tertahan sebelum disetor", "Days client money held before settlement", "hari", "KUANTITAS", "c", "OP-E5.2; OP-E5.5", ME + "HARI_TITIP[c]", ue="float", fr="F12")
a("HARI_UTANG_BIAYA_L3", "Hari utang pemasok blok dan biaya langsung", "Payable days to block and direct cost suppliers", "hari", "KUANTITAS", "c", "OP-E5.5", ME + "HARI_UTANG_BIAYA[c]")
# --- refund dan pembatalan (OP-E6)
a("TINGKAT_BATAL", "Tingkat pembatalan dan refund", "Cancellation and refund rate", "%", "TARIF", "c", "OP-E6.6", ME + "REFUND_PCT[c]")
a("BIAYA_LAYANAN_UNIT", "Biaya layanan dan perubahan per unit", "Service and amendment fee per unit", "Rp/unit", "TARIF", "c", "OP-E6.2", ME + "LAYANAN_UNIT[c]", ue="svc", fr="F3")
a("HARI_REFUND_PEMASOK", "Hari menunggu kredit refund dari pemasok", "Days waiting for supplier refund credit", "hari", "KUANTITAS", "c", "OP-E6.3", ME + "HARI_REFUND[c]", fr="F16")
a("PORSI_KOMISI_DIBALIK", "Porsi komisi yang dibalik atas pembatalan", "Share of commission reversed on cancellation", "%", "TARIF", "c", "OP-E6.5", ME + "PORSI_KOMISI_BALIK[c]", ue="ref", fr="F4")
a("TEBUS_POIN_L3", "Poin ditebus terhadap saldo awal", "Points redeemed to opening balance", "%", "TARIF", "c", "OP-E6.4", ME + "TEBUS_POIN_PCT[c]")
a("HANGUS_POIN_L3", "Poin kedaluwarsa terhadap saldo awal", "Points expired to opening balance", "%", "TARIF", "c", "OP-E6.4", ME + "HANGUS_POIN_PCT[c]")
f("REFUND_PERAN_AGEN", "Refund peran agen tidak mengurangi pendapatan", "Agent-role refunds do not reduce revenue", "Rp", "MEMO", f"JUMLAH_c({ME}REFUND_A[c])", "-", "OP-E6.4",
  cat="Mengurangi dana titipan dan utang pemasok atau piutang refund; hanya komisi batal ke pengurang pendapatan")
# --- pengakuan pendapatan (OP-E7)
f("KOMISI_INSENTIF_TOTAL", "Komisi dan insentif neto", "Net commission and incentives", "Rp", "MEMO", f"JUMLAH_c({ME}KOMISI[c] + {ME}INSENTIF[c])", "-", "OP-E5.3; OP-E7.2", ue="com", fr="F1")
f("PAKET_TOTAL", "Pendapatan penjualan paket tur peran prinsipal", "Package tour revenue, principal role", "Rp", "MEMO", f"JUMLAH_c({ME}PAKET[c])", "-", "OP-E7.3", ue="pkg", fr="F2")
f("LAYANAN_TOTAL", "Pendapatan biaya layanan dan perubahan", "Service and amendment fee revenue", "Rp", "MEMO", f"JUMLAH_c({ME}LAYANAN[c])", "-", "OP-E6.2", fr="F3")
f("PENGURANG_KOMISI_BATAL", "Komisi batal dan refund paket prinsipal", "Reversed commission and principal package refunds", "Rp", "MEMO", f"JUMLAH_c({ME}KOMISI_BATAL[c] + {ME}REFUND_PRINS[c])", "-", "OP-E6.5", ue="ref", fr="F4")
f("PDPT_NETO_TOTAL", "Pendapatan neto seluruh kanal", "Net revenue all channels", "Rp", "MEMO", f"JUMLAH_c({ME}PDPT_NETO[c])", "-", "OP-E5.3; OP-E7.2", ue="rev")
f("UM_DILEPAS", "Uang muka pelanggan belum berangkat", "Customer advances for pending departures", "Rp", "MEMO", f"JUMLAH_c({ME}UM_PELANGGAN[c])", "-", "OP-E7.4", fr="F11")
f("MARGIN_PER_UNIT_L3", "Laba kotor per unit menurut kanal", "Gross profit per unit by channel", "Rp/unit", "TARIF", f"{ME}MARGIN_UNIT[c]", "c", "OP-E1.3; OP-E7.5", ue="m")
f("TAKE_NETO_L3", "Pendapatan neto terhadap nilai penjualan bruto per kanal", "Net revenue to gross bookings by channel", "%", "TARIF", f"{ME}TAKE_NETO[c]", "c", "OP-E7.5")
f("BIAYA_LANGSUNG_TOTAL", "Biaya langsung seluruh kanal", "Direct cost all channels", "Rp", "MEMO", f"JUMLAH_c({ME}BIAYA_LANGSUNG[c])", "-", "OP-E4.3", ue="cost")
f("BIAYA_PEMBAYARAN_TOTAL", "Biaya pembayaran seluruh kanal", "Payment cost all channels", "Rp", "MEMO", f"JUMLAH_c({ME}BIAYA_PEMBAYARAN[c])", "-", "OP-E3.2", ue="pay", fr="F6")
f("BIAYA_TUR_TOTAL", "Biaya tur dan akomodasi seluruh kanal", "Tour and accommodation cost all channels", "Rp", "MEMO", f"JUMLAH_c({ME}BIAYA_TUR[c])", "-", "OP-E4.3", fr="F5")
f("BIAYA_PIHAK3_TOTAL", "Biaya visa dan asuransi seluruh kanal", "Visa and insurance cost all channels", "Rp", "MEMO", f"JUMLAH_c({ME}BIAYA_PIHAK3[c])", "-", "OP-E3.4", fr="F7")
f("BLOK_HANGUS_TOTAL", "Beban blok tidak terjual", "Unsold block expense", "Rp", "MEMO", f"JUMLAH_c({ME}HANGUS_RP[c])", "-", "OP-E1.4; OP-E1.5", ue="blk", fr="F8")
f("KOMPENSASI_TOTAL", "Kompensasi pelanggan seluruh kanal", "Customer compensation all channels", "Rp", "MEMO", f"JUMLAH_c({ME}BIAYA_KOMPENSASI[c])", "-", "OP-E4.5", fr="F9")
f("SELISIH_TARIF_TOTAL", "Selisih tarif pemasok seluruh kanal", "Supplier tariff difference all channels", "Rp", "MEMO", f"JUMLAH_c({ME}BIAYA_SELISIH[c])", "-", "OP-E5.4", fr="F10")
f("DANA_PELANGGAN_KAS", "Kas dibatasi dana pelanggan", "Restricted customer funds", "Rp", "MEMO", f"{ME}KAS_DIBATASI_TOTAL", "-", "OP-E3.6; OP-E6.4", ue="float", fr="F12")
f("UTANG_PEMASOK_TOTAL", "Kewajiban kepada pemasok", "Obligations to suppliers", "Rp", "MEMO", f"JUMLAH_c({ME}DANA_TITIPAN[c] + {ME}UTANG_PEMASOK[c])", "-", "OP-E5.2; OP-E5.5", fr="F13")
f("DEPOSIT_TOTAL", "Deposit kepada pemasok", "Supplier deposits", "Rp", "MEMO", f"JUMLAH_c({ME}DEPOSIT[c])", "-", "OP-E1.2", ue="dep", fr="F14")
f("UM_PEMANDU_TOTAL", "Uang muka operasional pemandu", "Guide operating advances", "Rp", "MEMO", f"JUMLAH_c({ME}UM_PEMANDU[c])", "-", "OP-E4.2", fr="F15")
f("PIUT_REFUND_TOTAL", "Piutang refund dari pemasok", "Refunds receivable from suppliers", "Rp", "MEMO", f"JUMLAH_c({ME}PIUT_REFUND[c])", "-", "OP-E6.3", fr="F16")
f("PIUTANG_KORPORAT", "Dasar piutang usaha korporat berkredit", "Corporate credit receivable base", "Rp", "MEMO", f"JUMLAH_c({ME}TAGIH_KREDIT[c])", "-", "OP-E3.5", fr="F17")
f("DANA_JAMAAH_TOTAL", "Dana jamaah ibadah", "Pilgrim funds", "Rp", "MEMO", f"JUMLAH_c({ME}DANA_JAMAAH[c])", "-", "OP-E3.1", fr="F18")
f("PUNGUTAN_TOTAL", "Utang pungutan dan pajak tiket", "Levies and ticket taxes payable", "Rp", "MEMO", f"JUMLAH_c({ME}UTANG_PUNGUTAN[c])", "-", "OP-E5.2", fr="F19")
# --- tie (CEK)
c("CEK_DANA_BANK", "Cek dana pelanggan vs rekening bank penampung", "Client money vs escrow bank statement", "Rp",
  f"JUMLAH_c({ME}DANA_TITIPAN[c] - {ME}PIUT_REFUND[c] + {ME}DANA_JAMAAH[c]) - {ME}SALDO_PENAMPUNG_AKTUAL", "OP-E3.6; OP-E6.4", "T1",
  "Hanya bulan AKTUAL; sisi model dari kewajiban dana pelanggan, sisi lain saldo rekening koran penampung")
c("CEK_TIKET_TERBIT_SETEL", "Cek unit terbit vs unit disetel", "Issued vs settled units", "unit",
  f"JUMLAH_c({ME}TIKET_TERBIT_AKTUAL[c]) - JUMLAH_c({ME}TIKET_SETEL_AKTUAL[c])", "OP-E3.3; OP-E5.2", "T2", "Hanya bulan AKTUAL")
c("CEK_UTANG_KONFIRMASI_T", "Cek kewajiban pemasok vs konfirmasi pemasok", "Supplier obligations vs confirmation", "Rp",
  f"JUMLAH_c({ME}DANA_TITIPAN[c] + {ME}UTANG_PEMASOK[c]) - JUMLAH_c({ME}KONFIRMASI_PEMASOK_AKTUAL[c])", "OP-E5.5", "T3", "Hanya bulan AKTUAL")
c("CEK_UM_PESANAN", "Cek uang muka pelanggan vs saldo buku besar", "Customer advances vs ledger", "Rp",
  f"JUMLAH_c({ME}UM_PELANGGAN[c]) - JUMLAH_c({ME}UM_GL_AKTUAL[c])", "OP-E7.4", "T4", "Hanya bulan AKTUAL; model dari pesanan belum berangkat")
c("CEK_REFUND_MENUNGGU", "Cek refund menunggu pemasok vs piutang refund", "Refunds pending vs refund receivable", "Rp",
  f"JUMLAH_c({ME}PIUT_REFUND[c]) - JUMLAH_c({ME}PIUT_REFUND_GL_AKTUAL[c])", "OP-E6.3", "T5", "Hanya bulan AKTUAL")
c("CEK_KOMISI_T", "Cek komisi model vs nota komisi pemasok", "Commission model vs supplier notes", "Rp",
  f"JUMLAH_c({ME}KOMISI[c] + {ME}INSENTIF[c]) - JUMLAH_c({ME}KOMISI_NOTA_AKTUAL[c])", "OP-E5.3", "T6", "Hanya bulan AKTUAL")

# =====================================================================================
os.makedirs(BP, exist_ok=True)
for tab, rows in ROWS.items():
    with open(os.path.join(BP, f"registry-{tab}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(rows)
    print(tab, len(rows), "asumsi", sum(1 for r in rows if r["tipe"] == "ASUMSI"))
with open(os.path.join(BP, "akun-tambahan-K16.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader()
    for k_ in BARU: w.writerow(AKUN[k_])
print("akun baru", len(BARU))

# ======================= PETA =======================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
ASLI = "/home/claude/alat/kuli/K16/peta_asli/PETA-OPS-67.asli.csv"
rin = list(csv.DictReader(open(ASLI, encoding="utf-8"))); kolp = list(rin[0].keys())
NAMA = {}
for p in rin:
    if p["bagian_bp"] and p["nama_bagian"]: NAMA.setdefault(p["bagian_bp"], p["nama_bagian"])
NAMA.setdefault("14", "modal kerja"); NAMA.setdefault("16", "cek dan rekonsiliasi")
NONKEU = {
 "OP-E2.1": "Kebutuhan pelanggan (tujuan, tanggal, jumlah orang, anggaran) adalah data permintaan; nilainya baru bergerak lewat unit dan harga di OP-E2.3 dan OP-E2.4",
 "OP-E4.1": "Verifikasi daftar peserta dan penugasan pemandu adalah kegiatan operasi; dampak uang dimodelkan lewat unit terpakai, pemandu harian, dan biaya tur",
}
BELUM_MAN = {
 "OP-E6.1": "Penalti pemasok tidak dimodelkan sendiri: refund dihitung sebagai persentase nilai transaksi dan komisi dibalik sebagai porsi komisi; penalti rinci per tiket belum ada barisnya",
}
idx = {}
for r in ROWS[TL]:
    for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
    for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
    for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
belum = []
for p in rin:
    rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
    if p["langkah"] in BELUM_MAN:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[p["langkah"]]; belum.append(p["langkah"])
    elif p["langkah"] in NONKEU:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[p["langkah"]]
    elif rs:
        p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
        bag = [str(x["bagian"]) for x in rs]; b = max(sorted(set(bag)), key=bag.count)
        p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
    else:
        p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
os.makedirs(PETA_DIR, exist_ok=True)
with open(os.path.join(PETA_DIR, "PETA-OPS-67.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
from collections import Counter
print("PETA", len(rin), dict(Counter(p["status"] for p in rin)), "belum:", belum)
