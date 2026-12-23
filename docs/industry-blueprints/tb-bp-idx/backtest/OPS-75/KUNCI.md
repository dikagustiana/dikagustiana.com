# KUNCI OPS-75: skenario rekaan pemegang konsesi jalan tol, jalur rel, dan bandara (REKAAN)

Dihitung dari `KEBIJAKAN.md` OPS-75 dan `masukan/` apa adanya; tanpa rumus registry, skrip mesin, atau keluaran mesin. Semua data rekaan. Angka rupiah ditampilkan 2 desimal (titik ribuan, koma desimal), hitungan memakai pecahan penuh (K-01). Skrip pendamping: `/home/claude/skenario_ops75/kunci/hitung.py`. Tafsiran: `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Satu badan usaha rekaan memegang tiga konsesi. **Jalan tol** dibayar pengguna: haknya aset takberwujud dan diamortisasi menurut lalu lintas. **Jalur rel** dijamin penuh pemberi konsesi: konstruksinya menjadi piutang berbunga efektif. **Bandara** campuran: 40% nilai konstruksi dijamin, sisanya hak yang masih dibangun, dengan bunga dikapitalisasi. Kapasitas yang dijual ada tiga: lajur (per transaksi atau kereta-km), terminal dan landasan (per unit layanan), dan ruang komersial (per m²-hari, ditambah bagi hasil omzet penyewa).

Februari sepi: 12 lajur-km ditutup, utilisasi di bawah 80% sehingga ada beban kapasitas menganggur, minimum kontrak ruang komersial mengikat, pemeliharaan besar tol Rp6 miliar dibayar, denda 3 hari, kewajiban tetap bandara Rp10 miliar baru diakui, dan rekening koran mulai ditarik. Maret: tarif lajur naik ke 12.600, THR dan PPh 29 dibayar, pembayaran ketersediaan rel Rp5 miliar dan kompensasi Rp3 miliar diterima, kendaraan dilepas dengan laba, peralatan gerbang baru siap pakai.

## 2. Angka masukan

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 25 | 1,004 | 1 |
| Februari | 28 | 23 | 1,007012 | 1,04 |
| Maret | 31 | 26 | 1,01204706 | 1,04 |

### Seluruh isian dan saldo awal
Persen ditulis sebagai pecahan; `*` berarti ketiga bulan.

| Id | Anggota | Periode | Nilai |
|---|---|---|---|
| L1.1.STATUS | - | * | BP |
| L1.1.HARI_LIBUR | - | 2027-01 | 6 |
| L1.1.HARI_LIBUR | - | 2027-02 | 5 |
| L1.1.HARI_LIBUR | - | 2027-03 | 5 |
| L1.1.INFLASI | - | 2027-01 | 0,004 |
| L1.1.INFLASI | - | 2027-02 | 0,003 |
| L1.1.INFLASI | - | 2027-03 | 0,005 |
| L1.1.NAIK_UPAH | - | 2027-02 | 0,04 |
| L1.9.LEMBUR_PCT | k=LANGSUNG | * | 0,1 |
| L1.9.FAKTOR_THR | k=LANGSUNG | * | 1 |
| L1.9.FAKTOR_BONUS | k=LANGSUNG | * | 1 |
| L1.9.LEMBUR_PCT | k=TIDAK_LANGSUNG | * | 0,05 |
| L1.9.FAKTOR_THR | k=TIDAK_LANGSUNG | * | 1 |
| L1.9.FAKTOR_BONUS | k=TIDAK_LANGSUNG | * | 1 |
| L1.9.FAKTOR_THR | k=STAF_PABRIK | * | 1 |
| L1.9.FAKTOR_BONUS | k=STAF_PABRIK | * | 1 |
| L1.9.FAKTOR_THR | k=JUAL | * | 1 |
| L1.9.FAKTOR_BONUS | k=JUAL | * | 1 |
| L1.9.FAKTOR_THR | k=UMUM | * | 1 |
| L1.9.FAKTOR_BONUS | k=UMUM | * | 2 |
| L1.9.BULAN_THR | - | * | 3 |
| L1.9.BULAN_BONUS | - | * | 12 |
| L1.9.TARIF_KES | - | * | 0,04 |
| L1.9.BATAS_KES | - | * | 12000000 |
| L1.9.TARIF_JHT | - | * | 0,037 |
| L1.9.TARIF_JKK | - | * | 0,0054 |
| L1.9.TARIF_JKM | - | * | 0,003 |
| L1.9.TARIF_JP | - | * | 0,02 |
| L1.9.BATAS_JP | - | * | 10000000 |
| L1.9.HARI_BAYAR_GAJI | - | * | 4 |
| L1.9.HARI_BAYAR_BPJS | - | * | 12 |
| L1.12.HARI_AKRUAL | - | * | 6 |
| L1.18.PORSI_ENTITAS | - | * | 0,25 |
| L1.12.TUJUAN_SEWA | l=kendaraan patroli sewa | * | PABRIK |
| L1.12.MULAI_SEWA | l=kendaraan patroli sewa | * | 2027-02 |
| L1.12.MASA_SEWA | l=kendaraan patroli sewa | * | 24 |
| L1.12.DISKONTO | l=kendaraan patroli sewa | * | 0,12 |
| L1.12.MASA_MANFAAT | - | * | 12 |
| L1.13.TARIF_PPN | - | * | 0,11 |
| L1.13.TARIF_PPH | - | * | 0,22 |
| L1.9.HC_DASAR | k=LANGSUNG | * | 90 |
| L1.9.GAJI_POKOK | k=LANGSUNG | * | 5500000 |
| L1.9.TUNJANGAN | k=LANGSUNG | * | 600000 |
| L1.9.HC_DASAR | k=TIDAK_LANGSUNG | * | 60 |
| L1.9.GAJI_POKOK | k=TIDAK_LANGSUNG | * | 5000000 |
| L1.9.TUNJANGAN | k=TIDAK_LANGSUNG | * | 500000 |
| L1.9.HC_DASAR | k=STAF_PABRIK | * | 25 |
| L1.9.GAJI_POKOK | k=STAF_PABRIK | * | 11000000 |
| L1.9.TUNJANGAN | k=STAF_PABRIK | * | 2000000 |
| L1.9.HC_DASAR | k=JUAL | * | 8 |
| L1.9.GAJI_POKOK | k=JUAL | * | 9000000 |
| L1.9.TUNJANGAN | k=JUAL | * | 2000000 |
| L1.9.HC_DASAR | k=UMUM | * | 30 |
| L1.9.GAJI_POKOK | k=UMUM | * | 14000000 |
| L1.9.TUNJANGAN | k=UMUM | * | 4000000 |
| L1.9.TARIF_JAM_HARIAN | - | * | 30000 |
| L1.9.IMBALAN_KERJA | - | 2027-01 | 90000000 |
| L1.9.IMBALAN_KERJA | - | 2027-02 | 90000000 |
| L1.9.IMBALAN_KERJA | - | 2027-03 | 90000000 |
| L1.9.BAYAR_PESANGON | - | 2027-02 | 60000000 |
| L1.9.UKUR_ULANG | - | 2027-03 | 40000000 |
| L1.10.UTIL_KANTOR_DASAR | d=keuangan dan umum | * | 45000000 |
| L1.10.PROFESIONAL_DASAR | d=keuangan dan umum | * | 350000000 |
| L1.10.ATK_DASAR | d=keuangan dan umum | * | 25000000 |
| L1.10.TI_DASAR | d=keuangan dan umum | * | 220000000 |
| L1.10.KOMUNIKASI_DASAR | d=keuangan dan umum | * | 40000000 |
| L1.10.PERJALANAN_DASAR | d=keuangan dan umum | * | 60000000 |
| L1.10.IZIN_DASAR | d=keuangan dan umum | * | 50000000 |
| L1.10.ASURANSI_DASAR | d=keuangan dan umum | * | 30000000 |
| L1.10.BANK_DASAR | d=keuangan dan umum | * | 15000000 |
| L1.18.BIAYA_BERSAMA | - | 2027-01 | 600000000 |
| L1.18.BIAYA_BERSAMA | - | 2027-02 | 600000000 |
| L1.18.BIAYA_BERSAMA | - | 2027-03 | 600000000 |
| L1.12.PROVISI_BEBAN | - | 2027-01 | 250000000 |
| L1.12.PROVISI_PAKAI | - | 2027-03 | 90000000 |
| L1.15.LAIN_LAIN | - | 2027-02 | 120000000 |
| L1.15.PDPT_BUNGA | - | 2027-01 | 150000000 |
| L1.15.PDPT_BUNGA | - | 2027-02 | 150000000 |
| L1.15.PDPT_BUNGA | - | 2027-03 | 150000000 |
| L1.8.KOMISI_PCT | c=pengguna uang elektronik | * | 0,002 |
| L1.8.PROMOSI_DASAR | - | 2027-01 | 300000000 |
| L1.8.PROMOSI_DASAR | - | 2027-02 | 200000000 |
| L1.8.PROMOSI_DASAR | - | 2027-03 | 250000000 |
| L1.14.DSO | c=pengguna tunai | * | 1 |
| L1.13.PORSI_KENA_PPN | c=pengguna tunai | * | 1 |
| L1.14.DSO | c=pengguna uang elektronik | * | 2 |
| L1.13.PORSI_KENA_PPN | c=pengguna uang elektronik | * | 1 |
| L1.14.CKPN_PCT | c=maskapai dan operator kereta | * | 0,01 |
| L1.14.DSO | c=maskapai dan operator kereta | * | 30 |
| L1.13.PORSI_KENA_PPN | c=maskapai dan operator kereta | * | 1 |
| L1.14.CKPN_PCT | c=penyewa komersial | * | 0,02 |
| L1.14.DSO | c=penyewa komersial | * | 15 |
| L1.13.PORSI_KENA_PPN | c=penyewa komersial | * | 1 |
| L1.13.PORSI_KENA_PPN | c=pemberi konsesi | * | 0 |
| L1.13.PORSI_KENA_PPN | c=konstruksi | * | 0 |
| L1.13.PORSI_PPN_MASUKAN | - | * | 1 |
| L1.14.DPO_BAHAN | - | * | 30 |
| L1.14.DPO_LAIN | - | * | 30 |
| L1.11.TUJUAN | a=gedung kantor dan gerbang | * | PABRIK |
| L1.11.UMUR | a=gedung kantor dan gerbang | * | 240 |
| L1.11.TGL | a=gedung kantor dan gerbang | * | 2017-01 |
| L1.11.HARGA_AWAL | a=gedung kantor dan gerbang | * | 180000000000 |
| L1.11.AKUM_AWAL | a=gedung kantor dan gerbang | * | 72000000000 |
| L1.11.TUJUAN | a=peralatan tol dan sistem | * | PABRIK |
| L1.11.UMUR | a=peralatan tol dan sistem | * | 96 |
| L1.11.NILAI_SISA | a=peralatan tol dan sistem | * | 5000000000 |
| L1.11.TGL | a=peralatan tol dan sistem | * | 2021-01 |
| L1.11.HARGA_AWAL | a=peralatan tol dan sistem | * | 95000000000 |
| L1.11.AKUM_AWAL | a=peralatan tol dan sistem | * | 54000000000 |
| L1.11.TUJUAN | a=peralatan gerbang baru | * | PABRIK |
| L1.11.UMUR | a=peralatan gerbang baru | * | 96 |
| L1.11.TUJUAN | a=kendaraan operasional | * | JUAL |
| L1.11.UMUR | a=kendaraan operasional | * | 96 |
| L1.11.NILAI_SISA | a=kendaraan operasional | * | 300000000 |
| L1.11.TGL | a=kendaraan operasional | * | 2023-01 |
| L1.11.HARGA_AWAL | a=kendaraan operasional | * | 6000000000 |
| L1.11.AKUM_AWAL | a=kendaraan operasional | * | 2850000000 |
| L1.11.TUJUAN | a=peralatan kantor | * | UMUM |
| L1.11.UMUR | a=peralatan kantor | * | 48 |
| L1.11.TGL | a=peralatan kantor | * | 2024-07 |
| L1.11.HARGA_AWAL | a=peralatan kantor | * | 4000000000 |
| L1.11.AKUM_AWAL | a=peralatan kantor | * | 2500000000 |
| L1.11.CAPEX | a=peralatan gerbang baru | 2027-01 | 4000000000 |
| L1.11.CAPEX | a=peralatan gerbang baru | 2027-02 | 3000000000 |
| L1.11.BULAN_SIAP | a=peralatan gerbang baru | * | 2027-03 |
| L1.11.BULAN_LEPAS | a=kendaraan operasional | * | 2027-03 |
| L1.11.HASIL_JUAL | a=kendaraan operasional | 2027-03 | 3500000000 |
| L1.12.PREPAID_BAYAR | - | 2027-01 | 1800000000 |
| L1.12.BAYAR_SEWA | l=kendaraan patroli sewa | 2027-02 | 180000000 |
| L1.12.BAYAR_SEWA | l=kendaraan patroli sewa | 2027-03 | 180000000 |
| L1.12.JENIS | f=kredit investasi | * | BERJANGKA |
| L1.12.BUNGA_PCT | f=kredit investasi | * | 0,095 |
| L1.12.JENIS | f=rekening koran | * | REVOLVER |
| L1.12.BUNGA_PCT | f=rekening koran | * | 0,11 |
| L1.12.ANGSURAN | f=kredit investasi | 2027-01 | 15000000000 |
| L1.12.ANGSURAN | f=kredit investasi | 2027-02 | 15000000000 |
| L1.12.ANGSURAN | f=kredit investasi | 2027-03 | 15000000000 |
| L1.12.PLAFON | f=rekening koran | * | 150000000000 |
| L1.12.KAS_MIN | - | * | 40000000000 |
| L1.13.PPH25 | - | 2027-01 | 2800000000 |
| L1.13.KOREKSI | - | 2027-01 | 150000000 |
| L1.13.PPH25 | - | 2027-02 | 2800000000 |
| L1.13.KOREKSI | - | 2027-02 | 150000000 |
| L1.13.PPH25 | - | 2027-03 | 2800000000 |
| L1.13.KOREKSI | - | 2027-03 | 150000000 |
| L1.13.PAJAK_TANGGUHAN_SALDO | - | 2027-01 | 210000000 |
| L1.13.PAJAK_TANGGUHAN_SALDO | - | 2027-02 | 230000000 |
| L1.13.PAJAK_TANGGUHAN_SALDO | - | 2027-03 | 240000000 |
| L1.13.BAYAR_PPH29 | - | 2027-03 | 4000000000 |
| L2.E5.BASIS_UPAH | t=kapasitas lajur jalan atau rel | * | BULANAN |
| L2.E5.BASIS_UPAH | t=kapasitas terminal dan landasan | * | JAM |
| L2.E5.BASIS_UPAH | t=ruang komersial | * | BULANAN |
| L2.E5.LUAS_UNIT | t=kapasitas lajur jalan atau rel | * | 3500 |
| L2.E5.LUAS_UNIT | t=kapasitas terminal dan landasan | * | 2000 |
| L2.E5.LUAS_UNIT | t=ruang komersial | * | 1 |
| L2.E5.UNIT_TUTUP | t=kapasitas lajur jalan atau rel | 2027-02 | 12 |
| L2.E5.JAM_ORANG_HARI | - | * | 8 |
| L2.E5.DIO_BAHAN | m=material pemeliharaan jalan dan rel | * | 20 |
| L2.E5.PORSI_BERSAMA | - | * | 1 |
| L2.E5.POOL_LISTRIK_TARIF | - | * | 120000 |
| L2.E5.POOL_AIR_TARIF | - | * | 15 |
| L2.E5.POOL_PEML_ALAT_TARIF | - | * | 90000 |
| L2.E5.POOL_VAR_PCT | g=SDM tidak langsung | * | 0,2 |
| L2.E5.POOL_VAR_PCT | g=listrik fasilitas | * | 0,5 |
| L2.E5.POOL_VAR_PCT | g=air dan utilitas | * | 0,4 |
| L2.E5.POOL_VAR_PCT | g=pemeliharaan peralatan | * | 0,3 |
| L3.OPS75.LAJUR_KM | - | * | 160 |
| L3.OPS75.KAP_TERMINAL | - | * | 10 |
| L3.OPS75.RUANG_SEWA | - | * | 12000 |
| L3.OPS75.PUTARAN_HARI | t=kapasitas lajur jalan atau rel | * | 500 |
| L3.OPS75.PUTARAN_HARI | t=kapasitas terminal dan landasan | * | 900 |
| L3.OPS75.PUTARAN_HARI | t=ruang komersial | * | 1 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=pengguna tunai | 2027-01 | 420000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=pengguna tunai | 2027-02 | 300000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=pengguna tunai | 2027-03 | 400000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | 2027-01 | 1750000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | 2027-02 | 1300000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | 2027-03 | 1720000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=maskapai dan operator kereta | 2027-01 | 30000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=maskapai dan operator kereta | 2027-02 | 27000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas lajur jalan atau rel; c=maskapai dan operator kereta | 2027-03 | 30000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas terminal dan landasan; c=maskapai dan operator kereta | 2027-01 | 230000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas terminal dan landasan; c=maskapai dan operator kereta | 2027-02 | 160000 |
| L3.OPS75.LALIN_DIMINTA | t=kapasitas terminal dan landasan; c=maskapai dan operator kereta | 2027-03 | 210000 |
| L3.OPS75.LALIN_DIMINTA | t=ruang komersial; c=penyewa komersial | 2027-01 | 294500 |
| L3.OPS75.LALIN_DIMINTA | t=ruang komersial; c=penyewa komersial | 2027-02 | 252000 |
| L3.OPS75.LALIN_DIMINTA | t=ruang komersial; c=penyewa komersial | 2027-03 | 303800 |
| L3.OPS75.TARIF_LAMA | t=kapasitas lajur jalan atau rel; c=pengguna tunai | * | 12000 |
| L3.OPS75.TARIF_LAMA | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | * | 12000 |
| L3.OPS75.TARIF_LAMA | t=kapasitas lajur jalan atau rel; c=maskapai dan operator kereta | * | 35000 |
| L3.OPS75.TARIF_LAMA | t=kapasitas terminal dan landasan; c=maskapai dan operator kereta | * | 50000 |
| L3.OPS75.TARIF_LAMA | t=ruang komersial; c=penyewa komersial | * | 7000 |
| L3.OPS75.TARIF_USUL | t=kapasitas lajur jalan atau rel; c=pengguna tunai | 2027-03 | 12600 |
| L3.OPS75.TARIF_USUL | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | 2027-03 | 12600 |
| L3.OPS75.DISKON_LANGGANAN | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | * | 0,02 |
| L3.OPS75.DISKON_LANGGANAN | t=kapasitas terminal dan landasan; c=maskapai dan operator kereta | * | 0,03 |
| L3.OPS75.KEBOCORAN_PCT | t=kapasitas lajur jalan atau rel; c=pengguna tunai | * | 0,004 |
| L3.OPS75.KEBOCORAN_PCT | t=kapasitas lajur jalan atau rel; c=pengguna uang elektronik | * | 0,006 |
| L3.OPS75.MIN_TAGIH_KONTRAK | t=ruang komersial; c=penyewa komersial | 2027-01 | 290000 |
| L3.OPS75.MIN_TAGIH_KONTRAK | t=ruang komersial; c=penyewa komersial | 2027-02 | 270000 |
| L3.OPS75.MIN_TAGIH_KONTRAK | t=ruang komersial; c=penyewa komersial | 2027-03 | 290000 |
| L3.OPS75.OMZET_PER_RUANG | - | * | 30000 |
| L3.OPS75.PERSEN_OMZET | - | * | 0,07 |
| L3.OPS75.TERIMA_MUKA_KANAL | c=penyewa komersial | 2027-01 | 2400000000 |
| L3.OPS75.TERIMA_MUKA_KANAL | c=pengguna uang elektronik | 2027-01 | 300000000 |
| L3.OPS75.MASA_MUKA_KANAL | c=penyewa komersial | * | 6 |
| L3.OPS75.MASA_MUKA_KANAL | c=pengguna uang elektronik | * | 3 |
| L3.OPS75.JAMINAN_TERIMA | c=penyewa komersial | 2027-01 | 500000000 |
| L3.OPS75.JAMINAN_TERIMA | c=penyewa komersial | 2027-03 | 200000000 |
| L3.OPS75.JAMINAN_KEMBALI | c=penyewa komersial | 2027-02 | 150000000 |
| L3.OPS75.HARI_TAGIH_KOMERSIAL | c=penyewa komersial | * | 5 |
| L3.OPS75.HARI_TAGIH_KOMERSIAL | c=maskapai dan operator kereta | * | 10 |
| L3.OPS75.JAM_ORANG_UNIT | t=kapasitas lajur jalan atau rel | * | 0,004 |
| L3.OPS75.JAM_ORANG_UNIT | t=kapasitas terminal dan landasan | * | 0,02 |
| L3.OPS75.JAM_ORANG_UNIT | t=ruang komersial | * | 0,002 |
| L3.OPS75.JAM_ALAT_UNIT | t=kapasitas lajur jalan atau rel | * | 0,0005 |
| L3.OPS75.JAM_ALAT_UNIT | t=kapasitas terminal dan landasan | * | 0,002 |
| L3.OPS75.PAKAI_MATERIAL | t=kapasitas lajur jalan atau rel; m=material pemeliharaan jalan dan rel | * | 0,01 |
| L3.OPS75.PAKAI_MATERIAL | t=kapasitas terminal dan landasan; m=material pemeliharaan jalan dan rel | * | 0,002 |
| L3.OPS75.HARGA_MATERIAL | m=material pemeliharaan jalan dan rel | 2027-01 | 15000 |
| L3.OPS75.HARGA_MATERIAL | m=material pemeliharaan jalan dan rel | 2027-02 | 15000 |
| L3.OPS75.HARGA_MATERIAL | m=material pemeliharaan jalan dan rel | 2027-03 | 15500 |
| L3.OPS75.ENERGI_PER_UNIT | t=kapasitas lajur jalan atau rel; j=listrik dan bahan bakar operasi | * | 0,05 |
| L3.OPS75.ENERGI_PER_UNIT | t=kapasitas terminal dan landasan; j=listrik dan bahan bakar operasi | * | 1,5 |
| L3.OPS75.ENERGI_PER_UNIT | t=ruang komersial; j=listrik dan bahan bakar operasi | * | 0,3 |
| L3.OPS75.HARGA_ENERGI_OPS | j=listrik dan bahan bakar operasi | * | 1500 |
| L3.OPS75.LISTRIK_FASILITAS | - | * | 400000000 |
| L3.OPS75.AIR_FASILITAS | - | * | 120000000 |
| L3.OPS75.PEML_ALAT_RUTIN | - | * | 350000000 |
| L3.OPS75.PEML_JALAN_REL | - | * | 900000000 |
| L3.OPS75.KEAMANAN_KEBERSIHAN | - | * | 750000000 |
| L3.OPS75.KESELAMATAN_LAYANAN | - | * | 200000000 |
| L3.OPS75.ASURANSI_ASET | - | * | 450000000 |
| L3.OPS75.UTIL_NORMAL | - | * | 0,8 |
| L3.OPS75.MODE_AKUNTANSI | o=konsesi jalan tol | * | ASET_TAKBERWUJUD |
| L3.OPS75.MODE_AKUNTANSI | o=konsesi jalur rel | * | ASET_KEUANGAN |
| L3.OPS75.MODE_AKUNTANSI | o=konsesi bandara | * | CAMPURAN |
| L3.OPS75.PORSI_JAMINAN | o=konsesi jalur rel | * | 1 |
| L3.OPS75.PORSI_JAMINAN | o=konsesi bandara | * | 0,4 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi jalan tol | 2027-03 | 5000000000 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi jalur rel | 2027-01 | 8000000000 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi jalur rel | 2027-02 | 6000000000 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi jalur rel | 2027-03 | 9000000000 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi bandara | 2027-01 | 12000000000 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi bandara | 2027-02 | 10000000000 |
| L3.OPS75.BIAYA_SERTIFIKAT | o=konsesi bandara | 2027-03 | 14000000000 |
| L3.OPS75.MARGIN_KONSTR | o=konsesi jalan tol | * | 0,03 |
| L3.OPS75.MARGIN_KONSTR | o=konsesi jalur rel | * | 0,05 |
| L3.OPS75.MARGIN_KONSTR | o=konsesi bandara | * | 0,04 |
| L3.OPS75.PORSI_KANAL_KONSTRUKSI | c=konstruksi | * | 1 |
| L3.OPS75.HARI_UTANG_KONTRAKTOR | - | * | 45 |
| L3.OPS75.TARIF_BUNGA_KAPITAL | o=konsesi bandara | * | 0,095 |
| L3.OPS75.PORSI_LALIN_KONSESI | o=konsesi jalan tol | * | 0,8 |
| L3.OPS75.PORSI_LALIN_KONSESI | o=konsesi jalur rel | * | 0,05 |
| L3.OPS75.PORSI_LALIN_KONSESI | o=konsesi bandara | * | 0,15 |
| L3.OPS75.SISA_LALIN_PROYEKSI | o=konsesi jalan tol | 2027-01 | 1100000000 |
| L3.OPS75.SISA_LALIN_PROYEKSI | o=konsesi jalan tol | 2027-02 | 1097820000 |
| L3.OPS75.SISA_LALIN_PROYEKSI | o=konsesi jalan tol | 2027-03 | 1096200000 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi jalan tol | 2027-01 | 300 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi jalan tol | 2027-02 | 299 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi jalan tol | 2027-03 | 298 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi jalur rel | 2027-01 | 360 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi jalur rel | 2027-02 | 359 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi jalur rel | 2027-03 | 358 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi bandara | 2027-01 | 420 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi bandara | 2027-02 | 419 |
| L3.OPS75.SISA_BULAN_MASA | o=konsesi bandara | 2027-03 | 418 |
| L3.OPS75.SUKU_EFEKTIF | o=konsesi jalur rel | * | 0,09 |
| L3.OPS75.SUKU_EFEKTIF | o=konsesi bandara | * | 0,09 |
| L3.OPS75.PEMBAYARAN_KETERSEDIAAN | o=konsesi jalur rel | 2027-03 | 5000000000 |
| L3.OPS75.PERSEN_BAGI_HASIL | o=konsesi jalan tol | * | 0,01 |
| L3.OPS75.PERSEN_BAGI_HASIL | o=konsesi bandara | * | 0,05 |
| L3.OPS75.KEWAJIBAN_TETAP | o=konsesi bandara | 2027-02 | 10000000000 |
| L3.OPS75.TARIF_AKRESI | o=konsesi bandara | * | 0,085 |
| L3.OPS75.BAYAR_TETAP | o=konsesi bandara | 2027-03 | 3000000000 |
| L3.OPS75.KLAIM_KOMP | o=konsesi jalur rel | * | 1500000000 |
| L3.OPS75.KLAIM_KOMP | o=konsesi jalan tol | 2027-02 | 2000000000 |
| L3.OPS75.PORSI_KANAL_KOMPENSASI | c=pemberi konsesi | * | 1 |
| L3.OPS75.TERIMA_KOMP | o=konsesi jalur rel | 2027-03 | 3000000000 |
| L3.OPS75.ESTIMASI_BESAR | o=konsesi jalan tol | * | 60000000000 |
| L3.OPS75.ESTIMASI_BESAR | o=konsesi bandara | * | 24000000000 |
| L3.OPS75.SIKLUS_PEML | o=konsesi jalan tol | * | 60 |
| L3.OPS75.SIKLUS_PEML | o=konsesi bandara | * | 96 |
| L3.OPS75.DISKONTO_PEML | o=konsesi jalan tol | * | 0,08 |
| L3.OPS75.DISKONTO_PEML | o=konsesi bandara | * | 0,08 |
| L3.OPS75.PEKERJAAN_BESAR | o=konsesi jalan tol | 2027-02 | 6000000000 |
| L3.OPS75.HARI_LANGGAR | o=konsesi jalan tol | 2027-02 | 3 |
| L3.OPS75.DENDA_PER_HARI | o=konsesi jalan tol | * | 25000000 |
| L3.OPS75.PERSEN_BIAYA_PENERBIT | c=pengguna uang elektronik | * | 0,01 |

| Saldo awal 31 Des 2026 | Anggota | Nilai |
|---|---|---|
| L1.15.KAS | - | 85.000.000.000 |
| L1.14.PIUTANG | c=pengguna tunai | 450.000.000 |
| L1.14.PIUTANG | c=pengguna uang elektronik | 1.500.000.000 |
| L1.14.PIUTANG | c=maskapai dan operator kereta | 13.000.000.000 |
| L1.14.CKPN_SALDO | c=maskapai dan operator kereta | 130.000.000 |
| L1.14.PIUTANG | c=penyewa komersial | 1.300.000.000 |
| L1.14.CKPN_SALDO | c=penyewa komersial | 26.000.000 |
| L2.E5.STOK_UNIT | m=material pemeliharaan jalan dan rel | 15.000 |
| L2.E5.SALDO_BAHAN | m=material pemeliharaan jalan dan rel | 225.000.000 |
| L2.E5.ASET_KONTRAK | c=maskapai dan operator kereta | 3.600.000.000 |
| L2.E5.ASET_KONTRAK | c=penyewa komersial | 330.000.000 |
| L2.E5.SALDO_MUKA | c=penyewa komersial | 800.000.000 |
| L2.E5.SALDO_DEPOSIT | c=penyewa komersial | 3.000.000.000 |
| L2.E5.SALDO_HAK | o=konsesi jalan tol | 2.600.000.000.000 |
| L2.E5.SALDO_UTANG_BAGI | o=konsesi jalan tol | 300.000.000 |
| L2.E5.SALDO_PROVISI | o=konsesi jalan tol | 18.000.000.000 |
| L2.E5.SALDO_PIUT_KONS | o=konsesi jalur rel | 150.000.000.000 |
| L2.E5.SALDO_PIUT_KOMP | o=konsesi jalur rel | 4.000.000.000 |
| L2.E5.UTANG_KONTRAKTOR | o=konsesi jalur rel | 11.280.000.000 |
| L2.E5.SALDO_HAK | o=konsesi bandara | 320.000.000.000 |
| L2.E5.SALDO_PIUT_KONS | o=konsesi bandara | 60.000.000.000 |
| L2.E5.SALDO_UTANG_BAGI | o=konsesi bandara | 290.000.000 |
| L2.E5.SALDO_LIAB_KONS | o=konsesi bandara | 85.000.000.000 |
| L2.E5.SALDO_PROVISI | o=konsesi bandara | 5.000.000.000 |
| L2.E5.UTANG_KONTRAKTOR | o=konsesi bandara | 17.720.000.000 |
| L1.11.HARGA | a=gedung kantor dan gerbang | 180.000.000.000 |
| L1.11.AKUM | a=gedung kantor dan gerbang | 72.000.000.000 |
| L1.11.HARGA | a=peralatan tol dan sistem | 95.000.000.000 |
| L1.11.AKUM | a=peralatan tol dan sistem | 54.000.000.000 |
| L1.11.HARGA | a=kendaraan operasional | 6.000.000.000 |
| L1.11.AKUM | a=kendaraan operasional | 2.850.000.000 |
| L1.11.HARGA | a=peralatan kantor | 4.000.000.000 |
| L1.11.AKUM | a=peralatan kantor | 2.500.000.000 |
| L1.12.PINJAMAN | f=kredit investasi | 1.700.000.000.000 |
| L1.12.PREPAID_SALDO | - | 300.000.000 |
| L1.12.AKRUAL | - | 4.000.000.000 |
| L1.12.PROVISI | - | 400.000.000 |
| L1.14.UTANG_BAHAN | - | 250.000.000 |
| L1.14.UTANG_LAIN | - | 6.000.000.000 |
| L1.9.UTANG_GAJI | k=LANGSUNG | 70.838.710 |
| L1.9.UTANG_BPJS | k=LANGSUNG | 23.376.774 |
| L1.9.UTANG_THR | k=LANGSUNG | 411.750.000 |
| L1.9.UTANG_GAJI | k=TIDAK_LANGSUNG | 42.580.645 |
| L1.9.UTANG_BPJS | k=TIDAK_LANGSUNG | 14.051.613 |
| L1.9.UTANG_THR | k=TIDAK_LANGSUNG | 247.500.000 |
| L1.9.UTANG_GAJI | k=STAF_PABRIK | 41.935.484 |
| L1.9.UTANG_BPJS | k=STAF_PABRIK | 13.838.710 |
| L1.9.UTANG_THR | k=STAF_PABRIK | 243.750.000 |
| L1.9.UTANG_GAJI | k=JUAL | 11.354.839 |
| L1.9.UTANG_BPJS | k=JUAL | 3.747.097 |
| L1.9.UTANG_THR | k=JUAL | 66.000.000 |
| L1.9.UTANG_GAJI | k=UMUM | 69.677.419 |
| L1.9.UTANG_BPJS | k=UMUM | 22.993.548 |
| L1.9.UTANG_THR | k=UMUM | 405.000.000 |
| L1.9.LIAB_IMBALAN | - | 12.000.000.000 |
| L1.13.SALDO_PPN | - | 3.000.000.000 |
| L1.13.UTANG_PPH | - | 4.000.000.000 |
| L1.13.PAJAK_TANGGUHAN_SALDO | - | 200.000.000 |
| L1.13.MODAL | - | 900.000.000.000 |
| L1.13.SALDO_LABA | - | 620.670.605.161 |

Saldo awal yang tidak tercantum bernilai nol. Neraca pembuka: aset 3.393.399.000.000,00 = liabilitas 1.872.728.394.839,00 + ekuitas 1.520.670.605.161,00.

## 3. Langkah hitung per bulan

## Januari 2027

### Kapasitas dan volume (K-20 sampai K-23a)
| Tipe | Unit tersedia | Kapasitas = unit × hari × maksimum per hari | Terjual | Ditagih | Jam orang | Jam alat | Luas (m²) |
|---|---|---|---|---|---|---|---|
| kapasitas lajur jalan atau rel | 160 | 160 × 31 × 500 = 2.480.000 | 2.200.000 | 2.200.000 | 8.800,00 | 1.100,00 | 560.000 |
| kapasitas terminal dan landasan | 10 | 10 × 31 × 900 = 279.000 | 230.000 | 230.000 | 4.600,00 | 460,00 | 20.000 |
| ruang komersial | 12.000 | 12.000 × 31 × 1 = 372.000 | 294.500 | 294.500 | 589,00 | 0,00 | 12.000 |

- Utilisasi total = 2.724.500 ÷ 3.131.000 = 0,87016927; faktor serap = min(1; 0,87016927 ÷ 0,8) = 1.
- Lalu lintas total = 2.200.000 + 230.000 = 2.430.000. Omzet penyewa = 294.500 × 30.000 = 8.835.000.000.

### Pendapatan (K-10 sampai K-16)
| Tipe × kanal | Kotor = ditagih × tarif | Potongan | Tak terbayar | Neto |
|---|---|---|---|---|
| kapasitas lajur jalan atau rel × pengguna tunai | 420.000 × 12.000 = 5.040.000.000,00 | 0,00 | 20.160.000,00 | 5.019.840.000,00 |
| kapasitas lajur jalan atau rel × pengguna uang elektronik | 1.750.000 × 12.000 = 21.000.000.000,00 | 420.000.000,00 | 123.480.000,00 | 20.456.520.000,00 |
| kapasitas lajur jalan atau rel × maskapai dan operator kereta | 30.000 × 35.000 = 1.050.000.000,00 | 0,00 | 0,00 | 1.050.000.000,00 |
| kapasitas terminal dan landasan × maskapai dan operator kereta | 230.000 × 50.000 = 11.500.000.000,00 | 345.000.000,00 | 0,00 | 11.155.000.000,00 |
| ruang komersial × penyewa komersial | 294.500 × 7.000 = 2.061.500.000,00 | 0,00 | 0,00 | 2.061.500.000,00 |

- Bagi hasil omzet = 8.835.000.000 × 7% = 618.450.000,00.
| Kanal | Neto kapasitas | Neto kanal | Bersih kanal |
|---|---|---|---|
| pengguna tunai | 5.019.840.000,00 | 5.019.840.000,00 | 5.019.840.000,00 |
| pengguna uang elektronik | 20.456.520.000,00 | 20.456.520.000,00 | 20.456.520.000,00 |
| maskapai dan operator kereta | 12.205.000.000,00 | 12.205.000.000,00 | 12.205.000.000,00 |
| penyewa komersial | 2.061.500.000,00 | 2.679.950.000,00 | 2.679.950.000,00 |
| pemberi konsesi | 0,00 | 0,00 | 1.500.000.000,00 |
| konstruksi | 0,00 | 0,00 | 20.880.000.000,00 |

- Pendapatan bersih = neto 40.361.310.000,00 + konstruksi 20.880.000.000,00 + kompensasi 1.500.000.000,00 = **62.741.310.000,00**.

### Penerimaan di muka, jaminan, aset kontrak (K-18 sampai K-19a)
- Di muka pengguna uang elektronik: 0,00 + 300.000.000,00 − 100.000.000,00 = 200.000.000,00.
- Di muka penyewa komersial: 800.000.000,00 + 2.400.000.000,00 − 400.000.000,00 = 2.800.000.000,00.
- Uang jaminan: 3.000.000.000,00 + 500.000.000,00 − 0,00 = 3.500.000.000,00.
- Aset kontrak: maskapai dan operator kereta 12.205.000.000,00 × 10/31 = 3.937.096.774,19; penyewa komersial 2.061.500.000,00 × 5/31 = 332.500.000,00.

### Bahan dan energi (K-24 sampai K-28)
- Pemakaian 22.460,00; target stok 16.590,00 × 20/31 = 10.703,23; dibeli 22.460,00 + 10.703,23 − 15.000,00 = 18.163,23; × 15.000 = 272.448.387,10.
- Harga rata-rata = (225.000.000,00 + 272.448.387,10) ÷ (15.000,00 + 18.163,23) = 15000; dipakai 336.900.000,00; saldo 160.548.387,10.
- Energi langsung (terjual × energi per unit × 1.500 × indeks): kapasitas lajur jalan atau rel 165.660.000,00; kapasitas terminal dan landasan 519.570.000,00; ruang komersial 133.055.100,00; jumlah 818.285.100,00.

### SDM (K-50 sampai K-58)
| Kelompok | Dasar upah | Gaji | Harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.100.000,00 | 603.900.000,00 | 138.000.000,00 | 45.750.000,00 | 45.750.000,00 | 57.864.600,00 | 891.264.600,00 | 95.729.032,26 | 22.399.200,00 |
| TIDAK_LANGSUNG | 5.500.000,00 | 346.500.000,00 | 0,00 | 27.500.000,00 | 27.500.000,00 | 34.782.000,00 | 436.282.000,00 | 44.709.677,42 | 13.464.000,00 |
| STAF_PABRIK | 13.000.000,00 | 325.000.000,00 | 0,00 | 27.083.333,33 | 27.083.333,33 | 31.755.000,00 | 410.921.666,67 | 41.935.483,87 | 12.292.258,06 |
| JUAL | 11.000.000,00 | 88.000.000,00 | 0,00 | 7.333.333,33 | 7.333.333,33 | 9.115.200,00 | 111.781.866,67 | 11.354.838,71 | 3.528.464,52 |
| UMUM | 18.000.000,00 | 540.000.000,00 | 0,00 | 45.000.000,00 | 90.000.000,00 | 44.916.000,00 | 719.916.000,00 | 69.677.419,35 | 17.386.838,71 |

- Utang THR: 1.374.000.000,00 + 152.666.666,67 − dibayar 0,00 = 1.526.666.666,67. Utang bonus: 0,00 + 197.666.666,67 = 197.666.666,67.

### Aset, sewa, dibayar di muka (K-60 sampai K-65)
| Aset | Harga akhir | Penyusutan | Akumulasi akhir | AdP | Laba pelepasan |
|---|---|---|---|---|---|
| gedung kantor dan gerbang | 180.000.000.000,00 | 750.000.000,00 | 72.750.000.000,00 | 0,00 | 0,00 |
| peralatan tol dan sistem | 95.000.000.000,00 | 937.500.000,00 | 54.937.500.000,00 | 0,00 | 0,00 |
| peralatan gerbang baru | 0,00 | 0,00 | 0,00 | 4.000.000.000,00 | 0,00 |
| kendaraan operasional | 6.000.000.000,00 | 59.375.000,00 | 2.909.375.000,00 | 0,00 | 0,00 |
| peralatan kantor | 4.000.000.000,00 | 83.333.333,33 | 2.583.333.333,33 | 0,00 | 0,00 |

- Sewa: liabilitas 0,00 + baru 0,00 + bunga 0,00 − bayar 0,00 = 0,00; penyusutan 0,00; aset hak guna 0,00.
- Dibayar di muka: 300.000.000,00 + 1.800.000.000,00 − 175.000.000,00 = 1.925.000.000,00.

### Pool overhead dan beban pokok per tipe (K-29 sampai K-34)
| Pool | Bagian dasar | Mengikuti kegiatan | Variabel | Tetap terserap | ke kapasitas lajur jalan atau rel | ke kapasitas terminal dan landasan | ke ruang komersial |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 436.282.000,00 | 0,00 | 87.256.400,00 | 349.025.600,00 | 274.450.039,32 | 143.462.520,55 | 18.369.440,13 |
| staf operasi | 410.921.666,67 | 0,00 | 0,00 | 410.921.666,67 | 258.496.723,62 | 135.123.287,34 | 17.301.655,71 |
| penyusutan aset operasi | 1.687.500.000,00 | 0,00 | 0,00 | 1.687.500.000,00 | 1.189.903.846,15 | 497.596.153,85 | 0,00 |
| listrik fasilitas | 401.600.000,00 | 187.948.800,00 | 200.800.000,00 | 200.800.000,00 | 283.179.487,18 | 118.420.512,82 | 0,00 |
| air dan utilitas | 120.480.000,00 | 41.030.970,00 | 48.192.000,00 | 72.288.000,00 | 97.286.107,54 | 10.170.820,33 | 13.023.072,12 |
| pemeliharaan peralatan | 351.400.000,00 | 140.961.600,00 | 105.420.000,00 | 245.980.000,00 | 247.782.051,28 | 103.617.948,72 | 0,00 |
| pemeliharaan bangunan | 903.600.000,00 | 0,00 | 0,00 | 903.600.000,00 | 854.756.756,76 | 30.527.027,03 | 18.316.216,22 |
| kebersihan dan keamanan | 753.000.000,00 | 0,00 | 0,00 | 753.000.000,00 | 712.297.297,30 | 25.439.189,19 | 15.263.513,51 |
| keselamatan dan mutu | 200.800.000,00 | 0,00 | 0,00 | 200.800.000,00 | 162.143.512,57 | 16.951.367,22 | 21.705.120,21 |
| asuransi operasi | 451.800.000,00 | 0,00 | 0,00 | 451.800.000,00 | 318.576.923,08 | 133.223.076,92 | 0,00 |

- Beban menganggur = 5.275.715.266,67 × (1 − 1) = 0,00. Kolom "ke" hanya alokasi bagian dasar; bagian mengikuti kegiatan ditambahkan di tabel berikut.
| Tipe | Material | Upah langsung | Energi | Overhead (dasar + kegiatan) | Beban pokok tipe |
|---|---|---|---|---|---|
| kapasitas lajur jalan atau rel | 330.000.000,00 | 560.663.984,56 | 165.660.000,00 | 4.398.872.744,79 + 265.056.000,00 = 4.663.928.744,79 | 5.720.252.729,35 |
| kapasitas terminal dan landasan | 6.900.000,00 | 293.074.355,57 | 519.570.000,00 | 1.214.531.903,98 + 100.450.200,00 = 1.314.982.103,98 | 2.134.526.459,54 |
| ruang komersial | 0,00 | 37.526.259,88 | 133.055.100,00 | 103.979.017,90 + 4.435.170,00 = 108.414.187,90 | 278.995.547,77 |

### Konsesi (K-35a sampai K-35l)
| Pos | konsesi jalan tol | konsesi jalur rel | konsesi bandara |
|---|---|---|---|
| Biaya konstruksi | 0,00 | 8.000.000.000,00 | 12.000.000.000,00 |
| Pendapatan konstruksi | 0,00 | 8.400.000.000,00 | 12.480.000.000,00 |
| Bagian dijamin | 0,00 | 8.400.000.000,00 | 4.992.000.000,00 |
| Utang kontraktor menurut hari = biaya × 1,11 × 45/31 | 0,00 | 12.890.322.580,65 | 19.335.483.870,97 |
| Batas utang kontraktor = saldo lalu + biaya × 1,11 | 0,00 | 20.160.000.000,00 | 31.040.000.000,00 |
| **Utang kontraktor** (yang lebih kecil) | 0,00 | 12.890.322.580,65 | 19.335.483.870,97 |
| Bunga dikapitalisasi = hak lalu × tingkat ÷ 12 | 0,00 | 0,00 | 2.533.333.333,33 |
| Kewajiban tetap baru | 0,00 | 0,00 | 0,00 |
| Penambahan hak | 0,00 | 0,00 | 10.021.333.333,33 |
| Lalu lintas perjanjian | 2.179.600,00 | 136.225,00 | 408.675,00 |
| Amortisasi hak | 5.151.781.818,18 | 0,00 | 0,00 |
| **Saldo hak** | 2.594.848.218.181,82 | 0,00 | 330.021.333.333,33 |
| Bunga efektif | 0,00 | 1.125.000.000,00 | 450.000.000,00 |
| Pembayaran ketersediaan | 0,00 | 0,00 | 0,00 |
| **Saldo piutang konsesi** | 0,00 | 159.525.000.000,00 | 65.442.000.000,00 |
| Bagi hasil (= utang akhir) | 322.890.480,00 | 0,00 | 302.709.825,00 |
| Disetor (= utang lalu) | 300.000.000,00 | 0,00 | 290.000.000,00 |
| Akresi liabilitas | 0,00 | 0,00 | 602.083.333,33 |
| Pembayaran tetap | 0,00 | 0,00 | 0,00 |
| **Saldo liabilitas konsesi** | 0,00 | 0,00 | 85.602.083.333,33 |
| Tambahan provisi | 1.000.000.000,00 | 0,00 | 250.000.000,00 |
| Akresi provisi | 120.000.000,00 | 0,00 | 33.333.333,33 |
| Pekerjaan besar dibayar | 0,00 | 0,00 | 0,00 |
| **Saldo provisi** | 19.120.000.000,00 | 0,00 | 5.283.333.333,33 |
| Kompensasi diakui | 0,00 | 1.500.000.000,00 | 0,00 |
| Kompensasi diterima | 0,00 | 0,00 | 0,00 |
| **Saldo piutang kompensasi** | 0,00 | 5.500.000.000,00 | 0,00 |

- Amortisasi tol = (2.600.000.000.000,00 + 0,00) × 2.179.600 ÷ 1.100.000.000 = 5.151.781.818,18.
- Bagi hasil: tol 40.361.310.000,00 × 0,8 × 1% = 322.890.480,00; bandara 40.361.310.000,00 × 0,15 × 5% = 302.709.825,00.
- Biaya layanan pembayaran = 20.456.520.000,00 × 1% = 204.565.200,00. Denda = 0,00.

### Laba rugi (K-37, K-44, K-45, K-100)
- Beban pokok = tipe 8.133.774.736,67 + menganggur 0,00 + konstruksi 20.000.000.000,00 + amortisasi 5.151.781.818,18 + bagi hasil 625.600.305,00 + provisi 1.250.000.000,00 + layanan pembayaran 204.565.200,00 = **35.365.722.059,85**.
- Beban penjualan = komisi 40.913.040,00 + promosi 301.200.000,00 + SDM 111.781.866,67 + penyusutan 59.375.000,00 + kerugian piutang -403.601,61 = **512.866.305,05**.
- Beban umum = tunai 835.000.000 × 1,004 = 838.340.000,00 + SDM 719.916.000,00 + penyusutan 83.333.333,33 + imbalan kerja 90.000.000,00 + amortisasi 175.000.000,00 + biaya bersama 150.000.000,00 = **2.056.589.333,33**.
- Lain-lain = laba pelepasan 0,00 + bunga efektif 1.575.000.000,00 − denda 0,00 + lain 0,00 − provisi umum 250.000.000,00 = **1.325.000.000,00**.
- Laba usaha = 62.741.310.000,00 − 35.365.722.059,85 − 512.866.305,05 − 2.056.589.333,33 + 1.325.000.000,00 = **26.131.132.301,76**.
- Beban keuangan = bunga pinjaman 13.458.333.333,33 + rekening koran 0,00 + sewa 0,00 + akresi liabilitas 602.083.333,33 + akresi provisi 153.333.333,33 − dikapitalisasi 2.533.333.333,33 − pendapatan bunga 150.000.000,00 = **11.530.416.666,67**.
- Laba sebelum pajak = **14.600.715.635,10**. PPh berjalan = (14.600.715.635,10 + 150.000.000,00) × 22% = 3.245.157.439,72; beban kini 3.245.157.439,72; tangguhan 200.000.000,00 − 210.000.000,00 = -10.000.000,00. Laba bersih = **11.365.558.195,38**.
- Penyusutan total = aset tetap 1.830.208.333,33 + hak guna 0,00 + amortisasi hak 5.151.781.818,18 = 6.981.990.151,52; EBITDA 33.113.122.453,28.

### Pajak dan modal kerja (K-66, K-80 sampai K-96)
- PPN keluaran = (40.361.310.000,00 − 500.000.000,00 + 2.700.000.000,00) × 11% = 4.681.744.100,00.
- Biaya operasi tunai = pool 4–10 3.552.621.370,00 + energi 818.285.100,00 + layanan pembayaran 204.565.200,00 = 4.575.471.670,00; pembelian non-bahan = 838.340.000,00 + 4.575.471.670,00 + 301.200.000,00 = 5.715.011.670,00.
- PPN masukan = (bahan 272.448.387,10 + non-bahan 5.715.011.670,00 + belanja modal 4.000.000.000,00 + konsesi 20.000.000.000,00) × 11% = 3.298.620.606,28.
- Saldo PPN = 3.000.000.000,00 + 4.681.744.100,00 − 3.298.620.606,28 − setoran 3.000.000.000,00 = 1.383.123.493,72.
- Utang PPh = 4.000.000.000,00 + 3.245.157.439,72 − 2.800.000.000,00 − 0,00 = 4.445.157.439,72.
| Kanal | Piutang = (neto − diperhitungkan) × 1,11 × DSO ÷ hari | Cadangan |
|---|---|---|
| pengguna tunai | (5.019.840.000,00 − 0,00) × 1,11 × 1/31 = 179.742.658,06 | 0,00 |
| pengguna uang elektronik | (20.456.520.000,00 − 100.000.000,00) × 1,11 × 2/31 = 1.457.789.496,77 | 0,00 |
| maskapai dan operator kereta | (12.205.000.000,00 − 0,00) × 1,11 × 30/31 = 13.110.532.258,06 | 131.105.322,58 |
| penyewa komersial | (2.679.950.000,00 − 400.000.000,00) × 1,11 × 15/31 = 1.224.553.790,32 | 24.491.075,81 |

- Utang usaha = 272.448.387,10 × 1,11 × 30/31 = 292.662.299,69; utang lain-lain = 5.715.011.670,00 × 1,11 × 30/31 = 6.139.028.664,87; akrual = (838.340.000,00 + 4.575.471.670,00) × 6/31 = 1.047.834.516,77.
- Imbalan kerja = 12.000.000.000,00 + 90.000.000,00 − 0,00 + 0,00 = 12.090.000.000,00; provisi umum = 400.000.000,00 + 250.000.000,00 − 0,00 = 650.000.000,00.
- Aset modal kerja = 15.972.618.203,23 − 155.596.398,39 + 160.548.387,10 + 4.269.596.774,19 + 224.967.000.000,00 + 5.500.000.000,00 + 1.925.000.000,00 = **252.639.166.966,13**.
- Liabilitas modal kerja (utang usaha, lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan, PPh, PPN, provisi umum, di muka, jaminan, kontraktor, bagi hasil, liabilitas konsesi, provisi besar) = 292.662.299,69 + 6.139.028.664,87 + 1.047.834.516,77 + 1.526.666.666,67 + 263.406.451,61 + 69.070.761,29 + 197.666.666,67 + 12.090.000.000,00 + 4.445.157.439,72 + 1.383.123.493,72 + 650.000.000,00 + 3.000.000.000,00 + 3.500.000.000,00 + 32.225.806.451,61 + 625.600.305,00 + 85.602.083.333,33 + 24.403.333.333,33 = **177.461.440.384,29**.

### Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = laba bersih 11.365.558.195,38 + penyusutan 6.981.990.151,52 + tangguhan (-10.000.000,00) − laba pelepasan 0,00 − (252.639.166.966,13 − 234.549.000.000,00) + (177.461.440.384,29 − 172.728.394.839,00) − 0,00 = **4.980.426.926,05**.
- Investasi = 0,00 − 4.000.000.000,00 − 10.021.333.333,33 = **-14.021.333.333,33**. Pendanaan sebelum rekening koran = −15.000.000.000,00 − pokok sewa 0,00 = **-15.000.000.000,00**.
- Kas sebelum rekening koran = 85.000.000.000,00 + 4.980.426.926,05 + (-14.021.333.333,33) + (-15.000.000.000,00) = 60.959.093.592,72; penarikan 0,00; kas akhir **60.959.093.592,72**.
- Aset = kas 60.959.093.592,72 + modal kerja 252.639.166.966,13 + aset tetap 151.819.791.666,67 + AdP 4.000.000.000,00 + hak guna 0,00 + hak konsesi 2.924.869.551.515,15 + pajak tangguhan 210.000.000,00 = **3.394.497.603.740,67**.
- Liabilitas = 177.461.440.384,29 + pinjaman 1.685.000.000.000,00 + sewa 0,00 = **1.862.461.440.384,29**; ekuitas = 900.000.000.000,00 + 632.036.163.356,38 + (0,00) = **1.532.036.163.356,38**.
- Selisih aset − liabilitas − ekuitas = 0; kas metode langsung = 60.959.093.592,72.

### Pos memo per unit (O.1)
- Yield = (40.361.310.000,00 + 1.500.000.000,00 + 1.575.000.000,00) ÷ 2.430.000 = 17.875,024691; biaya = (35.365.722.059,85 − 20.000.000.000,00) ÷ 2.430.000 = 6.323,342411.
- Pemeliharaan rutin per lajur-km = (330.000.000,00 + 903.600.000,00 + 492.361.600,00) ÷ 160 = 10.787.260,000000; aset konsesi dalam pengerjaan = 330.021.333.333,33.

## Februari 2027

### Kapasitas dan volume (K-20 sampai K-23a)
| Tipe | Unit tersedia | Kapasitas = unit × hari × maksimum per hari | Terjual | Ditagih | Jam orang | Jam alat | Luas (m²) |
|---|---|---|---|---|---|---|---|
| kapasitas lajur jalan atau rel | 148 | 148 × 28 × 500 = 2.072.000 | 1.627.000 | 1.627.000 | 6.508,00 | 813,50 | 518.000 |
| kapasitas terminal dan landasan | 10 | 10 × 28 × 900 = 252.000 | 160.000 | 160.000 | 3.200,00 | 320,00 | 20.000 |
| ruang komersial | 12.000 | 12.000 × 28 × 1 = 336.000 | 252.000 | 270.000 | 504,00 | 0,00 | 12.000 |

- Utilisasi total = 2.039.000 ÷ 2.660.000 = 0,76654135; faktor serap = min(1; 0,76654135 ÷ 0,8) = 0,95817669.
- Lalu lintas total = 1.627.000 + 160.000 = 1.787.000. Omzet penyewa = 252.000 × 30.000 = 7.560.000.000.

### Pendapatan (K-10 sampai K-16)
| Tipe × kanal | Kotor = ditagih × tarif | Potongan | Tak terbayar | Neto |
|---|---|---|---|---|
| kapasitas lajur jalan atau rel × pengguna tunai | 300.000 × 12.000 = 3.600.000.000,00 | 0,00 | 14.400.000,00 | 3.585.600.000,00 |
| kapasitas lajur jalan atau rel × pengguna uang elektronik | 1.300.000 × 12.000 = 15.600.000.000,00 | 312.000.000,00 | 91.728.000,00 | 15.196.272.000,00 |
| kapasitas lajur jalan atau rel × maskapai dan operator kereta | 27.000 × 35.000 = 945.000.000,00 | 0,00 | 0,00 | 945.000.000,00 |
| kapasitas terminal dan landasan × maskapai dan operator kereta | 160.000 × 50.000 = 8.000.000.000,00 | 240.000.000,00 | 0,00 | 7.760.000.000,00 |
| ruang komersial × penyewa komersial | 270.000 × 7.000 = 1.890.000.000,00 | 0,00 | 0,00 | 1.890.000.000,00 |

- Bagi hasil omzet = 7.560.000.000 × 7% = 529.200.000,00.
| Kanal | Neto kapasitas | Neto kanal | Bersih kanal |
|---|---|---|---|
| pengguna tunai | 3.585.600.000,00 | 3.585.600.000,00 | 3.585.600.000,00 |
| pengguna uang elektronik | 15.196.272.000,00 | 15.196.272.000,00 | 15.196.272.000,00 |
| maskapai dan operator kereta | 8.705.000.000,00 | 8.705.000.000,00 | 8.705.000.000,00 |
| penyewa komersial | 1.890.000.000,00 | 2.419.200.000,00 | 2.419.200.000,00 |
| pemberi konsesi | 0,00 | 0,00 | 3.500.000.000,00 |
| konstruksi | 0,00 | 0,00 | 16.700.000.000,00 |

- Pendapatan bersih = neto 29.906.072.000,00 + konstruksi 16.700.000.000,00 + kompensasi 3.500.000.000,00 = **50.106.072.000,00**.

### Penerimaan di muka, jaminan, aset kontrak (K-18 sampai K-19a)
- Di muka pengguna uang elektronik: 200.000.000,00 + 0,00 − 100.000.000,00 = 100.000.000,00.
- Di muka penyewa komersial: 2.800.000.000,00 + 0,00 − 400.000.000,00 = 2.400.000.000,00.
- Uang jaminan: 3.500.000.000,00 + 0,00 − 150.000.000,00 = 3.350.000.000,00.
- Aset kontrak: maskapai dan operator kereta 8.705.000.000,00 × 10/28 = 3.108.928.571,43; penyewa komersial 1.890.000.000,00 × 5/28 = 337.500.000,00.

### Bahan dan energi (K-24 sampai K-28)
- Pemakaian 16.590,00; target stok 21.920,00 × 20/28 = 15.657,14; dibeli 16.590,00 + 15.657,14 − 10.703,23 = 21.543,92; × 15.000 = 323.158.755,76.
- Harga rata-rata = (160.548.387,10 + 323.158.755,76) ÷ (10.703,23 + 21.543,92) = 15000; dipakai 248.850.000,00; saldo 234.857.142,86.
- Energi langsung (terjual × energi per unit × 1.500 × indeks): kapasitas lajur jalan atau rel 122.880.639,30; kapasitas terminal dan landasan 362.524.320,00; ruang komersial 114.195.160,80; jumlah 599.600.120,10.

### SDM (K-50 sampai K-58)
| Kelompok | Dasar upah | Gaji | Harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.344.000,00 | 628.056.000,00 | 99.840.000,00 | 47.580.000,00 | 47.580.000,00 | 60.179.184,00 | 883.235.184,00 | 103.985.142,86 | 25.791.078,86 |
| TIDAK_LANGSUNG | 5.720.000,00 | 360.360.000,00 | 0,00 | 28.600.000,00 | 28.600.000,00 | 36.173.280,00 | 453.733.280,00 | 51.480.000,00 | 15.502.834,29 |
| STAF_PABRIK | 13.520.000,00 | 338.000.000,00 | 0,00 | 28.166.666,67 | 28.166.666,67 | 32.345.200,00 | 426.678.533,33 | 48.285.714,29 | 13.862.228,57 |
| JUAL | 11.440.000,00 | 91.520.000,00 | 0,00 | 7.626.666,67 | 7.626.666,67 | 9.415.808,00 | 116.189.141,33 | 13.074.285,71 | 4.035.346,29 |
| UMUM | 18.720.000,00 | 561.600.000,00 | 0,00 | 46.800.000,00 | 93.600.000,00 | 45.896.640,00 | 747.896.640,00 | 80.228.571,43 | 19.669.988,57 |

- Utang THR: 1.526.666.666,67 + 158.773.333,33 − dibayar 0,00 = 1.685.440.000,00. Utang bonus: 197.666.666,67 + 205.573.333,33 = 403.240.000,00.

### Aset, sewa, dibayar di muka (K-60 sampai K-65)
| Aset | Harga akhir | Penyusutan | Akumulasi akhir | AdP | Laba pelepasan |
|---|---|---|---|---|---|
| gedung kantor dan gerbang | 180.000.000.000,00 | 750.000.000,00 | 73.500.000.000,00 | 0,00 | 0,00 |
| peralatan tol dan sistem | 95.000.000.000,00 | 937.500.000,00 | 55.875.000.000,00 | 0,00 | 0,00 |
| peralatan gerbang baru | 0,00 | 0,00 | 0,00 | 7.000.000.000,00 | 0,00 |
| kendaraan operasional | 6.000.000.000,00 | 59.375.000,00 | 2.968.750.000,00 | 0,00 | 0,00 |
| peralatan kantor | 4.000.000.000,00 | 83.333.333,33 | 2.666.666.666,67 | 0,00 | 0,00 |

- Sewa: liabilitas 0,00 + baru 3.862.047.803,44 + bunga 0,00 − bayar 180.000.000,00 = 3.682.047.803,44; penyusutan 160.918.658,48; aset hak guna 3.701.129.144,96.
- Dibayar di muka: 1.925.000.000,00 + 0,00 − 175.000.000,00 = 1.750.000.000,00.

### Pool overhead dan beban pokok per tipe (K-29 sampai K-34)
| Pool | Bagian dasar | Mengikuti kegiatan | Variabel | Tetap terserap | ke kapasitas lajur jalan atau rel | ke kapasitas terminal dan landasan | ke ruang komersial |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 453.733.280,00 | 0,00 | 90.746.656,00 | 347.805.322,53 | 279.484.555,06 | 137.423.260,02 | 21.644.163,45 |
| staf operasi | 426.678.533,33 | 0,00 | 0,00 | 408.833.425,50 | 260.545.234,35 | 128.110.748,30 | 20.177.442,86 |
| penyusutan aset operasi | 1.848.418.658,48 | 0,00 | 0,00 | 1.771.111.675,11 | 1.271.106.614,65 | 500.005.060,46 | 0,00 |
| listrik fasilitas | 402.804.800,00 | 136.973.772,24 | 201.402.400,00 | 192.979.085,34 | 283.043.086,30 | 111.338.399,04 | 0,00 |
| air dan utilitas | 120.841.440,00 | 30.799.462,02 | 48.336.576,00 | 69.472.470,72 | 94.004.570,39 | 9.244.456,83 | 14.560.019,51 |
| pemeliharaan peralatan | 352.454.200,00 | 102.730.329,18 | 105.736.260,00 | 236.399.379,54 | 245.546.839,67 | 96.588.799,87 | 0,00 |
| pemeliharaan bangunan | 906.310.800,00 | 0,00 | 0,00 | 868.405.884,02 | 817.880.450,77 | 31.578.395,78 | 18.947.037,47 |
| kebersihan dan keamanan | 755.259.000,00 | 0,00 | 0,00 | 723.671.570,02 | 681.567.042,31 | 26.315.329,82 | 15.789.197,89 |
| keselamatan dan mutu | 201.402.400,00 | 0,00 | 0,00 | 192.979.085,34 | 153.985.763,53 | 15.143.037,59 | 23.850.284,21 |
| asuransi operasi | 453.155.400,00 | 0,00 | 0,00 | 434.202.942,01 | 311.622.490,80 | 122.580.451,21 | 0,00 |

- Beban menganggur = 5.474.836.619,81 × (1 − 0,95817669) = 228.975.779,68. Kolom "ke" hanya alokasi bagian dasar; bagian mengikuti kegiatan ditambahkan di tabel berikut.
| Tipe | Material | Upah langsung | Energi | Overhead (dasar + kegiatan) | Beban pokok tipe |
|---|---|---|---|---|---|
| kapasitas lajur jalan atau rel | 244.050.000,00 | 562.876.476,45 | 122.880.639,30 | 4.398.786.647,83 + 196.609.022,88 = 4.595.395.670,71 | 5.525.202.786,45 |
| kapasitas terminal dan landasan | 4.800.000,00 | 276.767.781,90 | 362.524.320,00 | 1.178.327.938,92 + 70.088.035,20 = 1.248.415.974,12 | 1.892.508.076,02 |
| ruang komersial | 0,00 | 43.590.925,65 | 114.195.160,80 | 114.968.145,39 + 3.806.505,36 = 118.774.650,75 | 276.560.737,20 |

### Konsesi (K-35a sampai K-35l)
| Pos | konsesi jalan tol | konsesi jalur rel | konsesi bandara |
|---|---|---|---|
| Biaya konstruksi | 0,00 | 6.000.000.000,00 | 10.000.000.000,00 |
| Pendapatan konstruksi | 0,00 | 6.300.000.000,00 | 10.400.000.000,00 |
| Bagian dijamin | 0,00 | 6.300.000.000,00 | 4.160.000.000,00 |
| Utang kontraktor menurut hari = biaya × 1,11 × 45/28 | 0,00 | 10.703.571.428,57 | 17.839.285.714,29 |
| Batas utang kontraktor = saldo lalu + biaya × 1,11 | 0,00 | 19.550.322.580,65 | 30.435.483.870,97 |
| **Utang kontraktor** (yang lebih kecil) | 0,00 | 10.703.571.428,57 | 17.839.285.714,29 |
| Bunga dikapitalisasi = hak lalu × tingkat ÷ 12 | 0,00 | 0,00 | 2.612.668.888,89 |
| Kewajiban tetap baru | 0,00 | 0,00 | 10.000.000.000,00 |
| Penambahan hak | 0,00 | 0,00 | 18.852.668.888,89 |
| Lalu lintas perjanjian | 1.631.200,00 | 101.950,00 | 305.850,00 |
| Amortisasi hak | 3.855.565.041,17 | 0,00 | 0,00 |
| **Saldo hak** | 2.590.992.653.140,65 | 0,00 | 348.874.002.222,22 |
| Bunga efektif | 0,00 | 1.196.437.500,00 | 490.815.000,00 |
| Pembayaran ketersediaan | 0,00 | 0,00 | 0,00 |
| **Saldo piutang konsesi** | 0,00 | 167.021.437.500,00 | 70.092.815.000,00 |
| Bagi hasil (= utang akhir) | 239.248.576,00 | 0,00 | 224.295.540,00 |
| Disetor (= utang lalu) | 322.890.480,00 | 0,00 | 302.709.825,00 |
| Akresi liabilitas | 0,00 | 0,00 | 606.348.090,28 |
| Pembayaran tetap | 0,00 | 0,00 | 0,00 |
| **Saldo liabilitas konsesi** | 0,00 | 0,00 | 96.208.431.423,61 |
| Tambahan provisi | 1.000.000.000,00 | 0,00 | 250.000.000,00 |
| Akresi provisi | 127.466.666,67 | 0,00 | 35.222.222,22 |
| Pekerjaan besar dibayar | 6.000.000.000,00 | 0,00 | 0,00 |
| **Saldo provisi** | 14.247.466.666,67 | 0,00 | 5.568.555.555,56 |
| Kompensasi diakui | 2.000.000.000,00 | 1.500.000.000,00 | 0,00 |
| Kompensasi diterima | 0,00 | 0,00 | 0,00 |
| **Saldo piutang kompensasi** | 2.000.000.000,00 | 7.000.000.000,00 | 0,00 |

- Amortisasi tol = (2.594.848.218.181,82 + 0,00) × 1.631.200 ÷ 1.097.820.000 = 3.855.565.041,17.
- Bagi hasil: tol 29.906.072.000,00 × 0,8 × 1% = 239.248.576,00; bandara 29.906.072.000,00 × 0,15 × 5% = 224.295.540,00.
- Biaya layanan pembayaran = 15.196.272.000,00 × 1% = 151.962.720,00. Denda = 75.000.000,00.

### Laba rugi (K-37, K-44, K-45, K-100)
- Beban pokok = tipe 7.694.271.599,67 + menganggur 228.975.779,68 + konstruksi 16.000.000.000,00 + amortisasi 3.855.565.041,17 + bagi hasil 463.544.116,00 + provisi 1.250.000.000,00 + layanan pembayaran 151.962.720,00 = **29.644.319.256,52**.
- Beban penjualan = komisi 30.392.544,00 + promosi 201.402.400,00 + SDM 116.189.141,33 + penyusutan 59.375.000,00 + kerugian piutang -28.055.019,82 = **379.304.065,52**.
- Beban umum = tunai 835.000.000 × 1,007012 = 840.855.020,00 + SDM 747.896.640,00 + penyusutan 83.333.333,33 + imbalan kerja 90.000.000,00 + amortisasi 175.000.000,00 + biaya bersama 150.000.000,00 = **2.087.084.993,33**.
- Lain-lain = laba pelepasan 0,00 + bunga efektif 1.687.252.500,00 − denda 75.000.000,00 + lain 120.000.000,00 − provisi umum 0,00 = **1.732.252.500,00**.
- Laba usaha = 50.106.072.000,00 − 29.644.319.256,52 − 379.304.065,52 − 2.087.084.993,33 + 1.732.252.500,00 = **19.727.616.184,63**.
- Beban keuangan = bunga pinjaman 13.339.583.333,33 + rekening koran 0,00 + sewa 0,00 + akresi liabilitas 606.348.090,28 + akresi provisi 162.688.888,89 − dikapitalisasi 2.612.668.888,89 − pendapatan bunga 150.000.000,00 = **11.345.951.423,61**.
- Laba sebelum pajak = **8.381.664.761,02**. PPh berjalan = (22.982.380.396,11 + 300.000.000,00) × 22% = 5.122.123.687,15; beban kini 1.876.966.247,42; tangguhan 210.000.000,00 − 230.000.000,00 = -20.000.000,00. Laba bersih = **6.524.698.513,59**.
- Penyusutan total = aset tetap 1.830.208.333,33 + hak guna 160.918.658,48 + amortisasi hak 3.855.565.041,17 = 5.846.692.032,98; EBITDA 25.574.308.217,61.

### Pajak dan modal kerja (K-66, K-80 sampai K-96)
- PPN keluaran = (29.906.072.000,00 − 500.000.000,00 + 0,00) × 11% = 3.234.667.920,00.
- Biaya operasi tunai = pool 4–10 3.462.731.603,44 + energi 599.600.120,10 + layanan pembayaran 151.962.720,00 = 4.214.294.443,54; pembelian non-bahan = 840.855.020,00 + 4.214.294.443,54 + 201.402.400,00 = 5.256.551.863,54.
- PPN masukan = (bahan 323.158.755,76 + non-bahan 5.256.551.863,54 + belanja modal 3.000.000.000,00 + konsesi 22.000.000.000,00) × 11% = 3.363.768.168,12.
- Saldo PPN = 1.383.123.493,72 + 3.234.667.920,00 − 3.363.768.168,12 − setoran 1.383.123.493,72 = -129.100.248,12.
- Utang PPh = 4.445.157.439,72 + 1.876.966.247,42 − 2.800.000.000,00 − 0,00 = 3.522.123.687,15.
| Kanal | Piutang = (neto − diperhitungkan) × 1,11 × DSO ÷ hari | Cadangan |
|---|---|---|
| pengguna tunai | (3.585.600.000,00 − 0,00) × 1,11 × 1/28 = 142.143.428,57 | 0,00 |
| pengguna uang elektronik | (15.196.272.000,00 − 100.000.000,00) × 1,11 × 2/28 = 1.196.918.708,57 | 0,00 |
| maskapai dan operator kereta | (8.705.000.000,00 − 0,00) × 1,11 × 30/28 = 10.352.732.142,86 | 103.527.321,43 |
| penyewa komersial | (2.419.200.000,00 − 400.000.000,00) × 1,11 × 15/28 = 1.200.702.857,14 | 24.014.057,14 |

- Utang usaha = 323.158.755,76 × 1,11 × 30/28 = 384.328.091,67; utang lain-lain = 5.256.551.863,54 × 1,11 × 30/28 = 6.251.542.037,71; akrual = (840.855.020,00 + 4.214.294.443,54) × 6/28 = 1.083.246.313,62.
- Imbalan kerja = 12.090.000.000,00 + 90.000.000,00 − 60.000.000,00 + 0,00 = 12.120.000.000,00; provisi umum = 650.000.000,00 + 0,00 − 0,00 = 650.000.000,00.
- Aset modal kerja = 12.892.497.137,14 − 127.541.378,57 + 234.857.142,86 + 3.446.428.571,43 + 237.114.252.500,00 + 9.000.000.000,00 + 1.750.000.000,00 = **264.310.493.972,86**.
- Liabilitas modal kerja (utang usaha, lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan, PPh, PPN, provisi umum, di muka, jaminan, kontraktor, bagi hasil, liabilitas konsesi, provisi besar) = 384.328.091,67 + 6.251.542.037,71 + 1.083.246.313,62 + 1.685.440.000,00 + 297.053.714,29 + 78.861.476,57 + 403.240.000,00 + 12.120.000.000,00 + 3.522.123.687,15 − 129.100.248,12 + 650.000.000,00 + 2.500.000.000,00 + 3.350.000.000,00 + 28.542.857.142,86 + 463.544.116,00 + 96.208.431.423,61 + 19.816.022.222,22 = **177.227.589.977,57**.

### Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = laba bersih 6.524.698.513,59 + penyusutan 5.846.692.032,98 + tangguhan (-20.000.000,00) − laba pelepasan 0,00 − (264.310.493.972,86 − 252.639.166.966,13) + (177.227.589.977,57 − 177.461.440.384,29) − 0,00 = **446.213.133,12**.
- Investasi = 0,00 − 3.000.000.000,00 − 18.852.668.888,89 = **-21.852.668.888,89**. Pendanaan sebelum rekening koran = −15.000.000.000,00 − pokok sewa 180.000.000,00 = **-15.180.000.000,00**.
- Kas sebelum rekening koran = 60.959.093.592,72 + 446.213.133,12 + (-21.852.668.888,89) + (-15.180.000.000,00) = 24.372.637.836,95; penarikan 15.627.362.163,05; kas akhir **40.000.000.000,00**.
- Aset = kas 40.000.000.000,00 + modal kerja 264.310.493.972,86 + aset tetap 149.989.583.333,33 + AdP 7.000.000.000,00 + hak guna 3.701.129.144,96 + hak konsesi 2.939.866.655.362,87 + pajak tangguhan 230.000.000,00 = **3.405.097.861.814,02**.
- Liabilitas = 177.227.589.977,57 + pinjaman 1.685.627.362.163,05 + sewa 3.682.047.803,44 = **1.866.536.999.944,05**; ekuitas = 900.000.000.000,00 + 638.560.861.869,97 + (0,00) = **1.538.560.861.869,97**.
- Selisih aset − liabilitas − ekuitas = 0; kas metode langsung = 40.000.000.000,00.

### Pos memo per unit (O.1)
- Yield = (29.906.072.000,00 + 3.500.000.000,00 + 1.687.252.500,00) ÷ 1.787.000 = 19.638,122272; biaya = (29.644.319.256,52 − 16.000.000.000,00) ÷ 1.787.000 = 7.635,321352.
- Pemeliharaan rutin per lajur-km = (244.050.000,00 + 906.310.800,00 + 455.184.529,18) ÷ 148 = 10.848.279,251216; aset konsesi dalam pengerjaan = 348.874.002.222,22.

## Maret 2027

### Kapasitas dan volume (K-20 sampai K-23a)
| Tipe | Unit tersedia | Kapasitas = unit × hari × maksimum per hari | Terjual | Ditagih | Jam orang | Jam alat | Luas (m²) |
|---|---|---|---|---|---|---|---|
| kapasitas lajur jalan atau rel | 160 | 160 × 31 × 500 = 2.480.000 | 2.150.000 | 2.150.000 | 8.600,00 | 1.075,00 | 560.000 |
| kapasitas terminal dan landasan | 10 | 10 × 31 × 900 = 279.000 | 210.000 | 210.000 | 4.200,00 | 420,00 | 20.000 |
| ruang komersial | 12.000 | 12.000 × 31 × 1 = 372.000 | 303.800 | 303.800 | 607,60 | 0,00 | 12.000 |

- Utilisasi total = 2.663.800 ÷ 3.131.000 = 0,8507825; faktor serap = min(1; 0,8507825 ÷ 0,8) = 1.
- Lalu lintas total = 2.150.000 + 210.000 = 2.360.000. Omzet penyewa = 303.800 × 30.000 = 9.114.000.000.

### Pendapatan (K-10 sampai K-16)
| Tipe × kanal | Kotor = ditagih × tarif | Potongan | Tak terbayar | Neto |
|---|---|---|---|---|
| kapasitas lajur jalan atau rel × pengguna tunai | 400.000 × 12.600 = 5.040.000.000,00 | 0,00 | 20.160.000,00 | 5.019.840.000,00 |
| kapasitas lajur jalan atau rel × pengguna uang elektronik | 1.720.000 × 12.600 = 21.672.000.000,00 | 433.440.000,00 | 127.431.360,00 | 21.111.128.640,00 |
| kapasitas lajur jalan atau rel × maskapai dan operator kereta | 30.000 × 35.000 = 1.050.000.000,00 | 0,00 | 0,00 | 1.050.000.000,00 |
| kapasitas terminal dan landasan × maskapai dan operator kereta | 210.000 × 50.000 = 10.500.000.000,00 | 315.000.000,00 | 0,00 | 10.185.000.000,00 |
| ruang komersial × penyewa komersial | 303.800 × 7.000 = 2.126.600.000,00 | 0,00 | 0,00 | 2.126.600.000,00 |

- Bagi hasil omzet = 9.114.000.000 × 7% = 637.980.000,00.
| Kanal | Neto kapasitas | Neto kanal | Bersih kanal |
|---|---|---|---|
| pengguna tunai | 5.019.840.000,00 | 5.019.840.000,00 | 5.019.840.000,00 |
| pengguna uang elektronik | 21.111.128.640,00 | 21.111.128.640,00 | 21.111.128.640,00 |
| maskapai dan operator kereta | 11.235.000.000,00 | 11.235.000.000,00 | 11.235.000.000,00 |
| penyewa komersial | 2.126.600.000,00 | 2.764.580.000,00 | 2.764.580.000,00 |
| pemberi konsesi | 0,00 | 0,00 | 1.500.000.000,00 |
| konstruksi | 0,00 | 0,00 | 29.160.000.000,00 |

- Pendapatan bersih = neto 40.130.548.640,00 + konstruksi 29.160.000.000,00 + kompensasi 1.500.000.000,00 = **70.790.548.640,00**.

### Penerimaan di muka, jaminan, aset kontrak (K-18 sampai K-19a)
- Di muka pengguna uang elektronik: 100.000.000,00 + 0,00 − 100.000.000,00 = 0,00.
- Di muka penyewa komersial: 2.400.000.000,00 + 0,00 − 400.000.000,00 = 2.000.000.000,00.
- Uang jaminan: 3.350.000.000,00 + 200.000.000,00 − 0,00 = 3.550.000.000,00.
- Aset kontrak: maskapai dan operator kereta 11.235.000.000,00 × 10/31 = 3.624.193.548,39; penyewa komersial 2.126.600.000,00 × 5/31 = 343.000.000,00.

### Bahan dan energi (K-24 sampai K-28)
- Pemakaian 21.920,00; target stok 21.920,00 × 20/31 = 14.141,94; dibeli 21.920,00 + 14.141,94 − 15.657,14 = 20.404,79; × 15.500 = 316.274.285,71.
- Harga rata-rata = (234.857.142,86 + 316.274.285,71) ÷ (15.657,14 + 20.404,79) = 15282,91316527; dipakai 335.001.456,58; saldo 216.129.971,99.
- Energi langsung (terjual × energi per unit × 1.500 × indeks): kapasitas lajur jalan atau rel 163.192.588,43; kapasitas terminal dan landasan 478.192.235,85; ruang komersial 138.356.953,57; jumlah 779.741.777,85.

### SDM (K-50 sampai K-58)
| Kelompok | Dasar upah | Gaji | Harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.344.000,00 | 628.056.000,00 | 131.040.000,00 | 47.580.000,00 | 47.580.000,00 | 60.179.184,00 | 914.435.184,00 | 97.947.870,97 | 23.295.168,00 |
| TIDAK_LANGSUNG | 5.720.000,00 | 360.360.000,00 | 0,00 | 28.600.000,00 | 28.600.000,00 | 36.173.280,00 | 453.733.280,00 | 46.498.064,52 | 14.002.560,00 |
| STAF_PABRIK | 13.520.000,00 | 338.000.000,00 | 0,00 | 28.166.666,67 | 28.166.666,67 | 32.345.200,00 | 426.678.533,33 | 43.612.903,23 | 12.520.722,58 |
| JUAL | 11.440.000,00 | 91.520.000,00 | 0,00 | 7.626.666,67 | 7.626.666,67 | 9.415.808,00 | 116.189.141,33 | 11.809.032,26 | 3.644.828,90 |
| UMUM | 18.720.000,00 | 561.600.000,00 | 0,00 | 46.800.000,00 | 93.600.000,00 | 45.896.640,00 | 747.896.640,00 | 72.464.516,13 | 17.766.441,29 |

- Utang THR: 1.685.440.000,00 + 158.773.333,33 − dibayar 1.844.213.333,33 = 0,00. Utang bonus: 403.240.000,00 + 205.573.333,33 = 608.813.333,33.

### Aset, sewa, dibayar di muka (K-60 sampai K-65)
| Aset | Harga akhir | Penyusutan | Akumulasi akhir | AdP | Laba pelepasan |
|---|---|---|---|---|---|
| gedung kantor dan gerbang | 180.000.000.000,00 | 750.000.000,00 | 74.250.000.000,00 | 0,00 | 0,00 |
| peralatan tol dan sistem | 95.000.000.000,00 | 937.500.000,00 | 56.812.500.000,00 | 0,00 | 0,00 |
| peralatan gerbang baru | 7.000.000.000,00 | 72.916.666,67 | 72.916.666,67 | 0,00 | 0,00 |
| kendaraan operasional | 0,00 | 0,00 | 0,00 | 0,00 | 468.750.000,00 |
| peralatan kantor | 4.000.000.000,00 | 83.333.333,33 | 2.750.000.000,00 | 0,00 | 0,00 |

- Sewa: liabilitas 3.682.047.803,44 + baru 0,00 + bunga 36.820.478,03 − bayar 180.000.000,00 = 3.538.868.281,47; penyusutan 160.918.658,48; aset hak guna 3.540.210.486,48.
- Dibayar di muka: 1.750.000.000,00 + 0,00 − 175.000.000,00 = 1.575.000.000,00.

### Pool overhead dan beban pokok per tipe (K-29 sampai K-34)
| Pool | Bagian dasar | Mengikuti kegiatan | Variabel | Tetap terserap | ke kapasitas lajur jalan atau rel | ke kapasitas terminal dan landasan | ke ruang komersial |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 453.733.280,00 | 0,00 | 90.746.656,00 | 362.986.624,00 | 291.036.890,12 | 142.134.295,18 | 20.562.094,70 |
| staf operasi | 426.678.533,33 | 0,00 | 0,00 | 426.678.533,33 | 273.683.238,36 | 133.659.255,94 | 19.336.039,03 |
| penyusutan aset operasi | 1.921.335.325,14 | 0,00 | 0,00 | 1.921.335.325,14 | 1.381.562.190,32 | 539.773.134,82 | 0,00 |
| listrik fasilitas | 404.818.824,00 | 181.561.242,56 | 202.409.412,00 | 202.409.412,00 | 291.090.458,73 | 113.728.365,27 | 0,00 |
| air dan utilitas | 121.445.647,20 | 40.438.364,38 | 48.578.258,88 | 72.867.388,32 | 98.020.925,55 | 9.574.136,91 | 13.850.584,74 |
| pemeliharaan peralatan | 354.216.471,00 | 136.170.931,92 | 106.264.941,30 | 247.951.529,70 | 254.704.151,39 | 99.512.319,61 | 0,00 |
| pemeliharaan bangunan | 910.842.354,00 | 0,00 | 0,00 | 910.842.354,00 | 861.607.632,16 | 30.771.701,15 | 18.463.020,69 |
| kebersihan dan keamanan | 759.035.295,00 | 0,00 | 0,00 | 759.035.295,00 | 718.006.360,14 | 25.643.084,29 | 15.385.850,57 |
| keselamatan dan mutu | 202.409.412,00 | 0,00 | 0,00 | 202.409.412,00 | 163.368.209,25 | 15.956.894,86 | 23.084.307,89 |
| asuransi operasi | 455.421.177,00 | 0,00 | 0,00 | 455.421.177,00 | 327.476.766,07 | 127.944.410,93 | 0,00 |

- Beban menganggur = 5.561.937.050,50 × (1 − 1) = 0,00. Kolom "ke" hanya alokasi bagian dasar; bagian mengikuti kegiatan ditambahkan di tabel berikut.
| Tipe | Material | Upah langsung | Energi | Overhead (dasar + kegiatan) | Beban pokok tipe |
|---|---|---|---|---|---|
| kapasitas lajur jalan atau rel | 328.582.633,05 | 586.543.645,57 | 163.192.588,43 | 4.660.556.822,09 + 261.108.141,48 = 4.921.664.963,57 | 5.999.983.830,62 |
| kapasitas terminal dan landasan | 6.418.823,53 | 286.451.547,84 | 478.192.235,85 | 1.238.697.598,97 + 92.450.498,93 = 1.331.148.097,90 | 2.102.210.705,12 |
| ruang komersial | 0,00 | 41.439.990,59 | 138.356.953,57 | 110.681.897,62 + 4.611.898,45 = 115.293.796,07 | 295.090.740,23 |

### Konsesi (K-35a sampai K-35l)
| Pos | konsesi jalan tol | konsesi jalur rel | konsesi bandara |
|---|---|---|---|
| Biaya konstruksi | 5.000.000.000,00 | 9.000.000.000,00 | 14.000.000.000,00 |
| Pendapatan konstruksi | 5.150.000.000,00 | 9.450.000.000,00 | 14.560.000.000,00 |
| Bagian dijamin | 0,00 | 9.450.000.000,00 | 5.824.000.000,00 |
| Utang kontraktor menurut hari = biaya × 1,11 × 45/31 | 8.056.451.612,90 | 14.501.612.903,23 | 22.558.064.516,13 |
| Batas utang kontraktor = saldo lalu + biaya × 1,11 | 5.550.000.000,00 | 20.693.571.428,57 | 33.379.285.714,29 |
| **Utang kontraktor** (yang lebih kecil) | 5.550.000.000,00 | 14.501.612.903,23 | 22.558.064.516,13 |
| Bunga dikapitalisasi = hak lalu × tingkat ÷ 12 | 0,00 | 0,00 | 2.761.919.184,26 |
| Kewajiban tetap baru | 0,00 | 0,00 | 0,00 |
| Penambahan hak | 5.150.000.000,00 | 0,00 | 11.497.919.184,26 |
| Lalu lintas perjanjian | 2.131.040,00 | 133.190,00 | 399.570,00 |
| Amortisasi hak | 5.046.965.735,77 | 0,00 | 0,00 |
| **Saldo hak** | 2.591.095.687.404,88 | 0,00 | 360.371.921.406,48 |
| Bunga efektif | 0,00 | 1.252.660.781,25 | 525.696.112,50 |
| Pembayaran ketersediaan | 0,00 | 5.000.000.000,00 | 0,00 |
| **Saldo piutang konsesi** | 0,00 | 172.724.098.281,25 | 76.442.511.112,50 |
| Bagi hasil (= utang akhir) | 321.044.389,12 | 0,00 | 300.979.114,80 |
| Disetor (= utang lalu) | 239.248.576,00 | 0,00 | 224.295.540,00 |
| Akresi liabilitas | 0,00 | 0,00 | 681.476.389,25 |
| Pembayaran tetap | 0,00 | 0,00 | 3.000.000.000,00 |
| **Saldo liabilitas konsesi** | 0,00 | 0,00 | 93.889.907.812,86 |
| Tambahan provisi | 1.000.000.000,00 | 0,00 | 250.000.000,00 |
| Akresi provisi | 94.983.111,11 | 0,00 | 37.123.703,70 |
| Pekerjaan besar dibayar | 0,00 | 0,00 | 0,00 |
| **Saldo provisi** | 15.342.449.777,78 | 0,00 | 5.855.679.259,26 |
| Kompensasi diakui | 0,00 | 1.500.000.000,00 | 0,00 |
| Kompensasi diterima | 0,00 | 3.000.000.000,00 | 0,00 |
| **Saldo piutang kompensasi** | 2.000.000.000,00 | 5.500.000.000,00 | 0,00 |

- Amortisasi tol = (2.590.992.653.140,65 + 5.150.000.000,00) × 2.131.040 ÷ 1.096.200.000 = 5.046.965.735,77.
- Bagi hasil: tol 40.130.548.640,00 × 0,8 × 1% = 321.044.389,12; bandara 40.130.548.640,00 × 0,15 × 5% = 300.979.114,80.
- Biaya layanan pembayaran = 21.111.128.640,00 × 1% = 211.111.286,40. Denda = 0,00.

### Laba rugi (K-37, K-44, K-45, K-100)
- Beban pokok = tipe 8.397.285.275,97 + menganggur 0,00 + konstruksi 28.000.000.000,00 + amortisasi 5.046.965.735,77 + bagi hasil 622.023.503,92 + provisi 1.250.000.000,00 + layanan pembayaran 211.111.286,40 = **43.527.385.802,06**.
- Beban penjualan = komisi 42.222.257,28 + promosi 253.011.765,00 + SDM 116.189.141,33 + penyusutan 0,00 + kerugian piutang 18.544.432,40 = **429.967.596,01**.
- Beban umum = tunai 835.000.000 × 1,01204706 = 845.059.295,10 + SDM 747.896.640,00 + penyusutan 83.333.333,33 + imbalan kerja 90.000.000,00 + amortisasi 175.000.000,00 + biaya bersama 150.000.000,00 = **2.091.289.268,43**.
- Lain-lain = laba pelepasan 468.750.000,00 + bunga efektif 1.778.356.893,75 − denda 0,00 + lain 0,00 − provisi umum 0,00 = **2.247.106.893,75**.
- Laba usaha = 70.790.548.640,00 − 43.527.385.802,06 − 429.967.596,01 − 2.091.289.268,43 + 2.247.106.893,75 = **26.989.012.867,25**.
- Beban keuangan = bunga pinjaman 13.220.833.333,33 + rekening koran 143.250.819,83 + sewa 36.820.478,03 + akresi liabilitas 681.476.389,25 + akresi provisi 132.106.814,81 − dikapitalisasi 2.761.919.184,26 − pendapatan bunga 150.000.000,00 = **11.302.568.651,00**.
- Laba sebelum pajak = **15.686.444.216,25**. PPh berjalan = (38.668.824.612,36 + 450.000.000,00) × 22% = 8.606.141.414,72; beban kini 3.484.017.727,57; tangguhan 230.000.000,00 − 240.000.000,00 = -10.000.000,00. Laba bersih = **12.212.426.488,67**.
- Penyusutan total = aset tetap 1.843.750.000,00 + hak guna 160.918.658,48 + amortisasi hak 5.046.965.735,77 = 7.051.634.394,24; EBITDA 34.040.647.261,49.

### Pajak dan modal kerja (K-66, K-80 sampai K-96)
- PPN keluaran = (40.130.548.640,00 − 500.000.000,00 + 0,00) × 11% = 4.359.360.350,40.
- Biaya operasi tunai = pool 4–10 3.566.359.719,06 + energi 779.741.777,85 + layanan pembayaran 211.111.286,40 = 4.557.212.783,31; pembelian non-bahan = 845.059.295,10 + 4.557.212.783,31 + 253.011.765,00 = 5.655.283.843,41.
- PPN masukan = (bahan 316.274.285,71 + non-bahan 5.655.283.843,41 + belanja modal 0,00 + konsesi 28.000.000.000,00) × 11% = 3.736.871.394,20.
- Saldo PPN = -129.100.248,12 + 4.359.360.350,40 − 3.736.871.394,20 − setoran 0,00 = 493.388.708,07.
- Utang PPh = 3.522.123.687,15 + 3.484.017.727,57 − 2.800.000.000,00 − 4.000.000.000,00 = 206.141.414,72.
| Kanal | Piutang = (neto − diperhitungkan) × 1,11 × DSO ÷ hari | Cadangan |
|---|---|---|
| pengguna tunai | (5.019.840.000,00 − 0,00) × 1,11 × 1/31 = 179.742.658,06 | 0,00 |
| pengguna uang elektronik | (21.111.128.640,00 − 100.000.000,00) × 1,11 × 2/31 = 1.504.667.921,96 | 0,00 |
| maskapai dan operator kereta | (11.235.000.000,00 − 0,00) × 1,11 × 30/31 = 12.068.564.516,13 | 120.685.645,16 |
| penyewa komersial | (2.764.580.000,00 − 400.000.000,00) × 1,11 × 15/31 = 1.270.008.290,32 | 25.400.165,81 |

- Utang usaha = 316.274.285,71 × 1,11 × 30/31 = 339.739.797,24; utang lain-lain = 5.655.283.843,41 × 1,11 × 30/31 = 6.074.869.418,89; akrual = (845.059.295,10 + 4.557.212.783,31) × 6/31 = 1.045.601.047,43.
- Imbalan kerja = 12.120.000.000,00 + 90.000.000,00 − 0,00 + 40.000.000,00 = 12.250.000.000,00; provisi umum = 650.000.000,00 + 0,00 − 90.000.000,00 = 560.000.000,00.
- Aset modal kerja = 15.022.983.386,48 − 146.085.810,97 + 216.129.971,99 + 3.967.193.548,39 + 249.166.609.393,75 + 7.500.000.000,00 + 1.575.000.000,00 = **277.301.830.489,64**.
- Liabilitas modal kerja (utang usaha, lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan, PPh, PPN, provisi umum, di muka, jaminan, kontraktor, bagi hasil, liabilitas konsesi, provisi besar) = 339.739.797,24 + 6.074.869.418,89 + 1.045.601.047,43 + 0,00 + 272.332.387,10 + 71.229.720,77 + 608.813.333,33 + 12.250.000.000,00 + 206.141.414,72 + 493.388.708,07 + 560.000.000,00 + 2.000.000.000,00 + 3.550.000.000,00 + 42.609.677.419,35 + 622.023.503,92 + 93.889.907.812,86 + 21.198.129.037,04 = **185.791.853.600,73**.

### Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = laba bersih 12.212.426.488,67 + penyusutan 7.051.634.394,24 + tangguhan (-10.000.000,00) − laba pelepasan 468.750.000,00 − (277.301.830.489,64 − 264.310.493.972,86) + (185.791.853.600,73 − 177.227.589.977,57) − 40.000.000,00 = **14.318.237.989,30**.
- Investasi = 3.500.000.000,00 − 0,00 − 16.647.919.184,26 = **-13.147.919.184,26**. Pendanaan sebelum rekening koran = −15.000.000.000,00 − pokok sewa 143.179.521,97 = **-15.143.179.521,97**.
- Kas sebelum rekening koran = 40.000.000.000,00 + 14.318.237.989,30 + (-13.147.919.184,26) + (-15.143.179.521,97) = 26.027.139.283,08; penarikan 13.972.860.716,92; kas akhir **40.000.000.000,00**.
- Aset = kas 40.000.000.000,00 + modal kerja 277.301.830.489,64 + aset tetap 152.114.583.333,33 + AdP 0,00 + hak guna 3.540.210.486,48 + hak konsesi 2.951.467.608.811,36 + pajak tangguhan 240.000.000,00 = **3.424.664.233.120,81**.
- Liabilitas = 185.791.853.600,73 + pinjaman 1.684.600.222.879,97 + sewa 3.538.868.281,47 = **1.873.930.944.762,17**; ekuitas = 900.000.000.000,00 + 650.773.288.358,64 + (-40.000.000,00) = **1.550.733.288.358,64**.
- Selisih aset − liabilitas − ekuitas = 0; kas metode langsung = 40.000.000.000,00.

### Pos memo per unit (O.1)
- Yield = (40.130.548.640,00 + 1.500.000.000,00 + 1.778.356.893,75) ÷ 2.360.000 = 18.393,604040; biaya = (43.527.385.802,06 − 28.000.000.000,00) ÷ 2.360.000 = 6.579,400764.
- Pemeliharaan rutin per lajur-km = (328.582.633,05 + 910.842.354,00 + 490.387.402,92) ÷ 160 = 10.811.327,437351; aset konsesi dalam pengerjaan = 360.371.921.406,48.

## 4. Akun TB (`AKUN:` di kunci.csv)

Isi tiap akun mengikuti O.2, debit positif dan kredit negatif; akun laba rugi kumulatif sejak Januari. HPP = material yang dipakai; KAPITALISASI_BUNGA = −bunga dikapitalisasi, sedangkan BUNGA_BANK penuh. Jumlah akun laba rugi = −laba bersih kumulatif + saldo IDLE. UTANG_PPN = −(saldo PPN + PPN_MASUK kumulatif); UTANG_PPH = −(utang PPh + PPH25 kumulatif). Angkanya:

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| PENJUALAN | -40.651.500.000 | -70.686.500.000 | -111.075.100.000 |
| K5_PDPT_LAYANAN | -618.450.000 | -1.147.650.000 | -1.785.630.000 |
| POTONGAN | 765.000.000 | 1.317.000.000 | 2.065.440.000 |
| KLAIM | 143.640.000 | 249.768.000 | 397.359.360 |
| K17_PDPT_KONSTRUKSI | -20.880.000.000 | -37.580.000.000 | -66.740.000.000 |
| K17_PDPT_KOMPENSASI | -1.500.000.000 | -5.000.000.000 | -6.500.000.000 |
| K17_PDPT_BUNGA_EFEKTIF | -1.575.000.000 | -3.262.252.500 | -5.040.609.394 |
| K17_BEBAN_KONSTRUKSI | 20.000.000.000 | 36.000.000.000 | 64.000.000.000 |
| K17_BEBAN_AMORT_HAK | 5.151.781.818 | 9.007.346.859 | 14.054.312.595 |
| K17_BEBAN_BAGI_HASIL | 625.600.305 | 1.089.144.421 | 1.711.167.925 |
| K17_BEBAN_PEML_PERIODIK | 1.250.000.000 | 2.500.000.000 | 3.750.000.000 |
| K17_BEBAN_AKRESI_LIAB | 602.083.333 | 1.208.431.424 | 1.889.907.813 |
| K17_BEBAN_AKRESI_PROVISI | 153.333.333 | 316.022.222 | 448.129.037 |
| K17_BEBAN_DENDA | 0 | 75.000.000 | 75.000.000 |
| K17_BEBAN_LAYANAN_BAYAR | 204.565.200 | 356.527.920 | 567.639.206 |
| HPP | 336.900.000 | 585.750.000 | 920.751.457 |
| ENERGI | 818.285.100 | 1.417.885.220 | 2.197.626.998 |
| IDLE | 0 | 228.975.780 | 228.975.780 |
| K5_OPS_LISTRIK | 589.548.800 | 1.129.327.372 | 1.715.707.439 |
| K5_OPS_AIR | 161.510.970 | 313.151.872 | 475.035.884 |
| K5_OPS_PEML_ALAT | 492.361.600 | 947.546.129 | 1.437.933.532 |
| K5_OPS_PEML_BANG | 903.600.000 | 1.809.910.800 | 2.720.753.154 |
| K5_OPS_KEBERSIHAN | 753.000.000 | 1.508.259.000 | 2.267.294.295 |
| K5_OPS_MUTU | 200.800.000 | 402.202.400 | 604.611.812 |
| K5_OPS_ASURANSI | 451.800.000 | 904.955.400 | 1.360.376.577 |
| GAJI_POKOK | 1.903.400.000 | 3.882.936.000 | 5.862.472.000 |
| UPAH_HARIAN | 138.000.000 | 237.840.000 | 368.880.000 |
| THR | 152.666.667 | 311.440.000 | 470.213.333 |
| BONUS | 197.666.667 | 403.240.000 | 608.813.333 |
| BPJS_KES | 65.080.000 | 131.707.200 | 198.334.400 |
| BPJS_JHT | 67.784.000 | 138.279.360 | 208.774.720 |
| BPJS_JKK | 9.892.800 | 20.181.312 | 30.469.824 |
| BPJS_JKM | 5.496.000 | 11.211.840 | 16.927.680 |
| BPJS_JP | 30.180.000 | 61.063.200 | 91.946.400 |
| IMBALAN | 90.000.000 | 180.000.000 | 270.000.000 |
| CKPN_BEBAN | -403.602 | -28.458.621 | -9.914.189 |
| KOMISI | 40.913.040 | 71.305.584 | 113.527.841 |
| PROMOSI | 301.200.000 | 502.602.400 | 755.614.165 |
| GA_SEWA_KANTOR | 0 | 0 | 0 |
| GA_UTIL_KANTOR | 45.180.000 | 90.495.540 | 136.037.658 |
| GA_KOMUNIKASI | 40.160.000 | 80.440.480 | 120.922.362 |
| GA_ATK | 25.100.000 | 50.275.300 | 75.576.477 |
| GA_PERJALANAN | 60.240.000 | 120.660.720 | 181.383.544 |
| GA_PROFESIONAL | 351.400.000 | 703.854.200 | 1.058.070.671 |
| GA_IZIN | 50.200.000 | 100.550.600 | 151.152.953 |
| GA_ASURANSI | 30.120.000 | 60.330.360 | 90.691.772 |
| GA_TI | 220.880.000 | 442.422.640 | 665.072.993 |
| GA_PEML_KANTOR | 0 | 0 | 0 |
| GA_REPRESENTASI | 0 | 0 | 0 |
| GA_SUMBANGAN | 0 | 0 | 0 |
| GA_BANK | 15.060.000 | 30.165.180 | 45.345.886 |
| GA_LAIN_UMUM | 0 | 0 | 0 |
| JASA_MANAJEMEN | 150.000.000 | 300.000.000 | 450.000.000 |
| AMORT_PREPAID | 175.000.000 | 350.000.000 | 525.000.000 |
| PENY | 1.830.208.333 | 3.660.416.667 | 5.504.166.667 |
| PENY_ROU | 0 | 160.918.658 | 321.837.317 |
| BUNGA_BANK | 13.458.333.333 | 26.797.916.667 | 40.162.000.820 |
| KAPITALISASI_BUNGA | -2.533.333.333 | -5.146.002.222 | -7.907.921.406 |
| BUNGA_SEWA | 0 | 0 | 36.820.478 |
| PDPT_BUNGA | -150.000.000 | -300.000.000 | -450.000.000 |
| LAIN_LAIN | 0 | -120.000.000 | -120.000.000 |
| LABA_JUAL_ASET | 0 | 0 | -468.750.000 |
| PROVISI_BEBAN | 250.000.000 | 250.000.000 | 250.000.000 |
| PAJAK_KINI | 3.245.157.440 | 5.122.123.687 | 8.606.141.415 |
| PAJAK_TANGGUHAN | -10.000.000 | -30.000.000 | -40.000.000 |
| PPN_MASUK | 3.298.620.606 | 6.662.388.774 | 10.399.260.169 |
| PPH25 | 2.800.000.000 | 5.600.000.000 | 8.400.000.000 |
| UTANG_PPN | -4.681.744.100 | -6.533.288.526 | -10.892.648.877 |
| UTANG_PPH | -7.245.157.440 | -9.122.123.687 | -8.606.141.415 |
| KAS | 60.959.093.593 | 40.000.000.000 | 40.000.000.000 |
| PIUTANG | 15.972.618.203 | 12.892.497.137 | 15.022.983.386 |
| CKPN | -155.596.398 | -127.541.379 | -146.085.811 |
| PERS_BAHAN | 160.548.387 | 234.857.143 | 216.129.972 |
| K5_ASET_KONTRAK | 4.269.596.774 | 3.446.428.571 | 3.967.193.548 |
| PREPAID | 1.925.000.000 | 1.750.000.000 | 1.575.000.000 |
| ASET_TETAP | 285.000.000.000 | 285.000.000.000 | 286.000.000.000 |
| AKUM | -133.180.208.333 | -135.010.416.667 | -133.885.416.667 |
| ADP | 4.000.000.000 | 7.000.000.000 | 0 |
| ROU | 0 | 3.701.129.145 | 3.540.210.486 |
| ASET_PAJAK_TANGGUHAN | 210.000.000 | 230.000.000 | 240.000.000 |
| K17_HAK_KONSESI | 2.924.869.551.515 | 2.939.866.655.363 | 2.951.467.608.811 |
| K17_PIUT_KONSESI | 224.967.000.000 | 237.114.252.500 | 249.166.609.394 |
| K17_PIUT_KOMPENSASI | 5.500.000.000 | 9.000.000.000 | 7.500.000.000 |
| UTANG_USAHA | -292.662.300 | -384.328.092 | -339.739.797 |
| UTANG_LAIN | -6.139.028.665 | -6.251.542.038 | -6.074.869.419 |
| UM_JUAL | -3.000.000.000 | -2.500.000.000 | -2.000.000.000 |
| K5_JAMINAN | -3.500.000.000 | -3.350.000.000 | -3.550.000.000 |
| AKRUAL | -1.047.834.517 | -1.083.246.314 | -1.045.601.047 |
| UTANG_THR | -1.526.666.667 | -1.685.440.000 | 0 |
| UTANG_GAJI | -263.406.452 | -297.053.714 | -272.332.387 |
| UTANG_BPJS | -69.070.761 | -78.861.477 | -71.229.721 |
| UTANG_BONUS | -197.666.667 | -403.240.000 | -608.813.333 |
| LIAB_IMBALAN | -12.090.000.000 | -12.120.000.000 | -12.250.000.000 |
| PROVISI | -650.000.000 | -650.000.000 | -560.000.000 |
| K17_UTANG_KONTRAKTOR | -32.225.806.452 | -28.542.857.143 | -42.609.677.419 |
| K17_UTANG_PEMBERI | -625.600.305 | -463.544.116 | -622.023.504 |
| K17_LIAB_KONSESI | -85.602.083.333 | -96.208.431.424 | -93.889.907.813 |
| K17_PROVISI_PEML | -24.403.333.333 | -19.816.022.222 | -21.198.129.037 |
| UTANG_BANK | -1.685.000.000.000 | -1.685.627.362.163 | -1.684.600.222.880 |
| LIAB_SEWA | 0 | -3.682.047.803 | -3.538.868.281 |
| MODAL | -900.000.000.000 | -900.000.000.000 | -900.000.000.000 |
| AKUM_OCI | 0 | 0 | 40.000.000 |
| SALDO_LABA | -632.036.163.356 | -638.560.861.870 | -650.773.288.359 |
| UM_BELI | 0 | 0 | 0 |
| PIUTANG_TALANGAN | 0 | 0 | 0 |
| KAS_DIBATASI_LAIN | 0 | 0 | 0 |
| DERIVATIF | 0 | 0 | 0 |
| UTANG_PPH_FINAL | 0 | 0 | 0 |
| K5_UTANG_PUNGUT | 0 | 0 | 0 |
| K5_INSENTIF_TANGGUH | 0 | 0 | 0 |
| K5_ASET_SEWA_GL | 0 | 0 | 0 |
| K5_PROP_INV | 0 | 0 | 0 |
| K17_ASET_KONTEN | 0 | 0 | 0 |
| KIRIM | 0 | 0 | 0 |
| LISTING | 0 | 0 | 0 |
| JUAL_KHUSUS | 0 | 0 | 0 |
| VARIANS | 0 | 0 | 0 |
| PPH_FINAL | 0 | 0 | 0 |
| SELISIH_KURS | 0 | 0 | 0 |
| DERIVATIF_LR | 0 | 0 | 0 |
| K17_BEBAN_AMORT_KONTEN | 0 | 0 | 0 |
| K17_BEBAN_TURUN_KONTEN | 0 | 0 | 0 |

## 5. Pemeriksaan

148 butir (neraca pembuka, neraca tiap bulan, kas langsung lawan tidak langsung, mutasi saldo, pool habis, angka contoh KEBIJAKAN); selisih tidak nol: 0.
