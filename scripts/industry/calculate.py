"""One isolated local calculation. Inputs come from pinned DI-Lab checkouts."""
import contextlib
import csv
import io
import json
import os
import re
import shutil
import sys
import tempfile
import threading
import types
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path

horizon, nickel = map(Path, sys.argv[1:3])
prices = dict(NI_LME='Nickel price', KURS='IDR per USD',
              HARGA_REDUKTAN='Reductant price', TARIF_LISTRIK='Power tariff')


def drivers(code):
    path = horizon / 'masukan-2035' / code / 'skenario.csv'
    with path.open(encoding='utf-8-sig') as f:
        return list(dict.fromkeys((r['id'], r['indeks']) for r in csv.DictReader(f)
                                  if r['jenis'] == 'KALI'))


def options():
    labels = json.loads(Path(__file__).with_name('assumptions.json').read_text(encoding='utf8'))
    result = {}
    for folder in (horizon / 'masukan-2035').iterdir():
        if re.fullmatch(r'(OPS|PRD)-[0-9]{2}', folder.name):
            result[folder.name] = [labels[key.split('.')[-1]] + ' · ' + key + (' · ' + idx if idx not in ('', '*') else '')
                                   for key, idx in drivers(folder.name)]
    return {**result, 'nickel': list(prices.values())}


def individual(code, scenario, choice, factor, tmp):
    sys.path[:0] = [str(horizon / 'alat'), str(horizon.parent / 'dari-chat-idx/mesin')]
    if os.name == 'nt':
        # The POSIX batch queue isn't used here. Disable the POSIX disk cache too.
        sys.modules['fcntl'] = types.ModuleType('fcntl')

        def no_cache():
            raise OSError('POSIX cache unavailable')
        os.getuid = no_cache
    import bangkit
    import hitung_cepat
    import bunga_bear
    import periksa
    from ringkas import bulat

    for name in ['makro', 'paket-2035/' + code, 'masukan-2035/' + code]:
        shutil.copytree(horizon / name, tmp / name, ignore=shutil.ignore_patterns('masukan', 'asal-g7'))
    bangkit.pakai_akar(tmp.as_posix())
    bangkit.BT = (horizon.parent / 'dari-chat-idx/backtest').as_posix()
    key, idx = drivers(code)[choice]
    if factor != 1:
        with (tmp / 'masukan-2035' / code / 'skenario.csv').open('a', encoding='utf8', newline='') as f:
            f.write('\n')
            csv.writer(f).writerow([scenario, key, idx, 'KALI', str(factor), 'Local sensitivity'])
    package = str(tmp / 'paket-2035' / code)
    inputs, output = str(tmp / 'input'), str(tmp / 'output')
    if not bangkit.bangkit(code, scenario, inputs, diam=True):
        raise ValueError('Invalid assumptions')
    sys.setrecursionlimit(100000)
    threading.stack_size(1 << 27)
    # Match the upstream CLI's fresh decimal context.
    def run(pkg, source, dest):
        if Path(dest).exists():
            shutil.rmtree(dest)
        with ThreadPoolExecutor(1) as pool:
            pool.submit(hitung_cepat.jalan_utama, pkg, source, dest, tembolok=False).result()
        return True, ''

    run(package, inputs, output)
    interest = bunga_bear.sakelar(tmp, code) if scenario != 'Base' else None
    if interest:
        bunga_bear.pasang(package, inputs, output, run, interest['bunga'])
    model = periksa.Hasil(output, inputs)
    if model.rusak:
        raise ValueError('Calculation error')
    annual, _ = periksa.tahunan(model, periksa.Rumus(periksa.Registry(package), model))
    cash = periksa.kas_kurang(model)
    return dict(annual=bulat({k: annual[k] for k in ('laba_rugi','neraca','arus_kas')}),
                months=cash['bulan'], first=cash['pertama'])


def grouped(code, scenario, choice, factor):
    sys.path.insert(0, str(nickel))
    from grup.terbitkan import JALAN, GRUP, PEMBANDING, NAMA_A, hasil_nilai, periksa_nilai, situs
    option, structure = code.split()
    changes = {list(prices)[choice]: str(factor)}
    ref = PEMBANDING.get(option, 'A')
    models, values = {}, {}
    for case in dict.fromkeys(['Base', scenario]):
        model = models[case] = JALAN[option](option, case, structure, changes)
        baseline = JALAN[ref](ref, case, structure, changes)
        value = values[case] = hasil_nilai(baseline, model)
        if periksa_nilai(model, value, baseline):
            raise ValueError('Reconciliation failed')
    return situs.susun(models, values, grup=GRUP[option], pembanding=GRUP.get(ref, NAMA_A),
                       commit='54e4c9ebabdefbf0781ea2e9d0895a9481e1bc6c')


def compute(request):
    code, scenario, choice, change = (request[k] for k in ('code','scenario','choice','change'))
    if scenario not in ('Base','Bear','Bull') or type(choice) is not int or choice < 0:
        raise ValueError('Invalid scenario')
    if type(change) not in (int,float) or not -20 <= change <= 20:
        raise ValueError('Invalid change')
    factor = Decimal(1) + Decimal(str(change)) / 100
    if re.fullmatch(r'[BDEF] SK-(80|100)', code):
        return grouped(code, scenario, choice, factor)
    if not re.fullmatch(r'(OPS|PRD)-[0-9]{2}', code):
        raise ValueError('Invalid industry')
    with tempfile.TemporaryDirectory() as folder:
        return individual(code, scenario, choice, factor, Path(folder))


if __name__ == '__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        result = options() if sys.argv[3:] == ['options'] else compute(json.load(sys.stdin))
    print(json.dumps(result, allow_nan=False, separators=(',', ':')))
