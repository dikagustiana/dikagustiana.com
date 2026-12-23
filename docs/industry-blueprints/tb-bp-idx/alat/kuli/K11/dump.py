import json,sys
d=json.load(open('/home/claude/kerja/spec56.json'))
s=d[sys.argv[1]]
print(s['title'])
for p in s['pages']:
    print('##',p['pid'],p['name'])
    for st in p['steps']:
        if st['_t']=='D': print('  ',st['n'],'?',st['q']); continue
        print('  ',st['n'],st['text'][:110].replace('\n',' '),'| D:',(st.get('data') or '')[:70].replace('\n',' '),'| U:',(st.get('ue') or '')[:90].replace('\n',' '),'| F:',(st.get('fsli') or '')[:70].replace('\n',' '))
print('UE_TREE')
print(json.dumps(s['ue_tree'],ensure_ascii=False)[:3500])
print('FSLI_MAP')
fm=s['fsli_map']
for i,r in enumerate(fm['rows'],1): print(' F%d'%i,json.dumps(r,ensure_ascii=False)[:230])
print('TIE',json.dumps(fm.get('tie'),ensure_ascii=False))
