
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
