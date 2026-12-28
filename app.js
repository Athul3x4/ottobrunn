(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = { get(k) { try { return localStorage.getItem(k) } catch { return null } }, set(k, v) { try { localStorage.setItem(k, v) } catch {} } };

  // A link to one card, such as /directory/#stores, opens that card.
  function openCard() {
    const el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!el || el.tagName !== 'DETAILS') return;
    el.open = true;
    requestAnimationFrame(() => el.scrollIntoView({ block: 'start' }));
  }
  addEventListener('hashchange', openCard);
  // Tapping a link to the card already in the address bar should still open it.
  document.addEventListener('click', ev => { const a = ev.target.closest('a[href^="#"]'); if (a && a.hash === location.hash) openCard() });
  openCard();

  // Dated notices disappear once they are over.
  const today = new Date().toLocaleDateString('sv');
  $$('.news li').forEach(li => { li.hidden = li.dataset.until < today });
  if ($('#soon')) $('#soon').hidden = $$('.news li').every(li => li.hidden);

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

  const boxes = $$('.check input'); if (!boxes.length) return;
  let ticked = []; try { ticked = JSON.parse(store.get('ottobrunn-checklist')) || [] } catch {}
  const count = () => { $('#done').textContent = boxes.filter(b => b.checked).length + ' of ' + boxes.length + ' done' };
  boxes.forEach(b => { b.checked = ticked.includes(b.dataset.k); b.onchange = () => { store.set('ottobrunn-checklist', JSON.stringify(boxes.filter(x => x.checked).map(x => x.dataset.k))); count() } });
  count();
})();
