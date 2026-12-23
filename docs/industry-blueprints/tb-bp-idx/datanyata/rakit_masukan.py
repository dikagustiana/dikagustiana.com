"""Rakit folder masukan mesin dari templat yang sudah diisi.

Pakai:
  python3 -I rakit_masukan.py <folder templat terisi> <folder masukan baru>

Membaca (dari folder templat): isian-driver.csv, anggota.csv, saldo-awal.csv, periode.csv, peta-akun.csv,
tb-aktual.csv (kolom AWAL), atau tb_awal.csv bila pemilik menyusunnya sendiri (maka AWAL tidak dipakai).
Menulis (format backtest/KONTRAK.md): isian.csv, anggota.csv, saldo_awal.csv, tb_awal.csv, periode.csv,
ditambah rakit-laporan.txt (semua hal yang perlu diperiksa pemilik).

Aturan:
- Baris dengan nilai kosong dibuang (kosong = tidak diisi). Kolom bantu_* dibuang.
- Indeks yang masih berisi `<isi anggota` dengan nilai terisi dihentikan sebagai galat.
- tb_awal: saldo AWAL tb-aktual dijumlah per akun_usulan menurut peta-akun. Bila bulan pertama horizon
  Januari, saldo akun pendapatan dan beban (tahun lalu) dipindah ke akun saldo laba, dan pemindahan itu dilaporkan.
- Tidak ada angka yang dikoreksi: jumlah tb_awal yang tidak nol, akun tanpa peta, dan kode ganda hanya dilaporkan."""
import csv, os, sys
from decimal import Decimal, InvalidOperation, getcontext
getcontext().prec = 60


def baca(p):
    with open(p, encoding='utf-8-sig') as f:
        return [{(k or '').strip(): (v or '').strip() for k, v in r.items()} for r in csv.DictReader(f)]


def tulis(p, kolom, baris):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(kolom)
        w.writerows(baris)


def angka(s):
    s = (s or '').strip()
    if not s:
        return None
    try:
        return Decimal(s)
    except InvalidOperation:
        raise SystemExit(f'bukan angka (pakai titik desimal, tanpa pemisah ribuan): {s!r}')


def fmt(d):
    s = format(d, 'f')
    return s.rstrip('0').rstrip('.') if '.' in s else s


