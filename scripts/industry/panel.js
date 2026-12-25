function createPanel(css, library) {
  const host = document.createElement('div');
  host.id = 'industry-finance';
  // Inherit v2's responsive gutters without adding a toolbar above the original content.
  host.className = 'bound';
  const main = document.querySelector('#main');
  function placePanel() {
    const footer = main.querySelector(':scope > footer');
    if (footer) {
      if (footer.previousElementSibling !== host) footer.before(host);
    } else if (main.nextElementSibling !== host) main.after(host);
  }
  placePanel();
  new MutationObserver(placePanel).observe(main, { childList: true });
  const shadow = host.attachShadow({ mode: 'open' });
  shadow.innerHTML =
    '<style>' +
    css +
    `
    :host {display:block; color:#202a3b; font:16px/1.5 system-ui,sans-serif}
    :host([hidden]) {display:none}
    nav {padding:1rem 0; margin:auto; display:flex; gap:.6rem 1rem; align-items:center; flex-wrap:wrap; font-size:.875rem}
    nav a {color:#1e2761; font-weight:600}
    nav span {color:#934526; margin-right:auto}
    main {max-width:none; padding:0; margin:1rem auto 5rem}
    details {margin:1rem 0; max-width:48rem}
    summary {cursor:pointer; color:#1e2761}
    form {background:#f1f3f6; padding:1rem; border-radius:.5rem; margin:1rem 0}
    form input {width:7rem; margin:0}
    form select {max-width:min(23rem,100%)}
    form label {flex-wrap:wrap}
    form button {margin:.3rem .5rem .3rem 0}
    form button[type=submit] {color:white; background:#1e2761}
    form button:disabled {opacity:.6}
    form p {margin:.4rem 0; font-size:.9rem; overflow-wrap:anywhere}
    #report a {color:#1e2761}
    @media(max-width:600px){nav span{width:100%}}
  </style><nav aria-label="Industry model source"></nav><main><div id="report" aria-live="polite"></div></main>`;
  const root = shadow.querySelector('#report');
  const nav = shadow.querySelector('nav');
  const codes = library.map((row) => row[0]);
  function link(route, label) {
    const a = document.createElement('a');
    a.href = '#' + route;
    a.textContent = label;
    nav.append(a);
  }
  function show(path, companies, entries) {
    const report = path.startsWith('report/');
    const id = report ? path.slice(7) : path || 'grup/0/plan';
    const pt = companies.find(
      ([, route, scope]) =>
        id === 'pt/' + route || (scope && id.startsWith('nickel/') && id.endsWith('/' + scope)),
    );
    const group = id.startsWith('nickel/') || /^grup\/0\/(plan|kasus|peta)$/.test(id);

    const code = Object.hasOwn(entries, id)
      ? id
      : (pt?.[0] ?? (['kasus', 'proses', 'plan', 'kontribusi'].includes(id) ? 'PRD-06' : null));
    host.hidden = !report && !code && !group;
    root.parentElement.hidden = !report;
    root.replaceChildren();
    nav.replaceChildren();
    if (host.hidden) return false;
    const badge = document.createElement('span');
    badge.textContent = report
      ? 'DI-Lab · Local review'
      : 'Illustration · Independent of DI-Lab figures';
    nav.append(badge);
    link('katalog', 'All industries');
    if (!report) {
      if (code) link('report/' + code, 'DI-Lab · ' + code);
      if (pt?.[2]) link('report/pt/' + pt[1], 'DI-Lab · Company');
      if (group) link('report/grup/0/plan', 'DI-Lab · Group');
      return false;
    }
    document.title = 'DI-Lab · Industry Blueprints · Dika Gustiana';
    if (code && code !== id) link('report/' + code, code + ' overview');
    if (pt || companies.some(([key]) => key === code)) link('report/grup/0/plan', 'Nickel group');
    const example = pt ?? companies.find(([key]) => key === code);
    if (group && !pt) link('grup/0/plan', 'Interactive group illustration');
    else if (example && example[1] !== 'HPAL') link('pt/' + example[1], 'Interactive illustration');
    else if (code === 'PRD-06') link('kasus', 'Arunika illustration');
    else if (code && !example) link('paket/' + (codes.indexOf(code) + 1), 'Industry profile');
    return true;
  }
  return { root, show };
}
