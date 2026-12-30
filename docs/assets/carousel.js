// swiping is native scroll-snap; this only drives the arrows, keys and project titles
const t = document.querySelector('.track');
if (t) {
  const behavior = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
  const items = t.querySelectorAll('.ex'), n = items.length;
  const [p, q, c] = ['prev', 'next', 'index'].map(id => document.getElementById(id));
  const tabs = [...items].map(el => {
    const b = document.createElement('button');
    b.textContent = el.dataset.short;
    b.onclick = () => el.scrollIntoView({behavior, block: 'nearest', inline: 'start'});
    c.append(b);
    return b;
  });
  const at = () => Math.round(t.scrollLeft / (items[1].offsetLeft - items[0].offsetLeft));
  const show = () => { const i = at(); tabs.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); p.disabled = i === 0; q.disabled = i === n - 1; };
  const go = d => items[Math.max(0, Math.min(n - 1, at() + d))].scrollIntoView({behavior, block: 'nearest', inline: 'start'});
  p.onclick = () => go(-1); q.onclick = () => go(1); t.addEventListener('scroll', show); show();
  t.onkeydown = e => { const d = {ArrowLeft: -1, ArrowRight: 1}[e.key]; if (d) { e.preventDefault(); go(d); } };
}
