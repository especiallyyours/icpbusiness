/* ICP Business — services page behaviour. Data and icons are prepended by build.py */
{
  const DATA = window.SERVICE_DATA, ICONS = window.ICON_SVG;
  // render any <i data-lucide="name"> added at runtime from the bundled icon set
  const icons = () => document.querySelectorAll('i[data-lucide]').forEach(el => {
    const n = el.getAttribute('data-lucide'); if (!ICONS[n]) return;
    el.outerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-' + n + ' ' + (el.getAttribute('class') || '') + '" aria-hidden="true">' + ICONS[n] + '</svg>';
  });
  document.getElementById('yr').textContent = new Date().getFullYear();

  // ---- nav underline + mega menu
  const nav = document.getElementById('nav'), bar = document.getElementById('ubar');
  const links = [...nav.querySelectorAll('.navlink')];
  const put = el => { if (!el) { bar.style.opacity = 0; return; } bar.style.left = el.offsetLeft + 'px'; bar.style.width = el.offsetWidth + 'px'; bar.style.opacity = 1; };
  let current = null;
  links.forEach(l => l.addEventListener('mouseenter', () => put(l)));
  nav.addEventListener('mouseleave', () => put(megaOpen ? megaBtn : current));
  const mega = document.getElementById('mega'), megaBtn = document.getElementById('megaBtn'), chev = document.getElementById('megaChev');
  let megaOpen = false, closeT;
  const setMega = o => { megaOpen = o; mega.classList.toggle('open', o); megaBtn.setAttribute('aria-expanded', String(o)); document.getElementById('megaChev')?.style.setProperty('transform', o ? 'rotate(180deg)' : ''); if (!o) put(current); };
  const megaCard = document.getElementById('megaCard');
  const hoverable = matchMedia('(hover: hover) and (pointer: fine)');
  // mouse: hovering opens, a click never closes it under the pointer; keyboard/touch: click toggles
  megaBtn.addEventListener('click', e => setMega(hoverable.matches && e.detail > 0 ? true : !megaOpen));
  megaBtn.addEventListener('mouseenter', () => { clearTimeout(closeT); setMega(true); });
  // only the button and the visible panel keep it open, not the full-width strip around the panel
  [megaBtn, megaCard].forEach(el => el.addEventListener('mouseleave', () => { clearTimeout(closeT); closeT = setTimeout(() => setMega(false), 150); }));
  megaCard.addEventListener('mouseenter', () => clearTimeout(closeT));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { setMega(false); closeSheet(); } });
  // scroll spy
  // nav order: Home 0, Services 1, Projects 2, Testimonials 3, About Us 4
  const spy = [['services', 1], ['projects', 2], ['testimonials', 3]];
  const onScroll = () => {
    let c = links[0];  // Home until the first section reaches the header
    spy.forEach(([id, i]) => { const r = document.getElementById(id).getBoundingClientRect(); if (r.top < 200) c = links[i]; });
    if (document.getElementById('testimonials').getBoundingClientRect().bottom < 200) c = null;
    links.forEach(l => l.classList.toggle('on', l === c));
    current = c; if (!nav.matches(':hover') && !megaOpen) put(c);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // ---- bento: dark highlight follows the pointer
  const tiles = [...document.querySelectorAll('.tile')];
  const act = t => tiles.forEach(x => x.classList.toggle('on', x === t));
  const home = tiles[0]; act(home);
  const fine = matchMedia('(hover: hover) and (pointer: fine)');
  tiles.forEach(t => { t.addEventListener('mouseenter', () => { if (fine.matches) act(t); }); t.addEventListener('focus', () => act(t)); t.addEventListener('click', () => act(t)); });
  document.getElementById('bento').addEventListener('mouseleave', () => { if (fine.matches) act(home); });


  // ---- sheet
  const bg = document.getElementById('sheetBg'), sh = document.getElementById('sheet');
  let last = null;
  function openSheet(id) {
    const d = DATA[id]; if (!d) return;
    last = document.activeElement;
    document.getElementById('shCat').textContent = d.cat;
    document.getElementById('shTitle').textContent = d.title;
    document.getElementById('shSum').textContent = d.summary;
    document.getElementById('shPlat').textContent = d.platforms;
    document.getElementById('shDel').textContent = d.deliverables;
    document.getElementById('shIcon').innerHTML = '<i data-lucide="' + d.icon + '" class="h-5 w-5"></i>';
    const ul = document.getElementById('shScope'); ul.innerHTML = '';
    d.scope.forEach(([t, x]) => {
      if (t === '#') {  // group heading inside a larger service
        const h = document.createElement('li'); h.className = 'bg-slate-50 px-3.5 py-2 text-xs font-semibold uppercase tracking-wide text-slate-500';
        h.textContent = x; ul.appendChild(h); return;
      }
      const li = document.createElement('li'); li.className = 'flex gap-3 p-3.5';
      li.innerHTML = '<i data-lucide="circle-check" class="mt-0.5 h-4 w-4 shrink-0 text-emerald-500"></i><div><p class="text-sm font-medium"></p><p class="text-sm text-slate-500"></p></div>';
      li.querySelector('p').textContent = t; li.querySelectorAll('p')[1].textContent = x || '';
      ul.appendChild(li);
    });
    sh.dataset.svc = d.title;  // 'Ask about this service' pre-ticks it in the contact form
    icons(); setMega(false);
    bg.classList.add('open'); sh.classList.add('open'); document.body.style.overflow = 'hidden';
    document.getElementById('shClose').focus();
  }
  function closeSheet() { if (!sh.classList.contains('open')) return; bg.classList.remove('open'); sh.classList.remove('open'); document.body.style.overflow = ''; last?.focus({ preventScroll: true }); }
  document.addEventListener('click', e => { const o = e.target.closest('[data-sheet]'); if (o) { e.preventDefault(); openSheet(o.dataset.sheet); } });
  [bg, document.getElementById('shClose'), document.getElementById('shClose2')].forEach(el => el.addEventListener('click', closeSheet));


  // ---- contact form: two steps, posts straight to the Google Form
  {
    const L = window.LEAD_FORM, form = document.getElementById('lead');
    const steps = [...form.querySelectorAll('.lead-step')];
    const svc = () => [...form.querySelectorAll('input[name=services]')];
    let step = 1;
    const go = n => {
      step = n;
      steps.forEach(s => s.hidden = +s.dataset.step !== n);
      document.getElementById('leadHead').textContent = n === 1 ? 'About you' : 'Your project';
      document.getElementById('leadStep').textContent = 'Step ' + n + ' of 2';
      document.getElementById('leadBar').style.width = n === 1 ? '50%' : '100%';
      document.getElementById('leadBack').hidden = n === 1;
      document.getElementById('leadNote').hidden = n === 2;
      document.getElementById('leadNextTxt').textContent = n === 1 ? 'Next' : 'Send request';
    };
    const fieldsOk = box => {
      let ok = true;
      box.querySelectorAll('input[required],select[required],textarea[required]').forEach(el => {
        const bad = !el.value.trim() || !el.checkValidity();
        el.closest('.fld').classList.toggle('bad', bad); el.setAttribute('aria-invalid', String(bad));
        if (bad && ok) { el.focus(); ok = false; }
      });
      return ok;
    };
    form.addEventListener('input', e => { const f = e.target.closest('.fld'); if (f && e.target.checkValidity() && e.target.value.trim()) { f.classList.remove('bad'); e.target.removeAttribute('aria-invalid'); } });
    form.addEventListener('change', e => {
      if (e.target.name === 'services') document.getElementById('svcErr').classList.add('hidden');
      if (e.target.name === 'platform') document.getElementById('platOtherWrap').classList.toggle('hidden', e.target.value !== 'Other');
    });
    document.getElementById('leadBack').addEventListener('click', () => go(1));
    const params = () => {
      const fd = new FormData(form), p = new URLSearchParams(), F = L.f;
      ['name', 'email', 'company', 'url', 'phone', 'country', 'message'].forEach(k => p.append('entry.' + F[k], (fd.get(k) || '').trim()));
      fd.getAll('services').forEach(v => p.append('entry.' + F.services, v));
      const pl = fd.get('platform');
      if (pl === 'Other') { p.append('entry.' + F.platform, '__other_option__'); p.append('entry.' + F.platform + '.other_option_response', (fd.get('platform_other') || '').trim()); }
      else if (pl) p.append('entry.' + F.platform, pl);
      return p;
    };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (step === 1) { if (fieldsOk(steps[0])) { go(2); svc()[0].focus(); } return; }
      const none = !svc().some(c => c.checked);
      document.getElementById('svcErr').classList.toggle('hidden', !none);
      if (none) { svc()[0].focus(); return; }
      if (!fieldsOk(steps[1])) return;
      if (form.hp.value) return;  // a bot filled the hidden field
      const btn = document.getElementById('leadNext'); btn.disabled = true; document.getElementById('leadNextTxt').textContent = 'Sending…';
      const p = params(), base = 'https://docs.google.com/forms/d/e/' + L.id;
      try {
        // Google Forms sends no CORS headers, so the reply can't be read; a network error still throws
        await fetch(base + '/formResponse', { method: 'POST', mode: 'no-cors', body: p });
      } catch (err) {
        // blocked or offline: open the same answers in Google's own form, ready to submit
        window.open(base + '/viewform?usp=pp_url&' + p.toString(), '_blank', 'noopener');
      }
      const first = (form.name.value || '').trim().split(/\s+/)[0];
      document.getElementById('leadThanks').textContent = first ? 'Thanks, ' + first + '. Your request is in.' : 'Thanks, your request is in.';
      form.hidden = true; const done = document.getElementById('leadDone'); done.hidden = false; done.focus();
    });
    // 'Ask about this service' in a service panel: tick it here and bring the form into view
    document.getElementById('shCta').addEventListener('click', e => {
      e.preventDefault();
      const t = document.getElementById('sheet').dataset.svc;
      svc().forEach(c => { if (c.value === t) c.checked = true; });
      closeSheet();
      document.getElementById('contact').scrollIntoView({ behavior: 'smooth' });
      setTimeout(() => (step === 1 ? form.name : svc()[0]).focus({ preventScroll: true }), 600);
    });
  }

  // ---- stacked cards: earlier cards shrink and dim as the next one slides over
  const scards = [...document.querySelectorAll('.stack-card')];
  const ssteps = [...document.querySelectorAll('.stack-step')];
  const sbar = document.getElementById('stackBar');
  scards.forEach((c, i) => c.id = 'stack-' + i);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let stTick = false;
  function stackPaint() {
    stTick = false;
    let current = 0;
    scards.forEach((c, i) => {
      const r = c.getBoundingClientRect(), stickTop = parseFloat(c.style.top);
      if (r.top <= stickTop + Math.min(r.height * 0.5, innerHeight * 0.35)) current = i;
      const next = scards[i + 1];
      let cover = 0;
      if (next) { const nr = next.getBoundingClientRect(); cover = Math.min(1, Math.max(0, (r.bottom - nr.top) / r.height)); }
      const covered = scards.slice(i + 1).reduce((n, x) => n + (x.getBoundingClientRect().top <= parseFloat(x.style.top) + 2 ? 1 : 0), 0);
      const depth = Math.min(3, covered + (covered ? 0 : cover));
      c.style.transform = reduce.matches ? '' : 'scale(' + (1 - depth * 0.035) + ')';
      c.style.filter = depth > 0.05 ? 'brightness(' + (1 - depth * 0.04) + ')' : '';
    });
    ssteps.forEach((s, i) => s.classList.toggle('on', i === current));
    if (sbar) sbar.style.width = ((current + 1) / scards.length * 100) + '%';
  }
  addEventListener('scroll', () => { if (!stTick) { stTick = true; requestAnimationFrame(stackPaint); } }, { passive: true });
  addEventListener('resize', stackPaint); stackPaint();
  ssteps.forEach((s, i) => s.addEventListener('click', e => {
    e.preventDefault();
    // natural (unstuck) position of card i = stack top + heights of the cards before it + gaps
    const stack = document.getElementById('stack'), gap = 24;
    let off = 0; for (let k = 0; k < i; k++) off += scards[k].offsetHeight + gap;
    const y = stack.getBoundingClientRect().top + scrollY + off - parseFloat(scards[i].style.top) + 2;
    scrollTo({ top: y, behavior: reduce.matches ? 'auto' : 'smooth' });
  }));

  // ---- testimonials carousel
  const track = document.getElementById('track'), cards = [...track.children], dots = document.getElementById('dots');
  const perView = () => Math.max(1, Math.round(track.clientWidth / cards[0].offsetWidth));
  let pages = cards.length - perView() + 1;
  for (let i = 0; i < cards.length; i++) { const d = document.createElement('button'); d.className = 'h-2 rounded-full transition-all'; d.setAttribute('aria-label', 'Go to slide ' + (i + 1)); d.onclick = () => go(i); dots.appendChild(d); }
  let idx = 0;
  const paint = () => { pages = cards.length - perView() + 1; [...dots.children].forEach((d, i) => { d.style.display = i < pages ? '' : 'none'; d.style.width = i === idx ? '24px' : '8px'; d.style.background = i === idx ? '#2563eb' : '#cbd5e1'; }); };
  track.addEventListener('scroll', () => { const i = Math.round(track.scrollLeft / (cards[1].offsetLeft - cards[0].offsetLeft)); if (i !== idx && i < pages) { idx = i; paint(); } }, { passive: true });
  addEventListener('resize', paint);
  const go = i => { idx = (i + pages) % pages; track.scrollTo({ left: cards[idx].offsetLeft - track.offsetLeft, behavior: 'smooth' }); paint(); };
  document.getElementById('prev').onclick = () => go(idx - 1);
  document.getElementById('next').onclick = () => go(idx + 1);
  paint();

  // ---- mobile menu
  const mm = document.getElementById('mMenu'), mo = document.getElementById('mOpen');
  const setM = o => { mm.hidden = !o; mo.setAttribute('aria-expanded', String(o)); mo.innerHTML = '<i data-lucide="' + (o ? 'x' : 'menu') + '" class="h-5 w-5"></i>'; document.body.classList.toggle('lock', o); icons(); };
  mo.addEventListener('click', () => setM(mm.hidden));
  mm.addEventListener('click', e => { if (e.target.closest('a')) setM(false); });
  const sb = document.getElementById('mSvcBtn'), sv = document.getElementById('mSvc');
  sb.addEventListener('click', () => { const o = sv.classList.toggle('hidden') === false; sb.setAttribute('aria-expanded', String(o)); document.getElementById('mSvcChev').style.transform = o ? 'rotate(180deg)' : ''; });

}
