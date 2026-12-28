(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = { get(k) { try { return localStorage.getItem(k) } catch { return null } }, set(k, v) { try { localStorage.setItem(k, v) } catch {} } };
  const pages = $$('.page');
  // Links to the previous version of the site keep working.
  const old = { top: 'home', life: 'guide', india: 'associations' };

  function route(first) {
    let id = decodeURIComponent(location.hash.slice(1)) || 'home';
    if (id === 'main') return;
    id = old[id] || id;
    const el = document.getElementById(id) || $('#home');
    const page = el.closest('.page') || $('#home');
    pages.forEach(p => { p.hidden = p !== page });
    $$('[data-tab]').forEach(a => a.dataset.tab === page.id ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
    if (el !== page) {
      if (el.tagName === 'DETAILS') el.open = true;
      requestAnimationFrame(() => el.scrollIntoView({ block: 'start' }));
    } else if (!first || location.hash) scrollTo(0, 0);
    const h = $('h1', page);
    document.title = page.id === 'home' ? 'New in Ottobrunn? A community guide (unofficial)' : h.textContent + ' · Ottobrunn.in';
  }
  addEventListener('hashchange', () => route());
  // Tapping a link to the section already in the address bar should still open it.
  document.addEventListener('click', ev => { const a = ev.target.closest('a[href^="#"]'); if (a && a.hash === location.hash) route() });
  route(true);

  // Dated notices disappear once they are over.
  const today = new Date().toLocaleDateString('sv');
  $$('.news li').forEach(li => { li.hidden = li.dataset.until < today });
  $('#soon').hidden = $$('.news li').every(li => li.hidden);

  $('#theme').onclick = () => {
    const r = document.documentElement, dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme:dark)').matches;
    r.dataset.theme = dark ? 'light' : 'dark'; store.set('ottobrunn-theme', r.dataset.theme);
  };

  $$('.tools').forEach(t => {
    const b = $('button', t), all = $$('details', document.getElementById(t.dataset.for));
    const sync = () => { b.textContent = all.every(d => d.open) ? 'Collapse all' : 'Expand all' };
    b.onclick = () => { const o = !all.every(d => d.open); all.forEach(d => { d.open = o }); sync() };
    all.forEach(d => d.addEventListener('toggle', sync));
  });

  const norm = s => s.toLowerCase().replace(/ß/g, 'ss').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/strasse|str\./g, 'str');
  $$('.finder').forEach(f => {
    const page = document.getElementById(f.dataset.find), input = $('input', f), found = $('.found', page), none = $('.none', page);
    const items = $$('.tl-item', page).map(el => ({ el, d: $('details', el), head: norm($('.ttl', el).textContent), rows: $$('.row', el).map(r => ({ r, t: norm(r.textContent) })) }));
    input.oninput = () => {
      const q = norm(input.value.trim()); let n = 0;
      items.forEach(i => {
        const hit = q && i.head.includes(q); let m = 0;
        i.rows.forEach(({ r, t }) => { const ok = !q || hit || t.includes(q); r.hidden = !ok; if (ok) m++ });
        i.el.hidden = !m; i.d.open = !!q && m > 0; n += m;
      });
      none.hidden = n > 0; found.textContent = q ? n + (n === 1 ? ' result' : ' results') : '';
    };
  });

  const boxes = $$('.check input'); let ticked = []; try { ticked = JSON.parse(store.get('ottobrunn-checklist')) || [] } catch {}
  const count = () => { $('#done').textContent = boxes.filter(b => b.checked).length + ' of ' + boxes.length + ' done' };
  boxes.forEach(b => { b.checked = ticked.includes(b.dataset.k); b.onchange = () => { store.set('ottobrunn-checklist', JSON.stringify(boxes.filter(x => x.checked).map(x => x.dataset.k))); count() } });
  count();
})();
