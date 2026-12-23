(function () {
  'use strict';
  const form = document.querySelector('[data-booking-form]');
  if (!form) return;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  const config = JSON.parse($('#pricing-config').textContent);
  const initialState = JSON.parse($('#booking-state').textContent);
  const estimateUrl = form.dataset.estimateUrl;
  const money = (n) => '$' + Math.round(Number(n) || 0).toLocaleString('en-US');
  const money2 = (n) => '$' + (Number(n) || 0).toFixed(2);
  let currentStep = 1;
  let latestQuote = null;
  let requestSeq = 0;
  let debounceTimer = null;

  const panelFor = (n) => $(`.wizard-panel[data-step="${n}"]`, form);
  const tabFor = (n) => $(`[data-step-tab="${n}"]`, form);
  const val = (name) => {
    const checked = $(`input[name="${name}"]:checked`, form);
    if (checked) return checked.value;
    const field = form.elements[name];
    if (!field) return '';
    if (field instanceof RadioNodeList) return field.value;
    return field.value || '';
  };

  // ---------- step navigation ----------
  function goToStep(n, opts = {}) {
    currentStep = Math.min(4, Math.max(1, Number(n)));
    $$('.wizard-panel', form).forEach((p) => p.classList.toggle('is-active', Number(p.dataset.step) === currentStep));
    $$('[data-step-tab]', form).forEach((t) => {
      const s = Number(t.dataset.stepTab);
      t.classList.toggle('is-active', s === currentStep);
      t.classList.toggle('is-done', s < currentStep);
      t.setAttribute('aria-selected', String(s === currentStep));
    });
    const bar = $('[data-wizard-progress]', form);
    if (bar) bar.style.width = `${((currentStep - 1) / 3) * 100}%`;
    if (opts.scroll !== false) {
      const top = $('.booking-steps-anchor') || form;
      const y = top.getBoundingClientRect().top + window.scrollY - 100;
      window.scrollTo({ top: Math.max(y, 0), behavior: opts.instant ? 'auto' : 'smooth' });
    }
  }

  function clearError(field) {
    const wrap = field.closest('.form-field, .terms-field');
    if (!wrap) return;
    wrap.classList.remove('has-error');
    $$('.field-error.js-error', wrap).forEach((e) => e.remove());
    field.removeAttribute('aria-invalid');
  }

  function setError(field, message) {
    if (!field) return;
    const wrap = field.closest('.form-field, .terms-field, .pill-options') || field.parentElement;
    const host = field.closest('.terms-field') || field.closest('.form-field') || wrap;
    $$('.field-error.js-error', host).forEach((e) => e.remove());
    host.classList.add('has-error');
    field.setAttribute('aria-invalid', 'true');
    const p = document.createElement('p');
    p.className = 'field-error js-error';
    p.textContent = message;
    host.appendChild(p);
    field.addEventListener('input', () => clearError(field), { once: true });
    field.addEventListener('change', () => clearError(field), { once: true });
  }

  function validateBasics(step) {
    let firstBad = null;
    if (step === 1) {
      if (!val('service')) {
        const f = $('input[name="service"]', form);
        setError(f, 'Pick the option that fits best — you can change it later.');
        firstBad = firstBad || f;
      }
    }
    if (step === 2) {
      ['pickup_zip', 'dropoff_zip'].forEach((name) => {
        const field = form.elements[name];
        if (!/^\d{5}$/.test((field.value || '').trim())) {
          setError(field, 'Enter a 5-digit ZIP code, like 78704.');
          firstBad = firstBad || field;
        }
      });
      const dateField = form.elements.move_date;
      const today = new Date(); today.setHours(0, 0, 0, 0);
      const picked = dateField.value ? new Date(dateField.value + 'T12:00:00') : null;
      if (!picked) { setError(dateField, 'Pick a date for your move.'); firstBad = firstBad || dateField; }
      else if (picked < today) { setError(dateField, 'That date has passed — choose today or later.'); firstBad = firstBad || dateField; }
      if (!val('arrival_window')) { firstBad = firstBad || $('input[name="arrival_window"]', form); }
    }
    if (step === 3) {
      const truck = val('truck');
      if (!truck || !config.trucks[truck]) {
        const f = $('input[name="truck"]', form);
        setError(f, 'Choose a truck size — not sure? Keep the suggested one.');
        firstBad = firstBad || f;
      } else {
        const helpers = Number(val('helpers') || 0);
        if (helpers > config.trucks[truck].max_helpers) {
          const f = form.elements.helpers;
          setError(f, `That truck can carry up to ${config.trucks[truck].max_helpers} helper(s). Reduce helpers or size up.`);
          firstBad = firstBad || f;
        }
      }
    }
    if (firstBad) { firstBad.focus({ preventScroll: false }); return false; }
    return true;
  }

  function validateContact() {
    let firstBad = null;
    const name = form.elements.customer_name;
    if (!name.value.trim() || name.value.trim().length < 2) { setError(name, 'Tell us who to ask for.'); firstBad = firstBad || name; }
    const email = form.elements.customer_email;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) { setError(email, 'Enter an email we can send your confirmation to.'); firstBad = firstBad || email; }
    const phone = form.elements.customer_phone;
    const digits = phone.value.replace(/\D/g, '');
    if (digits.length < 10 || digits.length > 11) { setError(phone, 'Enter a 10-digit phone number so your crew lead can text you.'); firstBad = firstBad || phone; }
    const terms = form.elements.terms;
    if (terms && !terms.checked) { setError(terms, "Please confirm you've read how the estimate works."); firstBad = firstBad || terms; }
    if (firstBad) { firstBad.focus(); return false; }
    return true;
  }

  // ---------- live estimate ----------
  const summaryStatus = $('[data-summary-status]');
  const placeholderHTML = '<p class="summary-placeholder">Enter your ZIP codes and a dispatcher-grade estimate appears right here. Every line, no surprises.</p>';

  function setStatus(text, tone) {
    if (!summaryStatus) return;
    summaryStatus.className = 'summary-live' + (tone ? ' is-' + tone : '');
    summaryStatus.innerHTML = `<span class="avail-dot"></span>${text}`;
  }

  function readState() {
    return {
      service: val('service'), pickup_zip: val('pickup_zip').trim(), dropoff_zip: val('dropoff_zip').trim(),
      truck: val('truck'), helpers: Number(val('helpers') || 0), stairs: Number(val('stairs') || 0),
      supplies: val('supplies') || 'none', move_date: val('move_date'), arrival_window: val('arrival_window'),
      pickup_address: val('pickup_address'), dropoff_address: val('dropoff_address'),
    };
  }

  function prettyDate(iso) {
    if (!iso) return 'Choose a date';
    const d = new Date(iso + 'T12:00:00');
    if (Number.isNaN(d.getTime())) return 'Choose a date';
    return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });
  }

  function windowLabel(value) {
    const input = $(`input[name="arrival_window"][value="${value}"]`, form);
    return input ? input.nextElementSibling.textContent.trim() : 'Choose a window';
  }

  function updateRoutePreview(q) {
    const s = readState();
    const pickup = $('[data-summary-pickup]'), dropoff = $('[data-summary-dropoff]'), distance = $('[data-summary-distance]');
    const svc = config.services[s.service];
    $('[data-summary-service]').textContent = svc ? svc.label : 'Choose a service';
    $('[data-summary-truck]').textContent = config.trucks[s.truck]?.label || '—';
    $('[data-summary-date]').textContent = prettyDate(s.move_date);
    $('[data-summary-window]').textContent = windowLabel(s.arrival_window);
    const crewParts = [];
    crewParts.push(s.helpers ? `${s.helpers} helper${s.helpers > 1 ? 's' : ''}` : 'Driver only');
    if (s.stairs) crewParts.push(`${s.stairs} stair flight${s.stairs > 1 ? 's' : ''}`);
    $('[data-summary-crew]').textContent = crewParts.join(' · ');
    const pickupHint = $('[data-zip-hint="pickup"]'), dropoffHint = $('[data-zip-hint="dropoff"]');
    if (q) {
      pickup.textContent = `${q.pickup.city}, ${q.pickup.state} ${q.pickup.zip}`;
      dropoff.textContent = `${q.dropoff.city}, ${q.dropoff.state} ${q.dropoff.zip}`;
      distance.textContent = `${q.distance_miles} miles · ${q.is_local ? 'Austin metro' : 'long-distance route'}`;
      if (pickupHint) pickupHint.textContent = `${q.pickup.city}, ${q.pickup.state}`;
      if (dropoffHint) dropoffHint.textContent = `${q.dropoff.city}, ${q.dropoff.state}`;
    } else {
      pickup.textContent = s.pickup_zip || 'Pickup ZIP';
      dropoff.textContent = s.dropoff_zip || 'Drop-off ZIP';
      distance.textContent = 'Add ZIPs for distance';
      if (pickupHint) pickupHint.textContent = '';
      if (dropoffHint) dropoffHint.textContent = '';
    }
  }

  function renderQuote(q) {
    latestQuote = q;
    updateRoutePreview(q);
    const box = $('[data-summary-breakdown]');
    const totalBox = $('[data-summary-total]');
    const rows = [];
    rows.push(`<div><span>Base · ${q.truck_label}</span><span>${money(q.base_amount)}</span></div>`);
    rows.push(`<div><span>Mileage · ${q.distance_miles} mi <small>(${q.included_miles} included)</small></span><span>${q.mileage_amount > 0 ? money(q.mileage_amount) : 'Included'}</span></div>`);
    if (q.helper_amount > 0) rows.push(`<div><span>Helpers · ${q.helpers} × ${q.labor_hours} hr</span><span>${money(q.helper_amount)}</span></div>`);
    if (q.stairs_amount > 0) rows.push(`<div><span>Stairs · ${q.stairs} flight${q.stairs > 1 ? 's' : ''}</span><span>${money(q.stairs_amount)}</span></div>`);
    if (q.supplies_amount > 0) rows.push(`<div><span>${q.supplies_label.split('—')[0].trim()}</span><span>${money(q.supplies_amount)}</span></div>`);
    if (!q.is_local) rows.push('<p class="summary-flag">Long-distance route: includes an extra crew day. Dispatch will call to confirm details and any tolls.</p>');
    box.innerHTML = rows.join('');
    totalBox.hidden = false;
    $('[data-summary-price]').textContent = money(q.total);
    $('[data-summary-deposit]').textContent = money(q.deposit);
    $('[data-summary-balance]').textContent = money(q.balance);
    const btn = $('[data-submit-booking]');
    if (btn) btn.innerHTML = `Confirm booking request · ${money(q.total)} <svg class="icon" aria-hidden="true"><use href="#i-arrow"/></svg>`;
    renderReview(q);
    setStatus(q.is_local ? 'Live estimate' : 'Long-distance quote', q.is_local ? 'ok' : 'flag');
  }

  function renderEmpty() {
    latestQuote = null;
    updateRoutePreview(null);
    const box = $('[data-summary-breakdown]');
    if (box) box.innerHTML = placeholderHTML;
    const totalBox = $('[data-summary-total]'); if (totalBox) totalBox.hidden = true;
    renderReview(null);
  }

  function renderReview(q) {
    const host = $('[data-review-lines]');
    if (!host) return;
    const s = readState();
    const svc = config.services[s.service], truck = config.trucks[s.truck];
    if (!q) {
      host.innerHTML = '<p>Add your route and extras above — your full summary appears here before you confirm.</p>';
      return;
    }
    host.innerHTML = `
      <div><span>Service</span><strong>${svc ? svc.label : '—'}</strong></div>
      <div><span>Route</span><strong>${q.pickup.city}, ${q.pickup.state} → ${q.dropoff.city}, ${q.dropoff.state} <em>(${q.distance_miles} mi)</em></strong></div>
      <div><span>When</span><strong>${prettyDate(s.move_date)} · ${windowLabel(s.arrival_window)}</strong></div>
      <div><span>Truck &amp; crew</span><strong>${truck ? truck.label : '—'} · ${s.helpers ? s.helpers + ' helper' + (s.helpers > 1 ? 's' : '') : 'driver only'}</strong></div>
      <div><span>Extras</span><strong>${s.stairs ? s.stairs + ' stair flight' + (s.stairs > 1 ? 's' : '') : 'No stairs'} · ${config.supplies[s.supplies]?.label || 'No supplies'}</strong></div>
      <div class="review-total"><span>All-in estimate</span><strong>${money(q.total)}</strong></div>`;
  }

  async function refreshQuote() {
    const s = readState();
    const seq = ++requestSeq;
    const ready = s.service && /^\d{5}$/.test(s.pickup_zip) && /^\d{5}$/.test(s.dropoff_zip);
    if (!s.service || !s.pickup_zip || !s.dropoff_zip) { renderEmpty(); setStatus('Awaiting route'); return { ok: false, incomplete: true }; }
    if (!ready) { updateRoutePreview(null); setStatus('Check ZIP codes', 'flag'); return { ok: false, incomplete: true }; }
    setStatus('Updating…');
    try {
      const res = await fetch(estimateUrl, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-CSRFToken': form.querySelector('[name=csrfmiddlewaretoken]').value },
        body: JSON.stringify({
          service: s.service, pickup_zip: s.pickup_zip, dropoff_zip: s.dropoff_zip, truck: s.truck,
          helpers: s.helpers, stairs: s.stairs, supplies: s.supplies,
        }),
      });
      const data = await res.json();
      if (seq !== requestSeq) return { ok: false, stale: true };
      if (!res.ok || !data.ok) {
        latestQuote = null;
        const box = $('[data-summary-breakdown]');
        if (box) box.innerHTML = `<p class="summary-placeholder summary-error">${data.error || 'We could not price that route yet. Check the ZIP codes and try again.'}</p>`;
        $('[data-summary-total]').hidden = true;
        setStatus('Check ZIP codes', 'flag');
        return { ok: false, error: data.error || 'We could not price that route yet.' };
      }
      renderQuote(data.quote);
      return { ok: true, quote: data.quote };
    } catch (err) {
      if (seq !== requestSeq) return { ok: false, stale: true };
      setStatus('Connection hiccup', 'flag');
      return { ok: false, error: 'We could not refresh your estimate. Check your connection and try again.' };
    }
  }

  function scheduleQuote(delay = 280) {
    window.clearTimeout(debounceTimer);
    debounceTimer = window.setTimeout(() => { refreshQuote(); }, delay);
  }

  function applyServiceDefaults(serviceKey, force) {
    const svc = config.services[serviceKey];
    if (!svc) return;
    const truckRadio = $(`input[name="truck"][value="${svc.default_truck}"]`, form);
    if (truckRadio && (force || !val('truck') || !config.trucks[val('truck')])) {
      truckRadio.checked = true;
      $$('.truck-choice', form).forEach((c) => c.classList.toggle('is-selected', c.dataset.truckCard === svc.default_truck));
    }
    if (force) {
      const helpers = form.elements.helpers;
      if (helpers) helpers.value = String(svc.default_helpers);
      applyHelperLimits();
    }
  }

  function applyHelperLimits() {
    const truckKey = val('truck');
    const truck = config.trucks[truckKey];
    const helpers = form.elements.helpers;
    if (!truck || !helpers) return;
    Array.from(helpers.options).forEach((opt) => { opt.disabled = Number(opt.value) > truck.max_helpers; });
    if (Number(helpers.value) > truck.max_helpers) helpers.value = String(truck.max_helpers);
    const hint = $('[data-helpers-hint]');
    if (hint) {
      const n = Number(helpers.value || 0);
      hint.textContent = n === 0 ? 'Driver only — you and your friends handle the lifting.' : n === 1 ? 'One helper plus your driver: good for single items and small studios.' : n === 2 ? 'Two helpers is right for most one-bedroom moves.' : 'Three helpers for bigger homes, stairs or tight timelines.';
    }
  }

  // Selection styling helpers
  function syncSelected(selector, attr) {
    $$(selector, form).forEach((card) => card.classList.toggle('is-selected', card.querySelector('input').checked));
  }

  form.addEventListener('change', (e) => {
    const t = e.target;
    if (t.name === 'service') {
      syncSelected('.choice-card', 'service');
      applyServiceDefaults(t.value, true);
      scheduleQuote(0);
    } else if (t.name === 'truck') {
      syncSelected('.truck-choice', 'truck');
      applyHelperLimits();
      scheduleQuote(0);
    } else if (t.name === 'supplies') {
      syncSelected('.supply-option', 'supplies');
      scheduleQuote(0);
    } else if (['pickup_zip', 'dropoff_zip', 'helpers', 'stairs', 'arrival_window', 'move_date'].includes(t.name)) {
      if (t.name === 'helpers') applyHelperLimits();
      scheduleQuote(0);
    }
  });

  form.addEventListener('input', (e) => {
    const t = e.target;
    if (t.name === 'pickup_zip' || t.name === 'dropoff_zip') {
      t.value = t.value.replace(/\D/g, '').slice(0, 5);
      clearError(t);
      scheduleQuote(420);
    }
  });

  form.addEventListener('blur', (e) => {
    const t = e.target;
    if (t.name === 'customer_phone') {
      const d = t.value.replace(/\D/g, '');
      if (d.length === 10) t.value = `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}`;
      else if (d.length === 11 && d[0] === '1') t.value = `(${d.slice(1, 4)}) ${d.slice(4, 7)}-${d.slice(7)}`;
    }
  }, true);

  // Step buttons
  $$('[data-next-step]', form).forEach((btn) => btn.addEventListener('click', async () => {
    const step = currentStep;
    if (!validateBasics(step)) return;
    if (step === 2) {
      btn.disabled = true;
      const result = await refreshQuote();
      btn.disabled = false;
      if (!result.ok) {
        if (result.error) {
          setError(form.elements.pickup_zip, result.error);
          form.elements.pickup_zip.focus();
        }
        return;
      }
    }
    goToStep(step + 1);
  }));

  $$('[data-prev-step]', form).forEach((btn) => btn.addEventListener('click', () => goToStep(currentStep - 1)));

  $$('[data-step-tab]', form).forEach((tab) => tab.addEventListener('click', async () => {
    const target = Number(tab.dataset.stepTab);
    if (target === currentStep) return;
    if (target < currentStep) { goToStep(target); return; }
    for (let s = currentStep; s < target; s++) {
      goToStep(s, { scroll: false });
      if (!validateBasics(s)) return;
      if (s === 2) {
        const result = await refreshQuote();
        if (!result.ok) { if (result.error) { setError(form.elements.pickup_zip, result.error); } return; }
      }
    }
    goToStep(target);
  }));

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!validateBasics(1) || !validateBasics(2) || !validateBasics(3)) {
      for (let s = 1; s <= 3; s++) {
        if (!validateBasics(s)) { goToStep(s); return; }
      }
    }
    const quoteResult = await refreshQuote();
    if (!quoteResult.ok) {
      goToStep(2);
      if (quoteResult.error) setError(form.elements.pickup_zip, quoteResult.error);
      return;
    }
    if (!validateContact()) return;
    const btn = $('[data-submit-booking]');
    if (btn) { btn.disabled = true; btn.textContent = 'Sending your request…'; }
    form.submit();
  });

  // Initialise
  (function init() {
    applyHelperLimits();
    syncSelected('.choice-card', 'service');
    syncSelected('.truck-choice', 'truck');
    syncSelected('.supply-option', 'supplies');
    const s = readState();
    updateRoutePreview(null);
    $('[data-summary-price]').textContent = '—';
    // If the server sent us back with errors, open the first panel that has one.
    const errorHost = $$('.field-error, .form-alert', form).map((el) => el.closest('.wizard-panel')).find(Boolean);
    goToStep(errorHost ? Number(errorHost.dataset.step) : 1, { scroll: false, instant: true });
    refreshQuote();
    renderReview(null);
  })();
})();
