function createEnglish({ dictionary, essays, volumes }) {
  const roman = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII'];
  const escape = (value) =>
    value.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
  const index = () => {
    const sections = volumes.map(([letter, title], i) => {
      const items = essays
        .map(({ code, title, subtitle }, n) =>
          code[0] === letter
            ? '<li><span class="num">' +
              String(n + 1).padStart(2, '0') +
              '</span><div><strong>' +
              escape(title) +
              '</strong><em>' +
              escape(subtitle) +
              '</em></div><span class="pending">Planned</span></li>'
            : '',
        )
        .join('');
      return (
        '<section data-volume="' +
        letter +
        '"><small>Volume ' +
        roman[i] +
        '</small><h2>' +
        escape(title) +
        '</h2><ol>' +
        items +
        '</ol></section>'
      );
    });
    return (
      '<div class="essay-index" lang="en"><small><a href="#industry">Industry</a> / Reindustrialisation</small>' +
      '<h1>Reindustrialisation</h1><p>How Indonesia makes things, what it learns in the process, and who benefits when a new factory opens.</p>' +
      '<small>7 volumes · 49 planned essays</small><nav aria-label="Filter volumes">' +
      [['', 'All volumes'], ...volumes]
        .map(
          ([letter, title], i) =>
            '<button data-volume-filter="' +
            letter +
            '" aria-label="' +
            escape(title) +
            '" aria-pressed="' +
            !i +
            '">' +
            (i ? roman[i - 1] : title) +
            '</button>',
        )
        .join('') +
      '</nav>' +
      sections.join('') +
      '</div>'
    );
  };
  const exact = (value) => (Object.hasOwn(dictionary, value) ? dictionary[value] : undefined);
  // A user edit changes the numbers in a sentence. Reuse its translation only
  // when every numeric token survived in order, then insert the live values.
  const numeric = /\d+(?:[.,]\d+)*/g;
  const patterns = new Map();
  for (const [source, target] of Object.entries(dictionary)) {
    if (source.length < 25 || !/\d/.test(source)) continue;
    const values = source.match(numeric);
    if (JSON.stringify(values) !== JSON.stringify(target.match(numeric))) continue;
    const key = source.replace(numeric, '#');
    const pattern = target.replace(numeric, '#');
    patterns.set(key, patterns.has(key) && patterns.get(key) !== pattern ? null : pattern);
  }
  function dynamic(value) {
    const values = value.match(numeric);
    if (!values || value.includes('#')) return;
    const pattern = patterns.get(value.replace(numeric, '#'));
    if (pattern && pattern.split('#').length === values.length + 1)
      return pattern.replaceAll('#', () => values.shift());
  }
  function text(input) {
    const value = input.trim();
    if (value === 'ke luar. Sebesar') return '. The group spends ';
    if (value.startsWith(', adalah nilai tambah.')) return ' ' + (exact(value) ?? value);
    if (/^PT /.test(value)) return input.replace(' dan PT ', ' and PT ');
    if (value.startsWith('Panduan penggunaan')) return 'User guide →';
    if (!value || value.length > 2000 || !/[a-zA-Z]/.test(value) || /^PT (Nusa|Arunika)/.test(value))
      return input;
    if (/^(Jan|Feb|Mar|Apr|Mei|Jun|Jul|Agu|Sep|Okt|Nov|Des) \d{4}$/.test(value))
      return input.replace(/Mei|Agu|Okt|Des/, (word) => exact(word));
    if (/^[\d,.−+–\s]*(Rp |Rp\d|ribu |juta |jam|hari|ton)/.test(value) && value.length < 40)
      return input.replace(/\b(ribu|juta|miliar|hari|jam|ton)\b/g, (word) => exact(word));
    if (/^(\d+) (tahap|subindustri)$/.test(value))
      return input.replace(/tahap|subindustri/, (word) => exact(word));
    if (/^\d+[.,\d]* (jam|hari|ton|ribu|juta|miliar)\b/.test(value) && value.length < 26)
      return input.replace(/\b(ribu|juta|miliar|hari|jam|ton)\b/g, (word) => exact(word) ?? word);
    if (/^GRUP /.test(value)) return input.replace('GRUP', 'GROUP');
    if (/^(Unggas dan telur\s+\/\s+Perusahaan rekaan)/.test(value))
      return 'Poultry and eggs / Fictional company';
    if (/^DI-Lab\s+·/.test(value)) return 'DI-Lab · Illustrative figures · Opening case';
    if (/^Tahap \d+ dari \d+$/.test(value))
      return input.replace('Tahap', 'Stage').replace(' dari ', ' of ');
    if (/^Arunika membukukan laba Rp/.test(value))
      return input
        .replace('Arunika membukukan laba Rp', 'Arunika earned Rp')
        .replace(
          ' juta pada Maret. Pemilik ingin menarik dividen Rp100 juta. Apakah kamu akan menyetujuinya?',
          ' million in March. The owner wants a Rp100 million dividend. Would you approve it?',
        );
    if (/^Batu bara dibayar Rp/.test(value))
      return input
        .replace('Batu bara dibayar Rp', 'Coal pays Rp')
        .replace(' ribu per ton, bijih Rp', ' thousand per tonne and ore pays Rp')
        .replace(
          ' ribu. Selisihnya kecil, tetapi satu voyage batu bara memakai ',
          ' thousand. The difference is small, but a coal voyage takes ',
        )
        .replace(' hari dan bijih ', ' days and an ore voyage ')
        .replace(' hari. Hasil per hari kapal: Rp', ' days. Daily earnings per vessel are Rp')
        .replace(' juta lawan Rp', ' million versus Rp')
        .replace(' juta.', ' million.');
    if (value.startsWith('Direktur smelter meminta tambang'))
      return (
        'The smelter wants a 20% cut in the contract price to restore its profit. The mine refuses. The parent owns both companies. Would you approve the cut for ' +
        text(value.split('untuk ').at(-1).slice(0, -1)) +
        '?'
      );
    if (/^(\d+ )?Rp\b/.test(value) && /ribu|juta|miliar/.test(value))
      return input.replace(/\b(ribu|juta|miliar)\b/g, (word) => exact(word));
    if (/^(\d+ )?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b/.test(value) && value.length < 12)
      return input;
    if (/^=/.test(value)) return input;
    if (/^[A-Za-z]+![A-Z]+\d+/.test(value))
      return input.replace(/ · (.+)$/, (_, label) => ' · ' + text(label));
    if (/^(?:Laba Rugi|Arus Kas|Neraca) [A-Z]+\d+/.test(value))
      return input
        .replace(/^(Laba Rugi|Arus Kas|Neraca)/, (key) => exact(key))
        .replace(
          /Laba usaha|Laba sebelum pajak|Laba bersih|Amortisasi biaya dibayar di muka|Penjualan/g,
          (key) => exact(key) ?? key,
        );
    if (/^(?:Batas minimum Rp|Dividen Maret|Kas akhir Maret)/.test(value))
      return input
        .replace('Batas minimum', 'Minimum')
        .replace('Dividen Maret', 'March dividend')
        .replace('Kas akhir Maret', 'March closing cash')
        .replace('juta', 'million');
    if (
      value.includes(' · ') &&
      !value.includes('rekaan') &&
      !value.startsWith('Kasus awal') &&
      !value.startsWith('DI-Lab')
    )
      return input.split(' · ').map(text).join(' · ');
    const result =
      exact(value) ??
      dynamic(value) ??
      value
        .split(/(\s*·\s*|\s+→|←\s+|\n)/)
        .map(
          (part) =>
            exact(part) ??
            part
              .replace(
                /\b(\d+) (tahap|bulan|subindustri|tahun)\b/g,
                (_, n, word) => n + ' ' + exact(word),
              )
              .replace(
                /\b(Tahap|Bulan|Tahun|Grup|Perusahaan|Harga|Pendapatan|Neraca|Asumsi|Laba Rugi|Arus Kas|Januari|Februari|Maret|Mei|Agu|Okt|Des|miliar|juta|ribu|hari|jam|ton|dan|dari)\b/g,
                (word) => exact(word) ?? word,
              ),
        )
        .join('');
    return input.replace(value, () => result);
  }
  const seen = new WeakMap();
  const attributes = ['title', 'aria-label', 'alt', 'placeholder'];
  function translate(node) {
    if (node.nodeType === 3) {
      if (
        seen.get(node) === node.data ||
        node.parentElement?.closest('script,style,textarea,.essay-index,[contenteditable=true]')
      )
        return;
      const translated = text(node.data);
      if (translated !== node.data) {
        if (node.parentElement?.matches('option:not([value])'))
          node.parentElement.value = node.parentElement.textContent;
        node.data = translated;
      }
      seen.set(node, translated);
    } else if (node.nodeType === 1 && !node.matches('script,style,.essay-index')) {
      for (const key of attributes) {
        const value = node.getAttribute(key);
        if (value && value !== text(value)) node.setAttribute(key, text(value));
      }
      for (const child of node.childNodes) translate(child);
    }
  }
  function start() {
    document.addEventListener('click', (e) => {
      const button = e.target.closest('[data-volume-filter]');
      if (!button) return;
      const filter = button.dataset.volumeFilter;
      document
        .querySelectorAll('[data-volume-filter]')
        .forEach((b) => b.setAttribute('aria-pressed', String(b === button)));
      document
        .querySelectorAll('[data-volume]')
        .forEach((el) => (el.hidden = !!filter && el.dataset.volume !== filter));
    });
    translate(document.body);
    new MutationObserver((records) => {
      for (const r of records) {
        if (r.type === 'childList') r.addedNodes.forEach(translate);
        else translate(r.target);
      }
    }).observe(document.body, {
      subtree: true,
      childList: true,
      characterData: true,
      attributes: true,
      attributeFilter: attributes,
    });
  }
  return { start, text, index };
}
