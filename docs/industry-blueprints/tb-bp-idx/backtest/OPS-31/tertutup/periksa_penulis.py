import csv,re
D='/home/claude/backtest/OPS-31/'
t=open(D+'KEBIJAKAN.md',encoding='utf-8').read()
di={r['id']:r for r in csv.DictReader(open(D+'DAFTAR-INPUT.csv',encoding='utf-8'))}
ids_input=set()
for ln in t.splitlines():
    if ln.startswith('Input'):
        ids_input|=set(re.findall(r'L[123]\.[A-Za-z0-9_.]*[A-Za-z0-9_]',ln))
tak=[i for i in sorted(ids_input) if i not in di]
print('id di baris Input:',len(ids_input),'| tidak ada di DAFTAR-INPUT:',tak)
semua=set(re.findall(r'L[123]\.[A-Za-z0-9_.]*[A-Za-z0-9_]',t))
eng=[i for i in di if i.startswith(('L2.','L3.'))]
bel=[i for i in eng if i not in semua]
print('input engine+L3 di DAFTAR-INPUT:',len(eng),'| belum disebut:',bel)
belI=[i for i in eng if i not in ids_input]
print('disebut tetapi bukan di baris Input:',belI)
l1=[i for i in di if i.startswith('L1.') and i not in semua]
print('input L1 tidak disebut (info):',l1)
print('sisa penanda:',re.findall(r'SESUAIKAN|DITULIS DI SINI',t))
reg={}
for f in ['paket/registry-L2-E1.csv','paket/registry-L3-OPS-31.csv']:
    for r in csv.DictReader(open(D+f,encoding='utf-8')): reg[r['id']]=r
for r in csv.DictReader(open(D+'tertutup/MUTASI.csv',encoding='utf-8')):
    assert r['lama'] in reg[r['id']]['rumus'],r
print('MUTASI: semua lama ada di rumus')
for r in csv.DictReader(open(D+'POS-RINCI.csv',encoding='utf-8')):
    assert reg[r['id']]['tipe']=='RUMUS'
# rumus mentah tersalin?
print('fungsi rumus di dokumen:',re.findall(r'JUMLAH_|MAKS\(|SUSUN_|PILIH_BASIS|AWAL\(|BERIKUT\(|JIKA\(',t))
