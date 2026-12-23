"""Uji rute produk per stasiun (E2) dan tahap (E3), rendemen kosong E3, dan kapasitas unit dengan shift tambahan (BP-SKEMA §14).

Paket: PRD-03 (E2) dan PRD-01 (E3), masukan back test 3 bulan, DISALIN ke folder sementara lalu diberi isian kasus. Masukan back
test, kunci, dan skenario_* tidak diubah.

Angka harapan (HARAPAN di bawah) DITULIS SEBELUM mesin dijalankan dengan isian rute. Sumbernya hitungan tangan penyusun KUNCI
(skenario_prd03/hitung.py, skenario_prd01/hitung.py: pecahan penuh, langsung dari KEBIJAKAN.md, tanpa registry atau mesin), yang
ditambal di memori oleh backtest/harapan_rute.py hanya untuk menyatakan rute (berkas aslinya tidak diubah). Hitungan tangan tanpa
tambalan cocok dengan kunci.csv (21 dari 21 pos laba rugi, kas, aset, ekuitas di tiap paket, kunci `_cocok_kunci`).
Cuplikan hitung tangan langsung dari KUNCI.md (pemeriksa bisa mengulang dengan kalkulator):
  PRD-03 Januari, makanan ringan goreng tidak melewati kemas (reject kemas 3% tidak berlaku):
    unit masuk oven = masuk campur = 23.127,74 ÷ (1 − 0,05) = 24.344,99 (KUNCI: 25.097,93); keluar oven = 23.127,74; masuk kemas = 0;
    borongan kemas = pak keluar kemas roti saja 29.912,90 × 150 × 1,05 = 4.711.282,26 (KUNCI: 8.353.901,61 untuk kedua produk);
    kapasitas unit kemas terpakai = masuk kemas roti 30.523,37 (KUNCI: 30.523,37 + 23.843,03); KAP_JAM kosong sehingga
    CEK_KAP_UNIT kemas = −30.523,37; jam mesin kemas = 30.523,37 × 0,0007 = 21,3664;
    produk KW makanan ringan = (24.344,99 − 23.127,74) × 40% × 2.000 = 973.795,12.
  PRD-03 Januari, roti tawar tidak melewati campur (stasiun pertama, tanpa reject): unit masuk rantai tetap 31.795,18, jadi tepung
    roti tetap 8.721,9260 kg; jam mesin campur = 25.097,93 × 0,0004 = 10,0392; jam orang roti = 373,9113 − 31.795,18 × 0,002 = 310,3209.
  PRD-01 Januari, tepung tidak melalui kemas: rendemen kemas tepung efektif penuh walau isian 0,98; unit masuk persiapan tepung =
    nilai KUNCI × 0,98 (seluruh rantai hulu tidak lagi dibagi 0,98); pak keluar kemas tepung = 0 sehingga borongan kemas hanya pati.
  PRD-01 rendemen kosong: isian rendemen kemas pati dan rendemen persiapan tepung dihapus; harapan = hitungan tangan dengan
    rendemen itu penuh. Persiapan tepung punya limbah 8%, jadi cek rendemen persiapan tepung = 1 − 1 − 0,08 = −0,08.
  PRD-01 kapasitas unit: KAP_JAM proses utama diisi 800 kg/jam. Februari: masuk proses utama 282.774,37 kg (KUNCI §4.1);
    jam shift dasar = 23 × 8 × 1 × (1 − 0,10) × 2 = 331,2; satu shift tambahan dibuka (KUNCI §4.2) sehingga jam = 331,2 + 165,6 = 496,8.
    Kapasitas lama 331,2 × 800 = 264.960 < 282.774,37, cek lama −17.814,37; kapasitas baru 496,8 × 800 = 397.440, cek = 0.
    Januari dan Maret tidak membuka shift dan cukup di shift dasar (perlu 758,32 dan 569,99 kg/jam): cek = 0.

Kasus (semua pada salinan masukan):
  E2_KEMAS     PRD-03, L2.E2.TIDAK_LEWAT[makanan ringan goreng, kemas] = YA
  E2_CAMPUR    PRD-03, L2.E2.TIDAK_LEWAT[roti tawar, campur] = YA
  E3_KEMAS     PRD-01, L2.E3.TIDAK_LEWAT[tepung, kemas] = YA
  E3_PERSIAPAN PRD-01, L2.E3.TIDAK_LEWAT[pati, persiapan bahan] = YA
  E3_REND_KOSONG PRD-01, isian L3.PRD01.REND_KEMAS[pati] dan L3.PRD01.REND_PERSIAPAN[tepung] dihapus
  E3_KAP       PRD-01, L2.E3.KAP_JAM[proses utama] = 800
  dasar        tanpa isian kasus: mesin = hitungan tangan (E2_DASAR, E3_DASAR) dan penanda rute netral
Yang diperiksa tiap kasus: unit masuk dan keluar stasiun/tahap, unit masuk rantai, rendemen efektif, susut, cek rendemen, jam mesin
per stasiun, jam orang per produk, upah variabel (harian dan borongan), shift tambahan, energi, produk ikutan, kapasitas terpakai,
beban pokok dan biaya per unit dan barang jadi kedua produk, kapasitas menganggur, pendapatan, beban pokok laporan, laba sebelum
pajak, laba bersih, kas; ditambah neraca seimbang dan cek alokasi.
Pakai: python3 -I uji_rute.py [--mutasi]   (paket dari kerja/paket)
--mutasi merusak tiap rumus rute di salinan paket; setiap mutasi harus membuat uji gagal."""

import csv, math, os, shutil, subprocess, sys, tempfile

MESIN = '/home/claude/mesin/hitung.py'
PAKET = {'PRD-03': '/home/claude/kerja/paket/PRD-03', 'PRD-01': '/home/claude/kerja/paket/PRD-01'}
BT = '/home/claude/backtest'
BLN = ['2027-01', '2027-02', '2027-03']
GAGAL = []

