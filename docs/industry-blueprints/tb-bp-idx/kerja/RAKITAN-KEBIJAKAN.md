# Pemeriksaan rakitan KEBIJAKAN, 80 paket

## Ringkas

- 58 paket punya `tertutup/bangun_kebijakan.py`. Delapan paket lain merakit KEBIJAKAN dengan skrip bernama lain: PRD-06 dan PRD-07 (`susun_kebijakan.py`), OPS-48, 55, 58, 70, 75 (`gabung.py`), OPS-56 (`buat_bagian.py`). Empat belas paket tidak punya perakit.
- Dari 58 perakit itu, dua membaca KEBIJAKAN paket lain: OPS-33 (PRD-47) dan OPS-34 (OPS-29). Keduanya sudah dibekukan.
- Sebelum tindakan, OPS-34 berhenti dengan galat karena OPS-29 berubah dalam revisi 10. OPS-33 masih sama, baik dengan PRD-47 lama maupun yang sekarang.
- Sesudah tindakan, ke-66 perakit menghasilkan naskah yang sama byte demi byte dengan `KEBIJAKAN.md` yang ada.
- md5 ke-80 `KEBIJAKAN.md` sama sebelum dan sesudah pekerjaan ini.

## Mengulang pemeriksaan

`python3 -I /home/claude/alat/cek_rakitan.py`

Keluar 0 bila semua rakitan sama dan tidak ada `bangun_kebijakan.py` yang membaca paket lain. Skrip ini tidak menulis apa pun di `backtest/`: penulisan ditampung di memori. Tambahan: beri kode paket untuk memeriksa sebagian, `--beda` untuk melihat perbedaan baris, `--json` untuk hasil lengkap, `--pembantu` untuk skrip pembuat bagian di hulu.

## Tabel

| Paket | Perakit | Membaca paket lain | Banding sebelum | Tindakan | Banding sesudah |
|---|---|---|---|---|---|
| OPS-27 | tidak | - | - | - | - |
| OPS-28 | tidak | - | - | - | - |
| OPS-29 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-30 | tidak | - | - | - | - |
| OPS-31 | tidak | - | - | - | - |
| OPS-32 | tidak | - | - | - | - |
| OPS-33 | bangun_kebijakan.py | PRD-47/KEBIJAKAN.md | sama | dibekukan: tertutup/BAHAN-KEBIJAKAN-PRD-47-beku.md (KEBIJAKAN PRD-47 sesudah revisi 10) | sama |
| OPS-34 | bangun_kebijakan.py | OPS-29/KEBIJAKAN.md | galat (AssertionError, teks lama tidak ditemukan lagi) | dibekukan: tertutup/BAHAN-KEBIJAKAN-OPS-29-beku.md (KEBIJAKAN OPS-29 sebelum revisi 10) | sama |
| OPS-35 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-36 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-37 | tidak | - | - | - | - |
| OPS-38 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-39 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-40 | tidak | - | - | - | - |
| OPS-41 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-42 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-43 | tidak | - | - | - | - |
| OPS-44 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-46 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-48 | gabung.py | tidak | sama | tidak ada | sama |
| OPS-49 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-50 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-51 | tidak | - | - | - | - |
| OPS-52 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-53 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-54 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-55 | gabung.py | tidak | sama | tidak ada | sama |
| OPS-56 | buat_bagian.py | OPS-43/tertutup/bagian_A.md, OPS-43/tertutup/bagian_FN.md, OPS-43/tertutup/bagian_OP.md | sama | tidak diubah, di luar izin (lihat catatan) | sama |
| OPS-58 | gabung.py | tidak | sama | tidak ada | sama |
| OPS-62 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-63 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-64 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-67 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-68 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-69 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-70 | gabung.py | tidak | sama | tidak ada | sama |
| OPS-73 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-74 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-75 | gabung.py | tidak | sama | tidak ada | sama |
| OPS-76 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-78 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| OPS-79 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-01 | tidak | - | - | - | - |
| PRD-02 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-03 | tidak | - | - | - | - |
| PRD-04 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-05 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-06 | susun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-07 | susun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-08 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-09 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-10 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-11 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-12 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-13 | tidak | - | - | - | - |
| PRD-14 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-15 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-16 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-17 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-18 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-19 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-20 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-21 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-22 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-23 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-24 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-25 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-26 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-45 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-47 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-57 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-59 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-60 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-61 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-65 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-66 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-71 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |
| PRD-72 | tidak | - | - | - | - |
| PRD-77 | tidak | - | - | - | - |
| PRD-80 | bangun_kebijakan.py | tidak | sama | tidak ada | sama |

## Paket jenis butir 5 (beda bukan karena bahan paket lain)

Tidak ada.

## Catatan: ketergantungan yang belum dibekukan

Izin mengubah hanya mencakup `bangun_kebijakan.py`, jadi skrip berikut dibiarkan. Semuanya masih menghasilkan berkas yang sama dengan yang ada sekarang (diperiksa dengan `--pembantu`), tetapi akan terganggu bila `bagian_*.md` sumbernya disunting.

| Paket | Skrip | Bahan dari paket lain |
|---|---|---|
| OPS-56 | buat_bagian.py (sekaligus perakit) | OPS-43 bagian_A, bagian_FN, bagian_OP |
| OPS-43 | buat_fn.py | OPS-37 bagian_FN |
| OPS-48 | buat_fn.py | OPS-43 bagian_FN |
| OPS-55 | buat_a.py, buat_fn.py, buat_op.py | OPS-48 bagian_A, bagian_FN, bagian_OP |
| OPS-58 | buat_a.py, buat_fn.py, buat_op.py | OPS-43 bagian_A dan bagian_FN, OPS-55 bagian_OP |
| OPS-75 | buat_a.py, buat_fn.py | OPS-55 bagian_A dan bagian_FN |

Kecuali OPS-56, perakit paket-paket itu (bila ada) hanya membaca bagian miliknya sendiri, jadi perakitan KEBIJAKAN tidak terganggu.
OPS-37, OPS-43, dan OPS-51 tidak punya perakit, tetapi `KEBIJAKAN.md`-nya persis sama dengan gabungan bagian_A, BE, FN, OP miliknya.
