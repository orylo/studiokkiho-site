// studiokkiho.com/api/contact : 문의 폼을 메일로 전달한다.
// 바인딩: EMAIL (Send Email, 받는 곳은 아래 TO 하나만)
const TO = 'studiokkiho@gmail.com';
const FROM = 'form@studiokkiho.com';
const ORIGINS = ['https://studiokkiho.com', 'https://www.studiokkiho.com'];

const reply = (status, ok) => new Response(JSON.stringify({ ok }), {
  status,
  headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
});
const line = (v, max) => String(v ?? '').replace(/[\r\n\t]+/g, ' ').trim().slice(0, max);

export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return reply(405, false);
    if (!ORIGINS.includes(request.headers.get('Origin'))) return reply(403, false);
    const raw = await request.text();
    if (raw.length > 40000) return reply(413, false);
    let data;
    try { data = JSON.parse(raw); } catch { return reply(400, false); }
    if (!data || typeof data !== 'object') return reply(400, false);
    if (data.website) return reply(200, true); // 숨은 칸을 채운 건 자동 글

    const email = line(data.email, 200);
    const body = String(data.body ?? '').trim();
    if (!/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(email) || !body || body.length > 5000) return reply(400, false);
    const who = line(data.who, 60);
    const type = line(data.type, 60);

    try {
      await env.EMAIL.send({
        to: TO,
        from: FROM,
        replyTo: email,
        subject: `[studiokkiho.com] ${type}${who ? ' · ' + who : ''}`,
        text: `${body}\n\n이름: ${who || '(없음)'}\n답장 받을 메일: ${email}`,
      });
    } catch (err) {
      console.log('send failed', err.code || err.name);
      return reply(502, false);
    }
    return reply(200, true);
  },
};
