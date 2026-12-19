const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const { machines, pack } = window.ELITE, up = document.body.dataset.up, params = new URLSearchParams(location.search);
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const photo = k => `${up}assets/img/${k}.webp`, link = k => `${up}products/${k}.html`;
const press = (list, on) => list.forEach(b => b.setAttribute('aria-pressed', b === on));

/* Shortlist: kept in this browser, shared by every page */
const KEY = 'elite-shortlist', MAX = 4;
let list = [];
const load = () => { try { list = JSON.parse(localStorage.getItem(KEY) || '[]').filter(k => Object.hasOwn(machines, k)).slice(0, MAX); } catch { list = []; } };
load();
const tray = $('.tray');
function setList(next) { list = next; try { localStorage.setItem(KEY, JSON.stringify(list)); } catch { /* private mode: lasts for this page */ } showList(); }
function toggle(k) {
  if (list.includes(k)) return setList(list.filter(x => x !== k));
  if (list.length >= MAX) { $('p', tray).textContent = `You can shortlist up to ${MAX}. Remove one to add another.`; return; }
  setList([...list, k]);
}
function showList() {
  $$('[data-pick]').forEach(b => { const on = list.includes(b.dataset.pick); b.setAttribute('aria-pressed', on); b.textContent = on ? 'On your shortlist' : 'Add to shortlist'; b.setAttribute('aria-label', `${b.textContent}: ${machines[b.dataset.pick].name}`); });
  tray.hidden = !list.length; document.body.classList.toggle('has-tray', !!list.length);
  $('ul', tray).innerHTML = list.map(k => `<li><button type="button" data-drop="${k}" aria-label="Remove ${esc(machines[k].name)}"><img src="${photo(k)}" alt=""></button></li>`).join('');
  $('p', tray).textContent = list.length === 1 ? '1 machine shortlisted' : `${list.length} machines shortlisted`;
  $('[data-open=compare]', tray).hidden = list.length < 2;
  const chips = $('.chips'); if (chips) chips.innerHTML = list.map(k => `<li>${esc(machines[k].name)}<button type="button" data-drop="${k}" aria-label="Remove ${esc(machines[k].name)}">✕</button></li>`).join('');
  drawCompare();
}
function drawCompare() {
  const row = (label, f) => `<tr><th scope="row">${label}</th>${list.map(k => `<td>${f(machines[k], k)}</td>`).join('')}</tr>`;
  $('.cmp').innerHTML = `<table><thead><tr><td></td>${list.map(k => `<th scope="col"><img src="${photo(k)}" alt=""><a href="${link(k)}">${esc(machines[k].name)}</a></th>`).join('')}</tr></thead><tbody>${
    row('Job', m => esc(m.job)) + row('Best for', m => esc(m.best)) + row('How it works', m => esc(m.how)) + row('Key points', m => `<ul>${m.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul>`) + row('', (m, k) => `<button type="button" data-drop="${k}">Remove</button>`)}</tbody></table>`;
  if (list.length < 2 && $('#compare').open) $('#compare').close();
}
document.addEventListener('click', e => {
  const p = e.target.closest('[data-pick]'), d = e.target.closest('[data-drop]'), o = e.target.closest('[data-open]');
  if (p) toggle(p.dataset.pick);
  if (d) setList(list.filter(k => k !== d.dataset.drop));
  if (o) { setMenu(false); $('#' + o.dataset.open).showModal(); if (o.dataset.open === 'search') find(); }
  if (e.target.tagName === 'DIALOG') e.target.close();
});
addEventListener('storage', e => { if (e.key === KEY) { load(); showList(); } });
if (Object.hasOwn(machines, params.get('add') || '') && !list.includes(params.get('add'))) setList([params.get('add'), ...list].slice(0, MAX)); else showList();

/* The shortlist bar steps aside where it would cover the line controls or the enquiry form */
const covered = new Set();
const trayWatch = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) covered.add(e.target); else covered.delete(e.target); });
  tray.classList.toggle('away', covered.size > 0);
});
$$('.ctrl, #contact').forEach(x => trayWatch.observe(x));

/* Search */
const q = $('#q');
function find() {
  const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
  const hits = Object.entries(machines).filter(([, m]) => { const t = `${m.name} ${m.line} ${m.job} ${m.best} ${m.how} ${m.words} ${m.points.join(' ')}`.toLowerCase(); return words.every(w => t.includes(w.replace(/(?<=..)s$/, ''))); });
  $('.results').innerHTML = hits.map(([k, m]) => `<a href="${link(k)}"><img src="${photo(k)}" alt=""><span><b>${esc(m.name)}</b>${esc(m.line)}</span></a>`).join('') ||
    `<p>No machine matches “${esc(q.value)}”. <a href="https://wa.me/${document.body.dataset.wa}?text=${encodeURIComponent('Hello, I am looking for: ' + q.value)}">Ask us on WhatsApp</a></p>`;
}
q.addEventListener('input', find);
q.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); $('.results a')?.click(); } });
document.addEventListener('keydown', e => { if (e.key === '/' && !e.target.closest('input,textarea,select,dialog')) { e.preventDefault(); $('#search').showModal(); find(); } });

/* Header menus */
const nav = $('#nav'), menu = $('.menu'), mega = $('#mega'), megaBtn = $('.megabtn');
const setMega = v => { mega.hidden = !v; megaBtn.setAttribute('aria-expanded', v); };
const setMenu = v => { nav.classList.toggle('open', v); menu.setAttribute('aria-expanded', v); menu.textContent = v ? 'Close' : 'Menu'; if (!v) setMega(false); };
menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
megaBtn.addEventListener('click', () => setMega(mega.hidden));
$$('#nav a').forEach(a => a.addEventListener('click', () => setMenu(false)));
document.addEventListener('click', e => { if (!e.target.closest('header')) setMenu(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !mega.hidden) { setMega(false); megaBtn.focus(); } });

