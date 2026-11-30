(() => {
  const toggle = document.querySelector('.language-toggle');
  const translatable = document.querySelectorAll('[data-ko][data-en]');
  let language = 'ko';
  const applyLanguage = (next) => {
    language = next;
    document.documentElement.lang = language;
    translatable.forEach((element) => {
      element.innerHTML = element.dataset[language];
    });
    toggle.setAttribute('aria-pressed', String(language === 'en'));
    toggle.setAttribute('aria-label', language === 'ko' ? 'Switch language to English' : '한국어로 전환');
  };
  toggle.addEventListener('click', () => applyLanguage(language === 'ko' ? 'en' : 'ko'));
  document.getElementById('year').textContent = new Date().getFullYear();
})();
