#!/bin/bash
# Workbook dengan tarif borongan per produk x stasiun/tahap terisi (BP-SKEMA §15, tambal_sisa.py).
# Masukan back test DISALIN ke /tmp lalu diberi isian kasus backtest/uji_sisa.py: PRD-03 roti tawar di kemas 200 (stasiun 150),
# PRD-01 tepung di kemas 150 (tahap 120). Dibandingkan sel demi sel dengan mesin; tarif produk harus tampil di Asumsi hanya untuk
# sel yang diisi, dan tidak tampil di workbook tanpa isian. Lalu nilai tarif diubah langsung di Excel (roti 250, tepung 180) dan
# dibandingkan dengan mesin atas isian yang sama. Pakai: bash uji_borong_workbook.sh
R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; D=/tmp/uji_borong_wb
set -e
cd $F/model; rm -rf $D; mkdir -p $D
for v in a b; do
  t3=$([ $v = a ] && echo 200 || echo 250); t1=$([ $v = a ] && echo 150 || echo 180)
  cp -r $F/backtest/PRD-03/masukan $D/m03$v; printf "L2.E2.TARIF_BORONG_PRODUK,p=roti tawar|s=kemas,*,$t3\n" >> $D/m03$v/isian.csv
  cp -r $F/backtest/PRD-01/masukan $D/m01$v; printf "L2.E3.TARIF_BORONG_PRODUK,p=tepung|s=kemas,*,$t1\n" >> $D/m01$v/isian.csv
  python3 -I $F/mesin/hitung.py $F/kerja/paket/PRD-03 $D/m03$v $D/o03$v > /dev/null
  python3 -I $F/mesin/hitung.py $F/kerja/paket/PRD-01 $D/m01$v $D/o01$v > /dev/null
done
VERSI3=1 python3 bangun_excel.py $F/mesin $F/kerja/paket/PRD-03 $D/m03a susunan_prd03.py $D/r03.xlsx $D/r03.json
python3 bangun_excel.py $F/mesin $F/kerja/paket/PRD-01 $D/m01a susunan_prd01.py $D/r01.xlsx $D/r01.json
VERSI3=1 python3 bangun_excel.py $F/mesin $F/kerja/paket/PRD-03 $F/backtest/PRD-03/masukan susunan_prd03.py $D/n03.xlsx $D/n03.json
python3 bangun_excel.py $F/mesin $F/kerja/paket/PRD-01 $F/backtest/PRD-01/masukan susunan_prd01.py $D/n01.xlsx $D/n01.json
python3 $R $D/r03.xlsx 180 | tr -d '\n'; echo; python3 $R $D/r01.xlsx 180 | tr -d '\n'; echo
python3 banding.py $D/r03.xlsx $D/r03.json $D/o03a/hasil.csv | head -3
python3 banding.py $D/r01.xlsx $D/r01.json $D/o01a/hasil.csv | head -3
python3 - $D <<'EOF'
import sys, json, openpyxl
D = sys.argv[1]
for k, sel, baru in (('r03', 'L2.E2.TARIF_BORONG_PRODUK|p=roti tawar|s=kemas', 250), ('r01', 'L2.E3.TARIF_BORONG_PRODUK|p=tepung|s=kemas', 180)):
    P = json.load(open(f'{D}/{k}.json')); N = json.load(open(f'{D}/n{k[1:]}.json'))
    tampil = sorted(a for a in P if '.TARIF_BORONG_PRODUK|' in a); kosong = sorted(a for a in N if '.TARIF_BORONG_PRODUK|' in a)
    print(k, 'tarif produk tampil:', tampil, '| sheet', P[sel][0] if sel in P else '-', '| workbook tanpa isian:', kosong)
    wb = openpyxl.load_workbook(f'{D}/{k}.xlsx'); sh, r, _ = P[sel]; wb[sh].cell(r, 4).value = baru; wb.save(f'{D}/{k}b.xlsx')
EOF
python3 $R $D/r03b.xlsx 180 | tr -d '\n'; echo; python3 $R $D/r01b.xlsx 180 | tr -d '\n'; echo
echo "tarif diubah di Excel (roti 250, tepung 180):"
python3 banding.py $D/r03b.xlsx $D/r03.json $D/o03b/hasil.csv | head -1
python3 banding.py $D/r01b.xlsx $D/r01.json $D/o01b/hasil.csv | head -1
