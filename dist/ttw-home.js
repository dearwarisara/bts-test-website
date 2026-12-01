(() => {
  const section = document.querySelector('body.ttw-home .c-business');
  if (!section) return;
  const tabs = [...section.querySelectorAll('.c-business-tab')];
  const photo = section.querySelector('.c-business-photo');
  const image = photo?.querySelector('img');
  const caption = photo?.querySelector('.c-business-caption');
  const pager = section.querySelector('.c-business-pager > span');
  const motion = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  let current = 0;
  const labels = {
    th: [
      ['เมืองที่เชื่อมถึงกัน', 'คือเมืองที่ไปต่อได้'],
      ['สื่อที่เข้าถึงผู้คน', 'ในทุกการเดินทาง'],
      ['ความร่วมมือใหม่', 'เพื่อการเติบโตระยะยาว'],
    ],
    en: [
      ['A connected city', 'keeps moving forward'],
      ['Media that reaches people', 'along every journey'],
      ['New partnerships', 'for long-term growth'],
    ],
  };
  const names = ['MOBILITY', 'MARKETING', 'PARTNERSHIPS'];
  const lang = document.documentElement.lang === 'en' ? 'en' : 'th';
  const siteBase = location.pathname.match(/^(.*?)\/(?:th|en)\/home\/?$/)?.[1] || '';

  function select(index) {
    current = (index + tabs.length) % tabs.length;
    tabs.forEach((tab, i) => {
      const on = i === current;
      tab.classList.toggle('c-active', on);
      tab.setAttribute('aria-pressed', String(on));
    });
    const tab = tabs[current];
    if (photo) {
      photo.href = siteBase + tab.dataset.href;
      photo.setAttribute('aria-label', tab.dataset.business.toUpperCase());
    }
    if (image) {
      image.src = siteBase + tab.dataset.image;
      image.alt = tab.querySelector('strong')?.textContent || '';
      image.classList.remove('is-changing');
      if (motion) { void image.offsetWidth; image.classList.add('is-changing'); }
    }
    if (caption) {
      caption.querySelector('span').textContent = `${tab.dataset.business.toUpperCase()} / ${names[current]}`;
      caption.querySelector('strong').innerHTML = labels[lang][current].join('<br>');
    }
    if (pager) pager.innerHTML = `0${current + 1} <i>—</i> 0${tabs.length}`;
  }
  tabs.forEach((tab, i) => tab.addEventListener('click', () => select(i)));
  section.querySelectorAll('[data-step]').forEach(button =>
    button.addEventListener('click', () => select(current + Number(button.dataset.step))));
})();