# ---------- harapan hitung tangan (ditulis sebelum mesin dijalankan dengan isian rute; keluaran harapan_rute.py) ----------
HARAPAN = {'_cocok_kunci': [21, 21, 21, 21],
 'E2_KEMAS': {'INPUT_STASIUN|p=roti tawar|s=campur': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'OUTPUT_STASIUN|p=roti tawar|s=campur': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'INPUT_STASIUN|p=roti tawar|s=oven': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'OUTPUT_STASIUN|p=roti tawar|s=oven': [30523.370638578013, 28759.287124988245, 33685.10768362645],
              'INPUT_STASIUN|p=roti tawar|s=kemas': [30523.370638578013, 28759.287124988245, 33685.10768362645],
              'OUTPUT_STASIUN|p=roti tawar|s=kemas': [29912.90322580645, 28184.10138248848, 33011.40552995392],
              'INPUT_UNIT|p=roti tawar': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'JAM_MESIN_P|p=roti tawar': [202.59887261356155, 190.88976829210947, 223.58490225007054],
              'JAM_ORANG_P|p=roti tawar': [373.91129032258067, 352.301267281106, 412.64256912442397],
              'UPAH_VAR_PRODUK|p=roti tawar': [7382077.188940092, 6955433.591178407, 8146743.293285056],
              'ENERGI|p=roti tawar': [7055477.123107308, 6680947.765035738, 7864370.425296982],
              'PDPT_GRADE2|p=roti tawar': [2823411.784068466, 2660234.0590614127, 3115872.4607354463],
              'HPP|p=roti tawar': [223022590.89439723, 216420824.1633099, 256054892.0512643],
              'HPP_UNIT|p=roti tawar': [7434.0863631465745, 8015.586080122589, 7759.2391530686145],
              'SALDO_JADI|p=roti tawar': [19424548.23918944, 28340822.211862013, 24779505.682380415],
              'BIAYA_PROD|p=roti tawar': [226483277.210615, 228278380.3382406, 255320362.21249843],
              'INPUT_STASIUN|p=makanan ringan goreng|s=campur': [24344.991511035652, 25473.87824399709, 27027.504244482174],
              'OUTPUT_STASIUN|p=makanan ringan goreng|s=campur': [24344.991511035652, 25473.87824399709, 27027.504244482174],
              'INPUT_STASIUN|p=makanan ringan goreng|s=oven': [24344.991511035652, 25473.87824399709, 27027.504244482174],
              'OUTPUT_STASIUN|p=makanan ringan goreng|s=oven': [23127.74193548387, 24200.184331797234, 25676.129032258064],
              'INPUT_STASIUN|p=makanan ringan goreng|s=kemas': [0.0, 0.0, 0.0],
              'OUTPUT_STASIUN|p=makanan ringan goreng|s=kemas': [0.0, 0.0, 0.0],
              'INPUT_UNIT|p=makanan ringan goreng': [24344.991511035652, 25473.87824399709, 27027.504244482174],
              'JAM_MESIN_P|p=makanan ringan goreng': [155.8079456706282, 163.03282076158138, 172.97602716468592],
              'JAM_ORANG_P|p=makanan ringan goreng': [158.24244482173174, 165.58020858598107, 175.6787775891341],
              'UPAH_VAR_PRODUK|p=makanan ringan goreng': [2556224.1086587436, 2674757.2156196944, 2837887.945670628],
              'ENERGI|p=makanan ringan goreng': [3765427.664516129, 3959732.1711152075, 4222238.381683548],
              'PDPT_GRADE2|p=makanan ringan goreng': [973799.6604414261, 1018955.1297598836, 1081100.169779287],
              'HPP|p=makanan ringan goreng': [98792918.06377813, 98715326.74732113, 120228716.76466082],
              'HPP_UNIT|p=makanan ringan goreng': [4116.371585990756, 4570.154016079681, 4554.1180592674555],
              'SALDO_JADI|p=makanan ringan goreng': [28681814.92174204, 43090023.580179855, 38783457.02085833],
              'BIAYA_PROD|p=makanan ringan goreng': [101694273.29715998, 115445602.05625658, 116019971.79148707],
              'JAM_MESIN|s=campur': [31.994621028377395, 31.1598648262361, 35.37305938377049],
              'CEK_KAP_UNIT|s=campur': [-56140.169259554415, -55431.468999193174, -62116.15808159306],
              'JAM_MESIN|s=oven': [305.04583780880773, 302.631223239963, 337.60829465244746],
              'CEK_KAP_UNIT|s=oven': [-56140.169259554415, -55431.468999193174, -62116.15808159306],
              'JAM_MESIN|s=kemas': [21.36635944700461, 20.13150098749177, 23.57957537853851],
              'CEK_KAP_UNIT|s=kemas': [-30523.370638578013, -28759.287124988245, -33685.10768362645],
              'UPAH_VARIABEL': [9938301.297598835, 9630190.8067981, 10984631.238955684],
              'IDLE': [5009035.630430574, 0.0, 0.0],
              'FAKTOR_SERAP': [0.9414994994099004, 1.0, 1.0],
              'L1.15.PENDAPATAN': [597683961.4445099, 538177264.1888213, 657472397.6305147],
              'L1.15.HPP': [329713389.9513084, 317867419.05896837, 379885830.63622195],
              'L1.15.LSP': [104010847.3706208, 60244828.59100501, 120830468.50786223],
              'L1.15.LABA_BERSIH': [80688460.94908422, 46550966.300983906, 93807765.43613254],
              'L1.15.KAS': [256075246.52760628, 287808563.5279983, 150000000.0]},
 'E2_DASAR': {'INPUT_STASIUN|p=roti tawar|s=campur': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'OUTPUT_STASIUN|p=roti tawar|s=campur': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'INPUT_STASIUN|p=roti tawar|s=oven': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'OUTPUT_STASIUN|p=roti tawar|s=oven': [30523.370638578013, 28759.287124988245, 33685.10768362645],
              'INPUT_STASIUN|p=roti tawar|s=kemas': [30523.370638578013, 28759.287124988245, 33685.10768362645],
              'OUTPUT_STASIUN|p=roti tawar|s=kemas': [29912.90322580645, 28184.10138248848, 33011.40552995392],
              'INPUT_UNIT|p=roti tawar': [31795.177748518763, 29957.590755196088, 35088.65383711088],
              'JAM_MESIN_P|p=roti tawar': [202.59887261356155, 190.88976829210947, 223.58490225007054],
              'JAM_ORANG_P|p=roti tawar': [373.91129032258067, 352.301267281106, 412.64256912442397],
              'UPAH_VAR_PRODUK|p=roti tawar': [7382077.188940092, 6955433.591178407, 8146743.293285056],
              'ENERGI|p=roti tawar': [7055477.123107308, 6680947.765035738, 7864370.425296982],
              'PDPT_GRADE2|p=roti tawar': [2823411.784068466, 2660234.0590614127, 3115872.4607354463],
              'HPP|p=roti tawar': [208558764.21638772, 199312475.7544848, 237678258.04832768],
              'HPP_UNIT|p=roti tawar': [6951.9588072129245, 7381.9435464624, 7202.37145600993],
              'SALDO_JADI|p=roti tawar': [18164795.59304022, 26100443.253563486, 23001121.746612355],
              'BIAYA_PROD|p=roti tawar': [210086119.03331155, 209896277.88247544, 237283500.1231042],
              'INPUT_STASIUN|p=makanan ringan goreng|s=campur': [25097.92939282026, 26261.730148450606, 27863.406437610487],
              'OUTPUT_STASIUN|p=makanan ringan goreng|s=campur': [25097.92939282026, 26261.730148450606, 27863.406437610487],
              'INPUT_STASIUN|p=makanan ringan goreng|s=oven': [25097.92939282026, 26261.730148450606, 27863.406437610487],
              'OUTPUT_STASIUN|p=makanan ringan goreng|s=oven': [23843.03292317925, 24948.643641028077, 26470.236115729964],
              'INPUT_STASIUN|p=makanan ringan goreng|s=kemas': [23843.03292317925, 24948.643641028077, 26470.236115729964],
              'OUTPUT_STASIUN|p=makanan ringan goreng|s=kemas': [23127.74193548387, 24200.184331797234, 25676.129032258064],
              'INPUT_UNIT|p=makanan ringan goreng': [25097.92939282026, 26261.730148450606, 27863.406437610487],
              'JAM_MESIN_P|p=makanan ringan goreng': [177.31687116027516, 185.53912349880355, 196.8549664817181],
              'JAM_ORANG_P|p=makanan ringan goreng': [330.0377715155864, 345.3417514521255, 366.4037946545779],
              'UPAH_VAR_PRODUK|p=makanan ringan goreng': [6277901.941084838, 6569010.697845378, 6969647.998529746],
              'ENERGI|p=makanan ringan goreng': [3881884.1902228133, 4082198.1145517603, 4352823.0739005655],
              'PDPT_GRADE2|p=makanan ringan goreng': [1576149.9658691124, 1649236.653322698, 1749821.9242819387],
              'HPP|p=makanan ringan goreng': [115017023.94784857, 118131344.74104619, 144407564.49525777],
              'HPP_UNIT|p=makanan ringan goreng': [4792.375997827024, 5469.043738011398, 5469.983503608249],
              'SALDO_JADI|p=makanan ringan goreng': [33392039.210665714, 51565269.52982175, 46583085.32105089],
              'BIAYA_PROD|p=makanan ringan goreng': [124187970.44355741, 138981861.4614965, 139531627.5590252],
              'JAM_MESIN|s=campur': [32.29579618109124, 31.475005588017506, 35.70742026102181],
              'CEK_KAP_UNIT|s=campur': [-56893.107141339024, -56219.320903646694, -62952.06027472137],
              'JAM_MESIN|s=oven': [309.5634650995154, 307.3583346666841, 342.62370781121734],
              'CEK_KAP_UNIT|s=oven': [-56893.107141339024, -56219.320903646694, -62952.06027472137],
              'JAM_MESIN|s=kemas': [38.056482493230085, 37.595551536211424, 42.10874065954949],
              'CEK_KAP_UNIT|s=kemas': [-54366.40356175726, -53707.930766016325, -60155.34379935641],
              'UPAH_VARIABEL': [13659979.130024929, 13524444.289023785, 15116391.291814802],
              'IDLE': [3815157.692914797, 0.0, 0.0],
              'FAKTOR_SERAP': [0.9554427935170228, 1.0, 1.0],
              'L1.15.PENDAPATAN': [598286311.7499375, 538807545.7123841, 658141119.3850174],
              'L1.15.HPP': [330243313.6589673, 320134788.614065, 385663857.9119265],
              'L1.15.LSP': [104083273.96838963, 58607740.55947117, 115721162.98666033],
              'L1.15.LABA_BERSIH': [80744953.69534391, 45274037.63638751, 89822507.12959506],
              'L1.15.KAS': [253545996.186011, 280746301.52150565, 150000000.0]},
 'E2_CAMPUR': {'INPUT_STASIUN|p=roti tawar|s=campur': [0.0, 0.0, 0.0],
               'OUTPUT_STASIUN|p=roti tawar|s=campur': [0.0, 0.0, 0.0],
               'INPUT_STASIUN|p=roti tawar|s=oven': [31795.177748518763, 29957.590755196088, 35088.65383711088],
               'OUTPUT_STASIUN|p=roti tawar|s=oven': [30523.370638578013, 28759.287124988245, 33685.10768362645],
               'INPUT_STASIUN|p=roti tawar|s=kemas': [30523.370638578013, 28759.287124988245, 33685.10768362645],
               'OUTPUT_STASIUN|p=roti tawar|s=kemas': [29912.90322580645, 28184.10138248848, 33011.40552995392],
               'INPUT_UNIT|p=roti tawar': [31795.177748518763, 29957.590755196088, 35088.65383711088],
               'JAM_MESIN_P|p=roti tawar': [180.34224818959842, 169.9194547634722, 199.0228445640929],
               'JAM_ORANG_P|p=roti tawar': [310.32093482554313, 292.3860857707138, 342.4652614502022],
               'UPAH_VAR_PRODUK|p=roti tawar': [7382077.188940092, 6955433.591178407, 8146743.293285056],
               'ENERGI|p=roti tawar': [7055477.123107308, 6680947.765035738, 7864370.425296982],
               'PDPT_GRADE2|p=roti tawar': [2823411.784068466, 2660234.0590614127, 3115872.4607354463],
               'HPP|p=roti tawar': [203748386.674147, 193786631.88943437, 231653305.49135733],
               'HPP_UNIT|p=roti tawar': [6791.612889138233, 7177.282662571643, 7019.797136101737],
               'SALDO_JADI|p=roti tawar': [17745827.226457965, 25376820.842664026, 22418061.82174426],
               'BIAYA_PROD|p=roti tawar': [204632754.3595913, 203976809.4679792, 231354715.45702627],
               'INPUT_STASIUN|p=makanan ringan goreng|s=campur': [25097.92939282026, 26261.730148450606, 27863.406437610487],
               'OUTPUT_STASIUN|p=makanan ringan goreng|s=campur': [25097.92939282026, 26261.730148450606, 27863.406437610487],
               'INPUT_STASIUN|p=makanan ringan goreng|s=oven': [25097.92939282026, 26261.730148450606, 27863.406437610487],
               'OUTPUT_STASIUN|p=makanan ringan goreng|s=oven': [23843.03292317925, 24948.643641028077, 26470.236115729964],
               'INPUT_STASIUN|p=makanan ringan goreng|s=kemas': [23843.03292317925, 24948.643641028077, 26470.236115729964],
               'OUTPUT_STASIUN|p=makanan ringan goreng|s=kemas': [23127.74193548387, 24200.184331797234, 25676.129032258064],
               'INPUT_UNIT|p=makanan ringan goreng': [25097.92939282026, 26261.730148450606, 27863.406437610487],
               'JAM_MESIN_P|p=makanan ringan goreng': [177.31687116027516, 185.53912349880355, 196.8549664817181],
               'JAM_ORANG_P|p=makanan ringan goreng': [330.0377715155864, 345.3417514521255, 366.4037946545779],
               'UPAH_VAR_PRODUK|p=makanan ringan goreng': [6277901.941084838, 6569010.697845378, 6969647.998529746],
               'ENERGI|p=makanan ringan goreng': [3881884.1902228133, 4082198.1145517603, 4352823.0739005655],
               'PDPT_GRADE2|p=makanan ringan goreng': [1576149.9658691124, 1649236.653322698, 1749821.9242819387],
               'HPP|p=makanan ringan goreng': [118950390.94016877, 122975849.55039407, 150486848.1852463],
               'HPP_UNIT|p=makanan ringan goreng': [4956.266289173698, 5693.3263680738, 5700.259400956299],
               'SALDO_JADI|p=makanan ringan goreng': [34533984.46650061, 53679934.32755297, 48544144.5758859],
               'BIAYA_PROD|p=makanan ringan goreng': [129641335.11727765, 144901329.87599275, 145460412.22510314],
               'JAM_MESIN|s=campur': [10.039171757128104, 10.504692059380243, 11.145362575044196],
               'CEK_KAP_UNIT|s=campur': [-25097.92939282026, -26261.730148450606, -27863.406437610487],
               'JAM_MESIN|s=oven': [309.5634650995154, 307.3583346666841, 342.62370781121734],
               'CEK_KAP_UNIT|s=oven': [-56893.107141339024, -56219.320903646694, -62952.06027472137],
               'JAM_MESIN|s=kemas': [38.056482493230085, 37.595551536211424, 42.10874065954949],
               'CEK_KAP_UNIT|s=kemas': [-54366.40356175726, -53707.930766016325, -60155.34379935641],
               'UPAH_VARIABEL': [13659979.130024929, 13524444.289023785, 15116391.291814802],
               'IDLE': [3815157.692914797, 0.0, 0.0],
               'FAKTOR_SERAP': [0.9554427935170228, 1.0, 1.0],
               'L1.15.PENDAPATAN': [598286311.7499375, 538807545.7123841, 658141119.3850174],
               'L1.15.HPP': [329344421.7802398, 319431228.5197287, 385697059.4367628],
               'L1.15.LSP': [104982165.84711711, 59311300.653807454, 115687961.46182404],
               'L1.15.LABA_BERSIH': [81446089.36075135, 45822814.509969816, 89796609.94022276],
               'L1.15.KAS': [253545996.186011, 280746301.52150565, 150000000.0]},
 'E3_KEMAS': {'INPUT_STASIUN|p=pati|s=persiapan bahan': [194729.31541409186, 199292.96740275802, 151695.57773547588],
              'OUTPUT_STASIUN|p=pati|s=persiapan bahan': [175256.3838726827, 179363.6706624822, 136526.01996192828],
              'SUSUT_UNIT|p=pati|s=persiapan bahan': [7789.172616563675, 7971.718696110321, 6067.823109419035],
              'REND_EF|p=pati|s=persiapan bahan': [0.9, 0.9, 0.9],
              'CEK_REND|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=pati|s=proses utama': [175256.3838726827, 179363.6706624822, 136526.01996192828],
              'OUTPUT_STASIUN|p=pati|s=proses utama': [66597.42587161942, 68158.19485174323, 51879.88758553275],
              'SUSUT_UNIT|p=pati|s=proses utama': [64844.86203289259, 66364.55814511841, 50514.62738591347],
              'REND_EF|p=pati|s=proses utama': [0.38, 0.38, 0.38],
              'CEK_REND|p=pati|s=proses utama': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=pati|s=pengeringan': [66597.42587161942, 68158.19485174323, 51879.88758553275],
              'OUTPUT_STASIUN|p=pati|s=pengeringan': [53277.94069729553, 54526.55588139459, 41503.910068426194],
              'SUSUT_UNIT|p=pati|s=pengeringan': [13319.485174323883, 13631.638970348647, 10375.977517106548],
              'REND_EF|p=pati|s=pengeringan': [0.8, 0.8, 0.8],
              'CEK_REND|p=pati|s=pengeringan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=pati|s=kemas': [53277.94069729553, 54526.55588139459, 41503.910068426194],
              'OUTPUT_STASIUN|p=pati|s=kemas': [52745.16129032258, 53981.290322580644, 41088.87096774193],
              'SUSUT_UNIT|p=pati|s=kemas': [532.7794069729554, 545.2655588139459, 415.039100684262],
              'REND_EF|p=pati|s=kemas': [0.99, 0.99, 0.99],
              'CEK_REND|p=pati|s=kemas': [0.0, 0.0, 0.0],
              'INPUT_UNIT|p=pati': [194729.31541409186, 199292.96740275802, 151695.57773547588],
              'JAM_MESIN_P|p=pati': [618.1487388504933, 632.6355957233151, 481.5424419634946],
              'JAM_ORANG_P|p=pati': [932.0523952980093, 953.895859176561, 726.0757132730816],
              'ENERGI|p=pati': [20410253.3119823, 20993028.394486032, 16059133.24630496],
              'KREDIT_IKUTAN|p=pati': [25529013.250787444, 26127308.026501574, 21423207.96569258],
              'UPAH_PRODUK|p=pati': [47681456.801485635, 59425142.43559201, 44265087.75644241],
              'HPP|p=pati': [401055512.332339, 473905055.5694745, 375748324.86399186],
              'HPP_UNIT|p=pati': [8021.110246646779, 8462.59027802633, 8946.388687237903],
              'SALDO_JADI|p=pati': [101428232.79630767, 88857197.91927648, 84846395.93703042],
              'INPUT_STASIUN|p=tepung|s=persiapan bahan': [112685.36088270434, 119226.4540224692, 88637.20219270504],
              'OUTPUT_STASIUN|p=tepung|s=persiapan bahan': [95782.55675029868, 101342.48591909882, 75341.62186379929],
              'SUSUT_UNIT|p=tepung|s=persiapan bahan': [7887.975261789304, 8345.851781572845, 6204.604153489353],
              'REND_EF|p=tepung|s=persiapan bahan': [0.85, 0.85, 0.85],
              'CEK_REND|p=tepung|s=persiapan bahan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=tepung|s=proses utama': [95782.55675029868, 101342.48591909882, 75341.62186379929],
              'OUTPUT_STASIUN|p=tepung|s=proses utama': [55170.75268817204, 58373.27188940092, 43396.77419354839],
              'SUSUT_UNIT|p=tepung|s=proses utama': [26244.42054958184, 27767.841141833076, 20643.604390681005],
              'REND_EF|p=tepung|s=proses utama': [0.576, 0.576, 0.576],
              'CEK_REND|p=tepung|s=proses utama': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=tepung|s=pengeringan': [55170.75268817204, 58373.27188940092, 43396.77419354839],
              'OUTPUT_STASIUN|p=tepung|s=pengeringan': [41378.06451612903, 43779.95391705069, 32547.58064516129],
              'SUSUT_UNIT|p=tepung|s=pengeringan': [13792.68817204301, 14593.31797235023, 10849.193548387097],
              'REND_EF|p=tepung|s=pengeringan': [0.75, 0.75, 0.75],
              'CEK_REND|p=tepung|s=pengeringan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=tepung|s=kemas': [0.0, 0.0, 0.0],
              'OUTPUT_STASIUN|p=tepung|s=kemas': [0.0, 0.0, 0.0],
              'SUSUT_UNIT|p=tepung|s=kemas': [0.0, 0.0, 0.0],
              'REND_EF|p=tepung|s=kemas': [1.0, 1.0, 1.0],
              'CEK_REND|p=tepung|s=kemas': [0.0, 0.0, 0.0],
              'INPUT_UNIT|p=tepung': [112685.36088270434, 119226.4540224692, 88637.20219270504],
              'JAM_MESIN_P|p=tepung': [362.17074987701176, 383.193823228216, 284.879967847354],
              'JAM_ORANG_P|p=tepung': [539.4834189331647, 570.7990331616518, 424.35237824161925],
              'ENERGI|p=tepung': [11944123.139784947, 12700635.77376152, 9489316.565154739],
              'KREDIT_IKUTAN|p=tepung': [9200759.716072809, 9734839.97093461, 7745783.506615012],
              'UPAH_PRODUK|p=tepung': [27598615.125874788, 35559242.155648135, 25870573.714473683],
              'HPP|p=tepung': [257878953.62409526, 300259690.44622236, 229056395.93452296],
              'HPP_UNIT|p=tepung': [6446.973840602382, 6672.437565471609, 6941.102907106756],
              'SALDO_JADI|p=tepung': [46792552.068888254, 39319721.36795769, 36944579.98943918],
              'JAM_MESIN|s=persiapan bahan': [284.87760412025534, 294.67413062073337, 222.6053394896399],
              'SHIFT_AKTIF|s=persiapan bahan': [0.0, 0.0, 0.0],
              'BIAYA_SHIFT|s=persiapan bahan': [0.0, 0.0, 0.0],
              'CEK_KAP_UNIT|s=persiapan bahan': [-307414.6762967962, -318519.4214252272, -240332.7799281809],
              'JAM_MESIN|s=proses utama': [344.40324009763737, 357.115885081717, 269.30949456363294],
              'SHIFT_AKTIF|s=proses utama': [0.0, 1.0, 0.0],
              'BIAYA_SHIFT|s=proses utama': [0.0, 18900000.0, 0.0],
              'CEK_KAP_UNIT|s=proses utama': [-271038.94062298135, -280706.15658158105, -211867.64182572757],
              'JAM_MESIN|s=pengeringan': [271.12173346366893, 282.2495694269888, 212.25171065493646],
              'SHIFT_AKTIF|s=pengeringan': [0.0, 0.0, 0.0],
              'BIAYA_SHIFT|s=pengeringan': [0.0, 0.0, 0.0],
              'CEK_KAP_UNIT|s=pengeringan': [-121768.17855979146, -126531.46674114416, -95276.66177908113],
              'JAM_MESIN|s=kemas': [79.91691104594331, 81.7898338220919, 62.2558651026393],
              'SHIFT_AKTIF|s=kemas': [0.0, 0.0, 0.0],
              'BIAYA_SHIFT|s=kemas': [0.0, 0.0, 0.0],
              'CEK_KAP_UNIT|s=kemas': [-53277.94069729553, -54526.55588139459, -41503.910068426194],
              'VOL_IKUTAN|b=ampas dan bungkil': [58181.479480715476, 60042.29055348538, 45432.74827005196],
              'VOL_IKUTAN|b=limbah persiapan': [20698.58779546186, 21495.694365963016, 16192.710839544956],
              'UPAH_VARIABEL': [23529351.927360423, 24333664.59124014, 18384941.470916092],
              'IDLE': [0.0, 0.0, 13655534.120561996],
              'L1.15.PENDAPATAN': [1053357787.3030044, 1179852378.0314481, 879519306.1876181],
              'L1.15.HPP': [694745768.9177601, 812944373.5144808, 649554966.2743033],
              'L1.15.LSP': [198381891.89858168, 204739869.7664449, 93836850.37031186],
              'L1.15.LABA_BERSIH': [154297875.6808937, 159257098.417827, 72752743.28884324],
              'L1.15.KAS': [150000000.0, 223162885.70165506, 150000000.0]},
 'E3_DASAR': {'INPUT_STASIUN|p=pati|s=persiapan bahan': [194729.31541409186, 199292.96740275802, 151695.57773547588],
              'OUTPUT_STASIUN|p=pati|s=persiapan bahan': [175256.3838726827, 179363.6706624822, 136526.01996192828],
              'SUSUT_UNIT|p=pati|s=persiapan bahan': [7789.172616563675, 7971.718696110321, 6067.823109419035],
              'REND_EF|p=pati|s=persiapan bahan': [0.9, 0.9, 0.9],
              'CEK_REND|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=pati|s=proses utama': [175256.3838726827, 179363.6706624822, 136526.01996192828],
              'OUTPUT_STASIUN|p=pati|s=proses utama': [66597.42587161942, 68158.19485174323, 51879.88758553275],
              'SUSUT_UNIT|p=pati|s=proses utama': [64844.86203289259, 66364.55814511841, 50514.62738591347],
              'REND_EF|p=pati|s=proses utama': [0.38, 0.38, 0.38],
              'CEK_REND|p=pati|s=proses utama': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=pati|s=pengeringan': [66597.42587161942, 68158.19485174323, 51879.88758553275],
              'OUTPUT_STASIUN|p=pati|s=pengeringan': [53277.94069729553, 54526.55588139459, 41503.910068426194],
              'SUSUT_UNIT|p=pati|s=pengeringan': [13319.485174323883, 13631.638970348647, 10375.977517106548],
              'REND_EF|p=pati|s=pengeringan': [0.8, 0.8, 0.8],
              'CEK_REND|p=pati|s=pengeringan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=pati|s=kemas': [53277.94069729553, 54526.55588139459, 41503.910068426194],
              'OUTPUT_STASIUN|p=pati|s=kemas': [52745.16129032258, 53981.290322580644, 41088.87096774193],
              'SUSUT_UNIT|p=pati|s=kemas': [532.7794069729554, 545.2655588139459, 415.039100684262],
              'REND_EF|p=pati|s=kemas': [0.99, 0.99, 0.99],
              'CEK_REND|p=pati|s=kemas': [0.0, 0.0, 0.0],
              'INPUT_UNIT|p=pati': [194729.31541409186, 199292.96740275802, 151695.57773547588],
              'JAM_MESIN_P|p=pati': [618.1487388504933, 632.6355957233151, 481.5424419634946],
              'JAM_ORANG_P|p=pati': [932.0523952980093, 953.895859176561, 726.0757132730816],
              'ENERGI|p=pati': [20410253.3119823, 20993028.394486032, 16059133.24630496],
              'KREDIT_IKUTAN|p=pati': [25529013.250787444, 26127308.026501574, 21423207.96569258],
              'UPAH_PRODUK|p=pati': [44379277.54773757, 54564444.87549844, 40740065.073574305],
              'HPP|p=pati': [393851179.69243324, 462588797.5258164, 366279299.2916895],
              'HPP_UNIT|p=pati': [7877.023593848664, 8260.514241532435, 8720.935697421179],
              'SALDO_JADI|p=pati': [99606233.83189279, 86735399.53609058, 82708228.87231699],
              'INPUT_STASIUN|p=tepung|s=persiapan bahan': [114985.06212520851, 121659.64696170327, 90446.12468643372],
              'OUTPUT_STASIUN|p=tepung|s=persiapan bahan': [97737.30280642724, 103410.69991744778, 76879.20598346865],
              'SUSUT_UNIT|p=tepung|s=persiapan bahan': [8048.954348764595, 8516.175287319229, 6331.22872805036],
              'REND_EF|p=tepung|s=persiapan bahan': [0.85, 0.85, 0.85],
              'CEK_REND|p=tepung|s=persiapan bahan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=tepung|s=proses utama': [97737.30280642724, 103410.69991744778, 76879.20598346865],
              'OUTPUT_STASIUN|p=tepung|s=proses utama': [56296.68641650208, 59564.56315244992, 44282.42264647795],
              'SUSUT_UNIT|p=tepung|s=proses utama': [26780.02096896106, 28334.531777380693, 21064.90243947041],
              'REND_EF|p=tepung|s=proses utama': [0.576, 0.576, 0.576],
              'CEK_REND|p=tepung|s=proses utama': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=tepung|s=pengeringan': [56296.68641650208, 59564.56315244992, 44282.42264647795],
              'OUTPUT_STASIUN|p=tepung|s=pengeringan': [42222.51481237656, 44673.42236433744, 33211.81698485846],
              'SUSUT_UNIT|p=tepung|s=pengeringan': [14074.17160412552, 14891.14078811248, 11070.605661619487],
              'REND_EF|p=tepung|s=pengeringan': [0.75, 0.75, 0.75],
              'CEK_REND|p=tepung|s=pengeringan': [0.0, 0.0, 0.0],
              'INPUT_STASIUN|p=tepung|s=kemas': [42222.51481237656, 44673.42236433744, 33211.81698485846],
              'OUTPUT_STASIUN|p=tepung|s=kemas': [41378.06451612903, 43779.95391705069, 32547.58064516129],
              'SUSUT_UNIT|p=tepung|s=kemas': [844.4502962475312, 893.4684472867488, 664.2363396971692],
              'REND_EF|p=tepung|s=kemas': [0.98, 0.98, 0.98],
              'CEK_REND|p=tepung|s=kemas': [0.0, 0.0, 0.0],
              'INPUT_UNIT|p=tepung': [114985.06212520851, 121659.64696170327, 90446.12468643372],
              'JAM_MESIN_P|p=tepung': [454.0070192951733, 480.3609500635892, 357.1174787119149],
              'JAM_ORANG_P|p=tepung': [761.6058586875611, 805.8151048437809, 599.0717157830875],
              'ENERGI|p=tepung': [12951686.04783849, 13772015.343829352, 10289800.89388547],
              'KREDIT_IKUTAN|p=tepung': [9388530.322523275, 9933510.174423072, 7903860.721035726],
              'UPAH_PRODUK|p=tepung': [36263538.3538405, 46093977.07842872, 33613878.33056669],
              'HPP|p=tepung': [275979763.0804875, 325242981.72987014, 249101979.03406867],
              'HPP_UNIT|p=tepung': [6899.4940770121875, 7227.621816219336, 7548.544819214202],
              'SALDO_JADI|p=tepung': [50076973.13960459, 42591342.84557823, 40177738.55388204],
              'JAM_MESIN|s=persiapan bahan': [286.71736511425866, 296.6206849721206, 224.05247748462284],
              'SHIFT_AKTIF|s=persiapan bahan': [0.0, 0.0, 0.0],
              'BIAYA_SHIFT|s=persiapan bahan': [0.0, 0.0, 0.0],
              'CEK_KAP_UNIT|s=persiapan bahan': [-309714.37753930036, -320952.6143644613, -242141.70242190958],
              'JAM_MESIN|s=proses utama': [347.13988457621736, 360.0113846794055, 271.46211233117003],
              'SHIFT_AKTIF|s=proses utama': [0.0, 1.0, 0.0],
              'BIAYA_SHIFT|s=proses utama': [0.0, 18900000.0, 0.0],
              'CEK_KAP_UNIT|s=proses utama': [-272993.68667910993, -282774.37057992996, -213405.22594539693],
              'JAM_MESIN|s=pengeringan': [273.93656778449406, 285.22779758461127, 214.46583178726036],
              'SHIFT_AKTIF|s=pengeringan': [0.0, 0.0, 0.0],
              'BIAYA_SHIFT|s=pengeringan': [0.0, 0.0, 0.0],
              'CEK_KAP_UNIT|s=pengeringan': [-122894.1122881215, -127722.75800419317, -96162.3102320107],
              'JAM_MESIN|s=kemas': [164.36194067069644, 171.13667855076676, 128.6794990723562],
              'SHIFT_AKTIF|s=kemas': [0.0, 0.0, 0.0],
              'BIAYA_SHIFT|s=kemas': [0.0, 0.0, 0.0],
              'CEK_KAP_UNIT|s=kemas': [-95500.4555096721, -99199.97824573203, -74715.72705328466],
              'VOL_IKUTAN|b=ampas dan bungkil': [58474.69138913476, 60352.52265323772, 45663.38588800237],
              'VOL_IKUTAN|b=limbah persiapan': [20882.563894862193, 21690.349801101744, 16337.424639043249],
              'UPAH_VARIABEL': [28892095.90157807, 30007701.95392715, 22603223.404140994],
              'IDLE': [0.0, 0.0, 13054781.172866436],
              'L1.15.PENDAPATAN': [1053536719.6821187, 1180083426.1808035, 879701054.1844553],
              'L1.15.HPP': [705839898.9378248, 826870407.974967, 659737736.8779708],
              'L1.15.LSP': [187445498.2501868, 190933011.08714408, 83814728.67803368],
              'L1.15.LABA_BERSIH': [145767488.6351457, 148487748.64797238, 64935488.368866265],
              'L1.15.KAS': [150000000.0, 203849229.51491395, 150000000.0]},
 'E3_PERSIAPAN': {'INPUT_STASIUN|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'OUTPUT_STASIUN|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'SUSUT_UNIT|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'REND_EF|p=pati|s=persiapan bahan': [1.0, 1.0, 1.0],
                  'CEK_REND|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'INPUT_STASIUN|p=pati|s=proses utama': [175256.3838726827, 179363.6706624822, 136526.01996192828],
                  'OUTPUT_STASIUN|p=pati|s=proses utama': [66597.42587161942, 68158.19485174323, 51879.88758553275],
                  'SUSUT_UNIT|p=pati|s=proses utama': [64844.86203289259, 66364.55814511841, 50514.62738591347],
                  'REND_EF|p=pati|s=proses utama': [0.38, 0.38, 0.38],
                  'CEK_REND|p=pati|s=proses utama': [0.0, 0.0, 0.0],
                  'INPUT_STASIUN|p=pati|s=pengeringan': [66597.42587161942, 68158.19485174323, 51879.88758553275],
                  'OUTPUT_STASIUN|p=pati|s=pengeringan': [53277.94069729553, 54526.55588139459, 41503.910068426194],
                  'SUSUT_UNIT|p=pati|s=pengeringan': [13319.485174323883, 13631.638970348647, 10375.977517106548],
                  'REND_EF|p=pati|s=pengeringan': [0.8, 0.8, 0.8],
                  'CEK_REND|p=pati|s=pengeringan': [0.0, 0.0, 0.0],
                  'INPUT_STASIUN|p=pati|s=kemas': [53277.94069729553, 54526.55588139459, 41503.910068426194],
                  'OUTPUT_STASIUN|p=pati|s=kemas': [52745.16129032258, 53981.290322580644, 41088.87096774193],
                  'SUSUT_UNIT|p=pati|s=kemas': [532.7794069729554, 545.2655588139459, 415.039100684262],
                  'REND_EF|p=pati|s=kemas': [0.99, 0.99, 0.99],
                  'CEK_REND|p=pati|s=kemas': [0.0, 0.0, 0.0],
                  'INPUT_UNIT|p=pati': [175256.3838726827, 179363.6706624822, 136526.01996192828],
                  'JAM_MESIN_P|p=pati': [423.41942343640136, 433.342628320557, 329.8468642280187],
                  'JAM_ORANG_P|p=pati': [542.5937644698256, 555.3099243710449, 422.68455780213],
                  'ENERGI|p=pati': [20410253.3119823, 20993028.394486032, 16059133.24630496],
                  'KREDIT_IKUTAN|p=pati': [23659611.822812162, 24214095.5394351, 19966930.41943201],
                  'UPAH_PRODUK|p=pati': [30147696.75025939, 37651579.649924286, 28123389.64514289],
                  'HPP|p=pati': [349946181.1089095, 399688008.374189, 314598857.905404],
                  'HPP_UNIT|p=pati': [6998.92362217819, 7137.2858638248035, 7490.448997747714],
                  'SALDO_JADI|p=pati': [88502518.06109194, 74941501.57016043, 71038451.78509122],
                  'INPUT_STASIUN|p=tepung|s=persiapan bahan': [114985.06212520851, 121659.64696170327, 90446.12468643372],
                  'OUTPUT_STASIUN|p=tepung|s=persiapan bahan': [97737.30280642724, 103410.69991744778, 76879.20598346865],
                  'SUSUT_UNIT|p=tepung|s=persiapan bahan': [8048.954348764595, 8516.175287319229, 6331.22872805036],
                  'REND_EF|p=tepung|s=persiapan bahan': [0.85, 0.85, 0.85],
                  'CEK_REND|p=tepung|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'INPUT_STASIUN|p=tepung|s=proses utama': [97737.30280642724, 103410.69991744778, 76879.20598346865],
                  'OUTPUT_STASIUN|p=tepung|s=proses utama': [56296.68641650208, 59564.56315244992, 44282.42264647795],
                  'SUSUT_UNIT|p=tepung|s=proses utama': [26780.02096896106, 28334.531777380693, 21064.90243947041],
                  'REND_EF|p=tepung|s=proses utama': [0.576, 0.576, 0.576],
                  'CEK_REND|p=tepung|s=proses utama': [0.0, 0.0, 0.0],
                  'INPUT_STASIUN|p=tepung|s=pengeringan': [56296.68641650208, 59564.56315244992, 44282.42264647795],
                  'OUTPUT_STASIUN|p=tepung|s=pengeringan': [42222.51481237656, 44673.42236433744, 33211.81698485846],
                  'SUSUT_UNIT|p=tepung|s=pengeringan': [14074.17160412552, 14891.14078811248, 11070.605661619487],
                  'REND_EF|p=tepung|s=pengeringan': [0.75, 0.75, 0.75],
                  'CEK_REND|p=tepung|s=pengeringan': [0.0, 0.0, 0.0],
                  'INPUT_STASIUN|p=tepung|s=kemas': [42222.51481237656, 44673.42236433744, 33211.81698485846],
                  'OUTPUT_STASIUN|p=tepung|s=kemas': [41378.06451612903, 43779.95391705069, 32547.58064516129],
                  'SUSUT_UNIT|p=tepung|s=kemas': [844.4502962475312, 893.4684472867488, 664.2363396971692],
                  'REND_EF|p=tepung|s=kemas': [0.98, 0.98, 0.98],
                  'CEK_REND|p=tepung|s=kemas': [0.0, 0.0, 0.0],
                  'INPUT_UNIT|p=tepung': [114985.06212520851, 121659.64696170327, 90446.12468643372],
                  'JAM_MESIN_P|p=tepung': [454.0070192951733, 480.3609500635892, 357.1174787119149],
                  'JAM_ORANG_P|p=tepung': [761.6058586875611, 805.8151048437809, 599.0717157830875],
                  'ENERGI|p=tepung': [12951686.04783849, 13772015.343829352, 10289800.89388547],
                  'KREDIT_IKUTAN|p=tepung': [9388530.322523275, 9933510.174423072, 7903860.721035726],
                  'UPAH_PRODUK|p=tepung': [42316487.90392682, 54636537.67308703, 39859339.49410812],
                  'HPP|p=tepung': [289488112.1594065, 344938140.93147975, 265517424.3184562],
                  'HPP_UNIT|p=tepung': [7237.202803985162, 7665.29202069955, 8045.982555104733],
                  'SALDO_JADI|p=tepung': [52528084.867634244, 45170470.83626521, 42825391.01910584],
                  'JAM_MESIN|s=persiapan bahan': [91.98804970016681, 97.32771756936262, 72.35689974914698],
                  'SHIFT_AKTIF|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'BIAYA_SHIFT|s=persiapan bahan': [0.0, 0.0, 0.0],
                  'CEK_KAP_UNIT|s=persiapan bahan': [-114985.06212520851, -121659.64696170327, -90446.12468643372],
                  'JAM_MESIN|s=proses utama': [347.13988457621736, 360.0113846794055, 271.46211233117003],
                  'SHIFT_AKTIF|s=proses utama': [0.0, 1.0, 0.0],
                  'BIAYA_SHIFT|s=proses utama': [0.0, 18900000.0, 0.0],
                  'CEK_KAP_UNIT|s=proses utama': [-272993.68667910993, -282774.37057992996, -213405.22594539693],
                  'JAM_MESIN|s=pengeringan': [273.93656778449406, 285.22779758461127, 214.46583178726036],
                  'SHIFT_AKTIF|s=pengeringan': [0.0, 0.0, 0.0],
                  'BIAYA_SHIFT|s=pengeringan': [0.0, 0.0, 0.0],
                  'CEK_KAP_UNIT|s=pengeringan': [-122894.1122881215, -127722.75800419317, -96162.3102320107],
                  'JAM_MESIN|s=kemas': [164.36194067069644, 171.13667855076676, 128.6794990723562],
                  'SHIFT_AKTIF|s=kemas': [0.0, 0.0, 0.0],
                  'BIAYA_SHIFT|s=kemas': [0.0, 0.0, 0.0],
                  'CEK_KAP_UNIT|s=kemas': [-95500.4555096721, -99199.97824573203, -74715.72705328466],
                  'VOL_IKUTAN|b=ampas dan bungkil': [58474.69138913476, 60352.52265323772, 45663.38588800237],
                  'VOL_IKUTAN|b=limbah persiapan': [9198.804970016681, 9732.771756936261, 7235.689974914697],
                  'UPAH_VARIABEL': [20713464.65418621, 21637397.323011316, 16232009.139251009],
                  'IDLE': [0.0, 0.0, 13054781.172866436],
                  'L1.15.PENDAPATAN': [1051431404.8915527, 1177655510.7489414, 877861832.6866578],
                  'L1.15.HPP': [673711497.8238297, 781644141.5697454, 622930805.1886213],
                  'L1.15.LSP': [217889647.5317293, 234461090.58049047, 119150283.16914529],
                  'L1.15.LABA_BERSIH': [169513925.07474887, 182439650.65278256, 92497220.87193333],
                  'L1.15.KAS': [150000000.0, 266010554.07150415, 204422281.83193597]},
 'E3_REND_KOSONG': {'INPUT_STASIUN|p=pati|s=persiapan bahan': [192782.02225995096, 197300.0377287304, 150178.6219581211],
                    'OUTPUT_STASIUN|p=pati|s=persiapan bahan': [173503.82003395585, 177570.0339558574, 135160.759762309],
                    'SUSUT_UNIT|p=pati|s=persiapan bahan': [7711.2808903980385, 7892.001509149217, 6007.144878324844],
                    'REND_EF|p=pati|s=persiapan bahan': [0.9, 0.9, 0.9],
                    'CEK_REND|p=pati|s=persiapan bahan': [0.0, 0.0, 0.0],
                    'INPUT_STASIUN|p=pati|s=proses utama': [173503.82003395585, 177570.0339558574, 135160.759762309],
                    'OUTPUT_STASIUN|p=pati|s=proses utama': [65931.45161290323, 67476.6129032258, 51361.08870967742],
                    'SUSUT_UNIT|p=pati|s=proses utama': [64196.41341256367, 65700.91256366724, 50009.48111205433],
                    'REND_EF|p=pati|s=proses utama': [0.38, 0.38, 0.38],
                    'CEK_REND|p=pati|s=proses utama': [0.0, 0.0, 0.0],
                    'INPUT_STASIUN|p=pati|s=pengeringan': [65931.45161290323, 67476.6129032258, 51361.08870967742],
                    'OUTPUT_STASIUN|p=pati|s=pengeringan': [52745.16129032258, 53981.290322580644, 41088.87096774193],
                    'SUSUT_UNIT|p=pati|s=pengeringan': [13186.290322580646, 13495.322580645161, 10272.217741935483],
                    'REND_EF|p=pati|s=pengeringan': [0.8, 0.8, 0.8],
                    'CEK_REND|p=pati|s=pengeringan': [0.0, 0.0, 0.0],
                    'INPUT_STASIUN|p=pati|s=kemas': [52745.16129032258, 53981.290322580644, 41088.87096774193],
                    'OUTPUT_STASIUN|p=pati|s=kemas': [52745.16129032258, 53981.290322580644, 41088.87096774193],
                    'SUSUT_UNIT|p=pati|s=kemas': [0.0, 0.0, 0.0],
                    'REND_EF|p=pati|s=kemas': [1.0, 1.0, 1.0],
                    'CEK_REND|p=pati|s=kemas': [0.0, 0.0, 0.0],
                    'INPUT_UNIT|p=pati': [192782.02225995096, 197300.0377287304, 150178.6219581211],
                    'JAM_MESIN_P|p=pati': [611.9672514619883, 626.3092397660819, 476.72701754385963],
                    'JAM_ORANG_P|p=pati': [922.7318713450293, 944.3569005847953, 718.8149561403509],
                    'ENERGI|p=pati': [20206150.77886248, 20783098.110541172, 15898541.913841913],
                    'KREDIT_IKUTAN|p=pati': [25273723.11827957, 25866034.94623656, 21208975.886035655],
                    'UPAH_PRODUK|p=pati': [44776360.85056908, 55181821.167199574, 41185649.40618648],
                    'HPP|p=pati': [392382990.6843055, 460717920.7635596, 364669451.803653],
                    'HPP_UNIT|p=pati': [7847.65981368611, 8227.105727920707, 8682.605995325071],
                    'SALDO_JADI|p=pati': [99234924.09564371, 86384610.14316742, 82344714.92340551],
                    'INPUT_STASIUN|p=tepung|s=persiapan bahan': [97737.30280642724, 103410.69991744778, 76879.20598346865],
                    'OUTPUT_STASIUN|p=tepung|s=persiapan bahan': [97737.30280642724, 103410.69991744778, 76879.20598346865],
                    'SUSUT_UNIT|p=tepung|s=persiapan bahan': [-7818.984224514178, -8272.855993395822, -6150.336478677493],
                    'REND_EF|p=tepung|s=persiapan bahan': [1.0, 1.0, 1.0],
                    'CEK_REND|p=tepung|s=persiapan bahan': [-0.08, -0.08, -0.08],
                    'INPUT_STASIUN|p=tepung|s=proses utama': [97737.30280642724, 103410.69991744778, 76879.20598346865],
                    'OUTPUT_STASIUN|p=tepung|s=proses utama': [56296.68641650208, 59564.56315244992, 44282.42264647795],
                    'SUSUT_UNIT|p=tepung|s=proses utama': [26780.02096896106, 28334.531777380693, 21064.90243947041],
                    'REND_EF|p=tepung|s=proses utama': [0.576, 0.576, 0.576],
                    'CEK_REND|p=tepung|s=proses utama': [0.0, 0.0, 0.0],
                    'INPUT_STASIUN|p=tepung|s=pengeringan': [56296.68641650208, 59564.56315244992, 44282.42264647795],
                    'OUTPUT_STASIUN|p=tepung|s=pengeringan': [42222.51481237656, 44673.42236433744, 33211.81698485846],
                    'SUSUT_UNIT|p=tepung|s=pengeringan': [14074.17160412552, 14891.14078811248, 11070.605661619487],
                    'REND_EF|p=tepung|s=pengeringan': [0.75, 0.75, 0.75],
                    'CEK_REND|p=tepung|s=pengeringan': [0.0, 0.0, 0.0],
                    'INPUT_STASIUN|p=tepung|s=kemas': [42222.51481237656, 44673.42236433744, 33211.81698485846],
                    'OUTPUT_STASIUN|p=tepung|s=kemas': [41378.06451612903, 43779.95391705069, 32547.58064516129],
                    'SUSUT_UNIT|p=tepung|s=kemas': [844.4502962475312, 893.4684472867488, 664.2363396971692],
                    'REND_EF|p=tepung|s=kemas': [0.98, 0.98, 0.98],
                    'CEK_REND|p=tepung|s=kemas': [0.0, 0.0, 0.0],
                    'INPUT_UNIT|p=tepung': [97737.30280642724, 103410.69991744778, 76879.20598346865],
                    'JAM_MESIN_P|p=tepung': [440.20881184014826, 465.7617924281848, 346.2639437495428],
                    'JAM_ORANG_P|p=tepung': [718.4864603906078, 760.1927372331421, 565.1544190256748],
                    'ENERGI|p=tepung': [12951686.04783849, 13772015.343829352, 10289800.89388547],
                    'KREDIT_IKUTAN|p=tepung': [9167759.003242875, 9699923.652256602, 7730204.161637774],
                    'UPAH_PRODUK|p=tepung': [34865175.914866015, 44420514.799676135, 32381423.847006995],
                    'HPP|p=tepung': [251221081.5570041, 292090177.0441382, 223448235.96010572],
                    'HPP_UNIT|p=tepung': [6280.527038925102, 6490.892823203071, 6771.158665457749],
                    'SALDO_JADI|p=tepung': [45584470.44381122, 38249904.136732385, 36040038.05808157],
                    'JAM_MESIN|s=persiapan bahan': [270.97186450509275, 280.02859766268864, 211.68198674489602],
                    'SHIFT_AKTIF|s=persiapan bahan': [0.0, 0.0, 0.0],
                    'BIAYA_SHIFT|s=persiapan bahan': [0.0, 0.0, 0.0],
                    'CEK_KAP_UNIT|s=persiapan bahan': [-290519.32506637817, -300710.7376461782, -227057.82794158976],
                    'JAM_MESIN|s=proses utama': [345.03680796974515, 357.85902063145573, 269.82380009162694],
                    'SHIFT_AKTIF|s=proses utama': [0.0, 1.0, 0.0],
                    'BIAYA_SHIFT|s=proses utama': [0.0, 18900000.0, 0.0],
                    'CEK_KAP_UNIT|s=proses utama': [-271241.1228403831, -280980.73387330514, -212039.96574577765],
                    'JAM_MESIN|s=pengeringan': [272.60461926706165, 283.86463368757643, 213.4282340355497],
                    'SHIFT_AKTIF|s=pengeringan': [0.0, 0.0, 0.0],
                    'BIAYA_SHIFT|s=pengeringan': [0.0, 0.0, 0.0],
                    'CEK_KAP_UNIT|s=pengeringan': [-122228.13802940531, -127041.17605567572, -95643.51135615536],
                    'JAM_MESIN|s=kemas': [163.562771560237, 170.31878021254585, 128.0569404213298],
                    'SHIFT_AKTIF|s=kemas': [0.0, 0.0, 0.0],
                    'BIAYA_SHIFT|s=kemas': [0.0, 0.0, 0.0],
                    'CEK_KAP_UNIT|s=kemas': [-94967.67610269914, -98654.71268691808, -74300.68795260039],
                    'VOL_IKUTAN|b=ampas dan bungkil': [58036.55042945305, 59904.113476581515, 45322.07083809755],
                    'VOL_IKUTAN|b=limbah persiapan': [19385.905560111234, 20110.85825711965, 15161.053796164759],
                    'UPAH_VARIABEL': [27890816.765435092, 28951615.966875713, 21816353.253193468],
                    'IDLE': [0.0, 0.0, 13512001.642749174],
                    'L1.15.PENDAPATAN': [1053048468.679887, 1179486294.5417516, 879237651.8587251],
                    'L1.15.HPP': [679123221.9497677, 791230304.9972852, 632444802.0659435],
                    'L1.15.LSP': [213749625.4225228, 226246326.4657345, 110714372.7616321],
                    'L1.15.LABA_BERSIH': [166284707.8295678, 176032134.64327294, 85917210.75407304],
                    'L1.15.KAS': [150000000.0, 251473866.84132382, 180954677.46095407]},
 '_kap_jam_perlu': {'2027-01': (758.3157963308608, 758.3157963308608),
                    '2027-02': (853.7873507848127, 569.1915671898752),
                    '2027-03': (569.9925906661243, 569.9925906661243)},
 'KAP_JAM_PROSES': 800,
 'E3_KAP': {'SHIFT_AKTIF|s=persiapan bahan': [0.0, 0.0, 0.0],
            'CEK_KAP_UNIT|s=persiapan bahan': [-309714.37753930036, -320952.6143644613, -242141.70242190958],
            'SHIFT_AKTIF|s=proses utama': [0.0, 1.0, 0.0],
            'CEK_KAP_UNIT|s=proses utama': [0.0, 0.0, 0.0],
            'SHIFT_AKTIF|s=pengeringan': [0.0, 0.0, 0.0],
            'CEK_KAP_UNIT|s=pengeringan': [-122894.1122881215, -127722.75800419317, -96162.3102320107],
            'SHIFT_AKTIF|s=kemas': [0.0, 0.0, 0.0],
            'CEK_KAP_UNIT|s=kemas': [-95500.4555096721, -99199.97824573203, -74715.72705328466]},
 'E3_KAP_DASAR_SAJA': [0.0, -17814.370579929986, 0.0]}

