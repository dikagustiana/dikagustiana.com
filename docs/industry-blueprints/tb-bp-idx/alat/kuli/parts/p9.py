
# ======================= penulisan =======================
INDUSTRI = [(k, v) for k, v in list(globals().items()) if re.fullmatch(r"prd\d\d", k) and callable(v)]
INDUSTRI.sort()
for _, fn in INDUSTRI: fn()

def tulis(path, fieldnames, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames); w.writeheader(); w.writerows(rows)
for tab, rows in ROWS.items():
    tulis(os.path.join(BP, f"registry-{tab}.csv"), KOL, rows)
    print(tab, len(rows), "baris;", sum(1 for r in rows if r["tipe"] == "ASUMSI"), "ASUMSI;", sum(1 for r in rows if r["tipe"] == "CEK"), "CEK")
tulis(os.path.join(BP, "akun-tambahan-K3.csv"), ["kunci", "nama", "lapis", "jenis"], list(BARU.values()))
print("akun baru", len(BARU))

# ---- PETA ----
bagnama = {}
for f in os.listdir(PETA_REF):
    if f.startswith("PETA-PRD-") or f.startswith("PETA-OPS-"):
        for r in csv.DictReader(open(os.path.join(PETA_REF, f), encoding="utf-8")):
            if r["bagian_bp"] and r["nama_bagian"]: bagnama[r["bagian_bp"]] = r["nama_bagian"]
bagnama.update({"15": "laporan", "16": "cek dan rekonsiliasi", "3": "volume, harga, pendapatan", "2": "kapasitas", "4": "pool biaya dan alokasi", "5": "bahan dan pemakaian", "6": "hasil, reject, dan susut", "8": "penjualan", "9": "SDM"})
def toks(s): return [x.strip() for x in s.split(";") if x.strip()]
LAPORAN = {}
for tab, rows in ROWS.items():
    if not tab.startswith("L3-"): continue
    kode = tab[3:]
    pf = os.path.join(PETA_IN, f"PETA-{kode}.csv")
    inp = list(csv.DictReader(open(pf, encoding="utf-8")))
    kol = list(inp[0].keys())
    out = []; hit = {"TERPETAKAN": 0, "NONKEUANGAN": 0, "BELUM": 0}
    for r in inp:
        lk = r["langkah"]
        if lk.startswith("ue:"):
            ids = [x["id"] for x in rows if lk[3:] in toks(x["ue_node"])]
        elif re.fullmatch(r"F\d+", lk):
            ids = [x["id"] for x in rows if lk in toks(x["fsli_ref"])]
        else:
            ids = [x["id"] for x in rows if lk in toks(x["langkah"])]
        ov = LEWAT.get(kode, {}).get(lk)
        cat = ""
        if ov:
            ob, ostat, ocat = ov
            ids = ids + [i for i in toks(ob) if i not in ids]
            cat = ocat
            status = ostat if (ostat != "TERPETAKAN" or ids) else "BELUM"
            if ostat == "TERPETAKAN" and ids: status = "TERPETAKAN"
        else:
            status = "TERPETAKAN" if ids else ("NONKEUANGAN" if r["status"] == "NONKEUANGAN" else "BELUM")
            if not ids and status == "NONKEUANGAN": cat = "langkah mutu atau kontrol tanpa data uang atau kuantitas BP"
            elif not ids: cat = "belum ada baris BP untuk langkah ini"
        r = dict(r); r["baris_bp"] = "; ".join(ids); r["status"] = status; r["catatan"] = cat
        if ids:
            bag = {x["id"]: x["bagian"] for x in rows}.get(ids[0], "")
            if str(bag) in bagnama: r["bagian_bp"] = str(bag); r["nama_bagian"] = bagnama[str(bag)]
        hit[status] = hit.get(status, 0) + 1
        out.append(r)
    tulis(os.path.join(PETA_OUT, f"PETA-{kode}.csv"), kol, out)
    LAPORAN[kode] = hit
    for r in out:
        if r["status"] == "BELUM": print("  PETA BELUM", kode, r["langkah"], "|", r["data"][:40], "|", r["ue"][:40])
print(LAPORAN)
