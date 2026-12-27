// 문의 글을 메일 창으로 옮긴다. 홈페이지는 아무것도 저장하거나 보내지 않는다.
(() => {
  const form = document.getElementById('ask');
  const status = form.querySelector('.status');
  const to = form.dataset.to;
  const type = form.elements.type;
  const i = new URLSearchParams(location.search).get('type');
  if (i !== null && type.options[i]) type.selectedIndex = i;

  const text = () => {
    const who = form.elements.who.value.trim();
    return form.elements.body.value.trim() + (who ? '\n\n' + who : '');
  };
  const copy = (value, done) =>
    navigator.clipboard.writeText(value).then(
      () => { status.textContent = done; },
      () => { status.textContent = form.dataset.fail; });

  // 주소가 너무 길면 메일 창이 글을 자르거나 안 열린다
  const LIMIT = { app: 1800, gmail: 7000 };
  const url = (go, subject, body) => go === 'app'
    ? `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body.replace(/\n/g, '\r\n'))}`
    : `https://mail.google.com/mail/?view=cm&fs=1&to=${encodeURIComponent(to)}&su=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

  form.addEventListener('submit', e => {
    e.preventDefault();
    const go = (e.submitter && e.submitter.dataset.go) || 'app';
    const subject = `[studiokkiho.com] ${type.value}`;
    let link = url(go, subject, text());
    status.textContent = '';
    if (link.length > LIMIT[go]) {
      copy(text(), form.dataset.long);
      link = url(go, subject, '');
    }
    if (go === 'gmail') window.open(link, '_blank', 'noopener');
    else location.href = link;
  });

  document.querySelectorAll('[data-go="copy"], [data-go="addr"]').forEach(b =>
    b.addEventListener('click', () => {
      if (b.dataset.go === 'addr') return copy(to, form.dataset.done);
      if (form.reportValidity()) copy(text(), form.dataset.done);
    }));
})();
