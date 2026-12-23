"""Validator paket BP v3 (satu paket = satu sub-industri).
Pakai: python3 -I periksa_bp.py <folder paket> <spec56.json> <scan.json> [larangan.txt]
Keluar 1 bila ada yang gagal. Tidak ada mode longgar."""
import csv, glob, os, re, sys, json
from collections import defaultdict, Counter

FOLDER, SPEC, SCAN = sys.argv[1], sys.argv[2], sys.argv[3]
LARANGAN_F = sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'larangan.txt')
err, info = [], []
def G(m): err.append(m)

KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat","basis_alokasi",
       "masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan","pemilik","jenis_link"]
TIPE = {'ASUMSI','AKTUAL','RUMUS','CEK','DIMENSI','KONSTANTA'}
ARS = {'ARUS','SALDO','SUBTOTAL','TARIF','KUANTITAS','MEMO','TEKS'}
SIFAT = {'','VAR','TETAP','SEMI'}
BASIS = {'','JAM_ORANG','JAM_MESIN','VOL_OUTPUT','LUAS','PENDAPATAN','LANGSUNG'}
BASIS_POOL = {'JAM_ORANG','JAM_MESIN','VOL_OUTPUT','LUAS'}
KONSTANTA_SAH = {'L1.0.NOL','L1.0.SATU','L1.0.BULAN_PER_TAHUN','L1.0.GRAM_PER_KG'}
FUNGSI = {'JUMLAH','MIN','MAKS','AWAL','YTD','SEBELUM_YTD','BERIKUT','JIKA','SAMA','BULAN_KE','BULAN_PERTAMA','KOSONG','HITUNG_KOSONG',
          'BARIS_BP','MIN_BATAS','NILAI_KINI','GARIS_LURUS','INDEKS_KUMULATIF','HARI_DALAM_BULAN','PILIH_BASIS','BULAT_ATAS'}
FUNGSI_DIM = re.compile(r'\b(JUMLAH|MAKS|ARGMAKS|PRODUK_HILIR|PERTAMA|SUSUN)_[a-z]\b')
ENUM = {'AKTUAL','BP','LANGSUNG','TIDAK_LANGSUNG','STAF_PABRIK','JUAL','UMUM','PABRIK','JAM','BORONG','BULANAN',
        'REVOLVER','BERJANGKA','DEBIT','KREDIT',
        'BAGUS','PROSES','MASUK','YA'}  # Fase 6 A-01: basis pakai bahan dan penanda stasiun proses
ID_RE = re.compile(r'\bL[123](?:\.[A-Z0-9_]+)+')
BEBAS_SEMU = ('AWAL(', 'SEBELUM_YTD(', 'BERIKUT(')
KATA_ANGKA = re.compile(r'\b(nol|satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|sebelas|belas|puluh|seratus|ratus|seribu|ribu|sejuta|setengah|seperempat|sepertiga|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|hundred|thousand|half|quarter)\b', re.I)
KATA_TERLARANG = re.compile(r'\b(toleransi|ambang|disetujui|materialitas|batas wajar|approved|tolerance|threshold|materiality)\b', re.I)
REGULASI = re.compile(r'\b(PPh|PSAK)\s?\d+\b')
TERMINAL = {'L1.15.LABA_BERSIH','L1.15.TOTAL_ASET','L1.15.TOTAL_LIAB','L1.15.EKUITAS','L1.15.ARUS_KAS_BERSIH'}
BERHENTI = re.compile(r'^(L1\.15\.|L1\.7\.|L1\.13\.PPH$|L1\.13\.SALDO_LABA$)')
WAJIB_CEK = ['L1.9.CEK_SDM_BERSAMA','L1.15.CEK_NERACA','L1.16.CEK_TB','L1.11.CEK_PENY_TUJUAN','L1.12.CEK_ROU_TUJUAN']

# ---------- muat ----------
files = sorted(glob.glob(os.path.join(FOLDER, 'registry-*.csv')))
names = [os.path.basename(f) for f in files]
for wajib in ('registry-L1.csv', 'registry-L2-IF.csv'):
    if wajib not in names: G(f'berkas {wajib} tidak ada')
eng_files = [n for n in names if re.fullmatch(r'registry-L2-E\d+\.csv', n)]
l3_files = [n for n in names if n.startswith('registry-L3-')]
if not eng_files: G('tidak ada berkas engine registry-L2-E<n>.csv')
if len(l3_files) != 1: G(f'paket harus berisi tepat satu berkas lapis 3, ada {len(l3_files)}')
rows = []
for f in files:
    rd = csv.DictReader(open(f, encoding='utf-8'))
    if rd.fieldnames != KOL: G(f'{os.path.basename(f)}: kolom tidak sesuai skema')
    for r in rd:
        r['_f'] = os.path.basename(f); rows.append({k: (v or '') for k, v in r.items()})
byid = {}
for r in rows:
    if r['id'] in byid: G(f"{r['id']}: id ganda")
    byid[r['id']] = r
