function reader({ entries, commit, packages }, panel) {
  const prefix = panel ? 'report/' : '';
  const root = panel?.root ?? document.querySelector('#report');
  // A catalogue code can lead to multiple businesses, each with its own scope.
  // No company aliases to the consolidated totals or to another company's results.
  const companies = [
    ['OPS-38', 'Barge', 'barging', 'PT Nusa Tongkang'],
    ['OPS-38', 'Charter', null, 'PT Nusa Charter'],
    ['PRD-45', 'Mine', 'mine', 'Mining'],
    ['OPS-44', 'Contract', 'mining-services', 'Mining services'],
    ['OPS-37', 'Land', 'haulage', 'Haulage'],
    ['OPS-43', 'Port', 'port', 'Port services'],
    ['PRD-77', 'Power', 'electricity', 'Power generation'],
    ['PRD-16', 'Plant', 'smelter', 'Nickel pig iron (NPI)'],
    ['PRD-16', 'HPAL', 'hpal', 'HPAL plant'],
    ['PRD-16', 'Steel', 'stainless', 'Stainless steel'],
    ['OPS-35', 'Trade', 'trading', 'Trading'],
    ['OPS-64', 'Parent', 'holding', 'Holding company'],
  ];
  const labels = {
    pendapatan: 'Revenue',
    laba_bersih: 'Net profit',
    kas: 'Cash',
    pinjaman: 'Borrowings',
    ekuitas: 'Equity',
    hpp: 'Cost of sales',
    laba_kotor: 'Gross profit',
    beban_jual: 'Selling expenses',
    beban_umum: 'Administrative expenses',
    lain: 'Other items',
    hasil_investasi_usaha: 'Operating investment income',
    ebitda: 'EBITDA',
    penyusutan: 'Depreciation',
    ebit: 'EBIT',
    beban_keuangan: 'Finance costs',
    hasil_investasi_lain: 'Other investment income',
    laba_sebelum_pajak: 'Profit before tax',
    pajak_kini: 'Current tax',
    pajak_tangguhan: 'Deferred tax',
    pajak_final: 'Final tax',
    piutang_neto: 'Net receivables',
    persediaan: 'Inventories',
    aset_tetap_neto: 'Net property, plant and equipment',
    aset_hak_guna: 'Right-of-use assets',
    aset_tetap_engine: 'Fixed assets (model)',
    investasi: 'Investments',
    kas_dibatasi: 'Restricted cash',
    aset_lain: 'Other assets',
    total_aset: 'Total assets',
    utang_usaha: 'Trade payables',
    liabilitas_sewa: 'Lease liabilities',
    total_liabilitas: 'Total liabilities',
    liabilitas_lain: 'Other liabilities',
    modal: 'Share capital',
    saldo_laba: 'Retained earnings',
    ekuitas_lain: 'Other equity',
    operasi: 'Operating cash flow',
    pendanaan: 'Financing cash flow',
    efek_kurs: 'Exchange differences',
    capex: 'Capital expenditure',
    dividen: 'Dividends',
    setoran_modal: 'Capital contributions',
    kas_awal: 'Opening cash',
    kas_akhir: 'Closing cash',
  };
  const status = { LOLOS: 'Pass', 'LOLOS RAPUH': 'Fragile pass', GAGAL: 'Failed' };
  const statements = ['Income statement', 'Balance sheet', 'Cash flow statement', 'Changes in equity'];
  const esc = (s) =>
    String(s)
      .replaceAll('&', '&amp;')
      .replaceAll('<', '&lt;')
      .replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;');
  const number = new Intl.NumberFormat('en-GB', { maximumFractionDigits: 3 });
  let scenario = 'Base',
    grain = 'Annual',
    year = 'All years',
    request;
  function table(title, rows, periods, divisor) {
    const head = periods.map((t) => '<th scope="col">' + esc(t) + '</th>').join('');
    const body = Object.entries(rows)
      .map(([key, values]) => {
        const name =
          key === 'investasi' && title === statements[2]
            ? 'Investing cash flow'
            : (labels[key] ?? key.replaceAll('-', ' '));
        const cells = values
          .map((raw) =>
            raw == null
              ? '<td>Unavailable</td>'
              : '<td title="' +
                esc(raw) +
                ' ' +
                (divisor === 1000 ? 'Rp million' : 'Rp') +
                '">' +
                number.format(Number(raw) / divisor) +
                '</td>',
          )
          .join('');
        return '<tr><th scope="row">' + esc(name) + '</th>' + cells + '</tr>';
      })
      .join('');
    return (
      '<h2>' +
      title +
      '</h2><div class="scroll" tabindex="0"><table><thead><tr><th>Rp billion</th>' +
      head +
      '</tr></thead><tbody>' +
      body +
      '</tbody></table></div>'
    );
  }
  function select(id, name, choices, active) {
    return (
      '<label>' +
      name +
      '<select id="' +
      id +
      '">' +
      choices
        .map(
          (k) =>
            '<option ' +
            (k === active ? 'selected' : '') +
            ' value="' +
            esc(k) +
            '">' +
            esc(id === 'package' ? k : k.replaceAll('-', ' ')) +
            '</option>',
        )
        .join('') +
      '</select></label>'
    );
  }
  function catalogue() {
    root.innerHTML =
      '<h1>Industry Blueprints</h1><small>HORIZON 2035 · ' +
      commit.slice(0, 12) +
      '</small><p>80 standalone simulations of fictional companies. Explore annual financial statements and compare scenarios for 2027–2035. The status reflects the source model’s cash tests.</p><input type="search" aria-label="Search industries" placeholder="Search by industry or code"><div class="list"></div>';
    const input = root.querySelector('input');
    input.oninput = () => {
      root.querySelector('.list').innerHTML =
        Object.entries(entries)
          .filter(([id, d]) =>
            (id + ' ' + d.name).toLowerCase().includes(input.value.trim().toLowerCase()),
          )
          .map(
            ([id, d]) =>
              '<a href="#' +
              id +
              '"><span class="code">' +
              id +
              '</span><strong>' +
              esc(d.name) +
              '</strong><span>' +
              status[d.status] +
              ' →</span></a>',
          )
          .join('') || '<p>No matches</p>';
    };
    input.oninput();
  }
  let experiment;
  function display(model, id, company) {
    const group = !!company;
    const item = entries[id];
    const code = group ? model.name : id;
    const drivers = panel?.drivers?.[group ? 'nickel' : code];
    const trial = experiment?.code === code && experiment.scenario === scenario ? experiment : null;
    const current = trial?.current ?? model.report?.[scenario];
    const scope = group ? current.reports[company] : model;
    const nickel = packages[model.name];
    const warning = (label, rows) =>
      rows.length
        ? '<p>' +
          label +
          rows
            .map(
              (r) =>
                esc(r.company) +
                ' from ' +
                esc(r.first_month) +
                ' (' +
                r.months +
                ' months total)' +
                (r.largest_gap
                  ? ', peak shortfall Rp ' +
                    number.format(Number(r.largest_gap) / 1000) +
                    ' billion in ' +
                    esc(r.largest_gap_month)
                  : ''),
            )
            .join(', ') +
          '</p>'
        : '';
    if (!scope) throw new Error('Unavailable company');
    const intro = group
      ? '<h1>Nickel · ' +
        esc(company.replaceAll('-', ' ')) +
        '</h1><small>' +
        esc(model.name) +
        ' · ' +
        nickel.commit.slice(0, 12) +
        '</small><p>Fictional group · Base status · ' +
        ((trial?.status ?? nickel.status) === 'GAGAL' ? 'GAGAL (failed)' : 'SIMULASI (simulation)') +
        '</p>' +
        '<p>' +
        scenario +
        ' · ' +
        current.checks.failed +
        ' failed checks · ' +
        current.checks.warnings +
        ' warnings · ' +
        current.checks.not_available +
        ' unavailable</p>' +
        (nickel.status === 'GAGAL' && !trial
          ? '<p><strong>Funding shortfall case study</strong> · ' +
            (model.name.startsWith('E ')
              ? 'The HPAL plant falls below its required cash reserve. A positive balance can still be too low to meet this requirement.'
              : 'Barging and power generation run out of cash. The group provides no extra equity to cover the shortfall.') +
            '</p>' +
            (scenario === 'Base' ? '' : warning('Base case · ', model.report.Base.below))
          : '') +
        warning('Negative cash · ', current.negative) +
        warning('Below minimum cash · ', current.below) +
        (model.caveats.length
          ? '<details><summary>Original model assumptions and limitations</summary><ul>' +
            model.caveats.map((note) => '<li>' + esc(note) + '</li>').join('') +
            '</ul></details>'
          : '')
      : '<h1>' +
        esc(item.name) +
        '</h1><small>' +
        id +
        ' · ' +
        commit.slice(0, 12) +
        '</small><p>Standalone simulation · Fictional company · ' +
        (trial
          ? trial.months
            ? 'Below minimum cash for ' + trial.months + ' months from ' + esc(trial.first)
            : 'No minimum cash shortfall'
          : status[item.status] + ' (' + item.status + ')') +
        '</p>';
    function changeSummary() {
      if (!trial) return '';
      const before = group
        ? model.report[scenario].reports[company][1].cash?.Annual
        : model.summary[scenario].kas;
      const after = group ? scope[1].cash?.Annual : trial.summary.kas;
      const i = group && grain !== 'Annual' && year !== 'All years' ? Number(year) - 2027 : 8;
      if (before?.[i] == null || after?.[i] == null) return '';
      const format = (value) => number.format(Number(value) / (group ? 1000 : 1e9));
      return (
        '<p id="impact">Closing cash · ' +
        (2027 + i) +
        ' · Rp billion<br>Original <b>' +
        format(before[i]) +
        '</b> → Recalculated <b>' +
        format(after[i]) +
        '</b></p>'
      );
    }
    const sensitivity = drivers
      ? '<form id="sensitivity"><strong>DI-Lab · Recalculate</strong><p>Change one assumption relative to ' +
        scenario +
        (group ? ' across 2027–2035.' : ' using the model’s scenario rules from April 2027.') +
        ' Each run starts from the original inputs.</p>' +
        select('driver', 'Assumption', drivers, drivers[trial?.choice ?? 0]) +
        '<label>Change (%) <input id="delta" type="number" min="-20" max="20" step="0.1" required value="' +
        (trial?.change ?? 5) +
        '"></label>' +
        '<button type="submit">Recalculate</button>' +
        (trial ? '<button type="button" id="reset-model">Reset</button>' : '') +
        '<p id="run-status" role="status"></p><p id="basis">' +
        (trial
          ? 'Recalculated · ' +
            esc(drivers[trial.choice]) +
            ' · ' +
            (trial.change > 0 ? '+' : '') +
            trial.change +
            '%'
          : 'Showing the original DI-Lab release') +
        '</p>' +
        changeSummary() +
        '</form>'
      : '';
    const exportRows = [];
    const statement = (title, rows, periods, divisor) => {
      for (const [key, values] of Object.entries(rows)) {
        exportRows.push([title, key, ...values]);
      }
      return table(title, rows, periods, divisor);
    };
    let columns;
    let html = intro + select('scenario', 'Scenario', ['Bear', 'Base', 'Bull'], scenario) + sensitivity;
    if (group) {
      html +=
        select('package', 'Group and ownership', Object.keys(packages).sort(), model.name) +
        select('company', 'Company', Object.keys(current.reports), company) +
        select('period', 'Period', ['Annual', 'Quarterly', 'Monthly'], grain);
      const perYear = { Annual: 1, Quarterly: 4, Monthly: 12 }[grain];
      const periods = Array.from(
        { length: 9 * perYear },
        (_, i) =>
          String(2027 + Math.floor(i / perYear)) +
          (perYear === 1
            ? ''
            : perYear === 4
              ? '-Q' + ((i % 4) + 1)
              : '-' + String((i % 12) + 1).padStart(2, '0')),
      );
      if (grain !== 'Annual')
        html += select(
          'year',
          'Year',
          ['All years', ...Array.from({ length: 9 }, (_, i) => String(2027 + i))],
          year,
        );
      const include = (_, i) =>
        grain === 'Annual' || year === 'All years' || periods[i].startsWith(year);
      columns = periods.filter(include);
      scope.forEach((rows, i) => {
        html += statement(
          statements[i],
          Object.fromEntries(Object.entries(rows).map(([, r]) => [r.label, r[grain].filter(include)])),
          columns,
          1000,
        );
      });
    } else {
      columns = model.years;
      const candidates = companies.filter(([code]) => code === id);
      if (candidates.length)
        html +=
          '<p>' +
          candidates
            .map(([, route, scope, name]) =>
              scope
                ? '<a href="#' + prefix + 'pt/' + route + '">' + name + ' · Nickel group →</a>'
                : name + ' · Separate model unavailable',
            )
            .join('<br>') +
          '</p>';
      html += statement(
        scenario + ' · Annual summary',
        trial?.summary ?? model.summary[scenario],
        model.years,
        1e9,
      );
      if (trial || scenario === 'Base')
        (trial?.rows ?? model.base).forEach((rows, i) => {
          html += statement(statements[i], rows, model.years, 1e9);
        });
      else html += '<p>Detailed annual statements are available for Base only.</p>';
    }
    const previous = root.getRootNode().activeElement?.id;
    root.innerHTML =
      html +
      '<p><button id="export-report">Download CSV</button> · Original values in ' +
      (group ? 'Rp million' : 'Rp') +
      '</p>';
    root.querySelector('#export-report').onclick = () => {
      const source = group ? nickel.commit : commit;
      const title = group ? model.name + ' ' + company : id;
      const rows = [
        [
          'DI-Lab',
          title,
          scenario,
          group ? grain : 'Annual',
          group ? 'Rp million' : 'Rp',
          source,
          trial ? 'Recalculated' : group ? nickel.status : item.status,
          ...(trial
            ? [
                drivers[trial.choice],
                trial.change + '%',
                group ? trial.status : trial.months + ' months below minimum cash',
              ]
            : []),
        ],
        ['Statement', 'Line', ...columns],
        ...exportRows,
      ];
      const csv = rows
        .map((row) => row.map((v) => '"' + String(v ?? '').replaceAll('"', '""') + '"').join(','))
        .join('\r\n');
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8' }));
      a.download =
        [
          'DI-Lab',
          title.replaceAll(' ', '-'),
          trial ? 'recalculated' : '',
          scenario,
          group ? grain : 'Annual',
          group && grain !== 'Annual' ? year : '',
        ]
          .filter(Boolean)
          .join('-') + '.csv';
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    };
    if (previous) root.querySelector('#' + CSS.escape(previous))?.focus({ preventScroll: true });
    const form = root.querySelector('#sensitivity');
    if (form) {
      const reset = form.querySelector('#reset-model');
      if (reset)
        reset.onclick = () => {
          experiment = null;
          display(model, id, company);
        };
      form.onsubmit = async (event) => {
        event.preventDefault();
        const params = {
          code,
          scenario,
          choice: form.querySelector('#driver').selectedIndex,
          change: form.querySelector('#delta').valueAsNumber,
        };
        const message = form.querySelector('#run-status');
        const controls = root.querySelectorAll('button, input, select');
        controls.forEach((el) => (el.disabled = true));
        message.textContent =
          'Running DI-Lab locally… Figures below remain unchanged until the calculation finishes.';
        const signal = request.signal;
        try {
          const response = await fetch('/industry-data/calculate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(params),
            signal,
          });
          if (!response.ok) {
            message.textContent =
              response.status === 429
                ? 'Another calculation is running. Please retry shortly.'
                : 'The model could not calculate this change. Previous results retained.';
            return;
          }
          const result = await response.json();
          if (signal.aborted || !form.isConnected) return;
          experiment = { ...params, ...result };
          display(model, id, company);
        } catch {
          message.textContent = 'Calculation unavailable. Previous results retained.';
        } finally {
          controls.forEach((el) => (el.disabled = false));
        }
      };
    }
    root.querySelector('#scenario').onchange = (e) => {
      experiment = null;
      scenario = e.target.value;
      display(model, id, company);
    };
    if (group) {
      const route = (name, scope) => prefix + 'nickel/' + name.replace(' ', '/') + '/' + scope;
      root.querySelector('#package').onchange = (e) => {
        location.hash = route(e.target.value, 'consolidated');
      };
      root.querySelector('#company').onchange = (e) => {
        location.hash = route(model.name, e.target.value);
      };
      const yearInput = root.querySelector('#year');
      if (yearInput)
        yearInput.onchange = () => {
          year = yearInput.value;
          display(model, id, company);
        };
      root.querySelector('#period').onchange = (e) => {
        grain = e.target.value;
        display(model, id, company);
      };
    }
  }
  async function render() {
    request?.abort();
    const { signal } = (request = new AbortController());
    const path = location.hash.slice(1);
    const id = path.slice(prefix.length);
    if (panel && !panel.show(path, companies, entries)) return;
    scrollTo(0, 0);
    if (!id || id === 'katalog') return catalogue();
    const match = /^nickel\/([BDEF])\/(SK-100|SK-80)\/([a-z-]+)$/.exec(id);
    const company = match
      ? match[3]
      : id === 'grup/0/plan'
        ? 'consolidated'
        : companies.find(([, route]) => 'pt/' + route === id)?.[2];
    const name = match ? match[1] + ' ' + match[2] : company === 'hpal' ? 'E SK-100' : 'F SK-100';
    if (experiment?.code !== (company ? name : id)) experiment = null;
    const source = company ? packages[name] : Object.hasOwn(entries, id) ? entries[id] : null;
    if (!source) {
      root.innerHTML =
        '<h1>Model unavailable</h1><p>' +
        (company
          ? 'The verified nickel group package is not installed.'
          : 'This model is not available in the current release.') +
        '</p>';
      return;
    }
    root.textContent = 'Loading…';
    try {
      const response = await fetch('/industry-data/' + source.hash + '.json', {
        signal,
        cache: 'no-store',
      });
      if (!response.ok) throw new Error('Missing package');
      const model = await response.json();
      if (signal.aborted) return;
      if (company ? model.name !== name : model.id !== id) throw new Error('Wrong package');
      display(model, id, company);
    } catch {
      if (!signal.aborted) {
        root.innerHTML = '<h1>Data unavailable</h1><button>Retry</button>';
        root.querySelector('button').onclick = render;
      }
    }
  }
  addEventListener('hashchange', render);
  render();
}
