import subprocess
def sub(p,ps):
    s=open(p,encoding='utf-8').read(); assert '## Revisi 11' not in s
    for a,b in ps:
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    return s
B='/home/claude/backtest/'
def tab(k,P):
    o=subprocess.run(['python3','-I',f'/home/claude/skenario_{k}/kunci/banding10.py',k,P],capture_output=True,text=True,check=True).stdout.split('\n')
    i=next(n for n,l in enumerate(o) if l.startswith('kunci_rinci'))
    f=lambda ls:'\n'.join(l for l in ls if l.startswith('|'))
    return ('| Pos | Januari | Februari | Maret |\n|---|---|---|---|\n'+f(o[:i]), '| Pos | Indeks | Januari | Februari | Maret |\n|---|---|---|---|---|\n'+f(o[i:]))
a,b=tab('prd13','PRD-13')
s1=sub(B+'PRD-13/CATATAN-PENYUSUN.md',[("**Tidak ditulis:** `SALDO_LABA` (O.2","**Tidak ditulis:** `SALDO_LABA` (sampai revisi 10; sejak revisi 11 DITULIS, lihat bagian Revisi 11; alasan dulu: O.2")])
s1=s1.rstrip()+f'''

## Revisi 11
**K-nn yang diubah di hitungan:** hanya K-27. Klaim saat terima = kg diklaim × (harga perolehan − biaya proses per kg). Biaya proses dikapitalisasi tetap atas seluruh kg dibeli. Rantai K-28, K-28a, K-37, K-83, K-84, K-94 sampai K-96, K-102, K-103 dihitung ulang dari masukan. Masukan tidak berubah.

**Akun TB:** baris `AKUN:SALDO_LABA` ditambahkan (tiga baris, kredit, = saldo laba neraca termasuk laba berjalan) karena O.2 kini menyatakannya tegas: -2.789.866.174; -3.115.990.570; -3.107.332.836. `kunci.csv` 417 menjadi 420 baris. Akun lain yang dulu tidak ditulis tetap tidak ditulis (nol atau memo).

**Kontrol O.2 (pecahan penuh):** jumlah akun neraca 0 tiap bulan. Jumlah akun laba rugi -282.916.174; -609.040.570; -736.004.919 = minus laba bersih kumulatif (282.916.174; 609.040.570; 750.382.836) + IDLE (0; 0; 14.377.917).

**Pos `kunci.csv` yang berubah (baru dikurangi lama, Rp; 87 baris, 29 pos).** Penurunan kas Januari 1.037.834 sama dengan penurunan klaim yang diterima tunai. Selisih Rp 1 antarbaris hanya dari pembulatan tulis.

{a}

**Pos `kunci_rinci.csv` yang berubah (42 baris, 5 pos).** Produk kemasan eceran tidak berubah.

{b}

**Tafsiran baru yang berisiko:** tidak ada. **Pemeriksaan:** 80 identitas nol pada pecahan penuh. Kunci lama di `/home/claude/skenario_prd13/kunci/lama10/`; perbandingan di `banding10.py`.
'''
a,b=tab('ops32','OPS-32')
s2=sub(B+'OPS-32/CATATAN-PENYUSUN.md',[("2. **`AKUN:SALDO_LABA` tidak ditulis.**","2. **`AKUN:SALDO_LABA` tidak ditulis** (sampai sebelum revisi 11; kini DITULIS, lihat bagian Revisi 11)."),
("6. **K-28a price protection \"bulan itu\"**","6. (TIDAK BERLAKU LAGI sejak revisi 11, lihat bagian Revisi 11.) **K-28a price protection \"bulan itu\"**"),
("- Dilewati di baris `AKUN:`: `SALDO_LABA`, `ELIMINASI`, `MAP` (lihat B.2).","- Dilewati di baris `AKUN:`: `ELIMINASI`, `MAP` (memo)."),
("(12.934.843.910; 17.379.975.262; 13.110.933.445)","(revisi 11: 12.934.752.911; 17.379.817.920; 13.118.568.419)")])
s2=s2.rstrip()+f'''

## Revisi 11
**K-nn yang diubah di hitungan:** K-28a butir 2. Persen selisih = max(0; penurunan harga − price protection kumulatif sejak Januari) ÷ biaya rata-rata per unit bulan itu. Kumulatif dimulai dari `L3.OPS32.PP_KUM_UNIT` (tidak diisi di saldo awal, nol). K-27: klaim saat terima ditulis dengan harga perolehan dikurangi biaya proses; biaya proses kosong, jadi angkanya tetap. Rantai K-37, K-83, K-84, K-94 dan seterusnya dihitung ulang; masukan tidak berubah.

**Persen selisih baru:** ponsel 0; 2,1131%; 2,1160%. Komputer dan aksesoris 6,5876%; 6,5938%; 6,5967%. Televisi dan audio serta peralatan rumah tangga nol di ketiga bulan. Beban penurunan nilai per bulan: Januari -1.377.786, Februari +3.290.035, Maret -2.036.318; tandanya sesuai K-28a butir 4 (Maret dulu positif).

**Akun TB:** baris `AKUN:SALDO_LABA` ditambahkan (tiga baris, kredit, = saldo laba neraca termasuk laba berjalan) karena O.2 kini menyatakannya tegas: -1.104.584.568; -1.421.346.973; -1.182.285.834. `kunci.csv` 456 menjadi 459 baris.

**Kontrol O.2 (pecahan penuh):** jumlah akun neraca 0 tiap bulan. Jumlah akun laba rugi -311.291.664; -628.054.069; -782.130.690 = minus laba bersih kumulatif (311.291.664; 628.054.069; 788.992.930) + IDLE (0; 0; 6.862.241).

**Pos `kunci.csv` yang berubah (baru dikurangi lama, Rp; 60 baris, 20 pos).** Kas, arus kas, pendapatan, PPN, utang usaha, dan persediaan bruto tidak berubah. Selisih Rp 1 antarbaris hanya dari pembulatan tulis.

{a}

**Pos `kunci_rinci.csv` yang berubah (10 baris, 2 pos; NRV_MODEL_LAMA dalam pecahan):**

{b}

**Tafsiran baru yang berisiko:** tidak ada. **Pemeriksaan:** 92 identitas nol pada pecahan penuh. Kunci lama di `/home/claude/skenario_ops32/kunci/lama10/`; perbandingan di `banding10.py`.
'''
open(B+'PRD-13/CATATAN-PENYUSUN.md','w',encoding='utf-8').write(s1)
open(B+'OPS-32/CATATAN-PENYUSUN.md','w',encoding='utf-8').write(s2)