akun_f = os.path.join(FOLDER, 'akun-tb-usulan.csv')
JENIS_AKUN = {'TB:' + a['nama']: a['jenis'] for a in csv.DictReader(open(akun_f, encoding='utf-8'))} if os.path.exists(akun_f) else {}
if not JENIS_AKUN: G('akun-tb-usulan.csv tidak ada atau kosong')
if not os.path.exists(LARANGAN_F): G('daftar larangan tidak ditemukan; validator tidak boleh jalan tanpanya')
LARANG = [l.strip() for l in open(LARANGAN_F, encoding='utf-8') if l.strip() and not l.startswith('#')] if os.path.exists(LARANGAN_F) else []
spec = json.load(open(SPEC, encoding='utf-8'))
scan = json.load(open(SCAN, encoding='utf-8'))
DIMS = set('pscmgkdualfnej') | {r['dimensi'] for r in rows if r['tipe'] == 'DIMENSI' and len(r['dimensi']) == 1}

SIKLUS = defaultdict(set)
for f, ps in scan.items():
    if f.startswith('v2/56') or re.search(r'PRD-[A-Z]\d{3}', f): continue
    m = re.search(r'\(([A-Z0-9-]+)\)\.drawio$', f) or re.search(r'v2/([A-Z0-9-]+)\.drawio$', f)
    if m:
        for p in ps[1:]: SIKLUS[m.group(1)].add(p['page'].split(' ')[0])

def strip_selector(s): return re.sub(r'\[[^\]]*\]', '', s)
def refs(text): return set(ID_RE.findall(text or ''))
def hapus_fungsi(t, fns):
    for fn in fns:
        while fn in t:
            i = t.index(fn); d = 0; j = i + len(fn) - 1
            for j in range(i + len(fn) - 1, len(t)):
                if t[j] == '(': d += 1
                elif t[j] == ')':
                    d -= 1
                    if d == 0: break
            t = t[:i] + t[j + 1:]
    return t
def pisah_argumen(t):
    """Pisah isi kurung fungsi menjadi argumen tingkat atas (koma di dalam () dan [] tidak dihitung)."""
    out, d, k0 = [], 0, 0
    for k, ch in enumerate(t):
        if ch in '([': d += 1
        elif ch in ')]': d -= 1
        elif ch == ',' and d == 0: out.append(t[k0:k]); k0 = k + 1
    return out + [t[k0:]]
def buang_penjaga_baku(t):
    """Fase 7 (BP-SKEMA §17): di CEK, penjaga pembagi baku `JIKA(d, a / d, L1.0.NOL)` diganti `(a / d)` sebelum larangan konstanta nol
    diperiksa. Hanya bentuk persis itu: syarat sama dengan pembagi (teks), argumen kedua berakhir dengan ` / d` pada tingkat atas, a tidak
    kosong, dan tidak ada konstanta nol di syarat atau argumen kedua. Konstanta nol lain di CEK tetap ditolak."""
    k = 0
    while True:
        i = t.find('JIKA(', k)
        if i < 0: return t
        d, j = 0, i + 4
        for j in range(i + 4, len(t)):
            if t[j] in '([': d += 1
            elif t[j] in ')]':
                d -= 1
                if d == 0: break
        arg = pisah_argumen(t[i + 5:j])
        if len(arg) == 3 and arg[2].strip() == 'L1.0.NOL':
            syarat, isi = arg[0].strip(), arg[1].strip()
            bagian = pisah_bagi(isi)
            if bagian and bagian[1] == syarat and bagian[0] and 'L1.0.NOL' not in isi:
                t = t[:i] + '(' + isi + ')' + t[j + 1:]; k = i; continue
        k = i + 5
def pisah_bagi(t):
    """(a, d) bila t = `a / d` dengan garis bagi terakhir pada tingkat atas; selain itu None."""
    d, pos = 0, -1
    for k, ch in enumerate(t):
        if ch in '([': d += 1
        elif ch in ')]': d -= 1
        elif ch == '/' and d == 0: pos = k
    if pos < 0 or t[pos - 1:pos + 2] != ' / ': return None
    return t[:pos - 1].strip(), t[pos + 2:].strip()
def anggota(text):
    return {x.strip().lower() for x in re.split(r'[;,]', text) if x.strip()} | {w.lower() for w in re.findall(r'[A-Z_]{3,}', text)}
def anggota_dimensi(dim, file):
    out = set()
    for r in rows:
        if r['tipe'] == 'DIMENSI' and r['dimensi'] == dim and (r['_f'] == file or not r['_f'].startswith('registry-L3')):
            out |= anggota(r['catatan'])
    return out
def cek_selektor(i, f, teks):
    for sel in re.findall(r'\[([^\]]*)\]', teks):
        for part in re.split(r'[,:]', sel):
            part = part.strip()
            if not part: continue
            if '=' in part:
                a, b = [x.strip() for x in part.split('=', 1)]
                if a in DIMS:
                    if b not in DIMS and b.lower() not in anggota_dimensi(a, f) and b not in ENUM: G(f"{i}: anggota '{b}' tidak terdaftar di dimensi {a}")
                elif ID_RE.fullmatch(a):
                    if a not in byid: G(f'{i}: atribut selektor {a} tidak ada')
                    elif b not in DIMS and b.lower() not in anggota(byid[a]['catatan']): G(f"{i}: nilai '{b}' tidak terdaftar di atribut {a}")
                else: G(f'{i}: selektor tidak sah: {part}')
            elif part not in DIMS: G(f'{i}: indeks tidak sah: {part}')

