import '@fontsource-variable/bodoni-moda';
import '@fontsource-variable/manrope';
import './style.css';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

const root = document.documentElement;
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- Animações ---------- */
function animate() {
  if (reduce) {
    // Movimento reduzido: só esmaecimento, sem nada se deslocar
    gsap.registerPlugin(ScrollTrigger);
    gsap.fromTo('[data-hero], [data-hero-photo]', { opacity: 0 }, { opacity: 1, duration: 0.8, stagger: 0.12, ease: 'power1.out' });
    ScrollTrigger.batch('.reveal', {
      start: 'top 90%',
      once: true,
      onEnter: (els) => gsap.fromTo(els, { opacity: 0 }, { opacity: 1, duration: 0.7, stagger: 0.08, ease: 'power1.out' }),
    });
    return;
  }
  gsap.registerPlugin(ScrollTrigger);

  // Título: cada palavra sobe de dentro de uma máscara (o momento marcante da página)
  const h1 = document.querySelector('h1[data-hero]');
  const words = h1.textContent.trim().split(/\s+/);
  h1.setAttribute('aria-label', h1.textContent.trim());
  h1.innerHTML = words.map((w) => `<span class="w" aria-hidden="true"><span class="w__i">${w}</span></span>`).join(' ');
  gsap.set(h1, { opacity: 1 });

  const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
  tl.fromTo('.hero .eyebrow', { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.6 })
    .fromTo('h1 .w__i', { yPercent: 110 }, { yPercent: 0, duration: 0.9, stagger: 0.045 }, 0.1)
    .fromTo('.hero [data-hero]:not(h1):not(.eyebrow)', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.7, stagger: 0.1 }, 0.55)
    .fromTo('[data-hero-photo]',
      { opacity: 0, clipPath: 'inset(18% 0% 0% 0% round 14px)' },
      { opacity: 1, clipPath: 'inset(0% 0% 0% 0% round 14px)', duration: 1.1, ease: 'power3.inOut', clearProps: 'clipPath' }, 0.25)
    .fromTo('[data-hero-photo] img', { scale: 1.12 }, { scale: 1, duration: 1.4, ease: 'power2.out' }, 0.25);

  // Fotos dos procedimentos: abrem de baixo para cima ao entrar na tela
  gsap.utils.toArray('.proc .ba').forEach((el) => {
    const img = el.querySelector('img');
    const st = { trigger: el, start: 'top 85%', once: true };
    gsap.fromTo(el, { clipPath: 'inset(14% 0% 0% 0% round 14px)' },
      { clipPath: 'inset(0% 0% 0% 0% round 14px)', duration: 1, ease: 'power3.inOut', clearProps: 'clipPath', scrollTrigger: st });
    gsap.fromTo(img, { scale: 1.1 }, { scale: 1, duration: 1.3, ease: 'power2.out', scrollTrigger: st });
  });

  // Revelações suaves ao rolar, em sequência quando vários entram juntos
  ScrollTrigger.batch('.reveal', {
    start: 'top 88%',
    once: true,
    onEnter: (els) => gsap.fromTo(els, { opacity: 0, y: 28 }, { opacity: 1, y: 0, duration: 0.7, ease: 'power2.out', stagger: 0.1 }),
  });
}

/* ---------- Menu ---------- */
const menuBtn = document.querySelector('.menu-btn');
const nav = document.getElementById('menu');
menuBtn?.addEventListener('click', () => {
  const open = nav.classList.toggle('is-open');
  menuBtn.setAttribute('aria-expanded', String(open));
  menuBtn.querySelector('.sr').textContent = open ? 'Fechar menu' : 'Abrir menu';
});
nav?.addEventListener('click', (e) => {
  if (e.target.closest('a')) {
    nav.classList.remove('is-open');
    menuBtn.setAttribute('aria-expanded', 'false');
  }
});

/* ---------- Topo e barra de WhatsApp ---------- */
const topbar = document.querySelector('.topbar');
const waBar = document.querySelector('.wa-bar');
const contato = document.getElementById('contato');
const footer = document.querySelector('.footer');
let inView = new Set();
const io = new IntersectionObserver((entries) => {
  entries.forEach((en) => (en.isIntersecting ? inView.add(en.target) : inView.delete(en.target)));
  waBar.classList.toggle('is-hidden', inView.size > 0);
}, { threshold: 0.15 });
[contato, footer].forEach((el) => el && io.observe(el));
const onScroll = () => topbar.classList.toggle('is-scrolled', window.scrollY > 8);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

/* ---------- Cookies (escolha guardada com segurança) ---------- */
const KEY = 'jm-consent';
const store = {
  get() { try { return localStorage.getItem(KEY); } catch { return null; } },
  set(v) { try { localStorage.setItem(KEY, v); } catch { /* segue sem guardar */ } },
};
const banner = document.getElementById('cookie');
const showBanner = () => { banner.hidden = false; };
const hideBanner = () => { banner.hidden = true; };

const MAP_SRC = 'https://www.google.com/maps?q=R.+Nossa+Sra.+da+Concei%C3%A7%C3%A3o,+189+-+Pilar,+Duque+de+Caxias+-+RJ,+25233-070&output=embed';
function loadMap() {
  const box = document.getElementById('mapa');
  if (!box || box.querySelector('iframe')) return;
  const f = document.createElement('iframe');
  f.src = MAP_SRC;
  f.title = 'Mapa da Jéssica Moraes Estética Avançada no Pilar, Duque de Caxias';
  f.loading = 'lazy';
  f.referrerPolicy = 'no-referrer-when-downgrade';
  box.replaceChildren(f);
}

document.querySelectorAll('[data-consent]').forEach((b) => b.addEventListener('click', () => {
  const v = b.dataset.consent;
  store.set(v);
  hideBanner();
  if (v === 'todos') loadMap();
}));
document.querySelector('[data-cookie-prefs]')?.addEventListener('click', showBanner);
document.querySelector('[data-load-map]')?.addEventListener('click', loadMap);

const consent = store.get();
if (!consent) showBanner();
else if (consent === 'todos') loadMap();

/* ---------- Modais legais ---------- */
document.querySelectorAll('[data-open]').forEach((b) => b.addEventListener('click', () => {
  const d = document.getElementById(b.dataset.open);
  if (d?.showModal) d.showModal();
}));
document.querySelectorAll('dialog').forEach((d) => {
  d.querySelector('[data-close]')?.addEventListener('click', () => d.close());
  d.addEventListener('click', (e) => { if (e.target === d) d.close(); });
});

document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

animate();
root.classList.add('ready');
