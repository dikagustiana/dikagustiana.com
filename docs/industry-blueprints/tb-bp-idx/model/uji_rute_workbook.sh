#!/bin/bash
# Workbook dengan isian rute terisi (BP-SKEMA §14): penanda rute tampil di Asumsi dan dirujuk hidup oleh rumus Excel.
# Masukan back test DISALIN ke /tmp lalu diberi isian kasus uji_rute.py; dibandingkan sel demi sel dengan mesin.
# Kasus: PRD-03 makanan ringan tidak lewat kemas + roti tidak lewat campur; PRD-01 tepung tidak lewat kemas + pati tidak lewat
# persiapan + rendemen kemas pati dan persiapan tepung kosong. Pakai: bash uji_rute_workbook.sh
R=/mnt/skills/public/xlsx/scripts/recalc.py; F=/home/claude; D=/tmp/uji_rute_wb
set -e
cd $F/model; rm -rf $D; mkdir -p $D
cp -r $F/backtest/PRD-03/masukan $D/m03
printf 'L2.E2.TIDAK_LEWAT,p=makanan ringan goreng|s=kemas,*,YA\nL2.E2.TIDAK_LEWAT,p=roti tawar|s=campur,*,YA\n' >> $D/m03/isian.csv
cp -r $F/backtest/PRD-01/masukan $D/m01
grep -v -e '^L3.PRD01.REND_KEMAS,p=pati,' -e '^L3.PRD01.REND_PERSIAPAN,p=tepung,' $F/backtest/PRD-01/masukan/isian.csv > $D/m01/isian.csv
printf 'L2.E3.TIDAK_LEWAT,p=tepung|s=kemas,*,YA\nL2.E3.TIDAK_LEWAT,p=pati|s=persiapan bahan,*,YA\n' >> $D/m01/isian.csv
python3 -I $F/mesin/hitung.py $F/kerja/paket/PRD-03 $D/m03 $D/o03 > /dev/null
python3 -I $F/mesin/hitung.py $F/kerja/paket/PRD-01 $D/m01 $D/o01 > /dev/null
VERSI3=1 python3 bangun_excel.py $F/mesin $F/kerja/paket/PRD-03 $D/m03 susunan_prd03.py $D/r03.xlsx $D/r03.json
python3 bangun_excel.py $F/mesin $F/kerja/paket/PRD-01 $D/m01 susunan_prd01.py $D/r01.xlsx $D/r01.json
python3 $R $D/r03.xlsx 180 | tr -d '\n'; echo; python3 $R $D/r01.xlsx 180 | tr -d '\n'; echo
python3 banding.py $D/r03.xlsx $D/r03.json $D/o03/hasil.csv | head -3
python3 banding.py $D/r01.xlsx $D/r01.json $D/o01/hasil.csv | head -3
# penanda rute tampil di Asumsi dan dirujuk rumus
python3 - $D <<'EOF'
import sys, json, openpyxl
D = sys.argv[1]
for k in ('r03', 'r01'):
    P = json.load(open(f'{D}/{k}.json')); wb = openpyxl.load_workbook(f'{D}/{k}.xlsx')
    tanda = {a: v for a, v in P.items() if '.TIDAK_LEWAT|' in a}
    rujuk = 0
    for sh, r, _ in tanda.values():
        alamat = f"'{sh}'!$D${r}" if ' ' in sh else f'{sh}!$D${r}'
        rujuk += sum(1 for w in wb for row in w.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('=') and alamat in c.value)
    print(k, 'penanda rute tampil:', sorted(a.split('|', 1)[1] for a in tanda), '| sel rumus yang merujuknya:', rujuk)
EOF
# penanda dikosongkan langsung di Excel: rumus hidup harus kembali ke hasil mesin tanpa rute
python3 - $D <<'EOF2'
import sys, json, openpyxl
D = sys.argv[1]
for k in ('r03', 'r01'):
    P = json.load(open(f'{D}/{k}.json')); wb = openpyxl.load_workbook(f'{D}/{k}.xlsx')
    for a, (sh, r, _) in P.items():
        if '.TIDAK_LEWAT|' in a: wb[sh].cell(r, 4).value = None
    wb.save(f'{D}/{k}b.xlsx')
EOF2
cp -r $F/backtest/PRD-03/masukan $D/m03b
mkdir -p $D/m01b; cp -r $F/backtest/PRD-01/masukan/. $D/m01b/
grep -v -e '^L3.PRD01.REND_KEMAS,p=pati,' -e '^L3.PRD01.REND_PERSIAPAN,p=tepung,' $F/backtest/PRD-01/masukan/isian.csv > $D/m01b/isian.csv
python3 -I $F/mesin/hitung.py $F/kerja/paket/PRD-03 $D/m03b $D/o03b > /dev/null
python3 -I $F/mesin/hitung.py $F/kerja/paket/PRD-01 $D/m01b $D/o01b > /dev/null
python3 $R $D/r03b.xlsx 180 | tr -d '\n'; echo; python3 $R $D/r01b.xlsx 180 | tr -d '\n'; echo
echo "penanda dikosongkan di Excel:"; python3 banding.py $D/r03b.xlsx $D/r03.json $D/o03b/hasil.csv | head -1
python3 banding.py $D/r01b.xlsx $D/r01.json $D/o01b/hasil.csv | head -1
