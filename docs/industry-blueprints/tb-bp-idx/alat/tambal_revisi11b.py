"""Revisi registry 11, tahap b: akun lawan di TB (BP-SKEMA §21). Rincian dan bukti: kerja/REVISI-11b.md. Rencana: kerja/RENCANA-REVISI-10a.md dan -10b.md.

Tidak ada angka laporan yang berubah. Rumus yang ditulis ulang bernilai sama: komponennya dikelompokkan ke baris baru yang berakun, supaya
baris itu sampai ke laba (syarat validator). Idempoten; tanpa angka bisnis. Tiap sel yang diubah ditegaskan sama dengan isi lama (lalu
diganti) atau sudah sama dengan isi baru (dilewati); selain itu berhenti sebelum menulis apa pun. Lapis umum tidak disentuh.
Pakai: python3 -I tambal_revisi11b.py <folder bp>. Dijalankan sesudah tambal_revisi11.py, sebelum gabung_spec.py.

R-b07  E5: pemakaian bahan mendapat akun beban pokok.
R-b11  E5: bunga dikapitalisasi mendapat akun pengurang beban bunga.
R-b12  E11: bunga dan overhead proyek yang dikapitalisasi mendapat akun pengurang.
R-a09  E2: kapitalisasi pengembangan mendapat akun pengurang (pola E7 dan E8).
Baru   E2, E3, E4: biaya konversi yang diserap ke persediaan atau aset biologis mendapat akun pengurang.
"""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
E2, E3, E4, E5, E11 = (f'registry-L2-E{n}.csv' for n in (2, 3, 4, 5, 11))
AKUN_F = 'akun-tambahan-K8.csv'
AKUN_KAPITAL = dict(kunci='KAPITALISASI_BIAYA', nama='Pengurang beban – biaya dikapitalisasi ke aset', lapis='2', jenis='beban')
AKUN_BARU = [dict(kunci='KAPITALISASI_BUNGA', nama='Pengurang beban bunga – bunga dikapitalisasi ke aset', lapis='2', jenis='beban'),
             dict(kunci='BIAYA_DISERAP', nama='Pengurang beban – biaya konversi diserap ke persediaan dan aset biologis', lapis='2', jenis='beban')]
_AK, _AB, _AS = ('TB:' + a['nama'] for a in [AKUN_KAPITAL] + AKUN_BARU)
_HPP = 'TB:Beban pokok penjualan – per produk'


