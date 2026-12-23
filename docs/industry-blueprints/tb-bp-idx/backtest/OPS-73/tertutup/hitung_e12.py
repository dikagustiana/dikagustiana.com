"""Hitung tangan E12 dan simpul antar-engine lapis umum menurut KEBIJAKAN OPS-73, dibandingkan dengan keluaran mesin sesudah revisi 10 (lewat wb.py). Mesin tidak dijalankan."""
from hitung_e10 import *
C = 'c=komisi transaksi platform'
def e(i, t): return v('L2.E12.' + i, C, t)
def e0(i, t): return v('L2.E12.' + i, '', t)
def l3(i, t): return v(L3 + i + '_E12', C, t)
liab_poin, dana_t, piut_ref, utang_p, kas_db, pung = [s('L2.E12.' + x, C) for x in ['LIAB_POIN', 'DANA_TITIPAN', 'PIUT_REFUND', 'UTANG_PEMASOK', 'KAS_DIBATASI_E', 'UTANG_PUNGUTAN']]
E = {n: [0.0] * 3 for n in ['dana', 'utangp', 'kasdbE', 'tk', 'peng', 'bl', 'liabpoin', 'dompet', 'pung', 'piutref', 'neto', 'promo', 'tagkred', 'dasarppn', 'internal', 'liabops', 'asetops', 'kasdb', 'hpp', 'jual', 'pooltunai', 'gtv', 'idle']}
JAMLAY = []
for t in range(3):
    vol = l3('VOL_JUAL', t); gtv = vol * l3('HARGA', t)
    agen = l3('PERAN', 0) if False else True
    kom = gtv * l3('TAKE_RATE', t); lay = vol * e('LAYANAN_UNIT', t)
    ref = gtv * l3('REFUND_PCT', t); kbatal = ref * l3('TAKE_RATE', t) * l3('PORSI_KOMISI_BALIK', t)
    poin_t = gtv * e('POIN_PCT', t); tebus = liab_poin * e('TEBUS_POIN_PCT', t); hangus = liab_poin * e('HANGUS_POIN_PCT', t)
    liab_poin = liab_poin + poin_t - tebus - hangus
    promo = gtv * l3('PROMO_PCT', t); mitra = gtv * l3('INSENTIF_MITRA_PCT', t)
    sebelum = kom + lay + hangus - kbatal
    elig = mitra  # MERCHANT
    peng = min(elig, max(0, sebelum)); neto = sebelum - peng; bpromo = promo + poin_t + mitra - peng
    kred = e('PORSI_KREDIT', t); tagih = gtv - ref + lay; tagkred = tagih * kred; terima_tunai = (gtv + lay) * (1 - kred)
    komneto = kom - kbatal; pi = e('PORSI_INTERNAL', t)
    # dana titipan
    terimaT = gtv * (1 - kred); komT = komneto * (1 - kred); refbayar = ref * (1 - kred)
    pr_b = refbayar * e('HARI_REFUND', t) / HK[t]; konf = piut_ref + refbayar - pr_b; piut_ref = pr_b
    setT = max(0, dana_t + terimaT - konf - komT - (terimaT - komT) * l3('HARI_TITIP', t) / HK[t])
    dana_t = dana_t + terimaT - setT - konf - komT
    baruK = (gtv - ref - komneto) * kred; setK = max(0, utang_p + baruK - baruK * l3('HARI_UTANG_PEMASOK', t) / HK[t]); utang_p = utang_p + baruK - setK
    kas_db = kas_db + l3('PORSI_PENAMPUNG', t) * (terimaT - setT - refbayar - komT)
    pg = gtv * l3('PUNGUTAN_PCT', t); setp = max(0, pung + pg - pg * l3('HARI_SETOR_PUNGUTAN', t) / HK[t]); pung = pung + pg - setp
    dompet = gtv * l3('DOMPET_PCT', t) * l3('HARI_DOMPET', t) / HK[t]
    # biaya langsung
    bayar = terima_tunai * l3('KARTU_PCT', t); komp = gtv * e('KOMP_PCT', t); fraud = gtv * l3('FRAUD_PCT', t)
    jam = vol * l3('JAM_LAYANAN_UNIT', t); JAMLAY.append(jam)
    upah = SDM['LANGSUNG'][t] * P12
    jt = (v('L1.9.HC_DASAR', 'k=LANGSUNG', t) * P12 + e0('HC_HARIAN', t)) * e0('JAM_KERJA_ORANG', t) * HKJ[t]
    util = jam / jt; fs = min(1, util / e0('KAP_NORMAL', t))
    pools = [SDM['TIDAK_LANGSUNG'][t] * P12, SDM['STAF_PABRIK'][t] * P12, (PENY_PABRIK[t] + ROU_PABRIK[t]) * P12] + [e0(x, t) * IDX[t] for x in ['POOL_SISTEM_DASAR', 'POOL_PUSAT_LAYANAN_DASAR', 'POOL_GATEWAY_DASAR', 'POOL_PLATFORM_DASAR', 'POOL_JAMINAN_DASAR', 'POOL_RUANG_DASAR']]
    nm = ['upah tidak langsung', 'gaji staf layanan', 'penyusutan ruang dan peralatan layanan', 'sistem reservasi dan distribusi', 'pusat layanan pelanggan', 'biaya tetap gerbang pembayaran dan bank', 'pemeliharaan platform dan konten', 'asuransi dan jaminan usaha perjalanan', 'utilitas dan perawatan ruang layanan']
    idle = 0; ovh = 0
    for n, p in zip(nm, pools):
        var = p * v('L2.E12.POOL_VAR_PCT', 'g=' + n, t); tet = p - var; idle += tet * (1 - fs); ovh += var + tet * fs
    gerak = e0('POOL_SISTEM_TARIF', t) * vol * IDX[t] + e0('POOL_PUSAT_LAYANAN_TARIF', t) * jam * IDX[t]
    ovh += gerak
    hpp = bayar + komp + fraud + upah + ovh + idle
    for n, val in [('dana', dana_t), ('utangp', utang_p), ('kasdbE', kas_db), ('tk', tagkred), ('peng', peng), ('bl', hpp - idle), ('liabpoin', liab_poin), ('dompet', dompet), ('pung', pung), ('piutref', piut_ref), ('neto', neto), ('promo', bpromo), ('tagkred', tagkred * (1 - pi)), ('dasarppn', (komneto + lay) * (1 - pi)), ('internal', neto * pi),
                   ('liabops', dana_t + utang_p + pung + liab_poin + dompet), ('asetops', piut_ref), ('kasdb', kas_db), ('hpp', hpp), ('jual', bpromo + e('BEBAN_JUAL_LAIN', t)),
                   ('pooltunai', sum(pools[3:]) + gerak), ('gtv', gtv), ('idle', idle)]:
        E[n][t] = val