KASUS = {  # nama: (paket, engine, isian ditambah [(id, indeks, nilai)], isian dihapus [(id, indeks)])
 'E2_DASAR': ('PRD-03', 'E2', [], []),
 'E2_KEMAS': ('PRD-03', 'E2', [('L2.E2.TIDAK_LEWAT', 'p=makanan ringan goreng|s=kemas', 'YA')], []),
 'E2_CAMPUR': ('PRD-03', 'E2', [('L2.E2.TIDAK_LEWAT', 'p=roti tawar|s=campur', 'YA')], []),
 'E3_DASAR': ('PRD-01', 'E3', [], []),
 'E3_KEMAS': ('PRD-01', 'E3', [('L2.E3.TIDAK_LEWAT', 'p=tepung|s=kemas', 'YA')], []),
 'E3_PERSIAPAN': ('PRD-01', 'E3', [('L2.E3.TIDAK_LEWAT', 'p=pati|s=persiapan bahan', 'YA')], []),
 'E3_REND_KOSONG': ('PRD-01', 'E3', [], [('L3.PRD01.REND_KEMAS', 'p=pati'), ('L3.PRD01.REND_PERSIAPAN', 'p=tepung')]),
 'E3_KAP': ('PRD-01', 'E3', [('L2.E3.KAP_JAM', 's=proses utama', str(HARAPAN['KAP_JAM_PROSES']))], []),
}


