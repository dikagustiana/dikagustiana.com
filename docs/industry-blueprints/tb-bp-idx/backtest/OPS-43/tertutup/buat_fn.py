"""Menyusun bagian_FN.md: paragraf K lapis umum yang isinya sama diambil dari OPS-37 (registry L1 identik), sisanya ditulis ulang di sini."""
import re
T = '/home/claude/backtest/'
src = open(T + 'OPS-43/tertutup/sumber_OPS-37_bagian_FN.md', encoding='utf-8').read()
bag = re.split(r'(?m)^(?=\*\*K-\d+[a-z]?†? )', src)
P = {}
for b in bag[1:]:
    k = re.match(r'\*\*(K-\d+[a-z]?)', b).group(1); P[k] = re.split(r'(?m)^---$', b)[0].rstrip() + '\n'
SAMA = ['K-51', 'K-53', 'K-57', 'K-67', 'K-68', 'K-70', 'K-72', 'K-82', 'K-87']
N = {k: P[k] for k in SAMA}
N['K-68'] = P['K-68']
GA_IN = P['K-45'].split('\nInput:')[1]
def inp(k): return '\nInput:' + P[k].split('\nInput:')[1].rstrip() + '\n'
N['K-40'] = '''**K-40† Pengiriman lapis umum.** Satuan waktu terjual per pelanggan (semua tipe) × ongkos kirim per unit. Di OPS-43 ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).
'''
N['K-41'] = '''**K-41† Komisi.** Pendapatan neto pelanggan (K-16) × persen komisi pelanggan itu (di masukan hanya `pemilik barang spot`, 1,5%). Dasarnya kapasitas **dan** layanan, sesudah potongan dan klaim, tanpa dikurangi pembayaran di muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.
'''
N['K-42'] = '''**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 12 juta per bulan). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.
'''
N['K-43'] = '''**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per pelanggan per bulan, tidak diindeks (di masukan hanya `pemilik barang kontrak`, 8 juta di Februari, misalnya biaya mengikuti tender). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.
'''
N['K-44'] = '''**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13).
'''
N['K-45'] = '''**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan delapan pos diisi: sewa kantor 15 juta, listrik dan air 4 juta, jasa profesional 25 juta, ATK 2,5 juta, TI 8 juta, telepon dan internet 3 juta, perjalanan 6 juta, perizinan 5 juta. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (40 juta × 25% per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input:''' + GA_IN.rstrip() + '\n'
N['K-50'] = '''**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (regu operasi), TIDAK_LANGSUNG (mekanik dan pengawas), STAF_PABRIK (staf operasi terminal), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-43, jadi 14, 8, 6, 4, dan 8 orang tetap sepanjang horizon. Pekerja harian dan TKBM tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan operator (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.
'''
N['K-52'] = '''**K-52† Upah harian dan upah TKBM.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanannya.
- Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `alat bongkar muat`, jadi jam alat terjual × 4,3) × tarif jam harian.
- Upah TKBM = jumlah ton bongkar muat kedua pelanggan (K-23) × upah TKBM per ton. Dihitung apa pun basis upah tipe.
- Upah harian dan TKBM = (upah harian + upah TKBM) × indeks upah × (1 + skenario upah).

Tipe berbasis BULANAN (dermaga dan lapangan) tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan. Tidak ada tipe berbasis BORONG, jadi tarif borongan per satuan waktu kosong. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L3.OPS43.TARIF_TKBM (mengisi L2.E5.TARIF_BORONG_Q untuk bongkar muat; jangan mengisi L2.E5.TARIF_BORONG_Q), L2.E5.TARIF_BORONG (kosong).
'''
N['K-54'] = '''**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.
'''
N['K-55'] = '''**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur, upah harian, dan upah TKBM. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM.''' + inp('K-55')
N['K-56'] = '''**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan TKBM bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.''' + inp('K-56')
N['K-58'] = '''**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan TKBM (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per tipe (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.
'''
N['K-60'] = '''**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu.''' + inp('K-60')
N['K-61'] = '''**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini perlengkapan lapangan baru (tujuan PABRIK, umur 60 bulan, nilai sisa 30 juta) dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari.''' + inp('K-61')
N['K-62'] = '''**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (dermaga dan lapangan, alat bongkar muat utama, perlengkapan lapangan baru) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per tipe atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input:''' + P['K-62'].split('\nInput:')[1].rstrip() + '\n'
N['K-63'] = P['K-63'].replace('kendaraan pemasaran dilepas', 'kendaraan operasional dilepas')
N['K-64'] = P['K-64'].replace('sewa lahan pool (tujuan **PABRIK**) mulai Februari, 25 juta per bulan untuk 36 bulan', 'alat angkat sewa (tujuan **PABRIK**) mulai Februari, 12 juta per bulan untuk 24 bulan').replace('seluruh 36 bulan', 'seluruh 24 bulan')
N['K-65'] = '''**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 20 juta dibagi 12 bulan; pembayaran Januari 60 juta bermasa 12 bulan menambah 5 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).
'''
N['K-66'] = '''**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**, K-38) bulan itu × hari akrual (6) ÷ hari kalender. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian bahan, komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.
'''
k71 = P['K-71'].replace('(1,5 miliar)', '(1 miliar)').replace('plafon 3 miliar', 'plafon 2 miliar').replace('saldo pembuka 800 juta', 'saldo pembuka 300 juta')
N['K-71'] = k71.replace(' Hitung bulan demi bulan: pada masukan ini tidak semua bulan searah.', ' Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi.')
N['K-80'] = '''**K-80† PPN keluaran.** Terutang pada bulan jasa diserahkan atau pembayaran di muka diterima. Dasar per pelanggan = (pendapatan neto pelanggan (K-16) − pembayaran di muka yang diperhitungkan bulan itu + pembayaran di muka yang diterima bulan itu (K-18)) × porsi kena PPN pelanggan itu. PPN keluaran = jumlah dasar kedua pelanggan × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk keduanya. Uang jaminan, termasuk yang dipotong, hasil pelepasan aset, dan pendapatan lain tidak masuk dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.
'''
N['K-81'] = '''**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61).
- Pembelian bahan = jumlah nilai pembelian air bersih dan suku cadang (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-13).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah harian dan TKBM, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.
'''
N['K-83'] = '''**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (5 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).
'''
N['K-84'] = P['K-84'].replace('(120 juta per bulan)', '(150 juta per bulan)').replace('(60 juta di Maret)', '(100 juta di Maret)')
N['K-85'] = P['K-85'].replace('(12, 9, 5 juta; saldo pembuka 15 juta)', '(8, 9,5, 9 juta; saldo pembuka 8 juta)')
N['K-86'] = P['K-86'].replace('OPS-37', 'OPS-43')
N['K-90'] = '''**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per pelanggan = (pendapatan neto pelanggan bulan itu (K-16) − pembayaran di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 30 (`pemilik barang kontrak`) dan 14 (`pemilik barang spot`); faktor hari boleh di atas 1. Aset kontrak (K-19a) tidak dikurangkan. Saldo cadangan kerugian per pelanggan = saldo piutang × persen cadangan (1% dan 2,5%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (boleh negatif = pemulihan); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per pelanggan.
'''
N['K-91'] = '''**K-91† Utang usaha.** Saldo = pembelian bahan bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.
'''
N['K-92'] = '''**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10 dan solar) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (25) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.
'''
N['K-93'] = '''**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah pembayaran di muka engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).
'''
N['K-94'] = '''**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp air bersih dan suku cadang (K-27). Tidak ada barang dalam proses, barang jadi, persediaan solar, dan cadangan penurunan nilai.
'''
N['K-95'] = '''**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).
'''
N['K-96'] = '''**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (pendapatan diterima di muka, K-18, dan uang jaminan pelanggan, K-19).
'''
N['K-100'] = P['K-100'].replace('laba pelepasan aset tetap (K-63) + laba (rugi) pelepasan unit kelolaan engine (K-28b) + klaim asuransi yang pulih (K-27) + input lain-lain', 'laba pelepasan aset tetap (K-63) + uang jaminan pelanggan yang dipotong (K-19) + input lain-lain')
N['K-101'] = '''**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna. Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.
'''
N['K-102'] = P['K-102'].replace(' + aset tetap kelolaan engine (K-28c)', '')
N['K-103'] = P['K-103'].replace('  - − laba (rugi) pelepasan unit kelolaan engine (K-28b)\n', '').replace('PPN atas pembelian (termasuk atas belanja modal dan pembelian truk), klaim asuransi yang pulih, dan pembayaran', 'PPN atas pembelian (termasuk atas belanja modal), pembayaran di muka dan uang jaminan pelanggan, dan pembayaran').replace(' − pengeluaran aset kelolaan engine (pembelian truk, tanpa PPN) + hasil kas pelepasan unit kelolaan engine.', ' (tanpa PPN).').replace('dividen 1,5 miliar', 'dividen 2,5 miliar')
N['K-104'] = P['K-104'].replace('(tanpa pembelian input, belanja modal, dan pembelian truk)', '(tanpa pembelian bahan dan belanja modal)')
JUDUL = [('F. Beban penjualan', 40, 44), ('G. Beban umum dan administrasi', 45, 45), ('H. Sumber daya manusia', 50, 58), ('I. Aset tetap', 60, 63),
         ('J. Sewa, biaya dibayar di muka, akrual, provisi', 64, 68), ('K. Pendanaan', 70, 72), ('L. Pajak', 80, 87), ('M. Modal kerja', 90, 96), ('N. Laporan', 100, 104)]
assert set(N) == set(P), (set(P) ^ set(N))
o = ''
for j, a, b in JUDUL:
    o += f'## {j}\n\n' + '\n'.join(N[f'K-{n}'].rstrip() + '\n' for n in range(a, b + 1) if f'K-{n}' in N) + '\n---\n\n'
open(T + 'OPS-43/tertutup/bagian_FN.md', 'w', encoding='utf-8').write(o)
