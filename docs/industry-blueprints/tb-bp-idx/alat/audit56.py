import json,csv,sys,re
def nodes(x):
    if isinstance(x,dict):
        if x.get('_t')=='N': yield x
        for v in x.values(): yield from nodes(v)
    elif isinstance(x,list):
        for v in x: yield from nodes(v)
def pname(p):
    return p.get('name') or (p.get('args') or ['',''])[1] if isinstance(p,dict) else ''

spec=json.load(open(sys.argv[1])); L={x['file']:x for x in json.load(open(sys.argv[2]))}
KAP=re.compile(r'kapasitas|utilisasi|jam|okupansi|armada|shift',re.I)
BIA=re.compile(r'biaya|konversi|cogs|overhead|upah',re.I)
out=[]
for k,s in spec.items():
    pages=[p for p in s['pages'] if isinstance(p,dict)]
    steps=[st for p in pages for st in (p.get('steps') or []) if isinstance(st,dict) and st.get('_t')!='D']
    n=len(steps) or 1
    out.append(dict(file=k,engine=L[k]['engine'],status_list56=L[k]['status'],halaman_ops=len(pages),langkah=len(steps),
        pct_data=round(100*sum(bool(st.get('data')) for st in steps)/n),pct_ue=round(100*sum(bool(st.get('ue')) for st in steps)/n),
        pct_fsli=round(100*sum(bool(st.get('fsli')) for st in steps)/n),ue_node=len(list(nodes(s.get('ue_tree')))),halaman_helper=sum(1 for p in pages if '_call' in p),
        fsli_baris=len(s['fsli_map'].get('rows',[])) if isinstance(s.get('fsli_map'),dict) and isinstance(s['fsli_map'].get('rows'),list) else 0,
        halaman_kapasitas='ya' if any(KAP.search(str(pname(p))) for p in pages) else 'tidak',
        halaman_biaya='ya' if any(BIA.search(str(pname(p))) for p in pages) else 'tidak'))
w=csv.DictWriter(open(sys.argv[3],'w',newline=''),fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
import statistics as st
for c in ['halaman_ops','langkah','pct_data','pct_ue','pct_fsli','ue_node','fsli_baris']:
    v=[o[c] for o in out]; print(c,'min',min(v),'median',st.median(v),'maks',max(v))
print('tanpa halaman kapasitas:',sum(o['halaman_kapasitas']=='tidak' for o in out),' tanpa halaman biaya:',sum(o['halaman_biaya']=='tidak' for o in out))
