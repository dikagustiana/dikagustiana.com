# Membangkitkan KUNCI.md OPS-73 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops73/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(f): return ' / '.join(f(t) for t in T)
c = C12[0]
PL = [(OB, LK), (OT, LK), (OG, IK)]
SING = {OB: 'bulanan', OT: 'tahunan', OG: 'gratis'}

w('# KUNCI OPS-73: platform digital terpadu (marketplace, langganan, iklan), REKAAN')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-73 dan `masukan/` yang sudah ditetapkan, tanpa melihat rumus registry, paket, atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Skrip: `/home/claude/skenario_ops73/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah platform digital rekaan menjalankan dua bisnis dalam satu entitas. **Marketplace (E12)** mempertemukan pembeli dan merchant: platform berperan **agen** (pendapatan hanya komisi 4,5% dari nilai transaksi dan biaya layanan Rp 1.000 per transaksi), pelanggan menurut kontraknya adalah **merchant**, sehingga insentif kepada merchant mengurangi pendapatan sedangkan voucher pembeli dan poin menjadi beban promo. Uang pembeli yang dibayar tunai menjadi dana titipan di rekening penampung; 5% transaksi ditagihkan kepada pembeli korporat berkredit. Platform juga memungut pajak atas nama pihak lain dan menyimpan saldo dompet pengguna.')
w()
w('**Langganan dan iklan (E10)** menjual dua paket berbayar (bulanan dan tahunan, keduanya prabayar penuh) di kanal langganan konsumen, dan menayangkan iklan kepada pengguna gratis di kanal iklan tayang (pascabayar, tarif berjenjang per tayang). Tim teknologi dan layanan (kelompok LANGSUNG) dipikul bersama: 45% ke marketplace, 55% ke langganan; bagian langganan dibagi menurut jam ke operasi layanan, riset, pengembangan (75% dikapitalisasi menjadi perangkat lunak), dan pemeliharaan. Sebagian voucher langganan dijual lewat checkout marketplace; komisi atas voucher itu (3% pendapatan neto kanal komisi) adalah penjualan internal yang dieliminasi.')
w()
w('Januari: inflasi 0,4%, klaster server baru mulai dibangun, utilisasi kedua engine di atas normal. Februari: bulan pendek, upah naik 4%, gangguan layanan 150 menit memicu kredit SLA, transaksi marketplace turun sehingga ada beban kapasitas menganggur E12, sewa ruang pusat data dimulai, provisi kontrak merugi dibentuk, pesangon dibayar. Maret: kapasitas komputasi diperluas sehingga utilisasi E10 turun dan timbul beban menganggur E10, 60% perangkat lunak dalam pengembangan dirilis, klaster server siap pakai, kendaraan dilepas, THR, PPh 29, dan dividen dibayar.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], n0(V('L1.1.HARI_LIBUR', t)), n0(HK[t]), pc(V('L1.1.INFLASI', t)), q(IINF[t], 9), pc(V('L1.1.NAIK_UPAH', t)), q(IUPAH[t])] for t in T])
w('Skenario L1.17 kosong. Tidak ada valas. Uang muka pelanggan dan pemasok lapis umum kosong.')
w()
w('### Marketplace (E12), satu kanal `komisi transaksi platform`')
tb(['Butir', 'Jan / Feb / Mar'], [
    ['Peran / pelanggan menurut kontrak', f"{peran(c)} / {plg(c)}"],
    ['Transaksi selesai', tri(lambda t: n0(V('L3.OPS73.VOL_JUAL_E12', t, c=c)))],
    ['Nilai transaksi rata-rata', tri(lambda t: n0(V('L3.OPS73.HARGA_E12', t, c=c)))],
    ['Tingkat komisi / biaya layanan per transaksi', f"{pc(V('L3.OPS73.TAKE_RATE_E12', c=c))} / {n0(V('L2.E12.LAYANAN_UNIT', c=c))}"],
    ['Pembatalan / porsi komisi dibalik', f"{pc(V('L3.OPS73.REFUND_PCT_E12', c=c))} / {pc(V('L3.OPS73.PORSI_KOMISI_BALIK_E12', c=c))}"],
    ['Poin terbit / ditebus / kedaluwarsa', f"{pc(V('L2.E12.POIN_PCT', c=c))} / {pc(V('L2.E12.TEBUS_POIN_PCT', c=c))} / {pc(V('L2.E12.HANGUS_POIN_PCT', c=c))}"],
    ['Promo pembeli', tri(lambda t: pc(V('L3.OPS73.PROMO_PCT_E12', t, c=c)))],
    ['Insentif merchant', pc(V('L3.OPS73.INSENTIF_MITRA_PCT_E12', c=c))],
    ['Beban penjualan khusus', tri(lambda t: n0(V('L2.E12.BEBAN_JUAL_LAIN', t, c=c)))],
    ['Porsi kredit / hari refund / hari titip / hari utang mitra', f"{pc(V('L2.E12.PORSI_KREDIT', c=c))} / {n0(V('L2.E12.HARI_REFUND', c=c))} / {n0(V('L3.OPS73.HARI_TITIP_E12', c=c))} / {n0(V('L3.OPS73.HARI_UTANG_PEMASOK_E12', c=c))}"],
    ['Porsi penampung', q(V('L3.OPS73.PORSI_PENAMPUNG_E12', c=c))],
    ['Dompet: porsi / hari', f"{pc(V('L3.OPS73.DOMPET_PCT_E12', c=c))} / {n0(V('L3.OPS73.HARI_DOMPET_E12', c=c))}"],
    ['Pungutan: persen / hari ditahan', f"{pc(V('L3.OPS73.PUNGUTAN_PCT_E12', c=c))} / {n0(V('L3.OPS73.HARI_SETOR_PUNGUTAN_E12', c=c))}"],
    ['Biaya kartu / kompensasi / penipuan', f"{pc(V('L3.OPS73.KARTU_PCT_E12', c=c))} / {pc(V('L2.E12.KOMP_PCT', c=c))} / {pc(V('L3.OPS73.FRAUD_PCT_E12', c=c))}"],
    ['Jam layanan / jam sistem per transaksi / luas', f"{q(V('L3.OPS73.JAM_LAYANAN_UNIT_E12', c=c))} / {q(V('L2.E12.JAM_SISTEM_UNIT', c=c))} / {n0(V('L2.E12.LUAS_KANAL', c=c))} m²"],
    ['Porsi penjualan internal', pc(V('L2.E12.PORSI_INTERNAL', c=c))],
    ['Tenaga lepas harian / jam kerja per hari / tarif jam (Des 2026)', f"{n0(HC_H)} / {n0(JK)} / {n0(TJH)}"],
    ['Utilisasi kapasitas normal E12', pc(V('L2.E12.KAP_NORMAL'))],
    ['Pool dasar 4..9 (sistem, pusat layanan, gerbang, platform, jaminan, ruang)', ', '.join(n0(V(POOL12_DASAR_ID[g])) for g in G12[3:])],
    ['Tarif pool sistem per transaksi / pusat layanan per jam', f"{n0(V('L2.E12.POOL_SISTEM_TARIF'))} / " + tri(lambda t: n0(V('L2.E12.POOL_PUSAT_LAYANAN_TARIF', t)))],
    ['Porsi variabel: upah tidak langsung / sistem / pusat layanan', ' / '.join(pc(V('L2.E12.POOL_VAR_PCT', g=g)) for g in (G12[0], G12[3], G12[4]))]])
w('Saldo awal E12: ' + ', '.join(f"{k_} {n0(S0(id_, f'c={c}'))}" for k_, id_ in (('poin', 'L2.E12.LIAB_POIN'), ('piutang refund', 'L2.E12.PIUT_REFUND'),
    ('dana titipan', 'L2.E12.DANA_TITIPAN'), ('utang mitra', 'L2.E12.UTANG_PEMASOK'), ('kas dibatasi', 'L2.E12.KAS_DIBATASI_E'),
    ('pungutan', 'L2.E12.UTANG_PUNGUTAN'), ('dompet', 'L2.E12.LIAB_DOMPET'))) + '. Blok, deposit, kasbon, dana jamaah, uang muka pembeli nol.')
w()
w('### Langganan dan iklan (E10)')
tb(['Butir', 'bulanan', 'tahunan prabayar', 'pengguna gratis (iklan)'], [
    ['Pelanggan awal'] + [n0(S0('L2.E10.PEL_AKHIR', f'o={o}|c={cc}')) for o, cc in PL],
    ['Pelanggan baru Jan/Feb/Mar'] + [tri(lambda t, o=o, cc=cc: n0(V('L3.OPS73.PEL_BARU_E10', t, o=o, c=cc))) for o, cc in PL],
    ['Tingkat berhenti'] + [tri(lambda t, o=o: pc(V('L3.OPS73.CHURN_PCT_E10', t, o=o))) for o, cc in PL],
    ['Porsi bulan pelanggan baru ditagih'] + [pc(V('L3.OPS73.PORSI_AKTIF_BARU_E10', o=o)) for o, cc in PL],
    ['Harga paket'] + [tri(lambda t, o=o, cc=cc: n0(V('L3.OPS73.ARPU_E10', t, o=o, c=cc))) for o, cc in PL],
    ['Tayang per pengguna'] + [tri(lambda t, o=o, cc=cc: n0(V('L3.OPS73.VOL_PEL_E10', t, o=o, c=cc))) for o, cc in PL],
    ['Diskon'] + [tri(lambda t, o=o, cc=cc: pc(V('L3.OPS73.DISKON_PCT_E10', t, o=o, c=cc))) for o, cc in PL],
    ['Menit henti / target / tarif kredit'] + [f"{tri(lambda t, o=o: n0(V('L3.OPS73.MENIT_HENTI_E10', t, o=o)))} / {n0(V('L3.OPS73.MENIT_TARGET_E10', o=o))} / {n0(V('L3.OPS73.TARIF_KREDIT_E10', o=o))}" for o, cc in PL],
    ['Porsi prabayar / hari cakupan / porsi kedaluwarsa'] + [f"{q(V('L3.OPS73.PORSI_PRABAYAR_E10', o=o))} / {n0(V('L3.OPS73.HARI_MUKA_E10', o=o))} / {pc(V('L3.OPS73.PORSI_KEDALUWARSA_E10', o=o))}" for o, cc in PL],
    ['Hari pemakaian belum ditagih'] + [n0(V('L3.OPS73.HARI_BELUM_TAGIH_E10', o=o)) for o, cc in PL],
    ['Saldo prabayar awal / belum ditagih awal'] + [f"{n0(S0('L2.E10.SALDO_MUKA', f'o={o}|c={cc}'))} / {n0(S0('L2.E10.ASET_BELUM_TAGIH', f'o={o}|c={cc}'))}" for o, cc in PL],
    ['Umur pelanggan / komisi per pelanggan baru / aset komisi awal'] + [f"{n0(V('L3.OPS73.UMUR_PELANGGAN_E10', o=o))} / {n0(V('L2.E10.KOMISI_UNIT', o=o, c=cc))} / {n0(S0('L2.E10.ASET_KOMISI', f'o={o}|c={cc}'))}" for o, cc in PL],
    ['Porsi perpanjangan / komisi perpanjangan'] + [f"{pc(V('L2.E10.PORSI_PERPANJANG', o=o))} / {n0(V('L2.E10.KOMISI_PERP_UNIT', o=o))}" for o, cc in PL],
    ['Pemakaian hosting / verifikasi / moderasi per pelanggan'] + [' / '.join(q(V('L3.OPS73.PAKAI_BIAYA_E10', o=o, y=y)) for y in Y10) for o, cc in PL],
    ['Tiket per pelanggan / biaya per tiket (Des 2026)'] + [f"{q(V('L3.OPS73.TIKET_PER_PEL_E10', o=o))} / {n0(V('L3.OPS73.BIAYA_TIKET_E10', o=o))}" for o, cc in PL],
    ['Muatan kapasitas per pelanggan'] + [q(V('L3.OPS73.MUATAN_PEL_E10', o=o)) for o, cc in PL],
    ['Jam tenaga layanan / jam server Jan/Feb/Mar'] + [f"{n0(V('L3.OPS73.JAM_ORANG_PLAN_E10', o=o))} / {tri(lambda t, o=o: n0(V('L3.OPS73.JAM_MESIN_PLAN_E10', t, o=o)))}" for o, cc in PL]])
w('Harga per satuan biaya: ' + ', '.join(f"{y} {n0(V('L3.OPS73.HARGA_BIAYA_E10', y=y))}" for y in Y10) +
  '. Jenjang tayang: dasar 0–100 bertarif 12, volume mulai 100 tanpa batas bertarif 8. Kapasitas segmen ' + tri(lambda t: n0(V('L3.OPS73.KAP_JARINGAN_E10', t, w=SEG[0]))) +
  f"; utilisasi normal {pc(V('L3.OPS73.KAP_NORMAL_E10'))}. Pool dasar 5..8: " + ', '.join(n0(V(POOL10_DASAR_ID[g])) for g in G10[4:]) +
  f"; tarif pusat data {n0(V('L2.E10.POOL_PUSAT_DATA_TARIF'))} per jam server, pemeliharaan platform {n0(V('L2.E10.POOL_PEML_PLATFORM_TARIF'))} per pelanggan ditagih; porsi variabel pusat data 40%, pemeliharaan platform 30%, upah tidak langsung 10%. "
  'Jam fase riset / pengembangan / pemeliharaan: ' + tri(lambda t: '–'.join(n0(V('L3.OPS73.JAM_FASE_E10', t, h=h)) for h in H10)) +
  '; jam operasi ' + tri(lambda t: n0(V('L3.OPS73.JAM_OPERASI_E10', t))) + '; porsi kapitalisasi pengembangan 75%; porsi rilis ' + tri(lambda t: pc(V('L3.OPS73.PORSI_RILIS_E10', t))) +
  f"; umur manfaat 36 bulan; perangkat lunak awal: dalam pengembangan {n0(S0('L2.E10.ASET_PL_DEV'))}, siap pakai {n0(S0('L2.E10.ASET_PL_SIAP'))}. Provisi kontrak merugi: tambah Feb 90.000.000, pakai Mar 30.000.000. Biaya pasokan: volume voucher " +
  tri(lambda t: q(V('L2.E10.VOL_DISTRIBUSI', t))) + ' × Rp 2.000. Porsi biaya bersama E12 45%, E10 55%.')
w()
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Faktor THR / bonus', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n0(SD[T[0]][k]['hc']), n0(V('L1.9.GAJI_POKOK', k=k) + V('L1.9.TUNJANGAN', k=k)), pc(V('L1.9.LEMBUR_PCT', k=k)),
     f"{q(V('L1.9.FAKTOR_THR', k=k))} / {q(V('L1.9.FAKTOR_BONUS', k=k))}", n0(S0('L1.9.UTANG_THR', f'k={k}')),
     n0(S0('L1.9.UTANG_GAJI', f'k={k}')), n0(S0('L1.9.UTANG_BPJS', f'k={k}'))] for k in K])
w(f"THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BON}. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar {n0(HBG)}, BPJS {n0(HBB)}, akrual {n0(HAKR)}. Imbalan kerja 45.000.000 per bulan; pesangon Feb 80.000.000; kerugian pengukuran kembali Mar 25.000.000.")
w()
w('Beban umum dasar per bulan (departemen keuangan dan umum): ' + ', '.join(f"{g.lower()} {n0(V(f'L1.10.{g}_DASAR', d=DEPT[0]))}" for g in GA_ID if V(f'L1.10.{g}_DASAR', d=DEPT[0])) +
  '. Biaya bersama entitas lain 400.000.000 × porsi 25%. Promosi dasar ' + tri(lambda t: n0(V('L1.8.PROMOSI_DASAR', t))) + '; komisi dibayar 3% pendapatan neto kanal iklan tayang. DSO / cadangan / porsi kena PPN: ' +
  '; '.join(f"{cc} {n0(V('L1.14.DSO', c=cc))} hari / {pc(V('L1.14.CKPN_PCT', c=cc))} / {pc(V('L1.13.PORSI_KENA_PPN', c=cc))}" for cc in C_L1) +
  '. DPO bahan 30, DPO lain 30. PPN 11%, porsi PPN masukan 90%, PPh 22%, koreksi fiskal 60.000.000 per bulan, PPh 25 700.000.000 per bulan, PPh 29 Mar 600.000.000, pajak tangguhan 350/365/380 juta, dividen Mar 5.000.000.000. Pendapatan bunga 30.000.000 per bulan; lain-lain Mar 20.000.000; provisi umum beban Feb 120.000.000, pakai Mar 40.000.000.')
w()
tb(['Aset', 'Tujuan', 'Umur', 'Nilai sisa', 'Mulai', 'Harga awal', 'Akum awal', 'Peristiwa'],
   [[a, AS[a]['tuj'], n0(AS[a]['umur']), n0(AS[a]['sisa']), AS[a]['tgl'] or ('siap ' + str(AS[a]['siap'])), n0(AS[a]['h0']), n0(AS[a]['ak0']),
     ('capex ' + tri(lambda t, a=a: n0(V('L1.11.CAPEX', t, a=a))) if AS[a]['siap'] else '') + (f"dilepas {AS[a]['lepas']} seharga {n0(V('L1.11.HASIL_JUAL', AS[a]['lepas'], a=a))}" if AS[a]['lepas'] else '')] for a in A])
w(f"Sewa `{SEWA}` (PABRIK) mulai {SEWA_MULAI}, {SEWA_MASA} bulan, Rp {n0(PMT)} di muka, diskonto 12% setahun: nilai kini = {n0(PMT)} × (1 − 1,01^−36) ÷ 0,01 × 1,01 = {q(PV, 2)}. Biaya dibayar di muka awal {n0(PRE0)} ÷ 12; pembayaran Jan 900.000.000 ÷ 12. Kredit investasi awal {n0(O['ki'])}, bunga 9,5%, angsuran 400.000.000 per bulan; rekening koran plafon 10.000.000.000, bunga 11%, kas minimum 5.000.000.000.")
w()

w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    e = EN[t][c]; co = CO[t][c]; c12 = CO[t]['_']; x10 = CE[t]; x = R[t]; D = DAYS[t]; I = IINF[t]
    w(); w(f'### {NB[t]} 2027 (hari kalender {D}, hari kerja {n0(HK[t])}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w(); w('**E12 pendapatan (K-11..K-16).**')
    w(f"- NTB = {n0(e['unit'])} × {n0(e['harga'])} = {n0(e['ntb'])}. Komisi = NTB × 4,5% = {n0(e['komisi'])}. Biaya layanan = {n0(e['unit'])} × 1.000 = {n0(e['lay'])}.")
    w(f"- Refund = NTB × 2,5% = {q(e['refund'], 2)}; komisi batal = refund × 4,5% × 100% = {q(e['kbatal'], 2)}; komisi neto = {q(e['kneto'], 2)}.")
    w(f"- Poin: awal {q(e['poin0'], 2)}; terbit = NTB × 0,2% = {n0(e['terbit'])}; ditebus = awal × 30% = {q(e['tebus'], 2)}; kedaluwarsa = awal × 2% = {q(e['hangus_poin'], 2)}; akhir {q(e['poin'], 2)}.")
    w(f"- Pendapatan sebelum imbalan = komisi + layanan + poin kedaluwarsa − komisi batal = {q(e['pend_seb'], 2)}. Insentif merchant = NTB × 0,4% = {n0(e['mitra'])} (kanal MERCHANT) = pengurang (batas tidak mengikat). Pendapatan neto = {q(e['neto'], 2)}.")
    w(f"- Beban promo = promo (NTB × {pc(V('L3.OPS73.PROMO_PCT_E12', t, c=c))} = {n0(e['promo'])}) + poin terbit = {q(e['beban_promo'], 2)}. Penjualan internal = neto × 3% = {q(e['internal'], 4)}.")
    w(); w('**E12 dana pelanggan (K-20..K-27a).**')
    w(f"- Tagihan kredit = (NTB − refund + layanan) × 5% = {q(e['tagih'], 2)}; penerimaan tunai = (NTB + layanan) × 95% = {n0(e['terima'])}.")
    w(f"- PPN di dalam tagihan kredit = dasar PPN keluaran {q(e['dasar_ppn_k'], 2)} (komisi neto + layanan, × 97%) × 5% × {pc(V('L1.13.PORSI_KENA_PPN', t, c=c))} × 11% = {q(e['ppn_kredit'], 2)}. Tagihan kredit sesudah eliminasi = × 97% = {q(e['tagih_elim'], 2)}; dasar piutang = {q(e['piut_bruto'], 2)}.")
    w(f"- Refund dibayar = refund × 95% = {q(e['bayar_ref'], 2)}; piutang refund = × 7 ÷ {D} = {q(e['piut_ref'], 2)}; dikonfirmasi = {q(e['pr0'], 2)} + dibayar − akhir = {q(e['konf'], 2)}.")
    w(f"- Dana titipan: diterima = NTB × 95% = {n0(e['diterima'])}; komisi dipotong = komisi neto × 95% = {q(e['dipotong'], 2)}; target = (diterima − dipotong) × 5 ÷ {D} = {q(e['target_t'], 2)}; setoran ke mitra = {q(e['ti0'], 2)} + diterima − dikonfirmasi − dipotong − target = {q(e['setor_t'], 2)}; saldo akhir = target.")
    w(f"- Utang kepada mitra: kewajiban baru = (NTB − refund − komisi neto) × 5% = {q(e['baru'], 2)}; saldo = × 10 ÷ {D} = {q(e['up'], 2)}; setoran = {q(e['setor_p'], 2)}.")
    w(f"- Kas dibatasi = {q(e['kd0'], 2)} + (diterima − setoran − dipotong − refund dibayar) = {q(e['kasdib'], 2)} (= dana titipan − piutang refund).")
    w(f"- Dompet = NTB × 15% × 10 ÷ {D} = {q(e['dompet'], 2)}. Pungutan dipungut = NTB × 0,2% = {n0(e['pung_in'])}; utang pungutan = × 15 ÷ {D} = {q(e['pung'], 2)}; setoran = {q(e['setor_pg'], 2)}.")
    w(); w('**SDM (K-50..K-58).**')
    tb(['Kelompok', 'Dasar upah', 'Gaji + lembur', 'Upah harian', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'Utang bonus akhir'],
       [[k, q(SD[t][k]['dasar'], 2), q(SD[t][k]['gaji'], 2), q(SD[t][k]['harian'], 2), q(SD[t][k]['thr'], 2), q(SD[t][k]['bon'], 2), q(SD[t][k]['bpjs'], 2),
         q(SD[t][k]['tot'], 2), q(SD[t][k]['ug'], 2), q(SD[t][k]['ub'], 2), q(SD[t][k]['thr_ak'], 2), q(SD[t][k]['bon_ak'], 2)] for k in K])
    w(f"Upah harian = {n0(HC_H)} × {n0(JK)} × {n0(HK[t])} × {n0(TJH)} × {q(IUPAH[t])}. Utang gaji = (gaji + upah harian) × {n0(HBG)} ÷ {D}; utang BPJS = BPJS × {n0(HBB)} ÷ {D}.")
    w(); w('**E12 layanan, pool, beban pokok (K-30..K-37).**')
    w(f"- Jam layanan = {n0(e['unit'])} × 0,0135 = {q(e['jam'])}. Jam tersedia = ({n0(SD[t]['LANGSUNG']['hc'])} × 45% + {n0(HC_H)}) × {n0(JK)} × {n0(HK[t])} = {q(c12['tersedia'])}. Utilisasi = {q(c12['util'], 6)}; faktor serap = min(1; utilisasi ÷ 65%) = {q(c12['fs'], 9)}.")
    tb(['Pool E12', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Ke kanal'],
       [[g, q(c12['pool'][g], 2), q(c12['var'][g], 2), q(c12['tet'][g], 2), q(c12['serap'][g], 2), q(co['alok'][g], 2)] for g in G12])
    w(f"- Bagian mengikuti kegiatan: sistem = 350 × {n0(e['unit'])} × {q(I, 9)} = {q(c12['gerak'][G12[3]], 2)}; pusat layanan = {n0(V('L2.E12.POOL_PUSAT_LAYANAN_TARIF', t))} × {q(e['jam'])} × {q(I, 9)} = {q(c12['gerak'][G12[4]], 2)}. Overhead kanal = {q(co['ovh'], 2)}; beban kapasitas menganggur E12 = {q(c12['idle'], 2)}.")
    w(f"- Upah layanan kanal = biaya SDM LANGSUNG × 45% = {q(co['upah'], 2)}. Biaya pembayaran = penerimaan tunai × 0,7% = {q(e['kartu'], 2)}; kompensasi = NTB × 0,02% = {q(e['komp'], 2)}; penipuan = NTB × 0,06% = {q(e['fraud'], 2)}.")
    w(f"- Biaya langsung kanal = {q(co['bl'], 2)}; beban pokok E12 = biaya langsung + menganggur = {q(c12['hpp'], 2)}.")
    w(); w('**E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-223).**')
    rows = []
    for o, cc in PL:
        p = E10[t][(o, cc)]
        rows.append([SING[o], q(p['pel0'], 2), q(p['henti'], 2), q(p['baru'], 2), q(p['pel'], 2), q(p['tagih_pel'], 2), q(p['tetap'], 2),
                     q(p['pakai'], 2), q(p['diskon'], 2), q(p['sla'], 2), q(p['kedaluwarsa'], 2), q(p['neto'], 2)])
    tb(['Paket', 'Awal', 'Berhenti', 'Baru', 'Akhir', 'Ditagih', 'Paket tetap', 'Pemakaian', 'Diskon', 'Kredit SLA', 'Kedaluwarsa', 'Pendapatan neto'], rows)
    pg = E10[t][(OG, IK)]
    w(f"- Ditagih = awal − berhenti + baru × 50%. Tagihan iklan per pengguna = 12 × {q(pg['jj'][JJ[0]]['sat'])} + 8 × {q(pg['jj'][JJ[1]]['sat'])} = {q(pg['tagih_unit'])}; pemakaian = ditagih × tagihan per pengguna.")
    w(f"- Kredit SLA = max(0; menit henti − 45) × 3 × ditagih (menit henti lebih {q(E10[t][(OB, LK)]['menit_lebih'])}). Neto = paket tetap + pemakaian + kedaluwarsa − diskon − kredit SLA.")
    rows = []
    for o, cc in PL:
        p = E10[t][(o, cc)]
        rows.append([SING[o], q(p['muka0'], 2), q(p['diakui'], 2), q(p['target_m'], 2), q(p['kas_muka'], 2), q(p['muka'], 2), q(p['btag0'], 2),
                     q(p['btag'], 2), q(p['tagihan'], 2), q(p['kom_kap'], 2), q(p['amort_kom'], 2), q(p['akom'], 2), q(p['kom_perp'], 2)])
    tb(['Paket', 'Prabayar awal', 'Diakui dari prabayar', 'Target', 'Kas diterima di muka', 'Prabayar akhir', 'Belum ditagih awal', 'Belum ditagih akhir',
        'Tagihan terbit', 'Komisi dikapitalisasi', 'Amortisasi komisi', 'Aset komisi akhir', 'Komisi perpanjangan'], rows)
    w(f"- Target prabayar = diakui × hari cakupan ÷ {D}; kas diterima = target − awal + diakui + kedaluwarsa. Belum ditagih = pendapatan pascabayar × 12 ÷ {D}. Tagihan terbit = neto − diakui − kedaluwarsa − kenaikan belum ditagih. Amortisasi = aset awal ÷ umur; perpanjangan = pelanggan awal × porsi × tarif.")
    w(); w('**E10 biaya (K-229..K-237).**')
    w(f"- Biaya SDM teknologi = SDM LANGSUNG {q(SD[t]['LANGSUNG']['tot'], 2)} × 55% = {q(x10['sdm_e10'], 2)}; jam = {n0(x10['jam_ops'])} + " + ' + '.join(n0(x10['jam_fase'][h]) for h in H10) +
      f" = {n0(x10['jam_tot'])}; biaya per jam = {q(x10['biaya_jam'], 6)}.")
    w(f"- Dikapitalisasi = {n0(x10['jam_fase'][H10[1]])} × biaya per jam × 75% = {q(x10['kapital'], 2)}; beban penelitian dan pengembangan = ({n0(x10['jam_fase'][H10[0]])} + {n0(x10['jam_fase'][H10[1]])} × 25% + {n0(x10['jam_fase'][H10[2]])}) × biaya per jam = {q(x10['rd'], 2)}; pool 1 = {n0(x10['jam_ops'])} × biaya per jam = {q(x10['sdm_ops'], 2)}.")
    w(f"- Perangkat lunak: rilis = ({q(x10['dev0'], 2)} + dikapitalisasi) × {pc(x10['porsi_rilis'])} = {q(x10['rilis'], 2)}; dalam pengembangan akhir {q(x10['pl_dev'], 2)}; amortisasi = {q(x10['siap0'], 2)} ÷ 36 = {q(x10['amort_pl'], 2)}; siap pakai akhir {q(x10['pl_siap'], 2)}.")
    w(f"- Biaya per pemakaian = ditagih per paket × (8×150 + 0,02×2.500 + 0,1×300 = 1.280 untuk kedua paket berbayar; 2,5×150 + 0,01×2.500 + 0,3×300 = 490 untuk gratis): " +
      ', '.join(f"{SING[o]} {q(x10['biaya_pakai'][o], 2)}" for o in O10) + '. Dukungan = ditagih × tiket × biaya × indeks inflasi: ' + ', '.join(f"{SING[o]} {q(x10['dukungan'][o], 2)}" for o in O10) + '.')
    w(f"- Beban segmen = {q(x10['beban_seg'][SEG[0]], 2)} (berbayar × 1 + gratis × 0,3); utilisasi = ÷ {n0(x10['kap_seg'][SEG[0]])} = {q(x10['util'], 9)}; faktor serap = min(1; ÷ 75%) = {q(x10['fs'], 9)}.")
    tb(['Pool E10', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap'] + [SING[o] for o in O10],
       [[g, q(x10['pool'][g], 2), q(x10['var'][g], 2), q(x10['tet'][g], 2), q(x10['serap'][g], 2)] + [q(x10['alok'][o][g], 2) for o in O10] for g in G10])
    w(f"- Bagian mengikuti kegiatan: pusat data = 12.000 × {n0(x10['btot']['server'])} jam server × {q(I, 9)} = {q(x10['gerak'][G10[4]], 2)}; pemeliharaan platform = 25 × {q(x10['btot']['pel'], 2)} × {q(I, 9)} = {q(x10['gerak'][G10[6]], 2)}, dibagi menurut jam server dan pelanggan ditagih.")
    tb(['Paket', 'Overhead (alokasi + kegiatan)', 'Beban pokok langsung'], [[SING[o], q(x10['ovh'][o], 2), q(x10['hpp_o'][o], 2)] for o in O10])
    w(f"- Beban pokok E10 = langsung {q(sum(x10['hpp_o'].values()), 2)} + pasokan ({q(x10['vol_dist'])} × 2.000 = {q(x10['pasokan'], 2)}) + amortisasi perangkat lunak {q(x10['amort_pl'], 2)} + menganggur {q(x10['idle'], 2)} + provisi kontrak merugi {q(x10['rugi_tambah'], 2)} = {q(x10['hpp'], 2)}.")
    w(); w('**Laba rugi (K-100, K-242).**')
    w(f"- Pendapatan bersih = neto E12 {q(R[t]['neto_c'][KTP], 2)} + langganan {q(R[t]['neto_c'][LK], 2)} + iklan {q(R[t]['neto_c'][IK], 2)} − penjualan internal {q(x['internal'], 2)} = {q(x['pend'], 2)}.")
    w(f"- Beban pokok = E12 {q(x['hpp12'], 2)} + E10 {q(x['hpp10'], 2)} − internal = {q(x['hpp'], 2)}. Laba kotor = {q(x['pend'] - x['hpp'], 2)}.")
    w(f"- Beban penjualan = komisi iklan 3% {q(x['komisi'], 2)} + promosi {q(x['promosi'], 2)} + SDM JUAL {q(SD[t]['JUAL']['tot'], 2)} + penyusutan JUAL {q(x['peny_jual'], 2)} + kerugian piutang {q(x['bck'], 2)} + beban promo E12 {q(x['beban_promo'], 2)} + khusus E12 {q(x['jual_khusus'], 2)} + amortisasi komisi {q(CE[t]['amort_kom'], 2)} + perpanjangan {q(CE[t]['kom_perp'], 2)} = {q(x['bj'], 2)}.")
    w(f"- Beban umum = beban tunai {q(x['ga_tot'], 2)} + SDM UMUM {q(SD[t]['UMUM']['tot'], 2)} + penyusutan UMUM {q(x['peny_umum'], 2)} + imbalan kerja {q(x['imbal'], 2)} + amortisasi dibayar di muka {q(PP[t]['amort'], 2)} + biaya bersama {q(x['bersama'], 2)} = {q(x['bu'], 2)}.")
    w(f"- Lain-lain = laba pelepasan {q(x['laba_lepas'], 2)} + lain {q(x['lain_in'], 2)} − provisi {q(x['prov_b'], 2)} − penelitian dan pengembangan {q(CE[t]['rd'], 2)} = {q(x['lain'], 2)}. Laba usaha = {q(x['ebit'], 2)}. Penyusutan total = register {q(x['peny_reg'], 2)} + hak guna {q(LS[t]['peny'], 2)} + perangkat lunak {q(CE[t]['amort_pl'], 2)} = {q(x['peny_tot'], 2)}; EBITDA = {q(x['ebitda'], 2)}.")
    w(f"- Keuangan = bunga kredit {q(x['bunga_ki'], 2)} + rekening koran {q(x['bunga_rk'], 2)} + bunga sewa {q(LS[t]['bunga'], 2)} − pendapatan bunga {q(x['pdpt_bunga'], 2)} = {q(x['keu'], 2)}. Laba sebelum pajak = {q(x['lsp'], 2)}.")
    w(f"- PPh tahun berjalan = (laba kumulatif {q(x['lsp_ytd'], 2)} + koreksi kumulatif {q(x['kor_ytd'], 2)}) × 22% = {q(x['pph_ytd'], 2)}; beban bulan ini = {q(x['pph'], 2)}. Pajak tangguhan = {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}. Laba bersih = {q(x['lb'], 2)}; OCI = {n0(x['oci'])}.")
    w(); w('**Pajak dan modal kerja (K-80..K-96).**')
    w(f"- PPN keluaran = [E12 (komisi neto + layanan) × 97% + langganan (kas diterima di muka) + iklan (tagihan terbit)] × 11% = {q(x['ppn_k'], 2)}.")
    w(f"- Dasar pembelian non-bahan = beban tunai {q(x['ga_tot'], 2)} + overhead tunai E12 {q(c12['tunai'], 2)} + overhead tunai E10 {q(x10['tunai'], 2)} + promosi + khusus E12 + perpanjangan E10 = {q(x['dasar_lain'], 2)}. Pembelian engine bersih = pasokan − internal = {q(x['beli_bersih'], 2)}. PPN masukan = (dasar + capex {n0(x['capex'])}) × 11% × 90% = {q(x['ppn_m'], 2)}.")
    w(f"- Saldo PPN = {q(x['ppn_awal'], 2)} + keluaran − masukan − setoran {q(x['setor'], 2)} = {q(x['ppn_akhir'], 2)}. Utang PPh = {q(x['pph_awal'], 2)} + beban − PPh 25 − PPh 29 = {q(x['pph_akhir'], 2)}.")
    w(f"- Piutang = tagihan termasuk PPN × hari piutang ÷ {D} (kanal komisi: tagihan kredit sesudah eliminasi + PPN di dalam tagihan kredit; kanal E10: tagihan terbit × (1 + PPN)): " + '; '.join(f"{cc} {q(x['piut'][cc], 2)} (cadangan {q(x['ckpn'][cc], 2)})" for cc in C_L1) + f". Utang lain = dasar × (1 + 11% × 90%) × 30 ÷ {D} = {q(x['ul'], 2)}; akrual = (beban tunai + overhead tunai kedua engine) × 6 ÷ {D} = {q(x['akr'], 2)}.")
    w(f"- Aset modal kerja = piutang neto + biaya dibayar di muka {q(x['prepaid'], 2)} + piutang refund + belum ditagih + aset komisi = {q(x['mka'], 2)}. Liabilitas modal kerja = {q(x['mkl'], 2)} (memuat dana titipan, utang mitra, pungutan, poin, dompet, prabayar {q(x['eng_l']['muka'], 2)}, provisi kontrak merugi {q(x['eng_l']['prov_rugi'], 2)}).")
    w(); w('**Arus kas dan neraca (K-102, K-103).**')
    w(f"- Operasi = laba bersih + penyusutan + pajak tangguhan − laba pelepasan − kenaikan aset modal kerja ({q(x['mka'] - x['mka0'], 2)}) − kenaikan kas dibatasi ({q(x['kd'] - x['kd0'], 2)}) + kenaikan liabilitas modal kerja ({q(x['mkl'] - x['mkl0'], 2)}) − pengukuran kembali = {q(x['op'], 2)}.")
    w(f"- Investasi = hasil pelepasan {n0(x['hasil'])} − capex {n0(x['capex'])} − dikapitalisasi {q(CE[t]['kapital'], 2)} = {q(x['inv'], 2)}. Pendanaan = − angsuran − pokok sewa ({q(LS[t]['pokok'], 2)}) − dividen {n0(x['div'])} = {q(x['fin'], 2)}; rekening koran {q(x['rv'], 2)}.")
    w(f"- Kas akhir = {q(x['kas0'], 2)} + {q(x['op'] + x['inv'] + x['fin'], 2)} = {q(x['kas'], 2)}. Jumlah aset {q(x['aset'], 2)} = liabilitas {q(x['liab'], 2)} + ekuitas {q(x['ek'], 2)}.")

w(); w('## 4. Ringkasan pos laporan (rupiah, dibulatkan)')
KUc = {}
for r in csv.reader(open(OUT + '/kunci.csv', encoding='utf-8')):
    if r[0] != 'pos' and not r[0].startswith('AKUN:'): KUc.setdefault(r[0], {})[r[1]] = r[2]
tb(['Pos', 'Januari', 'Februari', 'Maret'], [[k_] + [fmt(F(KUc[k_][t]), 0) for t in T] for k_ in KUc])
w('## 5. Pemeriksaan')
w()
w('Akun TB `KAPITALISASI_BIAYA` (kredit, kumulatif sejak Januari) = − jumlah dikapitalisasi: ' + tri(lambda t: n0(-sum(CE[tt]['kapital'] for tt in T[:T.index(t) + 1]))) + '. Dengan akun ini jumlah akun laba rugi TB tanpa `K14_BEBAN_RD` dan `IDLE` = − laba bersih kumulatif, selisih nol di ketiga bulan. Saldo pembuka piutang dan cadangan kanal komisi dipakai apa adanya (masih cara lama), jadi Januari memuat penyesuaian sekali.')
w()
bad = [(t, n, v) for t, n, v in periksa() if v != 0]
w(f'{len(periksa())} identitas diperiksa dengan pecahan penuh, semuanya nol: neraca pembuka dan tiap bulan seimbang, kas akhir = kas awal + arus kas bersih, mutasi poin, piutang refund, dana titipan, prabayar, aset komisi, perangkat lunak, provisi kontrak merugi, dan pelanggan menutup; dana titipan = target; kas dibatasi = dana titipan − piutang refund; pool kedua engine habis teralokasi ditambah beban menganggur; SDM LANGSUNG habis terbagi ke E12 dan E10; biaya pasokan = penjualan internal; tagihan terbit paket prabayar nol. ' + ('Tidak ada selisih.' if not bad else str(bad)))
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
