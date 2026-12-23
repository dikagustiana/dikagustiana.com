"""Mandor: isi klasifikasi selisih LAMA yang muncul lagi sesudah penerimaan ulang revisi 11.
Pakai: python3 -I klas11.py            (semua paket yang SELISIH.md-nya masih BELUM DIKLASIFIKASI)
Syarat per paket: daftar pos tidak cocok sekarang (banding.csv dan banding_rinci.csv) harus persis sama dengan daftar POLA di bawah;
bila tidak sama, paket dilewati dan dicetak supaya mandor meninjaunya sendiri. Kunci tidak disentuh."""
import csv, os, re, sys
A = '/home/claude/backtest'
T = 'Selisih ini sama dengan catatan sebelum revisi 11 (pos dan bulan yang sama; lihat `SELISIH-SEBELUM-REVISI-11.md`) dan bukan akibat revisi 11.'
UPAH = ('beda kalimat kebijakan, selisih lama. Kunci memasukkan biaya shift tambahan ke pos rinci upah variabel, mesin tidak: baris engine itu hanya upah jam dan borongan, '
        'biaya shift baru ditambahkan di baris antarmuka ke lapis umum. Jumlah yang masuk laporan sama (semua pos laporan cocok). Bukan salah model, bukan salah hitung kunci. ' + T)
POLA = {
    'PRD-02': ({('L2.E3.UPAH_VARIABEL', '2027-03')}, UPAH),
    'PRD-12': (None, UPAH), 'PRD-18': (None, UPAH), 'PRD-22': (None, UPAH),
    'PRD-07': ({('L1.15.MK_ASET', '2027-02'), ('L1.15.MK_LIAB', '2027-02'), ('L1.15.TOTAL_ASET', '2027-02'), ('L1.15.TOTAL_LIAB', '2027-02')},
               'beda kebijakan, perlu keputusan pemilik, selisih lama. Di Februari saldo PPN dan utang PPh sama-sama lebih bayar; kunci mengikuti kalimat kebijakan (lebih bayar disajikan sebagai aset), '
               'rumus lapis umum membiarkannya bertanda negatif di liabilitas modal kerja. Laba, ekuitas, kas, dan aset bersih sama; yang berbeda hanya jumlah aset dan jumlah liabilitas, sama besar. ' + T),
    'PRD-72': ({('AKUN:POTONGAN', '2027-02'), ('AKUN:POTONGAN', '2027-03')},
               'beda pemetaan akun TB, selisih lama. Kunci hanya memuat potongan engine sewa di akun potongan; mesin juga memasukkan potongan engine real estat ke akun yang sama. '
               'Semua pos laporan cocok. Kebijakan tidak menyebut isi akun itu per engine. ' + T),
    'OPS-40': (None, None), 'OPS-64': (None, None),
}
def buruk(K):
    s = set()
    for f in ('banding.csv', 'banding_rinci.csv'):
        p = f'{A}/{K}/{f}'
        if not os.path.exists(p): continue
        for r in csv.DictReader(open(p, encoding='utf-8')):
            if r['status'].strip() != 'OK':
                v = list(r.values()); s.add((v[0].strip(), next((x.strip() for x in v if re.fullmatch(r'\s*20\d\d-\d\d\s*', x or '')), '?')))
    return s
for K in sorted(os.listdir(A)):
    f = f'{A}/{K}/SELISIH.md'
    if not os.path.exists(f): continue
    t = open(f, encoding='utf-8').read()
    if 'BELUM DIKLASIFIKASI' not in t: continue
    b = buruk(K); pola, teks = POLA.get(K, (None, None))
    if teks is None: print(K, 'DILEWATI (belum ada pola):', sorted(b)); continue
    if pola is None: pola = {x for x in b if x[0].endswith('UPAH_VARIABEL')}
    if b != pola or not b: print(K, 'DILEWATI (daftar selisih beda dari pola):', sorted(b)); continue
    open(f, 'w', encoding='utf-8').write(t.replace('Klasifikasi mandor: BELUM DIKLASIFIKASI.', 'Klasifikasi mandor: ' + teks))
    print(K, 'diisi:', len(b), 'sel')
