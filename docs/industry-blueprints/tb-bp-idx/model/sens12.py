"""Sensitivitas dan tangga kapasitas PRD-03 12 bulan, dihitung mesin. Keluaran: sens12.json (angka mati untuk workbook)."""
import csv, json, shutil, subprocess, collections
F = '/home/claude'; P = F + '/backtest/PRD-03/paket'
base = list(csv.DictReader(open('m12/isian.csv')))
def jalan(ub):
    d = 's_tmp'; shutil.rmtree(d, ignore_errors=True); shutil.copytree('m12', d); rows = [dict(r) for r in base]
    for op, i, x, v in ub:
        if op == 'set': rows = [q for q in rows if not (q['id'] == i and q['indeks'] == x)] + [dict(id=i, indeks=x, periode='*', nilai=str(v))]
        else:
            kena = 0
            for q in rows:
                if (q['id'] == i or (i.endswith('*') and q['id'].startswith(i[:-1]) and q['id'].endswith(('_DASAR', '_TARIF')))) and (x is None or x in q['indeks']):
                    q['nilai'] = repr(float(q['nilai']) * v) if op == 'kali' else repr(float(q['nilai']) + v); kena += 1
            assert kena, (i, x)
    with open(d + '/isian.csv', 'w', newline='') as h: w = csv.DictWriter(h, ['id', 'indeks', 'periode', 'nilai']); w.writeheader(); w.writerows(rows)
    subprocess.run(['python3', '-I', F + '/mesin/hitung.py', P, d, 'k' + d], check=True, capture_output=True)
    h = collections.defaultdict(list)
    for r in csv.DictReader(open('k' + d + '/hasil.csv')):
        try: h[(r['id'], r['indeks'])].append(float(r['nilai'] or 0))
        except ValueError: pass
    f = lambda i, x='': h[(i, x)]
    pr = ('p=roti tawar', 'p=makanan ringan goreng')
    return dict(pdpt=sum(f('L1.15.PENDAPATAN')), ebitda=sum(f('L1.15.EBITDA')), laba=sum(f('L1.15.LABA_BERSIH')), kas=f('L1.15.KAS')[-1], kasmin=min(f('L1.15.KAS')),
                util=max(f('L2.E2.UTILISASI', 's=oven')), bulan_shift=sum(1 for v in f('L2.E2.SHIFT_AKTIF', 's=oven') if v > 0), shift=sum(f('L2.E2.SHIFT_AKTIF', 's=oven')),
                biaya_shift=sum(f('L2.E2.BIAYA_SHIFT', 's=oven')), kurang=-sum(f('L2.E2.CEK_KAP', 's=oven')), rk=max(f('L1.12.PINJAMAN', 'f=rekening koran')),
                hpp_pak=sum(sum(f('L2.E2.HPP', p)) for p in pr) / sum(sum(f('L2.E2.VOL_JUAL_P', p)) for p in pr), vol=sum(sum(f('L2.E2.VOL_JUAL_P', p)) for p in pr))
D = jalan([])
DRV = [('harga', 'Harga jual daftar', '+1%', [('set', 'L1.17.SKEN_HARGA', '', .01)]), ('vol', 'Volume penjualan', '+1%', [('set', 'L1.17.SKEN_VOL', '', .01)]),
 ('retur', 'Retur', '+1 poin', [('tambah', 'L3.PRD03.RETUR_PASAR', None, .01)]), ('potongan', 'Potongan dagang', '+1 poin', [('tambah', 'L3.PRD03.TRADE_SPEND', None, .01)]),
 ('upah', 'Upah dan gaji', '+1%', [('set', 'L1.17.SKEN_UPAH', '', .01)]), ('bahan', 'Harga bahan', '+1%', [('set', 'L1.17.SKEN_BAHAN', '', .01)]),
 ('reject', 'Reject oven', '+1 poin', [('tambah', 'L3.PRD03.REJECT_OVEN', None, .01)]), ('kedaluwarsa', 'Barang jadi kedaluwarsa', '+1 poin', [('tambah', 'L3.PRD03.KEDALUWARSA', None, .01)]),
 ('overhead', 'Overhead pabrik tunai', '+1%', [('kali', 'L2.E2.POOL_*', None, 1.01)]), ('energi', 'Harga energi', '+1%', [('set', 'L1.17.SKEN_ENERGI', '', .01)]),
 ('jam_oven', 'Jam mesin oven per unit', '+1%', [('kali', 'L2.E2.JAM_MESIN_UNIT', 's=oven', 1.01)]), ('inflasi', 'Inflasi bulanan', '+0,1 poin', [('tambah', 'L1.1.INFLASI', None, .001)]),
 ('dso', 'Hari piutang', '+5 hari', [('tambah', 'L1.14.DSO', None, 5)]), ('dpo', 'Hari utang bahan', '-5 hari', [('tambah', 'L1.14.DPO_BAHAN', None, -5)]),
 ('dio', 'Hari stok barang jadi', '+1 hari', [('tambah', 'L2.E2.DIO_JADI', None, 1)])]
out = dict(dasar=D, driver=[], tangga=[], interaksi={})
for k, n, u, ub in DRV:
    r = jalan(ub); out['driver'].append(dict(kunci=k, nama=n, ubah=u, d_ebitda=r['ebitda'] - D['ebitda'], d_laba=r['laba'] - D['laba'], d_kas=r['kas'] - D['kas'], util=r['util'], bulan_shift=r['bulan_shift']))
for v in (0, .05, .07, .08, .10, .15, .20, .30):
    r = jalan([('set', 'L1.17.SKEN_VOL', '', v)]); r0 = jalan([('set', 'L1.17.SKEN_VOL', '', v), ('set', 'L2.E2.SHIFT_CADANGAN', 's=oven', 0)])
    out['tangga'].append(dict(vol=v, **{k: r[k] for k in ('util', 'bulan_shift', 'biaya_shift', 'kurang', 'ebitda', 'laba', 'kas', 'hpp_pak')}, ebitda_tanpa=r0['ebitda'], kurang_tanpa=r0['kurang']))
a, b, c = jalan([('set', 'L1.17.SKEN_VOL', '', .05)]), jalan([('set', 'L1.17.SKEN_HARGA', '', -.02)]), jalan([('set', 'L1.17.SKEN_VOL', '', .05), ('set', 'L1.17.SKEN_HARGA', '', -.02)])
out['interaksi'] = dict(vol=a['pdpt'] - D['pdpt'], harga=b['pdpt'] - D['pdpt'], gabung=c['pdpt'] - D['pdpt'])
json.dump(out, open('sens12.json', 'w'), indent=1)
j = lambda x: round(x / 1e6, 1)
for d in sorted(out['driver'], key=lambda z: -abs(z['d_ebitda'])): print(f"{d['nama']:28s}{d['ubah']:>10s}  EBITDA {j(d['d_ebitda']):8.1f}  laba {j(d['d_laba']):8.1f}  kas {j(d['d_kas']):8.1f}  util {d['util']:.3f} shift {d['bulan_shift']}")
for t in out['tangga']: print(f"vol {t['vol']:+.0%} util {t['util']:.3f} bln shift {t['bulan_shift']:2d} biaya {j(t['biaya_shift']):6.1f} kurang {t['kurang']:6.1f} EBITDA {j(t['ebitda']):7.1f} (tanpa shift {j(t['ebitda_tanpa']):7.1f}, kurang {t['kurang_tanpa']:.0f} jam) HPP/pak {t['hpp_pak']:.0f}")
print({k: j(v) for k, v in out['interaksi'].items()})
