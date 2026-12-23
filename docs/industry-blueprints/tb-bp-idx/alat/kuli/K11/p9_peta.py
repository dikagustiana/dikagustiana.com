NAMA_BAGIAN={2:"kapasitas",3:"harga dan pendapatan",4:"biaya dan pool",5:"bahan dan pemakaian",6:"hasil, reject, dan susut",9:"SDM dan upah",11:"aset tetap",14:"modal kerja",15:"laporan",16:"cek dan rekonsiliasi"}
PETA="/home/claude/kerja/peta"
PEMETAAN={"OPS-44":"OPS-44-mining-services","PRD-47":"PRD-47-precast-and-ready-mix","OPS-49":"OPS-49-hospitals-and-clinics"}
EKSTRA={}
NONKEU={}   # (kode, langkah) -> alasan
BELUM={}    # (kode, langkah) -> alasan
exec(open("/home/claude/alat/kuli/K11/p9_status.py").read()) if os.path.exists("/home/claude/alat/kuli/K11/p9_status.py") else None
def tulis_peta():
    from collections import Counter
    for kode in PEMETAAN:
        l3=ROWS[f"L3-{kode}"]
        fn=os.path.join(PETA,f"PETA-{kode}.csv")
        rd=list(csv.DictReader(open(fn,encoding="utf-8"))); kol=list(rd[0].keys())
        for r in rd:
            lk=r["langkah"]; baris=[]
            for x in l3:
                toks=[t.strip() for t in x["langkah"].split(";")]
                if lk.startswith("ue:"): ok=lk[3:] in [t.strip() for t in x["ue_node"].split(";")]
                elif re.fullmatch(r"F\d+",lk): ok=lk in [t.strip() for t in x["fsli_ref"].split(";")]
                else: ok=lk in toks
                if ok and x["tipe"]!="DIMENSI": baris.append(x)
            ids=[x["id"] for x in baris]+EKSTRA.get((kode,lk),[])
            if ids:
                r["baris_bp"]="; ".join(ids); r["status"]="TERPETAKAN"; r["catatan"]=""
                bg=[x["bagian"] for x in baris if x["bagian"] in NAMA_BAGIAN]
                if r["halaman"]=="FSLI": r["bagian_bp"]=15; r["nama_bagian"]=NAMA_BAGIAN[15]
                elif bg: r["bagian_bp"]=bg[0]; r["nama_bagian"]=NAMA_BAGIAN[bg[0]]
            elif (kode,lk) in NONKEU:
                r["baris_bp"]=""; r["status"]="NONKEUANGAN"; r["catatan"]=NONKEU[(kode,lk)]
            else:
                r["baris_bp"]=""; r["status"]="BELUM"; r["catatan"]=BELUM.get((kode,lk),"Belum ada baris BP untuk langkah ini")
        with open(fn,"w",newline="",encoding="utf-8") as fh:
            w=csv.DictWriter(fh,fieldnames=kol); w.writeheader(); w.writerows(rd)
        print("PETA",kode,dict(Counter(r["status"] for r in rd)))
        for r in rd:
            if r["status"]!="TERPETAKAN": print("   ",r["langkah"],r["status"],"|",r["data"][:60],"|",r["ue"][:50].replace("\n"," "),"|",r["fsli_flowchart"][:40])
