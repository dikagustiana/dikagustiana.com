"""Menggabungkan bagian_*.md menjadi ../KEBIJAKAN.md. Mengubah kebijakan: ubah berkas bagian (atau buat_fn.py), lalu jalankan ini."""
T = '/home/claude/backtest/OPS-48/'
t = ''.join(open(T + 'tertutup/bagian_' + b + '.md', encoding='utf-8').read().rstrip() + '\n\n' for b in ('A', 'BE', 'FN', 'OP'))
open(T + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip() + '\n')