for r in rows:
    i = r['id']; f = r['_f']
    for k in ('id','lapis','bagian','label_id','label_en','satuan','tipe','arus_saldo','dimensi'):
        if not r[k].strip(): G(f'{i}: kolom {k} kosong')
    if r['label_id'].strip().lower() == r['label_en'].strip().lower(): G(f'{i}: label_en sama dengan label_id')
    if r['tipe'] not in TIPE: G(f"{i}: tipe '{r['tipe']}' tidak dikenal")
    if r['arus_saldo'] not in ARS: G(f"{i}: arus_saldo '{r['arus_saldo']}' tidak dikenal")
    if r['sifat'] not in SIFAT: G(f"{i}: sifat '{r['sifat']}' tidak dikenal")
    # metadata pohon driver: jenis hubungan (hanya RUMUS) dan pemilik
    if r['jenis_link'] not in ('', 'DEFINISI', 'ALOKASI', 'PERILAKU'): G(f"{i}: jenis_link '{r['jenis_link']}' tidak dikenal")
    if (r['tipe'] == 'RUMUS') != bool(r['jenis_link']): G(f'{i}: jenis_link wajib untuk RUMUS dan hanya untuk RUMUS')
    if r['tipe'] == 'RUMUS' and 'PILIH_BASIS(' in r['rumus'] and r['jenis_link'] != 'ALOKASI': G(f'{i}: rumus alokasi pool harus berjenis ALOKASI')
    if r['tipe'] == 'ASUMSI' and r['langkah'] and not r['pemilik'].strip(): G(f'{i}: ASUMSI tanpa pemilik')
    if re.search(r'\d', r['pemilik']) or KATA_TERLARANG.search(r['pemilik']): G(f'{i}: angka atau kata terlarang di pemilik')
    if r['basis_alokasi'] not in BASIS: G(f"{i}: basis_alokasi '{r['basis_alokasi']}' tidak dikenal")
    if r['dimensi'] != '-' and not set(r['dimensi'].replace(',', '').replace(' ', '')) <= DIMS: G(f"{i}: dimensi '{r['dimensi']}' tidak dikenal")
    if r['lapis'] != i.split('.')[0][1:]: G(f"{i}: kolom lapis {r['lapis']} tidak sesuai id")
    if i.startswith('L1.') and r['bagian'] != i.split('.')[1]: G(f"{i}: kolom bagian {r['bagian']} tidak sesuai id")
    if r['tipe'] == 'KONSTANTA' and i not in KONSTANTA_SAH: G(f'{i}: konstanta di luar daftar sah')
    pref = {'registry-L1.csv': 'L1.', 'registry-L2-IF.csv': 'L2.IF.'}.get(f) or ('L2.' + f[len('registry-L2-'):-4] + '.' if f.startswith('registry-L2-E') else 'L3.')
    if not i.startswith(pref): G(f'{i}: id tidak sesuai berkas {f}')
    for kol in ('label_id','label_en','satuan','catatan','fsli','akun_penampung','sumber_aktual'):
        t = ID_RE.sub('', re.sub(r'\b(R2C|P2P)\b', '', REGULASI.sub('', r[kol])))
        if re.search(r'\d', t): G(f'{i}: angka di {kol}: {r[kol][:50]}')
        if KATA_TERLARANG.search(r[kol]): G(f'{i}: kata terlarang di {kol}')
        if KATA_ANGKA.search(r[kol]) and not (i in KONSTANTA_SAH and kol in ('label_id','label_en')): G(f'{i}: angka tertulis dengan kata di {kol}')
    rm = r['rumus']
    if r['tipe'] in ('RUMUS','CEK') and not rm.strip(): G(f'{i}: rumus kosong')
    if r['tipe'] in ('ASUMSI','AKTUAL','DIMENSI','KONSTANTA') and rm.strip(): G(f'{i}: tipe {r["tipe"]} tidak boleh berumus')
    if rm:
        if rm.count('(') != rm.count(')') or rm.count('[') != rm.count(']'): G(f'{i}: kurung tidak seimbang')
        if re.search(r'[+*/]\s*[+*/]|[-+*/]\s*$|^\s*[+*/]', strip_selector(rm)): G(f'{i}: operator berderet atau menggantung')
        cek_selektor(i, f, rm)
        t = strip_selector(rm)
        t = ID_RE.sub(' ', t); t = FUNGSI_DIM.sub(' ', t)
        for fn in FUNGSI: t = re.sub(r'\b' + fn + r'\b', ' ', t)
        for en in ENUM: t = re.sub(r'\b' + en + r'\b', ' ', t)
        t = re.sub(r'\b[a-z]\b', ' ', t)
        if re.search(r'[^\s+\-*/(),<>=]', t): G(f"{i}: token bebas di rumus: '{re.sub(r'[\s+*/(),<>=-]+', ' ', t).strip()[:60]}'")
    for ref in refs(rm):
        if ref not in byid: G(f'{i}: rujukan {ref} tidak ada'); continue
        tr = byid[ref]
        if tr['tipe'] == 'DIMENSI' and ref not in ('L1.1.PERIODE','L1.16.MAP_GL'): G(f'{i}: rujukan ke DIMENSI {ref} sebagai nilai')
        if i.startswith('L1.') and not (ref.startswith('L1.') or ref.startswith('L2.IF.')): G(f'{i}: lapis 1 hanya boleh merujuk L1 dan L2.IF ({ref})')
        if i.startswith('L2.IF.') and not re.fullmatch(r'L2\.E\d+\.IF_[A-Z_]+', ref): G(f'{i}: antarmuka hanya boleh menjumlah ekspor engine ({ref})')
        if ref.startswith('L3.') and not i.startswith('L3.'): G(f'{i}: merujuk lapis 3 ({ref})')
        if i.startswith('L2.E') and ref.startswith('L2.E') and ref.split('.')[1] != i.split('.')[1]: G(f'{i}: merujuk engine lain {ref}')
        if i.startswith('L2.E') and ref.startswith('L2.IF.'): G(f'{i}: engine tidak boleh merujuk antarmuka ({ref})')
        for d in re.findall(re.escape(ref) + r'\[([^\]:=]*)', rm):
            idx = [x.strip() for x in d.split(',') if x.strip() and '=' not in x]
            want = [x for x in tr['dimensi'].split(',') if x.strip() and x != '-']
            if idx and set(idx) - set(want): G(f'{i}: indeks {idx} tidak cocok dengan dimensi {ref} ({tr["dimensi"]})')
    nilai = bool(re.match(r'^(rp|rupiah|idr)\b', r['satuan'].strip(), re.I)) and '/' not in r['satuan']
    ak = r['akun_penampung']
    if ak and ak not in JENIS_AKUN: G(f"{i}: akun '{ak}' tidak ada di daftar akun TB usulan")
    if nilai and r['satuan'] not in ('Rp',): G(f"{i}: satuan nilai harus 'Rp'")
    if nilai and r['tipe'] in ('ASUMSI','AKTUAL') and r['arus_saldo'] != 'MEMO' and not ak: G(f'{i}: input Rp tanpa akun penampung')
    if nilai and r['tipe'] == 'RUMUS' and not r['fsli']: G(f'{i}: rumus Rp tanpa fsli')
    if nilai and r['tipe'] == 'RUMUS' and r['arus_saldo'] in ('ARUS','SALDO') and not ak: G(f'{i}: rumus Rp {r["arus_saldo"]} tanpa akun penampung')
    if ak and not nilai: G(f'{i}: akun penampung pada baris bukan nilai Rp')
    if ak in JENIS_AKUN:
        j = JENIS_AKUN[ak]
        if r['arus_saldo'] == 'SALDO' and j not in ('aset','liabilitas','ekuitas','memo'): G(f'{i}: saldo memakai akun berjenis {j}')
        if r['arus_saldo'] == 'ARUS' and r['fsli'].startswith('Beban') and j not in ('beban',): G(f'{i}: FSLI beban memakai akun berjenis {j}')
        if r['arus_saldo'] == 'ARUS' and r['fsli'].startswith('Pendapatan') and j != 'pendapatan': G(f'{i}: FSLI pendapatan memakai akun berjenis {j}')
    if r['arus_saldo'] == 'SALDO' and r['tipe'] == 'RUMUS' and not ('AWAL(' in rm or 'L1.1.HARI_KAL' in rm or any(byid.get(x, {}).get('arus_saldo') == 'SALDO' for x in refs(rm))):
        G(f'{i}: saldo tanpa saldo awal, hari, atau saldo lain')
    if r['tipe'] == 'ASUMSI' and not r['langkah']: G(f'{i}: ASUMSI tanpa langkah flowchart')
    if r['tipe'] == 'AKTUAL' and not r['sumber_aktual']: G(f'{i}: AKTUAL tanpa sumber_aktual')
    if r['tipe'] == 'CEK':
        sisa = hapus_fungsi(buang_penjaga_baku(rm).replace('MIN(L1.0.NOL,', 'MIN('), ())
        if 'L1.0.NOL' in sisa: G(f'{i}: CEK tidak boleh memakai konstanta nol untuk menghapus sisi')
        nonkons = {x for x in refs(rm) if x in byid and byid[x]['tipe'] != 'KONSTANTA'}
        if not (len(nonkons) >= 2 or rm.strip().startswith('HITUNG_KOSONG(')): G(f'{i}: CEK harus membandingkan dua sisi berbeda')
    if r['tie_ref'] and r['tipe'] != 'CEK': G(f'{i}: tie_ref hanya untuk baris CEK')
    if len([x for x in r['ue_node'].split(';') if x.strip()]) > 2: G(f'{i}: terlalu banyak ue_node di satu baris')
    if len([x for x in r['fsli_ref'].split(';') if x.strip()]) > 2: G(f'{i}: terlalu banyak fsli_ref di satu baris')
    cek_selektor(i, f, r['masuk_ke'])
    if r['masuk_ke']:
        tgt = strip_selector(r['masuk_ke'])
        if not i.startswith('L3.'): G(f'{i}: masuk_ke hanya untuk lapis 3')
        if tgt not in byid: G(f'{i}: masuk_ke {tgt} tidak ada')
        elif byid[tgt]['tipe'] not in ('ASUMSI','DIMENSI','AKTUAL'): G(f'{i}: masuk_ke harus ke baris ASUMSI, AKTUAL, atau DIMENSI ({tgt})')
        else:
            _pas = {'ASUMSI': 'ASUMSI', 'RUMUS': 'ASUMSI', 'AKTUAL': 'AKTUAL', 'DIMENSI': 'DIMENSI'}.get(r['tipe'])
            if byid[tgt]['tipe'] != _pas: G(f"{i}: pengisi {r['tipe']} hanya boleh ke sel {_pas} ({tgt} bertipe {byid[tgt]['tipe']})")
            if tgt.startswith('L1.') and tgt not in ('L1.9.HC_KHUSUS', 'L1.14.TALANGAN', 'L1.14.HARI_TAGIH_TALANGAN'): G(f'{i}: masuk_ke ke lapis umum hanya ke sel terbuka yang terdaftar ({tgt})')

