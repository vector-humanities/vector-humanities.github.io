// SPDX-License-Identifier: GPL-3.0-or-later
// The rhombicuboctahedron from Pacioli's De divina proportione, drawn as a wireframe into every <svg class="solid">.
// data-animate="true": it turns slowly, five points travel its edges, a drag spins it, and spun hard the points are
// thrown off and fall in arcs before returning. Without it, the solid is drawn once, at rest.
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------------------------------------------------------------- geometry

  var A = 1 + Math.SQRT2, verts = [], edges = [];
  [[1, 1, A], [1, A, 1], [A, 1, 1]].forEach(function (b) {
    [1, -1].forEach(function (sx) { [1, -1].forEach(function (sy) { [1, -1].forEach(function (sz) {
      verts.push([b[0] * sx, b[1] * sy, b[2] * sz]);
    }); }); });
  });
  for (var i = 0; i < verts.length; i++) for (var j = i + 1; j < verts.length; j++) {
    var d = Math.hypot(verts[i][0] - verts[j][0], verts[i][1] - verts[j][1], verts[i][2] - verts[j][2]);
    if (Math.abs(d - 2) < 1e-6) edges.push([i, j]);
  }
  var faces = [];
  (function () {
    var ns = [];
    for (var a = 0; a < 3; a++) [1, -1].forEach(function (s) { var n = [0, 0, 0]; n[a] = s; ns.push(n); });
    [[0, 1], [0, 2], [1, 2]].forEach(function (ab) { [1, -1].forEach(function (s1) { [1, -1].forEach(function (s2) {
      var n = [0, 0, 0]; n[ab[0]] = s1; n[ab[1]] = s2; ns.push(n); }); }); });
    [1, -1].forEach(function (x) { [1, -1].forEach(function (y) { [1, -1].forEach(function (z) { ns.push([x, y, z]); }); }); });
    ns.forEach(function (n) {
      var dd = verts.map(function (v) { return n[0] * v[0] + n[1] * v[1] + n[2] * v[2]; });
      var m = Math.max.apply(0, dd);
      faces.push(dd.map(function (x, q) { return Math.abs(x - m) < 1e-6 ? q : -1; }).filter(function (q) { return q >= 0; }));
    });
  })();
  var edgeFaces = edges.map(function (e) {
    return faces.map(function (f, k) { return (f.indexOf(e[0]) >= 0 && f.indexOf(e[1]) >= 0) ? k : -1; }).filter(function (k) { return k >= 0; });
  });
  var incident = verts.map(function (_, q) {
    return edges.map(function (e, n) { return (e[0] === q || e[1] === q) ? n : -1; }).filter(function (n) { return n >= 0; });
  });
  function turn(v, spin, tilt) {
    var x = v[0] * Math.cos(spin) + v[2] * Math.sin(spin), z = -v[0] * Math.sin(spin) + v[2] * Math.cos(spin), y = v[1];
    return [x, y * Math.cos(tilt) - z * Math.sin(tilt), y * Math.sin(tilt) + z * Math.cos(tilt)];
  }
  function el(name, attrs, parent) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  var DIST = 11;

  // ---------------------------------------------------------------- one solid

  function Solid(svg) {
    var C;
    function colours() {
      var css = getComputedStyle(svg);
      C = {
        front: css.getPropertyValue('--solid-front').trim() || '#2f3fae',
        back: css.getPropertyValue('--solid-back').trim() || '#c5cae9',
        point: css.getPropertyValue('--solid-point').trim() || '#e8452a'
      };
    }
    colours();
    // the colours follow the theme: read them again and redraw when it changes
    function recolour() { colours(); build(); }
    document.addEventListener('vh-theme', recolour);
    if (window.matchMedia) window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', recolour);
    var animate = svg.getAttribute('data-animate') === 'true';
    var W, H, L, g, beams = [], dots = [], trails = [];
    var travellers = [];
    if (animate) for (var tv = 0; tv < 5; tv++) {
      var e0 = Math.floor(Math.random() * edges.length);
      travellers.push({ e: e0, from: edges[e0][0], t: Math.random(), speed: 0.35 + Math.random() * 0.25,
                        state: 'on', fade: 1, x: 0, y: 0, vx: 0, vy: 0, life: 0, wait: 0 });
    }
    function step(tr, dt) {
      tr.t += tr.speed * dt;
      while (tr.t >= 1) {
        var e = edges[tr.e], at = e[0] === tr.from ? e[1] : e[0];
        var next = incident[at].filter(function (n) { return n !== tr.e; });
        tr.e = next[Math.floor(Math.random() * next.length)];
        tr.from = at; tr.t -= 1;
      }
    }
    function build() {
      var r = svg.getBoundingClientRect();
      W = Math.max(16, r.width); H = Math.max(16, r.height);
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      var ps = Math.min(W, H);
      L = { px: W / 2, py: (H - ps) / 2, ps: ps };
      g = el('g', {}, svg);
      beams = edges.map(function () { return el('path', { 'stroke-linecap': 'round' }, g); });
      trails = travellers.map(function () { return el('path', { fill: 'none', stroke: C.point, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g); });
      dots = travellers.map(function () { return el('circle', { fill: C.point }, g); });
      draw(spin, tilt);
    }
    function draw(spin, tilt) {
      var R = verts.map(function (v) { return turn(v, spin, tilt); });
      var P = R.map(function (v) { var f = DIST / (DIST + v[2]); return [v[0] * f, -v[1] * f]; });
      if (!L.sc) {
        var xs = P.map(function (p) { return p[0]; }), ys = P.map(function (p) { return p[1]; });
        var w = Math.max.apply(0, xs) - Math.min.apply(0, xs), h = Math.max.apply(0, ys) - Math.min.apply(0, ys);
        L.sc = Math.min(L.ps * 0.9 / w, L.ps * 0.9 / h);
        L.oy = L.py + L.ps * 0.5 - (Math.min.apply(0, ys) + Math.max.apply(0, ys)) / 2 * L.sc;
      }
      P = P.map(function (p) { return [p[0] * L.sc + L.px, p[1] * L.sc + L.oy]; });
      var u = L.ps / 100, small = L.ps < 120;
      var front = faces.map(function (f) {
        var c = [0, 0, 0];
        f.forEach(function (q) { c[0] += R[q][0]; c[1] += R[q][1]; c[2] += R[q][2]; });
        c = c.map(function (x) { return x / f.length; });
        return c[0] * c[0] + c[1] * c[1] + c[2] * (c[2] + DIST) < 0;
      });
      var seen = edgeFaces.map(function (fs) { return fs.some(function (k) { return front[k]; }); });
      edges.map(function (e, n) { return [n, (R[e[0]][2] + R[e[1]][2]) / 2]; })
        .sort(function (a, b) { return b[1] - a[1]; })
        .forEach(function (o) {
          var e = edges[o[0]], b = beams[o[0]];
          b.setAttribute('d', 'M' + P[e[0]][0].toFixed(1) + ',' + P[e[0]][1].toFixed(1) + ' L' + P[e[1]][0].toFixed(1) + ',' + P[e[1]][1].toFixed(1));
          b.setAttribute('stroke', seen[o[0]] ? C.front : C.back);
          b.setAttribute('stroke-width', (seen[o[0]] ? Math.max(small ? 1.6 : 1.2, 0.9 * u) : Math.max(1, 0.45 * u)).toFixed(2));
          g.appendChild(b);
        });
      travellers.forEach(function (tr, k) {
        var dot = dots[k], op = 0;
        if (tr.state === 'on') {
          var e = edges[tr.e], a = tr.from, b2 = e[0] === a ? e[1] : e[0];
          tr.x = P[a][0] + (P[b2][0] - P[a][0]) * tr.t;
          tr.y = P[a][1] + (P[b2][1] - P[a][1]) * tr.t;
          op = (seen[tr.e] ? 0.85 : 0.3) * tr.fade;
        } else if (tr.state === 'off') {
          op = 0.95 * tr.life;
        }
        var tl = trails[k];
        if (tr.state === 'off' && tr.trail && tr.trail.length > 1) {
          tl.setAttribute('d', 'M' + tr.trail.map(function (q) { return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' L'));
          tl.setAttribute('stroke-width', Math.max(1.2, 0.7 * u).toFixed(2));
          tl.setAttribute('opacity', (0.35 * tr.life).toFixed(3));
        } else tl.setAttribute('d', '');
        g.appendChild(tl);
        dot.setAttribute('cx', tr.x.toFixed(1)); dot.setAttribute('cy', tr.y.toFixed(1));
        dot.setAttribute('r', Math.max(2.2, 1.2 * u).toFixed(2));
        dot.setAttribute('opacity', op.toFixed(3));
        g.appendChild(dot);
      });
    }

    var spin = 0.401, tilt = 0.367, tiltUser = 0, vel = 0, AUTO = 0.12;
    var dragging = false, lastX = 0, lastY = 0, lastT = 0, prev = null, visible = true, running = false;
    function frame(ts) {
      var dt = prev === null ? 0 : Math.min(0.05, (ts - prev) / 1000);
      prev = ts;
      if (!reduce) travellers.forEach(function (tr) { if (tr.state === 'on') step(tr, dt); });
      if (!dragging) {
        vel *= Math.pow(0.12, dt);
        spin += (reduce ? 0 : AUTO) * dt + vel * dt;
        tiltUser *= Math.pow(0.25, dt);
      }
      var lastSpin = frame.spin === undefined ? spin : frame.spin;
      frame.spin = spin;
      draw(spin, tilt + tiltUser + (reduce ? 0 : Math.sin(ts * 0.0004) * 0.03));
      shed(dt, dt > 0 ? Math.abs(spin - lastSpin) / dt : 0);
      var moving = !reduce || dragging || Math.abs(vel) > 0.002 || Math.abs(tiltUser) > 0.002 ||
                   travellers.some(function (tr) { return tr.state !== 'on' || tr.fade < 1; });
      if (visible && moving) requestAnimationFrame(frame); else { running = false; prev = null; }
    }
    function run() { if (!running) { running = true; requestAnimationFrame(frame); } }

    var SHED = 2.4, GRAV = 260, LAUNCH = 0.22, VMAX = 170;
    function shed(dt, omega) {
      if (!dt) return;
      travellers.forEach(function (tr) {
        if (tr.state === 'on') {
          if (tr.lx !== undefined) { tr.vx = (tr.x - tr.lx) / dt; tr.vy = (tr.y - tr.ly) / dt; }
          tr.lx = tr.x; tr.ly = tr.y;
          tr.fade = Math.min(1, tr.fade + dt * 1.5);
          if (omega > SHED && Math.random() < (omega - SHED) * 0.9 * dt) {
            var vx = tr.vx * LAUNCH, vy = tr.vy * LAUNCH, sp = Math.hypot(vx, vy);
            if (sp > VMAX) { vx *= VMAX / sp; vy *= VMAX / sp; }
            tr.vx = vx; tr.vy = vy - 60;
            tr.state = 'off'; tr.life = 1; tr.trail = [[tr.x, tr.y]];
          }
        } else if (tr.state === 'off') {
          tr.vy += GRAV * dt;
          tr.x += tr.vx * dt; tr.y += tr.vy * dt;
          tr.trail.push([tr.x, tr.y]);
          if (tr.trail.length > 40) tr.trail.shift();
          tr.life -= dt * 0.5;
          if (tr.life <= 0) { tr.state = 'wait'; tr.wait = 1 + Math.random() * 2; }
        } else if (omega < 0.6) {
          tr.wait -= dt;
          if (tr.wait <= 0) {
            tr.e = Math.floor(Math.random() * edges.length); tr.from = edges[tr.e][0]; tr.t = Math.random();
            tr.state = 'on'; tr.fade = 0; tr.lx = undefined;
          }
        }
      });
    }

    build();
    if (!animate) return;
    svg.style.cursor = 'grab';
    svg.style.touchAction = 'pan-y';
    svg.addEventListener('pointerdown', function (e) {
      dragging = true; vel = 0; lastX = e.clientX; lastY = e.clientY; lastT = performance.now();
      try { svg.setPointerCapture(e.pointerId); } catch (err) {}
      svg.style.cursor = 'grabbing'; run();
    });
    svg.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      var now = performance.now(), dx = e.clientX - lastX, dy = e.clientY - lastY;
      var k = 3.2 / Math.max(160, L.ps);
      spin += dx * k;
      tiltUser = Math.max(-0.5, Math.min(0.5, tiltUser + dy * k * 0.6));
      vel = 0.8 * vel + 0.2 * (dx * k * 1000 / Math.max(1, now - lastT));
      lastX = e.clientX; lastY = e.clientY; lastT = now;
    });
    function release(e) {
      if (!dragging) return;
      dragging = false; svg.style.cursor = 'grab';
      if (performance.now() - lastT > 80) vel = 0;
      try { svg.releasePointerCapture(e.pointerId); } catch (err) {}
      run();
    }
    svg.addEventListener('pointerup', release);
    svg.addEventListener('pointercancel', release);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) run(); }).observe(svg);
    }
    var rt;
    window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(build, 150); });
    run();
  }

  document.querySelectorAll('svg.solid').forEach(function (s) { new Solid(s); });
})();
