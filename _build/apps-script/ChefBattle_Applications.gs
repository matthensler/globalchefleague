/**
 * Chef Battle chef applications -> Google Sheet + Google Drive, with an email alert to the team.
 * Applicants do not receive an email.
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
 * Each event gets its own tab (e.g. "Fox Cities").
 * Headshots are saved to a Google Drive folder named "Chef Battle Headshots" (one subfolder per event),
 * and the Sheet's Headshot column links to each photo.
 */
// Team alert: who gets an email when a chef submits an application. Add or remove addresses as needed.
// (Applicants do NOT get an email.)
var ALERT_EMAILS = [
  'hello@globalchefleague.com',
  'matt@globalchefleague.com',
  'charmin@globalchefleague.com'
];
var HEADSHOT_FOLDER = 'Chef Battle Headshots';    // Drive folder for uploaded headshots (created automatically)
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

  // Alert the team (applicants get no email)
  try {
    var lines = FIELDS.map(function (f) { return f[1] + ': ' + clean_(p[f[0]]); }).join('\n');
    MailApp.sendEmail({
      to: ALERT_EMAILS.join(','),
      replyTo: p.email,
      subject: 'New chef application: ' + (p.event || 'Chef Battle') + ' (' + p.name + ')',
      body: lines + '\n\nAll applications: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl()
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
