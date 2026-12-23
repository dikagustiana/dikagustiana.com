"""Uji negatif periksa_bp.py: setiap mutasi harus membuat validator gagal; registry asli harus lulus.
Pakai: python3 -I uji_periksa.py <folder bp> <spec56.json> <scan.json> <larangan.txt>"""
import csv, os, shutil, subprocess, sys, tempfile
BP, SPEC, SCAN, LAR = sys.argv[1:5]
VAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'periksa_bp.py')

def jalan(folder, lar=LAR):
    r = subprocess.run([sys.executable, '-I', VAL, folder, SPEC, SCAN, lar], capture_output=True, text=True)
    return r.returncode, r.stdout

def muat(folder, f):
    p = os.path.join(folder, f); rows = list(csv.DictReader(open(p, encoding='utf-8')))
    return p, rows
def simpan(p, rows):
    w = csv.DictWriter(open(p, 'w', newline='', encoding='utf-8'), fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
def ubah(f, id, **kv):
    def fn(d):
        p, rows = muat(d, f)
        for r in rows:
            if r['id'] == id: r.update(kv)
        simpan(p, rows)
    return fn
def tambah(f, **kv):
    def fn(d):
        p, rows = muat(d, f); r = {k: '' for k in rows[0]}; r.update(kv); rows.append(r); simpan(p, rows)
    return fn
def hapus_berkas(f):
    return lambda d: os.remove(os.path.join(d, f))
def tulis(nama, teks):
    return lambda d: open(os.path.join(d, nama), 'w').write(teks)
def seri(*fs):
    def fn(d):
        for f in fs: f(d)
    return fn

L1, E2, L3 = 'registry-L1.csv', 'registry-L2-E2.csv', 'registry-L3-PRD-03.csv'
BARU = dict(lapis='1', bagian='1', label_id='Uji', label_en='Test', satuan='Rp', tipe='ASUMSI', arus_saldo='ARUS', dimensi='-', langkah='PAY P-D', fsli='Uji', akun_penampung='TB:Kas dan bank')
MUTASI = {
    'rumus tanpa jenis link': ubah(E2, 'L2.E2.JAM_TERSEDIA', jenis_link=''),
    'jenis link tidak dikenal': ubah(E2, 'L2.E2.JAM_TERSEDIA', jenis_link='SEBAB'),
    'jenis link pada asumsi': ubah(E2, 'L2.E2.SHIFT', jenis_link='DEFINISI'),
    'alokasi pool berjenis definisi': ubah(E2, 'L2.E2.DRIVER_PRODUK', jenis_link='DEFINISI'),
    'asumsi tanpa pemilik': ubah(E2, 'L2.E2.SHIFT', pemilik=''),
    'fungsi pembulatan tak dikenal': ubah(E2, 'L2.E2.SHIFT_AKTIF', rumus='BULAT_BAWAH(L2.E2.KURANG_JAM[s])'),
    'shift tambahan tanpa batas cadangan tetap harus merujuk baris sah': ubah(E2, 'L2.E2.SHIFT_AKTIF', rumus='BULAT_ATAS(L2.E2.KURANG_JAM[s] / L2.E2.JAM_PER_SHIF[s])'),
    'aktual lolos lewat AWAL di rumus': ubah(L1, 'L1.8.PROMOSI', rumus='L1.8.PROMOSI_DASAR * L1.1.IDX_INFL + JUMLAH_n(L1.16.AKTUAL_GL[n]) - AWAL(L1.8.PROMOSI)'),
    'masuk_ke ke sel lapis umum tak terdaftar': ubah(L3, next(r['id'] for r in csv.DictReader(open(os.path.join(BP, L3), encoding='utf-8')) if r['tipe'] == 'ASUMSI' and r['masuk_ke']), masuk_ke='L1.9.HARI_BAYAR_GAJI'),
    'aktual mengalir ke baris berakun': ubah(L1, 'L1.8.PROMOSI', rumus='L1.8.PROMOSI_DASAR * L1.1.IDX_INFL + JUMLAH_n(L1.16.AKTUAL_GL[n])'),
    'CEK tie tak terbaca': ubah(L3, next(r['id'] for r in csv.DictReader(open(os.path.join(BP, L3), encoding='utf-8')) if r['tipe'] == 'CEK' and r['tie_ref']), rumus='L1.8.PROMOSI ) ('),
 'angka di label': ubah(L1, 'L1.1.HARI_LIBUR', label_id='Libur sebelas hari 12'),
 'angka di satuan': ubah(L1, 'L1.8.KIRIM_UNIT', satuan='Rp/12 unit'),
 'angka kata di catatan': ubah(L1, 'L1.1.INFLASI', catatan='Default sepuluh persen'),
 'kata toleransi': ubah(L1, 'L1.15.CEK_NERACA', catatan='Toleransi pembulatan'),
 'rujukan mirip id': ubah(L1, 'L1.1.HARI_KERJA', rumus='L1.1.HARI_KAL - L1.5'),
 'token K9': ubah(L1, 'L1.1.HARI_KERJA', rumus='L1.1.HARI_KAL - K9'),
 'angka di rumus': ubah(L1, 'L1.1.HARI_KERJA', rumus='L1.1.HARI_KAL * 12'),
 'Rp juta tanpa akun': tambah(L1, id='L1.1.UJI_JUTA', **{**BARU, 'satuan': 'Rp juta', 'akun_penampung': ''}),
 'akun strip': ubah(L1, 'L1.8.LISTING', akun_penampung='-'),
 'rumus ARUS tanpa akun': ubah(E2, 'L2.E2.HPP', akun_penampung=''),
 'token bebas': ubah(E2, 'L2.E2.SALDO_WIP', rumus='SALDO_AWAL + L2.E2.BIAYA_PROD[p]'),
 'rujuk DIMENSI': ubah(E2, 'L2.E2.HPP', rumus='L2.E2.PRODUK * L2.E2.HPP_UNIT[p]'),
 'sirkular': seri(ubah(L1, 'L1.7.DOL', rumus='L1.7.MOS'), ubah(L1, 'L1.7.MOS', rumus='L1.7.DOL')),
 'CEK satu sisi': ubah(L1, 'L1.15.CEK_NERACA', rumus='JUMLAH(L1.15.TOTAL_ASET)'),
 'CEK A minus A': ubah(L1, 'L1.15.CEK_NERACA', rumus='L1.15.TOTAL_ASET - L1.15.TOTAL_ASET'),
 'pool tanpa sifat': ubah(E2, 'L2.E2.POOL_AIR_POKOK', sifat=''),
 'sifat tidak sah': ubah(L1, 'L1.8.KIRIM_UNIT', sifat='KADANG'),
 'dimensi tidak sah': ubah(L1, 'L1.8.KIRIM_UNIT', dimensi='z'),
 'lapis dipalsukan': ubah(E2, 'L2.E2.HARGA', lapis='1'),
 'langkah palsu': ubah(E2, 'L2.E2.HARGA', langkah='XX-99x'),
 'langkah siklus salah': ubah(E2, 'L2.E2.HARGA', langkah='R2C R-Z'),
 'langkah spec salah': ubah(L3, 'L3.PRD03.BERAT_PAK', langkah='PR-E9.1'),
 'AKTUAL tanpa sumber': ubah(E2, 'L2.E2.COGM_GL', sumber_aktual=''),
 'ue_node di DIMENSI': seri(*[ubah(L3, i, ue_node='') for i in ['L3.PRD03.MARGIN_PAK']], ubah(L3, 'L3.PRD03.PRODUK', ue_node='m')),
 'simpul ue hilang': ubah(L3, 'L3.PRD03.OEE', ue_node=''),
 'fsli_ref hilang': ubah(L3, 'L3.PRD03.KEDALUWARSA', fsli_ref=''),
 'tanpa lapis 3': hapus_berkas(L3),
 'tanpa antarmuka': hapus_berkas('registry-L2-IF.csv'),
 'nama terlarang di md': tulis('CATATAN.md', 'kasus ' + [l.strip() for l in open(LAR, encoding='utf-8') if l.strip() and not l.startswith('#')][0]),
 'input yatim': tambah(L1, id='L1.1.YATIM', **{**BARU, 'satuan': '%', 'arus_saldo': 'TARIF', 'akun_penampung': '', 'fsli': ''}),
 'yatim bertanda dibaca engine': tambah(L1, id='L1.1.YATIM_ENGINE', **{**BARU, 'satuan': '%', 'arus_saldo': 'TARIF', 'akun_penampung': '', 'fsli': '', 'catatan': 'dibaca engine'}),
 'penyajian palsu memotong beban (P7 M01)': seri(tambah(E2, id='L2.E2.FAKTOR_SAJI', **{**BARU, 'lapis': '2', 'satuan': '%', 'arus_saldo': 'TARIF', 'akun_penampung': '', 'fsli': '', 'catatan': 'hanya penyajian'}), ubah(E2, 'L2.E2.IF_HPP', rumus='(' + next(r['rumus'] for r in csv.DictReader(open(os.path.join(BP, E2), encoding='utf-8')) if r['id'] == 'L2.E2.IF_HPP') + ') * (L1.0.SATU - L2.E2.FAKTOR_SAJI)')),
 'L1 rujuk engine': ubah(L1, 'L1.15.HPP', rumus='JUMLAH_p(L2.E2.HPP[p])'),
 'masuk_ke ke RUMUS': ubah(L3, 'L3.PRD03.REJECT_OVEN', masuk_ke='L2.E2.HPP'),
 'anggota tak terdaftar': ubah(L3, 'L3.PRD03.GAS_PAK', masuk_ke='L2.E2.ENERGI_UNIT[p,s=tungku,j=gas]'),
 'ASUMSI berumus': ubah(L1, 'L1.1.INFLASI', rumus='L1.1.KURS'),
 'KIRIM jadi SUBTOTAL tanpa akun': ubah(L1, 'L1.8.KIRIM', arus_saldo='SUBTOTAL', akun_penampung=''),
 'IDLE keluar dari ekspor HPP': ubah(E2, 'L2.E2.IF_HPP', rumus='JUMLAH_p(L2.E2.HPP[p]) + L2.E2.VARIANS + JUMLAH_p(L2.E2.AFKIR[p])'),
 'WIP keluar dari persediaan': ubah(E2, 'L2.E2.IF_SALDO_PERSEDIAAN', rumus='JUMLAH_m(L2.E2.SALDO_BAHAN[m]) + JUMLAH_p(L2.E2.SALDO_JADI[p])'),
 'utang THR keluar dari neraca': ubah(L1, 'L1.15.MK_LIAB', rumus='L1.14.UTANG_BAHAN + L1.14.UTANG_LAIN + JUMLAH_c(L1.14.UM_PELANGGAN[c]) + L1.12.AKRUAL + JUMLAH_k(L1.9.UTANG_BONUS[k]) + L1.9.LIAB_IMBALAN + L1.13.UTANG_PPH + L1.13.SALDO_PPN + L1.12.PROVISI + L2.IF.LIAB_OPS_LAIN'),
 'CEK_NERACA dihapus': ubah(L1, 'L1.15.CEK_NERACA', tipe='RUMUS', arus_saldo='MEMO', fsli='Analisis'),
 'satuan Rupiah': ubah(L1, 'L1.8.LISTING', satuan='Rupiah', akun_penampung='', fsli=''),
 'akun beban ke modal': ubah(L1, 'L1.8.KIRIM', akun_penampung='TB:Modal disetor'),
 'atribut salah eja': ubah(L1, 'L1.12.REVOLVER', rumus='MIN(MAKS(L1.12.KAS_MIN - L1.12.KAS_SEBELUM_REVOLVER, L1.0.NOL - AWAL(L1.12.PINJAMAN[f: L1.12.JENIS=REVOLVE])), L1.12.PLAFON[f] - AWAL(L1.12.PINJAMAN[f]))'),
 'indeks dimensi salah': ubah(E2, 'L2.E2.PAKAI_M', rumus='JUMLAH_p(L2.E2.PAKAI[p,a])'),
 'dua pengisi sel sama': ubah(L3, 'L3.PRD03.REJECT_KEMAS', masuk_ke='L2.E2.REJECT_PCT[p,s=oven]'),
 'CEK dengan nol kali': ubah(L1, 'L1.15.CEK_NERACA', rumus='L1.15.TOTAL_ASET - L1.15.TOTAL_ASET + L1.0.NOL * L1.15.EKUITAS'),
 'pool berbasis pendapatan': ubah(E2, 'L2.E2.POOL_AIR_POKOK', basis_alokasi='PENDAPATAN'),
 'kata sebelas di label': ubah(L1, 'L1.1.HARI_LIBUR', label_id='Libur sebelas hari'),
 'nama bergaris bawah': ubah(L1, 'L1.1.HARI_LIBUR', catatan='lihat_' + [l.strip() for l in open(LAR, encoding='utf-8') if l.strip() and not l.startswith('#')][0]),
 'kurung tidak seimbang': ubah(L1, 'L1.1.HARI_KERJA', rumus='(L1.1.HARI_KAL - L1.1.HARI_LIBUR'),
 'konstanta baru': tambah(L1, id='L1.0.DUA_BELAS', **{**BARU, 'bagian': '0', 'tipe': 'KONSTANTA', 'arus_saldo': 'MEMO', 'satuan': '-', 'akun_penampung': '', 'fsli': '', 'langkah': ''}),
 'tie tanpa CEK': ubah(L3, 'L3.PRD03.CEK_RETUR', tie_ref=''),
 'bagian mengikuti kegiatan tanpa akun': ubah(E2, 'L2.E2.POOL_AIR_GERAK', akun_penampung=''),
 'tarif pool tanpa langkah': ubah(E2, 'L2.E2.POOL_AIR_TARIF', langkah=''),
 'tarif pool tidak dipakai': ubah(E2, 'L2.E2.POOL_AIR_GERAK', rumus='JUMLAH_p(L2.E2.JAM_MESIN_P[p]) * L1.1.IDX_INFL'),
 'bagian mengikuti kegiatan tidak sampai biaya produk': seri(ubah(E2, 'L2.E2.OVH_GERAK', rumus='L2.E2.POOL_LISTRIK_GERAK * L2.E2.JAM_MESIN_P[p] / JUMLAH_p(L2.E2.JAM_MESIN_P[p])'), ubah(E2, 'L2.E2.POOL_GERAK_TOTAL', rumus='L2.E2.POOL_LISTRIK_GERAK'), ubah(E2, 'L2.E2.POOL_AIR', rumus='L2.E2.POOL_AIR_POKOK'), ubah(E2, 'L2.E2.POOL_PEML_MESIN', rumus='L2.E2.POOL_PEML_MESIN_POKOK'), ubah(E2, 'L2.E2.POOL_PEML_MESIN_GERAK', rumus='L2.E2.POOL_PEML_MESIN_TARIF * L1.1.IDX_INFL')),
 # Fase 7 (BP-SKEMA §17): penjaga pembagi baku JIKA(d, a / d, L1.0.NOL) sah di CEK; bentuk lain dengan konstanta nol tetap ditolak
 'CEK penjaga syarat beda dari pembagi': ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L3.PRD03.REJECT_AKTUAL[p] / L3.PRD03.PAK_BAGUS_AKTUAL[p], L1.0.NOL) - L3.PRD03.PAK_BAGUS_AKTUAL[p]'),
 'CEK penjaga tanpa pembagian': ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L3.PRD03.REJECT_AKTUAL[p], L1.0.NOL) - L3.PRD03.PAK_BAGUS_AKTUAL[p]'),
 'CEK penjaga bagi bukan di tingkat atas': ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L3.PRD03.REJECT_AKTUAL[p] / L3.PRD03.POTONG_AKTUAL[p] + L3.PRD03.REJECT_AKTUAL[p], L1.0.NOL) - L3.PRD03.PAK_BAGUS_AKTUAL[p]'),
 'CEK penjaga baku ditambah konstanta nol lain': ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L3.PRD03.REJECT_AKTUAL[p] / L3.PRD03.POTONG_AKTUAL[p], L1.0.NOL) - L3.PRD03.PAK_BAGUS_AKTUAL[p] * L1.0.NOL'),
 'CEK penjaga dengan pembilang konstanta nol': ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L1.0.NOL / L3.PRD03.POTONG_AKTUAL[p], L1.0.NOL) - L3.PRD03.REJECT_AKTUAL[p] - L3.PRD03.PAK_BAGUS_AKTUAL[p]'),
 'CEK penjaga dengan cabang ya konstanta nol': ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L1.0.NOL, L3.PRD03.REJECT_AKTUAL[p] / L3.PRD03.POTONG_AKTUAL[p]) - L3.PRD03.PAK_BAGUS_AKTUAL[p]'),
 'ekspor engine kurang': lambda d: (lambda p_rows: simpan(p_rows[0], [r for r in p_rows[1] if r['id'] != 'L2.E2.IF_PL_LAIN']))(muat(d, E2)),
}
gagal = 0
with tempfile.TemporaryDirectory() as tmp:
    asli = os.path.join(tmp, 'asli'); shutil.copytree(BP, asli)
    rc, out = jalan(asli)
    print(('LULUS ' if rc == 0 else 'GAGAL ') + 'registry asli harus lulus'); gagal += rc != 0
    rc, out = jalan(asli, lar=os.path.join(tmp, 'tidak_ada.txt'))
    print(('LULUS ' if rc else 'GAGAL ') + 'tanpa daftar larangan harus gagal'); gagal += rc == 0
    kosong = os.path.join(tmp, 'kosong'); os.mkdir(kosong)
    rc, out = jalan(kosong)
    print(('LULUS ' if rc else 'GAGAL ') + 'folder kosong harus gagal'); gagal += rc == 0
    d = os.path.join(tmp, 'baku'); shutil.copytree(BP, d)
    ubah(L3, 'L3.PRD03.CEK_POTONG', rumus='JIKA(L3.PRD03.POTONG_AKTUAL[p], L3.PRD03.REJECT_AKTUAL[p] / L3.PRD03.POTONG_AKTUAL[p], L1.0.NOL) - L3.PRD03.PAK_BAGUS_AKTUAL[p]')(d)
    rc, out = jalan(d)
    print(('LULUS ' if rc == 0 else 'GAGAL ') + 'CEK dengan penjaga pembagi baku harus lulus' + ('' if rc == 0 else '\n' + out[-400:])); gagal += rc != 0
    for nama, fn in MUTASI.items():
        d = os.path.join(tmp, 'm'); shutil.rmtree(d, ignore_errors=True); shutil.copytree(BP, d); fn(d)
        rc, out = jalan(d)
        ok = rc != 0
        print(('LULUS ' if ok else 'GAGAL ') + 'mutasi: ' + nama); gagal += not ok
print(f'UJI: {gagal} gagal dari {len(MUTASI) + 4}')
sys.exit(1 if gagal else 0)
