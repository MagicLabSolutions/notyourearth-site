    (() => {
      const tabs = [...document.querySelectorAll('[role=tab]')];
      const pick = (tab, focus) => {
        tabs.forEach(t => { const on = t === tab; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; document.getElementById(t.getAttribute('aria-controls')).classList.toggle('on', on); });
        if (focus) tab.focus();
      };
      tabs.forEach((t, i) => {
        t.addEventListener('click', () => pick(t));
        t.addEventListener('keydown', e => {
          const go = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
          if (go === undefined) return;
          e.preventDefault(); pick(tabs[(go + tabs.length) % tabs.length], true);
        });
      });
      const film = document.querySelector('.player video'), play = document.querySelector('.player button');
      const start = () => { play.hidden = true; film.play(); film.focus({ preventScroll: true }); };
      play.addEventListener('click', start);
      film.addEventListener('ended', () => { play.hidden = false; if (document.fullscreenElement) document.exitFullscreen(); });
      const seen = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); } }), { threshold: .15 });
      document.querySelectorAll('.reveal').forEach(el => seen.observe(el));
    })();