cek('E12 PDPT_NETO', E['neto'], W('L2.E12.PDPT_NETO', C));
for n, i in [('dana', 'DANA_TITIPAN'), ('utangp', 'UTANG_PEMASOK'), ('kasdbE', 'KAS_DIBATASI_E'), ('tk', 'TAGIH_KREDIT'), ('peng', 'PENGURANG_PROMO'), ('promo', 'BEBAN_PROMO'), ('bl', 'BIAYA_LANGSUNG'), ('liabpoin', 'LIAB_POIN'), ('dompet', 'LIAB_DOMPET'), ('pung', 'UTANG_PUNGUTAN'), ('piutref', 'PIUT_REFUND'), ('gtv', 'GTV')]: cek('E12 ' + i, E[n], W('L2.E12.' + i, C))
cek('E12 UPAH_VARIABEL', UPAH12, W('L2.E12.UPAH_VARIABEL')); cek('E10 BIAYA_JAM', BJAM, W('L2.E10.BIAYA_JAM'), 1e-6); cek('E10 POOL_SDM_OPS', SDM_OPS, W('L2.E10.POOL_NILAI', 'g=biaya SDM operasi layanan'))
cek('E12 IDLE', E['idle'], W('L2.E12.IDLE'))
cek('HPP_TOTAL (E12+E10 sebelum eliminasi)', [E['hpp'][t] + HPP10[t] for t in range(3)], W('L3.OPS73.HPP_TOTAL'))
cek('internal = pasokan', E['internal'], PASOK)
cek('L1.15.PENDAPATAN', [E['neto'][t] + NETO10[t] - E['internal'][t] for t in range(3)], W('L1.15.PENDAPATAN'))
cek('L1.15.HPP', [E['hpp'][t] + HPP10[t] - E['internal'][t] for t in range(3)], W('L1.15.HPP'))
# PPN keluaran: dasar per kanal × porsi kena × tarif
ppn = [0.11 * (E['dasarppn'][t] + sum(R[p]['tagihan'][t] + R[p]['terima'][t] for p in PL)) for t in range(3)]
cek('L1.13.PPN_KELUARAN', ppn, W('L1.13.PPN_KELUARAN'))
# piutang per kanal
for cn, dasar, dso in [('iklan tayang', R[(OG, CI)]['tagihan'], 45), ('langganan konsumen', [sum(R[p]['tagihan'][t] for p in PL if p[1] == CL) for t in range(3)], 3)]:
    cek('PIUTANG ' + cn, [dasar[t] * 1.11 * dso / HK[t] for t in range(3)], W('L1.14.PIUTANG', 'c=' + cn))
