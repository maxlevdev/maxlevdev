(() => {
  const search = document.querySelector('#search');
  const chapters = [...document.querySelectorAll('.searchable')];
  const links = [...document.querySelectorAll('.toc-link')];
  const sidebar = document.querySelector('#sidebar');
  const toggle = document.querySelector('#menuToggle');
  const closeButton = document.querySelector('#drawerClose');
  const backdrop = document.querySelector('#drawerBackdrop');
  const normalize = value => value.toLocaleLowerCase('ko').normalize('NFKC');
  let returnFocus = null;

  const openDrawer = () => {
    if (sidebar.classList.contains('is-open')) return;
    returnFocus = document.activeElement;
    sidebar.inert = false;
    sidebar.setAttribute('aria-hidden', 'false');
    sidebar.classList.add('is-open');
    backdrop.hidden = false;
    requestAnimationFrame(() => backdrop.classList.add('is-visible'));
    toggle.setAttribute('aria-expanded', 'true');
    toggle.setAttribute('aria-label', '목차 닫기');
    document.body.classList.add('drawer-open');
    closeButton.focus();
  };

  const closeDrawer = ({restoreFocus = true} = {}) => {
    if (!sidebar.classList.contains('is-open')) return;
    sidebar.classList.remove('is-open');
    backdrop.classList.remove('is-visible');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', '목차 열기');
    document.body.classList.remove('drawer-open');
    sidebar.setAttribute('aria-hidden', 'true');
    sidebar.inert = true;
    window.setTimeout(() => { backdrop.hidden = true; }, 280);
    if (restoreFocus) toggle.focus();
    else if (returnFocus && returnFocus.focus) returnFocus.focus();
  };

  toggle.addEventListener('click', () => {
    sidebar.classList.contains('is-open') ? closeDrawer() : openDrawer();
  });
  closeButton.addEventListener('click', () => closeDrawer());
  backdrop.addEventListener('click', () => closeDrawer());
  links.forEach(link => link.addEventListener('click', () => closeDrawer({restoreFocus:false})));

  search.addEventListener('input', () => {
    const query = normalize(search.value.trim());
    chapters.forEach(chapter => {
      chapter.hidden = Boolean(query) && !normalize(chapter.innerText).includes(query);
    });
    links.forEach(link => {
      const target = document.querySelector(link.getAttribute('href'));
      link.hidden = Boolean(query) && (!target || target.hidden);
    });
  });
  search.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      search.value = '';
      search.dispatchEvent(new Event('input'));
      search.blur();
    }
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && sidebar.classList.contains('is-open')) {
      closeDrawer();
      return;
    }
    if (event.key === '/' && !['INPUT','TEXTAREA'].includes(document.activeElement.tagName)) {
      event.preventDefault();
      if (!sidebar.classList.contains('is-open')) openDrawer();
      search.focus();
    }
    if (event.key === 'Tab' && sidebar.classList.contains('is-open')) {
      const focusable = [...sidebar.querySelectorAll('button:not([disabled]), input:not([disabled]), a[href]:not([hidden])')];
      if (!focusable.length) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });

  const sections = [...document.querySelectorAll('.chapter[id], #start')];
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          links.forEach(link => link.classList.toggle('active', link.hash === '#' + entry.target.id));
        }
      });
    }, {rootMargin:'-18% 0px -72% 0px'});
    sections.forEach(section => observer.observe(section));
  }
})();
