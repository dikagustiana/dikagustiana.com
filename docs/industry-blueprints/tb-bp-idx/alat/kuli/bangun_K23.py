"""Kuli K23: lapis 3 untuk OPS-68 (periklanan, E12 + E8), OPS-70 (ritel online, E1 + E12), OPS-73 (platform internet, E12 + E10).
Tanpa angka bisnis. Tidak membangun engine baru. Keluaran:
  registry-L3-OPS-68.csv, registry-L3-OPS-70.csv, registry-L3-OPS-73.csv, akun-tambahan-K23.csv  (folder bp)
  PETA-OPS-68.csv, PETA-OPS-70.csv, PETA-OPS-73.csv                                              (folder peta)
Pakai: python3 -I bangun_K23.py   (lalu rakit_paket.py dan periksa_bp.py per paket)"""
import csv, os, re

BP = "/home/claude/kerja/bp"
PETA_DIR = "/home/claude/kerja/peta"
PETA_ASLI = "/home/claude/alat/kuli/K23/peta_asli"

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]

# ---------- bahan: akun dan baris engine ----------
NAMA_AKUN = set()
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")): NAMA_AKUN.add(a["nama"])
for _f in sorted(os.listdir(BP)):
    if _f.startswith("akun-tambahan-"):
        for a in csv.DictReader(open(os.path.join(BP, _f), encoding="utf-8")): NAMA_AKUN.add(a["nama"])
L2 = {}
for e in ("E1", "E8", "E10", "E12"):
    L2[e] = {r["id"][len(f"L2.{e}."):]: r for r in csv.DictReader(open(os.path.join(BP, f"registry-L2-{e}.csv"), encoding="utf-8"))}


