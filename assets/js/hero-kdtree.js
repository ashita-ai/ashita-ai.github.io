(function () {
  var canvas = document.getElementById('hero-kdtree');
  if (!canvas || !canvas.getContext) return;

  function mulberry32(a) {
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function getPalette() {
    var theme = document.documentElement.getAttribute('data-theme');
    if (theme === 'dark') {
      return {
        ink: '#8cb4e2',
        inkDeep: '#e2ebf5',
        vermilion: '#e06b4f',
        vermilionFill: 'rgba(224,107,79,0.16)'
      };
    }
    if (theme === 'high-contrast') {
      return {
        ink: '#002b7a',
        inkDeep: '#000000',
        vermilion: '#8a0018',
        vermilionFill: 'rgba(138,0,24,0.12)'
      };
    }
    return {
      ink: '#2c4a6e',
      inkDeep: '#162b3d',
      vermilion: '#c64628',
      vermilionFill: 'rgba(198,70,40,0.10)'
    };
  }

  var reducedMotion =
    window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var seed = 8841;
  var startTime = performance.now();
  var splits = [];
  var leaves = [];
  var points = [];
  var pointer = { x: -1, y: -1, active: false };
  var builtKey = '';
  var logicalW = 520;
  var logicalH = 308;
  var rafId = 0;
  var inView = true;

  function resize() {
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var host = canvas.parentElement || canvas;
    var rect = host.getBoundingClientRect();
    var w = Math.max(260, Math.min(1040, Math.round(rect.width || 520)));
    var h = Math.max(154, Math.min(616, Math.round(rect.height || Math.round(w * 616 / 1040))));
    logicalW = w;
    logicalH = h;
    var pw = Math.round(w * dpr);
    var ph = Math.round(h * dpr);
    if (canvas.width !== pw || canvas.height !== ph) {
      canvas.width = pw;
      canvas.height = ph;
    }
    var ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return ctx;
  }

  function build(w, h) {
    var rng = mulberry32(seed);
    splits = [];
    leaves = [];
    points = [];

    var pad = 10;
    var bottomPad = 20;
    var bx = pad;
    var by = pad;
    var bw = w - pad * 2;
    var bh = h - pad - bottomPad;

    var centers = [
      { x: bx + bw * 0.77, y: by + bh * 0.24, r: Math.min(bw, bh) * 0.21 },
      { x: bx + bw * 0.50, y: by + bh * 0.50, r: Math.min(bw, bh) * 0.22 },
      { x: bx + bw * 0.23, y: by + bh * 0.75, r: Math.min(bw, bh) * 0.21 }
    ];

    for (var i = 0; i < 66; i++) {
      var x, y;
      if (i < 54) {
        var c = centers[i % centers.length];
        var a = rng() * Math.PI * 2;
        var rad = Math.sqrt(rng()) * c.r;
        x = c.x + Math.cos(a) * rad;
        y = c.y + Math.sin(a) * rad;
      } else {
        x = bx + 10 + rng() * (bw - 20);
        y = by + 10 + rng() * (bh - 20);
      }
      points.push({
        x: Math.max(bx + 6, Math.min(bx + bw - 6, x)),
        y: Math.max(by + 6, Math.min(by + bh - 6, y))
      });
    }

    function subdivide(pts, x0, y0, x1, y1, depth) {
      if (pts.length <= 2 || depth >= 6 || x1 - x0 < 20 || y1 - y0 < 20) {
        leaves.push({ x0: x0, y0: y0, x1: x1, y1: y1, depth: depth });
        return;
      }
      var vertical = x1 - x0 >= y1 - y0;
      var sorted = pts.slice().sort(function (p, q) {
        return vertical ? p.x - q.x : p.y - q.y;
      });
      var mid = Math.floor(sorted.length / 2);
      var pivot = sorted[mid];
      var cx = (x0 + x1) * 0.5;
      var cy = (y0 + y1) * 0.5;
      var diagRank = ((bx + bw - cx) / bw + (cy - by) / bh) * 0.5;

      if (vertical) {
        splits.push({ x0: pivot.x, y0: y0, x1: pivot.x, y1: y1, depth: depth, diagRank: diagRank });
        subdivide(sorted.slice(0, mid), x0, y0, pivot.x, y1, depth + 1);
        subdivide(sorted.slice(mid), pivot.x, y0, x1, y1, depth + 1);
      } else {
        splits.push({ x0: x1, y0: pivot.y, x1: x0, y1: pivot.y, depth: depth, diagRank: diagRank });
        subdivide(sorted.slice(0, mid), x0, y0, x1, pivot.y, depth + 1);
        subdivide(sorted.slice(mid), x0, pivot.y, x1, y1, depth + 1);
      }
    }

    subdivide(points, bx, by, bx + bw, by + bh, 0);
  }

  function renderFrame(now) {
    var ctx = resize();
    var w = logicalW;
    var h = logicalH;
    var key = w + 'x' + h + ':' + seed;
    if (builtKey !== key) {
      build(w, h);
      builtKey = key;
    }

    var pal = getPalette();
    ctx.clearRect(0, 0, w, h);

    var pad = 10;
    var bottomPad = 20;
    var bx = pad;
    var by = pad;
    var bw = w - pad * 2;
    var bh = h - pad - bottomPad;

    var elapsed = reducedMotion ? 10 : (now - startTime) / 1000;
    var reveal = elapsed * 2.4;

    var qw = bw * 0.24;
    var qh = bh * 0.30;
    var qcx, qcy;
    var sweepAlpha = 1;

    if (pointer.active) {
      qcx = pointer.x;
      qcy = pointer.y;
    } else if (reducedMotion) {
      qcx = bx + bw * 0.44;
      qcy = by + bh * 0.56;
    } else {
      var cycle = ((Math.max(0, elapsed - 1.5) * 0.115) % 1);
      var moveT;
      if (cycle < 0.80) {
        var u = cycle / 0.80;
        moveT = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
        sweepAlpha = 1;
      } else if (cycle < 0.90) {
        moveT = 1;
        sweepAlpha = 1 - (cycle - 0.80) / 0.10;
      } else {
        moveT = 0;
        sweepAlpha = (cycle - 0.90) / 0.10;
      }
      qcx = bx + bw * (0.85 - moveT * 0.70);
      qcy = by + bh * (0.18 + moveT * 0.64);
    }

    var qx0 = Math.max(bx, Math.min(bx + bw - qw, qcx - qw * 0.5));
    var qy0 = Math.max(by, Math.min(by + bh - qh, qcy - qh * 0.5));
    var qx1 = qx0 + qw;
    var qy1 = qy0 + qh;

    var queryFade = reducedMotion
      ? 1
      : Math.max(0, Math.min(1, (elapsed - 1.45) / 0.75)) * sweepAlpha;

    var touched = 0;
    if (queryFade > 0.01) {
      ctx.fillStyle = pal.vermilionFill;
      ctx.globalAlpha = queryFade;
      for (var li = 0; li < leaves.length; li++) {
        var lf = leaves[li];
        if (!(lf.x1 < qx0 || lf.x0 > qx1 || lf.y1 < qy0 || lf.y0 > qy1)) {
          touched++;
          ctx.fillRect(lf.x0, lf.y0, lf.x1 - lf.x0, lf.y1 - lf.y0);
        }
      }
      ctx.globalAlpha = 1;
    }

    // Outer frame
    ctx.strokeStyle = pal.inkDeep;
    ctx.lineWidth = 1.5;
    ctx.globalAlpha = 0.86;
    ctx.strokeRect(bx, by, bw, bh);

    // Recursive orthogonal splits cascading Upper-Right -> Bottom-Left
    for (var si = 0; si < splits.length; si++) {
      var s = splits[si];
      var startAt = s.depth * 0.30 + s.diagRank * 1.05;
      var p = reducedMotion ? 1 : Math.max(0, Math.min(1, (reveal - startAt) / 0.70));
      if (p <= 0) continue;
      ctx.beginPath();
      ctx.moveTo(s.x0, s.y0);
      ctx.lineTo(s.x0 + (s.x1 - s.x0) * p, s.y0 + (s.y1 - s.y0) * p);
      ctx.strokeStyle = s.depth < 2 ? pal.inkDeep : pal.ink;
      ctx.lineWidth = Math.max(0.65, 1.75 - s.depth * 0.22);
      ctx.globalAlpha = Math.max(0.28, 0.82 - s.depth * 0.10);
      ctx.stroke();
    }

    // Data points
    for (var pi = 0; pi < points.length; pi++) {
      var pt = points[pi];
      var inside =
        queryFade > 0.05 && pt.x >= qx0 && pt.x <= qx1 && pt.y >= qy0 && pt.y <= qy1;
      ctx.fillStyle = inside ? pal.vermilion : pal.ink;
      ctx.globalAlpha = inside ? 0.95 * queryFade : 0.44;
      var sz = inside ? 4.2 : 3.0;
      ctx.fillRect(pt.x - sz * 0.5, pt.y - sz * 0.5, sz, sz);
    }

    // Vermilion query window + subtle partition readout
    if (queryFade > 0.01) {
      ctx.strokeStyle = pal.vermilion;
      ctx.lineWidth = 1.6;
      ctx.globalAlpha = 0.92 * queryFade;
      ctx.strokeRect(qx0, qy0, qw, qh);

      ctx.font = '500 11px "JetBrains Mono", ui-monospace, monospace';
      ctx.fillStyle = pal.ink;
      ctx.globalAlpha = 0.62 * Math.min(1, (elapsed - 1.45) / 0.75);
      ctx.fillText(touched + ' / ' + leaves.length + ' partitions scanned', bx, by + bh + 15);
    }

    ctx.globalAlpha = 1;
  }

  function tick(now) {
    if (!inView || document.hidden) {
      rafId = 0;
      return;
    }
    renderFrame(now);
    if (!reducedMotion) {
      rafId = requestAnimationFrame(tick);
    } else {
      rafId = 0;
    }
  }

  function startLoop() {
    if (reducedMotion) {
      renderFrame(performance.now());
      return;
    }
    if (!rafId && inView && !document.hidden) {
      rafId = requestAnimationFrame(tick);
    }
  }

  canvas.addEventListener('pointermove', function (e) {
    var r = canvas.getBoundingClientRect();
    pointer = { x: e.clientX - r.left, y: e.clientY - r.top, active: true };
    if (reducedMotion) renderFrame(performance.now());
  });

  canvas.addEventListener('pointerleave', function () {
    pointer.active = false;
    if (reducedMotion) renderFrame(performance.now());
  });

  canvas.addEventListener('click', function () {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    startTime = performance.now();
    builtKey = '';
    if (reducedMotion) renderFrame(startTime);
    else startLoop();
  });

  if (window.ResizeObserver && canvas.parentElement) {
    new ResizeObserver(function () {
      var r = canvas.parentElement.getBoundingClientRect();
      var nw = Math.max(260, Math.min(1040, Math.round(r.width || 520)));
      var nh = Math.max(154, Math.min(616, Math.round(r.height || Math.round(nw * 616 / 1040))));
      if (nw !== logicalW || nh !== logicalH) {
        renderFrame(performance.now());
      }
    }).observe(canvas.parentElement);
  }

  if (window.IntersectionObserver) {
    new IntersectionObserver(
      function (entries) {
        inView = entries[0] && entries[0].isIntersecting;
        if (inView) startLoop();
      },
      { threshold: 0.05 }
    ).observe(canvas);
  }

  if (window.MutationObserver) {
    new MutationObserver(function () {
      renderFrame(performance.now());
    }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  }

  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) startLoop();
  });

  startLoop();
})();
