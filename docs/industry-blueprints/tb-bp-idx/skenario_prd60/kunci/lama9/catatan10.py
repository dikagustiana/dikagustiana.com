P='/home/claude/backtest/PRD-60/CATATAN-PENYUSUN.md'
s=open(P,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('`kunci.csv` (444 baris data)','`kunci.csv` (447 baris data sejak revisi 10; dulu 444)')
r('1. **Neraca saldo tidak seimbang','1. **(Tidak berlaku lagi sejak revisi 10, lihat bagian F.)** **Neraca saldo tidak seimbang')
r('2. **`AKUN:K18_PROVISI_GARANSI`**','2. **(Tidak berlaku lagi sejak revisi 10: akun dihapus.)** **`AKUN:K18_PROVISI_GARANSI`**')
r('4. **`AKUN:SALDO_LABA` tidak ditulis.**','4. **(SALDO_LABA ditulis sejak revisi 10; ELIMINASI dan MAP tetap dilewati.)** **`AKUN:SALDO_LABA` tidak ditulis.**')
r('- `AKUN:SALDO_LABA`, `AKUN:ELIMINASI`, `AKUN:MAP` (lihat B.4).','- `AKUN:ELIMINASI`, `AKUN:MAP` (lihat B.4).')
s=s.rstrip('\n')+'''

## F. Revisi 10

Dikerjakan penyusun pengganti dari skrip lama, KEBIJAKAN yang direvisi, dan `masukan/` yang tidak berubah (md5 kelima berkas sama sebelum dan sesudah). Salinan kunci dan skrip lama: `/home/claude/skenario_prd60/kunci/lama9/`.

**K-nn yang diubah di hitungan**
- K-11: nilai kontrak langsung mengikuti isian tiap bulan; ditambah aturan kunci nilai kontrak dari anggaran dan penanda kontrak sudah berlaku. Ketiga kontrak bernilai langsung, jadi angkanya sama.
- K-12: tidak ada hitungan yang berubah; skrip kini memeriksa bahwa isian VO memang kosong.
- K-29b: kapitalisasi dihitung sebagai dua bagian (tenaga tidak langsung 46.829.494 dan staf 44.721.622 per bulan), masing-masing mengurangi pool 1 dan pool 2. Jumlahnya tetap 91.551.116 per bulan.
- O.2: susunan akun TB dan uji keseimbangannya.

**Baris kunci yang berubah (Januari / Februari / Maret)**
- Masuk `AKUN:KAPITALISASI_BIAYA`: -91.551.116 / -183.102.233 / -274.653.349.
- Masuk `AKUN:SALDO_LABA`: -7.120.918.895 / -8.312.996.056 / -8.573.978.197. Dulu dilewati karena isinya tidak disebut; kini O.2 menyebutnya sama dengan saldo laba laporan.
- Keluar `AKUN:K18_PROVISI_GARANSI`: 0 / -40.000.000 / -95.000.000.
- Tidak ada pos laporan, akun lain, atau baris `kunci_rinci.csv` yang berubah.

**Pemeriksaan**
- 156 identitas nol; `tb_awal` selaras dengan `saldo_awal`; saldo PPN dan utang PPh dari akun TB sama dengan laporan.
- Baru: jumlah akun neraca tepat nol tiap bulan; jumlah akun laba rugi = laba bersih kumulatif (berlawanan tanda) + saldo IDLE, tepat.

**Tafsiran yang berisiko**
- `REVISI-10-KEBIJAKAN.md` menyebut satu akun baru, sedangkan kunci menambah dua baris akun. `SALDO_LABA` ditulis karena isinya kini jelas di O.2; akun itu sendiri sudah lama ada di AKUN-TB.

**Cabang yang tidak teruji di masukan ini**
- Nilai kontrak dari anggaran dan penguncian nilainya (K-11), termasuk kontrak bersaldo buku pesanan dan kontrak lama tanpa buku pesanan.
- Perhitungan VO (K-12): isian kosong; skrip berhenti bila isian itu suatu saat diisi, karena rumus VO tidak ditulis.
- Porsi biaya bersama selain 1 pada kapitalisasi (K-29b).

**Pengakuan:** satu `ls -la` pada folder PRD-60 menampilkan nama dan ukuran berkas terlarang (antara lain `MUTASI.csv`, `SELISIH.md`, `banding*.csv`, `CATATAN-PAKET.md`); isinya tidak dibuka.
'''
open(P,'w',encoding='utf-8').write(s)
