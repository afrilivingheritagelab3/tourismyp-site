const esc = (s) => String(s || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const slidesEl = document.querySelector('.hero .slides');
const dotsEl = document.querySelector('.hero .dots');
let slides = [], cur = 0, timer = null;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

function go(n) {
  if (!slides.length) return;
  slides[cur].classList.remove('active');
  cur = (n + slides.length) % slides.length;
  slides[cur].classList.add('active');
  [...dotsEl.children].forEach((d, i) => d.setAttribute('aria-current', i === cur));
}
function start() { stop(); if (!reduce && slides.length > 1) timer = setInterval(() => go(cur + 1), 5000); }
function stop() { clearInterval(timer); }
function build() {
  slides = [...slidesEl.querySelectorAll('.slide')];
  dotsEl.innerHTML = slides.map((_, i) => `<button type="button" aria-label="Slide ${i + 1}" aria-current="${i === cur}"></button>`).join('');
  dotsEl.querySelectorAll('button').forEach((b, i) => b.onclick = () => { go(i); start(); });
}
build(); start();
document.querySelector('.hero').addEventListener('mouseenter', stop);
document.querySelector('.hero').addEventListener('mouseleave', start);

// Live items from the dashboard
fetch('/api/gallery').then((r) => (r.ok ? r.json() : [])).catch(() => []).then((items) => {
  const photos = items.filter((i) => i.type === 'image' && !i.sensitive);
  // featured uploads go first in the slideshow
  photos.filter((i) => i.featured).slice(0, 8).reverse().forEach((i) => {
    const im = new Image(); im.className = 'bg slide'; im.alt = i.caption || i.category; im.src = i.src; im.decoding = 'async';
    slidesEl.prepend(im);
  });
  const first = slidesEl.querySelector('.slide.active'); // keep the current one showing
  build(); cur = slides.indexOf(first); if (cur < 0) cur = 0; start();

  const latest = photos.slice(0, 8);
  if (latest.length) {
    document.getElementById('latest').hidden = false;
    document.getElementById('latestGrid').innerHTML = latest.map((i) => `<img src="${esc(i.src)}" alt="${esc(i.caption || i.category)}" data-lightbox data-caption="${esc(i.caption)}" loading="lazy">`).join('');
  }
  const vids = items.filter((i) => i.type === 'video');
  if (vids.length) {
    document.getElementById('videoGrid').innerHTML = vids.map((v) => `<div class="v"><div class="vf"><iframe src="https://www.youtube-nocookie.com/embed/${esc(v.youtube)}" title="${esc(v.caption || 'Video')}" loading="lazy" allowfullscreen></iframe></div>${v.caption ? `<div class="vc">${esc(v.caption)}</div>` : ''}</div>`).join('');
  }
});
