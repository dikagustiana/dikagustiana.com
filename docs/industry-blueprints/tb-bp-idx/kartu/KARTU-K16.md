# KARTU K16: engine E12 agen dan dana titipan + paket OPS-67
Baca `ATURAN-F5.md` dulu.
Tulis `bangun_K16.py` → `registry-L2-E12.csv`, `registry-L3-OPS-67.csv`, `akun-tambahan-K16.csv`, `PETA-OPS-67.csv`.
Isi E12: RANCANG §2 E12, dikoreksi LAPORAN-P6 T2, T23, T24 dan KEPUTUSAN-P6. Wajib:
- Peran per kanal/pemasok AGEN (pendapatan neto komisi atau take rate) atau PRINSIPAL (bruto + HPP, dengan mutasi persediaan blok dan kuota hangus).
- Nilai transaksi bruto, take rate, insentif dan promo dengan atribut "pelanggan menurut kontrak"; promo ke pelanggan mengurangi pendapatan sampai nol, kelebihannya beban pemasaran.
- Mutasi dana titipan: awal + terima − setor ke pemasok − refund − komisi dipotong. KAS_DIBATASI (mode rekening penampung) atau kas biasa (mode tanpa penampung). CEK: KAS_DIBATASI lawan saldo rekening penampung menurut rekening koran.
- Utang pemasok/merchant dan dana titipan di IF_LIAB_OPS_LAIN (termasuk PPN bila ada); IF_BELI = NOL; deposit ke pemasok di IF_ASET_OPS_LAIN; piutang pelanggan korporat berkredit lewat IF_DASAR_PIUTANG (hanya tagihan itu, atas nilai yang ditagihkan).
- Refund pada peran agen mengurangi dana titipan dan utang pemasok, bukan pendapatan (hanya komisi batal yang mengurangi pendapatan).
- Poin loyalitas dan saldo dompet (liabilitas), kerugian penipuan dan chargeback, pungutan dari merchant atau pajak tiket sebagai liabilitas pungutan. Jangan memakai L1.14.TALANGAN untuk dana yang sama.
- CEK pembanding nyata: GTV lawan laporan sistem; penyelesaian ke pemasok lawan rekening koran; saldo penampung lawan rekening koran.
