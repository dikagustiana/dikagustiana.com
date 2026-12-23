"""Menyusun bagian_OP.md: O.1, O.3, dan P ditulis untuk OPS-58; tabel akun TB (O.2) diambil dari OPS-55 lalu disesuaikan."""
T = '/home/claude/backtest/'
src = open(T + 'OPS-58/tertutup/beku_OPS-55_bagian_OP.md', encoding='utf-8').read()
o2 = src[src.index('### O.2'):src.index('### O.3')]
def baris(akun, isi):
    """Mengganti isi satu baris tabel; kolom akun harus persis dan ada tepat sekali."""
    global o2
    aw = f'| {akun} | '; assert o2.count(aw) == 1, akun
    i = o2.index(aw); j = o2.index('\n', i); o2 = o2[:i] + isi + o2[j:]
baris('PENJUALAN', '| PENJUALAN | pendapatan kotor tarif harian, kedua kelas rig dan ketiga kode tagih (K-10), termasuk hari pindah, **tanpa** layanan; kredit |')
baris('K5_PDPT_LAYANAN', '| K5_PDPT_LAYANAN | pendapatan ketiga lini layanan (K-15), sudah neto dari layanan ditolak; kredit |')
baris('POTONGAN', '| POTONGAN | potongan henti kontraktor (K-11); debit |')
baris('KLAIM', '| KLAIM | tagihan disengketakan (K-12); debit. Layanan ditolak operator **tidak** di sini |')
baris('ENERGI', '| ENERGI | nol (K-28); BBM ada di persediaan lalu di HPP saat dipakai, listrik di K5_OPS_LISTRIK |')
baris('K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI', '| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7 (biaya mobilisasi), 8 (akomodasi crew dan keamanan), 9 (inspeksi), 10 (asuransi rig) (K-29) |')
baris('IDLE', '| IDLE | beban kapasitas menganggur (K-31); berisi di **ketiga** bulan. Pool 7 dan 8 jadi tercatat dua kali di TB: di akun sifatnya dan di sini |')
baris('JUAL_KHUSUS', '| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |')
baris('UPAH_HARIAN', '| UPAH_HARIAN | nol (K-52) |')
baris('KOMISI, PROMOSI, LISTING', '| KOMISI, PROMOSI, LISTING | nol (K-41); K-42; K-43 |')
i = o2.index('| GA_UTIL_KANTOR'); j = o2.index('\n', i)
o2 = o2[:i] + '| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); enam akun GA lain nol |' + o2[j:]
baris('LAIN_LAIN', '| LAIN_LAIN | input lain-lain (K-100); kredit |')
baris('PAJAK_KINI, PAJAK_TANGGUHAN', '| PAJAK_KINI, PAJAK_TANGGUHAN | K-83 (arus Februari kredit), K-85 (manfaat = kredit) |')
baris('HPP', '| HPP | nilai pemakaian **kelima** bahan pada harga rata-rata (K-24, K-27): BBM, lumpur, mata bor, dan suku cadang kedua kelas rig + jasa sub-kontrak lini layanan, termasuk volume hari siaga dan pindah; debit. Sama dengan jumlah pembelian kelima bahan (K-26) dikurangi kenaikan saldo persediaannya. **Tidak** memuat upah, overhead, dan beban kapasitas menganggur, jadi **bukan** beban pokok penjualan laporan (K-37); biaya itu ada di akun K5_OPS_*, SDM, dan penyusutan |')
baris('PPN_MASUK, UTANG_PPN', '| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-17); bila berisi, kredit (ditulis negatif). **Nol** di paket ini, jadi BUNGA_BANK adalah seluruh bunga pinjaman |\n' + '| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) sejak Januari; debit |\n| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |')
baris('K5_UTANG_PUNGUT', '| K5_UTANG_PUNGUT, K5_JAMINAN | nol (K-17, K-19) |')
baris('K5_JAMINAN, UM_JUAL', '| UM_JUAL | − saldo mobilisasi diterima di muka (K-18; uang muka lapis umum nol) |')
baris('K5_ASET_KONTRAK, PERS_BAHAN', '| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo kelima bahan (K-27) |')
# revisi 11: bahan lewat akun HPP dan hubungan kontrol TB
a, b = ('bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai bahan yang dipakai tidak punya akun laba rugi; ia hanya mengurangi akun persediaan. Karena itu jumlah akun laba rugi TB tidak sama dengan laba rugi laporan, yang dihitung dari K-100. Paket ini satu engine; tidak ada eliminasi.',
        'bukan di akun beban pokok. Satu-satunya biaya yang lewat akun HPP adalah nilai bahan yang dipakai (K-27); nilai yang sama mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri (IDLE) walau isinya sudah ada di akun sifat, tanpa akun lawan. Paket ini satu engine; tidak ada eliminasi.\n\nHubungan yang berlaku di TB setiap akhir bulan:\n- jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba tahun berjalan);\n- jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifat.')
assert o2.count(a) == 1; o2 = o2.replace(a, b)
o1, o3 = (open(T + f'OPS-58/tertutup/bagian_{x}.md', encoding='utf-8').read() for x in ('O1', 'O3P'))
open(T + 'OPS-58/tertutup/bagian_OP.md', 'w', encoding='utf-8').write(o1.rstrip() + '\n\n' + o2 + o3.rstrip() + '\n')
