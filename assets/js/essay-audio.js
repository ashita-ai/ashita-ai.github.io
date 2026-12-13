(function () {
  'use strict';

  var RATES = [1, 1.25, 1.5];
  var MAX_CHUNK_LEN = 180;

  function formatRateButton(rate) {
    return rate + '\u00d7';
  }

  function formatRateSpeech(rate) {
    return rate + 'x';
  }

  function splitIntoChunks(text) {
    var normalized = text.replace(/\s+/g, ' ').trim();
    if (!normalized) return [];
    if (normalized.length <= MAX_CHUNK_LEN) return [normalized];

    var sentences = normalized.match(/[^.!?]+[.!?]+(?:\s+|$)|[^.!?]+$/g) || [normalized];
    var chunks = [];

    sentences.forEach(function (sentence) {
      var s = sentence.trim();
      if (!s) return;
      if (s.length <= MAX_CHUNK_LEN) {
        chunks.push(s);
        return;
      }

      // Break long sentences at punctuation or word boundaries
      var remaining = s;
      while (remaining.length > MAX_CHUNK_LEN) {
        var slice = remaining.slice(0, MAX_CHUNK_LEN);
        var breakAt = Math.max(
          slice.lastIndexOf('; '),
          slice.lastIndexOf(', '),
          slice.lastIndexOf(': '),
          slice.lastIndexOf(' - ')
        );
        if (breakAt < 60) {
          breakAt = slice.lastIndexOf(' ');
        }
        if (breakAt < 40) {
          breakAt = MAX_CHUNK_LEN;
        } else {
          breakAt += 1;
        }
        var part = remaining.slice(0, breakAt).trim();
        if (part) chunks.push(part);
        remaining = remaining.slice(breakAt).trim();
      }
      if (remaining) chunks.push(remaining);
    });

    return chunks;
  }

  function cleanInlineCode(clone) {
    var codes = Array.prototype.slice.call(clone.querySelectorAll('code'));
    codes.forEach(function (el) {
      var txt = (el.textContent || '').trim();
      var looksNoisy =
        !txt ||
        txt.length > 48 ||
        /[{}[\]()=<>\\|;$]/.test(txt) ||
        /::|\/\/|--/.test(txt);

      if (looksNoisy) {
        el.remove();
      } else {
        el.textContent = txt.replace(/_/g, ' ');
      }
    });
  }

  function extractChunks(contentEl) {
    var chunks = [];

    var article = contentEl.closest('article');
    var titleEl = article ? article.querySelector('.page-header h1, h1') : document.querySelector('.page-header h1');
    if (titleEl) {
      var titleText = (titleEl.textContent || '').replace(/\s+/g, ' ').trim();
      if (titleText) {
        chunks.push(titleText);
      }
    }

    var clone = contentEl.cloneNode(true);
    var removeSelectors = [
      '.heading-anchor',
      'pre',
      '.highlight',
      'script',
      'style',
      'noscript',
      'svg',
      '[aria-hidden="true"]',
      '[hidden]'
    ].join(',');

    Array.prototype.slice.call(clone.querySelectorAll(removeSelectors)).forEach(function (node) {
      node.remove();
    });

    cleanInlineCode(clone);

    var blockSelector = 'h1, h2, h3, h4, p, li, blockquote, dt, dd';
    var blocks = Array.prototype.slice.call(clone.querySelectorAll(blockSelector));

    if (blocks.length === 0) {
      return chunks.concat(splitIntoChunks(clone.textContent || ''));
    }

    blocks.forEach(function (block) {
      // Avoid duplicating container text when child prose blocks exist inside it
      if (
        (block.tagName === 'BLOCKQUOTE' || block.tagName === 'LI') &&
        block.querySelector('p, li, blockquote')
      ) {
        return;
      }

      var raw = (block.textContent || '').replace(/\s+/g, ' ').trim();
      if (/^H[1-4]$/.test(block.tagName)) {
        raw = raw.replace(/\s*#+\s*$/, '').trim();
      }
      if (!raw) return;

      var parts = splitIntoChunks(raw);
      parts.forEach(function (p) {
        chunks.push(p);
      });
    });

    return chunks;
  }

  function initEssayAudio() {
    var bar = document.querySelector('.essay-audio-bar');
    if (!bar) return;

    var supported =
      typeof window !== 'undefined' &&
      'speechSynthesis' in window &&
      window.speechSynthesis &&
      typeof window.SpeechSynthesisUtterance === 'function';

    var contentEl = document.querySelector('.post-content');
    if (!supported || !contentEl) {
      bar.hidden = true;
      return;
    }

    var initialText = (contentEl.textContent || '').trim();
    if (!initialText) {
      bar.hidden = true;
      return;
    }

    var synth = window.speechSynthesis;
    var rateIndex = 0;
    var state = 'idle'; // 'idle' | 'playing' | 'paused'
    var chunks = [];
    var chunkIndex = 0;
    var sessionId = 0;

    bar.innerHTML = '';
    bar.setAttribute('role', 'region');
    if (!bar.getAttribute('aria-label')) {
      bar.setAttribute('aria-label', 'Listen to this essay');
    }

    var playBtn = document.createElement('button');
    playBtn.type = 'button';
    playBtn.className = 'essay-audio-btn essay-audio-play';
    playBtn.textContent = 'Listen';
    playBtn.setAttribute('aria-pressed', 'false');

    var stopBtn = document.createElement('button');
    stopBtn.type = 'button';
    stopBtn.className = 'essay-audio-btn essay-audio-stop';
    stopBtn.textContent = 'Stop';
    stopBtn.hidden = true;

    var speedBtn = document.createElement('button');
    speedBtn.type = 'button';
    speedBtn.className = 'essay-audio-btn essay-audio-speed';
    speedBtn.textContent = formatRateButton(RATES[rateIndex]);
    speedBtn.setAttribute('aria-label', 'Playback speed: ' + formatRateSpeech(RATES[rateIndex]));

    var statusEl = document.createElement('span');
    statusEl.className = 'essay-audio-status';
    statusEl.setAttribute('role', 'status');
    statusEl.setAttribute('aria-live', 'polite');
    statusEl.textContent = '';

    bar.appendChild(playBtn);
    bar.appendChild(stopBtn);
    bar.appendChild(speedBtn);
    bar.appendChild(statusEl);
    bar.hidden = false;

    function updateControls(statusText) {
      if (state === 'playing') {
        playBtn.textContent = 'Pause';
        playBtn.setAttribute('aria-pressed', 'true');
        stopBtn.hidden = false;
      } else if (state === 'paused') {
        playBtn.textContent = 'Resume';
        playBtn.setAttribute('aria-pressed', 'false');
        stopBtn.hidden = false;
      } else {
        playBtn.textContent = 'Listen';
        playBtn.setAttribute('aria-pressed', 'false');
        stopBtn.hidden = true;
      }

      var currentRate = RATES[rateIndex];
      speedBtn.textContent = formatRateButton(currentRate);
      speedBtn.setAttribute('aria-label', 'Playback speed: ' + formatRateSpeech(currentRate));

      if (typeof statusText === 'string') {
        statusEl.textContent = statusText;
      }
    }

    function cancelSpeech() {
      sessionId += 1;
      try {
        synth.cancel();
      } catch (_) {
        // Ignore speechSynthesis cancel errors
      }
    }

    function speakCurrentChunk(activeSession) {
      if (activeSession !== sessionId || state !== 'playing') return;
      if (chunkIndex >= chunks.length) {
        state = 'idle';
        chunkIndex = 0;
        updateControls('Finished reading essay');
        return;
      }

      var utterance = new window.SpeechSynthesisUtterance(chunks[chunkIndex]);
      utterance.rate = RATES[rateIndex];
      utterance.lang = document.documentElement.lang || 'en-US';

      utterance.onend = function () {
        if (activeSession !== sessionId || state !== 'playing') return;
        chunkIndex += 1;
        speakCurrentChunk(activeSession);
      };

      utterance.onerror = function (event) {
        if (activeSession !== sessionId) return;
        var err = event && event.error;
        if (err === 'canceled' || err === 'interrupted') return;
        state = 'idle';
        chunkIndex = 0;
        updateControls('Audio playback unavailable');
      };

      try {
        synth.speak(utterance);
      } catch (_) {
        state = 'idle';
        chunkIndex = 0;
        updateControls('Audio playback unavailable');
      }
    }

    function startPlaying(fromBeginning) {
      if (fromBeginning || chunks.length === 0) {
        chunks = extractChunks(contentEl);
        chunkIndex = 0;
      }
      if (chunks.length === 0) {
        updateControls('No readable text found');
        return;
      }
      cancelSpeech();
      state = 'playing';
      var activeSession = sessionId;
      updateControls('Reading essay at ' + formatRateSpeech(RATES[rateIndex]));
      speakCurrentChunk(activeSession);
    }

    function pausePlaying() {
      if (state !== 'playing') return;
      cancelSpeech();
      state = 'paused';
      updateControls('Paused');
    }

    function stopPlaying(silent) {
      cancelSpeech();
      state = 'idle';
      chunkIndex = 0;
      if (!silent) {
        updateControls('Stopped');
      }
    }

    playBtn.addEventListener('click', function () {
      if (state === 'playing') {
        pausePlaying();
      } else if (state === 'paused') {
        startPlaying(false);
      } else {
        startPlaying(true);
      }
    });

    stopBtn.addEventListener('click', function () {
      stopPlaying(false);
      playBtn.focus();
    });

    speedBtn.addEventListener('click', function () {
      rateIndex = (rateIndex + 1) % RATES.length;
      if (state === 'playing') {
        startPlaying(false);
      } else {
        updateControls('Speed set to ' + formatRateSpeech(RATES[rateIndex]));
      }
    });

    function cleanupOnUnload() {
      stopPlaying(true);
    }

    window.addEventListener('beforeunload', cleanupOnUnload);
    window.addEventListener('pagehide', cleanupOnUnload);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initEssayAudio);
  } else {
    initEssayAudio();
  }
})();
