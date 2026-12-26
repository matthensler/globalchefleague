# Chef Battle market (city) pages — loaded by build.py (exec'd into its namespace).
# One page per city at /chef-battle/<slug>/. Add a city by adding a dict to MARKETS.
#
# events: list of dict(date="SAT · MAR 14, 2027", venue="Venue name, Neighborhood", tickets="https://...", note="")
#         Empty list = "dates coming soon" card with a get-notified button.
# chefs:  member slugs (from MEMBERS in build.py) to show as this city's League Chefs.
# email:  local inbox, e.g. "pittsburgh@globalchefleague.com". None = CONTACT_EMAIL.

MARKETS = [
    dict(slug="pittsburgh", city="Pittsburgh", state="Pennsylvania", st="PA", nickname="the Steel City",
         hero_img="crowd-night.jpg", hero_pos="center",
         intro="From the Strip District to Lawrenceville, Pittsburgh's chefs cook with grit, pride and serious talent. Chef Battle gives them a stage: a live, head-to-head cooking competition in front of a hungry Pittsburgh crowd. Win the city and earn your shot at the World Chef Cup.",
         events=[], chefs=[], email=None),
]

def market_pages():
    for m in MARKETS:
        market_page(m)

def market_page(m):
    from urllib.parse import quote
    city, st = m["city"], m["st"]
    inbox = m.get("email") or CONTACT_EMAIL
    def mail(subject):
        return f"mailto:{inbox}?subject={quote(subject)}"
    notify = mail(f"Chef Battle {city}: notify me")

    # ---- Next battle ----
    if m["events"]:
        rows = "".join(f'''<div class="mk-ev">
  <div class="mk-ev-date">{e(ev["date"])}</div>
  <div><div class="mk-ev-name">Chef Battle {e(city)}</div><div class="muted">{e(ev.get("venue") or "Venue to be announced")}</div>{f'<p class="legal" style="margin-top:6px">{e(ev["note"])}</p>' if ev.get("note") else ""}</div>
  {btn("Get Tickets", ev["tickets"], "primary") if ev.get("tickets") else btn("Get Notified", notify, "secondary")}
</div>''' for ev in m["events"])
        next_block = f'<div class="mk-evs">{rows}</div>'
    else:
        next_block = f'''<div class="mk-soon">
  <div class="mk-soon-l"><span class="badge badge--brand">Coming Soon</span><div class="t">Chef Battle {e(city)}<span class="dot">.</span></div>
  <p>Dates and venue are being locked in now. Be the first to know when tickets go on sale and chef applications open.</p></div>
  {btn("Get Notified", notify, "primary", "lg")}
</div>'''

    # ---- Local League Chefs ----
    local = [c for c in MEMBERS if c["slug"] in m["chefs"]]
    if local:
        cards = "".join(f'''<a class="mk-chef" href="{{R}}chefs/{c["slug"]}/"><div class="mk-chef-pic"><img src="{{R}}{e(c["photo"])}" alt="Chef {e(c["name"])}" style="object-position:{c.get("photo_pos","center 25%")}"></div>
<div class="mk-chef-t">Chef {e(c["name"])}</div><div class="label">{e(c["tagline"] or c["specialty"])}</div></a>''' for c in local)
        chefs_block = f'<div class="mk-chefs">{cards}</div>'
    else:
        chefs_block = f'''<div class="mk-first">
  <div><div class="t">Be One of {e(city)}'s First League Chefs<span class="dot">.</span></div>
  <p>Get your own chef profile, promote your services with no booking commissions, and compete in Chef Battle {e(city)} with no additional entry fees. $25/year.</p></div>
  {btn("Become a League Chef", STRIPE_LINK, "primary", "lg")}
</div>'''

    how = [("01", "The Challenge", "Basket or Pantry Run", "Every battle starts with a twist: a mystery ingredient basket or a race through the pantry, often featuring a sponsor's hero product."),
           ("02", "The Clock", "45 Minutes", "Chefs cook head-to-head in a full kitchen setup, live in front of the crowd."),
           ("03", "The Judges", "The T.A.S.T.E. Score", "Judges score Taste, Appearance, Skill, Technique and Execution."),
           ("04", "The Crowd", "Crowd's Choice", "Attendees taste the dishes and vote for their favorite. The fans are part of the competition.")]
    ways = [("Chefs", "Compete", f"Represent your kitchen and take on {city}'s best. Competing requires an active League Chef membership, with no additional entry fees.", "Become a League Chef", STRIPE_LINK),
            ("Food Fans", "Eat, Watch & Vote", "Get up close to the action, taste the dishes and help crown the Crowd's Choice winner.", "Get Ticket Alerts", notify),
            ("Local Businesses", "Sponsor or Host", f"Put your brand or venue in front of {city}'s food lovers. Sponsorships, product integrations and host venues available.", "Partner With Us", mail(f"Chef Battle {city}: sponsor or host"))]
    wh = "".join(f'<div class="cb-way"><div class="label">{e(a)}</div><div class="t">{e(t)}</div><p>{e(b)}</p>{btn(c, h, "secondary", "sm")}</div>' for a, t, b, c, h in ways)

    faqs = [(f"When is the next Chef Battle {city}?", f"Dates for Chef Battle {city} are being announced soon. Email {inbox} to get notified when tickets go on sale and chef applications open." if not m["events"] else f"See the upcoming Chef Battle {city} dates on this page, along with ticket links."),
            (f"How do I compete in Chef Battle {city}?", "Become a League Chef with Global Chef League ($25/year), then apply to compete. Active members pay no additional Chef Battle entry fees. Competition spots are limited and selection is not guaranteed."),
            ("Do I have to be a professional chef?", "No. Global Chef League membership is open to professional chefs, private chefs, caterers, culinary students and aspiring chefs. Individual competitions may have additional eligibility requirements."),
            (f"What happens if I win in {city}?", f"City champions earn their shot at the World Chef Cup, where one chef takes the title."),
            (f"Can my business sponsor or host Chef Battle {city}?", f"Yes. We work with local restaurants, venues and brands on sponsorships, product integrations and host venues. Email {inbox} to start the conversation.")]
    fq = "".join(f'<details><summary>{e(q)}</summary><p>{faq_a(a)}</p></details>' for q, a in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    ld = [faq_ld]
    for ev in m["events"]:
        if ev.get("iso"):
            ld.append({"@context": "https://schema.org", "@type": "Event", "name": f"Chef Battle {city}", "startDate": ev["iso"],
                       "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                       "location": {"@type": "Place", "name": ev.get("venue") or city, "address": {"@type": "PostalAddress", "addressLocality": city, "addressRegion": st, "addressCountry": "US"}},
                       "organizer": {"@type": "Organization", "name": "Global Chef League", "url": SITE_URL},
                       **({"offers": {"@type": "Offer", "url": ev["tickets"]}} if ev.get("tickets") else {})})

    body = f'''
{cb_hero(f"Chef Battle · {e(city)}, {e(st)}",
         f'Chef Battle<br>{e(city)}<span class="dot">.</span>',
         e(m["intro"]),
         btn(f"Compete in {city}", "#compete", "primary", "lg") + btn("Get Event Updates", notify, "inverse", "lg"),
         m["hero_img"], f"Chef Battle crowd", m["hero_pos"])}

<section class="section" id="next" style="scroll-margin-top:76px">
  <div class="wrap">
    {head_block(f"Next {city} Battle", eyebrow="Upcoming Event")}
    {next_block}
  </div>
</section>

<section class="section bg-navy">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">How It Works</div><h2 class="h2">45 Minutes. One Kitchen. No Second Chances<span class="dot">.</span></h2><div class="rule"></div></div>
    {numbered(how, 4)}
    <div class="mk-video">{cb_video()}</div>
  </div>
</section>

<section class="section" id="compete" style="scroll-margin-top:76px">
  <div class="wrap">
    {head_block(f"Get In on Chef Battle {city}", eyebrow="Get Involved")}
    <div class="cb-ways mk-ways">{wh}</div>
  </div>
</section>

<section class="section bg-bone">
  <div class="wrap">
    {head_block(f"{city} League Chefs", eyebrow="Local Talent")}
    {chefs_block}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cb-mosaic">{pic("competing.jpg", "Chef competing live")}{pic("plating.jpg", "Chef plating a dish")}{pic("crowd.jpg", "Chef Battle event crowd")}{pic("judges.jpg", "Judges tasting panel")}</div>
  </div>
</section>

<section class="section bg-bone" id="faq" style="scroll-margin-top:76px">
  <div class="wrap" style="max-width:900px">
    {head_block(f"Chef Battle {city} FAQ", eyebrow="Questions")}
    <div class="faq">{fq}</div>
  </div>
</section>

<section class="section--band bg-navy">
  <div class="wrap band-grid">
    <div class="stack" style="gap:14px"><h2 class="h2">Think You Can Win {e(city)}<span class="dot">?</span></h2>
      <p style="font-size:18px;color:var(--on-navy)">Become a League Chef and get first shot at competing in Chef Battle {e(city)}.</p></div>
    <div class="btn-row">{btn("Become a League Chef", STRIPE_LINK, "primary", "lg")}{btn("About Chef Battle", "{R}chef-battle/", "inverse", "lg")}</div>
  </div>
</section>'''
    page(f"chef-battle/{m['slug']}/index.html", f"Chef Battle {city}: Live Cooking Competition",
         f"Chef Battle is coming to {city}. Watch {city} chefs compete head-to-head in a live cooking competition, taste the dishes, and vote. Chefs: compete and earn your shot at the World Chef Cup.",
         body, active="Chef Battle", image="assets/img/share/share-chef-battle.jpg", jsonld=ld,
         crumbs=[("Home", ""), ("Chef Battle", "chef-battle/"), (city, f"chef-battle/{m['slug']}/")])
