p='/home/claude/backtest/OPS-44/CATATAN-PENYUSUN.md'; s=open(p,encoding='utf-8').read()
i=s.index('2. **K-112 harga VO.**'); j=s.index('3. **K-126')
s=s[:i]+"2. **K-112 harga VO (diganti di revisi 11).** VO dinilai pada tarif efektif item bulan VO dikerjakan, tidak lagi pada sebaran anggaran. Pembagi progres dan amortisasi mobilisasi (K-113, K-126) memakai anggaran **termasuk** VO kumulatif (225,03 M sejak Februari).\n"+s[j:]
for a,b in (('Semua 138 akun ditulis','Semua 139 akun ditulis'),('138 akun × 3 bulan','139 akun × 3 bulan')):
    assert s.count(a)==1; s=s.replace(a,b)
s=s.rstrip()+"""

## Revisi 11

Status: USULAN. Kunci dihitung ulang seluruhnya dari `KEBIJAKAN.md` dan `masukan/` yang sekarang; masukan tidak berubah (md5 sama sebelum dan sesudah). Skrip dan kunci sebelum revisi ada di `/home/claude/skenario_ops44/kunci/lama10/`; pembandingnya `banding_lama.py`.

**K-nn yang diubah di hitungan**
- K-27: piutang klaim = klaim bulan itu (paling banyak penuh) + bagian klaim bulan lalu (paling banyak penuh). Hasil 0; 96.000.000; 206.000.000. Cek hari klaim (memo) 0; -1; -1 hari, sesuai kebijakan.
- K-111: Januari penuh; sesudahnya nilai bulan lalu + kenaikan tarif × volume yang belum dikerjakan di awal bulan. `L2.E7.KURVA_S_KUM` dibaca dari `saldo_awal.csv`.
- K-112: VO dinilai pada tarif efektif bulan VO.
- K-131 dan K-133: tenaga langsung tanpa jam orang ditambahkan ke beban menganggur kontrak; nol di ketiga bulan. Bila kelak jam orang total nol, pembagian pool berbasis jam orang (K-132) di skrip juga perlu diatur; keadaan itu tidak ada di masukan ini.

**Butir revisi 10 yang ikut diperiksa.** Unit kelolaan dilepas, uang jalan dan kasbon, nilai kontrak dari anggaran beserta kuncinya, dan kapitalisasi biaya pengembangan tidak dihitung, tetapi skrip berhenti bila salah satu masukannya terisi. Akun baru `KAPITALISASI_BIAYA` ditulis nol di ketiga bulan.

**Pos yang berubah (kunci baru dikurangi kunci lama).** Januari tidak berubah.

| Pos | Februari | Maret |
|---|---|---|
| Nilai kontrak awal utama / hauling / sewa alat | 0 | -1.529.160.000 / -53.235.000 / -294.408.000 |
| Nilai VO sah kontrak utama | +472.444 | 0 |
| Piutang klaim | -109.714.286 | -6.903.226 |
| Pendapatan | +202.477 | -1.023.365.496 |
| Beban pokok (pemeliharaan sewa alat) | 0 | -1.472.040 |
| Laba sebelum pajak | +202.341 | -1.021.470.402 |
| Laba bersih | +157.825 | -796.746.913 |
| Kas akhir | +109.704.063 | +49.190.879 |
| Jumlah aset | +203.267 | -1.023.801.079 |

Pos lain yang ikut berubah: PPh, PPN keluaran dan saldo PPN, cadangan piutang, dasar piutang, pelunasan uang muka, retensi, aset dan liabilitas kontrak. EAC, persentase penyelesaian, progres, dan seluruh biaya armada maupun biaya kontrak tidak berubah.

**Pemeriksaan.** 111 identitas nol persis: aset = liabilitas + ekuitas, kas metode langsung, mutasi saldo, pool habis teralokasi ditambah menganggur, dan nilai kontrak awal yang dihitung lagi dengan jalan kedua (volume tiap bulan pada tarif saat dikerjakan + sisa volume pada tarif bulan itu). Jumlah akun neraca nol; jumlah akun laba rugi = saldo `IDLE` dikurangi laba bersih kumulatif.

**Tafsiran yang berisiko**
- Porsi volume kumulatif memakai isian porsi volume tanpa skenario dan tanpa VO, jadi VO 30.000 satuan tidak mengurangi volume yang belum dikerjakan.
- Item mobilisasi hauling dianggap selesai di Januari (porsi 1), jadi tidak ada sisa volumenya; tarifnya juga tanpa eskalasi.

**Independensi.** `KEBIJAKAN.md` memuat angka hasil untuk K-27, K-111, K-112, retensi Maret, dan beban menganggur. Angka itu dibandingkan sesudah hitungan jadi dan cocok, jadi untuk pos tersebut kunci bukan bukti yang sepenuhnya buta. Tidak ada berkas terlarang yang dibuka; nama berkas terlarang hanya terlihat di daftar isi folder paket.
"""
open(p,'w',encoding='utf-8').write(s)
