(function() {
  var app = document.getElementById('site-search-app');
  if (!app) return;

  var indexUrl = app.getAttribute('data-index-url') || '/search.json';
  var blogUrl = app.getAttribute('data-blog-url') || '/blog/';
  var input = document.getElementById('site-search-input');
  var clearBtn = document.getElementById('site-search-clear');
  var filterBtns = Array.prototype.slice.call(document.querySelectorAll('.search-filter-btn'));
  var statusEl = document.getElementById('site-search-status');
  var suggestionsEl = document.getElementById('site-search-suggestions');
  var resultsEl = document.getElementById('site-search-results');
  var chipBtns = Array.prototype.slice.call(document.querySelectorAll('.search-chip'));

  var VALID_TYPES = { all: true, posts: true, guides: true, projects: true, topics: true };
  var BASE_LABELS = { all: 'All', posts: 'Essays', guides: 'By the Numbers', projects: 'Projects', topics: 'Topics' };

  var params = new URLSearchParams(window.location.search);
  var initialType = params.get('type') || 'all';
  if (!VALID_TYPES[initialType]) initialType = 'all';

  var state = {
    q: (params.get('q') || '').trim(),
    type: initialType,
    data: null,
    error: false
  };

  input.value = state.q;

  function escapeHtml(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function escapeRegExp(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function highlight(text, tokens) {
    var safe = escapeHtml(text);
    if (!tokens.length) return safe;
    var pattern = tokens
      .filter(function(t) { return t.length >= 2; })
      .sort(function(a, b) { return b.length - a.length; })
      .map(escapeRegExp);
    if (!pattern.length) return safe;
    var re = new RegExp('(' + pattern.join('|') + ')', 'gi');
    return safe.replace(re, '<mark>$1</mark>');
  }

  function tokenize(q) {
    return q.toLowerCase().split(/[\s,;:()[\]{}]+/).filter(Boolean);
  }

  function formatDate(iso) {
    if (!iso) return '';
    var parts = iso.split('-');
    if (parts.length !== 3) return iso;
    var months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    var m = parseInt(parts[1], 10) - 1;
    var d = parseInt(parts[2], 10);
    return (months[m] || '') + ' ' + d + ', ' + parts[0];
  }

  function syncUrl() {
    var url = new URL(window.location.href);
    if (state.q) url.searchParams.set('q', state.q);
    else url.searchParams.delete('q');

    if (state.type && state.type !== 'all') url.searchParams.set('type', state.type);
    else url.searchParams.delete('type');

    window.history.replaceState({}, '', url.pathname + url.search);
  }

  function snippetFor(text, tokens) {
    if (!text) return '';
    var lower = text.toLowerCase();
    var idx = -1;
    for (var i = 0; i < tokens.length; i++) {
      var pos = lower.indexOf(tokens[i]);
      if (pos !== -1 && (idx === -1 || pos < idx)) idx = pos;
    }
    if (idx === -1) return '';
    var start = Math.max(0, idx - 60);
    if (start > 0) {
      var space = text.indexOf(' ', start);
      if (space !== -1 && space < idx) start = space + 1;
    }
    var end = Math.min(text.length, start + 210);
    if (end < text.length) {
      var lastSpace = text.lastIndexOf(' ', end);
      if (lastSpace > start + 80) end = lastSpace;
    }
    return (start > 0 ? '...' : '') + text.slice(start, end).trim() + (end < text.length ? '...' : '');
  }

  function scorePost(post, phrase, tokens) {
    var title = (post.title || '').toLowerCase();
    var desc = (post.description || '').toLowerCase();
    var tags = (post.tags || []).join(' ').toLowerCase();
    var cat = ((post.category || '') + ' ' + (post.category || '').replace(/-/g, ' ')).toLowerCase();
    var series = ((post.series || '') + ' ' + (post.series || '').replace(/-/g, ' ')).toLowerCase();
    var excerpt = (post.excerpt || '').toLowerCase();
    var combined = title + ' ' + desc + ' ' + tags + ' ' + cat + ' ' + series + ' ' + excerpt;

    for (var i = 0; i < tokens.length; i++) {
      if (combined.indexOf(tokens[i]) === -1) return null;
    }

    var score = 0;
    if (title === phrase) score += 120;
    else if (title.indexOf(phrase) !== -1) score += 70;
    if (desc.indexOf(phrase) !== -1) score += 30;
    if (tags.indexOf(phrase) !== -1) score += 45;

    var matchedOnlyExcerpt = true;
    tokens.forEach(function(tok) {
      if (title.indexOf(tok) !== -1) { score += 35; matchedOnlyExcerpt = false; }
      if (tags.indexOf(tok) !== -1) { score += 25; matchedOnlyExcerpt = false; }
      if (cat.indexOf(tok) !== -1) { score += 20; matchedOnlyExcerpt = false; }
      if (series.indexOf(tok) !== -1) { score += 18; matchedOnlyExcerpt = false; }
      if (desc.indexOf(tok) !== -1) { score += 14; matchedOnlyExcerpt = false; }
      if (excerpt.indexOf(tok) !== -1) { score += 6; }
    });

    return {
      kind: 'posts',
      score: score,
      date: post.date || '',
      item: post,
      showExcerpt: matchedOnlyExcerpt
    };
  }

  function scoreGuide(guide, phrase, tokens) {
    var title = (guide.title || '').toLowerCase();
    var slug = (guide.slug || '').replace(/-/g, ' ').toLowerCase();
    var topic = (guide.topic || '').toLowerCase();
    var tag = (guide.tag || '').toLowerCase();
    var desc = (guide.description || '').toLowerCase();
    var exps = guide.experiments || [];
    var expLabels = exps.map(function(e) { return (e.label || '').toLowerCase(); }).join(' ');
    var combined = title + ' ' + slug + ' ' + topic + ' ' + tag + ' ' + desc + ' ' + expLabels;

    for (var i = 0; i < tokens.length; i++) {
      if (combined.indexOf(tokens[i]) === -1) return null;
    }

    var score = 0;
    if (title === phrase || slug === phrase) score += 120;
    else if (title.indexOf(phrase) !== -1 || slug.indexOf(phrase) !== -1) score += 75;
    if (topic.indexOf(phrase) !== -1 || tag.indexOf(phrase) !== -1) score += 40;
    if (desc.indexOf(phrase) !== -1) score += 30;

    tokens.forEach(function(tok) {
      if (title.indexOf(tok) !== -1) score += 35;
      if (slug.indexOf(tok) !== -1) score += 30;
      if (topic.indexOf(tok) !== -1) score += 20;
      if (tag.indexOf(tok) !== -1) score += 20;
      if (desc.indexOf(tok) !== -1) score += 14;
    });

    var matchedExps = [];
    exps.forEach(function(exp) {
      var label = (exp.label || '').toLowerCase();
      var hits = 0;
      tokens.forEach(function(tok) {
        if (label.indexOf(tok) !== -1) hits++;
      });
      if (hits > 0) {
        score += 18 * hits;
        matchedExps.push({ exp: exp, hits: hits });
      }
    });

    matchedExps.sort(function(a, b) { return b.hits - a.hits; });

    return {
      kind: 'guides',
      score: score,
      date: '',
      item: guide,
      matchedExps: matchedExps.map(function(m) { return m.exp; })
    };
  }

  function scoreTopic(topic, phrase, tokens) {
    var title = (topic.title || '').toLowerCase();
    var desc = (topic.description || '').toLowerCase();
    var excerpt = (topic.excerpt || '').toLowerCase();
    var combined = title + ' ' + desc + ' ' + excerpt;

    for (var i = 0; i < tokens.length; i++) {
      if (combined.indexOf(tokens[i]) === -1) return null;
    }

    var score = 0;
    if (title === phrase) score += 130;
    else if (title.indexOf(phrase) !== -1) score += 80;
    if (desc.indexOf(phrase) !== -1) score += 35;

    var matchedOnlyExcerpt = true;
    tokens.forEach(function(tok) {
      if (title.indexOf(tok) !== -1) { score += 35; matchedOnlyExcerpt = false; }
      if (desc.indexOf(tok) !== -1) { score += 18; matchedOnlyExcerpt = false; }
      if (excerpt.indexOf(tok) !== -1) { score += 8; }
    });

    return {
      kind: 'topics',
      score: score,
      date: '',
      item: topic,
      showExcerpt: matchedOnlyExcerpt
    };
  }

  function scoreProject(project, phrase, tokens) {
    var title = (project.title || '').toLowerCase();
    var desc = (project.description || '').toLowerCase();
    var combined = title + ' ' + desc;

    for (var i = 0; i < tokens.length; i++) {
      if (combined.indexOf(tokens[i]) === -1) return null;
    }

    var score = 0;
    if (title === phrase) score += 130;
    else if (title.indexOf(phrase) !== -1) score += 80;
    if (desc.indexOf(phrase) !== -1) score += 30;

    tokens.forEach(function(tok) {
      if (title.indexOf(tok) !== -1) score += 35;
      if (desc.indexOf(tok) !== -1) score += 15;
    });

    return {
      kind: 'projects',
      score: score,
      date: '',
      item: project
    };
  }

  function updateFilterButtons(counts) {
    filterBtns.forEach(function(btn) {
      var type = btn.getAttribute('data-type');
      var active = type === state.type;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
      if (counts) {
        btn.textContent = BASE_LABELS[type] + ' (' + counts[type] + ')';
      } else {
        btn.textContent = BASE_LABELS[type];
      }
    });
  }

  function renderResultCard(res, tokens) {
    var item = res.item;
    if (res.kind === 'posts') {
      var tagsHtml = '';
      if (item.tags && item.tags.length) {
        tagsHtml = '<div class="post-tags">' + item.tags.map(function(t) {
          return '<a href="' + escapeHtml(blogUrl + '?tag=' + encodeURIComponent(t)) + '" class="post-tag">' + escapeHtml(t) + '</a>';
        }).join('') + '</div>';
      }
      var bodyText = item.description ? highlight(item.description, tokens) : '';
      var extraSnippet = '';
      if (res.showExcerpt && item.excerpt) {
        var snip = snippetFor(item.excerpt, tokens);
        if (snip) {
          extraSnippet = '<p class="search-result-snippet">' + highlight(snip, tokens) + '</p>';
        }
      }
      return (
        '<article class="search-result">' +
          '<div class="search-result-meta">' +
            '<span class="search-result-type">Essay</span>' +
            '<span class="search-result-date">' + escapeHtml(formatDate(item.date)) + ' &middot; ' + escapeHtml(item.reading_time) + ' min read</span>' +
          '</div>' +
          '<h2 class="search-result-title"><a href="' + escapeHtml(item.url) + '">' + highlight(item.title, tokens) + '</a></h2>' +
          (bodyText ? '<p class="search-result-desc">' + bodyText + '</p>' : '') +
          extraSnippet +
          tagsHtml +
        '</article>'
      );
    }

    if (res.kind === 'guides') {
      var expLinks = res.matchedExps.slice(0, 4);
      var expHtml = '';
      if (expLinks.length) {
        expHtml =
          '<ul class="search-result-experiments">' +
          expLinks.map(function(exp) {
            return '<li><a href="' + escapeHtml(item.url + exp.hash) + '" class="search-exp-link">Try: ' + highlight(exp.label, tokens) + ' &rarr;</a></li>';
          }).join('') +
          '</ul>';
      }
      return (
        '<article class="search-result search-result-guide">' +
          '<div class="search-result-meta">' +
            '<span class="search-result-type">By the Numbers &middot; ' + escapeHtml(item.topic) + '</span>' +
            '<span class="search-result-date">' + escapeHtml(item.tag) + '</span>' +
          '</div>' +
          '<h2 class="search-result-title"><a href="' + escapeHtml(item.url) + '">' + highlight(item.title, tokens) + '</a></h2>' +
          '<p class="search-result-desc">' + highlight(item.description, tokens) + '</p>' +
          expHtml +
        '</article>'
      );
    }

    if (res.kind === 'topics') {
      var topicDesc = item.description ? highlight(item.description, tokens) : '';
      var topicSnippet = '';
      if (res.showExcerpt && item.excerpt) {
        var tSnip = snippetFor(item.excerpt, tokens);
        if (tSnip) {
          topicSnippet = '<p class="search-result-snippet">' + highlight(tSnip, tokens) + '</p>';
        }
      }
      return (
        '<article class="search-result search-result-topic">' +
          '<div class="search-result-meta">' +
            '<span class="search-result-type">Topic Hub</span>' +
          '</div>' +
          '<h2 class="search-result-title"><a href="' + escapeHtml(item.url) + '">' + highlight(item.title, tokens) + '</a></h2>' +
          (topicDesc ? '<p class="search-result-desc">' + topicDesc + '</p>' : '') +
          topicSnippet +
        '</article>'
      );
    }

    return (
      '<article class="search-result">' +
        '<div class="search-result-meta">' +
          '<span class="search-result-type">Open Source Project</span>' +
        '</div>' +
        '<h2 class="search-result-title"><a href="' + escapeHtml(item.url) + '">' + highlight(item.title, tokens) + '</a></h2>' +
        '<p class="search-result-desc">' + highlight(item.description, tokens) + '</p>' +
      '</article>'
    );
  }

  function render() {
    clearBtn.hidden = !state.q;

    if (state.error) {
      statusEl.textContent = 'Could not load the search index. Please refresh and try again.';
      suggestionsEl.hidden = true;
      resultsEl.innerHTML = '';
      return;
    }

    if (!state.data) {
      statusEl.textContent = 'Loading search index...';
      suggestionsEl.hidden = Boolean(state.q);
      resultsEl.innerHTML = '';
      updateFilterButtons(null);
      return;
    }

    var totalExp = state.data.guides.reduce(function(sum, g) {
      return sum + (g.experiments ? g.experiments.length : 0);
    }, 0);

    if (!state.q) {
      updateFilterButtons(null);
      var topicSummary = state.data.topics.length ? state.data.topics.length + ' topic hubs · ' : '';
      statusEl.textContent = state.data.posts.length + ' essays · ' + state.data.guides.length + ' guides (' + totalExp + ' experiments) · ' + topicSummary + state.data.projects.length + ' projects indexed.';
      suggestionsEl.hidden = false;
      resultsEl.innerHTML = '';
      return;
    }

    suggestionsEl.hidden = true;
    var phrase = state.q.toLowerCase();
    var tokens = tokenize(state.q);

    var topicMatches = [];
    var postMatches = [];
    var guideMatches = [];
    var projectMatches = [];

    state.data.topics.forEach(function(t) {
      var m = scoreTopic(t, phrase, tokens);
      if (m) topicMatches.push(m);
    });
    state.data.posts.forEach(function(p) {
      var m = scorePost(p, phrase, tokens);
      if (m) postMatches.push(m);
    });
    state.data.guides.forEach(function(g) {
      var m = scoreGuide(g, phrase, tokens);
      if (m) guideMatches.push(m);
    });
    state.data.projects.forEach(function(pr) {
      var m = scoreProject(pr, phrase, tokens);
      if (m) projectMatches.push(m);
    });

    var counts = {
      all: topicMatches.length + postMatches.length + guideMatches.length + projectMatches.length,
      topics: topicMatches.length,
      posts: postMatches.length,
      guides: guideMatches.length,
      projects: projectMatches.length
    };
    updateFilterButtons(counts);

    var pool;
    if (state.type === 'topics') pool = topicMatches;
    else if (state.type === 'posts') pool = postMatches;
    else if (state.type === 'guides') pool = guideMatches;
    else if (state.type === 'projects') pool = projectMatches;
    else pool = topicMatches.concat(postMatches, guideMatches, projectMatches);

    pool.sort(function(a, b) {
      if (b.score !== a.score) return b.score - a.score;
      if (a.date && b.date && b.date !== a.date) return b.date.localeCompare(a.date);
      return (a.item.title || '').localeCompare(b.item.title || '');
    });

    if (pool.length === 0) {
      statusEl.textContent = 'No results for "' + state.q + '".';
      resultsEl.innerHTML = '<p class="empty-state">Try a shorter term or switch the filter above to All.</p>';
      return;
    }

    statusEl.textContent = pool.length + (pool.length === 1 ? ' result' : ' results') + ' for "' + state.q + '"';
    resultsEl.innerHTML = pool.map(function(res) {
      return renderResultCard(res, tokens);
    }).join('');
  }

  input.addEventListener('input', function() {
    state.q = this.value.trim();
    syncUrl();
    render();
  });

  input.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
      if (this.value) {
        e.preventDefault();
        this.value = '';
        state.q = '';
        syncUrl();
        render();
      } else {
        this.blur();
      }
    }
  });

  clearBtn.addEventListener('click', function() {
    input.value = '';
    state.q = '';
    syncUrl();
    render();
    input.focus();
  });

  filterBtns.forEach(function(btn) {
    btn.addEventListener('click', function() {
      var nextType = this.getAttribute('data-type') || 'all';
      if (!VALID_TYPES[nextType]) return;
      state.type = nextType;
      syncUrl();
      render();
    });
  });

  chipBtns.forEach(function(chip) {
    chip.addEventListener('click', function() {
      var q = this.getAttribute('data-query') || '';
      input.value = q;
      state.q = q;
      state.type = 'all';
      syncUrl();
      render();
      input.focus();
    });
  });

  render();

  fetch(indexUrl)
    .then(function(res) {
      if (!res.ok) throw new Error('HTTP ' + res.status);
      return res.json();
    })
    .then(function(json) {
      state.data = {
        topics: json.topics || [],
        posts: json.posts || [],
        guides: json.guides || [],
        projects: json.projects || []
      };
      render();
    })
    .catch(function() {
      state.error = true;
      render();
    });
})();
