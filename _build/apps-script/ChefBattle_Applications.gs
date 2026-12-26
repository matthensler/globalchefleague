/**
 * Chef Battle chef applications -> Google Sheet + email.
 * Receives the "Apply to Compete" form at globalchefleague.com/chef-battle/<city>/compete/
 *
 * SETUP (one time, about 5 minutes):
 * 1. Create a new Google Sheet named "Chef Battle Applications".
 * 2. Extensions > Apps Script. Delete the sample code and paste this whole file. Save.
 * 3. Deploy > New deployment > type "Web app".
 *      Execute as: Me    Who has access: Anyone
 *    Click Deploy, approve the permissions, and copy the Web app URL (ends in /exec).
 * 4. Send that URL to Claude to connect the form.
 *
 * Each event gets its own tab (e.g. "Fox Cities"). New applications also email NOTIFY_EMAIL,
 * and each applicant gets a short confirmation email.
 */
var NOTIFY_EMAIL = 'hello@globalchefleague.com';
var FIELDS = [
  ['name', 'Name'], ['email', 'Email'], ['phone', 'Phone'], ['city', 'City / State'],
  ['business', 'Restaurant / Business'], ['title', 'Title'], ['experience', 'Years Cooking'],
  ['specialty', 'Cuisine / Specialty'], ['competition_experience', 'Competition Experience'],
  ['competition_details', 'Competition Details'], ['why', 'Why Compete'], ['signature_dish', 'Signature Dish'],
  ['instagram', 'Instagram'], ['website', 'Website'], ['photo_link', 'Photo Link'],
  ['membership', 'GCL Membership'], ['available', 'Available'], ['agree', 'Agreed to Terms']
];

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p._gotcha) return json_({ ok: true });                    // spam trap
  if (!p.name || !p.email) return json_({ ok: false, error: 'Missing name or email.' });

  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var event = String(p.event || 'Chef Battle');
    var tabName = event.replace(/^Chef Battle:\s*/, '').slice(0, 90) || 'Applications';
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(tabName) || ss.insertSheet(tabName);
    if (sh.getLastRow() === 0) {
      sh.appendRow(['Submitted', 'Status'].concat(FIELDS.map(function (f) { return f[1]; })));
      sh.setFrozenRows(1);
      sh.getRange(1, 1, 1, FIELDS.length + 2).setFontWeight('bold');
    }
    var row = [new Date(), 'New'].concat(FIELDS.map(function (f) { return clean_(p[f[0]]); }));
    sh.appendRow(row);
  } finally {
    lock.releaseLock();
  }

  var lines = FIELDS.map(function (f) { return f[1] + ': ' + clean_(p[f[0]]); }).join('\n');
  MailApp.sendEmail({
    to: NOTIFY_EMAIL,
    replyTo: p.email,
    subject: 'New chef application: ' + event + ' (' + p.name + ')',
    body: lines + '\n\nAll applications: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl()
  });
  try {
    MailApp.sendEmail({
      to: p.email,
      replyTo: NOTIFY_EMAIL,
      name: 'Global Chef League',
      subject: 'We got your application: ' + event,
      body: 'Hi ' + String(p.name).split(' ')[0] + ',\n\nThanks for applying to compete at ' + event + '! ' +
            'Our team reviews every application, and we\'ll be in touch by email after applications close.\n\n' +
            'Reminder: all competing chefs must be Global Chef League members. Not a member yet? Join at https://www.globalchefleague.com/join/\n\n' +
            'Questions? Just reply to this email.\n\nGlobal Chef League'
    });
  } catch (err) {}
  return json_({ ok: true });
}

function doGet() { return json_({ ok: true, service: 'Chef Battle applications' }); }

function clean_(v) {
  v = (v === undefined || v === null) ? '' : String(v).trim();
  return /^[=+\-@]/.test(v) ? "'" + v : v;   // stop spreadsheet formula injection
}
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
