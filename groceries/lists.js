/* Meals and groceries, shared by /groceries and /home-assistant.
   Changes show at once and wait in a saved queue until the Google Sheet has them, so the list works with no signal.
   The repo is public: the sheet link is never stored in this file, only in the browser. */
window.Lists = (() => {
  const KEY = 'lists-link-id', DATA = 'lists.items', QUEUE = 'lists.queue';
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d } catch { return d } };
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)) } catch {} };
  const parseLink = t => { t = String(t || '').trim(); const m = t.match(/\/macros\/s\/([\w-]+)/) || t.match(/#([\w-]+)$/) || t.match(/^([\w-]+)$/); return m && m[1].length >= 30 ? m[1] : '' };
  const tidy = t => String(t).replace(/\s+/g, ' ').trim().slice(0, 200);
  const newId = () => Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);

  let id = '', items = get(DATA, []), queue = get(QUEUE, []), busy = false, again = false, error = '', onChange = () => {}, timer, wait;
  try { id = parseLink(localStorage.getItem(KEY)) } catch {}

  const byOrder = (a, b) => a.pos - b.pos || (a.id < b.id ? -1 : 1);
  function apply(list, ops) {
    const m = new Map(list.map(x => [x.id, { ...x }]));
    for (const { op, ...o } of ops) {
      if (op === 'del') m.delete(o.id);
      else if (m.has(o.id)) Object.assign(m.get(o.id), o);
      else if (op === 'add') m.set(o.id, { done: false, ...o });
    }
    return [...m.values()];
  }
  function change(ops) {
    if (!ops.length) return;
    items = apply(items, ops); queue.push(...ops);
    put(DATA, items); put(QUEUE, queue); onChange();
    clearTimeout(wait); wait = setTimeout(sync, 150); // taps close together go out as one save
  }
  async function call(link, ops) {
    const c = new AbortController(), t = setTimeout(() => c.abort(), 25000);
    try {
      const url = 'https://script.google.com/macros/s/' + link + '/exec?action=' + (ops ? 'sync' : 'list');
      const r = await (await fetch(url, ops ? { method: 'POST', body: JSON.stringify({ ops }), keepalive: true, signal: c.signal } : { cache: 'no-store', signal: c.signal })).json();
      if (!r.ok || !Array.isArray(r.items)) throw new Error(r.error || 'Unexpected reply');
      return r.items;
    } finally { clearTimeout(t) }
  }
  // One request at a time: send what is waiting, or just read. Every reply is the whole list.
  async function sync() {
    if (!id) return;
    if (busy) { again = true; return }
    busy = true; again = false;
    const link = id, sent = queue.slice(0, 200);
    try {
      const fresh = await call(link, sent.length ? sent : null);
      if (link === id) { queue = queue.slice(sent.length); items = apply(fresh, queue); put(DATA, items); put(QUEUE, queue); error = '' }
    } catch { error = 'offline' }
    busy = false; onChange();
    if (!error && (queue.length || again)) sync();
  }
  return {
    start(fn, every) {
      onChange = fn;
      const loop = () => { clearTimeout(timer); timer = setTimeout(() => { if (document.visibilityState === 'visible') sync(); loop() }, every()) };
      loop(); sync(); addEventListener('online', sync);
      document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') sync() });
    },
    sync, parseLink,
    get link() { return id }, get offline() { return !!error }, get waiting() { return queue.length },
    all: list => items.filter(x => x.list === list).sort(byOrder),
    find: k => items.find(x => x.id === k),
    // Adds below the item "after", or at the end
    add(list, text, after, key) {
      text = tidy(text); if (!text) return '';
      const l = this.all(list), i = l.findIndex(x => x.id === after), last = l.length ? l[l.length - 1].pos : 0;
      const pos = i >= 0 && l[i + 1] ? (l[i].pos + l[i + 1].pos) / 2 : last + 1;
      key = key || newId(); change([{ op: 'add', id: key, list, text, done: false, pos }]); return key;
    },
    rename(k, text) { text = tidy(text); const x = this.find(k); if (x && text && x.text !== text) change([{ op: 'set', id: k, text }]) },
    check(k, done) { change([{ op: 'set', id: k, done }]) },
    remove(k) { if (this.find(k)) change([{ op: 'del', id: k }]) },
    clearDone(list) { const gone = this.all(list).filter(x => x.done); change(gone.map(x => ({ op: 'del', id: x.id }))); return gone },
    deleteAll(list) { change(this.all(list).map(x => ({ op: 'del', id: x.id }))) },
    restore(gone) { change(gone.map(x => ({ op: 'add', ...x }))) },
    newId,
    async connect(text) {
      const next = parseLink(text); if (!next) throw new Error("That doesn't look like a script link. Copy the whole link and try again.");
      let fresh; try { fresh = await call(next) } catch { throw new Error("Couldn't connect. Check the link and your connection, then try again.") }
      if (next !== id) queue = [];
      id = next; items = apply(fresh, queue); error = ''; put(DATA, items); put(QUEUE, queue);
      try { localStorage.setItem(KEY, id) } catch {} onChange(); sync();
    },
    disconnect() { id = ''; items = []; queue = []; error = ''; try { [KEY, DATA, QUEUE].forEach(k => localStorage.removeItem(k)) } catch {} onChange() },
    use(link) { if (link === id) return; if (id) { items = []; queue = [] } id = link; try { localStorage.setItem(KEY, id) } catch {} }
  };
})();
