# Revisi 11 PRD-25: akun TB BIAYA_DISERAP dan kontrol TB (KEBIJAKAN bagian O). Dipanggil tulis.py sesudah hitung.py.
# Semua komponen diambil dari hitung.py (hitung tangan penyusun kunci); presisi penuh, tanpa pembulatan.
import json
AKUN_JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
POOL_OVH = {'OVH_LISTRIK': 'listrik pabrik', 'OVH_AIR': 'air dan utilitas', 'OVH_PEML_MESIN': 'pemeliharaan mesin',
            'OVH_PEML_BANG': 'pemeliharaan bangunan', 'OVH_RT_PABRIK': 'rumah tangga pabrik', 'OVH_MUTU': 'mutu dan sanitasi',
            'OVH_ASURANSI_PABRIK': 'asuransi pabrik'}

def tb11_bulan(t):
    """Komponen satu bulan (belum kumulatif)."""
    c = CO[t]['_']
    d = dict(upah=sum(CO[t][p]['upah']['tot'] for p in P), energi=sum(CO[t][p]['en']['tot'] for p in P),
             ovh=sum(CO[t][p]['ovh'] for p in P))
    d['serap'] = d['upah'] + d['energi'] + d['ovh']
    d['biaya_prod'] = sum(CO[t][p]['biaya'] for p in P)
    d['bahan'] = sum(BH[t][m]['use_rp'] for m in M)
    d['sdm_pabrik'] = sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK'))
    d['peny_pabrik'] = c['peny_pabrik'] if 'peny_pabrik' in c else c['peny_pabrik_fa'] + c['peny_pabrik_rou']
    d['ovh_sifat'] = {a: c['pool'][g_] + c['gerak'].get(g_, F(0)) for a, g_ in POOL_OVH.items()}
    d['idle'] = c['idle']
    d['hpp'] = sum(CO[t][p]['hpp'] for p in P); d['afk'] = sum(CO[t][p]['afk'] for p in P)
    d['lb'] = R[t]['lb']
    return d

TB11 = {}
def tb11_kum(t, kunci, sub=None):
    x_ = [tb11_bulan(u) for u in T[:T.index(t) + 1]]
    return sum((d[kunci] if sub is None else d[kunci][sub]) for d in x_)

def tb11_serap(t):
    """Saldo BIAYA_DISERAP akhir bulan: kumulatif, kredit negatif."""
    return -tb11_kum(t, 'serap')

def tb11_kontrol(t, akun, tambahan=None):
    """Kontrol bagian O. akun = saldo yang ditulis ke kunci (presisi penuh); tambahan = akun laba rugi yang dihitung tetapi tidak ditulis."""
    x = R[t]; semua = dict(akun)
    for a, nilai in (tambahan or {}).items():
        assert a not in semua, a
        semua[a] = nilai
    neraca = sum(F(v_) for a, v_ in semua.items() if AKUN_JENIS[a] in ('aset', 'liabilitas', 'ekuitas'))
    oci = x.get('akum_oci', F(0)) if 'AKUM_OCI' not in semua else F(0)
    k_neraca = neraca - x['sl'] - oci                                   # SALDO_LABA dan AKUM_OCI kredit
    lr = sum(F(v_) for a, v_ in semua.items() if AKUN_JENIS[a] in ('beban', 'pendapatan'))
    lb = tb11_kum(t, 'lb'); idle = tb11_kum(t, 'idle')
    k_lr = lr - (-lb + idle)
    sifat = (tb11_kum(t, 'sdm_pabrik') + tb11_kum(t, 'peny_pabrik') + sum(F(semua[a]) for a in POOL_OVH) + F(semua['ENERGI']) - idle)
    k_serap = -F(semua['BIAYA_DISERAP']) - sifat
    pers0 = sum(CO[T[0]][p]['wip0'] + CO[T[0]][p]['fg0'] for p in P)
    pers1 = sum(CO[t][p]['wip1'] + CO[t][p]['fg1'] for p in P)
    k_hpp = (tb11_kum(t, 'hpp') + tb11_kum(t, 'afk')) - (tb11_kum(t, 'bahan') - F(semua['BIAYA_DISERAP']) - (pers1 - pers0))
    k_prod = tb11_kum(t, 'biaya_prod') - tb11_kum(t, 'bahan') + F(semua['BIAYA_DISERAP'])
    for nama, sel in (('neraca', k_neraca), ('laba rugi', k_lr), ('diserap', k_serap), ('hpp', k_hpp), ('biaya produksi', k_prod)):
        assert sel == 0, (t, nama, float(sel))
    b = tb11_bulan(t)
    TB11[t] = {k_: float(v_) for k_, v_ in dict(upah=b['upah'], energi=b['energi'], ovh=b['ovh'], serap=b['serap'], saldo=F(semua['BIAYA_DISERAP']),
               lr=lr, lb=lb, idle=idle, sifat=sifat, hpp=tb11_kum(t, 'hpp') + tb11_kum(t, 'afk'), bahan=tb11_kum(t, 'bahan'),
               dpers=pers1 - pers0, neraca=k_neraca).items()}

def tb11_simpan():
    json.dump(TB11, open('/home/claude/skenario_prd25/kunci/tb11.json', 'w'), indent=1)
