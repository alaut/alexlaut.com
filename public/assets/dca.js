// Monthly contribution C, balance V_n = (V_{n-1} + c_n)(1 + r_n) for monthly returns r_n in upro.csv.
// Constant dollars (default): c_n = C I_n / I_N with I the CPI-U, balance shown as V_n I_N / I_n,
// so every contribution and balance is in dollars of the last month. Nominal: c_n = C, current dollars.
(async () => {
  const box = document.querySelector(".dca"), $ = q => box.querySelector(q), cv = $("canvas"), x = cv.getContext("2d");
  const rows = (await (await fetch(box.dataset.csv)).text()).trim().split("\n").slice(1).map(l => l.split(","));
  const N = rows.length, I = rows.map(r => +r[3]), IN = I[N - 1];
  const month = i => new Date(rows[i][0] + "-15").toLocaleDateString("en-US", { month: "short", year: "numeric" });
  let real = true, F;
  const run = k => { let v = 0; return rows.map((r, i) => { v = (v + (real ? I[i] / IN : 1)) * (1 + +r[k]); return real ? v * IN / I[i] : v; }); };
  const series = () => { F = [rows.map((_, i) => i + 1), run(2), run(1)]; $("#unit").textContent = real ? month(N - 1) + " dollars" : "Current dollars"; };
  const names = ["Paid in", "S&P 500", "UPRO"], start = 53.8; // UPRO begins June 2009
  let t = N - 1, C = 1000, log = false, on = false, last = 0, hover = null, col;
  const at = (f, t) => { const i = Math.floor(t); return i >= N - 1 ? f[N - 1] : f[i] + (f[i + 1] - f[i]) * (t - i); };
  const short = v => "$" + (v >= 1e6 ? +(v / 1e6).toFixed(1) + "M" : v >= 1e3 ? +(v / 1e3).toFixed(1) + "K" : +v.toFixed(1));
  const css = () => { const s = document.createElement("i"); box.append(s); col = {}; for (const k of ["ink", "mut", "line", "cu", "blue", "bg"]) { s.style.color = `var(--${k})`; col[k] = getComputedStyle(s).color; } s.remove(); };
  const draw = () => {
    const w = cv.clientWidth, h = cv.clientHeight, d = devicePixelRatio || 1, n = Math.floor(t);
    cv.width = w * d; cv.height = h * d; x.scale(d, d); x.font = "14px Archivo, system-ui"; x.textBaseline = "middle";
    const L = 50, R = w - 66, T = 10, B = h - 26, xm = Math.max(t, 11), c = [col.mut, col.blue, col.cu];
    const mx = 1.08 * C * Math.max(1.4, ...F.map(f => Math.max(at(f, t), ...f.slice(0, n + 1)))), lo = Math.log(.8 * C);
    const X = i => L + (R - L) * i / xm, Y = v => log ? B - (B - T) * (Math.log(v) - lo) / (Math.log(mx) - lo) : B - (B - T) * v / mx;
    x.fillStyle = col.bg; x.globalAlpha = .6; x.fillRect(L, T, X(Math.min(t, start)) - L, B - T); x.globalAlpha = 1;
    const ticks = [];
    if (log) for (let v = 10 ** Math.ceil(Math.log10(.8 * C)); v < mx; v *= 10) ticks.push(v);
    else { const q = mx / 5, p = 10 ** Math.floor(Math.log10(q)), s = p * [1, 2, 5, 10].find(k => k * p >= q); for (let v = 0; v < mx; v += s) ticks.push(v); }
    x.strokeStyle = col.line; x.fillStyle = col.mut; x.textAlign = "right";
    for (const v of ticks) { x.beginPath(); x.moveTo(L, Y(v)); x.lineTo(R, Y(v)); x.stroke(); x.fillText(short(v), L - 6, Y(v)); }
    x.textAlign = "center"; const st = [1, 2, 5, 10].find(s => (R - L) * 12 * s / xm > 46);
    for (let y = 0; 12 * y <= xm; y += st) x.fillText(2005 + y, X(12 * y), B + 15);
    if (X(Math.min(t, start)) - L > 74) { x.textAlign = "left"; x.fillText("Simulated", L + 6, T + 12); }
    x.lineJoin = "round";
    F.forEach((f, k) => { x.strokeStyle = c[k]; x.lineWidth = k == 2 ? 3 : 2; x.setLineDash(k ? [] : [5, 5]); x.beginPath(); for (let i = 0; i <= n; i++) x.lineTo(X(i), Y(C * f[i])); x.lineTo(X(t), Y(C * at(f, t))); x.stroke(); });
    x.setLineDash([]); x.textAlign = "left";
    const e = F.map((f, k) => ({ k, y: Y(C * at(f, t)) })).sort((a, b) => b.y - a.y);
    let y = B + 8; for (const q of e) { y = Math.min(q.y, y - 17); x.fillStyle = c[q.k]; x.beginPath(); x.arc(X(t), q.y, 4, 0, 7); x.fill(); x.fillStyle = col.ink; x.fillText(names[q.k], X(t) + 8, y); }
    let i = n;
    if (hover !== null) { i = Math.max(0, Math.min(n, Math.round((hover - L) / (R - L) * xm))); x.strokeStyle = col.ink; x.lineWidth = 1; x.beginPath(); x.moveTo(X(i), T); x.lineTo(X(i), B); x.stroke(); }
    ["#paid", "#spx", "#upro"].forEach((q, k) => $(q).textContent = "$" + Math.round(C * F[k][i]).toLocaleString("en-US"));
    $("#when").textContent = month(i);
    $("#t").value = n;
  };
  const set = v => { on = v; $("#play").textContent = v ? "Pause" : t >= N - 1 ? "Play" : "Resume"; if (v) { hover = null; if (t >= N - 1) t = 0; last = performance.now(); requestAnimationFrame(step); } };
  const step = q => { if (!on) return; t = Math.min(N - 1, t + Math.max(0, Math.min(q - last, 50)) * .013); last = q; if (t >= N - 1) set(false); draw(); if (on) requestAnimationFrame(step); };
  $("#play").onclick = () => set(!on);
  $("#log").onclick = e => { log = !log; e.currentTarget.setAttribute("aria-pressed", log); draw(); };
  $("#real").onclick = e => { real = !real; e.currentTarget.setAttribute("aria-pressed", real); series(); draw(); };
  $("#t").max = N - 1; $("#t").oninput = e => { t = +e.target.value; hover = null; set(false); draw(); };
  $("#C").oninput = e => { if (+e.target.value > 0) { C = +e.target.value; draw(); } };
  cv.onpointermove = cv.onpointerdown = e => { if (!on) { hover = e.offsetX; draw(); } };
  cv.onpointerleave = () => { hover = null; if (!on) draw(); };
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => { css(); draw(); });
  series(); css(); new ResizeObserver(draw).observe(cv);
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { o.disconnect(); set(true); } }, { threshold: .5 }).observe(cv);
})();
