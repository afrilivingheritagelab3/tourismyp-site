// Mobile menu
const menuBtn = document.querySelector('.menu-btn');
const nav = document.querySelector('.nav');
if (menuBtn && nav) menuBtn.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  menuBtn.setAttribute('aria-expanded', open);
});

// Scroll reveal
const io = 'IntersectionObserver' in window ? new IntersectionObserver((es) => {
  es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
}, { threshold: .12 }) : null;
document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));

// Sensitive media reveal
document.addEventListener('click', (e) => {
  const b = e.target.closest('.sensitive button');
  if (b) { e.preventDefault(); e.stopPropagation(); b.parentElement.classList.add('revealed'); }
}, true);

// Lightbox (works for static images and gallery tiles added later)
const lb = document.createElement('div');
lb.className = 'lb';
lb.innerHTML = '<button class="x" aria-label="Close">×</button><button class="prev" aria-label="Previous">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="next" aria-label="Next">›</button>';
document.body.appendChild(lb);
let list = [], idx = 0;
function show(i) {
  idx = (i + list.length) % list.length;
  const el = list[idx];
  lb.querySelector('img').src = el.dataset.full || el.currentSrc || el.src;
  lb.querySelector('img').alt = el.alt || '';
  lb.querySelector('figcaption').textContent = el.dataset.caption || el.alt || '';
}
document.addEventListener('click', (e) => {
  const img = e.target.closest('img[data-lightbox]');
  if (!img) return;
  const s = img.closest('.sensitive');
  if (s && !s.classList.contains('revealed')) return;
  list = [...document.querySelectorAll('img[data-lightbox]')].filter(i => i.offsetParent !== null && !(i.closest('.sensitive') && !i.closest('.sensitive').classList.contains('revealed')));
  show(list.indexOf(img)); lb.classList.add('open'); document.body.style.overflow = 'hidden';
});
function close() { lb.classList.remove('open'); document.body.style.overflow = ''; }
lb.querySelector('.x').onclick = close;
lb.querySelector('.prev').onclick = () => show(idx - 1);
lb.querySelector('.next').onclick = () => show(idx + 1);
lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
document.addEventListener('keydown', (e) => {
  if (!lb.classList.contains('open')) return;
  if (e.key === 'Escape') close();
  if (e.key === 'ArrowLeft') show(idx - 1);
  if (e.key === 'ArrowRight') show(idx + 1);
});
