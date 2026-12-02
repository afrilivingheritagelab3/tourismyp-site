const grid = document.getElementById('gallery');
const bar = document.querySelector('.filters');
let items = [], active = 'All', sig = '';

const esc = (s) => String(s || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

async function load() {
  const [builtin, live] = await Promise.all([
    fetch('/gallery.json').then((r) => r.json()).catch(() => []),
    fetch('/api/gallery').then((r) => (r.ok ? r.json() : [])).catch(() => []),
  ]);
  const next = [...live, ...builtin];
  const nextSig = next.map((i) => i.id + (i.caption || '') + i.category + !!i.sensitive).join('|');
  if (nextSig === sig) return;
  sig = nextSig; items = next; render();
}

function render() {
  const cats = ['All', ...new Set(items.map((i) => i.category))];
  if (!cats.includes(active)) active = 'All';
  bar.innerHTML = cats.map((c) => `<button type="button" aria-pressed="${c === active}" data-c="${esc(c)}">${esc(c)}${c === 'All' ? ` (${items.length})` : ''}</button>`).join('');
  const shown = items.filter((i) => active === 'All' || i.category === active);
  if (!shown.length) { grid.innerHTML = '<div class="empty">No photos here yet. Check back soon.</div>'; return; }
  const week = Date.now() - 7 * 864e5;
  grid.innerHTML = shown.map((i) => {
    const badge = !i.builtin && i.createdAt > week ? '<span class="new">NEW</span>' : '';
    const cap = `<figcaption><span class="cat">${esc(i.category)}</span>${esc(i.caption)}</figcaption>`;
    if (i.type === 'video') {
      return `<figure class="tile">${badge}<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/${esc(i.youtube)}" title="${esc(i.caption || 'Video')}" loading="lazy" allowfullscreen></iframe></div>${cap}</figure>`;
    }
    const im = `<img src="${esc(i.src)}" alt="${esc(i.caption || i.category)}" data-lightbox data-caption="${esc(i.caption)}" loading="lazy" decoding="async">`;
    return `<figure class="tile">${badge}${i.sensitive ? `<div class="sensitive">${im}<button type="button">Show photo</button></div>` : im}${cap}</figure>`;
  }).join('');
}

bar.addEventListener('click', (e) => {
  const b = e.target.closest('button[data-c]');
  if (b) { active = b.dataset.c; render(); }
});

load();
setInterval(load, 30000);               // picks up dashboard uploads without a refresh
document.addEventListener('visibilitychange', () => { if (!document.hidden) load(); });
