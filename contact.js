// 문의 글을 /api/contact(Cloudflare Worker)로 보낸다. 실패해도 쓴 글은 그대로 남는다.
(() => {
  const form = document.getElementById('ask');
  const status = form.querySelector('.status');
  const button = form.querySelector('button[type="submit"]');
  const type = form.elements.type;
  const i = new URLSearchParams(location.search).get('type');
  if (i !== null && type.options[i]) type.selectedIndex = i;

  form.addEventListener('submit', async e => {
    e.preventDefault();
    button.disabled = true;
    status.textContent = form.dataset.sending;
    let ok = false;
    try {
      const res = await fetch(form.dataset.api, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(Object.fromEntries(new FormData(form))),
      });
      ok = res.ok && (await res.json()).ok === true;
    } catch (err) { /* 연결 실패는 아래 안내로 */ }
    status.textContent = ok ? form.dataset.sent : form.dataset.fail;
    if (ok) { form.elements.body.value = ''; }
    button.disabled = false;
  });
})();
