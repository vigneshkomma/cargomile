(function () {
  'use strict';
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  // Sticky header shadow
  const header = $('[data-header]');
  if (header) {
    const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 8);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Mobile navigation
  const nav = $('#primary-nav');
  const navToggle = $('[data-nav-toggle]');
  if (nav && navToggle) {
    const setNav = (open) => {
      nav.classList.toggle('is-open', open);
      navToggle.setAttribute('aria-expanded', String(open));
      navToggle.querySelector('.sr-only').textContent = open ? 'Close menu' : 'Open menu';
      document.body.style.overflow = open ? 'hidden' : '';
    };
    navToggle.addEventListener('click', () => setNav(!nav.classList.contains('is-open')));
    $$('a', nav).forEach((a) => a.addEventListener('click', () => setNav(false)));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setNav(false); });
    window.addEventListener('resize', () => { if (window.innerWidth > 960) setNav(false); });
  }

  // Toasts
  const toasts = $('[data-toasts]');
  if (toasts) {
    const dismiss = (el) => {
      el.classList.add('is-leaving');
      window.setTimeout(() => { el.remove(); if (!toasts.children.length) toasts.remove(); }, 260);
    };
    $$('.toast', toasts).forEach((toast) => {
      const btn = $('[data-toast-close]', toast);
      if (btn) btn.addEventListener('click', () => dismiss(toast));
      window.setTimeout(() => dismiss(toast), 8000);
    });
  }

  // Home quick quote: light-touch validation before handing off to /book/
  const quickQuote = $('[data-quick-quote]');
  if (quickQuote) {
    quickQuote.addEventListener('submit', (e) => {
      const zips = $$('input[pattern="[0-9]{5}"]', quickQuote);
      for (const input of zips) {
        if (!/^\d{5}$/.test(input.value.trim())) {
          e.preventDefault();
          input.focus();
          input.setCustomValidity('Enter a 5-digit ZIP code (e.g. 78704).');
          input.reportValidity();
          input.addEventListener('input', () => input.setCustomValidity(''), { once: true });
          return;
        }
      }
    });
  }

  // ZIP coverage checker (home + coverage page)
  $$('[data-zip-check]').forEach((form) => {
    const input = $('input[name="zip"]', form);
    const result = $('[data-zip-result]', form);
    if (!input || !result) return;
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const zip = input.value.trim();
      result.className = 'zip-result';
      if (!/^\d{5}$/.test(zip)) {
        result.textContent = 'Enter a 5-digit ZIP code, like 78704.';
        result.classList.add('is-error');
        input.focus();
        return;
      }
      result.textContent = 'Checking the map…';
      try {
        const res = await fetch(`/api/coverage/?zip=${encodeURIComponent(zip)}`, { headers: { Accept: 'application/json' } });
        const data = await res.json();
        if (!res.ok || !data.ok) {
          result.textContent = data.error || 'We could not check that ZIP right now.';
          result.classList.add('is-error');
          return;
        }
        result.textContent = data.message;
        result.classList.add(data.covered ? 'is-ok' : 'is-extra');
      } catch (err) {
        result.textContent = 'Network hiccup — give dispatch a call at ' + ($('[data-phone]')?.textContent || '(512) 555-0184') + '.';
        result.classList.add('is-error');
      }
    });
  });

  // Accordions: keep one open per group for a tidier read
  $$('.accordion').forEach((group) => {
    const items = $$('details.accordion-item', group);
    items.forEach((item) => {
      item.addEventListener('toggle', () => {
        if (item.open) items.forEach((other) => { if (other !== item) other.open = false; });
      });
    });
  });

  // Copy-to-clipboard buttons
  $$('[data-copy-url], [data-copy-text]').forEach((btn) => {
    const original = btn.innerHTML;
    btn.addEventListener('click', async () => {
      const text = btn.dataset.copyUrl || btn.dataset.copyText || '';
      try {
        await navigator.clipboard.writeText(text);
        btn.innerHTML = 'Copied!';
        window.setTimeout(() => { btn.innerHTML = original; }, 2000);
      } catch (err) {
        window.prompt('Copy this link:', text);
      }
    });
  });

  // Reading progress on article pages
  const progress = $('[data-reading-progress]');
  if (progress) {
    const update = () => {
      const article = $('.article-body');
      if (!article) return;
      const rect = article.getBoundingClientRect();
      const total = rect.height - window.innerHeight * 0.6;
      const scrolled = Math.min(Math.max(-rect.top + 120, 0), Math.max(total, 1));
      progress.style.width = `${Math.min(100, Math.max(0, (scrolled / Math.max(total, 1)) * 100))}%`;
    };
    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
  }
})();