/* Catalogue filter */
const jobs = $$('.jobs button');
jobs.forEach(b => b.addEventListener('click', () => {
  const go = () => { press(jobs, b); $$('.card[data-job]').forEach(c => { c.hidden = b.dataset.job !== 'all' && c.dataset.job !== b.dataset.job; }); };
  document.startViewTransition && !still ? document.startViewTransition(go) : go();
}));
const still = matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Machine finder */
const packs = $$('[data-pack]');
if (packs.length) {
  let p = 0;
  const show = n => {
    const [k, why] = pack[p][n], m = machines[k];
    $('.match figure').innerHTML = `<img src="${photo(k)}" alt="${esc(m.name)}">`;
    $('.say h3').textContent = m.name; $('.say p').textContent = why; $('.say .btn').href = link(k); $('.say [data-pick]').dataset.pick = k;
    $('.alts').innerHTML = pack[p].length > 1 ? pack[p].map(([x], i) => `<button type="button" data-alt="${i}" aria-pressed="${i === n}"><img src="${photo(x)}" alt="">${esc(machines[x].name)}</button>`).join('') : '';
    showList();
  };
  packs.forEach((b, i) => b.addEventListener('click', () => { p = i; press(packs, b); show(0); }));
  $('.alts').addEventListener('click', e => { const b = e.target.closest('[data-alt]'); if (b) { const n = +b.dataset.alt; show(n); $(`[data-alt="${n}"]`).focus(); } });
  show(0);
}

/* Industry tabs */
const tabs = $$('[role=tab]');
const openTab = t => { tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; $('#' + x.getAttribute('aria-controls')).hidden = !on; }); };
tabs.forEach((t, i) => {
  t.addEventListener('click', () => openTab(t));
  t.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); const n = tabs[(i + d + tabs.length) % tabs.length]; openTab(n); n.focus(); } });
});

/* Testimonials */
const names = $$('[data-quote]');
names.forEach((b, i) => b.addEventListener('click', () => { press(names, b); $$('.qs blockquote').forEach((x, j) => { x.hidden = i !== j; }); }));

/* Product photo: follow the mouse to look closer */
const zoom = $('[data-zoom]');
if (zoom && matchMedia('(hover:hover)').matches) {
  zoom.addEventListener('mousemove', e => { const r = zoom.getBoundingClientRect(); zoom.style.setProperty('--ox', (e.clientX - r.left) / r.width * 100 + '%'); zoom.style.setProperty('--oy', (e.clientY - r.top) / r.height * 100 + '%'); zoom.classList.add('on'); });
  zoom.addEventListener('mouseleave', () => zoom.classList.remove('on'));
}

/* 3D line controls */
window.startLine = (create, stage) => {
  const play = $('#play'), scrub = $('#scrub'), whole = $('#whole'), stations = $$('[data-station]');
  const ranges = { shrink: [0, 5.4], tape: [5.4, 11.4], strap: [11.4, 17], stretch: [17, 27] };
  const seeIt = $('#seeit'), hero = $('.hero');
  let line, shown = null;
  const pickStation = k => { line.focus(line.state.focus === k ? null : k); };
  line = create(stage, { still, onPick: k => pickStation(k), onTime(f, s) {
    if (document.activeElement !== scrub || s.playing) scrub.value = f * 1000;
    scrub.style.setProperty('--f', f * 100 + '%');
    play.classList.toggle('paused', !s.playing); play.setAttribute('aria-label', s.playing ? 'Pause the line' : 'Play the line'); whole.hidden = seeIt.hidden = !s.focus; hero.classList.toggle('zoomed', !!s.focus);
    if (s.focus && shown !== s.focus) { shown = s.focus; const k = $(`[data-station=${shown}]`).dataset.machine; seeIt.href = link(k); seeIt.textContent = 'See this machine'; seeIt.setAttribute('aria-label', 'See this machine: ' + machines[k].name); }
    stations.forEach(b => { const r = ranges[b.dataset.station]; b.classList.toggle('now', f * 27 >= r[0] && f * 27 < r[1]); b.setAttribute('aria-pressed', s.focus === b.dataset.station); });
  } });
  stations.forEach(b => b.addEventListener('click', () => pickStation(b.dataset.station)));
  play.addEventListener('click', () => line.toggle());
  whole.addEventListener('click', () => line.focus(null));
  scrub.addEventListener('input', () => line.seek(scrub.value / 1000));
  if (ranges[params.get('station')]) line.focus(params.get('station'));
};

/* Enquiry: there is no server, so this opens WhatsApp or an email with the message written */
const form = $('#enquiry');
if (form) {
  const adder = $('#addmachine');
  adder.addEventListener('change', () => { if (adder.value && !list.includes(adder.value)) toggle(adder.value); adder.value = ''; });
  form.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(form), get = k => (d.get(k) || '').trim();
    const text = ['Enquiry for Elite Pack India', 'Name: ' + get('name'), 'Phone: ' + get('phone'), 'Machines: ' + (list.map(k => machines[k].name).join(', ') || 'Not sure yet'), get('message') && 'What we pack: ' + get('message')].filter(Boolean).join('\n');
    if (e.submitter?.value === 'email') location.href = `mailto:${document.body.dataset.email}?subject=${encodeURIComponent('Machine enquiry from ' + get('name'))}&body=${encodeURIComponent(text)}`;
    else window.open(`https://wa.me/${document.body.dataset.wa}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
  });
}
