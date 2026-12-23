"""K11: lapis 3 multi-engine OPS-44, PRD-47, OPS-49 dan PETA. Tanpa angka bisnis."""
import csv, os, re
BP = "/home/claude/kerja/bp"
KOL = ["id","lapis","bagian","label_id","label_en","satuan","tipe","arus_saldo","rumus","dimensi","sifat",
       "basis_alokasi","masuk_ke","ue_node","fsli_ref","tie_ref","langkah","fsli","akun_penampung","sumber_aktual","catatan"]
ROWS = {}; AKUN = {}; BARU = {}
for a in csv.DictReader(open(os.path.join(BP, "akun-tb-usulan.csv"), encoding="utf-8")):
    AKUN[a["kunci"]] = a
import glob
for _f in sorted(glob.glob(os.path.join(BP,"akun-tambahan-K[0-9].csv"))):
    for a in csv.DictReader(open(_f, encoding="utf-8")): AKUN.setdefault(a["kunci"], a)
def A(kunci, nama, lapis, jenis):
    AKUN[kunci] = dict(kunci=kunci, nama=nama, lapis=lapis, jenis=jenis); BARU[kunci] = AKUN[kunci]
def R(tab, id, bag, lid, len_, sat, tipe, ars, rumus="", dim="-", sifat="", basis="", masuk="", ue="",
      fref="", tie="", langkah="", fsli="", akun="", src="", cat=""):
    if akun and akun not in AKUN: raise SystemExit(f"akun tidak terdaftar: {akun} ({id})")
    lap = id.split(".")[0][1]
    ROWS.setdefault(tab, []).append(dict(id=id, lapis=lap, bagian=bag, label_id=lid, label_en=len_, satuan=sat,
        tipe=tipe, arus_saldo=ars, rumus=rumus, dimensi=dim, sifat=sifat, basis_alokasi=basis, masuk_ke=masuk,
        ue_node=ue, fsli_ref=fref, tie_ref=tie, langkah=langkah, fsli=fsli,
        akun_penampung=("TB:" + AKUN[akun]["nama"]) if akun else "", sumber_aktual=src, catatan=cat))


def lapis3(kode):
    global TAB, F
    TAB=f"L3-{kode}"; F=f"L3.{kode.replace('-','')}"
def Z(id,bag,lid,len_,sat,tipe,ars,rumus="",**kw): R(TAB,f"{F}.{id}",bag,lid,len_,sat,tipe,ars,rumus,**kw)