class Paket:
    def __init__(self, kode, sufiks):
        self.kode = kode; self.P3 = "L3." + kode.replace("-", ""); self.rows = []; self.sufiks = sufiks; self.ids = set()

    def Li(self, nm): return f"{self.P3}.{nm}"

    def _add(self, nm, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", masuk="", ue="", fr="", tie="", lk="", fsli="", akun="", src="", cat=""):
        i = self.Li(nm)
        assert i not in self.ids, "id ganda " + i
        self.ids.add(i)
        if akun: assert akun[3:] in NAMA_AKUN, "akun tidak ada: " + akun
        self.rows.append(dict(id=i, lapis="3", bagian=bag, label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars, rumus=rumus,
                              dimensi=dim, sifat="", basis_alokasi="", masuk_ke=masuk, ue_node=ue, fsli_ref=fr, tie_ref=tie, langkah=lk,
                              fsli=fsli, akun_penampung=akun, sumber_aktual=src, catatan=cat))

    def dim(self, nm, lid, len_, letter, masuk, lk, cat):
        self._add(nm, 3, lid, len_, "daftar", "DIMENSI", "TEKS", dim=letter, masuk=masuk, lk=lk, cat=cat)

    def fill(self, eng, key, lk, ue="", fr="", cat="", src="", nm=None, lid_x="", len_x=""):
        """Pengisi baris ASUMSI atau AKTUAL engine; label, satuan, dan dimensi mengikuti baris engine."""
        r = L2[eng][key]
        assert r["tipe"] in ("ASUMSI", "AKTUAL"), (eng, key, r["tipe"])
        sat = r["satuan"]; dim = r["dimensi"]
        ars = "MEMO" if (sat == "Rp" and r["tipe"] == "ASUMSI") else r["arus_saldo"]
        if r["tipe"] == "AKTUAL":
            assert src, (eng, key, "AKTUAL tanpa sumber")
            assert sat != "Rp", (eng, key, "pengisi AKTUAL Rp berakun tidak dibuat; rujuk langsung")
        sid, sen = self.sufiks[eng]
        masuk = f"L2.{eng}.{key}" + ("" if dim == "-" else f"[{dim}]")
        self._add(nm or f"{key}_{eng}", 16 if r["tipe"] == "AKTUAL" else 3, r["label_id"] + " – " + sid + lid_x, r["label_en"] + " – " + sen + len_x,
                  sat, r["tipe"], ars, dim=dim, masuk=masuk, ue=ue, fr=fr, lk=lk, src=src, cat=cat)

    def asm(self, nm, lid, len_, sat, ars, dim, lk, masuk="", ue="", fr="", cat=""):
        self._add(nm, 3, lid, len_, sat, "ASUMSI", ars, dim=dim, masuk=masuk, ue=ue, fr=fr, lk=lk, cat=cat)

    def calc(self, nm, lid, len_, sat, ars, rumus, lk, ue="", fr="", cat="", dim="-", masuk=""):
        self._add(nm, 3, lid, len_, sat, "RUMUS", ars, rumus=rumus, dim=dim, masuk=masuk, ue=ue, fr=fr, lk=lk,
                  fsli=("Analisis" if sat == "Rp" else ""), cat=cat)

    def akt(self, nm, lid, len_, ars, akun, fsli, lk, src, cat=""):
        self._add(nm, 16, lid, len_, "Rp", "AKTUAL", ars, lk=lk, fsli=fsli, akun="TB:" + akun, src=src, cat=cat)

    def cek(self, nm, lid, len_, sat, rumus, lk, tie="", cat=""):
        self._add(nm, 16, lid, len_, sat, "CEK", "MEMO", rumus=rumus, tie=tie, lk=lk, cat=cat)

    def tulis(self):
        os.makedirs(BP, exist_ok=True)
        with open(os.path.join(BP, f"registry-L3-{self.kode}.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=KOL); w.writeheader(); w.writerows(self.rows)
        n = sum(1 for r in self.rows if r["tipe"] == "ASUMSI")
        print(self.kode, "baris", len(self.rows), "asumsi", n, "cek", sum(1 for r in self.rows if r["tipe"] == "CEK"))


E8, E12, E1, E10 = "L2.E8.", "L2.E12.", "L2.E1.", "L2.E10."

# =====================================================================================
# OPS-68 PERIKLANAN (E12 kanal media pihak ketiga, E8 kanal fee kreatif jam orang)
# =====================================================================================
A = Paket("OPS-68", {"E12": ("media pihak ketiga", "third-party media"), "E8": ("fee kreatif", "creative fee")})
P = A.P3
KAN68 = "media televisi; media digital dan performa; media luar ruang; media cetak dan radio; retainer kreatif; fee proyek kampanye"
A.dim("KANAL_E12", "Kanal media pihak ketiga dan kanal fee kreatif – mesin perantara", "Third-party media and creative fee channels – intermediary engine", "c", E12 + "KANAL", "OP-E1.1",
      KAN68 + "; Milik engine perantara: kanal media; kanal retainer kreatif dan fee proyek kampanye dimiliki engine jam orang dan dikosongkan di sini")
A.dim("KANAL_E8", "Kanal media pihak ketiga dan kanal fee kreatif – mesin jam orang", "Third-party media and creative fee channels – hours engine", "c", E8 + "KANAL", "OP-E1.3",
      KAN68 + "; Milik engine jam orang: kanal retainer kreatif dan fee proyek kampanye; kanal media dimiliki engine perantara dan dikosongkan di sini")
A.dim("PERAN_PENDAPATAN", "Peran pengakuan pendapatan – agen atau prinsipal", "Revenue recognition role – agent or principal", "w", E12 + "JENIS_PERAN", "OP-E6.3", "AGEN; PRINSIPAL")
A.dim("POOL_E12", "Pool overhead agensi – mesin perantara", "Agency overhead pools – intermediary engine", "g", E12 + "POOL", "OP-E3.1",
      "upah tidak langsung; gaji staf layanan; penyusutan ruang dan peralatan layanan; sistem reservasi dan distribusi; pusat layanan pelanggan; biaya tetap gerbang pembayaran dan bank; pemeliharaan platform dan konten; asuransi dan jaminan usaha perjalanan; utilitas dan perawatan ruang layanan")
A.dim("PERAN_E8", "Peran tenaga kreatif tertagih", "Billable creative roles", "r", E8 + "PERAN", "OP-E3.1", "perencana strategi dan media; kreator dan desainer; manajer akun")
A.dim("JASA_E8", "Lini jasa fee kreatif", "Creative fee service lines", "p", E8 + "JASA", "OP-E3.1", "retainer kreatif bulanan; proyek kampanye dan produksi konten")
A.dim("POOL_E8", "Pool overhead agensi – mesin jam orang", "Agency overhead pools – hours engine", "g", E8 + "POOL", "OP-E3.1",
      "upah tidak langsung; gaji staf penyelia; penyusutan peralatan layanan; pemeliharaan dan kalibrasi peralatan; kendaraan operasional; akreditasi dan lisensi layanan; utilitas operasi; asuransi operasi dan tanggung gugat; pelatihan dan sertifikasi personel; pemeliharaan fasilitas operasi")

# --- engine perantara: media pihak ketiga
A.fill("E12", "PERAN", "OP-E6.3", cat="Nilai AGEN atau PRINSIPAL per kanal; media dibeli dan ditagih bruto hanya bila agensi menanggung risiko dan menetapkan harga, selain itu neto komisi")
A.fill("E12", "PELANGGAN_KONTRAK", "OP-E1.4", cat="Nilai PENGGUNA atau MERCHANT; pengiklan adalah pelanggan menurut kontrak, jadi imbalan kepada pengiklan mengurangi pendapatan")
A.fill("E12", "KUOTA_MAKS", "OP-E4.1", src="Kontrak pemasok", cat="Batas komitmen blok slot per bulan; hanya kanal berperan prinsipal")
A.fill("E12", "HARGA_BELI", "OP-E4.1", ue="media", fr="F7", cat="Tarif beli neto per slot menurut insertion order; berbeda dari tarif acuan")
A.fill("E12", "PORSI_DEPOSIT", "OP-E4.2")
A.fill("E12", "HARI_STOK_BLOK", "OP-E4.1")
A.fill("E12", "HANGUS_PCT", "OP-E4.4", fr="F11", cat="Porsi blok yang tidak tayang dan tidak dapat diklaim ke pemilik media")
A.fill("E12", "JAM_LAYANAN_UNIT", "OP-E2.3")
A.fill("E12", "PROMO_PCT", "OP-E1.3", cat="Potongan harga kepada pengiklan di luar rebate pemilik media")
A.fill("E12", "HARGA", "OP-E2.2", cat="Nilai media per slot menurut tarif acuan sebelum potongan")
A.fill("E12", "VOL_JUAL", "OP-E4.1", cat="Slot atau tayang terpesan per kanal media")
A.fill("E12", "HARI_MUKA", "OP-E1.5", fr="F13")
A.fill("E12", "PORSI_KREDIT", "OP-E6.2", fr="F9", cat="Hanya nilai yang ditagihkan menjadi dasar piutang usaha; syarat bayar mengikuti lapis umum")
A.fill("E12", "TAKE_RATE", "OP-E2.4", ue="com", cat="Komisi agensi atas belanja media peran agen")
A.fill("E12", "INSENTIF_PCT", "OP-E7.4", ue="reb", fr="F3", cat="Rebate dan insentif dari pemilik media atas belanja")
A.fill("E12", "LAYANAN_UNIT", "OP-E5.3", ue="perf", fr="F4", cat="Fee kinerja per satuan hasil terukur di atas target; kanal digital dan performa")
A.fill("E12", "REFUND_PCT", "OP-E4.4", cat="Porsi nilai media yang kurang tayang dan dikembalikan kepada pengiklan")
A.fill("E12", "PORSI_KOMISI_BALIK", "OP-E4.4")
A.fill("E12", "HARI_REFUND", "OP-E4.4", fr="F11", cat="Hari menunggu kredit makegood atau refund dari pemilik media")
A.fill("E12", "SELISIH_PCT", "OP-E7.1", cat="Selisih tagihan pemilik media terhadap insertion order")
A.fill("E12", "HARI_UTANG_PEMASOK", "OP-E7.3", fr="F10")
A.fill("E12", "HARI_TITIP", "OP-E7.3", fr="F10")
A.fill("E12", "HARI_UTANG_BIAYA", "OP-E7.3", fr="F10")
A.fill("E12", "PORSI_BERSAMA", "OP-E3.1")
A.fill("E12", "TIKET_TERBIT_AKTUAL", "OP-E4.5", src="Laporan tayang dan bukti tayang pemilik media", cat="Slot terpesan menurut sistem penempatan media")
A.fill("E12", "TIKET_SETEL_AKTUAL", "OP-E7.1", src="Faktur pemilik media", cat="Slot yang ditagih pemilik media")

# --- engine jam orang: fee kreatif
for k in ("PORSI_PERAN", "HC_HARIAN_R", "JAM_SHIFT", "HARI_ABSEN", "JAM_LEMBUR"): A.fill("E8", k, "OP-E3.1")
A.fill("E8", "JAM_UNIT", "OP-E3.1", ue="hrs", cat="Jam tertagih per kampanye menurut peran")
A.fill("E8", "ULANG_PCT", "OP-E3.4", cat="Jam revisi di atas anggaran; tidak ada tambahan tagihan")
A.fill("E8", "QC_PCT", "OP-E3.1")
A.fill("E8", "TUNGGU_PCT", "OP-E3.1")
A.fill("E8", "PERMINTAAN", "OP-E2.1", cat="Kampanye atau retainer yang diminta pengiklan menurut anggaran")
A.fill("E8", "TOLAK_UNIT", "OP-E2.5", cat="Permintaan yang tidak ditampung karena kapasitas atau tidak mencapai persetujuan anggaran")
A.fill("E8", "VOL_TAK_TAGIH", "OP-E3.4", cat="Pekerjaan di luar lingkup yang tidak ditagih (scope creep)")
A.fill("E8", "HARGA", "OP-E1.3", ue="fee", cat="Tarif tertagih menurut billing rate: biaya jam dibagi porsi selain margin")
A.fill("E8", "DISKON_PCT", "OP-E1.3")
A.fill("E8", "POTONGAN_SLA_PCT", "OP-E5.5", cat="Pengurang fee bila hasil di bawah target kinerja kontrak")
A.fill("E8", "HARI_BELUM_TAGIH", "OP-E3.3", ue="wip", fr="F12")
A.fill("E8", "UM_KONTRAK_TERIMA", "OP-E1.5", fr="F13")
A.fill("E8", "SUBKON_UNIT", "OP-E3.2", ue="prod", fr="F6", cat="Biaya produksi pihak ketiga menurut SPK produksi")
A.fill("E8", "HARI_UTANG_GAJI", "OP-E3.1")
for k in ("POOL_PEML_ALAT_DASAR", "POOL_KENDARAAN_DASAR", "POOL_LISENSI_DASAR", "POOL_UTIL_OPS_DASAR", "POOL_ASURANSI_OPS_DASAR", "POOL_PELATIHAN_DASAR", "POOL_PEML_FASILITAS_DASAR"):
    A.fill("E8", k, "OP-E3.1")
A.fill("E8", "POOL_VAR_PCT", "OP-E3.1")
A.fill("E8", "KAP_NORMAL", "OP-E3.1")
A.fill("E8", "PORSI_BERSAMA", "OP-E3.1")
A.fill("E8", "JAM_TERTAGIH_AKTUAL", "OP-E6.1", src="Rekap tagihan fee dan timesheet yang divalidasi manajer akun")

# --- pitch: tenaga pitch dihitung di kelompok penjualan lapis umum (beban usaha, di luar HPP)
A.asm("JAM_PITCH", "Jam tenaga pitch per bulan", "Pitch staff hours per month", "jam", "KUANTITAS", "-", "OP-E1.2", cat="Jam pitch yang tidak tertagih; investasi akun baru")
A.asm("JAM_PER_ORANG_PITCH", "Jam produktif per orang pitch per bulan", "Productive hours per pitch person per month", "jam/orang", "KUANTITAS", "-", "OP-E1.2")
A.calc("HC_PITCH", "Tenaga pitch sebagai headcount kelompok penjualan", "Pitch staff as sales-group headcount", "orang", "KUANTITAS", f"{P}.JAM_PITCH / {P}.JAM_PER_ORANG_PITCH", "OP-E1.2",
       ue="pitch", fr="F8", masuk="L1.9.HC_KHUSUS[k=JUAL]", cat="Biaya pitch dihitung di L1.9 kelompok JUAL sebagai beban usaha, bukan di beban pokok engine")

# --- analisis dan peta FSLI
def tot(c): return f"JUMLAH_c({E12}{c}[c])"
A.calc("PDPT_NETO_TOTAL", "Pendapatan neto seluruh kanal", "Net revenue all channels", "Rp", "MEMO",
       f"{tot('PDPT_NETO')} + JUMLAH_p(JUMLAH_c({E8}PDPT_NETO[p,c]))", "OP-E6.3; OP-E6.4")
A.calc("PDPT_AGENSI_TOTAL", "Pendapatan agensi: fee, komisi, rebate, dan fee kinerja", "Agency revenue: fee, commission, rebate, and performance fee", "Rp", "MEMO",
       f"{tot('KOMISI')} + {tot('INSENTIF')} + {tot('LAYANAN')} + JUMLAH_p(JUMLAH_c({E8}PDPT_NETO[p,c]))", "OP-E6.3; OP-E7.4", ue="rev")
A.calc("FEE_RETAINER_TOTAL", "Fee retainer dan fee proyek", "Retainer and project fees", "Rp", "MEMO", f"JUMLAH_p(JUMLAH_c({E8}PDPT_NETO[p,c]))", "OP-E1.3; OP-E6.3", ue="fee")
A.calc("KOMISI_MEDIA_TOTAL", "Komisi media peran agen", "Media commission, agent role", "Rp", "MEMO", tot("KOMISI"), "OP-E2.4; OP-E6.3", ue="com")
A.calc("PDPT_FEE_KOMISI_TOTAL", "Pendapatan fee dan komisi agensi", "Agency fee and commission revenue", "Rp", "MEMO",
       f"{tot('KOMISI')} + JUMLAH_p(JUMLAH_c({E8}PDPT_NETO[p,c]))", "OP-E6.3", fr="F1")
A.calc("MEDIA_BRUTO_TOTAL", "Penjualan media bruto peran prinsipal", "Gross media sales, principal role", "Rp", "MEMO", tot("PAKET"), "OP-E6.4", fr="F2")
A.calc("REBATE_TOTAL", "Rebate dan insentif dari pemilik media", "Rebates and incentives from media owners", "Rp", "MEMO", tot("INSENTIF"), "OP-E7.4", ue="reb", fr="F3")
A.calc("FEE_KINERJA_TOTAL", "Fee kinerja", "Performance fee", "Rp", "MEMO", tot("LAYANAN"), "OP-E5.3", ue="perf", fr="F4")
A.calc("BIAYA_ORANG_KREATIF", "Gaji dan tunjangan staf kreatif di beban pokok", "Creative staff cost in cost of revenue", "Rp", "MEMO", f"JUMLAH_p({E8}UPAH_PRODUK[p])", "OP-E3.1", ue="staff", fr="F5")
A.calc("JAM_TERTAGIH_TOTAL", "Jam tertagih seluruh peran", "Billable hours all roles", "jam", "KUANTITAS", f"JUMLAH_r({E8}JAM_TERTAGIH[r])", "OP-E3.1; OP-E3.4", ue="hrs")
A.calc("UTILISASI_KREATIF", "Utilisasi jam tertagih terhadap jam tersedia", "Billable utilisation of available hours", "%", "TARIF", f"JUMLAH_r({E8}JAM_TERTAGIH[r]) / JUMLAH_r({E8}JAM_TERSEDIA[r])", "OP-E3.1")
A.calc("BIAYA_PRODUKSI_PIHAK3", "Biaya produksi pihak ketiga", "Third-party production cost", "Rp", "MEMO", f"JUMLAH_p({E8}BIAYA_SUBKON[p])", "OP-E3.2", ue="prod", fr="F6")
A.calc("BIAYA_MEDIA_BRUTO", "Biaya media bila prinsipal", "Media cost when principal", "Rp", "MEMO", tot("HPP_BLOK_RP"), "OP-E4.1; OP-E4.2", ue="media", fr="F7")
A.calc("HPP_TOTAL", "Beban pokok kampanye kedua engine", "Campaign cost of revenue both engines", "Rp", "MEMO", f"{E12}IF_HPP + {E8}IF_HPP", "OP-E3.1; OP-E4.1", ue="cost")
A.calc("LABA_KOTOR_KAMPANYE", "Laba kotor kampanye", "Campaign gross profit", "Rp", "MEMO", f"{P}.PDPT_NETO_TOTAL - {P}.HPP_TOTAL", "OP-E2.4; OP-E7.5", ue="m")
A.calc("PIUTANG_PENGIKLAN", "Piutang usaha pengiklan", "Advertiser trade receivables", "Rp", "MEMO", "JUMLAH_c(L1.14.PIUTANG[c])", "OP-E6.2", fr="F9")
A.calc("UTANG_MEDIA_TOTAL", "Utang kepada pemilik media", "Payables to media owners", "Rp", "MEMO", f"JUMLAH_c({E12}DANA_TITIPAN[c] + {E12}UTANG_PEMASOK[c] + {E12}UTANG_BIAYA[c])", "OP-E4.2; OP-E7.3", fr="F10")
A.calc("KLAIM_MEDIA_TOTAL", "Piutang klaim kurang tayang ke pemilik media", "Under-delivery claims receivable from media owners", "Rp", "MEMO", tot("PIUT_REFUND"), "OP-E4.4", fr="F11")
A.calc("ASET_KONTRAK_TOTAL", "Aset kontrak: pekerjaan kampanye belum ditagih", "Contract assets: campaign work not yet billed", "Rp", "MEMO", f"JUMLAH_c({E8}ASET_BELUM_TAGIH[c])", "OP-E3.3; OP-E6.5", ue="wip", fr="F12")
A.calc("UANG_MUKA_PENGIKLAN", "Uang muka pengiklan belum terpakai", "Advertiser advances not yet used", "Rp", "MEMO", f"JUMLAH_c({E8}PDPT_MUKA[c] + {E12}UM_PELANGGAN[c])", "OP-E1.5; OP-E6.5", fr="F13")
A.calc("SELISIH_MODAL_KERJA_MEDIA", "Selisih modal kerja media: piutang pengiklan dikurangi utang media", "Media working capital gap: advertiser receivables less media payables", "Rp", "MEMO",
       f"{P}.PIUTANG_PENGIKLAN - {P}.UTANG_MEDIA_TOTAL", "OP-E4.2; OP-E7.3", ue="wc")
# --- tie
A.cek("CEK_TAYANG_TERBUKTI", "Cek slot terpesan sama dengan slot tayang terbukti", "Ordered slots equal proven airings", "unit",
      f"JUMLAH_c({E12}TIKET_TERBIT_AKTUAL[c]) - JUMLAH_c({E12}TIKET_SETEL_AKTUAL[c])", "OP-E4.5; OP-E5.1", "T1", "Hanya bulan AKTUAL; selisih adalah media tak tayang yang diklaim ke pemilik media")
A.cek("CEK_UTANG_MEDIA_KONFIRMASI", "Cek utang media sama dengan konfirmasi pemilik media", "Media payables equal media owner confirmations", "Rp",
      f"JUMLAH_c({E12}DANA_TITIPAN[c] + {E12}UTANG_PEMASOK[c] + {E12}UTANG_BIAYA[c]) - JUMLAH_c({E12}KONFIRMASI_PEMASOK_AKTUAL[c])", "OP-E7.3; OP-E7.1", "T2", "Hanya bulan AKTUAL")
A.akt("FAKTUR_MEDIA_BLOK", "Pembelian blok media menurut faktur pemilik media", "Block media purchases per media owner invoices", "ARUS",
      "Persediaan blok kuota (kursi, kamar, paket)", "Persediaan blok kuota", "OP-E7.1", "Faktur pemilik media yang dicocokkan ke insertion order", "Faktur atas blok yang dibeli sendiri, sebelum PPN")
A.cek("CEK_FAKTUR_INSERTION_ORDER", "Cek pembelian blok model sama dengan faktur pemilik media", "Block purchases per model equal media owner invoices", "Rp",
      f"JUMLAH_c({E12}BELI_BLOK_RP[c]) - {P}.FAKTUR_MEDIA_BLOK", "OP-E4.1; OP-E7.1", "T3", "Hanya bulan AKTUAL")
A.cek("CEK_JAM_TIMESHEET_TAGIH", "Cek jam tertagih model sama dengan jam terfaktur", "Billable hours per model equal invoiced hours", "jam",
      f"JUMLAH_r({E8}JAM_TERTAGIH[r]) - JUMLAH_r({E8}JAM_TERTAGIH_AKTUAL[r])", "OP-E3.1; OP-E6.1", "T4", "Hanya bulan AKTUAL; selisih adalah jam tulis-hapus atau retainer")
A.akt("ASET_KONTRAK_GL", "Aset kontrak menurut buku besar", "Contract assets per ledger", "SALDO", "Aset kontrak – pekerjaan jasa belum ditagih", "Aset kontrak – pekerjaan belum ditagih",
      "OP-E3.3", "Buku besar aset kontrak")
A.cek("CEK_ASET_KONTRAK_GL", "Cek aset kontrak model sama dengan buku besar", "Contract assets per model equal ledger", "Rp",
      f"JUMLAH_c({E8}ASET_BELUM_TAGIH[c]) - {P}.ASET_KONTRAK_GL", "OP-E3.3; OP-E6.5", "T5", "Hanya bulan AKTUAL")
A.cek("CEK_PDPT_FEE_KOMISI_GL", "Cek pendapatan fee dan komisi model sama dengan buku besar dan nota komisi", "Fee and commission revenue per model equal ledger and commission notes", "Rp",
      f"JUMLAH_c({E12}KOMISI[c] + {E12}INSENTIF[c]) + JUMLAH_p(JUMLAH_c({E8}PDPT_NETO[p,c])) - JUMLAH_c({E12}KOMISI_NOTA_AKTUAL[c]) - {E8}PDPT_GL", "OP-E6.3; OP-E1.3", "T6", "Hanya bulan AKTUAL")
A.cek("CEK_PORSI_BERSAMA", "Cek porsi biaya bersama kedua engine penuh", "Shared cost shares of both engines sum to full", "Rp",
      f"{P}.PORSI_BERSAMA_E12 + {P}.PORSI_BERSAMA_E8 - L1.0.SATU", "OP-E3.1")
A.cek("CEK_KEPEMILIKAN_KANAL", "Cek kepemilikan kanal: pendapatan kanal engine lain kosong", "Channel ownership: other engine channel revenue empty", "Rp",
      f"{E12}PDPT_NETO[c=retainer kreatif] + {E12}PDPT_NETO[c=fee proyek kampanye] + JUMLAH_p({E8}PDPT_NETO[p,c=media televisi]) + JUMLAH_p({E8}PDPT_NETO[p,c=media digital dan performa]) + JUMLAH_p({E8}PDPT_NETO[p,c=media luar ruang]) + JUMLAH_p({E8}PDPT_NETO[p,c=media cetak dan radio])",
      "OP-E6.3", cat="Harus kosong: pendapatan kanal media hanya di engine perantara, kanal fee kreatif hanya di engine jam orang")
PKG68 = A

# =====================================================================================
# OPS-70 RITEL ONLINE (E1 penjualan langsung, E12 marketplace dan iklan penjual)
# =====================================================================================
B = Paket("OPS-70", {"E1": ("penjualan langsung", "direct sales"), "E12": ("marketplace", "marketplace")})
P = B.P3
KAN70 = "penjualan langsung situs dan aplikasi; penjualan langsung siaran langsung dan homeshop; marketplace barang konsumen; marketplace elektronik dan rumah tangga; iklan penjual"
B.dim("KANAL_E1", "Kanal penjualan langsung dan marketplace – mesin dagang", "Direct sales and marketplace channels – trading engine", "c", E1 + "KANAL", "OP-E3.1",
      KAN70 + "; Milik engine dagang: kanal penjualan langsung; kanal marketplace dan iklan penjual dimiliki engine perantara dan dikosongkan di sini")
B.dim("KANAL_E12", "Kanal penjualan langsung dan marketplace – mesin perantara", "Direct sales and marketplace channels – intermediary engine", "c", E12 + "KANAL", "OP-E1.5",
      KAN70 + "; Milik engine perantara: kanal marketplace dan iklan penjual; kanal penjualan langsung dimiliki engine dagang dan dikosongkan di sini")
B.dim("PERAN_PENDAPATAN", "Peran pengakuan pendapatan – agen atau prinsipal", "Revenue recognition role – agent or principal", "w", E12 + "JENIS_PERAN", "OP-E7.5", "AGEN; PRINSIPAL")
B.dim("POOL_E12", "Pool overhead marketplace – mesin perantara", "Marketplace overhead pools – intermediary engine", "g", E12 + "POOL", "OP-E7.5",
      "upah tidak langsung; gaji staf layanan; penyusutan ruang dan peralatan layanan; sistem reservasi dan distribusi; pusat layanan pelanggan; biaya tetap gerbang pembayaran dan bank; pemeliharaan platform dan konten; asuransi dan jaminan usaha perjalanan; utilitas dan perawatan ruang layanan")
B.dim("AKTIVITAS_E1", "Aktivitas gudang dan pemenuhan pesanan", "Warehouse and fulfilment activities", "s", E1 + "AKTIVITAS", "OP-E4.1", "terima; simpan; ambil dan kemas; muat dan kirim; retur")
B.dim("PRODUK_E1", "Kategori barang dagang langsung", "Direct merchandise categories", "p", E1 + "PRODUK", "OP-E2.1", "barang konsumen cepat laku; elektronik dan rumah tangga; fashion dan perlengkapan")
B.dim("PRINSIPAL_E1", "Pemasok barang dagang", "Merchandise suppliers", "r", E1 + "PRINSIPAL", "OP-E2.2", "pemasok utama; pemasok lokal")
B.dim("POOL_E1", "Pool biaya gudang dan pemenuhan pesanan", "Warehouse and fulfilment cost pools", "g", E1 + "POOL", "OP-E4.1",
      "upah tidak langsung; gaji staf gudang dan toko; penyusutan gudang toko dan armada; listrik gudang dan toko; air dan utilitas gudang; pemeliharaan alat angkut dan rak; pemeliharaan bangunan gudang dan toko; keamanan dan kebersihan; pengendalian mutu tanggal kedaluwarsa dan opname; asuransi persediaan dan gudang")

# --- engine dagang: penjualan langsung
for k, lk in (("LINI", "OP-E4.1"), ("KAP_JAM", "OP-E4.1"), ("JAM_SHIFT", "OP-E4.1"), ("SHIFT", "OP-E4.1"), ("HENTI_PCT", "OP-E4.1"),
              ("BOBOT_MASUK", "OP-E2.3"), ("BOBOT_KELUAR", "OP-E4.2"), ("BOBOT_RETUR", "OP-E5.3"), ("ORANG_PER_LINI", "OP-E4.1"),
              ("JAM_MESIN_UNIT", "OP-E4.1"), ("JAM_ORANG_UNIT", "OP-E4.1"), ("RUANG_UNIT", "OP-E2.1"), ("KAP_RUANG", "OP-E2.1")):
    B.fill("E1", k, lk)
B.fill("E1", "VOL_PESAN", "OP-E3.1", ue="ord", cat="Pesanan penjualan langsung menurut rata-rata aktual dan pola musiman")
B.fill("E1", "PEMENUHAN", "OP-E3.1")
B.fill("E1", "HARGA", "OP-E4.5", ue="dirrev", fr="F1", cat="Harga jual daftar per unit terkirim")
B.fill("E1", "DISKON_PCT", "OP-E3.1")
B.fill("E1", "PROMO_PCT", "OP-E6.4", ue="sub", fr="F4", cat="Voucher dan subsidi ongkir ditanggung platform pada penjualan langsung")
B.fill("E1", "RETUR_PCT", "OP-E5.1", ue="ret", fr="F5")
B.fill("E1", "LAYAK_PCT", "OP-E5.3", fr="F8")
B.fill("E1", "KOMISI_SALURAN_PCT", "OP-E3.3", ue="pay", fr="F12", cat="Biaya gerbang pembayaran penjualan langsung; komisi marketplace tidak dihitung di sini")
for k, lk in (("UKURAN_DROP", "OP-E4.2"), ("PORSI_SENDIRI", "OP-E4.2"), ("DROP_TRIP", "OP-E4.2"), ("KM_TRIP", "OP-E4.2"), ("LITER_KM", "OP-E4.2"),
              ("PERAWATAN_KM", "OP-E4.2"), ("TOL_TRIP", "OP-E4.3"), ("KAP_MUAT", "OP-E4.2")):
    B.fill("E1", k, lk)
B.fill("E1", "HARGA_BBM", "OP-E4.3")
B.fill("E1", "TARIF_ANGKUT", "OP-E4.3", ue="ship", fr="F13", cat="Tarif kurir pihak ketiga per paket menurut zona dan berat")
for k in ("POOL_LISTRIK_DASAR", "POOL_AIR_DASAR", "POOL_PEML_ALAT_DASAR", "POOL_PEML_BANG_DASAR", "POOL_KEAMANAN_DASAR", "POOL_MUTU_DASAR", "POOL_ASURANSI_STOK_DASAR"):
    B.fill("E1", k, "OP-E4.1")
B.fill("E1", "POOL_VAR_PCT", "OP-E4.1")
B.fill("E1", "KAP_NORMAL", "OP-E4.1")
B.fill("E1", "BASIS_UPAH", "OP-E4.1")
B.fill("E1", "TARIF_BORONG", "OP-E4.1")
B.fill("E1", "PORSI_PRINSIPAL", "OP-E2.2")
B.fill("E1", "LEAD_TIME", "OP-E2.1", ue="inv")
B.fill("E1", "SIKLUS_PESAN", "OP-E2.2")
B.fill("E1", "PENGAMAN", "OP-E2.1", ue="inv")
B.fill("E1", "SUSUT_PCT", "OP-E2.5", ue="shr", fr="F7")
B.fill("E1", "HAPUS_PCT", "OP-E2.5", ue="shr", fr="F7")
B.fill("E1", "SELISIH_TERIMA_PCT", "OP-E2.3")
B.fill("E1", "HARGA_LOKAL", "OP-E2.4", cat="Landed cost per unit: harga beli rupiah, bea, ongkos masuk, dan penanganan masuk")
B.fill("E1", "HARGA_USD", "OP-E2.4")
B.fill("E1", "BEA_PCT", "OP-E2.4")
B.fill("E1", "ONGKOS_MASUK", "OP-E2.4")
B.fill("E1", "BIAYA_MASUK_UNIT", "OP-E2.4")
B.fill("E1", "RABAT_BELI_PCT", "OP-E2.2")
B.fill("E1", "KLAIM_RUSAK_PCT", "OP-E5.3")
B.fill("E1", "TOLAK_PCT", "OP-E5.3")
B.fill("E1", "HARI_TAGIH_KLAIM", "OP-E5.3")
B.fill("E1", "UM_PRINSIPAL", "OP-E2.2")
B.fill("E1", "USANG_PCT", "OP-E2.5")
B.fill("E1", "NRV_POTONG_PCT", "OP-E2.5")
B.fill("E1", "PORSI_BERSAMA", "OP-E4.1")

# --- engine perantara: marketplace dan iklan penjual
B.fill("E12", "PERAN", "OP-E7.5", cat="Nilai AGEN untuk marketplace dan PRINSIPAL untuk jasa iklan penjual; penilaian per kategori menentukan bruto atau neto")
B.fill("E12", "PELANGGAN_KONTRAK", "OP-E6.4", cat="Nilai PENGGUNA atau MERCHANT; menentukan apakah voucher dan insentif mengurangi pendapatan atau menjadi beban pemasaran")
B.fill("E12", "HARGA", "OP-E3.1; OP-E1.3", ue="aov", cat="Nilai pesanan rata-rata per pesanan marketplace; per satuan tayang pada kanal iklan penjual")
B.fill("E12", "VOL_JUAL", "OP-E3.1", ue="ord", cat="Pesanan selesai marketplace; satuan tayang pada kanal iklan penjual")
B.fill("E12", "TAKE_RATE", "OP-E1.5", ue="take", cat="Tarif komisi per kategori")
B.fill("E12", "LAYANAN_UNIT", "OP-E7.5", fr="F2", cat="Biaya layanan per pesanan yang ditagihkan kepada penjual")
B.fill("E12", "REFUND_PCT", "OP-E5.4", fr="F5")
B.fill("E12", "PORSI_KOMISI_BALIK", "OP-E5.4", fr="F5")
B.fill("E12", "HARI_REFUND", "OP-E5.4")
B.fill("E12", "PROMO_PCT", "OP-E6.4", fr="F19", cat="Voucher kepada pembeli yang dibiayai platform")
B.fill("E12", "INSENTIF_MITRA_PCT", "OP-E6.1", fr="F4", cat="Subsidi dan insentif kepada penjual menurut anggaran")
B.fill("E12", "POIN_PCT", "OP-E8.1", fr="F15")
B.fill("E12", "TEBUS_POIN_PCT", "OP-E8.3", fr="F15")
B.fill("E12", "HANGUS_POIN_PCT", "OP-E8.4", fr="F15")
B.fill("E12", "DOMPET_PCT", "OP-E8.3", fr="F16")
B.fill("E12", "HARI_DOMPET", "OP-E8.5", fr="F16")
B.fill("E12", "KARTU_PCT", "OP-E3.3", ue="pay", fr="F12")
B.fill("E12", "PORSI_KREDIT", "OP-E3.4", fr="F10", cat="Porsi pembayaran lunas yang masih dalam penyelesaian mitra pembayaran; hanya nilai ditagihkan yang menjadi dasar piutang")
B.fill("E12", "PORSI_PENAMPUNG", "OP-E3.5", fr="F9", cat="Penuh bila dana penjual lewat rekening penampung")
B.fill("E12", "FRAUD_PCT", "OP-E5.2", cat="Sengketa dan chargeback terhadap nilai transaksi")
B.fill("E12", "PUNGUTAN_PCT", "OP-E7.4", fr="F18", cat="Pajak dipungut dari penjual atas nama pihak lain; bukan pendapatan")
B.fill("E12", "HARI_SETOR_PUNGUTAN", "OP-E7.4", fr="F18")
B.fill("E12", "HARI_TITIP", "OP-E7.1", ue="esc", fr="F11", cat="Hari dana penjual tertahan sebelum dicairkan")
B.fill("E12", "HARI_UTANG_PEMASOK", "OP-E7.3", fr="F11")
B.fill("E12", "HARI_MUKA", "OP-E6.2", fr="F17", cat="Hari cakupan saldo iklan penjual yang belum terpakai")
B.fill("E12", "JAM_LAYANAN_UNIT", "OP-E7.2")
B.fill("E12", "PORSI_BERSAMA", "OP-E7.5")

# --- analisis dan peta FSLI
B.calc("PDPT_LANGSUNG_TOTAL", "Pendapatan penjualan langsung setelah diskon", "Direct sales revenue after discounts", "Rp", "MEMO",
       f"JUMLAH_p(JUMLAH_c({E1}PDPT_KOTOR[p,c] - {E1}DISKON[p,c]))", "OP-E4.5", ue="dirrev", fr="F1")
B.calc("PDPT_MARKETPLACE_TOTAL", "Pendapatan marketplace: komisi, biaya layanan, dan iklan", "Marketplace revenue: commission, service fees, and advertising", "Rp", "MEMO",
       tot("PDPT_NETO"), "OP-E7.5; OP-E6.3", ue="mkt")
B.calc("PDPT_KOMISI_LAYANAN", "Pendapatan komisi dan biaya layanan", "Commission and service fee revenue", "Rp", "MEMO",
       f"{tot('KOMISI')} + {tot('LAYANAN')}", "OP-E7.5", fr="F2")
B.calc("PDPT_IKLAN", "Pendapatan iklan penjual", "Seller advertising revenue", "Rp", "MEMO", f"{E12}PAKET[c=iklan penjual]", "OP-E6.3", fr="F3")
B.calc("VOUCHER_SUBSIDI_TOTAL", "Voucher dan subsidi dibiayai platform sebagai pengurang pendapatan", "Platform-funded vouchers and subsidies as revenue reduction", "Rp", "MEMO",
       f"JUMLAH_p(JUMLAH_c({E1}PROMO[p,c])) + {tot('PENGURANG_PROMO')}", "OP-E6.4; OP-E4.3", ue="sub", fr="F4")
B.calc("RETUR_REFUND_TOTAL", "Retur dan refund sebagai pengurang pendapatan", "Returns and refunds as revenue reduction", "Rp", "MEMO",
       f"JUMLAH_p(JUMLAH_c({E1}RETUR[p,c])) + {tot('KOMISI_BATAL')} + {tot('REFUND_PRINS')}", "OP-E5.4", fr="F5")
B.calc("TINGKAT_RETUR", "Tingkat retur terhadap unit terjual", "Return rate to units sold", "%", "TARIF", f"JUMLAH_p({E1}UNIT_RETUR[p]) / JUMLAH_p({E1}VOL_JUAL_P[p])", "OP-E5.1; OP-E5.4", ue="ret")
B.calc("PDPT_NETO_TOTAL", "Pendapatan neto seluruh kanal", "Net revenue all channels", "Rp", "MEMO",
       f"JUMLAH_p(JUMLAH_c({E1}PDPT_NETO[p,c])) + {tot('PDPT_NETO')}", "OP-E4.5; OP-E7.5", ue="rev")
B.calc("HPP_TOTAL", "Harga pokok pendapatan kedua engine", "Cost of revenue both engines", "Rp", "MEMO", f"{E1}IF_HPP + {E12}IF_HPP", "OP-E4.5", ue="hpp")
B.calc("PESANAN_TOTAL", "Pesanan penjualan langsung dan marketplace", "Direct and marketplace orders", "unit", "KUANTITAS", f"JUMLAH_p({E1}VOL_JUAL_P[p]) + {tot('VOL_A')}", "OP-E3.1")
B.calc("LABA_KOTOR_PER_PESANAN", "Laba kotor per pesanan", "Gross profit per order", "Rp/unit", "TARIF", f"({P}.PDPT_NETO_TOTAL - {P}.HPP_TOTAL) / {P}.PESANAN_TOTAL", "OP-E4.5", ue="g")
B.calc("GMV_MARKETPLACE", "Nilai transaksi bruto marketplace", "Marketplace gross merchandise value", "Rp", "MEMO", tot("GTV_A"), "OP-E3.1", ue="gmv")
B.calc("PESANAN_MARKETPLACE", "Pesanan marketplace", "Marketplace orders", "unit", "KUANTITAS", tot("VOL_A"), "OP-E3.1", ue="ord")
B.calc("NILAI_PESANAN_RATA", "Nilai pesanan rata-rata marketplace", "Average marketplace order value", "Rp/unit", "TARIF", f"{P}.GMV_MARKETPLACE / {P}.PESANAN_MARKETPLACE", "OP-E3.1", ue="aov")
B.calc("TAKE_RATE_MARKETPLACE", "Take rate marketplace terhadap nilai transaksi bruto", "Marketplace take rate to gross value", "%", "TARIF", f"{P}.PDPT_KOMISI_LAYANAN / {P}.GMV_MARKETPLACE", "OP-E1.5; OP-E7.5", ue="take")
B.calc("PDPT_IKLAN_PER_TAYANG", "Pendapatan iklan per satuan tayang", "Advertising revenue per impression unit", "Rp/unit", "TARIF", f"{P}.PDPT_IKLAN / {E12}VOL_JUAL_BP[c=iklan penjual]", "OP-E6.3", ue="ads")
B.calc("BIAYA_PEMBELIAN_BARANG", "Beban pokok barang dagang terjual", "Cost of merchandise sold", "Rp", "MEMO", f"JUMLAH_p({E1}HPP_BARANG[p])", "OP-E4.5", ue="cogs", fr="F6")
B.calc("SUSUT_PERSEDIAAN_RP", "Susut, afkir, dan penurunan nilai persediaan", "Shrinkage, write-off, and inventory impairment", "Rp", "MEMO",
       f"JUMLAH_p({E1}SUSUT_RP[p] + {E1}AFKIR[p]) + {E1}PENYISIHAN_BEBAN", "OP-E2.5", fr="F7")
B.calc("SUSUT_PERSEDIAAN_PCT", "Susut persediaan terhadap saldo persediaan", "Shrinkage to inventory balance", "%", "TARIF",
       f"JUMLAH_p({E1}SUSUT_RP[p] + {E1}AFKIR[p]) / JUMLAH_p({E1}SALDO_DAGANG[p])", "OP-E2.5", ue="shr")
B.calc("PERSEDIAAN_TOTAL", "Persediaan barang dagang", "Merchandise inventory", "Rp", "MEMO", f"JUMLAH_p({E1}SALDO_DAGANG[p])", "OP-E2.3; OP-E2.4; OP-E5.3", fr="F8")
B.calc("HARI_PERSEDIAAN", "Hari persediaan", "Inventory days", "hari", "KUANTITAS", f"JUMLAH_p({E1}SALDO_DAGANG[p]) * L1.1.HARI_KAL / JUMLAH_p({E1}HPP_BARANG[p])", "OP-E2.1; OP-E2.5", ue="inv")
B.calc("KAS_DIBATASI_TOTAL", "Kas dibatasi: dana penjual dan dompet di rekening penampung", "Restricted cash: seller funds and wallets in escrow", "Rp", "MEMO", f"{E12}KAS_DIBATASI_TOTAL", "OP-E3.5; OP-E8.5", fr="F9")
B.calc("PIUTANG_MITRA_BAYAR", "Piutang usaha termasuk piutang dari mitra pembayaran", "Trade receivables including payment partner receivables", "Rp", "MEMO", "JUMLAH_c(L1.14.PIUTANG[c])", "OP-E3.4", fr="F10",
       cat="Piutang dari mitra pembayaran dibaca dari piutang usaha lapis umum menurut hari tagih kanal; pos tersendiri belum ada")
B.calc("UTANG_PENJUAL_TOTAL", "Utang kepada penjual: dana tertahan dan belum dicairkan", "Payables to sellers: funds held and not yet disbursed", "Rp", "MEMO",
       f"JUMLAH_c({E12}DANA_TITIPAN[c] + {E12}UTANG_PEMASOK[c])", "OP-E3.4; OP-E7.3", ue="esc", fr="F11")
B.calc("BIAYA_PEMBAYARAN_TOTAL", "Biaya pembayaran kedua engine", "Payment cost both engines", "Rp", "MEMO", f"JUMLAH_c({E1}BIAYA_SALURAN[c]) + {tot('BIAYA_PEMBAYARAN')}", "OP-E3.3", ue="pay", fr="F12")
B.calc("BIAYA_PENGIRIMAN_TOTAL", "Beban pengiriman", "Delivery expense", "Rp", "MEMO", f"JUMLAH_c({E1}BIAYA_KIRIM[c])", "OP-E4.3", ue="ship", fr="F13")
B.calc("PROVISI_RETUR", "Provisi dari lapis umum sebagai pembanding provisi retur", "General-layer provision as proxy for return provision", "Rp", "MEMO", "L1.12.PROVISI", "OP-E5.5", fr="F14",
       cat="Provisi retur belum punya driver sendiri; provisi lapis umum hanya diisi manual")
B.calc("POIN_LOYALITAS_TOTAL", "Kewajiban kontrak poin loyalitas", "Loyalty points contract liability", "Rp", "MEMO", tot("LIAB_POIN"), "OP-E8.2; OP-E8.4", fr="F15")
B.calc("DOMPET_TOTAL", "Saldo dompet pelanggan", "Customer wallet balance", "Rp", "MEMO", tot("LIAB_DOMPET"), "OP-E8.4", fr="F16")
B.calc("SALDO_IKLAN_PENJUAL", "Pendapatan diterima di muka: saldo iklan penjual", "Deferred revenue: seller ad balance", "Rp", "MEMO", f"{E12}UM_PELANGGAN[c=iklan penjual]", "OP-E6.2", fr="F17")
B.calc("PAJAK_DIPUNGUT_TOTAL", "Utang pajak dipungut dari penjual", "Taxes withheld from sellers payable", "Rp", "MEMO", tot("UTANG_PUNGUTAN"), "OP-E7.4", fr="F18")
B.calc("BEBAN_PEMASARAN_TOTAL", "Beban pemasaran: voucher di luar pengurang pendapatan", "Marketing expense: vouchers outside revenue reduction", "Rp", "MEMO", tot("BEBAN_PROMO"), "OP-E6.4", ue="mke", fr="F19")
B.calc("MEMO_DI_LUAR_LABA_KOTOR", "Memo di luar laba kotor: beban penjualan khusus kedua engine", "Memo outside gross profit: engine selling expenses", "Rp", "MEMO",
       f"{E1}IF_BEBAN_JUAL_ENGINE + {E12}IF_BEBAN_JUAL_ENGINE", "OP-E6.4", ue="memo")
# --- tie
B.cek("CEK_KAS_PENAMPUNG", "Cek kas dibatasi sama dengan saldo rekening penampung menurut bank", "Restricted cash equals escrow bank balance", "Rp",
      f"{E12}KAS_DIBATASI_TOTAL - {E12}SALDO_PENAMPUNG_AKTUAL", "OP-E3.5; OP-E8.5", "T1", "Hanya bulan AKTUAL")
B.cek("CEK_DANA_DICAIRKAN", "Cek dana dicairkan sama dengan mutasi keluar rekening bank", "Disbursed funds equal bank outflows", "Rp",
      f"JUMLAH_c({E12}SETOR_TOTAL[c]) - JUMLAH_c({E12}SETOR_BANK_TITIPAN_AKTUAL[c]) - JUMLAH_c({E12}SETOR_BANK_OPERASI_AKTUAL[c])", "OP-E7.3; OP-E7.1", "T2", "Hanya bulan AKTUAL")
B.akt("PIUTANG_MITRA_LAPORAN", "Piutang menurut laporan penyelesaian mitra pembayaran", "Receivables per payment partner settlement report", "SALDO", "Piutang usaha", "Piutang usaha",
      "OP-E3.4", "Laporan penyelesaian mitra pembayaran dan mutasi bank")
B.cek("CEK_PIUTANG_MITRA", "Cek piutang model sama dengan laporan penyelesaian mitra", "Receivables per model equal partner settlement report", "Rp",
      f"JUMLAH_c(L1.14.PIUTANG[c]) - {P}.PIUTANG_MITRA_LAPORAN", "OP-E3.4", "T3", "Hanya bulan AKTUAL")
B.akt("TAGIHAN_KURIR", "Jasa angkut kurir menurut tagihan dan rekonsiliasi kurir", "Courier freight per courier invoices and reconciliation", "ARUS", "Beban penjualan – jasa angkut pihak ketiga", "Beban penjualan – jasa angkut pihak ketiga",
      "OP-E4.3", "Tagihan dan rekonsiliasi kurir")
B.cek("CEK_KURIR", "Cek jasa angkut kurir model sama dengan tagihan kurir", "Courier freight per model equals courier invoices", "Rp",
      f"JUMLAH_c({E1}BIAYA_ANGKUT[c]) - {P}.TAGIHAN_KURIR", "OP-E4.3; OP-E4.2", "T4", "Hanya bulan AKTUAL")
B.cek("CEK_PERSEDIAAN_OPNAME", "Cek persediaan model sama dengan hasil opname dan buku besar", "Inventory per model equals count and ledger", "Rp",
      f"JUMLAH_p({E1}SALDO_DAGANG[p]) - JUMLAH_p({E1}STOK_AKTUAL_GL[p])", "OP-E2.5; OP-E2.3", "T5", "Hanya bulan AKTUAL")
B.cek("CEK_PORSI_BERSAMA", "Cek porsi biaya bersama kedua engine penuh", "Shared cost shares of both engines sum to full", "Rp",
      f"{P}.PORSI_BERSAMA_E1 + {P}.PORSI_BERSAMA_E12 - L1.0.SATU", "OP-E4.1; OP-E7.5")
B.cek("CEK_KEPEMILIKAN_KANAL", "Cek kepemilikan kanal: pendapatan kanal engine lain kosong", "Channel ownership: other engine channel revenue empty", "Rp",
      f"JUMLAH_p({E1}PDPT_NETO[p,c=marketplace barang konsumen]) + JUMLAH_p({E1}PDPT_NETO[p,c=marketplace elektronik dan rumah tangga]) + JUMLAH_p({E1}PDPT_NETO[p,c=iklan penjual]) + {E12}PDPT_NETO[c=penjualan langsung situs dan aplikasi] + {E12}PDPT_NETO[c=penjualan langsung siaran langsung dan homeshop]",
      "OP-E4.5", cat="Harus kosong: penjualan langsung hanya di engine dagang, marketplace dan iklan hanya di engine perantara")
PKG70 = B

# =====================================================================================
# OPS-73 PLATFORM INTERNET (E12 komisi transaksi, dompet, dana mitra; E10 langganan dan iklan mode pemakaian)
# =====================================================================================
C = Paket("OPS-73", {"E12": ("komisi transaksi", "transaction commission"), "E10": ("langganan dan iklan", "subscription and advertising")})
P = C.P3
KAN73 = "komisi transaksi platform; langganan konsumen; iklan tayang"
C.dim("KANAL_E12", "Kanal komisi transaksi, langganan, dan iklan – mesin perantara", "Transaction commission, subscription, and advertising channels – intermediary engine", "c", E12 + "KANAL", "OP-E5.1",
      KAN73 + "; Milik engine perantara: kanal komisi transaksi platform; kanal langganan dan iklan dimiliki engine langganan dan dikosongkan di sini")
C.dim("KANAL_E10", "Kanal komisi transaksi, langganan, dan iklan – mesin langganan", "Transaction commission, subscription, and advertising channels – subscription engine", "c", E10 + "KANAL", "OP-E5.4",
      KAN73 + "; Milik engine langganan: kanal langganan konsumen dan iklan tayang; kanal komisi transaksi dimiliki engine perantara dan dikosongkan di sini")
C.dim("PERAN_PENDAPATAN", "Peran pengakuan pendapatan – agen atau prinsipal", "Revenue recognition role – agent or principal", "w", E12 + "JENIS_PERAN", "OP-E5.2", "AGEN; PRINSIPAL")
C.dim("POOL_E12", "Pool overhead platform – mesin perantara", "Platform overhead pools – intermediary engine", "g", E12 + "POOL", "OP-E4.1",
      "upah tidak langsung; gaji staf layanan; penyusutan ruang dan peralatan layanan; sistem reservasi dan distribusi; pusat layanan pelanggan; biaya tetap gerbang pembayaran dan bank; pemeliharaan platform dan konten; asuransi dan jaminan usaha perjalanan; utilitas dan perawatan ruang layanan")
C.dim("PAKET_E10", "Paket pengguna: langganan bulanan, langganan tahunan, dan pengguna gratis dengan iklan", "User plans: monthly subscription, annual subscription, and free users with advertising", "o", E10 + "PAKET", "OP-E5.4",
      "langganan konsumen bulanan; langganan konsumen tahunan prabayar; pengguna gratis dengan iklan; Milik engine langganan: seluruh pendapatan langganan dan iklan tayang")
C.dim("JENJANG_E10", "Jenjang tarif tayang iklan", "Advertising impression tariff tiers", "t", E10 + "JENJANG", "OP-E5.5", "jenjang tayang dasar; jenjang tayang volume")
C.dim("SEGMEN_E10", "Segmen kapasitas komputasi dan penyimpanan", "Compute and storage capacity segments", "w", E10 + "SEGMEN", "OP-E4.1", "kapasitas komputasi dan penyimpanan")
C.dim("JENIS_BIAYA_E10", "Jenis biaya per pemakaian: hosting, verifikasi, dan moderasi", "Usage-based cost types: hosting, verification, and moderation", "y", E10 + "JENIS_BIAYA", "OP-E4.3",
      "hosting dan cloud; verifikasi akun; moderasi dan keamanan konten")
C.dim("FASE_E10", "Fase kerja teknologi", "Technology work phases", "h", E10 + "FASE", "OP-E1.3", "riset; pengembangan; pemeliharaan")
C.dim("POOL_E10", "Pool overhead platform – mesin langganan", "Platform overhead pools – subscription engine", "g", E10 + "POOL", "OP-E4.1",
      "biaya SDM operasi layanan; upah tidak langsung; gaji staf layanan; penyusutan fasilitas layanan; pusat data dan kolokasi; keamanan siber dan kepatuhan; pemeliharaan platform dan jaringan; asuransi layanan dan tanggung gugat")

# --- engine perantara: komisi transaksi, dompet, dana mitra
C.fill("E12", "PERAN", "OP-E5.2", cat="Nilai AGEN bila platform bukan prinsipal sehingga nilai transaksi tidak menjadi pendapatan; PRINSIPAL hanya bila platform menanggung risiko layanan")
C.fill("E12", "PELANGGAN_KONTRAK", "OP-E2.3", cat="Nilai PENGGUNA atau MERCHANT; menentukan apakah insentif mengurangi pendapatan atau menjadi beban pemasaran")
C.fill("E12", "HARGA", "OP-E5.1", cat="Nilai transaksi rata-rata per transaksi selesai")
C.fill("E12", "VOL_JUAL", "OP-E5.3", cat="Transaksi selesai per kategori")
C.fill("E12", "TAKE_RATE", "OP-E5.1", ue="take", fr="F1", cat="Tarif komisi per kategori transaksi")
C.fill("E12", "REFUND_PCT", "OP-E6.4")
C.fill("E12", "PORSI_KOMISI_BALIK", "OP-E6.4")
C.fill("E12", "PROMO_PCT", "OP-E2.3", ue="inc", fr="F4", cat="Insentif dan promo kepada pengguna akhir")
C.fill("E12", "INSENTIF_MITRA_PCT", "OP-E2.3", ue="inc", fr="F4", cat="Insentif kepada mitra pengemudi, penjual, atau kreator")
C.fill("E12", "DOMPET_PCT", "OP-E6.2", fr="F6")
C.fill("E12", "HARI_DOMPET", "OP-E6.2", fr="F6", cat="Hari rata-rata saldo dompet pengguna mengendap")
C.fill("E12", "KARTU_PCT", "OP-E6.1", ue="pay", fr="F13", cat="Biaya gerbang pembayaran atas pembayaran masuk")
C.fill("E12", "FRAUD_PCT", "OP-E7.3; OP-E7.5", ue="fraud", fr="F14", cat="Kerugian penipuan dan chargeback terhadap nilai transaksi")
C.fill("E12", "PUNGUTAN_PCT", "OP-E6.4", fr="F21", cat="Pajak dipotong dari penghasilan mitra atas nama pihak lain; bukan pendapatan")
C.fill("E12", "HARI_SETOR_PUNGUTAN", "OP-E6.4", fr="F21")
C.fill("E12", "HARI_TITIP", "OP-E6.4", fr="F7")
C.fill("E12", "HARI_UTANG_PEMASOK", "OP-E6.4", fr="F7")
C.fill("E12", "PORSI_PENAMPUNG", "OP-E6.5", fr="F8", cat="Penuh bila dana pengguna dan mitra dipisah di rekening terpisah")
C.fill("E12", "JAM_LAYANAN_UNIT", "OP-E7.2")
C.fill("E12", "PORSI_BERSAMA", "OP-E1.2")

# --- engine langganan dan iklan mode pemakaian
C.fill("E10", "PEL_BARU", "OP-E3.4", cat="Pengguna baru aktif per paket dan kanal; saldo pembuka dari register pengguna")
C.fill("E10", "CHURN_PCT", "OP-E2.4", ue="ret")
C.fill("E10", "PORSI_AKTIF_BARU", "OP-E3.4")
C.fill("E10", "ARPU", "OP-E5.4", ue="sub", fr="F2", cat="Harga paket langganan per pelanggan per bulan")
C.fill("E10", "VOL_PEL", "OP-E5.5", ue="ecpm", fr="F3", cat="Tayang iklan per pengguna per bulan; hanya paket mode pemakaian")
C.fill("E10", "BATAS_BAWAH", "OP-E5.5")
C.fill("E10", "BATAS_ATAS", "OP-E5.5")
C.fill("E10", "TARIF_JENJANG", "OP-E5.5", ue="ecpm", fr="F3", cat="Tarif iklan per satuan tayang menurut jenjang volume")
C.fill("E10", "DISKON_PCT", "OP-E2.3")
C.fill("E10", "MENIT_HENTI", "OP-E4.2", cat="Menit henti layanan per bulan")
C.fill("E10", "MENIT_TARGET", "OP-E4.2")
C.fill("E10", "TARIF_KREDIT", "OP-E4.2")
C.fill("E10", "UMUR_PELANGGAN", "OP-E2.4", cat="Umur pengguna rata-rata sebagai dasar nilai umur pelanggan")
C.fill("E10", "PORSI_PRABAYAR", "OP-E5.4", fr="F5")
C.fill("E10", "HARI_MUKA", "OP-E5.4", fr="F5")
C.fill("E10", "PORSI_KEDALUWARSA", "OP-E5.4", fr="F5")
C.fill("E10", "HARI_BELUM_TAGIH", "OP-E5.4")
C.fill("E10", "JAM_FASE", "OP-E1.3", ue="dev", fr="F17")
C.fill("E10", "JAM_OPERASI", "OP-E1.2")
C.fill("E10", "JAM_PRODUKTIF", "OP-E1.2", ue="rd", fr="F20")
C.fill("E10", "PORSI_KAPITAL", "OP-E1.3", ue="dev", fr="F17")
C.fill("E10", "PORSI_RILIS", "OP-E1.5", fr="F18")
C.fill("E10", "UMUR_MANFAAT", "OP-E1.5", ue="amo", fr="F19")
C.fill("E10", "PAKAI_BIAYA", "OP-E3.2; OP-E4.3; OP-E4.4", cat="Pemakaian per pengguna menurut jenis biaya: hosting dan cloud, verifikasi akun, moderasi dan keamanan konten")
C.fill("E10", "HARGA_BIAYA", "OP-E3.2; OP-E4.3; OP-E4.4", cat="Harga satuan menurut jenis biaya: konsumsi cloud, biaya per verifikasi, biaya per konten ditinjau")
C.fill("E10", "TIKET_PER_PEL", "OP-E7.1", ue="sup")
C.fill("E10", "BIAYA_TIKET", "OP-E7.2", ue="sup", fr="F12")
C.fill("E10", "MUATAN_PEL", "OP-E4.1")
C.fill("E10", "PORSI_SEGMEN", "OP-E4.1")
C.fill("E10", "KAP_JARINGAN", "OP-E4.1")
C.fill("E10", "JAM_ORANG_PLAN", "OP-E4.1")
C.fill("E10", "JAM_MESIN_PLAN", "OP-E4.1")
C.fill("E10", "LUAS_PLAN", "OP-E4.1")
for k in ("POOL_PUSAT_DATA_DASAR", "POOL_KEAMANAN_DASAR", "POOL_PEML_PLATFORM_DASAR", "POOL_ASURANSI_DASAR"): C.fill("E10", k, "OP-E4.1")
C.fill("E10", "POOL_VAR_PCT", "OP-E4.1")
C.fill("E10", "KAP_NORMAL", "OP-E4.1")
C.fill("E10", "PORSI_BERSAMA", "OP-E1.2")
C.fill("E10", "PEL_BILLING", "OP-E5.4", src="Laporan penyelesaian toko aplikasi, gerbang pembayaran, dan sistem langganan", cat="Pelanggan aktif harian rata-rata menurut sistem langganan")

# --- analisis dan peta FSLI
def tot10(c): return f"JUMLAH_o(JUMLAH_c({E10}{c}[o,c]))"
C.calc("PDPT_NETO_TOTAL", "Pendapatan neto seluruh jalur", "Net revenue all lines", "Rp", "MEMO", f"{tot('PDPT_NETO')} + {tot10('PDPT_NETO')}", "OP-E5.6")
C.calc("PDPT_KOMISI_TOTAL", "Pendapatan komisi transaksi", "Transaction commission revenue", "Rp", "MEMO", tot("KOMISI"), "OP-E5.3", fr="F1")
C.calc("TAKE_RATE_TRANSAKSI", "Take rate komisi terhadap nilai transaksi", "Commission take rate to transaction value", "%", "TARIF", f"{tot('KOMISI')} / {tot('GTV_A')}", "OP-E5.1; OP-E5.3", ue="take")
C.calc("PDPT_LANGGANAN_TOTAL", "Pendapatan langganan", "Subscription revenue", "Rp", "MEMO", tot10("PDPT_TETAP"), "OP-E5.4", ue="sub", fr="F2")
C.calc("PDPT_IKLAN_TOTAL", "Pendapatan iklan mode pemakaian", "Usage-mode advertising revenue", "Rp", "MEMO", tot10("PDPT_PAKAI"), "OP-E5.5", fr="F3")
C.calc("PDPT_IKLAN_PER_TAYANG", "Pendapatan iklan per satuan tayang", "Advertising revenue per impression unit", "Rp/unit", "TARIF", f"{tot10('PDPT_PAKAI')} / {tot10('VOL_TERTAGIH')}", "OP-E5.5", ue="ecpm")
C.calc("INSENTIF_TOTAL", "Insentif pengguna dan mitra sebagai pengurang pendapatan", "User and partner incentives as revenue reduction", "Rp", "MEMO", tot("PENGURANG_PROMO"), "OP-E2.3", ue="inc", fr="F4")
C.calc("PENGGUNA_AKTIF", "Pengguna aktif akhir bulan", "Month-end active users", "pelanggan", "KUANTITAS", tot10("PEL_AKHIR"), "OP-E3.4; OP-E3.5", ue="mau")
C.calc("RETENSI_BULANAN", "Retensi bulanan: pengguna bertahan terhadap pengguna awal", "Monthly retention: retained users to opening users", "%", "TARIF",
       f"L1.0.SATU - {tot10('BERHENTI')} / ({tot10('PEL_AKHIR')} - {tot10('PEL_BARU_BP')} + {tot10('BERHENTI')})", "OP-E2.4", ue="ret")
C.calc("SALDO_MUKA_TOTAL", "Pendapatan diterima di muka langganan tahunan", "Deferred revenue on annual subscriptions", "Rp", "MEMO", tot10("SALDO_MUKA"), "OP-E5.4", fr="F5")
C.calc("DOMPET_TOTAL", "Saldo dompet pengguna belum dipakai", "Unused user wallet balance", "Rp", "MEMO", tot("LIAB_DOMPET"), "OP-E6.2", fr="F6")
C.calc("UTANG_MITRA_TOTAL", "Utang kepada mitra: penghasilan belum dicairkan", "Payables to partners: earnings not yet disbursed", "Rp", "MEMO", f"JUMLAH_c({E12}DANA_TITIPAN[c] + {E12}UTANG_PEMASOK[c])", "OP-E6.3; OP-E6.4", fr="F7")
C.calc("DANA_PENGGUNA_MITRA_TOTAL", "Dana titipan pengguna: saldo dompet dan dana mitra belum dicairkan", "User funds held: wallet balance and partner funds not yet disbursed", "Rp", "MEMO",
       f"{P}.DOMPET_TOTAL + {P}.UTANG_MITRA_TOTAL", "OP-E6.2; OP-E6.4", ue="cash")
C.calc("KAS_DIBATASI_TOTAL", "Kas dibatasi di rekening terpisah", "Restricted cash in segregated accounts", "Rp", "MEMO", f"{E12}KAS_DIBATASI_TOTAL", "OP-E6.5", fr="F8")
C.calc("BIAYA_HOSTING", "Beban hosting dan infrastruktur", "Hosting and infrastructure expense", "Rp", "MEMO", f"JUMLAH_o({E10}BIAYA_PAKAI[o,y=hosting dan cloud])", "OP-E4.3", fr="F9")
C.calc("BIAYA_HOSTING_PER_MAU", "Biaya infrastruktur per pengguna aktif", "Infrastructure cost per active user", "Rp/unit", "TARIF", f"{P}.BIAYA_HOSTING / {P}.PENGGUNA_AKTIF", "OP-E4.3", ue="host")
C.calc("BIAYA_VERIFIKASI", "Beban pendapatan verifikasi akun", "Account verification cost of revenue", "Rp", "MEMO", f"JUMLAH_o({E10}BIAYA_PAKAI[o,y=verifikasi akun])", "OP-E3.2", ue="ver", fr="F10")
C.calc("BIAYA_MODERASI", "Beban pendapatan moderasi dan keamanan konten", "Moderation and content safety cost of revenue", "Rp", "MEMO", f"JUMLAH_o({E10}BIAYA_PAKAI[o,y=moderasi dan keamanan konten])", "OP-E4.4", ue="mod", fr="F11")
C.calc("BIAYA_DUKUNGAN_TOTAL", "Beban pendapatan dukungan pelanggan", "Customer support cost of revenue", "Rp", "MEMO", f"JUMLAH_o({E10}BIAYA_DUKUNGAN[o])", "OP-E7.2", ue="sup", fr="F12")
C.calc("BIAYA_PEMBAYARAN_TOTAL", "Beban pendapatan biaya pembayaran", "Payment cost of revenue", "Rp", "MEMO", tot("BIAYA_PEMBAYARAN"), "OP-E6.1", ue="pay", fr="F13")
C.calc("KERUGIAN_FRAUD_TOTAL", "Beban kerugian penipuan", "Fraud loss expense", "Rp", "MEMO", tot("KERUGIAN_FRAUD"), "OP-E7.3", ue="fraud", fr="F14")
C.calc("PROVISI_LAPIS_UMUM", "Provisi lapis umum sebagai pembanding provisi sengketa, klaim, dan denda", "General-layer provision as proxy for dispute, claim, and penalty provisions", "Rp", "MEMO", "L1.12.PROVISI", "OP-E7.4; OP-E8.4", fr="F15; F22",
       cat="Provisi sengketa, klaim, dan denda belum punya driver sendiri; provisi lapis umum hanya diisi manual")
C.calc("BEBAN_PEMASARAN_TOTAL", "Beban pemasaran dan akuisisi pengguna", "Marketing and user acquisition expense", "Rp", "MEMO", f"{E12}IF_BEBAN_JUAL_ENGINE + {E10}IF_BEBAN_JUAL_ENGINE", "OP-E2.1; OP-E2.3", fr="F16")
C.calc("CAC_PER_PENGGUNA", "Biaya akuisisi per pengguna baru", "Acquisition cost per new user", "Rp/unit", "TARIF", f"{P}.BEBAN_PEMASARAN_TOTAL / {tot10('PEL_BARU_BP')}", "OP-E2.1; OP-E2.3", ue="cac")
C.calc("ASET_PL_DEV_TOTAL", "Aset biaya pengembangan dalam proses", "Development cost asset in progress", "Rp", "MEMO", f"{E10}ASET_PL_DEV", "OP-E1.3", ue="dev", fr="F17")
C.calc("ASET_PL_SIAP_TOTAL", "Perangkat lunak siap pakai", "Software ready for use", "Rp", "MEMO", f"{E10}ASET_PL_SIAP", "OP-E1.5", fr="F18")
C.calc("AMORT_PL_TOTAL", "Amortisasi perangkat lunak", "Software amortisation", "Rp", "MEMO", f"{E10}AMORT_PL", "OP-E1.5", ue="amo", fr="F19")
C.calc("RD_BEBAN", "Beban penelitian dan pengembangan", "Research and development expense", "Rp", "MEMO", f"{E10}RD_TOTAL", "OP-E1.2; OP-E1.3", ue="rd", fr="F20")
C.calc("UTANG_PAJAK_TOTAL", "Utang pajak: pajak dipotong dari mitra dan PPN", "Taxes payable: partner withholdings and VAT", "Rp", "MEMO", f"{tot('UTANG_PUNGUTAN')} + L1.13.SALDO_PPN", "OP-E6.4; OP-E8.3", fr="F21")
C.calc("HPP_TOTAL", "Harga pokok pendapatan kedua engine", "Cost of revenue both engines", "Rp", "MEMO", f"{E12}IF_HPP + {E10}IF_HPP", "OP-E4.3", ue="hpp")
C.calc("ARPU_TOTAL", "Pendapatan neto per pengguna aktif", "Net revenue per active user", "Rp/unit", "TARIF", f"{P}.PDPT_NETO_TOTAL / {P}.PENGGUNA_AKTIF", "OP-E5.6", ue="rev")
C.calc("LABA_KOTOR_PER_PENGGUNA", "Laba kotor per pengguna aktif", "Gross profit per active user", "Rp/unit", "TARIF", f"({P}.PDPT_NETO_TOTAL - {P}.HPP_TOTAL) / {P}.PENGGUNA_AKTIF", "OP-E4.5", ue="g")
C.calc("MEMO_DI_LUAR_LABA_KOTOR", "Memo di luar laba kotor: pemasaran dan penelitian", "Memo outside gross profit: marketing and research", "Rp", "MEMO",
       f"{P}.BEBAN_PEMASARAN_TOTAL + {P}.RD_BEBAN", "OP-E2.3; OP-E1.3", ue="memo")
# --- tie
C.akt("TAGIHAN_CLOUD", "Beban hosting menurut tagihan penyedia cloud", "Hosting cost per cloud provider invoice", "ARUS", "Beban pokok langganan – biaya per pemakaian", "Beban pokok – biaya per pemakaian",
      "OP-E4.3", "Tagihan bulanan penyedia cloud")
C.cek("CEK_CLOUD_TAGIHAN", "Cek biaya cloud model sama dengan tagihan penyedia", "Cloud cost per model equals provider invoice", "Rp",
      f"JUMLAH_o({E10}BIAYA_PAKAI[o,y=hosting dan cloud]) - {P}.TAGIHAN_CLOUD", "OP-E4.3", "T1", "Hanya bulan AKTUAL")
C.cek("CEK_DANA_PENGGUNA_BANK", "Cek dana titipan pengguna sama dengan saldo rekening terpisah di bank", "User funds held equal segregated bank balance", "Rp",
      f"JUMLAH_c({E12}DANA_TITIPAN[c] - {E12}PIUT_REFUND[c] + {E12}DANA_JAMAAH[c] + {E12}LIAB_DOMPET[c]) - {E12}SALDO_PENAMPUNG_AKTUAL", "OP-E6.2; OP-E6.5", "T2",
      "Hanya bulan AKTUAL; saldo dompet ikut sisi model karena uangnya di rekening terpisah")
C.cek("CEK_DANA_MITRA_BANK", "Cek dana dicairkan ke mitra sama dengan mutasi keluar rekening bank", "Partner disbursements equal bank outflows", "Rp",
      f"JUMLAH_c({E12}SETOR_TOTAL[c]) - JUMLAH_c({E12}SETOR_BANK_TITIPAN_AKTUAL[c]) - JUMLAH_c({E12}SETOR_BANK_OPERASI_AKTUAL[c])", "OP-E6.4", "T3", "Hanya bulan AKTUAL")
C.akt("PL_DEV_GL", "Perangkat lunak dalam pengembangan menurut buku besar", "Software in development per ledger", "SALDO", "Aset takberwujud – perangkat lunak dalam pengembangan",
      "Aset takberwujud – perangkat lunak dalam pengembangan", "OP-E1.3", "Memo kapitalisasi proyek yang divalidasi dan buku besar aset takberwujud")
C.cek("CEK_ASET_KEMBANG", "Cek aset dikembangkan model sama dengan memo kapitalisasi dan buku besar", "Developed asset per model equals capitalisation memo and ledger", "Rp",
      f"{E10}ASET_PL_DEV - {P}.PL_DEV_GL", "OP-E1.3; OP-E1.5", "T4", "Hanya bulan AKTUAL")
C.cek("CEK_PDPT_LANGGANAN_BILLING", "Cek pendapatan langganan model sama dengan laporan penyelesaian kanal pembayaran", "Subscription revenue per model equals payment channel settlement reports", "Rp",
      f"JUMLAH_o(JUMLAH_c({E10}PDPT_BERULANG[o,c])) - JUMLAH_o(JUMLAH_c({E10}PDPT_BILLING[o,c]))", "OP-E5.4", "T5", "Hanya bulan AKTUAL")
C.cek("CEK_KOMISI_GATEWAY", "Cek komisi model sama dengan laporan penyelesaian gerbang pembayaran", "Commission per model equals gateway settlement reports", "Rp",
      f"JUMLAH_c({E12}KOMISI[c] + {E12}INSENTIF[c]) - JUMLAH_c({E12}KOMISI_NOTA_AKTUAL[c])", "OP-E5.3", "T6", "Hanya bulan AKTUAL")
C.cek("CEK_PORSI_BERSAMA", "Cek porsi biaya bersama kedua engine penuh", "Shared cost shares of both engines sum to full", "Rp",
      f"{P}.PORSI_BERSAMA_E12 + {P}.PORSI_BERSAMA_E10 - L1.0.SATU", "OP-E1.2")
C.cek("CEK_KEPEMILIKAN_KANAL", "Cek kepemilikan kanal: pendapatan kanal engine lain kosong", "Channel ownership: other engine channel revenue empty", "Rp",
      f"{E12}PDPT_NETO[c=langganan konsumen] + {E12}PDPT_NETO[c=iklan tayang] + JUMLAH_o({E10}PDPT_NETO[o,c=komisi transaksi platform])", "OP-E5.3; OP-E5.4",
      cat="Harus kosong: komisi hanya di engine perantara, langganan dan iklan hanya di engine langganan")
PKG73 = C

# =====================================================================================
# TULIS REGISTRY DAN AKUN
# =====================================================================================
for pk in (PKG68, PKG70, PKG73): pk.tulis()
with open(os.path.join(BP, "akun-tambahan-K23.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["kunci", "nama", "lapis", "jenis"]); w.writeheader()
print("akun baru 0")

# =====================================================================================
# PETA LANGKAH
# =====================================================================================
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]

NONKEU = {
 "OPS-68": {
  "OP-E1.1": "Anggaran dan kategori pengiklan adalah data prospek sebelum kontrak; nilainya masuk lewat permintaan fee dan slot terpesan",
  "OP-E2.1": "Anggaran total dan periode kampanye adalah data permintaan; nilainya masuk lewat kampanye diminta di OP-E2.1 hanya sebagai volume permintaan fee",
  "OP-E2.5": "Persetujuan anggaran adalah keputusan pengiklan; dampaknya masuk lewat permintaan ditolak",
  "OP-E3.5": "Tanggal persetujuan hasil kerja adalah data tanggal; dampak uang lewat hari pekerjaan belum ditagih",
  "OP-E4.3": "Tayang, klik, dan jangkauan adalah metrik kinerja kampanye; nilai uangnya lewat tayang terpesan dan fee kinerja",
  "OP-E5.1": "Pembandingan tayang aktual dengan pesanan dicakup cek slot terpesan dan tayang terbukti",
  "OP-E5.2": "Jangkauan dan hasil adalah metrik kinerja; dampak uang lewat fee kinerja",
  "OP-E5.4": "Sisa anggaran adalah pemantauan pengiklan; tidak menggerakkan pendapatan atau beban agensi",
  "OP-E7.2": "Jatuh tempo dan kas tersedia mengikuti hari utang pemasok dan kas lapis umum",
 },
 "OPS-70": {
  "OP-E1.1": "Penjual baru dan biaya akuisisi per penjual adalah data pertumbuhan penjual; dampaknya masuk lewat pesanan dan beban pemasaran lapis umum",
  "OP-E1.2": "Seleksi penjual lolos atau ditolak adalah kegiatan kepatuhan; tidak menggerakkan uang pada templat ini",
  "OP-E1.4": "Listing diblokir adalah moderasi katalog; dampaknya masuk lewat pesanan marketplace",
  "OP-E3.2": "Pesanan ditahan untuk pemeriksaan adalah data operasi; dampaknya masuk lewat sengketa dan chargeback",
  "OP-E4.4": "Pesanan selesai adalah penanda status; unit selesai sudah masuk lewat pesanan terkirim",
  "OP-E6.5": "Realisasi subsidi dan nilai transaksi tambahan dicakup voucher dan subsidi per anggaran",
  "OP-E7.2": "Batch pencairan dan penahanan penjual adalah jadwal operasi; dampak uang lewat hari dana penjual tertahan",
 },
 "OPS-73": {
  "OP-E1.1": "Estimasi jam teknisi per fitur adalah data perencanaan; jam fase diisi langsung per bulan",
  "OP-E1.4": "Jumlah rilis dan insiden pasca-rilis adalah metrik rekayasa; dampak uang lewat pelepasan perangkat lunak siap pakai",
  "OP-E2.2": "Tayang, klik, dan pendaftaran adalah metrik corong akuisisi; dampak uang lewat pengguna baru dan biaya pemasaran",
  "OP-E2.5": "Bulan payback adalah analisis turunan dari biaya akuisisi dan margin; tidak ada isian sendiri",
  "OP-E3.1": "Jumlah pendaftar adalah data corong; pengguna baru aktif diisi langsung",
  "OP-E3.3": "Akun disetujui dan ditolak adalah hasil verifikasi; biaya verifikasi masuk lewat pemakaian biaya per pengguna",
  "OP-E4.5": "Margin kotor adalah hasil turunan dari pendapatan dan beban pokok",
  "OP-E5.2": "Peran agen atau prinsipal adalah penilaian akuntansi per kanal yang tercatat sebagai isian peran",
  "OP-E6.3": "Penghasilan mitra adalah nilai transaksi dikurangi komisi; dihitung engine dari nilai transaksi dan take rate",
  "OP-E7.5": "Biaya risiko sebagai persen transaksi dicakup tingkat penipuan dan sengketa",
  "OP-E8.1": "Jumlah izin adalah data kepatuhan; tidak menggerakkan uang pada templat ini",
  "OP-E8.2": "Permintaan subjek data dan insiden adalah metrik kepatuhan; tidak menggerakkan uang pada templat ini",
  "OP-E8.5": "Jumlah kontinjensi tidak diakui sebagai provisi; tidak dimodelkan",
 },
}
BELUM_MAN = {
 "OPS-68": {},
 "OPS-70": {
  "OP-E5.5": "Provisi retur belum punya driver sendiri: tingkat retur dan jendela retur tidak dikalikan menjadi saldo provisi; baris L3 hanya menunjuk provisi lapis umum",
 },
 "OPS-73": {
  "OP-E7.4": "Provisi sengketa dan klaim belum punya driver sendiri; baris L3 hanya menunjuk provisi lapis umum",
  "OP-E8.4": "Estimasi denda dan sengketa belum punya driver sendiri; baris L3 hanya menunjuk provisi lapis umum",
 },
}

def tulis_peta(pk, kode, nama_asli):
    ASLI = os.path.join(PETA_ASLI, f"PETA-{kode}.asli.csv")
    rin = list(csv.DictReader(open(ASLI, encoding="utf-8"))); kolp = list(rin[0].keys())
    NAMA = {}
    for p in rin:
        if p["bagian_bp"] and p["nama_bagian"]: NAMA.setdefault(p["bagian_bp"], p["nama_bagian"])
    NAMA.setdefault("14", "modal kerja"); NAMA.setdefault("16", "cek dan rekonsiliasi")
    idx = {}
    for r in pk.rows:
        for t in toks(r["langkah"]): idx.setdefault(t, []).append(r)
        for t in toks(r["ue_node"]): idx.setdefault("ue:" + t, []).append(r)
        for t in toks(r["fsli_ref"]): idx.setdefault(t, []).append(r)
    belum = []; nonkeu_terpakai = set()
    for p in rin:
        rs = [x for x in idx.get(p["langkah"], []) if x["tipe"] != "DIMENSI"]
        if p["langkah"] in BELUM_MAN[kode]:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "BELUM"; p["catatan"] = BELUM_MAN[kode][p["langkah"]]; belum.append(p["langkah"])
        elif p["langkah"] in NONKEU[kode] and not rs:
            p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[kode][p["langkah"]]; nonkeu_terpakai.add(p["langkah"])
        elif rs:
            p["baris_bp"] = "; ".join(x["id"] for x in rs); p["status"] = "TERPETAKAN"; p["catatan"] = ""
            bag = [str(x["bagian"]) for x in rs]; b = max(sorted(set(bag)), key=bag.count)
            p["bagian_bp"] = b; p["nama_bagian"] = NAMA.get(b, p["nama_bagian"])
        elif p["langkah"] in NONKEU[kode]:
            p["baris_bp"] = ""; p["status"] = "NONKEUANGAN"; p["catatan"] = NONKEU[kode][p["langkah"]]
        else:
            p["baris_bp"] = ""; p["status"] = "BELUM"; p["catatan"] = "tidak ada baris L3 untuk langkah ini"; belum.append(p["langkah"])
    os.makedirs(PETA_DIR, exist_ok=True)
    with open(os.path.join(PETA_DIR, f"PETA-{kode}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=kolp); w.writeheader(); w.writerows(rin)
    from collections import Counter
    print("PETA", kode, len(rin), dict(Counter(p["status"] for p in rin)), "belum:", belum)

for pk, kode in ((PKG68, "OPS-68"), (PKG70, "OPS-70"), (PKG73, "OPS-73")): tulis_peta(pk, kode, None)
