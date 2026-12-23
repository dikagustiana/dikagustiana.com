"""Kartu gelombang kunci. Pakai: python3 kartu_g.py <peran kebijakan|kunci> <KODE> <ENGINE> <POLA>"""
import sys, subprocess, os
peran, K, E, P = sys.argv[1:5]; A = '/home/claude'
k = K.lower().replace('-', ''); aw = k.replace('prd', 'p').replace('ops', 'o')
subprocess.run(['python3', A + '/tugas/buat.py', peran, K, E, 'lihat CATATAN-PAKET.md' if peran == 'kebijakan' else 'lihat KEBIJAKAN bagian A', 'lihat registry lapis khusus' if peran == 'kebijakan' else 'lihat KEBIJAKAN', P, aw], check=True, cwd=A, capture_output=True)
f = f'{A}/tugas/{peran}-{K}.md'
if not os.path.exists(f): sys.exit('kartu tidak terbentuk: ' + f)
t = open(f, encoding='utf-8').read()
if 'TAMBAHAN-KUNCI-G' not in t:
    t += '\n\n## WAJIB: baca `/home/claude/tugas/TAMBAHAN-KUNCI-G.md` sebelum mulai (bagian untuk peranmu). Isinya mengalahkan kartu ini bila bertentangan.\n'
    open(f, 'w', encoding='utf-8').write(t)
print(f)
