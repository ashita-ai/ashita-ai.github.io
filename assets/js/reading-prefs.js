(function () {
  'use strict';

  var STORAGE_KEY = 'ashita-prefs';
  var DYSLEXIA_FONT_ID = 'ashita-dyslexia-font';
  var DYSLEXIA_FONT_HREF = 'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;600;700&display=swap';

  var DEFAULTS = {
    theme: 'paper',
    textSize: 'md',
    dyslexia: false
  };

  var VALID_THEMES = { paper: true, dark: true, 'high-contrast': true };
  var VALID_SIZES = { md: true, lg: true, xl: true };

  var THEME_LABELS = {
    paper: 'Paper',
    dark: 'Dark',
    'high-contrast': 'High contrast'
  };

  var SIZE_LABELS = {
    md: 'Normal',
    lg: 'Large',
    xl: 'X-Large'
  };

  function normalizePrefs(raw) {
    var src = raw && typeof raw === 'object' ? raw : {};
    return {
      theme: VALID_THEMES[src.theme] ? src.theme : DEFAULTS.theme,
      textSize: VALID_SIZES[src.textSize] ? src.textSize : DEFAULTS.textSize,
      dyslexia: Boolean(src.dyslexia)
    };
  }

  function loadPrefs() {
    try {
      var stored = window.localStorage.getItem(STORAGE_KEY);
      if (!stored) return normalizePrefs(DEFAULTS);
      return normalizePrefs(JSON.parse(stored));
    } catch (_) {
      return normalizePrefs(DEFAULTS);
    }
  }

  function savePrefs(prefs) {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
    } catch (_) {
      // Ignore storage failures (e.g. private browsing or blocked storage)
    }
  }

  function ensureDyslexiaFont() {
    if (!document.head || document.getElementById(DYSLEXIA_FONT_ID)) return;
    var link = document.createElement('link');
    link.id = DYSLEXIA_FONT_ID;
    link.rel = 'stylesheet';
    link.href = DYSLEXIA_FONT_HREF;
    document.head.appendChild(link);
  }

  function applyPrefs(prefs) {
    var root = document.documentElement;
    if (!root) return;
    root.setAttribute('data-theme', prefs.theme);
    root.setAttribute('data-text-size', prefs.textSize);
    root.setAttribute('data-dyslexia', prefs.dyslexia ? 'on' : 'off');
    if (prefs.dyslexia) {
      ensureDyslexiaFont();
    }
  }

  var currentPrefs = loadPrefs();
  applyPrefs(currentPrefs);

  function createButton(label, attrs) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = label;
    Object.keys(attrs).forEach(function (key) {
      btn.setAttribute(key, attrs[key]);
    });
    return btn;
  }

  function buildPanel() {
    var existing = document.getElementById('reading-prefs-panel');
    if (existing) return existing;

    var panel = document.createElement('div');
    panel.id = 'reading-prefs-panel';
    panel.className = 'prefs-panel';
    panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-modal', 'false');
    panel.setAttribute('aria-labelledby', 'reading-prefs-title');
    panel.hidden = true;

    // Header
    var header = document.createElement('div');
    header.className = 'prefs-header';

    var title = document.createElement('h2');
    title.id = 'reading-prefs-title';
    title.className = 'prefs-title';
    title.textContent = 'Reading preferences';

    var closeBtn = createButton('\u00d7', {
      'class': 'prefs-close',
      'aria-label': 'Close reading preferences'
    });

    header.appendChild(title);
    header.appendChild(closeBtn);
    panel.appendChild(header);

    // Theme group
    var themeSection = document.createElement('div');
    themeSection.className = 'prefs-section';

    var themeLabel = document.createElement('span');
    themeLabel.id = 'prefs-theme-label';
    themeLabel.className = 'prefs-label';
    themeLabel.textContent = 'Theme';

    var themeGroup = document.createElement('div');
    themeGroup.className = 'prefs-group';
    themeGroup.setAttribute('role', 'group');
    themeGroup.setAttribute('aria-labelledby', 'prefs-theme-label');

    [
      { value: 'paper', label: 'Paper' },
      { value: 'dark', label: 'Dark' },
      { value: 'high-contrast', label: 'High contrast' }
    ].forEach(function (opt) {
      themeGroup.appendChild(
        createButton(opt.label, {
          'class': 'prefs-option',
          'data-pref-theme': opt.value,
          'aria-pressed': 'false'
        })
      );
    });

    themeSection.appendChild(themeLabel);
    themeSection.appendChild(themeGroup);
    panel.appendChild(themeSection);

    // Text size group
    var sizeSection = document.createElement('div');
    sizeSection.className = 'prefs-section';

    var sizeLabel = document.createElement('span');
    sizeLabel.id = 'prefs-size-label';
    sizeLabel.className = 'prefs-label';
    sizeLabel.textContent = 'Text size';

    var sizeGroup = document.createElement('div');
    sizeGroup.className = 'prefs-group';
    sizeGroup.setAttribute('role', 'group');
    sizeGroup.setAttribute('aria-labelledby', 'prefs-size-label');

    [
      { value: 'md', label: 'Normal' },
      { value: 'lg', label: 'Large' },
      { value: 'xl', label: 'X-Large' }
    ].forEach(function (opt) {
      sizeGroup.appendChild(
        createButton(opt.label, {
          'class': 'prefs-option',
          'data-pref-size': opt.value,
          'aria-pressed': 'false'
        })
      );
    });

    sizeSection.appendChild(sizeLabel);
    sizeSection.appendChild(sizeGroup);
    panel.appendChild(sizeSection);

    // Dyslexia-friendly reading mode
    var dyslexiaSection = document.createElement('div');
    dyslexiaSection.className = 'prefs-section';

    var checkLabel = document.createElement('label');
    checkLabel.className = 'prefs-check';
    checkLabel.setAttribute('for', 'prefs-dyslexia-toggle');

    var checkbox = document.createElement('input');
    checkbox.type = 'checkbox';
    checkbox.id = 'prefs-dyslexia-toggle';

    var checkText = document.createElement('span');

    var checkTitle = document.createElement('span');
    checkTitle.className = 'prefs-check-title';
    checkTitle.textContent = 'Dyslexia-friendly reading';

    var checkDesc = document.createElement('span');
    checkDesc.className = 'prefs-check-desc';
    checkDesc.textContent = 'Atkinson Hyperlegible + extra spacing';

    checkText.appendChild(checkTitle);
    checkText.appendChild(checkDesc);
    checkLabel.appendChild(checkbox);
    checkLabel.appendChild(checkText);
    dyslexiaSection.appendChild(checkLabel);
    panel.appendChild(dyslexiaSection);

    // Footer with reset + live status region
    var footer = document.createElement('div');
    footer.className = 'prefs-footer';

    var resetBtn = createButton('Reset defaults', {
      'class': 'prefs-reset',
      id: 'prefs-reset-btn'
    });

    var liveRegion = document.createElement('p');
    liveRegion.id = 'prefs-live-status';
    liveRegion.className = 'sr-only';
    liveRegion.setAttribute('role', 'status');
    liveRegion.setAttribute('aria-live', 'polite');

    footer.appendChild(resetBtn);
    panel.appendChild(footer);
    panel.appendChild(liveRegion);

    document.body.appendChild(panel);
    return panel;
  }

  function initMenu() {
    var nav = document.querySelector('header .nav-container, header .site-nav');
    if (!nav) return;
    var links = nav.querySelector('ul');
    if (!links) return;
    var toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'menu-switch';
    links.id = 'primary-links';
    toggle.setAttribute('aria-controls', links.id);
    function showMenu(open) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.textContent = open ? 'Close' : 'Menu';
    }
    showMenu(false);
    nav.insertBefore(toggle, links);
    toggle.addEventListener('click', function () {
      showMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });
    nav.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.offsetWidth && toggle.getAttribute('aria-expanded') === 'true') {
        showMenu(false);
        toggle.focus();
      }
    });
  }

  function initUI() {
    initMenu();
    if (currentPrefs.dyslexia) {
      ensureDyslexiaFont();
    }

    var toggleBtn = document.getElementById('reading-prefs-btn');
    if (!toggleBtn || !document.body) return;

    toggleBtn.setAttribute('aria-haspopup', 'dialog');
    toggleBtn.setAttribute('aria-controls', 'reading-prefs-panel');
    toggleBtn.setAttribute('aria-expanded', 'false');

    var panel = buildPanel();
    var closeBtn = panel.querySelector('.prefs-close');
    var themeBtns = Array.prototype.slice.call(panel.querySelectorAll('[data-pref-theme]'));
    var sizeBtns = Array.prototype.slice.call(panel.querySelectorAll('[data-pref-size]'));
    var dyslexiaToggle = panel.querySelector('#prefs-dyslexia-toggle');
    var resetBtn = panel.querySelector('#prefs-reset-btn');
    var liveRegion = panel.querySelector('#prefs-live-status');

    function announce(message) {
      if (!liveRegion) return;
      liveRegion.textContent = '';
      window.setTimeout(function () {
        liveRegion.textContent = message;
      }, 20);
    }

    function syncControls() {
      themeBtns.forEach(function (btn) {
        var active = btn.getAttribute('data-pref-theme') === currentPrefs.theme;
        btn.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
      sizeBtns.forEach(function (btn) {
        var active = btn.getAttribute('data-pref-size') === currentPrefs.textSize;
        btn.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
      if (dyslexiaToggle) {
        dyslexiaToggle.checked = currentPrefs.dyslexia;
      }
    }

    function positionPanel() {
      var rect = toggleBtn.getBoundingClientRect();
      var vw = window.innerWidth || document.documentElement.clientWidth || 375;
      var scrollX = window.pageXOffset || document.documentElement.scrollLeft || 0;
      var scrollY = window.pageYOffset || document.documentElement.scrollTop || 0;
      var panelWidth = panel.offsetWidth || Math.min(310, vw - 32);
      var margin = 16;

      var left = rect.right - panelWidth;
      if (left < margin) left = margin;
      if (left + panelWidth > vw - margin) left = Math.max(margin, vw - panelWidth - margin);

      panel.style.left = Math.round(left + scrollX) + 'px';
      panel.style.right = 'auto';
      panel.style.top = Math.round(rect.bottom + scrollY + 8) + 'px';
    }

    function openPanel() {
      syncControls();
      panel.hidden = false;
      toggleBtn.setAttribute('aria-expanded', 'true');
      positionPanel();
      var firstFocus = panel.querySelector('[data-pref-theme][aria-pressed="true"]') || themeBtns[0] || closeBtn;
      if (firstFocus && typeof firstFocus.focus === 'function') {
        firstFocus.focus();
      }
    }

    function closePanel(returnFocus) {
      if (panel.hidden) return;
      panel.hidden = true;
      toggleBtn.setAttribute('aria-expanded', 'false');
      if (returnFocus && typeof toggleBtn.focus === 'function') {
        toggleBtn.focus();
      }
    }

    function updatePrefs(patch, announcement) {
      currentPrefs = normalizePrefs({
        theme: patch.theme !== undefined ? patch.theme : currentPrefs.theme,
        textSize: patch.textSize !== undefined ? patch.textSize : currentPrefs.textSize,
        dyslexia: patch.dyslexia !== undefined ? patch.dyslexia : currentPrefs.dyslexia
      });
      applyPrefs(currentPrefs);
      savePrefs(currentPrefs);
      syncControls();
      if (announcement) announce(announcement);
    }

    toggleBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      if (panel.hidden) {
        openPanel();
      } else {
        closePanel(false);
      }
    });

    if (closeBtn) {
      closeBtn.addEventListener('click', function () {
        closePanel(true);
      });
    }

    themeBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var value = btn.getAttribute('data-pref-theme');
        updatePrefs({ theme: value }, 'Theme set to ' + (THEME_LABELS[value] || value));
      });
    });

    sizeBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var value = btn.getAttribute('data-pref-size');
        updatePrefs({ textSize: value }, 'Text size set to ' + (SIZE_LABELS[value] || value));
      });
    });

    if (dyslexiaToggle) {
      dyslexiaToggle.addEventListener('change', function () {
        var enabled = Boolean(dyslexiaToggle.checked);
        updatePrefs(
          { dyslexia: enabled },
          enabled ? 'Dyslexia-friendly reading mode enabled' : 'Dyslexia-friendly reading mode disabled'
        );
      });
    }

    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        updatePrefs(DEFAULTS, 'Reading preferences reset to defaults');
      });
    }

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !panel.hidden) {
        e.preventDefault();
        closePanel(true);
      }
    });

    document.addEventListener('click', function (e) {
      if (panel.hidden) return;
      if (!panel.contains(e.target) && !toggleBtn.contains(e.target)) {
        closePanel(false);
      }
    });

    window.addEventListener('resize', function () {
      if (!panel.hidden) {
        positionPanel();
      }
    });

    window.addEventListener('storage', function (e) {
      if (e.key !== STORAGE_KEY) return;
      currentPrefs = loadPrefs();
      applyPrefs(currentPrefs);
      syncControls();
    });

    syncControls();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initUI);
  } else {
    initUI();
  }
})();
