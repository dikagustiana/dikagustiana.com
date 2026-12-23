"""Isi dua kolom metadata di semua registry: pemilik dan jenis_link (tanpa mengubah hitungan; idempoten).

pemilik (usulan, wajib ditinjau per klien):
  - baris dengan langkah spec sub-industri (PR-E.. / OP-E..) : aktor langkah itu di flowchart; bila langkahnya tanpa aktor,
    aktor langkah terdekat sebelumnya di halaman yang sama;
  - baris dengan langkah siklus umum (R2C, P2P, PRD, ...)     : fungsi pemilik siklus (SIKLUS di bawah);
  - variabel luar (inflasi, kurs, tarif pajak, tarif iuran)  : EKSTERNAL, tidak ada pemilik; masuk register skenario;
  - selain itu kosong.
  Aktor flowchart adalah pelaku langkah. Pemegang hak putus bisa orang lain; kolom ini titik awal, bukan penetapan.
jenis_link (hanya baris RUMUS):
  - ALOKASI  : membagi jumlah bersama (PILIH_BASIS, pola bagian terhadap jumlah dimensi sendiri, porsi biaya bersama);
  - DEFINISI : selain itu, benar menurut aljabar atau aturan akuntansi yang dinyatakan;
  - PERILAKU : hubungan taksiran antar-driver (mis. elastisitas). Tidak dihasilkan aturan otomatis; diisi saat baris itu ada.
Pakai: python3 -I tambah_meta.py <folder bp> <spec-induk.json>"""
import csv, glob, json, os, re, sys

BP, SPEC = sys.argv[1], sys.argv[2]
META = ['pemilik', 'jenis_link']
SIKLUS = {'R2C': 'Penjualan dan penagihan', 'P2P': 'Pembelian', 'PRD': 'Produksi', 'INV': 'Gudang dan persediaan',
          'PAY': 'SDM dan penggajian', 'FA': 'Pengelola aset tetap', 'EXP': 'Pengendali anggaran beban', 'TRS': 'Treasuri',
          'LSE': 'Treasuri', 'TAX': 'Pajak', 'ACR': 'Akuntansi dan pelaporan', 'LAP': 'Akuntansi dan pelaporan',
          'FSCP': 'Akuntansi dan pelaporan', 'IC': 'Akuntansi dan pelaporan', 'ITGC': 'Teknologi informasi',
          'EQ': 'Direksi dan pemegang saham'}
EKSTERNAL = {'L1.1.INFLASI', 'L1.1.KURS', 'L1.1.NAIK_UPAH', 'L1.13.TARIF_PPN', 'L1.13.TARIF_PPH'} | \
            {f'L1.9.{a}_{b}' for a in ('TARIF', 'BATAS') for b in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
PORSI_BERSAMA = re.compile(r'\.PORSI_(?:BERSAMA|ENTITAS)\b')
spec = json.load(open(SPEC, encoding='utf-8'))


def aktor_halaman(kode):
    """{pid: {n: aktor}} dengan aktor kosong diisi aktor langkah terdekat sebelumnya, lalu sesudahnya."""
    key = [k for k in spec if k.startswith(kode + '-')]
    out = {}
    for p in (spec[key[0]]['pages'] if key else []):
        pid = p.get('pid') or (p.get('args') or [None])[0]
        st = [s for s in (p.get('steps') or []) if isinstance(s, dict)]
        akt = [(s.get('n'), (s.get('actor') or '').strip()) for s in st]
        isi, terakhir = {}, ''
        for n, a in akt:
            terakhir = a or terakhir; isi[n] = terakhir
        pertama = next((a for _, a in akt if a), '')
        out[pid] = {n: (a or pertama) for n, a in isi.items()}; out[pid][None] = pertama
    return out


def pemilik(r, hal):
    if r['id'] in EKSTERNAL: return 'EKSTERNAL'
    for tok in [x.strip() for x in r['langkah'].split(';') if x.strip()]:
        m = re.fullmatch(r'((?:PR|OP)-E\d+)(?:\.(\d+))?', tok)
        if m:
            a = hal.get(m.group(1), {}).get(int(m.group(2)) if m.group(2) else None, '')
            if a: return a
            continue
        m = re.fullmatch(r'([A-Z0-9]+) ([A-Z]{1,2}-?[A-Z]?\d?)', tok)
        if m and m.group(1) in SIKLUS: return SIKLUS[m.group(1)]
    return ''


def jenis_link(r):
    if r['tipe'] != 'RUMUS': return ''
    rm = r['rumus']; dims = {x.strip() for x in r['dimensi'].split(',')} - {'-', ''}
    if 'PILIH_BASIS(' in rm or PORSI_BERSAMA.search(rm): return 'ALOKASI'
    if any(m.group(1) in dims for m in re.finditer(r'/\s*JUMLAH_([a-z])\(', rm)): return 'ALOKASI'
    return 'DEFINISI'


hitung = {}
for f in sorted(glob.glob(os.path.join(BP, 'registry-*.csv'))):
    rd = csv.DictReader(open(f, encoding='utf-8')); kol = [k for k in rd.fieldnames if k not in META] + META; rows = list(rd)
    b = os.path.basename(f)
    hal = aktor_halaman(b[len('registry-L3-'):-4]) if b.startswith('registry-L3-') else {}
    for r in rows:
        r['pemilik'], r['jenis_link'] = pemilik(r, hal), jenis_link(r)
        k = (r['tipe'], bool(r['pemilik'])); hitung[k] = hitung.get(k, 0) + 1
        if r['jenis_link']: hitung[r['jenis_link']] = hitung.get(r['jenis_link'], 0) + 1
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)
print({str(k): v for k, v in sorted(hitung.items(), key=str)})
