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
 * Each event gets its own tab (e.g. "Fox Cities"). New applications also email everyone in NOTIFY_EMAILS,
 * and each applicant gets a short confirmation email. Alert recipients are in NOTIFY_EMAILS below.
 * Headshots are saved to a Google Drive folder named "Chef Battle Headshots" (one subfolder per event),
 * and the Sheet's Headshot column links to each photo.
 */
// Who gets an email alert for each new application. Add or remove addresses, separated by commas.
var NOTIFY_EMAILS = [
  'hello@globalchefleague.com',
  'matt@globalchefleague.com',
  'charmin@globalchefleague.com'
];
var HEADSHOT_FOLDER = 'Chef Battle Headshots';    // Drive folder for uploaded headshots (created automatically)
var REPLY_TO = 'hello@globalchefleague.com';   // where chefs' replies to the confirmation email go
var FIELDS = [
  ['name', 'Name'], ['email', 'Email'], ['phone', 'Phone'], ['city', 'City / State'],
  ['business', 'Restaurant / Business'], ['title', 'Title'], ['experience', 'Years Cooking'],
  ['specialty', 'Cuisine / Specialty'], ['bio', 'Bio'], ['competition_experience', 'Competition Experience'],
  ['competition_details', 'Competition Details'], ['why', 'Why Compete'],
  ['instagram', 'Instagram'], ['website', 'Website'], ['headshot_url', 'Headshot'], ['photo_link', 'Food Photos Link'],
  ['membership', 'GCL Membership'], ['available', 'Available'], ['agree', 'Agreed to Terms']
];

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p._gotcha) return json_({ ok: true });                    // spam trap
  if (!p.name || !p.email) return json_({ ok: false, error: 'Missing name or email.' });

  // Save the uploaded headshot to Drive and keep its link
  if (p.headshot_data) {
    try {
      var blob = Utilities.newBlob(Utilities.base64Decode(p.headshot_data), p.headshot_type || 'image/jpeg',
        (String(p.name).replace(/[^\w\- ]/g, '').trim() || 'chef') + ' - ' + (p.headshot_name || 'headshot.jpg'));
      p.headshot_url = folder_(HEADSHOT_FOLDER, String(p.event || 'Chef Battle')).createFile(blob).getUrl();
    } catch (err) {
      p.headshot_url = 'Upload failed: ' + err;
    }
  }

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
    to: NOTIFY_EMAILS.filter(function (a) { return a.indexOf('@') > 0; }).join(','),
    replyTo: p.email,
    subject: 'New chef application: ' + event + ' (' + p.name + ')',
    body: lines + '\n\nAll applications: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl()
  });
  try {
    MailApp.sendEmail({
      to: p.email,
      replyTo: REPLY_TO,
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

function folder_(rootName, subName) {
  var it = DriveApp.getFoldersByName(rootName);
  var root = it.hasNext() ? it.next() : DriveApp.createFolder(rootName);
  var sub = root.getFoldersByName(subName);
  return sub.hasNext() ? sub.next() : root.createFolder(subName);
}

function doGet() { return json_({ ok: true, service: 'Chef Battle applications' }); }

function clean_(v) {
  v = (v === undefined || v === null) ? '' : String(v).trim();
  return /^[=+\-@]/.test(v) ? "'" + v : v;   // stop spreadsheet formula injection
}
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