def jalan(paket, kode, tambah, hapus):
    d = tempfile.mkdtemp(prefix='rute_'); m = os.path.join(d, 'm'); shutil.copytree(f'{BT}/{kode}/masukan', m)
    f = os.path.join(m, 'isian.csv'); rows = list(csv.reader(open(f, encoding='utf-8')))
    for i, x in hapus:
        n = len(rows); rows = [r for r in rows if not (r[0] == i and r[1] == x)]
        if len(rows) != n - 1: raise SystemExit(f'isian {i}[{x}] tidak ditemukan tepat sekali')
    rows += [[i, x, '*', v] for i, x, v in tambah]
    with open(f, 'w', newline='', encoding='utf-8') as h: csv.writer(h).writerows(rows)
    r = subprocess.run(['python3', '-I', MESIN, paket, m, d + '/k'], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
    H = {}
    for q in csv.DictReader(open(d + '/k/hasil.csv', encoding='utf-8')):
        H.setdefault((q['id'], q['indeks']), {})[q['periode']] = q['nilai']
    shutil.rmtree(d)
    return H


def nilai(H, i, x=''):
    if (i, x) not in H: raise KeyError(f'{i}[{x}] tidak ada di keluaran mesin')
    out = []
    for b in BLN:
        v = H[(i, x)][b]
        out.append(float('nan') if v == 'GALAT' else float(v or 0))
    return out


def cek(nama, dapat, harap):
    ok = len(dapat) == len(harap) and all(not math.isnan(a) and abs(a - b) <= max(1e-6, 1e-9 * abs(b)) for a, b in zip(dapat, harap))
    if not ok: GAGAL.append(nama)
    if not ok or '-v' in sys.argv: print(('LULUS ' if ok else 'GAGAL ') + nama + ('' if ok else f'\n      dapat {dapat}\n      harap {harap}'))
    return ok


def kasus(paket):
    n0 = len(GAGAL); jml = 0
    for nama, (kode, e, tambah, hapus) in KASUS.items():
        H = jalan(paket[kode], kode, tambah, hapus); E = f'L2.{e}.'; g0 = len(GAGAL); k = 0
        harap = dict(HARAPAN[nama])
        for kunci, v in harap.items():
            i, *ix = kunci.split('|'); i = i if i.startswith('L1.') else E + i
            cek(f'{nama} {i}[{"|".join(ix)}] = hitung tangan', nilai(H, i, '|'.join(ix)), v); k += 1
        for i in ('L1.15.CEK_NERACA', E + 'CEK_ALOKASI') + ((E + 'CEK_UPAH_UTUH',) if e == 'E2' else ()):
            cek(f'{nama} {i} = 0', nilai(H, i), [0.0] * 3); k += 1
        # penanda rute: isian kasus terbaca, sel lain netral
        ditandai = {x for i, x, v in tambah if i.endswith('TIDAK_LEWAT')}
        for (i, x), per in H.items():
            if i == E + 'LEWAT':
                cek(f'{nama} {i}[{x}] = {0 if x in ditandai else 1}', nilai(H, i, x), [0.0 if x in ditandai else 1.0] * 3); k += 1
        if nama == 'E3_KEMAS':
            cek(f'{nama} REND_PCT[tepung, kemas] tetap isian 0,98', nilai(H, E + 'REND_PCT', 'p=tepung|s=kemas'), [0.98] * 3); k += 1
        if nama == 'E3_REND_KOSONG':
            for x in ('p=pati|s=kemas', 'p=tepung|s=persiapan bahan'):
                ok = all(H[(E + 'REND_PCT', x)][b] == '' for b in BLN)
                if not ok: GAGAL.append(f'{nama} REND_PCT[{x}] kosong')
                k += 1
        if nama == 'E3_KAP':
            lama = [min(0.0, a - b) for a, b in zip(nilai(H, E + 'KAP_BULAN', 's=proses utama'),
                    [sum(z) for z in zip(*(nilai(H, E + 'INPUT_STASIUN', f'p={p}|s=proses utama') for p in ('pati', 'tepung')))])]
            cek(f'{nama} rumus lama memberi cek negatif sesuai hitung tangan (pembeda kasus)', lama, HARAPAN['E3_KAP_DASAR_SAJA']); k += 1
        jml += k
        print(f'{nama}: {k} pemeriksaan, {len(GAGAL) - g0} gagal')
    return jml


MUTASI = [  # (nama, paket, berkas, id, teks lama, teks baru)
 ('M01 E2 unit masuk stasiun tanpa penanda rute', 'PRD-03', 'registry-L2-E2.csv', 'L2.E2.INPUT_STASIUN',
  'JIKA(L2.E2.LEWAT[p,s], L2.E2.INPUT_RANTAI[p,s], L1.0.NOL)', 'L2.E2.INPUT_RANTAI[p,s]'),
 ('M02 E2 reject stasiun yang tidak dilewati tetap dihitung', 'PRD-03', 'registry-L2-E2.csv', 'L2.E2.INPUT_RANTAI',
  'JIKA(L2.E2.LEWAT[p,s], L2.E2.REJECT_PCT[p,s], L1.0.NOL)', 'L2.E2.REJECT_PCT[p,s]'),
 ('M03 E2 unit masuk rantai dari stasiun pertama', 'PRD-03', 'registry-L2-E2.csv', 'L2.E2.INPUT_UNIT',
  'PERTAMA_s(L2.E2.INPUT_RANTAI[p,s])', 'PERTAMA_s(L2.E2.INPUT_STASIUN[p,s])'),
 ('M04 E2 isian rute diabaikan', 'PRD-03', 'registry-L2-E2.csv', 'L2.E2.LEWAT',
  'JIKA(SAMA(L2.E2.TIDAK_LEWAT[p,s], YA), L1.0.NOL, L1.0.SATU)', 'L1.0.SATU'),
 ('M05 E3 unit masuk tahap tanpa penanda rute', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.INPUT_STASIUN',
  'JIKA(L2.E3.LEWAT[p,s], L2.E3.INPUT_RANTAI[p,s], L1.0.NOL)', 'L2.E3.INPUT_RANTAI[p,s]'),
 ('M06 E3 unit masuk rantai dari tahap pertama', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.INPUT_UNIT',
  'PERTAMA_s(L2.E3.INPUT_RANTAI[p,s])', 'PERTAMA_s(L2.E3.INPUT_STASIUN[p,s])'),
 ('M07 E3 rendemen kosong dibaca nol', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.REND_EF',
  'JIKA(KOSONG(L2.E3.REND_PCT[p,s]), L1.0.SATU, L2.E3.REND_PCT[p,s])', 'L2.E3.REND_PCT[p,s]'),
 ('M08 E3 tahap yang tidak dilalui tetap memakai rendemen isian', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.REND_EF',
  'JIKA(L2.E3.LEWAT[p,s], JIKA(KOSONG(L2.E3.REND_PCT[p,s]), L1.0.SATU, L2.E3.REND_PCT[p,s]), L1.0.SATU)',
  'JIKA(KOSONG(L2.E3.REND_PCT[p,s]), L1.0.SATU, L2.E3.REND_PCT[p,s])'),
 ('M09 E3 rantai memakai rendemen isian', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.INPUT_RANTAI',
  'PRODUK_HILIR_s(L2.E3.REND_EF[p,s])', 'PRODUK_HILIR_s(L2.E3.REND_PCT[p,s])'),
 ('M10 E3 keluaran tahap memakai rendemen isian', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.OUTPUT_STASIUN',
  'L2.E3.REND_EF[p,s]', 'L2.E3.REND_PCT[p,s]'),
 ('M11 E3 susut memakai rendemen isian', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.SUSUT_PCT', 'L2.E3.REND_EF[p,s]', 'L2.E3.REND_PCT[p,s]'),
 ('M12 E3 cek rendemen memakai rendemen isian', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.CEK_REND', 'L2.E3.REND_EF[p,s]', 'L2.E3.REND_PCT[p,s]'),
 ('M13 E3 cek rendemen memeriksa tahap yang tidak dilalui', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.CEK_REND', 'L2.E3.LEWAT[p,s] * (', '('),
 ('M14 E3 isian rute diabaikan', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.LEWAT',
  'JIKA(SAMA(L2.E3.TIDAK_LEWAT[p,s], YA), L1.0.NOL, L1.0.SATU)', 'L1.0.SATU'),
 ('M15 E3 cek kapasitas unit tanpa shift tambahan', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.CEK_KAP_UNIT',
  'L2.E3.KAP_BULAN_EFEKTIF[s]', 'L2.E3.KAP_BULAN[s]'),
 ('M16 E3 kapasitas efektif dari jam shift dasar', 'PRD-01', 'registry-L2-E3.csv', 'L2.E3.KAP_BULAN_EFEKTIF',
  'L2.E3.JAM_EFEKTIF[s]', 'L2.E3.JAM_TERSEDIA[s]'),
]


def mutasi():
    tangkap = 0
    for nama, kode, berkas, i, lama, baru in MUTASI:
        d = tempfile.mkdtemp(prefix='mutrute_'); pk = dict(PAKET); pk[kode] = os.path.join(d, kode); shutil.copytree(PAKET[kode], pk[kode])
        fn = os.path.join(pk[kode], berkas); rd = csv.DictReader(open(fn, encoding='utf-8')); kol, rows = rd.fieldnames, list(rd)
        r = next(r for r in rows if r['id'] == i)
        assert r['rumus'].count(lama) == 1, (nama, r['rumus'])
        r['rumus'] = r['rumus'].replace(lama, baru)
        with open(fn, 'w', newline='', encoding='utf-8') as h:
            w = csv.DictWriter(h, fieldnames=kol); w.writeheader(); w.writerows(rows)
        GAGAL.clear()
        try:
            kasus(pk); ok = bool(GAGAL)
        except SystemExit as e:
            ok = True; GAGAL.append(f'mesin berhenti: {str(e)[:80]}')
        shutil.rmtree(d)
        tangkap += ok
        print(f'=== {nama}: {"TERTANGKAP" if ok else "LOLOS"} ({len(GAGAL)} pemeriksaan gagal)\n')
    print(f'MUTASI: {tangkap} dari {len(MUTASI)} tertangkap')
    return tangkap == len(MUTASI)


if __name__ == '__main__':
    if '--mutasi' in sys.argv:
        sys.exit(0 if mutasi() else 1)
    n = kasus(PAKET)
    print(f'\nHASIL: {n} pemeriksaan, {len(GAGAL)} gagal' + (f': {GAGAL[:10]}' if GAGAL else ''))
    sys.exit(1 if GAGAL else 0)
