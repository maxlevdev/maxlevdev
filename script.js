(() => {
  const toggle = document.querySelector('.language-toggle');
  const translatable = document.querySelectorAll('[data-ko][data-en]');
  const dialog = document.querySelector('.domain-dialog');
  const dialogContent = dialog.querySelector('.dialog-content');
  const closeButton = dialog.querySelector('.dialog-close');
  let language = 'ko';
  let activeDomain = null;

  const domains = {
    systems: {
      title: ['Systems Programming', '시스템 프로그래밍'],
      lead: ['Understanding how software maps to memory, instructions, and runtime behavior.', '소프트웨어가 메모리와 명령어, 실행 환경 위에서 어떻게 동작하는지 이해하고 구현하는 영역입니다.'],
      focus: [
        ['Memory and object lifetime', '메모리와 객체 수명'],
        ['Data structures and allocation strategies', '자료구조와 할당 전략'],
        ['Compilation, linking, and runtime layout', '컴파일·링크와 실행 파일 구조'],
        ['Interfaces between C, C++, and the operating system', 'C·C++와 운영체제 사이의 인터페이스']
      ],
      questions: ['When is an object created and destroyed?', 'What does an abstraction cost at runtime?', 'How do layout and allocation affect performance?'],
      concepts: ['RAII / ownership', 'Stack and heap', 'ABI / linker', 'Cache locality']
    },
    concurrency: {
      title: ['Concurrency & Execution', '동시성과 실행 모델'],
      lead: ['Studying how independent tasks coordinate while preserving correctness and predictable behavior.', '여러 실행 흐름이 동시에 진행될 때 데이터의 정확성과 실행의 예측 가능성을 어떻게 보장할지 다룹니다.'],
      focus: [
        ['Threads, tasks, and scheduling', '스레드·태스크와 스케줄링'],
        ['Atomic operations and memory ordering', '원자 연산과 메모리 순서'],
        ['Mutexes, condition variables, and coordination', '뮤텍스·조건 변수와 실행 조율'],
        ['Lock-free algorithms and progress guarantees', '락프리 알고리즘과 진행 보장']
      ],
      questions: ['Can two threads access this state safely?', 'Which ordering does the algorithm require?', 'Is progress guaranteed under contention?'],
      concepts: ['std::thread / jthread', 'std::atomic', 'Happens-before', 'CAS / ABA problem']
    },
    networking: {
      title: ['Networking & I/O', '네트워크와 입출력'],
      lead: ['Following data from an application through sockets and protocols to the operating system and back.', '애플리케이션의 데이터가 소켓과 프로토콜을 거쳐 운영체제와 네트워크로 전달되고 돌아오는 흐름을 살펴봅니다.'],
      focus: [
        ['TCP/IP layers and connection lifecycle', 'TCP/IP 계층과 연결 수명주기'],
        ['Socket APIs and non-blocking I/O', '소켓 API와 논블로킹 입출력'],
        ['Readiness-based event loops', '준비 상태 기반 이벤트 루프'],
        ['Buffering, backpressure, and partial writes', '버퍼링·백프레셔·부분 쓰기']
      ],
      questions: ['Can a read or write complete partially?', 'How should many connections share an event loop?', 'Where can queues grow without bounds?'],
      concepts: ['TCP state machine', 'select / poll / epoll', 'send / recv', 'Flow control']
    },
    numerical: {
      title: ['Numerical Modeling', '수치 모델링'],
      lead: ['Turning mathematical descriptions of physical systems into computations whose accuracy can be evaluated.', '물리 시스템을 수학적으로 표현하고, 이를 계산 가능한 모델로 바꾼 뒤 결과의 정확도를 평가합니다.'],
      focus: [
        ['Ordinary differential equations', '상미분방정식'],
        ['Numerical integration and time stepping', '수치 적분과 시간 전진'],
        ['Stability, convergence, and error', '안정성·수렴성·오차'],
        ['Simulation design and result validation', '시뮬레이션 설계와 결과 검증']
      ],
      questions: ['How does step size affect the result?', 'Does the numerical method remain stable?', 'How can the solution be checked independently?'],
      concepts: ['Euler method', 'Runge–Kutta 4 (RK4)', 'Truncation error', 'Convergence']
    }
  };

  const copy = {
    overview: ['Overview', '개요'],
    focus: ['Technical focus', '주요 탐구 범위'],
    questions: ['Engineering questions', '핵심적으로 살펴볼 질문'],
    concepts: ['Related concepts', '연결되는 핵심 개념'],
    note: ['These are study and implementation areas, not claims that every item is a completed production system.', '각 항목은 탐구 및 구현 범위를 설명하며, 모든 항목이 완성된 상용 시스템이라는 의미는 아닙니다.']
  };

  const applyLanguage = (next) => {
    language = next;
    document.documentElement.lang = language;
    translatable.forEach((element) => {
      element.innerHTML = element.dataset[language];
    });
    toggle.setAttribute('aria-pressed', String(language === 'en'));
    toggle.setAttribute('aria-label', language === 'ko' ? 'Switch language to English' : '한국어로 전환');
    closeButton.innerHTML = language === 'ko' ? '닫기 <span aria-hidden="true">×</span>' : 'Close <span aria-hidden="true">×</span>';
    if (activeDomain) renderDomain(activeDomain);
  };

  function renderDomain(key) {
    const item = domains[key];
    const lang = language === 'ko' ? 1 : 0;
    const list = (items) => items.map((entry) => `<li>${entry[lang] ?? entry}</li>`).join('');
    const title = item.title[lang];
    const lead = item.lead[lang];
    dialogContent.innerHTML = `
      <p class="dialog-number">0${Object.keys(domains).indexOf(key) + 1} / DOMAIN</p>
      <h2 id="domain-dialog-title">${title}</h2>
      <p class="dialog-lead">${lead}</p>
      <section class="dialog-section"><h3>${copy.overview[lang]}</h3><ul class="dialog-list">${list(item.focus)}</ul></section>
      <section class="dialog-section"><h3>${copy.questions[lang]}</h3><ul class="dialog-list question-list">${list(item.questions)}</ul></section>
      <section class="dialog-section"><h3>${copy.concepts[lang]}</h3><div class="dialog-tags">${item.concepts.map((tag) => `<span>${tag}</span>`).join('')}</div></section>
      <p class="dialog-note">${copy.note[lang]}</p>`;
  }

  document.querySelectorAll('.domain-row').forEach((row) => {
    const button = row.querySelector('.domain-open');
    button.addEventListener('click', () => {
      activeDomain = row.dataset.domain;
      renderDomain(activeDomain);
      dialog.showModal();
    });
  });
  closeButton.addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => { activeDomain = null; });
  toggle.addEventListener('click', () => applyLanguage(language === 'ko' ? 'en' : 'ko'));
  document.getElementById('year').textContent = new Date().getFullYear();
})();
