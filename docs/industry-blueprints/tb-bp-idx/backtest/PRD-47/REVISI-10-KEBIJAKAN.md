# REVISI 10, KEBIJAKAN PRD-47

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang berubah hanya engine kontrak pasang (E7). Kebijakan plant (E2) dan lapis umum (bagian A dan F sampai N) tidak berubah.

## K-nn yang berubah
- **Pembuka B.2.** Dulu tidak ada angka yang dikunci saat kontrak ditandatangani. Sekarang ada satu pengecualian: nilai kontrak awal yang berasal dari anggaran terkunci sejak kontrak berlaku. Anggaran, bobot harga per item, dan progres tetap dihitung ulang tiap bulan.
- **K-111 Nilai kontrak awal.** Nilai kontrak dari anggaran terkunci pada nilai bulan kontrak berlaku (bulan tanda tangan) dan dipakai tanpa dihitung ulang mulai bulan berikutnya. Kontrak bersaldo pembuka buku pesanan terkunci pada nilai bulan pertama horizon. Nilai kontrak langsung tetap mengikuti isian tiap bulan. Akibatnya di masukan ini: nilai kontrak infrastruktur Januari dan Februari dihitung seperti dulu, sedangkan Maret sama dengan nilai Februari. Kontrak gedung tidak berubah.
- **K-112 Harga kontrak per satuan item dan nilai kontrak efektif.** Kalimat ditambah: yang terkunci adalah jumlah nilai kontrak, sedangkan pembagian ke item tetap memakai anggaran bulan itu. Nilai VO sah tidak ikut terkunci. Nilai kontrak efektif memakai nilai kontrak awal yang sudah terkunci.
- **K-117 Blok yang tidak hidup.** Kapitalisasi biaya pengembangan kontrak kini punya akun pengurang beban sendiri. Porsinya kosong, jadi nilainya nol.

## Kebijakan yang kalimatnya tetap, tetapi angkanya ikut berubah
Hanya bulan Maret, dan hanya lewat nilai kontrak infrastruktur: pendapatan (K-115), termin, pelunasan uang muka, retensi ditahan, dan dasar piutang serta PPN (K-119), aset kontrak (K-119a), beban dan provisi pemeliharaan (K-119b), lalu piutang, PPN, PPh, modal kerja, revolver, laba, ekuitas, dan arus kas di lapis umum. Biaya kontrak, EAC, persentase penyelesaian, progres fisik, dan RAP tidak berubah. Januari dan Februari tidak berubah. Uang muka diterima (Februari) tidak berubah.

## Bagian O dan P
- **O.1:** definisi `L2.E7.NILAI_KONTRAK_AWAL` diperbarui (Maret memakai nilai Februari). Daftar pos rinci tetap 39 pos; tidak ada yang diganti.
- **O.2:** akun baru `KAPITALISASI_BIAYA` (kontrak, pengurang beban, kredit), nol di ketiga bulan.
- **O.3:** kalimat buku pesanan diperbarui, dan penanda kontrak sudah berlaku disebut. Saldo pembuka buku pesanan kini ikut menentukan kontrak mana yang sudah berlaku.
- **P:** tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` kini memuat penanda kontrak sudah berlaku dan nilai kontrak awal; keduanya tidak diisi di `masukan/saldo_awal.csv`, jadi dianggap nol.