for c in WAJIB_CEK:
    if c not in byid or byid[c]['tipe'] != 'CEK': G(f'CEK wajib {c} tidak ada')
for ef in eng_files:
    if not any(r['tipe'] == 'CEK' for r in rows if r['_f'] == ef): G(f'{ef}: engine tanpa CEK')

# masuk_ke: tidak boleh dua pengisi untuk sel yang sama, dan tanpa selektor tidak boleh bersama yang berselektor
isi = defaultdict(list)
for r in rows:
    if r['masuk_ke']: isi[strip_selector(r['masuk_ke'])].append((r['masuk_ke'], r['id']))
for tgt, lst in isi.items():
    sel = [m for m, _ in lst]
    if len(set(sel)) != len(sel): G(f'{tgt}: diisi lebih dari satu baris lapis 3 dengan selektor yang sama')
    if any('[' not in m for m in sel) and len(sel) > 1: G(f'{tgt}: pengisi tanpa selektor bertabrakan dengan pengisi lain')

# langkah
for r in rows:
    for tok in [x.strip() for x in r['langkah'].split(';') if x.strip()]:
        m = re.fullmatch(r'([A-Z0-9]+) ([A-Z]{1,2}-?[A-Z]?\d?)', tok)
        if m:
            if tok.split(' ')[1] not in SIKLUS.get(m.group(1), set()): G(f"{r['id']}: langkah '{tok}' tidak ada di flowchart siklus")
            continue
        m = re.fullmatch(r'((?:PR|OP)-E\d+)(?:\.(\d+))?', tok)
        if m and r['_f'].startswith('registry-L3-'):
            kode = r['_f'][len('registry-L3-'):-4]; key = [k for k in spec if k.startswith(kode + '-')]
            pages = {(p.get('pid') or (p.get('args') or [None])[0]): p for p in spec[key[0]]['pages']} if key else {}
            pg = pages.get(m.group(1))
            if not pg: G(f"{r['id']}: langkah '{tok}' tidak ada di spec {kode}")
            elif m.group(2) and int(m.group(2)) not in {s.get('n') for s in (pg.get('steps') or []) if isinstance(s, dict)}: G(f"{r['id']}: nomor langkah '{tok}' tidak ada")
            continue
        G(f"{r['id']}: format langkah tidak dikenal '{tok}'")

