# Lingkup huruf baris lapis 3 yang masih salah sesudah langkah 3b (mesin 19 Des 2026)

Cara hitung: 25 paket multi-engine, `Paket.lingkup_huruf` (aturan mesin; `model/bangun_excel.py` memanggil fungsi yang sama untuk baris
registry yang rumusnya tidak diganti susunan, bukan salinan). "Salah" = id berakhiran `_E<n>` tetapi lingkup hasil bukan E<n>.

## Berakhiran _E<n>, lingkup salah: 8 baris
| Paket | Baris [huruf] | Hasil | Sebab |
|---|---|---|---|
| PRD-15 | KELOMPOK_BAHAN_E2 [m] | E3 | hanya dipakai sebagai atribut saringan (`HARGA_PO_E2[m: KELOMPOK_BAHAN_E2=BELI]`); rujukan saringan tidak dihitung di 3b |
| PRD-20 | KELOMPOK_BAHAN_E2 [m] | E3 | sama |
| PRD-15 | CEK_KUANTITAS_E2 [p] | E3 | gugus tertutup AKTUAL+CEK lapis 3 tanpa rujukan ke engine; jatuh ke langkah 4 |
| PRD-20 | CEK_KUANTITAS_E2, INPUT_AKT_E2, BAIK_AKT_E2, REJECT_AKT_E2, SUSUT_AKT_E2 [p] | E3 | sama |

Dampak: KELOMPOK_BAHAN_E2 menentukan harga bahan E2 (saringan BELI); gugus AKTUAL hanya cek bulan aktual.

## Tanpa akhiran, masih lewat langkah 4 dengan engine ganda: 7 baris (perlu dinilai pemilik)
OPS-33 ASAL_BAHAN [m] → E2 (atribut saringan); OPS-42 TABUNG_KELUAR, TABUNG_KEMBALI [c] → E1; PRD-04 PADATAN_PRODUK [p] → E3 (benar);
PRD-15 KELOMPOK_BAHAN_E3 [m] → E3 (benar), KELOMPOK_BAHAN_E2 (di atas); PRD-20 KELOMPOK_BAHAN_E2 (di atas).

Usul: langkah 3b ikut menghitung rujukan saringan atribut `[x: ATR=..]`, dan gugus lapis 3 tertutup memakai akhiran nama atau kolom lingkup di registry.

## Pembaruan mandor (19 Des 2026)
Langkah 3b di mesin sudah diperluas ke rujukan sebagai atribut saringan: `KELOMPOK_BAHAN_E2` (PRD-15, PRD-20) dan `ASAL_BAHAN` (OPS-33) sekarang dibaca di E2. Sisa yang masih salah: gugus AKTUAL dan CEK tertutup (`*_AKT_E2`, `CEK_KUANTITAS_E2`) di PRD-15 dan PRD-20; hanya berpengaruh di bulan aktual. Baris tanpa akhiran yang lewat langkah 4 belum dinilai.