def kode_list(s):
    return [k.strip() for k in s.replace(',', ';').split(';') if k.strip()]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    T, M = sys.argv[1], sys.argv[2]
    os.makedirs(M, exist_ok=True)
    lap, galat = [], []
    p = lambda n: os.path.join(T, n)

    # periode
    per = baca(p('periode.csv'))
    for r in per:
        if r.get('status', 'BP').upper() not in ('BP', 'AKTUAL'):
            galat.append(f"periode {r['periode']}: status harus BP atau AKTUAL")
    tulis(os.path.join(M, 'periode.csv'), ['periode', 'hari_kalender', 'status'],
          [[r['periode'], r.get('hari_kalender', ''), r.get('status', '') or 'BP'] for r in per])
    label = [r['periode'] for r in per]
    if any(r.get('status', '').upper() == 'AKTUAL' for r in per):
        lap.append('CATATAN: ada periode berstatus AKTUAL; baris AKTUAL berlaku di bulan itu (MESIN.md §3). '
                   'Untuk back test reproduksi, semua bulan biasanya BP.')

    # isian
    isi, kunci = [], {}
    for n, r in enumerate(baca(p('isian-driver.csv')), 2):
        if not r.get('nilai'):
            continue
        if '<' in r.get('indeks', ''):
            galat.append(f"isian-driver.csv baris {n}: {r['id']} bernilai tetapi indeks belum diisi ({r['indeks']})")
        pr = r.get('periode') or '*'
        if pr != '*' and pr not in label:
            galat.append(f"isian-driver.csv baris {n}: periode {pr} tidak ada di periode.csv")
        k = (r['id'], r.get('indeks', ''), pr)
        if k in kunci:
            lap.append(f"GANDA: {r['id']} [{r.get('indeks', '')}] {pr} diisi dua kali (baris {kunci[k]} dan {n}); yang terakhir dipakai mesin")
        kunci[k] = n
        isi.append([r['id'], r.get('indeks', ''), pr, r['nilai']])
    bintang = {(a, b) for a, b, c, _ in isi if c == '*'}
    for a, b, c, _ in isi:
        if c != '*' and (a, b) in bintang:
            lap.append(f'CATATAN: {a} [{b}] diisi di * dan di {c}; nilai bulan {c} menimpa *')
    tulis(os.path.join(M, 'isian.csv'), ['id', 'indeks', 'periode', 'nilai'], isi)

    # anggota
    ag = [[r['dimensi'], r['lingkup'], r['anggota'], r.get('atribut', '')] for r in baca(p('anggota.csv')) if r.get('anggota')]
    tulis(os.path.join(M, 'anggota.csv'), ['dimensi', 'lingkup', 'anggota', 'atribut'], ag)

    # saldo awal
    sa = []
    if os.path.exists(p('saldo-awal.csv')):
        for n, r in enumerate(baca(p('saldo-awal.csv')), 2):
            if not r.get('nilai'):
                continue
            if '<' in r.get('indeks', ''):
                galat.append(f"saldo-awal.csv baris {n}: {r['id']} bernilai tetapi indeks belum diisi")
            sa.append([r['id'], r.get('indeks', ''), r['nilai']])
    tulis(os.path.join(M, 'saldo_awal.csv'), ['id', 'indeks', 'nilai'], sa)

    # tb_awal
    if os.path.exists(p('tb_awal.csv')):
        tb = [[r['akun'], r['nilai']] for r in baca(p('tb_awal.csv')) if r.get('nilai')]
        lap.append('tb_awal.csv disalin dari folder templat (disusun pemilik); kolom AWAL tb-aktual tidak dipakai.')
        jumlah = sum((angka(v) for _, v in tb), Decimal(0))
    else:
        peta = baca(p('peta-akun.csv'))
        jenis = {r['akun_usulan']: r.get('jenis_akun_usulan', '') for r in peta}
        ke = {}
        for r in peta:
            for k in kode_list(r.get('kode_akun_perusahaan', '')):
                if k in ke and ke[k] != r['akun_usulan']:
                    lap.append(f"KODE GANDA: akun perusahaan {k} dipetakan ke {ke[k]} dan {r['akun_usulan']}; "
                               f"tb_awal memakai yang pertama ({ke[k]})")
                    continue
                ke[k] = r['akun_usulan']
        total = {}
        tanpa = []
        tba = baca(p('tb-aktual.csv'))
        if tba and 'periode' in tba[0]:          # format panjang
            awal = [(r['kode_akun'], r.get('nama_akun', ''), r['saldo']) for r in tba if r['periode'].upper() == 'AWAL']
        else:
            awal = [(r['kode_akun'], r.get('nama_akun', ''), r.get('AWAL', '')) for r in tba]
        for kd, nm, v in awal:
            v = angka(v)
            if v is None:
                continue
            if kd not in ke:
                tanpa.append((kd, nm, v))
                continue
            total[ke[kd]] = total.get(ke[kd], Decimal(0)) + v
        for kd, nm, v in tanpa:
            lap.append(f'AWAL TANPA PETA: akun perusahaan {kd} {nm} saldo {fmt(v)} tidak masuk tb_awal')
        if label and label[0].endswith('-01'):
            lr = {a: v for a, v in total.items() if jenis.get(a) in ('pendapatan', 'beban') and v != 0}
            if lr:
                sl = next((r['akun_usulan'] for r in peta if r.get('nama_akun_usulan', '').lower() == 'saldo laba'), None)
                pindah = sum(lr.values(), Decimal(0))
                for a in lr:
                    total[a] = Decimal(0)
                if sl:
                    total[sl] = total.get(sl, Decimal(0)) + pindah
                    lap.append(f'TUTUP TAHUN: horizon mulai Januari; saldo {len(lr)} akun laba rugi (jumlah {fmt(pindah)}) '
                               f'dipindah ke {sl} di tb_awal. Pastikan saldo_awal L1.13.SALDO_LABA memakai angka sesudah pemindahan.')
                else:
                    lap.append('TUTUP TAHUN: akun saldo laba tidak ditemukan di peta; saldo laba rugi tahun lalu dinolkan tanpa dipindah')
        tb = [[a, fmt(v)] for a, v in total.items()]
        jumlah = sum(total.values(), Decimal(0))
    tulis(os.path.join(M, 'tb_awal.csv'), ['akun', 'nilai'], tb)
    if jumlah != 0:
        lap.append(f'TB_AWAL TIDAK NOL: jumlah debit dikurangi kredit = {fmt(jumlah)} (KONTRAK: harus nol). Tidak dikoreksi.')

    ringkas = [f'isian.csv {len(isi)} baris; anggota.csv {len(ag)}; saldo_awal.csv {len(sa)}; tb_awal.csv {len(tb)}; '
               f'periode.csv {len(per)}']
    with open(os.path.join(M, 'rakit-laporan.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(ringkas + galat + lap) + '\n')
    print('\n'.join(ringkas))
    for x in galat + lap:
        print(' ', x)
    if galat:
        print(f'GALAT {len(galat)}: perbaiki templat sebelum menjalankan mesin')
        sys.exit(1)


if __name__ == '__main__':
    main()
