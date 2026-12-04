// Run: node tracker/check_writes.js (needs Node and Playwright). Prints GREEN when a tick keeps the coach's gates and hours.
// RED/GREEN check for review finding 2: the page must not overwrite fields it didn't change.
const { chromium } = require('playwright');
const mock = `
(() => {
  const store = { 'fde/progress': { start: '2026-11-30', done: {}, gates: {}, hours: {} }, 'fde/private': { targets: [], applications: [], notes: '' } };
  const subs = {}; let mute = false;
  const snap = p => ({ exists: p in store, data: () => JSON.parse(JSON.stringify(store[p])), metadata: { fromCache: false, hasPendingWrites: false } });
  const notify = p => { if (!mute) (subs[p] || []).forEach(f => f(snap(p))); };
  const merge = (a, b) => { for (const [k, v] of Object.entries(b)) { if (v && typeof v === 'object' && !Array.isArray(v) && a[k] && typeof a[k] === 'object' && !Array.isArray(a[k])) merge(a[k], v); else a[k] = v; } return a; };
  const db = { doc: p => ({
    set: async d => { store[p] = JSON.parse(JSON.stringify(d)); notify(p); },
    update: async d => { if (!(p in store)) throw { code: 'invalid_argument' }; merge(store[p], JSON.parse(JSON.stringify(d))); notify(p); },
    onSnapshot: next => { (subs[p] = subs[p] || []).push(next); setTimeout(() => next(snap(p)), 30); return () => {}; },
  }) };
  window.__store = store;
  window.__external = (p, patch) => { mute = true; merge(store[p], patch); };  // coach write the page hasn't heard about yet
  window.__unmute = () => { mute = false; };
  window.claude = { use: async n => n === 'db' ? db : n === 'user' ? { isOwner: async () => true } : null };
})();`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(mock);
  await p.goto('file://' + require('path').resolve(__dirname, 'index.html'));
  await p.waitForTimeout(300);
  await p.evaluate(() => window.__external('fde/progress', { gates: { 1: { passed: true, date: '2026-12-04', note: 'coach' } }, hours: { coach1: { date: '2026-12-04', hours: 2, note: 'fde-end' } } }));
  await p.evaluate(() => window.__unmute());
  await p.check('#c-W01-2'); await p.waitForTimeout(150);
  const s = await p.evaluate(() => window.__store['fde/progress']);
  const ok = s.gates[1]?.passed === true && s.hours.coach1?.hours === 2 && !!s.done['W01-2'];
  console.log(ok ? 'GREEN' : 'RED', JSON.stringify(s), errs);
  await b.close(); process.exit(ok ? 0 : 1);
})();
