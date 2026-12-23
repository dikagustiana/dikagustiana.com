
# ======================= pembantu lapis 3 =======================
T3 = None; F = None; KODE = None
LEWAT = {}   # kunci PETA -> (baris, status, catatan) manual per kode
def mulai(kode):
    global T3, F, KODE
    KODE = kode; F = "L3." + kode.replace("-", ""); T3 = "L3-" + kode
    LEWAT[kode] = {}
def sub(t):
    return t.replace("@", E + ".").replace("$", F + ".")
def d_(key, lid, len_, dim, eng, lk, members, bag=3):
    R(T3, f"{F}.{key}", bag, lid, len_, "daftar", "DIMENSI", "TEKS", dim=dim, masuk=f"{E}.{eng}", langkah=lk, cat=members)
def x_(key, lid, len_, sat, dim, masuk, lk, ue="", fref="", src="", ars="TARIF", bag=5, cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "ASUMSI", ars, dim=dim, masuk=sub(masuk), ue=ue, fref=fref, langkah=lk, src=src, cat=cat)
def q_(key, lid, len_, sat, rumus, dim, lk, masuk="", ue="", fref="", ars="TARIF", bag=6, fsli="", cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "RUMUS", ars, sub(rumus), dim=dim, masuk=sub(masuk), ue=ue, fref=fref, langkah=lk, fsli=fsli, cat=cat)
def a_(key, lid, len_, sat, dim, lk, src, ars="KUANTITAS", bag=6, ue="", fref="", cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "AKTUAL", ars, dim=dim, langkah=lk, src=src, ue=ue, fref=fref, cat=cat)
def c_(key, lid, len_, sat, rumus, dim, tie, lk, bag=16, cat=""):
    R(T3, f"{F}.{key}", bag, lid, len_, sat, "CEK", "MEMO", sub(rumus), dim=dim, tie=tie, langkah=lk, cat=cat)
def f_(k, fsli, rumus, lk, cat="", bag=15, en=""):
    R(T3, f"{F}.FSLI_{k}", bag, "Peta FSLI: " + fsli, "FSLI map: " + (en or fsli), "Rp", "RUMUS", "SUBTOTAL", sub(rumus), langkah=lk, fsli=fsli, fref=(f"F{k}" if isinstance(k, int) else ""), cat=cat)

# rumus baku untuk peta FSLI
P_PDPT = "JUMLAH_c(JUMLAH_p(@PDPT_NETO[p,c]))"
P_BAHAN_BS = "JUMLAH_m(@SALDO_BAHAN[m])"
P_WIP = "JUMLAH_p(@SALDO_WIP[p])"
P_JADI = "JUMLAH_p(@SALDO_JADI[p])"
P_IKT_BS = "JUMLAH_b(@SALDO_IKUTAN[b])"
P_BHN = "JUMLAH_p(JUMLAH_m(@BIAYA_BAHAN[p,m]))"
P_UPAH = "JUMLAH_p(@UPAH_PRODUK[p])"
P_OVH = "JUMLAH_p(@OVH_PRODUK[p]) + JUMLAH_p(@ENERGI[p])"
P_ENERGI = "JUMLAH_p(@ENERGI[p])"
P_AFKIR = "JUMLAH_p(@AFKIR[p])"
P_IKT_PL = "JUMLAH_b(@PDPT_IKUTAN[b])"
P_UTANG = "L1.14.UTANG_BAHAN"

# peta kunci PETA
def lewat(key, baris, status, cat):
    LEWAT[KODE][key] = (baris, status, cat)

# CEK identitas engine yang dipakai ulang
TIE_PINDAH = "JUMLAH_p(@BIAYA_SELESAI[p]) - JUMLAH_p(@BIAYA_PROD[p]) + JUMLAH_p(@SALDO_WIP[p]) - AWAL(JUMLAH_p(@SALDO_WIP[p])) + JUMLAH_p(@VARIANS_P[p])"
TIE_PERS = "AWAL(JUMLAH_p(@SALDO_JADI[p])) + JUMLAH_p(@BIAYA_SELESAI[p]) - JUMLAH_p(@SALDO_JADI[p]) - JUMLAH_p(@HPP[p]) - JUMLAH_p(@AFKIR[p])"

TIE_BIAYA = "JUMLAH_p(@BIAYA_PROD[p]) - JUMLAH_p(JUMLAH_m(@BIAYA_BAHAN[p,m]) + @UPAH_PRODUK[p] + @ENERGI[p] + @OVH_PRODUK[p] - @KREDIT_IKUTAN[p])"

def ue_std(m, fak="", per="unit", ket=""):
    """simpul unit economics baku; m: peran -> (node, langkah, fref); fak mengalikan baris Rp per unit (mis. ke per pak)"""
    def g(r):
        return m.get(r, ("", "", ""))
    def fx(r):
        return f"({r}) {fak}" if fak else r
    P = per
    if "harga" in m:
        n, lk, fr = g("harga"); q_("HARGA_JUAL", f"Harga jual bersih per {P}", f"Net selling price per {P}", f"Rp/{P}", fx("@HARGA_NETO[p]"), "p", lk, ue=n, fref=fr)
    if "biaya" in m:
        n, lk, fr = g("biaya"); q_("BIAYA_UNIT", f"Biaya per {P} barang jadi", f"Cost per finished {P}", f"Rp/{P}", fx("@HPP_UNIT[p]"), "p", lk, ue=n, fref=fr)
    if "margin" in m:
        n, lk, fr = g("margin"); q_("MARGIN_UNIT", f"Margin kotor per {P}", f"Gross margin per {P}", f"Rp/{P}", "$HARGA_JUAL[p] - $BIAYA_UNIT[p]", "p", lk, ue=n, fref=fr)
    if "bahan" in m:
        n, lk, fr = g("bahan"); q_("BAHAN_UNIT", f"Biaya bahan per {P} barang jadi", f"Material cost per finished {P}", f"Rp/{P}", fx("JUMLAH_m(@BIAYA_BAHAN[p,m]) / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "rend" in m:
        n, lk, fr = g("rend"); q_("REND_KUM", "Rendemen kumulatif", "Cumulative yield", "%", "@VOL_PROD[p] / @INPUT_UNIT[p]", "p", lk, ue=n, fref=fr)
    if "energi" in m:
        n, lk, fr = g("energi"); q_("ENERGI_UNIT_RP", f"Biaya energi per {P} barang jadi", f"Energy cost per finished {P}", f"Rp/{P}", fx("@ENERGI[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "upah" in m:
        n, lk, fr = g("upah"); q_("UPAH_UNIT", f"Upah langsung per {P} barang jadi", f"Direct labour per finished {P}", f"Rp/{P}", fx("@UPAH_PRODUK[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "ovh" in m:
        n, lk, fr = g("ovh"); q_("OVH_UNIT", f"Overhead per {P} barang jadi", f"Overhead per finished {P}", f"Rp/{P}", fx("@OVH_PRODUK[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)
    if "util" in m:
        n, lk, fr = g("util"); q_("UTIL_PENENTU", "Utilisasi tahap penentu", "Bottleneck stage utilisation", "%", "@UTIL_PENENTU", "-", lk, ue=n, fref=fr)
    if "kredit" in m:
        n, lk, fr = g("kredit"); q_("KREDIT_UNIT", f"Kredit produk ikutan per {P} barang jadi", f"By-product credit per finished {P}", f"Rp/{P}", fx("@KREDIT_IKUTAN[p] / @VOL_PROD[p]"), "p", lk, ue=n, fref=fr)