# pool
for r in rows:
    m = re.search(r'SUSUN_g\(([^)]*)\)', r['rumus'])
    if m:
        for ref in refs(m.group(1)):
            if ref in byid and not (byid[ref]['sifat'] and byid[ref]['basis_alokasi']): G(f'{ref}: anggota pool tanpa sifat atau basis_alokasi')
            elif ref in byid and byid[ref]['basis_alokasi'] not in BASIS_POOL: G(f'{ref}: basis {byid[ref]["basis_alokasi"]} tidak didukung PILIH_BASIS')

# antarmuka: setiap engine mengekspor semua kunci yang dipakai paket
if_keys = {r['id'][len('L2.IF.'):] for r in rows if r['id'].startswith('L2.IF.')}
for ef in eng_files:
    e = ef[len('registry-L2-'):-4]
    for k in if_keys:
        if f'L2.{e}.IF_{k}' not in byid: G(f'{ef}: tidak mengekspor IF_{k}')
for k in ['SDM_DISERAP','PDPT_INTERNAL','DASAR_PPN','BEBAN_KEUANGAN','ASET_TETAP_LAIN','CAPEX_LAIN','PENY_LAIN','PELEPASAN_LAIN','LABA_LEPAS_LAIN','PDPT_NETO','DASAR_PIUTANG','HPP','HPP_VAR','BELI','SALDO_PERSEDIAAN','ASET_OPS_LAIN','LIAB_OPS_LAIN','PL_LAIN','OVH_TUNAI','BEBAN_JUAL_ENGINE','VOL_JUAL','UPAH_VARIABEL','HC_BUTUH','HC_HARIAN','PDPT_SAMPINGAN','INVESTASI','PDPT_INVESTASI_USAHA','PDPT_INVESTASI_LAIN','NONKAS_INVESTASI','OCI_INVESTASI','ARUS_INVESTASI_NETO','PPH_FINAL_BEBAN','PPH_FINAL_SETOR','KOREKSI_FISKAL','KAS_DIBATASI','DASAR_PPN_MASUKAN','BUNGA_DIKAPITALISASI','BEBAN_JUAL_NONKAS']:
    if k not in if_keys: G(f'antarmuka L2.IF.{k} tidak ada')

# sirkular, termasuk jalur masuk_ke
dep = {r['id']: refs(hapus_fungsi(r['rumus'], BEBAS_SEMU)) & set(byid) for r in rows}
for r in rows:
    if r['masuk_ke']:
        t = strip_selector(r['masuk_ke'])
        if t in dep: dep[t].add(r['id'])
