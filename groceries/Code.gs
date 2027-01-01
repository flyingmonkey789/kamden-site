/**
 * Meals and groceries: Google Apps Script backend for /groceries and /home-assistant.
 *
 * Setup: new Google Sheet > Extensions > Apps Script, replace everything with this file, save,
 * run "setup" once, then Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone).
 * To change it later use Deploy > Manage deployments > Edit > New version, which keeps the same link.
 *
 *   GET  ?action=list
 *   POST ?action=sync   body: { ops: [
 *          { op: 'add', id, list: 'meal' | 'food', text, done, pos },
 *          { op: 'set', id, text?, done?, pos? },
 *          { op: 'del', id } ] }
 * Both reply { ok: true, items: [...] }. Repeating an op is harmless, so a page can safely retry.
 */
var TAB = 'Lists';
var HEADERS = ['id', 'list', 'text', 'done', 'pos'];
var MAX_TEXT = 200;
var MAX_ROWS = 1000;

/** Run once from the editor to approve access and create the tab. */
function setup() {
  tab_();
  Logger.log('Ready. Now choose Deploy > New deployment.');
}

function doGet(e) {
  return reply_(function () {
    if (action_(e) !== 'list') throw new Error('Unknown action');
    return read_(tab_());
  });
}

function doPost(e) {
  return reply_(function () {
    if (action_(e) !== 'sync') throw new Error('Unknown action');
    var ops = JSON.parse(e.postData.contents).ops;
    if (!Array.isArray(ops)) throw new Error('Missing ops');
    var lock = LockService.getScriptLock();
    lock.waitLock(10000); // two devices saving at once must not overwrite each other
    try {
      var sheet = tab_(), before = read_(sheet), items = apply_(before, ops);
      write_(sheet, items, before.length);
      SpreadsheetApp.flush();
      return items;
    } finally { lock.releaseLock(); }
  });
}

function action_(e) { return e && e.parameter && e.parameter.action; }

function reply_(fn) {
  var out;
  try { out = { ok: true, items: fn() }; }
  catch (err) { out = { ok: false, error: String((err && err.message) || err) }; }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

function tab_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  if (!ss) throw new Error('Open this script from a Google Sheet: Extensions > Apps Script.');
  var sheet = ss.getSheetByName(TAB);
  if (!sheet) {
    sheet = ss.insertSheet(TAB);
    sheet.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]);
    sheet.setFrozenRows(1);
  }
  return sheet;
}

function read_(sheet) {
  var n = sheet.getLastRow() - 1;
  if (n < 1) return [];
  return sheet.getRange(2, 1, n, HEADERS.length).getValues().map(function (r) {
    return { id: String(r[0]), list: String(r[1]), text: String(r[2]), done: String(r[3]).toLowerCase() === 'true', pos: Number(r[4]) || 0 };
  }).filter(function (x) { return x.id; });
}

function write_(sheet, items, oldCount) {
  if (items.length) {
    var rows = items.map(function (x) { return [x.id, x.list, x.text, String(x.done), String(x.pos)]; });
    // Plain text, so Sheets doesn't turn "1/2 onion" into a date
    sheet.getRange(2, 1, rows.length, HEADERS.length).setNumberFormat('@').setValues(rows);
  }
  var extra = sheet.getLastRow() - 1 - items.length;
  if (extra > 0) sheet.getRange(items.length + 2, 1, extra, HEADERS.length).clearContent();
}

/** Bad ops are skipped rather than refused, so one can never block a device's queue. */
function apply_(items, ops) {
  var out = items.slice();
  ops.forEach(function (o) {
    if (!o || typeof o.id !== 'string' || !/^[\w-]{1,64}$/.test(o.id)) return;
    var i = -1;
    out.forEach(function (x, n) { if (x.id === o.id) i = n; });
    if (o.op === 'del') { if (i >= 0) out.splice(i, 1); return; }
    if (o.op === 'add' && i < 0) {
      if ((o.list !== 'meal' && o.list !== 'food') || !clean_(o.text) || out.length >= MAX_ROWS) return;
      out.push({ id: o.id, list: o.list, text: clean_(o.text), done: o.done === true, pos: Number(o.pos) || 0 });
      return;
    }
    if (i < 0 || (o.op !== 'set' && o.op !== 'add')) return; // deleted on another device
    if (clean_(o.text)) out[i].text = clean_(o.text);
    if (typeof o.done === 'boolean') out[i].done = o.done;
    if (isFinite(o.pos) && o.pos !== null) out[i].pos = Number(o.pos);
  });
  return out;
}

function clean_(t) { return String(t === undefined || t === null ? '' : t).replace(/\s+/g, ' ').trim().slice(0, MAX_TEXT); }
