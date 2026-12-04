(() => {
  const toggle = document.querySelector('.language-toggle');
  const translatable = [...document.querySelectorAll('[data-ko][data-en]')];
  const root = document.documentElement;
  const body = document.body;
  const year = document.getElementById('year');

  let language = 'ko';

  const applyLanguage = (nextLanguage) => {
    language = nextLanguage === 'en' ? 'en' : 'ko';
    root.lang = language;
    root.dataset.language = language;
    body.classList.toggle('lang-en', language === 'en');
    body.classList.toggle('lang-ko', language === 'ko');

    for (const element of translatable) {
      const translated = element.dataset[language];
      if (typeof translated === 'string') {
        // Translation strings are authored in this static page and may contain
        // deliberate <br> and <em> markup for editorial line breaks.
        element.innerHTML = translated;
      }
    }

    if (toggle) {
      const isEnglish = language === 'en';
      toggle.setAttribute('aria-pressed', String(isEnglish));
      toggle.setAttribute(
        'aria-label',
        isEnglish ? 'Switch language to Korean' : 'Switch language to English'
      );
      toggle.title = isEnglish ? 'Switch to Korean' : 'Switch to English';
    }
  };

  if (toggle) {
    toggle.addEventListener('click', () => {
      applyLanguage(language === 'ko' ? 'en' : 'ko');
    });
  }

  if (year) {
    year.textContent = String(new Date().getFullYear());
  }

  applyLanguage('ko');
})();