warna = {}
sys.setrecursionlimit(20000)
def dfs(u, jalur):
    warna[u] = 1
    for v in dep.get(u, ()):
        if warna.get(v) == 1: G('rumus sirkular di sekitar ' + v); continue
        if not warna.get(v): dfs(v, jalur + [v])
    warna[u] = 2
for u in dep:
    if not warna.get(u): dfs(u, [u])

# jangkauan
konsumen = defaultdict(set)
for r in rows:
    for ref in refs(r['rumus']): konsumen[ref].add(r['id'])
    if r['masuk_ke']: konsumen[r['id']].add(strip_selector(r['masuk_ke']))
def jangkau(i, berhenti=True):
    seen, st, akun, cek, term = set(), [i], set(), False, set()
    while st:
        u = st.pop()
        if u in seen: continue
        seen.add(u)
        if u in TERMINAL: term.add(u)
        ru = byid.get(u)
        if ru and u != i and ru['akun_penampung']: akun.add(ru['akun_penampung'])
        if berhenti and u != i and BERHENTI.match(u): continue
        if ru and ru['tipe'] == 'CEK': cek = True
        st.extend(konsumen.get(u, ()))
    return akun, cek, term
kendala = []
# daftar putih tetap (P7-6, P7-8): bukan teks catatan, supaya tidak bisa dipakai menghindari prinsip 1
DIBACA_ENGINE = {'L1.17.SKEN_VOL', 'L1.17.SKEN_HARGA', 'L1.17.SKEN_BAHAN', 'L1.17.SKEN_ENERGI', 'L1.9.TARIF_JAM_HARIAN', 'L1.1.HARI_LIBUR', 'L1.1.STATUS'}
PENYAJIAN = {'L2.E9.POSISI_USAHA'}  # hanya memindah klasifikasi pendapatan investasi; jumlah tidak berubah
penyajian = []  # input klasifikasi saji (mis. pendapatan investasi di atas atau di bawah laba usaha): tidak mengubah jumlah
tak_dipakai = []  # input lapis umum tanpa konsumen sama sekali di paket ini (mis. skenario bahan di paket tanpa bahan)
for r in rows:
    if r['tipe'] in ('ASUMSI','AKTUAL') and r['id'] != 'L1.16.MAP_GL' and not r['id'].startswith('L1.16.'):
        akun, cek, term0 = jangkau(r['id'])
        if r['akun_penampung']: akun.add(r['akun_penampung'])
        if not akun:
            if cek: kendala.append(r['id'])
            elif r['id'] in DIBACA_ENGINE and not term0: tak_dipakai.append(r['id'])
            elif r['id'] in PENYAJIAN and jangkau(r['id'], berhenti=False)[2]: penyajian.append(r['id'])
            else: G(f"{r['id']}: input tidak mencapai akun penampung (prinsip 1)")
    if r['akun_penampung'] and r['tipe'] in ('RUMUS','ASUMSI') and r['arus_saldo'] in ('ARUS','SALDO') and not BERHENTI.match(r['id']) and not r['id'].startswith('L1.16.'):
        _, _, term = jangkau(r['id'], berhenti=False)
        if not term: G(f"{r['id']}: berakun tetapi tidak sampai ke laba rugi, neraca, atau arus kas")
# driver biaya harus mendarat di akun laba rugi atau akun kapitalisasi
KAPITAL = re.compile(r'Persediaan|Aset|dibayar di muka', re.I)
for r in rows:
    if r['tipe'] == 'ASUMSI' and r['sifat'] in ('VAR','TETAP','SEMI') and r['id'] not in tak_dipakai:
        akun, _, _ = jangkau(r['id'])
        if r['akun_penampung']: akun.add(r['akun_penampung'])
        if not any(JENIS_AKUN.get(a) in ('beban','pendapatan') or KAPITAL.search(a) for a in akun):
            G(f"{r['id']}: driver biaya tidak mendarat di akun beban atau akun kapitalisasi")
# saldo harus sampai ke neraca lewat jalur saldo/subtotal saja
NERACA = {'L1.15.TOTAL_ASET','L1.15.TOTAL_LIAB','L1.15.EKUITAS'}
def ke_neraca(i):
    seen, st = set(), [i]
    while st:
        u = st.pop()
        if u in seen: continue
        seen.add(u)
        if u in NERACA: return True
        for v in konsumen.get(u, ()):
            if byid.get(v, {}).get('arus_saldo') in ('SALDO','SUBTOTAL'): st.append(v)
    return False
for r in rows:
    if r['arus_saldo'] == 'SALDO' and r['akun_penampung'] and not r['id'].startswith('L1.16.') and r['tipe'] != 'AKTUAL':
        if not ke_neraca(r['id']): G(f"{r['id']}: saldo tidak masuk neraca lewat jalur saldo")
# aturan 19: arus berakun beban/pendapatan sampai laba bersih tanpa lewat saldo
def ke_laba(i):
    seen, st = set(), [i]
    while st:
        u = st.pop()
        if u in seen: continue
        seen.add(u)
        if u == 'L1.15.LABA_BERSIH': return True
        for v in konsumen.get(u, ()):
            if byid.get(v, {}).get('arus_saldo') in ('ARUS','SUBTOTAL','TARIF'): st.append(v)
    return False
for r in rows:
    if r['arus_saldo'] == 'ARUS' and JENIS_AKUN.get(r['akun_penampung']) in ('beban','pendapatan') and r['tipe'] != 'AKTUAL' and not r['id'].startswith('L1.16.'):
        if not ke_laba(r['id']): G(f"{r['id']}: arus laba rugi tidak sampai laba bersih tanpa lewat saldo")