def baca(f):
    with open(f, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


_TL, _ST = ('(L1.9.BIAYA_SDM[k=%s] * L2.E2.PORSI_BERSAMA)' % k for k in ('TIDAK_LANGSUNG', 'STAF_PABRIK'))
_KV = 'L2.{0}.UPAH_PRODUK[p] + L2.{0}.ENERGI[p] + L2.{0}.OVH_PRODUK[p]'
_BH = 'JUMLAH_m(L2.{0}.BIAYA_BAHAN[p,m]) + '
_KV4 = 'L2.E4.UPAH_H[h] + L2.E4.OVH_H[h]'
_CB = 'Subtotal tanpa akun; komponennya sudah berakun (bahan lewat {}, energi lewat ENERGI{}'
_X = 'L2.E11.'
_IDL = (f'JUMLAH_g({_X}POOL_TETAP[g]) - JUMLAH_g({_X}TETAP_DISERAP[g]) + JUMLAH_g(JIKA(JUMLAH_r({_X}DRIVER_R[g,r]), L1.0.NOL, '
        f'{_X}POOL_VAR[g] + {_X}TETAP_DISERAP[g]))')
_CKA = f'JUMLAH_g({_X}POOL_NILAI[g]) - JUMLAH_r({_X}OVH_KAPITAL[r]) - '

# (berkas, id, {kolom: (lama, baru)})
GANTI = [
 # R-b07
 (E5, 'L2.E5.BIAYA_BAHAN_T', {'arus_saldo': ('SUBTOTAL', 'ARUS'), 'akun_penampung': ('', _HPP)}),
 (E5, 'L2.E5.BIAYA_BAHAN_Q', {'arus_saldo': ('SUBTOTAL', 'ARUS'), 'akun_penampung': ('', _HPP)}),
 (E5, 'L2.E5.HPP_T', {'catatan': (_CB.format('PERS_BAHAN', ', upah lewat L1.9, overhead lewat pool)'), _CB.format('akun HPP', ', upah lewat L1.9, overhead lewat pool)'))}),
 (E5, 'L2.E5.HPP_Q', {'catatan': (_CB.format('PERS_BAHAN', ')'), _CB.format('akun HPP', ')'))}),
 # R-b11
 (E5, 'L2.E5.BUNGA_KAPITAL', {'arus_saldo': ('MEMO', 'ARUS'), 'akun_penampung': ('', _AB), 'fsli': ('Analisis', 'Beban keuangan – bunga dikapitalisasi')}),
 # R-b12
 (E11, _X + 'IF_BUNGA_DIKAPITALISASI', {'rumus': (_X + 'BUNGA_KAP_TOTAL', _X + 'BUNGA_KAP_PENGURANG')}),
 (E11, _X + 'IDLE', {'rumus': (_IDL, f'JUMLAH_g({_X}POOL_NILAI[g]) - {_X}OVH_KAP_PENGURANG'),
                     'catatan': ('', 'Sisa pool yang tidak masuk ke proyek; dibanding dengan hitungan daya serap di CEK_ALOKASI')}),
 (E11, _X + 'CEK_ALOKASI', {'rumus': (_CKA + _X + 'IDLE', f'{_CKA}{_X}OVH_TAK_SERAP')}),
 # R-a09, E2
 (E2, 'L2.E2.POOL_SDM_TL', {'rumus': (f'{_TL} * (L1.0.SATU - L2.E2.PORSI_KAPITAL)', f'{_TL} - L2.E2.KAPITAL_SDM_TL')}),
 (E2, 'L2.E2.POOL_STAF', {'rumus': (f'{_ST} * (L1.0.SATU - L2.E2.PORSI_KAPITAL)', f'{_ST} - L2.E2.KAPITAL_STAF')}),
 (E2, 'L2.E2.KAPITAL_PENGEMBANGAN', {'rumus': (f'({_TL} + {_ST}) * L2.E2.PORSI_KAPITAL', 'L2.E2.KAPITAL_SDM_TL + L2.E2.KAPITAL_STAF')}),
 # biaya konversi diserap
 (E2, 'L2.E2.BIAYA_PROD', {'rumus': ((_BH + _KV).format('E2'), _BH.format('E2') + 'L2.E2.BIAYA_KONVERSI[p]')}),
 (E3, 'L2.E3.BIAYA_PROD', {'rumus': ((_BH + _KV).format('E3') + ' - L2.E3.KREDIT_IKUTAN[p]', _BH.format('E3') + 'L2.E3.BIAYA_KONVERSI[p] - L2.E3.KREDIT_IKUTAN[p]')}),
 (E4, 'L2.E4.BIAYA_KOTOR', {'rumus': ('L2.E4.PAKAI_RP_H[h] + ' + _KV4, 'L2.E4.PAKAI_RP_H[h] + L2.E4.BIAYA_KONVERSI[h]')}),
]

# baris yang hanya diberi akun: rumusnya harus tetap seperti saat akunnya dirancang
TETAP = [(E5, 'L2.E5.BIAYA_BAHAN_T', 'L2.E5.PAKAI_UNIT[t,m] * L2.E5.HARGA_RATA[m]'), (E5, 'L2.E5.BIAYA_BAHAN_Q', 'L2.E5.PAKAI_LAYANAN[q,m] * L2.E5.HARGA_RATA[m]'),
         (E5, 'L2.E5.BUNGA_KAPITAL', 'MIN(AWAL(L2.E5.SALDO_HAK[o]) * L2.E5.TARIF_KAPITAL[o] / L1.0.BULAN_PER_TAHUN, JUMLAH_f(L1.12.BUNGA[f]))')]


def rp(i, bagian, lid, len_, rumus, dim, fsli, akun, catatan):
    parse(rumus)
    return dict(id=i, lapis='2', bagian=bagian, label_id=lid, label_en=len_, satuan='Rp', tipe='RUMUS', arus_saldo='ARUS', rumus=rumus, dimensi=dim,
                fsli=fsli, akun_penampung=akun, catatan=catatan)


_FS = 'Beban SDM – pengurang, dikapitalisasi ke aset pengembangan'
_CT = 'Pengurang beban gaji yang akunnya tercatat penuh di lapis umum; keluar dari pool dan masuk aset pengembangan'
_FD = 'Beban pokok – pengurang, biaya konversi diserap'
_CD = 'Lawan biaya yang sudah tercatat menurut sifat (gaji, penyusutan, overhead{}); biaya ini kembali ke beban pokok saat {}'


def _konversi(e):
    return rp(f'L2.{e}.BIAYA_KONVERSI', '6', 'Biaya konversi diserap ke barang dalam proses', 'Conversion cost absorbed into work in process', _KV.format(e), 'p', _FD, _AS,
              _CD.format(', energi', 'barang terjual atau dihapus'))


# (berkas, sesudah id, baris baru)
BARU = [
 (E2, 'L2.E2.PORSI_KAPITAL', [
   rp('L2.E2.KAPITAL_SDM_TL', '11', 'Upah tidak langsung yang dikapitalisasi sebagai pengembangan', 'Indirect labour capitalised as development',
      f'{_TL[1:-1]} * L2.E2.PORSI_KAPITAL', '-', _FS, _AK, _CT),
   rp('L2.E2.KAPITAL_STAF', '11', 'Gaji staf pabrik yang dikapitalisasi sebagai pengembangan', 'Factory staff cost capitalised as development',
      f'{_ST[1:-1]} * L2.E2.PORSI_KAPITAL', '-', _FS, _AK, _CT)]),
 (E2, 'L2.E2.ENERGI', [_konversi('E2')]),
 (E3, 'L2.E3.ENERGI', [_konversi('E3')]),
 (E4, 'L2.E4.PAKAI_RP_H', [
   rp('L2.E4.BIAYA_KONVERSI', '6', 'Upah dan overhead diserap ke kohort', 'Labour and overhead absorbed into cohorts', _KV4, 'h', _FD, _AS,
      _CD.format('', 'hasil terjual, ternak atau tanaman mati, atau aset diamortisasi'))]),
 (E11, _X + 'BUNGA_KAP_TOTAL', [
   rp(_X + 'BUNGA_KAP_PENGURANG', '6', 'Pengurang beban bunga karena dikapitalisasi', 'Interest expense offset for capitalised interest', _X + 'BUNGA_KAP_TOTAL', '-',
      'Beban keuangan – bunga dikapitalisasi', _AB, 'Lawan bunga pinjaman yang tercatat penuh di lapis umum')]),
 (E11, _X + 'OVH_KAPITAL', [
   rp(_X + 'OVH_KAP_PENGURANG', '4', 'Pengurang beban karena overhead proyek dikapitalisasi', 'Expense offset for capitalised project overhead',
      f'JUMLAH_r({_X}OVH_KAPITAL[r])', '-', 'Beban overhead proyek – pengurang, dikapitalisasi ke real estat', _AK,
      'Lawan gaji, penyusutan, dan overhead proyek yang tercatat menurut sifat'),
   dict(rp(_X + 'OVH_TAK_SERAP', '4', 'Overhead proyek tidak terserap menurut daya serap', 'Unabsorbed project overhead by absorption rate', _IDL, '-', 'Analisis', '',
           'Pembanding beban overhead tidak terserap di CEK_ALOKASI'), arus_saldo='MEMO')]),
]


def registry():
    """Semua berkas dihitung dan diperiksa dulu di memori; baru ditulis bila tidak ada yang gagal."""
    hasil = []
    for b in sorted({x[0] for x in GANTI} | {x[0] for x in BARU}):
        f = os.path.join(BP, b); kol, rows = baca(f); byid = {r['id']: r for r in rows}; n = [0, 0, 0]
        assert len(byid) == len(rows), f'{b}: id ganda'
        baru_b = [r['id'] for b2, _, baru in BARU if b2 == b for r in baru]; sudah = [i for i in baru_b if i in byid]
        assert len(sudah) in (0, len(baru_b)), f'{b}: baris baru hanya ada sebagian: {sudah}'
        for b2, i, rm in TETAP:
            assert b2 != b or (i in byid and byid[i]['rumus'] == rm), f'{i}: tidak ada atau rumusnya berubah; tinjau ulang akunnya'
        for b2, i, sel in GANTI:
            if b2 != b: continue
            assert i in byid, f'{i} tidak ada di {b}'
            r = byid[i]
            for k, (lama, baru) in sel.items():
                if k == 'rumus': parse(baru)
                assert lama != baru, f'{i}.{k}: lama sama dengan baru'
                if r[k] == baru: n[1] += 1
                else:
                    assert r[k] == lama, f'{i}.{k}: bukan isi lama maupun baru; tinjau ulang\n  sekarang: {r[k]}\n  lama:     {lama}'
                    r[k] = baru; n[0] += 1
        assert n[0] == 0 or n[1] == 0, f'{b}: sebagian sel lama, sebagian baru'
        assert not baru_b or bool(sudah) == (n[0] == 0), f'{b}: baris baru dan sel yang diganti tidak sejalan'
        for b2, sesudah, baru in BARU:
            if b2 != b: continue
            assert sesudah in byid, f'{sesudah} tidak ada di {b}'
            k = [r['id'] for r in rows].index(sesudah) + 1
            for x in baru:
                lengkap = {c: x.get(c, '') for c in kol}
                if x['id'] in byid:
                    beda = [c for c in kol if c not in ('pemilik', 'jenis_link') and byid[x['id']][c] != lengkap[c]]
                    assert not beda, f'{x["id"]}: sudah ada tetapi berbeda dari rancangan di kolom {beda}'
                    continue
                rows.insert(k, lengkap); k += 1; n[2] += 1
        ids = [r['id'] for r in rows]; assert len(set(ids)) == len(ids)
        hasil.append((f, kol, rows, f'{b}: sel diganti {n[0]}, sudah baru {n[1]}, baris baru {n[2]}'))
    return hasil


def akun():
    semua = [r for b in sorted(os.listdir(BP)) if b.startswith('akun-') and b.endswith('.csv') for r in baca(os.path.join(BP, b))[1]]
    assert semua.count(AKUN_KAPITAL) == 1, 'akun KAPITALISASI_BIAYA revisi 10 tidak ditemukan'
    assert any('TB:' + r['nama'] == _HPP and r['jenis'] == 'beban' for r in semua), 'akun beban pokok per produk tidak ditemukan'
    f = os.path.join(BP, AKUN_F); kol, rows = baca(f)
    ada = [a for a in AKUN_BARU if a in rows]
    assert len(ada) in (0, len(AKUN_BARU)), f'akun baru hanya ada sebagian: {ada}'
    if not ada:
        for a in AKUN_BARU: assert a['kunci'] not in {r['kunci'] for r in semua} and a['nama'] not in {r['nama'] for r in semua}, f'akun bentrok: {a}'
        rows += [dict(a) for a in AKUN_BARU]
    return f, kol, rows, f'{AKUN_F}: akun baru {0 if ada else len(AKUN_BARU)}'


for f, kol, rows, pesan in [akun()] + registry():
    tulis(f, kol, rows); print(pesan)
