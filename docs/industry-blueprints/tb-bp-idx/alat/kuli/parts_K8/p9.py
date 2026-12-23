
# ======================= keluaran =======================
def tulis(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)

for tab, rows in ROWS.items():
    tulis(os.path.join(BP, f"registry-{tab}.csv"), KOL, rows)
    print(tab, len(rows))
tulis(os.path.join(BP, "akun-tambahan-K8.csv"), ["kunci", "nama", "lapis", "jenis"], list(BARU.values()))
print("akun baru", len(BARU))

# ======================= PETA =======================
NAMA_BAGIAN = {0: "antarmuka", 2: "kapasitas", 3: "volume, harga, dan pendapatan", 4: "biaya dan pool", 5: "bahan dan pemakaian",
               6: "biaya layanan dan margin", 9: "SDM dan upah", 11: "aset tetap", 14: "modal kerja", 15: "laporan", 16: "cek dan rekonsiliasi"}
IDX = {r["id"]: r for rows in ROWS.values() for r in rows}
for _r in csv.DictReader(open(os.path.join(BP, "registry-L1.csv"), encoding="utf-8")):
    IDX.setdefault(_r["id"], _r)
for kode, tab in [("OPS-50", "L3-OPS-50"), ("OPS-52", "L3-OPS-52"), ("OPS-53", "L3-OPS-53"), ("OPS-54", "L3-OPS-54")]:
    ref_rows = {}
    for r in ROWS[tab]:
        for tok in re.findall(r"OP-E\d+\.\d+", r["langkah"]): ref_rows.setdefault(tok, []).append(r["id"])
        for n in [x.strip() for x in r["ue_node"].split(";") if x.strip()]: ref_rows.setdefault("ue:" + n, []).append(r["id"])
        for f in [x.strip() for x in r["fsli_ref"].split(";") if x.strip()]: ref_rows.setdefault(f, []).append(r["id"])
    for (k2, ref), ids in EXTRA.items():
        if k2 == kode: ref_rows.setdefault(ref, []).extend(ids)
    inp = list(csv.DictReader(open(os.path.join(PETA_IN, f"PETA-{kode}.csv"), encoding="utf-8")))
    out = []; hit = {"TERPETAKAN": 0, "NONKEUANGAN": 0, "BELUM": 0}
    for r in inp:
        ref = r["langkah"]
        ids = []
        for i in ref_rows.get(ref, []):
            if i not in IDX: raise SystemExit(f"PETA {kode} {ref}: id tidak ada {i}")
            if i not in ids: ids.append(i)
        if ids:
            r["baris_bp"] = "; ".join(ids); r["status"] = "TERPETAKAN"
            bag = IDX[ids[0]]["bagian"]
            r["bagian_bp"] = str(bag); r["nama_bagian"] = NAMA_BAGIAN.get(int(bag), "lainnya")
            r["catatan"] = CATATAN.get((kode, ref), "")
        elif (kode, ref) in NONKEU:
            r["baris_bp"] = ""; r["status"] = "NONKEUANGAN"; r["bagian_bp"] = ""; r["nama_bagian"] = ""; r["catatan"] = NONKEU[(kode, ref)]
        elif (kode, ref) in BELUM:
            r["baris_bp"] = ""; r["status"] = "BELUM"; r["bagian_bp"] = ""; r["nama_bagian"] = ""; r["catatan"] = BELUM[(kode, ref)]
        else:
            raise SystemExit(f"PETA {kode} {ref}: tidak terpetakan dan tidak ada alasan")
        hit[r["status"]] += 1
        out.append(r)
    tulis(os.path.join(PETA_OUT, f"PETA-{kode}.csv"), list(inp[0].keys()), out)
    print("PETA", kode, hit)
