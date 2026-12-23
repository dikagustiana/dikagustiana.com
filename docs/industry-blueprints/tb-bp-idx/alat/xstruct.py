import sys,openpyxl,re,collections
wb=openpyxl.load_workbook(sys.argv[1],data_only=False)
for ws in wb.worksheets:
    nf=nn=nt=0; fs=collections.Counter()
    for row in ws.iter_rows():
        for c in row:
            v=c.value
            if v is None: continue
            if isinstance(v,str) and v.startswith('='):
                nf+=1; fs[re.sub(r'\$?[A-Z]{1,3}\$?\d+','R',v)[:70]]+=1
            elif isinstance(v,(int,float)): nn+=1
            else: nt+=1
    print(f"\n### {ws.title} | {ws.dimensions} | rumus={nf} angka={nn} teks={nt}")
    # header-ish: first 8 rows, text cells
    for r in ws.iter_rows(min_row=1,max_row=8):
        t=[str(c.value)[:18] for c in r if isinstance(c.value,str) and not c.value.startswith('=')]
        if t: print('  H:',' | '.join(t[:14]))
    labs=[]
    for r in ws.iter_rows(min_row=1,max_row=ws.max_row,max_col=4):
        t=[str(c.value)[:40] for c in r if isinstance(c.value,str) and not c.value.startswith('=')]
        if t: labs.append(' / '.join(t))
    print('  baris berlabel:',len(labs))
    for l in labs[:int(sys.argv[2])]: print('   ·',l)
    print('  pola rumus teratas:',[k for k,_ in fs.most_common(5)])
