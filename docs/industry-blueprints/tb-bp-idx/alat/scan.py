import sys,os,re,zlib,base64,urllib.parse,xml.etree.ElementTree as ET,html,json
root=sys.argv[1]
def pages(p):
    t=ET.parse(p).getroot()
    out=[]
    for d in t.iter('diagram'):
        g=d.find('mxGraphModel')
        if g is None and (d.text or '').strip():
            raw=zlib.decompress(base64.b64decode(d.text),-15)
            g=ET.fromstring(urllib.parse.unquote(raw.decode()))
        out.append((d.get('name'),g))
    return out
def clean(s):
    s=re.sub(r'<br\s*/?>',' ',s or ''); s=re.sub(r'<[^>]+>','',s); return html.unescape(s).strip()
res={}
for dp,_,fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.drawio'): continue
        p=os.path.join(dp,f); r=os.path.relpath(p,root)
        try:
            ps=pages(p)
        except Exception as e:
            res[r]={'err':str(e)}; continue
        info=[]
        for n,g in ps:
            cells=list(g.iter('mxCell'))
            v=[c for c in cells if c.get('vertex')=='1']; e=[c for c in cells if c.get('edge')=='1']
            ids={c.get('id') for c in cells}
            dang=[c.get('id') for c in e if (c.get('source') and c.get('source') not in ids) or (c.get('target') and c.get('target') not in ids)]
            noend=[c.get('id') for c in e if not c.get('source') or not c.get('target')]
            labels=[clean(c.get('value')) for c in v if clean(c.get('value'))]
            info.append(dict(page=n,v=len(v),e=len(e),dangling=len(dang),loose_edges=len(noend),labels=labels))
        res[r]=info
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
for r,i in sorted(res.items()):
    if isinstance(i,dict): print(r,'ERR',i['err']); continue
    print(f"{r} | hal={len(i)} | v={sum(x['v'] for x in i)} e={sum(x['e'] for x in i)} dangling={sum(x['dangling'] for x in i)} lepas={sum(x['loose_edges'] for x in i)} | {[x['page'] for x in i][:6]}")
