(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const glass = $('.glass');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const setGlass = (level, hue) => {
    glass.style.setProperty('--level', level);
    if (hue != null) glass.style.setProperty('--hue', hue);
  };

  const form = $('#wine-form');
  if (form) {
    const el = id => form.elements[id];
    const update = () => {
      const a = parseFloat(el('alcohol').value), ph = parseFloat(el('pH').value);
      if (isNaN(a) || isNaN(ph)) return;
      setGlass(clamp(0.3 + 0.5 * (a - 8.4) / 6.6, 0.2, 0.9), clamp(350 - (ph - 2.7) / 1.3 * 30, 315, 355));
    };
    const ranges = [...form.querySelectorAll('input[type=range]')];
    ranges.forEach(r => {
      const n = el(r.dataset.for);
      const paint = () => r.style.setProperty('--p', clamp((r.value - r.min) / (r.max - r.min) * 100, 0, 100) + '%');
      r.addEventListener('input', () => { n.value = r.value; paint(); update(); });
      n.addEventListener('input', () => { if (n.value !== '') { r.value = n.value; paint(); } update(); });
      r._paint = paint; paint();
    });

    const presets = {
      typical: [8.3, 0.53, 0.27, 2.5, 0.087, 16, 46, 0.9967, 3.31, 0.66, 10.4],
      crisp:   [6.8, 0.45, 0.10, 2.0, 0.075, 25, 80, 0.9955, 3.40, 0.58, 10.0],
      bold:    [9.5, 0.35, 0.45, 2.6, 0.075, 12, 35, 0.9965, 3.20, 0.85, 12.2]
    };
    document.querySelectorAll('.preset').forEach(b => b.addEventListener('click', () => {
      presets[b.dataset.preset].forEach((v, i) => {
        const r = ranges[i]; r.value = v; el(r.dataset.for).value = v; r._paint();
      });
      update();
    }));

    form.addEventListener('submit', e => {
      if (form.dataset.go || reduce) return;
      e.preventDefault();
      if (!form.reportValidity()) return;
      form.dataset.go = 1;
      glass.classList.add('swirl');
      const btn = $('.cta', form);
      btn.textContent = 'Tasting…'; btn.disabled = true;
      setTimeout(() => form.submit(), 1000);
    });

    requestAnimationFrame(() => requestAnimationFrame(update)); // fill the glass once on load
  }

  const res = $('#result');
  if (res) {
    const m = (res.dataset.raw || '').match(/-?\d+(\.\d+)?/);
    const scoreEl = $('#score');
    if (!m) { scoreEl.textContent = '–'; $('#verdict').textContent = 'No score returned'; return; }
    const s = clamp(parseFloat(m[0]), 0, 10);
    const tiers = [
      [7, 'Excellent', 'Rare territory. This chemistry matches the best bottles in the dataset.'],
      [6, 'Good', 'A solid wine. Most tasters would be happy to pour this one.'],
      [5, 'Average', 'Drinkable, but nothing stands out. Small tweaks could lift it.'],
      [0, 'Below average', 'Something in the balance is off. Check acidity and sulphates first.']
    ];
    const [, name, blurb] = tiers.find(t => s >= t[0]);
    $('#verdict').textContent = name; $('#blurb').textContent = blurb;
    setTimeout(() => { setGlass(clamp(s / 10, 0.15, 0.92), 350 - s * 3); $('#marker').style.left = s * 10 + '%'; }, 150);
    if (reduce) { scoreEl.textContent = s.toFixed(1); return; }
    const t0 = performance.now();
    const tick = t => {
      const p = clamp((t - t0) / 1300, 0, 1);
      scoreEl.textContent = (s * (1 - Math.pow(1 - p, 3))).toFixed(1);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
})();