# kanal E12 (K-20, K-90, revisi 10): tagihan kredit sesudah eliminasi + PPN bagian kredit atas komisi neto dan layanan
PPNK = [E['dasarppn'][t] * e('PORSI_KREDIT', t) * v('L1.13.PORSI_KENA_PPN', C, t) * v('L1.13.TARIF_PPN', '', t) for t in range(3)]
cek('PPN_PIUTANG', PPNK, W('L2.E12.PPN_PIUTANG', C))
cek('PIUTANG komisi transaksi platform', [(E['tagkred'][t] + PPNK[t]) * v('L1.14.DSO', C, t) / HK[t] for t in range(3)], W('L1.14.PIUTANG', C))
cek('KAPITAL_PENGURANG', KAP, W('L2.E10.KAPITAL_PENGURANG'))
# dasar beli lain: beban umum tunai + ovh tunai (kedua engine) + promosi + beban jual engine ber-PPN
TT = W('L1.10.TOTAL_TUNAI'); PROM = W('L1.8.PROMOSI')
ovh10 = [GERAK_PD[t] + GERAK_PP[t] + sum(G[i][1][t] for i in (4, 5, 6, 7)) + sum(BP_O[o][t] + DUK_O[o][t] for o in O) for t in range(3)]
perp = tot('perp')
cek('L1.13.DASAR_BELI_LAIN', [TT[t] + E['pooltunai'][t] + ovh10[t] + PROM[t] + v('L2.E12.BEBAN_JUAL_LAIN', C, t) + perp[t] for t in range(3)], W('L1.13.DASAR_BELI_LAIN'))
cek('L1.12.AKRUAL', [(TT[t] + E['pooltunai'][t] + ovh10[t]) * 6 / HK[t] for t in range(3)], W('L1.12.AKRUAL'))
# beban penjualan
amk = tot('amkom')
bj = [W('L1.8.SDM_JUAL')[t] + W('L1.8.PENY_JUAL')[t] + PROM[t] + W('L1.14.CKPN_BEBAN')[t] + 0.03 * R[(OG, CI)]['neto'][t] + E['jual'][t] + amk[t] + perp[t] for t in range(3)]
cek('L1.15.BEBAN_JUAL', bj, W('L1.15.BEBAN_JUAL'))
# lain-lain memuat beban riset
lain = [-RD[t] - v('L1.12.PROVISI_BEBAN', '', t) + v('L1.15.LAIN_LAIN', '', t) + W('L1.11.LABA_JUAL', 'a=kendaraan operasional')[t] for t in range(3)]
cek('L1.15.LAIN', lain, W('L1.15.LAIN'))
# aset dan liabilitas engine di modal kerja
aset10 = [sum(R[p]['abt'][t] + R[p]['asetkom'][t] for p in PL) for t in range(3)]
prov = []; pv = 0
for t in range(3): pv += v('L2.E10.BEBAN_RUGI_KONTRAK', '', t) - v('L2.E10.PAKAI_RUGI_KONTRAK', '', t); prov.append(pv)
liab10 = [sum(R[p]['muka'][t] for p in PL) + prov[t] for t in range(3)]
mka = [sum(W('L1.14.PIUTANG', 'c=' + c)[t] - W('L1.14.CKPN_SALDO', 'c=' + c)[t] for c in ['komisi transaksi platform', 'langganan konsumen', 'iklan tayang']) + E['asetops'][t] + aset10[t] + W('L1.12.PREPAID_SALDO')[t] for t in range(3)]
cek('L1.15.MK_ASET', mka, W('L1.15.MK_ASET'))
print('E12 neto', [round(x) for x in E['neto']], 'E12 hpp', [round(x) for x in E['hpp']], 'idle12', [round(x) for x in E['idle']])
print('\n'.join(ok) if ok else 'SEMUA COCOK (E12 dan simpul lapis umum)')
# investasi: hasil lepas register - capex register - kapitalisasi pengembangan
ok.clear()
cek('L1.15.AK_INVESTASI', [W('L1.11.KAS_LEPAS', 'a=kendaraan operasional')[t] - W('L1.11.CAPEX', 'a=klaster server baru')[t] - KAP[t] for t in range(3)], W('L1.15.AK_INVESTASI'))
cek('L1.15.PENY_TOTAL', [sum(W('L1.11.PENY', 'a=' + a)[t] for a in ['server dan perangkat jaringan', 'perangkat keamanan dan penyimpanan data', 'klaster server baru', 'kendaraan operasional', 'peralatan kantor']) + W('L1.12.PENY_ROU', 'l=ruang pusat data sewa')[t] + AM[t] for t in range(3)], W('L1.15.PENY_TOTAL'))
print('\n'.join(ok) if ok else 'investasi dan penyusutan COCOK')
