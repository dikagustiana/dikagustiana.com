"""Uji ubah asumsi workbook PRD-03 12 bulan. Butuh m12x.xlsx dan m12x.json (jalankan sesudah bangun.sh m12 m12x)."""
import sys, ubah_umum
KASUS={
 'volume +60%, cadangan oven 2, biaya shift 45 jt':[('L1.17.SKEN_VOL','',None,.6),('L2.E2.SHIFT_CADANGAN','s=oven',None,2),('L2.E2.BIAYA_SHIFT_DASAR','s=oven',None,45e6)],
 'volume +15% tanpa shift cadangan, kemas diberi cadangan':[('L1.17.SKEN_VOL','',None,.15),('L2.E2.SHIFT_CADANGAN','s=oven',None,0),('L2.E2.SHIFT_CADANGAN','s=kemas',None,1)],
 'volume +15%, tarif listrik 45 rb per jam mesin, tarif air nol, dasar listrik 5 jt':[('L1.17.SKEN_VOL','',None,.15),('L2.E2.POOL_LISTRIK_TARIF','',None,45000),('L2.E2.POOL_AIR_TARIF','',None,0),('L2.E2.POOL_LISTRIK_DASAR','',None,5e6)],
 'harga -12%, bahan +10%':[('L1.17.SKEN_HARGA','',None,-.12),('L1.17.SKEN_BAHAN','',None,.1)],
 'volume +15%, upah +5%, energi +20%':[('L1.17.SKEN_VOL','',None,.15),('L1.17.SKEN_UPAH','',None,.05),('L1.17.SKEN_ENERGI','',None,.2)],
 'DSO ritel 75 mulai Jan, harga roti naik Jul':[('L1.14.DSO','c=ritel modern',1,75),('L2.E2.HARGA','p=roti tawar|c=ritel modern',7,16000)],
 'dividen 400 jt Jun, setor modal Sep, cair Okt, PPh29 Apr':[('L1.13.DIVIDEN','',6,4e8),('L1.13.SETOR_MODAL','',9,1e8),('L1.12.CAIR','f=kredit investasi',10,5e7),('L1.13.BAYAR_PPH29','',4,1e7)],
 'prabayar Mei masa 6, kendaraan lepas Agu, THR Apr':[('L1.12.PREPAID_BAYAR','',5,6e6),('L1.12.MASA_MANFAAT','',None,6),('L1.11.BULAN_LEPAS','a=kendaraan distribusi',None,'2027-08'),('L1.9.BULAN_THR','',None,4),('L1.11.HASIL_JUAL','a=kendaraan distribusi',3,0),('L1.11.HASIL_JUAL','a=kendaraan distribusi',8,1.4e8)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-03/paket', 'm12', 'm12x.xlsx', 'm12x.json', [f'2027-{m:02d}' for m in range(1, 13)], KASUS) else 1)
