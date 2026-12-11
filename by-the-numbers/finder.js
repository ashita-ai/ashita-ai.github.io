// The catalog is built by scripts/index_experiments.py. Search stays in this tab.
(() => {
  const finder = document.getElementById('finder');
  const input = document.getElementById('find-guide');
  const clear = document.getElementById('clear-search');
  const status = document.getElementById('search-status');
  const matches = document.getElementById('matches');
  const topics = document.querySelectorAll('.jump, .sec');
  const normalize = text => text.toLowerCase().normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ')
    .replace(/postgresql/g, 'postgres').trim();
  // A note name or abbreviation like D or AI should match a whole word.
  const contains = (text, word) => word.length <= 2 ? text.split(' ').includes(word) : text.includes(word);

  function link(href, text) {
    const a = document.createElement('a');
    a.href = href;
    a.textContent = text;
    return a;
  }

  function start(catalog) {
    const guides = [...document.querySelectorAll('.entry')].map(card => {
      const title = card.querySelector('h2').textContent.replace(/ by the Numbers.*/i, '');
      const slug = card.pathname.split('/').filter(Boolean).pop();
      const topic = card.closest('.sec').querySelector('.sh').textContent;
      const name = normalize([title, slug, topic].join(' '));
      const summary = card.querySelector('p').textContent;
      const text = normalize([name, card.querySelector('.tag').textContent, summary].join(' '));
      const experiments = Object.entries(catalog[slug]).map(([hash, label]) =>
        ({ hash, label, text: normalize(label) }));
      return { title, name, summary, text, href: card.href, experiments };
    });

    function update() {
      const query = normalize(input.value);
      clear.hidden = !input.value;
      matches.hidden = !query;
      topics.forEach(el => { el.hidden = !!query; });
      matches.replaceChildren();
      status.textContent = '';
      if (!query) return;

      const words = query.split(' ');
      let count = 0;
      for (const guide of guides) {
        const terms = words.filter(word => !contains(guide.name, word));
        const hits = guide.experiments.filter(item => terms.every(word => contains(item.text, word)));
        if (!hits.length && !words.every(word => contains(guide.text, word))) continue;
        const result = document.createElement('article');
        const heading = document.createElement('h2');
        heading.append(link(guide.href, guide.title));
        result.append(heading);
        if (hits.length) {
          const list = document.createElement('ul');
          for (const { hash, label } of hits) {
            const item = document.createElement('li');
            item.append(link(guide.href + hash, label));
            list.append(item);
          }
          result.append(list);
        } else {
          const description = document.createElement('p');
          description.textContent = guide.summary;
          result.append(description);
        }
        matches.append(result);
        count++;
      }
      status.textContent = count ? count + (count === 1 ? ' guide' : ' guides')
        : 'No matches. Try a shorter phrase or clear the search to browse all guides.';
    }

    function reset() {
      input.value = '';
      update();
      input.focus();
    }
    clear.addEventListener('click', reset);
    input.addEventListener('input', update);
    input.addEventListener('keydown', event => {
      if (event.key === 'Escape' && input.value) reset();
    });
    window.addEventListener('pageshow', update);
    finder.hidden = false;
    update();
  }

  fetch('experiments.json').then(response => response.json()).then(start).catch(() => {
    // All guide cards and topic links remain usable without the search enhancement.
    finder.hidden = true;
    topics.forEach(el => { el.hidden = false; });
  });
})();
