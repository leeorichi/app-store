const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync('index.html', 'utf8');
const start = html.indexOf('    let archiveLoading =');
const end = html.indexOf('    // Language Controller', start);
assert(start >= 0 && end > start);
const rows = [], events = {}, requests = [], queue = [];
const status = { textContent: '' }, refresh = {};
function card() {
  const fields = new Map();
  return { dataset: {}, querySelector(key) { if (!fields.has(key)) fields.set(key, {}); return fields.get(key); }, remove() { const index = rows.indexOf(this); if (index >= 0) rows.splice(index, 1); } };
}
const grid = { querySelectorAll() { return rows.slice(); }, appendChild(fragment) { rows.push(...fragment.children); } };
const document = {
  hidden: false, documentElement: { lang: 'vi' },
  getElementById(id) { return { appsGrid: grid, archiveStatus: status, archiveRefresh: refresh }[id]; },
  createElement() { return card(); },
  createDocumentFragment() { return { children: [], appendChild(item) { this.children.push(item); } }; },
  addEventListener(event, callback) { events[event] = callback; }
};
const item = name => ({ name: name + '.apk', appName: name, versionName: '1', packageName: 'com.example.' + name, download_url: 'https://example.test/' + name });
queue.push([item('one')]);
const context = {
  document, activeFilter: 'archive', window: { addEventListener(event, callback) { events[event] = callback; } },
  setInterval(callback) { events.timer = callback; }, applyAppFilters() {},
  async fetch(url, options) { requests.push({ url, options }); return { ok: true, async json() { return queue.shift(); } }; }
};
vm.createContext(context);
vm.runInContext(html.slice(start, end), context);
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(rows.length, 1);
  queue.push([item('one'), item('two')]); await context.loadArchiveCards(true); assert.equal(rows.length, 2);
  queue.push([item('two')]); await context.loadArchiveCards(true); assert.equal(rows.length, 1);
  assert.equal(rows[0].querySelector('.app-name').textContent, 'two');
  queue.push({ invalid: true }); await context.loadArchiveCards(true); assert.equal(rows.length, 1);
  assert(status.textContent.includes('Chưa đồng bộ'));
  assert(requests.every(x => x.url.includes('?t=') && x.options.cache === 'no-store'));
  assert.equal(refresh.disabled, false);
  assert(events.timer && events.focus && events.visibilitychange);
  console.log('Archive refresh: add/delete, no duplicates, keep last good data, cache busting and refresh triggers passed.');
})().catch(error => { console.error(error); process.exitCode = 1; });
