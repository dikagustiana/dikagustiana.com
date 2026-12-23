# ATURAN KULI FASE 5 (engine baru dan paket IDX-IC)

`ATURAN-KULI.md`, `ATURAN-PERBAIKAN.md`, dan `ATURAN-PUTARAN4.md` di folder ini tetap berlaku (baca ketiganya dulu). Yang berubah dan bertambah ada di bawah.

## Bahan tambahan
- `/home/claude/kerja/idx/KEPUTUSAN-P6.md`: engine final per paket, **pemilik pendapatan per kanal**, antarmuka baru, dan keputusan engine. Ini mengikat.
- `/home/claude/kerja/idx/LAPORAN-P6.md`: tinjauan penasihat. Butir T yang disebut kartumu wajib dikerjakan.
- `/home/claude/kerja/idx/RANCANG-FASE5.md` §2: rancangan awal engine (dikoreksi oleh KEPUTUSAN dan LAPORAN).
- Spec: `/home/claude/kerja/spec-induk.json` (kunci = file_code). Daftar engine per paket: `/home/claude/specs56/list-induk.json`.
- Peta otomatis paket baru: `/home/claude/kerja/peta/PETA-<KODE>.csv` (dibuat mandor). Kamu menyelesaikannya.

## Antarmuka (37 kunci)
Engine wajib mengekspor semua kunci `IFK` di `/home/claude/alat/bangun_registry.py` (salin daftar IFK terbaru ke skripmu). Kunci yang tidak relevan diisi `L1.0.NOL`; `tambal_engine.py` mengisi bawaan untuk kunci yang tidak kamu ekspor. Arti kunci baru:

| Kunci | Arti | Arah di lapis 1 |
|---|---|---|
| INVESTASI | saldo investasi, penyertaan, pinjaman ke anak | aset |
| PDPT_INVESTASI_USAHA / _LAIN | pendapatan investasi (usaha pokok / non-usaha) | di atas / di bawah laba usaha |
| NONKAS_INVESTASI | pendapatan investasi dikurangi kas yang diterima di operasi | dikurangkan di arus kas operasi |
| OCI_INVESTASI | perubahan nilai wajar NW_OCI | OCI |
| ARUS_INVESTASI_NETO | akuisisi dan pinjaman ke anak (−), pelepasan dan pelunasan (+) | arus kas investasi |
| PPH_FINAL_BEBAN / PPH_FINAL_SETOR | beban PPh final diakui / disetor | beban setelah laba sebelum pajak / saldo pajak final |
| KOREKSI_FISKAL | koreksi fiskal (penghasilan final negatif beserta beban terkait, dividen dikecualikan, nilai wajar belum terealisasi) | dasar PPh badan |
| KAS_DIBATASI | kas dibatasi terkait operasi (dana titipan) | aset; mutasi di operasi |
| DASAR_PPN_MASUKAN | dasar PPN masukan engine yang utangnya dikelola engine sendiri atau capex ber-PPN | PPN masukan (bawaan = IF_CAPEX_LAIN) |
| BUNGA_DIKAPITALISASI | bunga pinjaman lapis umum yang dikapitalisasi ke aset engine | mengurangi beban keuangan |

Identitas yang wajib dijaga engine: ΔINVESTASI = NONKAS_INVESTASI − ARUS_INVESTASI_NETO + OCI_INVESTASI (tulis sebagai CEK engine terhadap data register, bukan identitas). Engine yang mengelola utang sendiri: IF_BELI = NOL, utang (termasuk PPN) di IF_LIAB_OPS_LAIN, dasar PPN masukan di DASAR_PPN_MASUKAN. IF_DASAR_PIUTANG hanya tagihan yang belum dibayar.

## Nomor
- Kuli fase 5: K13 dan seterusnya; skrip `/home/claude/alat/kuli/bangun_K<n>.py`; akun tambahan `akun-tambahan-K<n>.csv` dengan awalan kunci `K<n>_`.
- Engine baru E9–E12 di `registry-L2-E<n>.csv`. Huruf dimensi baru: pilih yang belum dipakai engine itu dan lapis 1 (lapis 1 memakai k d u a l f n e).
- Blok tambahan untuk engine lama (E2, E3, E5) **tidak** ditulis ke skrip kuli lama. Tulis alat tambal sendiri (`/home/claude/alat/tambal_<nama>.py`, idempoten, seperti `tambal_engine.py`) yang menambah baris ke CSV engine. Baris blok harus netral bila tidak diisi (ASUMSI kosong → nol), sehingga paket lama tidak berubah.

## Cara memeriksa (wajib)
```
python3 -I /home/claude/alat/kuli/bangun_K<n>.py
python3 -I /home/claude/alat/tambal_<nama>.py /home/claude/kerja/bp          # bila kartumu menulis alat tambal
python3 -I /home/claude/alat/tambal_engine.py /home/claude/kerja/bp E<n>    # hanya engine milikmu
python3 -I /home/claude/alat/rakit_paket.py /home/claude/kerja/bp /home/claude/specs56/list-induk.json <KODE> /home/claude/kerja/paket/<KODE>
python3 -I /home/claude/alat/periksa_bp.py /home/claude/kerja/paket/<KODE> /home/claude/kerja/spec-induk.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt
python3 -I /home/claude/kerja/uji/neraca_skalar.py /home/claude/kerja/paket/<KODE>      # ketiga angka harus ~0
python3 -I /home/claude/kerja/uji/beda_awal.py /home/claude/kerja/paket/<KODE> L1.1.KURS
python3 -I /home/claude/kerja/uji/multi_lebar.py /home/claude/kerja/paket/<KODE>      # multi-periode, isian lebar
```
Selesai bila validator 0 gagal, neraca skalar seimbang, beda_awal 0 gagal, dan multi_lebar.py lulus untuk setiap paket di kartumu. Kalau kartumu mengubah engine lama lewat alat tambal, jalankan juga semua paket lama yang memakai engine itu (daftar di list-induk.json) dan pastikan tetap 0 gagal dan seimbang.

Folder coretan: `/home/claude/k<n>work`. Jangan mengubah `bangun_registry.py`, skrip kuli lain, validator, evaluator, uji, atau `registry-L1.csv`. Kebutuhan baru di lapis 1: tulis sebagai kandidat naik lapis.

## Laporan akhir
Berkas yang ditulis; jumlah ASUMSI, akun baru; ekor validator, neraca skalar, dan beda_awal per paket; 10 baris lapis 3 acak dengan langkah spec yang dirujuk; baris yang ragu; kandidat naik lapis; yang BELUM.

## Tambahan (mandor, setelah K13)
- Input lapis umum yang catatannya memuat "dibaca engine" (L1.17.SKEN_VOL, SKEN_HARGA, SKEN_BAHAN, SKEN_ENERGI, L1.9.TARIF_JAM_HARIAN) dan **tidak dirujuk sama sekali** di paket kini dilaporkan validator sebagai INFO "tidak dipakai paket ini", bukan gagal. Jangan memakai input itu di engine atau lapis 3 hanya supaya lolos prinsip 1.