konsumen_baris = defaultdict(list)
for _r in rows:
    for _x in refs(_r['rumus']): konsumen_baris[_x].append(_r)
# aturan 20: subtotal ber-FSLI beban/aset/provisi/pendapatan harus punya leluhur berakun
def leluhur_berakun(i):
    seen, st = set(), [i]
    while st:
        u = st.pop()
        if u in seen: continue
        seen.add(u)
        ru = byid.get(u)
        if ru and u != i and ru['akun_penampung'] and ru['arus_saldo'] in ('ARUS','SALDO'): return True
        m = re.fullmatch(r'L2\.E\d+\.IF_([A-Z_]+)', u)
        if m and any(x['akun_penampung'] and x['arus_saldo'] in ('ARUS','SALDO') for x in konsumen_baris.get('L2.IF.' + m.group(1), [])): return True
        if ru: st.extend(refs(ru['rumus']) & set(byid))
    return False
for r in rows:
    if r['tipe'] == 'RUMUS' and r['arus_saldo'] == 'SUBTOTAL' and r['satuan'] == 'Rp' and re.match(r'(Beban|Aset|Provisi|Pendapatan|Persediaan|Liabilitas)', r['fsli']):
        t = byid.get(strip_selector(r['masuk_ke'])) if r['masuk_ke'] else None
        if not leluhur_berakun(r['id']) and not (t and t['akun_penampung']): G(f"{r['id']}: subtotal {r['fsli'][:30]} tanpa sumber berakun")
# aturan 21: input Rp MEMO tidak boleh hanya mencapai CEK; pengisi Rp ke sel arus/saldo tanpa akun ditolak
for r in rows:
    if r['tipe'] in ('ASUMSI','AKTUAL') and (r['satuan'] == 'Rp' or r['satuan'].startswith('Rp/')) and r['arus_saldo'] == 'MEMO' and r['id'] in kendala:
        G(f"{r['id']}: input Rp MEMO hanya mencapai CEK")
    if r['masuk_ke'] and r['satuan'] == 'Rp':
        t = byid.get(strip_selector(r['masuk_ke']))
        if t and t['arus_saldo'] in ('ARUS','SALDO') and not t['akun_penampung']: G(f"{r['id']}: mengisi sel {t['id']} yang tidak berakun")
# aturan 23: CEK yang satu sisinya definisi langsung sisi lain
def sisi(rm):
    t = rm.replace('MIN(L1.0.NOL,', '(')
    d = 0
    for k, ch in enumerate(t):
        if ch in '([': d += 1
        elif ch in ')]': d -= 1
        elif ch == '-' and d <= 1 and k > 0 and t[k-1] == ' ':
            return refs(t[:k]) - KONSTANTA_SAH, refs(t[k+1:]) - KONSTANTA_SAH
    return None
def urai(S):
    out = set()
    for x in S:
        rx = byid.get(x)
        out |= (refs(rx['rumus']) - KONSTANTA_SAH) if rx and rx['tipe'] == 'RUMUS' else {x}
    return out
for r in rows:
    if r['tipe'] == 'CEK':
        s = sisi(r['rumus'])
        if s and s[0] and s[1]:
            a, b = s
            if a != b and (urai(a) == b or a == urai(b) or urai(a) == urai(b)):
                G(f"{r['id']}: CEK tautologis (satu sisi adalah definisi sisi lain)")
# aturan V3: CEK dievaluasi dengan angka acak; CEK tie yang selalu nol ditolak
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from evaluasi import status as _status
_st = {r['id']: _status(rows, r['id']) for r in rows if r['tipe'] == 'CEK'}
ident = [i for i, x in _st.items() if x == 'ID']
for i, x in _st.items():
    if x == 'NAN' and byid[i]['tie_ref']: G(f"{i}: CEK tie tidak bisa dinilai evaluator (rumus tak terbaca)")
for r in rows:
    if r['id'] in ident and r['tie_ref']: G(f"{r['id']}: CEK tie selalu nol untuk isian acak (identitas)")
# Aturan 26: angka aktual Rp tidak boleh mengalir ke baris model berakun tanpa penjaga L1.1.STATUS (selain saldo pembuka lewat AWAL)
_akt = {r['id'] for r in rows if r['tipe'] == 'AKTUAL' and r['satuan'].startswith('Rp')}
_kons = {}; _isi_ke = {}
for r in rows:
    for x in set(re.findall(r'L[123](?:\.[A-Z0-9_]+)+', r['rumus'])): _kons.setdefault(x, set()).add(r['id'])
    if r['masuk_ke']:
        _kons.setdefault(r['id'], set()).add(re.sub(r'\[.*', '', r['masuk_ke'])); _isi_ke.setdefault(r['id'], set()).add(re.sub(r'\[.*', '', r['masuk_ke']))
def _buang_dijaga(t):
    """Hapus bagian AWAL, JIKA(SAMA(L1.1.STATUS...)) dan JIKA(BULAN_PERTAMA...) (saldo pembuka) beserta isinya."""
    for pola in ('AWAL(', 'JIKA(SAMA(L1.1.STATUS', 'JIKA(BULAN_PERTAMA('):
        while pola in t:
            a = t.index(pola); d = 0; b = a
            for j in range(a, len(t)):
                if t[j] == '(': d += 1
                elif t[j] == ')':
                    d -= 1
                    if d == 0: b = j; break
            t = t[:a] + ' ' + t[b + 1:]
    return t
