document.addEventListener('DOMContentLoaded', () => {
  const section = document.querySelector('.business-glam');
  if (!section || !('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  section.classList.add('has-motion');
  const observer = new IntersectionObserver((entries) => {
    if (!entries[0].isIntersecting) return;
    section.classList.add('is-visible');
    observer.disconnect();
  }, { threshold: 0.12 });
  observer.observe(section);
});
