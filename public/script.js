// ====================================================================
// Spring on Kubernetes — interactions
// ====================================================================

// Reveal on scroll
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('in');
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });

document.querySelectorAll('.lesson, .diagram, .kcard, .flow-step, .toc-item, .hero-grid, .section-head, .analogy, .callout, .code-wrap')
  .forEach(el => { el.classList.add('reveal'); io.observe(el); });

// Reading progress
const bar = document.getElementById('progressBar');
function updateProgress() {
  const h = document.documentElement;
  const scrolled = h.scrollTop / (h.scrollHeight - h.clientHeight);
  if (bar) bar.style.width = (scrolled * 100).toFixed(2) + '%';
}
window.addEventListener('scroll', updateProgress, { passive: true });
updateProgress();

// Smooth-scroll offset for fixed rail
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const id = a.getAttribute('href').slice(1);
    const target = document.getElementById(id);
    if (!target) return;
    e.preventDefault();
    const y = target.getBoundingClientRect().top + window.scrollY - 70;
    window.scrollTo({ top: y, behavior: 'smooth' });
  });
});

// Light hover-tilt for diagrams (subtle)
document.querySelectorAll('.diagram').forEach(d => {
  d.addEventListener('mousemove', (e) => {
    const r = d.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width  - 0.5;
    const y = (e.clientY - r.top)  / r.height - 0.5;
    d.style.transform = `perspective(900px) rotateX(${(-y*1.2).toFixed(2)}deg) rotateY(${(x*1.6).toFixed(2)}deg)`;
  });
  d.addEventListener('mouseleave', () => { d.style.transform = ''; });
});