for r in rows:
    if r['tipe'] != 'RUMUS': continue
    if not any(x in _akt for x in re.findall(r'L[123](?:\.[A-Z0-9_]+)+', _buang_dijaga(r['rumus']))): continue
    if r['akun_penampung']: G(f"{r['id']}: angka aktual masuk baris berakun tanpa penjaga STATUS"); continue
    _seen = {r['id']}; _st = [r['id']]
    while _st:
        _st_cur = _st.pop()
        for c in _kons.get(_st_cur, ()):
            if c in _seen: continue
            _seen.add(c); rc = byid.get(c)
            if not rc or not re.search(r'\b' + re.escape(_st_cur) + r'\b', _buang_dijaga(rc['rumus'])) and rc['id'] not in _isi_ke.get(_st_cur, ()): continue
            if rc['tipe'] == 'RUMUS' and rc['akun_penampung']:
                G(f"{r['id']}: angka aktual mengalir ke {c} (berakun) tanpa penjaga STATUS"); _st = []; break
            _st.append(c)
info.append(f'CEK identitas (bukan tie, hanya penjaga rumus): {len([x for x in ident if not byid[x]["tie_ref"]])}')
# aturan 25: kunci akun unik
if os.path.exists(akun_f):
    kk = Counter(a['kunci'] for a in csv.DictReader(open(akun_f, encoding='utf-8')))
    for k, n in kk.items():
        if n > 1: G(f'akun: kunci {k} dipakai {n} kali')
info.append(f'input kendala (hanya mencapai CEK): {len(kendala)}: ' + ', '.join(kendala))
info.append(f'input lapis umum tidak dipakai paket ini: {len(tak_dipakai)}: ' + ', '.join(tak_dipakai))
info.append(f'input penyajian (hanya klasifikasi): {len(penyajian)}: ' + ', '.join(penyajian))

# lapis 3
def nodes(x):
    if isinstance(x, dict):
        if x.get('_t') == 'N': yield x['i']
        for v in x.values(): yield from nodes(v)
    elif isinstance(x, list):
        for v in x: yield from nodes(v)
for f in l3_files:
    kode = f[len('registry-L3-'):-4]; key = [k for k in spec if k.startswith(kode + '-')]
    if not key: G(f'{kode}: spec tidak ditemukan'); continue
    s = spec[key[0]]; lrows = [r for r in rows if r['_f'] == f]
    want = set(nodes(s.get('ue_tree')))
    if not want: G(f'{kode}: spec tanpa ue_tree')
    got = defaultdict(list)
    for r in lrows:
        for x in [y.strip() for y in r['ue_node'].split(';') if y.strip()]:
            got[x].append(r)
            if r['tipe'] in ('DIMENSI','KONSTANTA','CEK'): G(f"{r['id']}: ue_node tidak boleh di baris {r['tipe']}")
    for n in sorted(want - set(got)): G(f'{kode}: simpul ue_tree "{n}" tidak terwakili')
    for n in sorted(set(got) - want): G(f'{kode}: ue_node "{n}" tidak ada di spec')
    fm = s.get('fsli_map') or {}
    nf = len(fm.get('rows', [])) if isinstance(fm, dict) and isinstance(fm.get('rows'), list) else 0
    nt = len(fm.get('tie', [])) if isinstance(fm, dict) and isinstance(fm.get('tie'), list) else 0
    if nf == 0: G(f'{kode}: spec tanpa fsli_map')
    gotf = {x.strip() for r in lrows for x in r['fsli_ref'].split(';') if x.strip()}
    for k in range(1, nf + 1):
        if f'F{k}' not in gotf: G(f'{kode}: baris fsli_map F{k} tidak terwakili')
    for x in gotf:
        if not re.fullmatch(r'F\d+', x) or int(x[1:]) > nf: G(f'{kode}: fsli_ref {x} tidak ada di spec')
    gott = {x.strip() for r in lrows for x in r['tie_ref'].split(';') if x.strip()}
    for k in range(1, nt + 1):
        if f'T{k}' not in gott: G(f'{kode}: cek tie T{k} tidak punya baris CEK')

# larangan nama
def larang_di(teks):
    return [w for w in LARANG if re.search(r'(?<![A-Za-z0-9])' + re.escape(w) + r'(?![A-Za-z0-9])', teks, re.I)]
for p in glob.glob(os.path.join(FOLDER, '**', '*'), recursive=True):
    if larang_di(os.path.basename(p)): G(f'{os.path.relpath(p, FOLDER)}: nama berkas memuat nama terlarang')
    if os.path.isfile(p) and p.lower().endswith(('.csv', '.md', '.txt', '.json')):
        if larang_di(open(p, encoding='utf-8', errors='ignore').read()): G(f'{os.path.relpath(p, FOLDER)}: memuat nama terlarang')

print('baris per berkas:', dict(Counter(r['_f'] for r in rows)))
print('per tipe:', dict(Counter(r['tipe'] for r in rows)))
for x in info: print('INFO', x)
for e in err: print('GAGAL', e)
print(f'HASIL: {len(err)} gagal')
sys.exit(1 if err else 0)
