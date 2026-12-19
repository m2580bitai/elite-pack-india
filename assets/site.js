const nav = document.querySelector('nav'), menu = document.querySelector('.menu');
const setMenu = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

const jobs = document.querySelectorAll('.jobs button');
jobs.forEach(b => b.addEventListener('click', () => {
  jobs.forEach(x => x.setAttribute('aria-pressed', x === b));
  document.querySelectorAll('.card[data-job]').forEach(c => { c.hidden = b.dataset.job !== 'all' && c.dataset.job !== b.dataset.job; });
}));

// The site has no server: the form opens WhatsApp or an email with the enquiry already written.
const form = document.querySelector('#enquiry');
if (form) {
  const wanted = new URLSearchParams(location.search).get('machine');
  if (wanted && [...form.machine.options].some(o => o.value === wanted)) form.machine.value = wanted;
  form.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(form), get = k => (d.get(k) || '').trim();
    const text = ['Enquiry for Elite Pack India', 'Name: ' + get('name'), 'Phone: ' + get('phone'),
      'Machine: ' + get('machine'), get('message') && 'Requirement: ' + get('message')].filter(Boolean).join('\n');
    if (e.submitter && e.submitter.value === 'email') {
      location.href = 'mailto:' + form.dataset.email + '?subject=' + encodeURIComponent('Enquiry: ' + get('machine')) + '&body=' + encodeURIComponent(text);
    } else {
      window.open('https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    }
  });
}
