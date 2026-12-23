"""Baca spec Flowchart Factory sebagai AST (tanpa exec). Keluar: JSON."""
import ast,sys,json,os,glob
ALIAS={'pg':'P','page':'P','st':'S','s':'S','step':'S','sy':'A','a':'A','dec':'D','q':'D','node':'N','frow':'R','row':'R'}
POS={'P':['pid','name','varian','tujuan','pemicu','frek','ue_ringkas','start','end','steps','links'],
     'S':['n','lane','actor','text','doc','data','fsli','ue','sistem','auto','nxt'],
     'A':['n','lane','text','data','fsli','ue','sistem','nxt'],
     'D':['n','lane','q','yes','no'],
     'N':['i','label','formula','unit','lever'],'R':['fsli','lk','steps','driver','var']}
def ev(node,env):
    if isinstance(node,ast.Constant): return node.value
    if isinstance(node,ast.List): return [ev(e,env) for e in node.elts]
    if isinstance(node,ast.Tuple): return [ev(e,env) for e in node.elts]
    if isinstance(node,ast.Dict): return {ev(k,env):ev(v,env) for k,v in zip(node.keys,node.values)}
    if isinstance(node,ast.Name): return env.get(node.id,'<'+node.id+'>')
    if isinstance(node,ast.JoinedStr): return ''.join(str(ev(v,env)) if not isinstance(v,ast.FormattedValue) else str(ev(v.value,env)) for v in node.values)
    if isinstance(node,ast.BinOp) and isinstance(node.op,ast.Add):
        a,b=ev(node.left,env),ev(node.right,env)
        try: return a+b
        except Exception: return str(a)+str(b)
    if isinstance(node,ast.Call):
        fn=node.func.id if isinstance(node.func,ast.Name) else ast.unparse(node.func)
        args=[ev(a,env) for a in node.args]; kw={k.arg:ev(k.value,env) for k in node.keywords if k.arg}
        if fn in FUNCS:
            an,dfl,expr=FUNCS[fn]; loc=dict(env); loc.update(dfl); loc.update(dict(zip(an,args))); loc.update(kw)
            return ev(expr,loc)
        if fn=='ue_mfg':
            unit,inti,pn,cn,note=(args+[None]*5)[:5]
            nodes=[{'id':'gm','label':f'Margin kotor per {unit}','formula':'average_selling_price − cogs_per_unit','unit':f'Rp/{unit}','lever':'hasil','fsli':'Laba kotor'},
                   {'id':'asp','parent':'gm','label':'Harga jual rata-rata','formula':'average_selling_price','unit':f'Rp/{unit}','lever':'harga','fsli':'Pendapatan usaha'}]
            nodes+=[dict(n,parent=n.get('parent','asp')) for n in (pn or []) if isinstance(n,dict)]
            nodes+=[{'id':'vol','parent':'gm','label':'Volume jual','formula':'sales_volume','unit':unit,'lever':'volume'},
                    {'id':'cap','parent':'vol','label':'Kapasitas terpakai','formula':'nameplate_capacity × capacity_utilisation','lever':'kapasitas'},
                    {'id':'cogs','parent':'gm','label':f'HPP per {unit}','formula':'cogs_per_unit','unit':f'Rp/{unit}','lever':'biaya','fsli':'Beban pokok penjualan'}]
            nodes+=[dict(n,parent=n.get('parent','cogs')) for n in (cn or []) if isinstance(n,dict)]
            return {'inti':inti,'nodes':nodes,'catatan':note}
        if fn=='dict' and args and isinstance(args[0],dict):
            d=dict(args[0]); d.update(kw); return d
        fn=ALIAS.get(fn,fn)
        if fn in POS:
            d=dict(zip(POS[fn],args)); d.update(kw); d['_t']=fn
            if len(args)>len(POS[fn]): d['_rest']=args[len(POS[fn]):]
            return d
        return {'_call':fn,'args':args,'kw':kw}
    return '<'+type(node).__name__+'>'
out={}
FUNCS={}
for hp in glob.glob(os.path.join(sys.argv[1],'_*.py')):
    for st in ast.parse(open(hp,encoding='utf-8').read()).body:
        if isinstance(st,ast.FunctionDef) and st.name.startswith(('pg_','tie_mfg','fsli_common')) and len(st.body)>=1 and isinstance(st.body[-1],ast.Return):
            a=st.args; names=[x.arg for x in a.args]; dfl={}
            for nm,dv in zip(names[len(names)-len(a.defaults):],a.defaults): dfl[nm]=ev(dv,{})
            FUNCS[st.name]=(names,dfl,st.body[-1].value)
for p in sorted(glob.glob(os.path.join(sys.argv[1],'*.py'))):
    b=os.path.basename(p)
    tree=ast.parse(open(p,encoding='utf-8').read())
    env={}
    for st in tree.body:
        if isinstance(st,ast.Assign) and len(st.targets)==1:
            t=st.targets[0]
            if isinstance(t,ast.Name): env[t.id]=ev(st.value,env)
            elif isinstance(t,ast.Subscript) and isinstance(t.value,ast.Name) and t.value.id=='SPECS':
                out[ev(t.slice,env)]=ev(st.value,env)
    if b.startswith('_'): continue
    sp=env.get('spec') or env.get('S') or env.get('S_')
    if sp: out[b[:-3]]=sp
def tag(x):
    if isinstance(x,dict):
        if 'id' in x and 'label' in x and '_t' not in x: x['_t']='N'; x['i']=x['id']
        for v in x.values(): tag(v)
    elif isinstance(x,list):
        for v in x: tag(v)
for v in out.values():
    if v: tag(v.get('ue_tree'))
    for pg in (v or {}).get('pages',[]):
        if isinstance(pg,dict) and not pg.get('pid') and pg.get('id'): pg['pid']=pg['id']
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(out),'spec')
