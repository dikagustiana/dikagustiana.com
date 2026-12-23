"""Peta dua arah: langkah flowchart <-> baris BP, untuk semua sub-industri.
Pakai: python3 -I petakan.py <spec56.json> <list56.json> <folder bp> <folder keluaran>
Klasifikasi otomatis berbasis kata kunci; status OTOMATIS berarti wajib ditinjau."""
import csv, json, os, re, sys, glob
from collections import Counter, defaultdict
spec = json.load(open(sys.argv[1], encoding='utf-8'))
L = {x['file']: x for x in json.load(open(sys.argv[2], encoding='utf-8'))}
BP, OUT = sys.argv[3], sys.argv[4]
os.makedirs(OUT, exist_ok=True)
reg = {}
for f in glob.glob(os.path.join(BP, 'registry-*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')): reg[r['id']] = r

# (pola, bagian BP, nama bagian, baris E2 kandidat)
ATURAN = [
 (r'selisih|rekon|cocok|bandingk|vs ', 16, 'cek dan rekonsiliasi', ''),
 (r'harga jual|tarif|daftar harga|ASP|average_selling|harga per|pendapatan|faktur|billing|tagih', 3, 'harga dan pendapatan', 'L2.E2.HARGA'),
 (r'diskon|potongan|rabat|trade|program dagang|insentif', 3, 'potongan dan program dagang', 'L2.E2.DISKON_PCT'),
 (r'retur|klaim|komplain', 3, 'retur dan klaim', 'L2.E2.RETUR_PCT'),
 (r'pesanan|order|volume jual|terjual|kirim|pengiriman|muatan|tonase jual|penjualan', 3, 'volume penjualan', 'L2.E2.VOL_JUAL'),
 (r'kapasitas|utilisasi|jam jalan|jam mesin|OEE|okupansi|waktu henti|downtime|jam henti|jam tersedia|shift|changeover', 2, 'kapasitas', 'L2.E2.JAM_MESIN_UNIT'),
 (r'upah|jam orang|borongan|lembur|absensi|gaji|sopir|awak|analis|tenaga|headcount|operator', 9, 'SDM dan upah', 'L2.E2.JAM_ORANG_UNIT'),
 (r'reject|afkir|susut|rendemen|yield|loss|waste|scrap|mortalitas|kematian|rusak|pecah|cacat', 6, 'hasil, reject, dan susut', 'L2.E2.REJECT_PCT'),
 (r'listrik|gas|CNG|BBM|solar|energi|kWh|uap|boiler|bahan bakar|liter', 6, 'energi', 'L2.E2.ENERGI_UNIT'),
 (r'resep|takaran|pemakaian|pakan|BOM|formula|reagen|bahan baku|bahan|material|kemasan|penolong', 5, 'bahan dan pemakaian', 'L2.E2.RESEP'),
 (r'beli|pembelian|pemasok|prinsipal|landed', 5, 'pembelian', 'L2.E2.HARGA_LOKAL'),
 (r'stok|persediaan|gudang|opname|FEFO|ED\b|kedaluwarsa|umur|WIP|barang dalam proses|stockpile', 6, 'persediaan', 'L2.E2.DIO_JADI'),
 (r'penyusutan|capex|aset|armada|alat berat|unit kendaraan|depresiasi|deplesi', 11, 'aset tetap', ''),
 (r'piutang|termin|uang muka|deposit|retensi|jaminan', 14, 'modal kerja', ''),
 (r'pajak|PPN|PPh|royalti|retribusi|PNBP', 13, 'pajak dan pungutan', ''),
 (r'biaya|beban|overhead|konversi|cogs|margin', 4, 'biaya dan pool', 'L2.E2.POOL_VAR_PCT'),
]
NONKEU = re.compile(r'^(?:[^R]*?)(suhu|°C|RH|kelembapan|menit|tekanan|pH|kadar air|warna|kode|nomor seri|foto|tanda tangan|status)\b', re.I)

def klasifikasi(teks):
    for pola, bag, nama, cand in ATURAN:
        if re.search(pola, teks, re.I): return bag, nama, cand
    return None, '', ''

