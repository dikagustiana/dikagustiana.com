"""Uji tangkap back test PRD-03: satu mutasi per salinan paket, dihitung mesin dengan masukan PRD-03, lalu dibandingkan
dengan kunci. Mutasi tertangkap bila ada pos tidak cocok (|selisih| > 1 Rp) atau mesin gagal menghitung.

Pakai: python3 -I /home/claude/backtest/uji_mutasi.py [KODE ...] [--simpan]
  tanpa KODE = semua mutasi; --simpan = folder kerja sementara tidak dihapus (dicetak lokasinya).
Keluaran: tabel di layar dan /home/claude/backtest/PRD-03/uji_mutasi.csv.
Paket, masukan, kunci, dan mesin asli tidak diubah; semua di folder sementara."""
import csv, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

BT = '/home/claude/backtest'
PRD = os.path.join(BT, 'PRD-03')
MESIN = '/home/claude/mesin'
DIFF_C01 = '/home/claude/diag03/patch/C01-mesin-tb_akhir.diff'


class BukanMutasi(Exception):
    """Teks yang hendak dimutasi tidak ditemukan: mutasi tidak terpasang (bukan 'lolos')."""


def ubah(paket, i, fn, kolom='rumus'):
    """Ubah kolom baris id i di berkas registry mana pun di paket dengan fungsi fn(teks lama) -> teks baru."""
    for b in sorted(os.listdir(paket)):
        if not b.startswith('registry-'):
            continue
        p = os.path.join(paket, b)
        rd = csv.DictReader(open(p, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
        hit = [r for r in rows if r['id'] == i]
        if not hit:
            continue
        lama = hit[0][kolom]; baru = fn(lama)
        if baru == lama:
            raise BukanMutasi(f'{i}.{kolom} tidak berubah')
        hit[0][kolom] = baru
        with open(p, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=kol); w.writeheader(); w.writerows(rows)
        return
    raise BukanMutasi(f'{i} tidak ada di paket')


def ganti(lama, baru):
    def f(t):
        if lama not in t:
            raise BukanMutasi(f'teks tidak ditemukan: {lama[:60]}')
        return t.replace(lama, baru)
    return f


def tetap(nilai):
    return lambda t: nilai


# kode, asal, uraian, fungsi mutasi (paket) ; mesin=True berarti mutasi mesin (C-01), bukan paket
MUTASI = [
 ('U01', 'balik A-01', 'PAKAI_STD kembali: semua bahan dari unit masuk stasiun pertama dikurangi rework',
  lambda d: ubah(d, 'L2.E2.PAKAI_STD', tetap('L2.E2.INPUT_UNIT[p] * L2.E2.RESEP[p,m] * (L1.0.SATU - L2.E2.REWORK_PCT[p])'))),
 ('U02', 'balik A-01 (L3)', 'Penanda stasiun titik pakai minyak ke stasiun kemas, bukan oven',
  lambda d: ubah(d, 'L3.PRD03.STASIUN_GORENG', ganti('[s=oven]', '[s=kemas]'), 'masuk_ke')),
 ('U03', 'balik A-01 (L3)', 'Basis kemasan MASUK (per unit masuk), bukan BAGUS',
  lambda d: ubah(d, 'L3.PRD03.BASIS_PAKAI_KEMASAN', tetap('MASUK'))),
 ('U04', 'balik A-02', 'UPAH_PRODUK dan UPAH_VAR_PRODUK kembali: seluruh SDM langsung dibagi jam orang',
  lambda d: (ubah(d, 'L2.E2.UPAH_PRODUK', tetap('(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E2.PORSI_BERSAMA) * L2.E2.JAM_ORANG_P[p] / JUMLAH_p(L2.E2.JAM_ORANG_P[p])')),
             ubah(d, 'L2.E2.UPAH_VAR_PRODUK', tetap('L2.E2.IF_UPAH_VARIABEL * L2.E2.JAM_ORANG_P[p] / JUMLAH_p(L2.E2.JAM_ORANG_P[p])')))),
 ('U05', 'A-02 sebagian', 'Upah terlusur ditambah alokasi SDM langsung penuh (upah variabel terhitung dua kali)',
  lambda d: ubah(d, 'L2.E2.UPAH_PRODUK', ganti(' - L2.E2.IF_UPAH_VARIABEL)', ')'))),
 ('U06', 'balik A-03', 'PREPAID_AMORT kembali: saldo pembuka prepaid tidak diamortisasi',
  lambda d: ubah(d, 'L1.12.PREPAID_AMORT', ganti(' + L1.12.PREPAID_AMORT_AWAL', ''))),
 ('U07', 'A-03 sebagian', 'Sisa masa saldo pembuka diabaikan: dibagi masa manfaat x 2',
  lambda d: ubah(d, 'L1.12.MASA_AWAL_EF', tetap('L1.12.MASA_MANFAAT * (L1.0.SATU + L1.0.SATU)'))),
 ('U08', 'balik C-01', 'Mesin lama: tb_akhir akun neraca = tb_awal + jumlah ARUS', 'mesin'),
 ('U09', 'balik D-01', 'KEMAS_PAK_RP kembali ke anggota literal termasuk label (memo, di luar kunci)',
  lambda d: ubah(d, 'L3.PRD03.KEMAS_PAK_RP', tetap('(L2.E2.BIAYA_BAHAN[p,m=kemasan primer] + L2.E2.BIAYA_BAHAN[p,m=karton] + L2.E2.BIAYA_BAHAN[p,m=label]) / L2.E2.VOL_PROD[p]'))),
 ('F-N13', 'Fable P8 N13', 'Beban penurunan nilai persediaan dibuang dari IF_HPP',
  lambda d: ubah(d, 'L2.E2.IF_HPP', ganti(' + JUMLAH_p(L2.E2.BEBAN_NRV[p])', ''))),
 ('F-N13b', 'Fable P8 N13b', 'Cadangan penurunan nilai dibuang dari saldo persediaan',
  lambda d: ubah(d, 'L2.E2.IF_SALDO_PERSEDIAAN', ganti(' + (L1.0.NOL - JUMLAH_p(L2.E2.CAD_NRV[p]))', ''))),
 ('F-N18', 'Fable P8 N18', 'Beban penurunan nilai ditambahkan ke IF_PENY_LAIN (EBITDA dan arus kas)',
  lambda d: ubah(d, 'L2.E2.IF_PENY_LAIN', lambda t: t + ' + JUMLAH_p(L2.E2.BEBAN_NRV[p])')),
 ('F-N21', 'Fable P8 N21', 'TARIF_JAM_HARIAN diganti nol di E2 (upah harian hilang)',
  lambda d: (ubah(d, 'L2.E2.UPAH_VARIABEL', ganti('L1.9.TARIF_JAM_HARIAN', 'L1.0.NOL')),
             ubah(d, 'L2.E2.UPAH_VAR_PRODUK', ganti('L1.9.TARIF_JAM_HARIAN', 'L1.0.NOL')))),
 ('F-N23', 'Fable P8 N23', 'EFEK_KURS_KAS dibuang dari L1.15.KAS',
  lambda d: ubah(d, 'L1.15.KAS', ganti(' + L1.12.EFEK_KURS_KAS', ''))),
 ('F-N09', 'Fable P8 N09', 'Beban penjualan nonkas engine ikut dasar PPN masukan (pengurang dibuang)',
  lambda d: ubah(d, 'L1.13.DASAR_BELI_LAIN', ganti(' - L2.IF.BEBAN_JUAL_NONKAS', ''))),
 ('F-N09b', 'turunan N09', 'Penyusutan umum (nonkas) ikut dasar PPN masukan',
  lambda d: ubah(d, 'L1.13.DASAR_BELI_LAIN', lambda t: t + ' + L1.10.PENY_UMUM')),
 ('F-N06', 'Fable P8 N06', 'Aset PPh final lebih setor dibuang dari MK_ASET',
  lambda d: ubah(d, 'L1.15.MK_ASET', ganti(' + MAKS(L1.0.NOL - L1.13.SALDO_PPH_FINAL, L1.0.NOL)', ''))),
 ('F-CAPEX', 'Fable P7 M16/M19', 'PPN masukan atas capex dibuang dari PPN_MASUKAN',
  lambda d: ubah(d, 'L1.13.PPN_MASUKAN', ganti(' + JUMLAH_a(L1.11.CAPEX[a])', ''))),
 ('F-MUT2', 'mesin MUT2', 'Saringan PENY_TUJUAN diganti TUJUAN=PABRIK (penyusutan JUAL/UMUM hilang dari laba rugi)',
  lambda d: ubah(d, 'L1.11.PENY_TUJUAN', ganti('L1.11.TUJUAN=u', 'L1.11.TUJUAN=PABRIK'))),
 ('F-REV2', 'revolver ganda', 'Penarikan/pelunasan revolver masuk arus kas pendanaan dua kali',
  lambda d: ubah(d, 'L1.15.AK_PENDANAAN', lambda t: t + ' + JUMLAH_f(L1.12.REVOLVER[f])')),
 ('F-N16', 'Fable P8 N16', 'Selektor k=STAF_PABRIK diganti k=JUAL di pool staf E2 (beban ganda)',
  lambda d: ubah(d, 'L2.E2.POOL_STAF', ganti('k=STAF_PABRIK', 'k=JUAL'))),
 ('F-N17', 'Fable P8 N17', 'Tanda koreksi fiskal dibalik di PPh',
  lambda d: ubah(d, 'L1.13.PPH_YTD', ganti('+ YTD(L1.13.KOREKSI)', '- YTD(L1.13.KOREKSI)'))),
 ('F-PKP', 'porsi kena PPN', 'Porsi kena PPN per kanal diabaikan di PPN keluaran',
  lambda d: ubah(d, 'L1.13.PPN_KELUARAN', ganti('L2.IF.DASAR_PPN[c] * L1.13.PORSI_KENA_PPN[c]', 'L2.IF.DASAR_PPN[c]'))),
]


# jalur yang tidak digerakkan skenario PRD-03: baris yang dimutasi bernilai nol di semua bulan (dibaca dari hasil mutasi)
JALUR = {'F-N13': ['L2.E2.BEBAN_NRV'], 'F-N13b': ['L2.E2.CAD_NRV'], 'F-N18': ['L2.E2.BEBAN_NRV'], 'F-N23': ['L1.12.EFEK_KURS_KAS'],
         'F-N09': ['L2.IF.BEBAN_JUAL_NONKAS'], 'F-N06': ['L1.13.SALDO_PPH_FINAL']}


def alasan_lolos(tmp, kode):
    if kode == 'U09':
        return 'pos memo L3.PRD03.KEMAS_PAK_RP tidak ada di kunci.csv'
    ids = JALUR.get(kode)
    if not ids:
        return 'perlu ditelaah'
    nol = []
    for r in csv.DictReader(open(os.path.join(tmp, 'keluaran', 'hasil.csv'), encoding='utf-8')):
        if r['id'] in ids:
            try:
                nol.append(float(r['nilai']) == 0)
            except ValueError:
                nol.append(False)
    return ('skenario tidak menggerakkan jalur: ' + ', '.join(ids) + ' = 0 di semua bulan') if nol and all(nol) else 'jalur tidak nol; perlu ditelaah'


def jalan(m, simpan=False):
    kode, asal, uraian, f = m
    tmp = tempfile.mkdtemp(prefix=f'mut-{kode}-')
    try:
        paket = os.path.join(tmp, 'paket')
        shutil.copytree(os.path.join(PRD, 'paket'), paket)
        shutil.copy(os.path.join(PRD, 'kunci.csv'), tmp)
        mesin = os.path.join(MESIN, 'hitung.py')
        if f == 'mesin':
            md = os.path.join(tmp, 'mesin'); os.makedirs(md)
            for b in ('hitung.py', 'rumus.py'):
                shutil.copy(os.path.join(MESIN, b), md)
            r = subprocess.run(['patch', '-R', '-s', os.path.join(md, 'hitung.py'), DIFF_C01], capture_output=True, text=True)
            if r.returncode:
                return dict(kode=kode, asal=asal, uraian=uraian, hasil='TIDAK TERPASANG', pos='', jumlah='', catatan=r.stdout + r.stderr)
            mesin = os.path.join(md, 'hitung.py')
        else:
            try:
                f(paket)
            except BukanMutasi as e:
                return dict(kode=kode, asal=asal, uraian=uraian, hasil='TIDAK TERPASANG', pos='', jumlah='', catatan=str(e))
        r = subprocess.run([sys.executable, '-I', mesin, 'paket', os.path.join(PRD, 'masukan'), 'keluaran'], cwd=tmp, capture_output=True, text=True)
        if r.returncode or not os.path.exists(os.path.join(tmp, 'keluaran', 'hasil.csv')):
            return dict(kode=kode, asal=asal, uraian=uraian, hasil='TERTANGKAP', pos='(mesin gagal menghitung)', jumlah='', catatan=(r.stderr or r.stdout)[-200:])
        subprocess.run([sys.executable, '-I', os.path.join(BT, 'bandingkan.py'), tmp], capture_output=True, text=True)
        rows = list(csv.DictReader(open(os.path.join(tmp, 'banding.csv'), encoding='utf-8')))
        beda = [x for x in rows if x['status'] != 'OK']
        if beda:
            x = beda[0]
            pos = f"{x['pos']} {x['periode']} (selisih {float(x['selisih']):,.2f})" if x['selisih'] else f"{x['pos']} {x['periode']} ({x['status']})"
            return dict(kode=kode, asal=asal, uraian=uraian, hasil='TERTANGKAP', pos=pos, jumlah=f'{len(beda)}/{len(rows)}', catatan='')
        return dict(kode=kode, asal=asal, uraian=uraian, hasil='COCOK' if kode == 'K00' else 'LOLOS', pos='', jumlah=f'0/{len(rows)}',
                    catatan='' if kode == 'K00' else alasan_lolos(tmp, kode))
    finally:
        if simpan:
            print('simpan:', kode, tmp)
        else:
            shutil.rmtree(tmp, ignore_errors=True)


def main():
    arg = sys.argv[1:]
    simpan = '--simpan' in arg
    pilih = [a for a in arg if not a.startswith('--')]
    daftar = [m for m in MUTASI if not pilih or m[0] in pilih]
    # kontrol: paket tanpa mutasi harus cocok semua
    kontrol = jalan(('K00', 'kontrol', 'Tanpa mutasi', lambda d: None))
    with ThreadPoolExecutor(max_workers=min(8, os.cpu_count() or 2)) as ex:
        hasil = list(ex.map(lambda m: jalan(m, simpan), daftar))
    hasil = [kontrol] + hasil
    kol = ['kode', 'asal', 'uraian', 'hasil', 'pos', 'jumlah', 'catatan']
    with open(os.path.join(PRD, 'uji_mutasi.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(hasil)
    for h in hasil:
        print(f"{h['kode']:<8} {h['hasil']:<16} {h['jumlah']:<8} {h['pos']:<60} {h['uraian']}" + (f"  [{h['catatan']}]" if h['catatan'] else ''))
    n = [h for h in hasil[1:]]
    print(f"KONTROL: {kontrol['hasil']} ({kontrol['jumlah']} tidak cocok). MUTASI: {sum(h['hasil'] == 'TERTANGKAP' for h in n)} tertangkap, "
          f"{sum(h['hasil'] == 'LOLOS' for h in n)} lolos, {sum(h['hasil'] == 'TIDAK TERPASANG' for h in n)} tidak terpasang dari {len(n)}")


if __name__ == '__main__':
    main()
