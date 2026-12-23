f='/home/claude/backtest/OPS-52/CATATAN-PENYUSUN.md'
s=open(f,encoding='utf-8').read()
def u(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
u("Ditulis paling akhir.\n","Ditulis paling akhir. **Berlaku untuk KEBIJAKAN revisi 10**; perubahannya ada di bagian F.\n")
u("Karena itu akun neraca saja sudah berjumlah nol; akun laba rugi tidak ikut dijumlahkan.","Karena itu akun neraca saja sudah berjumlah nol. Akun laba rugi tanpa `IDLE` dan `K8_BENCH` berjumlah tepat − laba bersih kumulatif (O.2).")
u("3. **Utang gaji LANGSUNG dihitung dua kali**: 5 hari di lapis umum dan 3 hari di engine, dijumlahkan (K-34, K-56).","3. (Gugur di revisi 10: utang gaji LANGSUNG kini hanya dihitung di lapis umum.)")
i=s.index("4. **Uang muka kontrak 120 juta tidak pernah"); j=s.index("5. **Lembur tertagih tidak")
s=s[:i]+"4. (Gugur di revisi 10: uang muka kontrak kini kena PPN keluaran saat diterima.)\n"+s[j:]
i=s.index("`AKUN:K8_HPP`, `AKUN:ELIMINASI`"); j=s.index("Isian yang tidak dibaca")
s=s[:i]+"Tidak ada. Semua akun `AKUN-TB.csv`, semua pos `POS-LAPORAN.csv`, dan semua pos `POS-RINCI.csv` ditulis.\n\n"+s[j:]
s=s.rstrip('\n')+"""
5. Sisa masa saldo pembuka aset pengembangan (kosong), dan PPN atas uang muka yang diakui pada bulan berbeda dari bulan diterimanya.

## F. Revisi 10

Kunci sebelum revisi disimpan di `/home/claude/skenario_ops52/kunci/lama/`. Tidak ada berkas terlarang yang dibuka untuk revisi ini.

**Yang diubah di hitungan**
1. **K-34, K-56, K-96, K-103:** utang gaji engine dan saldo pembukanya dihapus dari liabilitas modal kerja dan arus kas.
2. **K-19, K-80:** uang muka kontrak diterima masuk dasar PPN keluaran; PPN-nya diterima tunai dan tidak masuk piutang.
3. **K-28:** cabang sisa masa saldo pembuka ditambahkan; netral karena isiannya kosong.
4. **O.2:** `K8_HPP` = nilai seragam dipakai; `KAPITALISASI_BIAYA` kredit; `K8_UTANG_GAJI` dihapus.
5. **O.1:** `L2.E8.UTANG_GAJI` diganti `L3.OPS52.UTANG_GAJI_BPJS`; `L3.OPS52.SELISIH_HARI_KAS` ditambahkan.
6. K-02 dan K-90 tidak mengubah rumus. K-15 tetap nol.

**Pos yang berubah (baru − lama, rupiah)**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Saldo PPN; PPN keluaran | 0 | 0 | +13.200.000 |
| Beban keuangan bersih | 0 | +312.922 | +576.183 |
| PPh bulan itu | 0 | −68.843 | −126.760 |
| PPh tahun berjalan; utang PPh | 0 | −68.843 | −195.603 |
| Laba bersih | 0 | −244.079 | −449.423 |
| Liabilitas modal kerja | −271.292.200 | −297.374.243 | −262.734.854 |
| Jumlah liabilitas | −240.000.000 | −239.755.921 | −239.306.498 |
| Ekuitas; saldo laba | +240.000.000 | +239.755.921 | +239.306.498 |
| Arus kas operasi | −31.292.200 | −26.326.121 | +34.189.967 |
| Arus kas pendanaan | +31.292.200 | +26.326.121 | −34.189.967 |
| Saldo rekening koran | +31.292.200 | +57.618.322 | +23.428.355 |

Laba sebelum pajak berubah sebesar beban keuangan dengan tanda berlawanan; laba komprehensif sebesar laba bersih. Jumlah aset, kas akhir, pendapatan, beban pokok, dan laba usaha tidak berubah. Pos rinci yang ada di kedua versi tidak berubah.

**Tafsiran baru**
1. **`AKUN:ELIMINASI` dan `AKUN:MAP` ditulis 0** karena arahan mandor meminta semua akun `AKUN-TB.csv`, sedangkan O.2 menyatakan keduanya tidak muncul di TB. Beda dengan mesin hanya soal ada atau tidaknya baris.
2. **`L3.OPS52.UTANG_GAJI_BPJS`** memuat kelompok LANGSUNG saja, termasuk upah harian (O.1). `AKUN:UTANG_GAJI` tetap kelima kelompok.
3. **PPN atas uang muka** dihitung dari nominal di luar PPN, jadi kas diterima 133,2 juta di Maret.
"""
open(f,'w',encoding='utf-8').write(s)
