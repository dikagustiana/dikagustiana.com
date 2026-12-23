# ATURAN PERBAIKAN (putaran 3): berlaku untuk kartu R1–R8 dan R9–R12

Aturan di `ATURAN-KULI.md` tetap berlaku. Ada empat perubahan.

## 1. Urutan menjalankan
Engine kini ditambal seragam setelah skrip pembangun berjalan:
```
python3 -I /home/claude/alat/kuli/bangun_K<n>.py
python3 -I /home/claude/alat/tambal_engine.py /home/claude/kerja/bp E<n>   # hanya engine milikmu; R2 tidak menjalankan ini
python3 -I /home/claude/alat/rakit_paket.py /home/claude/kerja/bp /home/claude/specs56/list-induk.json <KODE> /home/claude/kerja/paket/<KODE>
python3 -I /home/claude/alat/periksa_bp.py /home/claude/kerja/paket/<KODE> /home/claude/kerja/spec-induk.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt
```
Semua perbaikan ditulis di skrip pembangunmu, bukan langsung di CSV. Jalankan tambal **hanya untuk engine milikmu**, karena kuli lain sedang menulis engine mereka bersamaan.

## 2. Antarmuka baru
`tambal_engine.py` menambahkan:
- **`L2.E<n>.PORSI_BERSAMA`**: porsi biaya bersama lapis 1 (SDM langsung, SDM pabrik, penyusutan pabrik) yang dipikul engine. Semua rujukan engine ke baris itu otomatis dikali porsi ini.
- **`L2.E<n>.PORSI_INTERNAL[c]`**: porsi penjualan ke engine lain dalam paket. Lapis 1 mengeliminasinya dari pendapatan, beban pokok, piutang, PPN, dan pembelian.
- **Ekspor dengan isi bawaan**. Kalau engine punya isinya, ekspor sendiri lewat `ekspor_if` dan tambal tidak akan menimpa:

| Ekspor | Isi bawaan | Dipakai untuk |
|---|---|---|
| `IF_DASAR_PPN` | sama dengan `DASAR_PIUTANG` | dasar PPN, termasuk uang muka yang kena PPN |
| `IF_BEBAN_KEUANGAN` | `L1.0.NOL` | bunga dan akresi; masuk beban keuangan, **jangan** ikut `IF_HPP` |
| `IF_ASET_TETAP_LAIN` | `L1.0.NOL` | saldo aset tetap yang dikelola engine (docking, properti tambang, tanaman menghasilkan) |
| `IF_CAPEX_LAIN` | `L1.0.NOL` | pengeluarannya; masuk arus kas investasi |
| `IF_PENY_LAIN` | `L1.0.NOL` | penyusutan atau deplesi aset itu; tetap masuk `IF_HPP` atau beban, dan `IF_PENY_LAIN` hanya menambah EBITDA |

## 3. Aturan validator baru (tidak boleh dilonggarkan)
- Subtotal ber-FSLI beban, aset, provisi, atau pendapatan harus punya sumber berakun.
- Input Rp bertanda MEMO tidak boleh hanya mencapai CEK. Pembanding GL dijadikan AKTUAL ARUS atau SALDO berakun, dengan akun yang dicerminkannya.
- CEK yang satu sisinya definisi sisi lain ditolak. CEK `tie` yang selalu nol untuk isian acak juga ditolak. Ganti dengan pembanding nyata: data aktual terukur lawan model.
- Kunci akun harus unik di semua `akun-tambahan-*.csv`. Beri awalan `K<n>_`.

## 4. Larangan
Jangan mengakali validator. Contohnya:
- menyambung input ke skenario atau CEK hanya supaya menjangkau akun;
- membuat baris cermin supaya terlihat "dua sisi".

Kalau sebuah temuan tidak bisa diselesaikan tanpa mengubah lapis 1, tulis sebagai kandidat naik lapis dan biarkan berstatus BELUM, lengkap dengan letaknya.
