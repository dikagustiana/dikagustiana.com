# Angka contoh yang tertulis di KEBIJAKAN.md lawan hitungan sendiri.
exec(open('/home/claude/skenario_ops33/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
c = []
def u(nm, xs, ys, tol=F(1, 2)):
    for x, y in zip(xs, ys): c.append((nm, abs(F(x) - F(str(y))) <= tol, float(x), y))
u('K10a', [INTERNAL[t] for t in T], [322090962, 287837991, 349636695])
for p, v in zip(B1, ([2882.59, 2549.56, 3068.44], [1892.08, 1674.07, 2046.65], [1375.04, 1194.79, 1396.58])): u('K10 ' + p, [JUAL1[t][p] for t in T], v, F(1, 199))
u('K118', [KOMISI[t] for t in T], [58968000, 53071200, 64864800]); u('K211', [sum(RM[t][z]['neto'] for z in Z5) for t in T], [51600000, 45375000, 56550000])
for e, i_, h in (('E1', [3662888, 3376520, 3970643], [379651935, 346037179, 410365388]), ('E2', [10253128, 13246370, 4132247], [717381897, 673790769, 783897900]), ('E5', [3865393, 1553528, 0], [168610794, 168191907, 176694485])):
    u('idle ' + e, [CO[t][e]['idle'] for t in T], i_); u('hpp ' + e, [CO[t][e]['total'] for t in T], h)
for e, f_ in (('E1', [.8151, .8315, .8213]), ('E2', [.8690, .8330, .9552]), ('E5', [.9217, .9689, 1])): u('fs ' + e, [CO[t][e]['fs'] for t in T], f_, F(51, 1000000))
u('ruang', [CG[t]['uruang'] for t in T], [.0999, .1324, .1196], F(51, 1000000)); u('util g', [CG[t]['umax'] for t in T], [.2038, .2079, .2053], F(51, 1000000))
u('util d', [DP[t]['umax'] for t in T], [.5214, .4998, .5731], F(51, 1000000)); u('okup', [OKUP[t] for t in T], [.3226, .3391, .3676], F(51, 1000000))
u('avg daging', [GD[T[0]][B1[0]]['avg']], [84895.2182], F(1, 10000)); u('SDM', [SD[T[0]][k]['tot'] for k in K], [353280088, 36777552, 42640640, 27982920, 66576000])
u('sewa', [R[T[2]]['rou'], R[T[2]]['ls']], [749215566, 745621725]); u('pend', [R[t]['pend'] for t in T], ['1340380000', '1185838812.5', '1473272125'])
u('lepas', [R[T[2]]['lepas']], [-6875000])
print(len(c), 'angka dibandingkan; tidak cocok:', [x for x in c if not x[1]])
