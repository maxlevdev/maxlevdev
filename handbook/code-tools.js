// Copy buttons and "CI-CHECKED" badges for handbook code cards.
(() => {
  const cards = document.querySelectorAll('.code-card');
  cards.forEach(card => {
    const head = card.querySelector('.code-head');
    const code = card.querySelector('pre code, pre');
    if (!head || !code) return;
    const tools = document.createElement('span');
    tools.className = 'code-tools';
    if (card.dataset.check) {
      const badge = document.createElement('span');
      badge.className = 'check-badge';
      badge.textContent = 'CI-CHECKED';
      badge.title = '이 예제는 GitHub Actions에서 컴파일하거나 어셈블해 확인합니다.';
      tools.append(badge);
    }
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-button';
    button.textContent = 'COPY';
    button.setAttribute('aria-label', '코드 복사');
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(code.innerText);
        button.textContent = 'COPIED';
      } catch {
        button.textContent = 'FAILED';
      }
      window.setTimeout(() => { button.textContent = 'COPY'; }, 1400);
    });
    tools.append(button);
    const last = head.lastElementChild;
    if (last) { last.classList.add('code-tag'); last.append(tools); } else head.append(tools);
  });
})();