ringkas = []
for kode, s in sorted(spec.items()):
    eng = L[kode]['engine']; pakai_e2 = 'E2' in eng
    kode3 = kode.split('-')[0] + '-' + kode.split('-')[1]
    l3f = os.path.join(BP, f'registry-L3-{kode3}.csv')
    l3 = list(csv.DictReader(open(l3f, encoding='utf-8'))) if os.path.exists(l3f) else []
    dari_l3 = defaultdict(list)
    for r in l3:
        for tok in re.findall(r'(?:PR|OP)-E\d+\.\d+', r['langkah']): dari_l3[tok].append(r['id'])
    baris = []
    for p in s['pages']:
        pid = p.get('pid') or (p.get('args') or [''])[0]
        nama = p.get('name') or (p.get('args') or ['', ''])[1]
        for st in (p.get('steps') or []):
            if not isinstance(st, dict) or not (st.get('data') or st.get('ue') or st.get('fsli')): continue
            n = st.get('n'); ref = f'{pid}.{n}'
            teks = ' '.join(str(st.get(k) or '') for k in ('data', 'ue', 'fsli', 'text'))
            bag, namabag, cand = klasifikasi(' '.join(str(st.get(k) or '') for k in ('data', 'ue', 'fsli')) or teks)
            if ref in dari_l3:
                status, bp = 'TERPETAKAN', '; '.join(dari_l3[ref])
            elif bag is None and NONKEU.search(str(st.get('data') or '')):
                status, bp = 'NONKEUANGAN', ''
            elif bag is None:
                status, bp = 'BELUM_KELAS', ''
            elif pakai_e2 and cand:
                status, bp = 'OTOMATIS', cand
            else:
                status, bp = 'BELUM_ENGINE', ''
            baris.append(dict(sub_industri=kode, engine=eng, halaman=pid, nama_halaman=nama, langkah=ref,
                              data=str(st.get('data') or '').replace('\n', ' | '), ue=str(st.get('ue') or '').replace('\n', ' | '),
                              fsli_flowchart=str(st.get('fsli') or '').replace('\n', ' | '),
                              bagian_bp=bag or '', nama_bagian=namabag, baris_bp=bp, status=status, catatan=''))
    # simpul ue_tree dan fsli_map juga dipetakan
    def nodes(x):
        if isinstance(x, dict):
            if x.get('_t') == 'N': yield x
            for v in x.values(): yield from nodes(v)
        elif isinstance(x, list):
            for v in x: yield from nodes(v)
    l3ue = defaultdict(list)
    for r in l3:
        for x in r['ue_node'].split(';'):
            if x.strip(): l3ue[x.strip()].append(r['id'])
    for nd in nodes(s.get('ue_tree')):
        bag, namabag, cand = klasifikasi(f"{nd.get('label','')} {nd.get('formula','')}")
        st_ = 'TERPETAKAN' if nd['i'] in l3ue else ('OTOMATIS' if (pakai_e2 and cand) else 'BELUM_ENGINE')
        baris.append(dict(sub_industri=kode, engine=eng, halaman='UE', nama_halaman='Pohon driver', langkah='ue:' + nd['i'],
                          data=str(nd.get('label', '')), ue=str(nd.get('formula') or ''), fsli_flowchart=str(nd.get('fsli') or ''),
                          bagian_bp=bag or '', nama_bagian=namabag, baris_bp='; '.join(l3ue.get(nd['i'], [])) or (cand if st_ == 'OTOMATIS' else ''),
                          status=st_, catatan=''))
    fm = s.get('fsli_map') or {}
    for k, r in enumerate(fm.get('rows', []) if isinstance(fm, dict) else [], 1):
        if isinstance(r, str): r = {'fsli': r}
        elif isinstance(r, list): r = {'fsli': r[0] if r else '', 'driver': r[3] if len(r) > 3 else ''}
        fs = r.get('fsli') or (r.get('args') or [''])[0]
        got = [x['id'] for x in l3 if f'F{k}' in x['fsli_ref'].split(';')]
        baris.append(dict(sub_industri=kode, engine=eng, halaman='FSLI', nama_halaman='Peta FSLI', langkah=f'F{k}',
                          data=str(fs), ue=str(r.get('driver') or ''), fsli_flowchart=str(fs), bagian_bp=15, nama_bagian='laporan',
                          baris_bp='; '.join(got), status='TERPETAKAN' if got else 'BELUM_ENGINE', catatan=''))
    kol = list(baris[0].keys())
    with open(os.path.join(OUT, f'PETA-{kode3}.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(baris)
    c = Counter(b['status'] for b in baris)
    ringkas.append(dict(sub_industri=kode, engine=eng, baris_peta=len(baris), **{k: c.get(k, 0) for k in
                   ['TERPETAKAN', 'OTOMATIS', 'BELUM_ENGINE', 'BELUM_KELAS', 'NONKEUANGAN']}))
# arah balik untuk sub-industri yang punya registry lapis 3
balik = []
for f in glob.glob(os.path.join(BP, 'registry-L3-*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        balik.append(dict(baris_bp=r['id'], label=r['label_id'], tipe=r['tipe'], langkah=r['langkah'], ue_node=r['ue_node'], fsli_ref=r['fsli_ref'], masuk_ke=r['masuk_ke']))
if balik:
    with open(os.path.join(OUT, 'BALIK-L3.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(balik[0].keys())); w.writeheader(); w.writerows(balik)
with open(os.path.join(OUT, 'PETA-56-ringkas.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(ringkas[0].keys())); w.writeheader(); w.writerows(ringkas)
tot = Counter()
for r in ringkas:
    for k in ['TERPETAKAN', 'OTOMATIS', 'BELUM_ENGINE', 'BELUM_KELAS', 'NONKEUANGAN', 'baris_peta']: tot[k] += r[k]
print(len(ringkas), 'sub-industri;', dict(tot))
