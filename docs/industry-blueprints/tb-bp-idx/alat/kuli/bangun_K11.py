exec(open('/home/claude/alat/kuli/K11/p0_head.py').read())
for p in ["p1_ops44.py","p2_prd47.py","p3_ops49.py"]:
    exec(open("/home/claude/alat/kuli/K11/"+p).read())
exec(open("/home/claude/alat/kuli/K11/p9_peta.py").read())
def tulis():
    for tab,rows in ROWS.items():
        with open(os.path.join(BP,f"registry-{tab}.csv"),"w",newline="",encoding="utf-8") as fh:
            w=csv.DictWriter(fh,fieldnames=KOL); w.writeheader(); w.writerows(rows)
        print(tab,len(rows))
    with open(os.path.join(BP,"akun-tambahan-K11.csv"),"w",newline="",encoding="utf-8") as fh:
        w=csv.DictWriter(fh,fieldnames=["kunci","nama","lapis","jenis"]); w.writeheader(); w.writerows(BARU.values())
tulis()
tulis_peta()
