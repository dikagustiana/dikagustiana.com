"""Tinjauan mandor: rakit+periksa tiap kode, lalu 10 baris L3 acak dibandingkan langkah spec.
Pakai: python3 -I tinjau.py <seed> KODE [KODE ...]"""
import csv, json, random, re, subprocess, sys
A='/home/claude/alat'; K='/home/claude/kerja'
seed=int(sys.argv[1]); kodes=sys.argv[2:]
spec=json.load(open(f'{K}/spec56.json'))
for kd in kodes:
    subprocess.run([sys.executable,'-I',f'{A}/rakit_paket.py',f'{K}/bp','/home/claude/alat/data/list56.json',kd,f'{K}/paket/{kd}'],capture_output=True)
    r=subprocess.run([sys.executable,'-I',f'{A}/periksa_bp.py',f'{K}/paket/{kd}',f'{K}/spec56.json',f'{A}/scan.json',f'{A}/larangan.txt'],capture_output=True,text=True)
    print('==',kd,[l for l in r.stdout.splitlines() if l.startswith(('HASIL','GAGAL'))][:6])
rows=[]
for kd in kodes:
    key=[k for k in spec if k.startswith(kd+'-')][0]; pg={p['pid']:p for p in spec[key]['pages']}
    for x in csv.DictReader(open(f'{K}/bp/registry-L3-{kd}.csv')):
        m=re.search(r'((?:PR|OP)-E\d+)\.(\d+)',x['langkah'])
        if m and m.group(1) in pg:
            st=[s for s in pg[m.group(1)]['steps'] if isinstance(s,dict) and s.get('n')==int(m.group(2))]
            if st: rows.append((kd,x,st[0]))
random.seed(seed)
for kd,x,st in random.sample(rows,min(10,len(rows))):
    print(f"\n{x['id']} [{x['langkah']}] {x['label_id']} | {x['satuan']} | {x['tipe']} | masuk_ke={x['masuk_ke']}\n   spec: {(st.get('text') or '')[:100]}\n   data: {str(st.get('data') or '')[:80]} | ue: {str(st.get('ue') or '')[:80]}")
