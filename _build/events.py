# Chef Battle EVENT pages (one live event in one city) — loaded by build.py.
# Page: /chef-battle/<slug>/   Reusable: copy the dict in EVENTS for the next market.
#
# Until an event has a confirmed date, the page is built as a DRAFT: live at its URL for review,
# but hidden from Google, Bing and the sitemap.
#
# eventbrite_id: the number at the end of the Eventbrite event URL
#   (eventbrite.com/e/chef-battle-fox-cities-tickets-123456789012 → "123456789012").
#   Set it and the page shows Eventbrite's checkout right on the page.
# ticket_url: use instead of eventbrite_id to send ticket buttons to any other checkout page.

PARTNER_IMG = "assets/img/partners/"

EVENTS = [
    dict(slug="tucson", city="Tucson", state="AZ",
         date_text="Thursday, April 22, 2027 · 6:00–9:00 PM",
         start_iso="2027-04-22T18:00:00-07:00", end_iso="2027-04-22T21:00:00-07:00",  # Arizona (MST, no DST)
         video="DrYVjEJmXxE", schedule="",
         area_line="A live cooking competition and food event in downtown Tucson, Arizona, at Corbett's on North 6th Avenue, hosted by Historic Fourth Avenue.",
         seo_title="Chef Battle Tucson | Live Cooking Competition Downtown",
         seo_desc="Thursday, April 22, 2027, 6–9 PM at Corbett's in downtown Tucson: watch local chefs compete live, taste their dishes and vote. $25 early bird.",
         short_date="Thu, Apr 22, 2027",
         venue="Corbett's", address="340 N 6th Ave", locality="Tucson", region="AZ", postal="85705",
         eventbrite_id="", ticket_url="",
         early_bird=True,
         prices=[("General Admission", "Per guest", "$25", 25, "Includes one drink ticket, redeemable for a drink from a select special event menu.",
                  ["Admission to the live Chef Battle competition", "Tastings from competing chefs", "One drink ticket (redeemable for a drink from a select special event menu)", "Crowd's Choice voting ballot", "Live entertainment and awards ceremony"],
                  "Seating is limited and first come, first served.")],
         child_price=("Children's Admission", "Ages 3–11", "$15", 15),
         eb_extra=", includes 1 drink ticket",
         judge_seat=dict(price="", value=0, show_price=False, sold_out=False, img="judges.jpg"),
         hero_img="competition-floor.jpg",
         hosts=[("Hosted by", "Historic Fourth Avenue", "fourth-avenue.png", "https://fourthavenue.org/"),
                ("Venue Sponsor", "Corbett's", "corbetts.png", "https://corbettstucson.com/")],
         production=[("Hop To It Events", "hop-to-it-events.png", "https://hoptoit.events/")],
         charity=[("Chef Relief", "chef-relief.png", "https://www.globalchefleague.com/chef-relief/")],
         pantry=[], sponsors=[], chefs=[],
         share_img="assets/img/share/share-chef-battle-tucson.jpg",
         compete=dict(spots=6, deadline="February 28, 2027", deadline_iso="2027-02-28",
                      endpoint="https://script.google.com/macros/s/AKfycbx7jkM1eTds7VEJ7fFDt9Zbv9UCBV-jsTFDChNRb2Zn8qyJF0O3bnemMje7RhSOfeZVgA/exec"),
         reserved=False,
         intro_html='''You've watched cooking competitions on television. Now experience one live! Global Chef League's Chef Battle is coming to downtown Tucson, bringing together talented local chefs for an action-packed culinary showdown at <a href="https://corbettstucson.com/" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="Corbett's">Corbett's</a>, hosted by <a href="https://fourthavenue.org/" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="Historic Fourth Avenue">Historic Fourth Avenue</a>.''',
         loc_html='''In downtown Tucson on North 6th Avenue. <a href="https://corbettstucson.com/" target="_blank" rel="noopener" data-track="venue_click" data-sponsor="Corbett's">Visit Corbett's</a> · Make a night of it on <a href="https://fourthavenue.org/" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="Historic Fourth Avenue">Historic Fourth Avenue</a>.''',
         tix_intro="Early bird general admission is $25 and includes one drink ticket, redeemable for a drink from a select special event menu. Children's admission is $15. Want the best seat in the house? One guest can take the official Judge's Seat.",
         bev_note="Each general admission ticket includes one drink ticket, redeemable for a drink from a select special event menu. Additional beverages are available for purchase.",
         bev_faq="Yes. Each general admission ticket includes one drink ticket, redeemable for a drink from a select special event menu, and additional beverages are available for purchase. Guests must be 21 or older with a valid government-issued photo ID to purchase alcoholic beverages.",
         kids_faq="Yes, but no strollers are allowed. Children's admission (ages 3–11) is $15, and children 2 and under are free."),
    dict(slug="fox-cities", city="Fox Cities", state="WI",
         date_text="Thursday, April 29, 2027 · 6:00–9:00 PM",   # e.g. "Thursday, March 12, 2027 · 6:00–9:00 PM"
         start_iso="2027-04-29T18:00:00-05:00", end_iso="2027-04-29T21:00:00-05:00",  # Central time (CDT) in April
         video="DrYVjEJmXxE",     # YouTube video ID for "See How It Works"; "" hides the section
         schedule="",             # e.g. "Doors 5:30 PM · Competition 6:00 PM · Awards 8:30 PM"
         area_line="A live cooking competition and food event in Menasha, Wisconsin, at Waverly Beach Bar & Grille on Lake Winnebago, minutes from Appleton and Neenah in the heart of the Fox Cities.",
         seo_title="Chef Battle Fox Cities | Cooking Competition in Menasha, WI",
         seo_desc="Thursday, April 29, 2027, 6–9 PM at Waverly Beach in Menasha, WI: watch Fox Cities chefs compete live, taste their dishes and vote. Get tickets.",
         short_date="Thu, Apr 29, 2027",
         venue="Waverly Beach Bar & Grille", address="N8770 Fire Lane 1", locality="Menasha", region="WI", postal="54952",
         eventbrite_id="2007171312427", ticket_url="https://www.eventbrite.com/e/chef-battle-fox-cities-tickets-2007171312427",
         early_bird=True,        # "Early Bird" labels + "prices will increase"; set False when the tier ends
         # Ticket cards: (name, sub-label, price text, price number, blurb, bullets, note)
         prices=[("General Admission", "Ages 12+", "$25", 25, "",
                  ["Admission to the live Chef Battle competition", "Tastings from competing chefs", "Crowd's Choice voting ballot", "Live entertainment and awards ceremony"],
                  "General admission does not guarantee seating. Seating is based on availability and is first come, first served."),
                 ("Reserved Seating", "Per seat", "$40", 40, "Elevate your Chef Battle experience with premium reserved seating.",
                  ["All general admission benefits", "Guaranteed seat at an assigned table with premium placement"],
                  "Reserved seating is limited. Individual ticket holders may share a table with other guests."),
                 ("Reserved Table of 8", "Eight guests", "$400", 400, "Experience Chef Battle together with your own exclusive table.",
                  ["Admission for eight guests", "All general admission benefits for each guest", "Exclusive use of an assigned table", "Guaranteed seating together and premium placement"],
                  "Perfect for corporate outings, client entertainment, celebrations and groups of food enthusiasts.")],
         child_price=("Children's Admission", "Ages 3–11", "$15", 15),
         cheferee=dict(img="competition-floor.jpg"),
         judge_seat=dict(price="$750", value=750, show_price=False, sold_out=False, img="judges.jpg"),
         hero_img="competition-floor.jpg",
         hosts=[("Hosted by", "Fox Cities Convention & Visitors Bureau", "fox-cities-cvb.svg", "https://www.foxcities.org/")],   # Waverly Beach is the venue, not a sponsor
         production=[("Hop To It Events", "hop-to-it-events.png", "https://hoptoit.events/")],
         charity=[("Chef Relief", "chef-relief.png", "https://www.globalchefleague.com/chef-relief/")],
         pantry=[],      # [("Name", "logo-file.png", "https://...")]
         sponsors=[],    # same shape
         chefs=[],       # [("Chef Name", "Restaurant", "assets/img/...jpg", "https://... or chefs/slug/")]
         share_img="assets/img/share/share-chef-battle-fox-cities.jpg",
         compete=dict(spots=6, deadline="February 28, 2027", deadline_iso="2027-02-28",
                      endpoint="https://script.google.com/macros/s/AKfycbx7jkM1eTds7VEJ7fFDt9Zbv9UCBV-jsTFDChNRb2Zn8qyJF0O3bnemMje7RhSOfeZVgA/exec"),  # Apps Script web app URL (see _build/apps-script/ChefBattle_Applications.gs)
         reserved=True,
         intro_html='''You've watched cooking competitions on television. Now experience one live! Global Chef League's Chef Battle is coming to the <a href="https://www.foxcities.org/" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="Fox Cities CVB">Fox Cities</a>, bringing together talented local chefs for an action-packed culinary showdown at <a href="https://waverlybeach.com/" target="_blank" rel="noopener" data-track="venue_click" data-sponsor="Waverly Beach">Waverly Beach Bar &amp; Grille</a> on Lake Winnebago.''',
         loc_html='''On the shore of Lake Winnebago in Menasha. <a href="https://waverlybeach.com/" target="_blank" rel="noopener" data-track="venue_click" data-sponsor="Waverly Beach">Visit Waverly Beach</a> · Planning a trip? <a href="https://www.foxcities.org/" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="Fox Cities CVB">Explore the Fox Cities</a> for places to stay, eat and play.''',
         tix_intro='''Choose how you want to experience Chef Battle: Fox Cities, from general admission to premium reserved seating or the ultimate experience at the official judges' table.''',
         bev_note="Beverages are available for purchase separately at the cash bar.",
         bev_faq="Yes. A cash bar will be available; beverages are sold separately. Guests must be 21 or older with a valid government-issued photo ID to purchase alcoholic beverages.",
         kids_faq="Yes, but no strollers are allowed. Children 2 and under are free."),
]

def event_pages():
    for ev in EVENTS:
        event_page(ev)
        if ev.get("compete"):
            compete_page(ev)

def event_page(ev):
    from urllib.parse import quote
    cp = ev.get("compete")
    compete_band = (f'''
<section class="section--md bg-navy ev-apply">
  <div class="wrap ev-apply-in">
    <div class="stack" style="gap:10px"><div class="eyebrow" style="color:#fff">For Chefs</div>
      <h2 class="h2" style="color:#fff">Think You Can Win Chef Battle: {e(ev["city"])}<span class="dot">?</span></h2>
      <p style="color:rgba(255,255,255,.85);font-size:18px">We're selecting {cp["spots"]} chefs to compete. Applications close {e(cp["deadline"])}.</p></div>
    <div>{btn("Apply to Compete", "{R}" + f"chef-battle/{ev['slug']}/compete/", "primary", "lg", attrs='data-track="apply_click"')}</div>
  </div>
</section>''') if cp else ""
    city = ev["city"]
    name = f"Chef Battle: {city}"
    on_sale = bool(ev["eventbrite_id"] or ev["ticket_url"])
    draft = not ev["date_text"]
    tickets_href = ev["ticket_url"] if (ev["ticket_url"] and not ev["eventbrite_id"]) else "#tickets"
    tattrs = 'target="_blank" rel="noopener" data-track="ticket_click"' if tickets_href.startswith("http") else 'data-track="ticket_click"'
    if ev["eventbrite_id"]:
        tattrs += ' data-eb-modal'   # opens the Eventbrite checkout pop-up; falls back to the on-page checkout
    eb = ev.get("early_bird")
    ga_price = ev["prices"][0][2]
    def get_tix(kind="primary", size="lg", hero=False, label=None):
        if label and on_sale:
            return btn(label, tickets_href, kind, size, attrs=tattrs)
        if not on_sale:
            label = "Early Bird Tickets Coming Soon" if eb else "Tickets Coming Soon"
        elif eb:
            label = f"Get Early Bird Tickets — {ga_price} General Admission" if hero else "Get Early Bird Tickets"
        else:
            label = "Get Tickets"
        return btn(label, tickets_href, kind, size, attrs=tattrs)
    full_addr = f'{ev["address"]}, {ev["locality"]}, {ev["region"]}'
    maps_q = quote(f'{ev["venue"]}, {full_addr}')
    when = e(ev["date_text"]) if ev["date_text"] else "Date &amp; time coming soon"

    def logo(label, alt, f, url, cls="ev-logo"):
        img = f'<img src="{{R}}{PARTNER_IMG}{f}" alt="{e(alt)} logo" loading="lazy">'
        inner = f'<a href="{e(url)}" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="{e(alt)}">{img}</a>' if url else img
        return f'<div class="{cls}"><div class="label">{e(label)}</div><div class="ev-logo-box">{inner}</div></div>'

    strip = "".join(logo(l, a, f, u, "ev-strip-item") for l, a, f, u in ev["hosts"])
    exp = [("Watch", "Experience the excitement of a live, 45-minute culinary competition.", "competing.jpg", "Chef competing live at Chef Battle"),
           ("Taste", "Sample culinary creations from competing local chefs.", "dishes.jpg", "Tasting plates from Chef Battle chefs"),
           ("Vote", "Cast your vote for your favorite chef and help decide the Crowd's Choice Award.", "crowd.jpg", "Chef Battle guests tasting and voting")]
    exph = "".join(f'''<div class="ev-exp"><div class="ev-exp-pic"><img src="{{R}}{CB_IMG}{img}" alt="{e(alt)}" loading="lazy"></div>
<div class="ev-exp-t">{e(t)}<span class="dot">.</span></div><p>{e(d)}</p></div>''' for t, d, img, alt in exp)
    def price_card(t):
        n, a, p, _, blurb, bullets, note = t
        return f'''<div class="ev-price{" ev-price--eb" if eb else ""}">{'<span class="ev-eb">Early Bird</span>' if eb else ""}<div class="label">{e(a)}</div>
<div class="ev-price-n">{"Early Bird " if eb else ""}{e(n)}</div>
<div class="ev-price-v">{e(p)}</div>{f'<p class="ev-price-blurb">{e(blurb)}</p>' if blurb else ""}{ticklist(bullets)}
<p class="ev-price-note">{e(note)}</p><div class="ev-price-cta">{get_tix("primary", "", label="Get Tickets")}</div></div>'''
    price_cards = "".join(price_card(t) for t in ev["prices"])
    cp = ev.get("child_price")
    js = ev.get("judge_seat")
    if ev["eventbrite_id"]:
        eid = e(ev["eventbrite_id"])
        theme = '{brandColor:"#D71719",fontColor:"#0E0E10",background:"#FFFFFF"}'
        checkout = f'''<div class="ev-checkout"><div id="eventbrite-widget-container-{eid}"></div></div>
<noscript><a href="{e(ev["ticket_url"] or "https://www.eventbrite.com/e/" + ev["eventbrite_id"])}" rel="noopener" target="_blank">Buy Tickets on Eventbrite</a></noscript>
<script src="https://www.eventbrite.com/static/widgets/eb_widgets.js"></script>
<script>(function(){{var W=window.EBWidgets;if(!W)return;
var done=function(){{window.gtag&&gtag("event","purchase",{{event_category:"tickets",event_label:"{e(name)}"}});}};
W.createWidget({{widgetType:"checkout",eventId:"{eid}",iframeContainerId:"eventbrite-widget-container-{eid}",iframeContainerHeight:620,themeSettings:{theme},onOrderComplete:done}});
document.addEventListener("DOMContentLoaded",function(){{document.querySelectorAll("[data-eb-modal]").forEach(function(b,i){{b.id=b.id||"eb-modal-"+i;b.addEventListener("click",function(ev){{ev.preventDefault();}});
W.createWidget({{widgetType:"checkout",eventId:"{eid}",modal:true,modalTriggerElementId:b.id,themeSettings:{theme},onOrderComplete:done}});}});}});}})();</script>'''
    else:
        checkout = f'''<div class="ev-checkout ev-checkout--soon"><div class="label">Ticket Checkout</div>
<div class="t">{"Get your tickets" if on_sale else "Tickets on sale soon"}<span class="dot">.</span></div>
<p>{"Secure checkout opens in a new tab." if on_sale else "Ticket sales open soon. Follow Global Chef League on social media for the on-sale date."}</p>
{get_tix() if on_sale else ""}</div>'''

    if ev["chefs"]:
        chefs_html = '<div class="ev-chefs">' + "".join(
            f'''<a class="ev-chef" href="{e(u if u.startswith("http") else "{R}" + u)}"><div class="ev-chef-pic"><img src="{{R}}{e(img)}" alt="Chef {e(n)}" loading="lazy"></div>
<div class="ev-chef-n">Chef {e(n)}</div><div class="label">{e(r)}</div></a>''' for n, r, img, u in ev["chefs"]) + "</div>"
    else:
        chefs_html = '<div class="ev-soon-card"><p>Competing chefs will be announced leading up to the event. Check back for updates and follow Global Chef League on social media.</p></div>'

    sponsor_rows = [(h[0], [(h[1], h[2], h[3])]) for h in ev["hosts"]]
    if ev["pantry"]:
        sponsor_rows.append(("Official Pantry Sponsor" + ("s" if len(ev["pantry"]) > 1 else ""), ev["pantry"]))
    if ev["sponsors"]:
        sponsor_rows.append(("Additional Sponsors & Partners", ev["sponsors"]))
    if ev.get("production"):
        sponsor_rows.append(("Event Production Partner", ev["production"]))
    if ev.get("charity"):
        sponsor_rows.append(("Charity Partner", ev["charity"]))
    sp = "".join(f'''<div class="ev-sp-row"><div class="label">{e(l)}</div><div class="ev-sp-logos">{"".join(
        f'<a class="ev-sp-logo" href="{e(u)}" target="_blank" rel="noopener" data-track="sponsor_click" data-sponsor="{e(a)}"><img src="{{R}}{PARTNER_IMG}{f}" alt="{e(a)} logo" loading="lazy"></a>'
        for a, f, u in items)}</div></div>''' for l, items in sponsor_rows)

    faqs = [
            ("Is seating guaranteed?", "General admission does not guarantee seating. Seating is based on availability and is first come, first served. Guests purchasing Reserved Seating or a Reserved Table will receive guaranteed seating at an assigned table with premium placement."),
            ("Can I reserve an entire table for my group?", "Yes! Reserved Tables accommodate eight guests and include exclusive use of an assigned table, premium placement and all general admission benefits for each guest."),
            ("Can I sit with friends if we purchase individual reserved seating tickets?", "We will make every effort to accommodate seating requests, but seating together is only guaranteed when purchasing a full Reserved Table."),
            ("Will I be able to watch the competing chefs from my reserved seat?", "Chef Battle is an interactive, walk-around culinary experience. Competing chefs will be stationed throughout the venue, and guests are encouraged to move between cooking stations to watch the competition up close, interact with chefs and sample their culinary creations. Reserved seating provides a dedicated place to gather, enjoy your tastings, relax and socialize throughout the event. It does not guarantee a direct view of the competing chefs."),
            ("Can I be a judge at Chef Battle?", "Yes! One exclusive Judge's Seat is available for purchase. Join the official judging panel, participate in Global Chef League's proprietary judging format and help determine the Judge's Choice Award winner."),
            ("Will ticket prices increase?", "Yes. Early bird tickets are limited and available only while they last. Once they sell out, ticket prices increase. Checkout on Eventbrite always shows current pricing and availability, so buy early for the best price and selection."),
            ("Will I have to wait in line?", "Yes. The chefs are preparing tastes for you to have the best experience, so expect to wait. Most chefs are stuck in the kitchen and we rarely get to see them, so take this opportunity to watch their skills and ask questions about what they are doing!"),
            ("How should I get in line?", "Each station will have a line, so grab a bite from one station, then go to the next station line of your choice. Think of going to a fair where you'd visit each stand individually."),
            ("What time should I arrive?", "Please arrive at the start time. We won't open doors before that."),
            ("Should I eat before?", "The event isn't meant to be a full meal, but to provide you with a live event/show experience."),
            ("How will I know what's going on?", "We have a host who makes announcements throughout the event to guide your experience. Please pay attention: the host may be announcing that you won a prize, which you certainly don't want to miss, or giving safety instructions."),
            ("Will food be served to me if I have a seat?", "No. All guests, including reserved seating guests, are expected to get their bites from the chefs' stations."),
            ("What chefs are participating?", "We'll add participants to this page and/or social media as we receive them. Take a look at our past participants and types of food to get a sense of the event. Chefs are subject to change without notice."),
            ("I'm a chef interested in competing. How can I participate?",
             (f"Apply to compete at globalchefleague.com/chef-battle/{ev['slug']}/compete/. We're selecting {ev['compete']['spots']} chefs, and applications close {ev['compete']['deadline']}. All competing chefs must be members of Global Chef League. Questions? Email hello@globalchefleague.com."
              if ev.get("compete") else "All competing chefs must be members of Global Chef League. If you're interested in competing at Chef Battle: " + city + " or learning more about membership and competition opportunities, please contact us at hello@globalchefleague.com for more information.")),
            ("How big is my sample?", "Chefs are only giving you a taste, so one bite."),
            ("Will I receive samples from all the chefs?", "Most of the time, yes. Since it is a timed event, some chefs may crack under pressure and can't deliver, which is why we have plenty of chefs. If they can't make the samples in time, they won't get your vote, so they try their best!"),
            ("What types of food are served?", "Due to the nature of the event, the chefs decide what dish to make. We advise that you ask the chef about the dish before sampling if you have any dietary or allergy restrictions."),
            ("Are children allowed?", ev["kids_faq"]),
            ("How do the chefs know what's going on and how they are being judged?", "The chefs receive a competitor's kit that includes the rules and judging criteria before the event. In addition, we have a conference call to review the event details, including the timing and quantity of samples to be made. The chefs agree to competitor terms when they register."),
            ("Will beverages be available?", ev["bev_faq"]),
            ("What's the refund policy?", "All sales are final. Promotions and discounts don't apply to previously purchased tickets. Event details, including vendors, location, time and date, are subject to change with or without notice."),
            ("How can I sponsor Chef Battle: " + city + "?", "We'd love to have you. Email hello@globalchefleague.com for sponsorship opportunities."),
            ("How can I contact the organizer with further questions?", "Email hello@globalchefleague.com.")]
    if not ev.get("reserved"):
        drop = ("Can I reserve an entire table", "Can I sit with friends", "Will I be able to watch the competing chefs from my reserved seat")
        faqs = [f for f in faqs if not f[0].startswith(drop)]
        faqs = [("Is seating guaranteed?", "No. Seating is limited, based on availability and first come, first served. Chef Battle is a walk-around event, so guests are encouraged to move between cooking stations.") if q == "Is seating guaranteed?"
                else ("Will food be served to me if I have a seat?", "No. All guests are expected to get their bites from the chefs' stations.") if q.startswith("Will food be served") else (q, a) for q, a in faqs]
    if ev.get("cheferee"):
        faqs.append(("What is a Cheferee?", "A Cheferee is an honorary guest who gets a behind-the-scenes Chef Battle experience: access to the competition floor, an official Cheferee shirt, meeting the competing chefs, helping with the kickoff and countdown, and tasting the chefs' dishes. Availability is extremely limited, and no culinary experience is required."))
    MAIL = "hello@globalchefleague.com"
    fq = "".join(f'<details><summary>{e(q)}</summary><p>{faq_a(a)}</p></details>' for q, a in faqs)
    ld = [{"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    if ev["start_iso"]:
        offer_url = ev["ticket_url"] or (f'https://www.eventbrite.com/e/{ev["eventbrite_id"]}' if ev["eventbrite_id"] else SITE_URL.rstrip("/") + f"/chef-battle/{ev['slug']}/")
        ld.append({"@context": "https://schema.org", "@type": "Event", "name": name, "startDate": ev["start_iso"],
                   **({"endDate": ev["end_iso"]} if ev["end_iso"] else {}),
                   "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                   "image": [SITE_URL.rstrip("/") + "/" + CB_IMG + ev["hero_img"]],
                   "description": (ev.get("area_line") or "") + " Watch local chefs compete in 45 minutes, taste their dishes and vote for the Crowd's Choice Award.",
                   "isAccessibleForFree": False,
                   "performer": {"@type": "PerformingGroup", "name": f"Chef Battle {city} competing chefs"},
                   "location": {"@type": "Place", "name": ev["venue"], "address": {"@type": "PostalAddress", "streetAddress": ev["address"],
                                "addressLocality": ev["locality"], "addressRegion": ev["region"], "postalCode": ev["postal"], "addressCountry": "US"}},
                   "organizer": {"@type": "Organization", "name": "Global Chef League", "url": SITE_URL},
                   "offers": [{"@type": "Offer", "name": ("Early Bird " if eb else "") + t[0], "price": str(t[3]), "priceCurrency": "USD", "url": offer_url,
                               "availability": "https://schema.org/InStock" if on_sale else "https://schema.org/PreOrder"} for t in ev["prices"]]
                             + ([{"@type": "Offer", "name": cp[0] + " (" + cp[1] + ")", "price": str(cp[3]), "priceCurrency": "USD", "url": offer_url,
                                  "availability": "https://schema.org/InStock" if on_sale else "https://schema.org/PreOrder"}] if cp else [])
                             + ([{"@type": "Offer", "name": "Exclusive Judge's Seat", "price": str(js["value"]), "priceCurrency": "USD", "url": offer_url, "inventoryLevel": {"@type": "QuantitativeValue", "value": 0 if js["sold_out"] else 1},
                                  "availability": "https://schema.org/SoldOut" if js["sold_out"] else ("https://schema.org/LimitedAvailability" if on_sale else "https://schema.org/PreOrder")}] if js and js.get("show_price") else [])})

    judge_html = ""
    if js:
        perks = ["Official seat on the Chef Battle judging panel", "Dedicated VIP tableside service", "Exclusive tastings of competition dishes prepared for the judges",
                 "Participation in Global Chef League's proprietary judging format", "Recognition as an official guest judge", "Behind-the-scenes access",
                 "Participation in the official awards ceremony", "Photo opportunities with fellow judges and competing chefs"]
        # Before tickets go on sale, the judge CTA opens an email so the one seat can still be claimed.
        jhref = tickets_href if on_sale else "mailto:hello@globalchefleague.com?subject=" + quote(f"Judge's Seat: {name}")
        jcta = ('<span class="btn btn--lg ev-judge-btn is-sold" aria-disabled="true">Sold Out</span>' if js["sold_out"] else
                f'<a class="btn btn--lg ev-judge-btn" href="{e(jhref)}" {tattrs if on_sale else 'data-track="ticket_click"'} data-tier="judge">Secure Your Judge\'s Seat</a>')
        judge_html = f'''<section class="ev-judge" id="judges-seat" style="scroll-margin-top:76px">
  <div class="wrap ev-judge-in">
    <div class="ev-judge-pic"><img src="{{R}}{CB_IMG}{js["img"]}" alt="Judges tasting dishes at the Chef Battle judges' table" loading="lazy"></div>
    <div class="ev-judge-copy">
      <div class="ev-judge-flag">{"Sold Out" if js["sold_out"] else "Only One Ticket Available"}</div>
      <h2 class="ev-judge-h">Exclusive Judge's Seat</h2>
      {f'<div class="ev-judge-price">{e(js["price"])}</div>' if js.get("show_price") else ""}
      <p class="ev-judge-lead">Think you have what it takes to be a culinary judge? Go beyond the crowd and take your seat at the official Chef Battle judges' table for the ultimate VIP experience.</p>
      <ul class="ev-judge-list">{"".join(f"<li>{e(x)}</li>" for x in perks)}</ul>
      <p class="ev-judge-tag">One seat. One exclusive opportunity. An unforgettable culinary experience.</p>
      {jcta}
      <p class="ev-judge-fine">Participation is subject to official competition rules and conflict-of-interest requirements.</p>
    </div>
  </div>
</section>'''
    chef_html = ""
    cf = ev.get("cheferee")
    if cf:
        cperks = ["Exclusive behind-the-scenes access", "Official Cheferee shirt to wear and keep", "Meet and interact with competing chefs",
                  "Access to the competition floor", "Participation in the official competition kickoff", "Assist with monitoring the competition and countdown",
                  "Taste dishes prepared by competing chefs", "Exclusive photo opportunities", "Recognition as an honorary Cheferee"]
        chref = tickets_href if on_sale else "mailto:hello@globalchefleague.com?subject=" + quote(f"Cheferee: {name}")
        chef_html = f'''<section class="ev-chf" id="cheferee" style="scroll-margin-top:76px">
  <div class="wrap ev-chf-in">
    <div class="ev-chf-copy">
      <div class="ev-chf-flag">New · Extremely Limited Availability</div>
      <h2 class="ev-chf-h">Be a Cheferee<span class="dot">!</span></h2>
      <p class="ev-chf-sub">Don't just watch the battle. Be part of it!</p>
      <p class="ev-chf-lead">Get closer to the action with this exclusive, behind-the-scenes Chef Battle experience. As an honorary Cheferee, you'll step onto the competition floor, interact with competing chefs and help keep the excitement going as they race against the clock.</p>
      <div class="ev-chf-lh">Your Cheferee Experience includes:</div>
      <ul class="ev-chf-list">{"".join(f"<li>{e(x)}</li>" for x in cperks)}</ul>
      <p class="ev-chf-tag">Whether you're a passionate foodie, a cooking competition enthusiast or simply looking for an unforgettable experience, this is your chance to be part of the action.</p>
      <a class="btn btn--primary btn--lg" href="{e(chref)}" {tattrs if on_sale else 'data-track="ticket_click"'} data-tier="cheferee">Become a Cheferee</a>
      <p class="ev-chf-fine">Extremely limited availability at each event. No culinary experience required!</p>
    </div>
    <div class="ev-chf-pic"><img src="{{R}}{CB_IMG}{cf["img"]}" alt="Chefs cooking on the Chef Battle competition floor" loading="lazy"></div>
  </div>
</section>'''
    video_html = ""
    if ev.get("video"):
        video_html = f'''<section class="section" id="how-it-works" style="padding-top:0;scroll-margin-top:76px">
  <div class="wrap">
    {head_block("See How It Works", eyebrow="Watch the Action")}
    <p class="measure" style="font-size:18px;margin:-32px 0 32px">Local chefs, a 45-minute clock, a live crowd and two awards on the line. Here's what a Chef Battle looks like.</p>
    <div class="cb-video"><iframe src="https://www.youtube-nocookie.com/embed/{e(ev["video"])}?rel=0&amp;modestbranding=1&amp;playsinline=1" title="See how Chef Battle works" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
  </div>
</section>
<script>(function(){{var f=document.querySelector("#how-it-works iframe");if(!f||!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches)return;
var o=new IntersectionObserver(function(es){{if(es[0].isIntersecting){{f.src=f.src+"&autoplay=1&mute=1";o.disconnect();}}}},{{threshold:.6}});o.observe(f);}})();</script>'''
    body = f'''
<section class="ev-hero" style="--hero:url('{{R}}{CB_IMG}{ev["hero_img"]}')">
  <div class="wrap ev-hero-in">
    <div class="eyebrow">A Global Chef League Event · {e(city)}, {e(ev["state"])}</div>
    <h1 class="ev-h1">Chef Battle<span class="ev-colon">:</span><br>{e(city)}<span class="dot">.</span></h1>
    <div class="ev-wtv">Watch. Taste. Vote.</div>
    <p class="ev-tag">Local Chefs. 45 Minutes. You Help Decide!</p>
    {f'<p class="ev-area">{e(ev["area_line"])}</p>' if ev.get("area_line") else ""}
    <div class="ev-when"><div><span class="label">When</span><strong>{when}</strong></div><div><span class="label">Where</span><strong>{e(ev["venue"])}, {e(ev["locality"])}, {e(ev["region"])}</strong></div></div>
    {f'<p class="ev-eb-note"><strong>Early bird:</strong> {e(ga_price)} general admission{e(ev.get("eb_extra", ""))}, while early bird tickets last.</p>' if eb else ""}
    <div class="btn-row">{get_tix(hero=True)}{btn("See How It Works", "#how-it-works" if ev.get("video") else "#experience", "inverse", "lg")}</div>
  </div>
  <div class="ev-strip"><div class="wrap ev-strip-in">{strip}</div></div>
</section>

<section class="section" id="experience" style="scroll-margin-top:76px">
  <div class="wrap">
    <div class="roster-head">
      <div class="stack"><div class="eyebrow">The Experience</div><h2 class="h2">Experience Chef Battle Live<span class="dot">.</span></h2><div class="rule"></div></div>
      <div class="stack" style="gap:14px">
        <p style="font-size:18px;color:var(--ink)">{ev["intro_html"]}</p>
        <p>Competing chefs have just 45 minutes to showcase their creativity, culinary skills and expertise as they battle for local bragging rights, championship honors and an opportunity to compete at the World Chef Cup.</p>
        <p>But you're not just watching the competition. You're part of it! Sample dishes from competing chefs, discover new flavors and cast your vote to help crown the Crowd's Choice Award winner.</p>
        <p style="font-weight:700;color:var(--ink)">The competition is live. The food is real. And your vote counts.</p>
      </div>
    </div>
  </div>
</section>

{video_html}{compete_band}
<section class="section bg-bone" style="padding-top:72px">
  <div class="wrap">
    {head_block("Watch. Taste. Vote", eyebrow="What to Expect")}
    <div class="ev-exps">{exph}</div>
    <p class="measure" style="font-size:18px;margin-top:40px">Enjoy live entertainment, discover local culinary talent and celebrate the winners during the awards ceremony. Beverages will be available for purchase at the cash bar.</p>
  </div>
</section>

<section class="section bg-ink-dark">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">The Awards</div><h2 class="h2" style="color:#fff">Two Awards. Two Ways to Win<span class="dot">.</span></h2><div class="rule"></div></div>
    <div class="ev-awards">
      <div class="ev-award"><div class="label">Decided by the judges</div><div class="t">Judge's Choice</div><p>A panel of judges will evaluate competing chefs using Global Chef League's proprietary judging format to determine the official Fox Cities Chef Battle Champion.</p></div>
      <div class="ev-award ev-award--crowd"><div class="label">Decided by you</div><div class="t">Crowd's Choice</div><p>This is where you come in! Sample dishes from competing chefs and cast your vote for your favorite. The chef who wins over the crowd will take home the Crowd's Choice Award.</p></div>
    </div>
  </div>
</section>

<section class="section" id="tickets" style="scroll-margin-top:76px">
  <div class="wrap">
    {head_block("Get Your Tickets", eyebrow="Tickets")}
    <p class="measure" style="font-size:18px;margin:-32px 0 8px;color:var(--ink)">{ev["tix_intro"]}</p>
    {'<p class="measure" style="font-size:18px;margin:0 0 32px;color:var(--ink)"><strong>Buy early and save!</strong> Early bird tickets are limited and available only while they last. Once they sell out, prices increase. Checkout always shows current pricing and availability.</p>' if eb else '<div style="height:24px"></div>'}
    <div class="ev-prices">{price_cards}</div>
    {f'''<div class="ev-child"><div><div class="label">{e(cp[1])}</div><div class="ev-child-n">{e(cp[0])} <span>{e(cp[2])}</span></div></div>
    <p>Includes admission to the live competition, chef tastings, Crowd's Choice voting, live entertainment and awards ceremony. Children must be accompanied by a ticketed adult. Children ages 2 and under are admitted free but do not receive a separate tasting allocation or voting ballot. Children requiring guaranteed seating must have a reserved seating ticket.</p></div>''' if cp else ""}
    <p class="legal" style="margin:16px 0 40px">{e(ev["bev_note"])} All sales are final.</p>
    {checkout}
  </div>
</section>

{judge_html}{chef_html}
<section class="section bg-bone" id="chefs">
  <div class="wrap">
    {head_block("Meet the Competing Chefs", eyebrow="The Chefs")}
    <p class="measure" style="font-size:18px;margin:-32px 0 32px">Get to know the local culinary talent taking the stage at Chef Battle: {e(city)}.</p>
    {chefs_html}
  </div>
</section>

<section class="section" id="location">
  <div class="wrap ev-loc">
    <div class="stack" style="gap:16px">
      <div class="eyebrow">Event Location</div>
      <h2 class="h2">{e(ev["venue"])}<span class="dot">.</span></h2>
      <div class="rule"></div>
      <p style="font-size:18px;color:var(--ink)">{e(full_addr)}</p>
      <p>{ev["loc_html"]}</p>
      <p><strong style="color:var(--ink)">{when}</strong>{f"<br>{e(ev['schedule'])}" if ev["schedule"] else ""}</p>
      <div class="btn-row">{btn("Get Directions", "https://www.google.com/maps/search/?api=1&query=" + maps_q, "secondary", "", attrs='target="_blank" rel="noopener"')}{get_tix("primary", "")}</div>
    </div>
    <div class="ev-map"><iframe title="Map to {e(ev["venue"])}" src="https://www.google.com/maps?q={maps_q}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>

<section class="section bg-bone" id="sponsors">
  <div class="wrap">
    {head_block("Thank You to Our Sponsors &amp; Partners", eyebrow="Partners")}
    <div class="ev-sp">{sp}</div>
    <div class="ev-sp-cta"><div><div class="t">Become a Sponsor<span class="dot">.</span></div><p>Put your brand in front of a live {e(city)} food crowd. Pantry, presenting and partner opportunities are available.</p></div>
    {btn("Sponsor This Event", "mailto:hello@globalchefleague.com?subject=" + quote(f"Sponsorship: {name}"), "primary", "", attrs='data-track="sponsor_inquiry"')}</div>
  </div>
</section>

<section class="section" id="faq" style="scroll-margin-top:76px">
  <div class="wrap" style="max-width:900px">
    {head_block("Frequently Asked Questions", eyebrow="FAQ")}
    <div class="faq">{fq}</div>
    <p class="legal" style="margin-top:24px"><strong>Disclaimer:</strong> Items may be served raw or undercooked. Consuming raw or undercooked meats, poultry, seafood, shellfish or eggs may increase your risk of foodborne illness. The attendee assumes all risks by consuming samples, and Chef Battle, competing chefs, sponsors and partners are not responsible for any illness. For the safety of all our guests in a live cooking environment, we require all attendees to follow our staff's instructions. We have the right to ask you to leave, without any refund of any kind, if you are not following instructions, harassing or being disrespectful to guests or staff, disrupting the event, intoxicated, or refusing to comply with our production of the event.</p>
  </div>
</section>

<section class="section--band bg-navy">
  <div class="wrap band-grid">
    <div class="stack" style="gap:12px"><div class="eyebrow">About Chef Battle</div>
      <p style="font-size:18px;color:var(--on-navy)">Chef Battle is a live culinary competition series from Global Chef League celebrating local chefs, culinary destinations and the excitement of competitive cooking. <a href="{{R}}chef-battle/" style="color:#fff">Learn more about Chef Battle</a>.</p>
      <p class="legal">A Global Chef League event. Produced by <a href="https://hoptoit.events" target="_blank" rel="noopener" style="color:#fff">Hop To It Events</a>.</p></div>
    {get_tix()}
  </div>
</section>

<div class="ev-sticky">{get_tix("primary", "")}</div>
<script>
document.addEventListener("click", function (ev) {{
  var a = ev.target.closest("[data-track]"); if (!a || !window.gtag) return;
  gtag("event", a.dataset.track, {{event_category: "{e(name)}", event_label: a.dataset.sponsor || a.textContent.trim(), link_url: a.href}});
}});
</script>'''
    page(f"chef-battle/{ev['slug']}/index.html", ev.get("seo_title") or f"Chef Battle {city} | Live Cooking Competition",
         ev.get("seo_desc") or f"Watch local chefs compete in 45 minutes, taste their dishes and vote for your favorite at Chef Battle: {city}. Get tickets for this live culinary showdown.",
         body, active="Chef Battle", noindex=draft, image=ev["share_img"], jsonld=ld,
         crumbs=[("Home", ""), ("Chef Battle", "chef-battle/"), (city, f"chef-battle/{ev['slug']}/")])

def upcoming_events_strip():
    """A small 'Upcoming Events' row for the Chef Battle page (only events with a confirmed date)."""
    live = [ev for ev in EVENTS if ev["date_text"]]
    if not live:
        return ""
    items = "".join(f'<a class="ev-up" href="{{R}}chef-battle/{ev["slug"]}/"><span class="label">{e(ev.get("short_date") or ev["date_text"])}</span>'
                    f'<strong>Chef Battle: {e(ev["city"])}</strong><span class="ev-up-where">{e(ev["venue"])} · {e(ev["locality"])}, {e(ev["region"])}</span><span class="ev-up-go">Tickets &amp; Info →</span></a>' for ev in live)
    return f'<section class="section--band bg-bone" id="events"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">Upcoming Chef Battle Events</div><div class="ev-ups">{items}</div></div></section>'


def compete_page(ev):
    """Chef application page: /chef-battle/<slug>/compete/ (submissions -> Google Sheet via Apps Script)."""
    cp = ev["compete"]; city = ev["city"]; slug = ev["slug"]
    def f(id_, label, name, type_="text", req=False, ph_="", extra="", span2=False):
        r = ' <span class="req">*</span>' if req else ""
        return (f'<div class="field{" span2" if span2 else ""}"><label for="{id_}">{e(label)}{r}</label>'
                f'<input class="input" id="{id_}" name="{name}" type="{type_}"{" required" if req else ""}'
                f'{f" placeholder=\"{e(ph_)}\"" if ph_ else ""} {extra}></div>')
    def sel(id_, label, name, opts, req=True, span2=False):
        o = '<option value="">Choose one</option>' + "".join(f'<option>{e(x)}</option>' for x in opts)
        return f'<div class="field{" span2" if span2 else ""}"><label for="{id_}">{e(label)}{" <span class=\"req\">*</span>" if req else ""}</label><select class="select" id="{id_}" name="{name}"{" required" if req else ""}>{o}</select></div>'
    def ta(id_, label, name, req=False, hint="", rows=4):
        h = f'<span class="hint">{e(hint)}</span>' if hint else ""
        return f'<div class="field span2"><label for="{id_}">{e(label)}{" <span class=\"req\">*</span>" if req else ""}</label>{h}<textarea class="textarea" id="{id_}" name="{name}" rows="{rows}"{" required" if req else ""}></textarea></div>'
    venue = ev["venue"]; date_short = ev["date_text"].split(" · ")[0]
    faqs = [
        ("Who can apply to compete at Chef Battle: " + city + "?", f"Professional and private chefs, cooks and culinary talent in and around the {city} area. All competing chefs must be Global Chef League members. You don't need to be a member to apply, but you'll need to join before you compete."),
        ("How much does it cost to compete?", "There's no entry fee. Competing chefs need an active Global Chef League membership, which includes a League Chef profile on globalchefleague.com."),
        ("How many chefs will be selected?", f"We're selecting {cp['spots']} chefs for Chef Battle: {city}. Our team reviews every application and builds a lineup with a mix of styles and backgrounds."),
        ("When is the application deadline?", f"Applications close {cp['deadline']}. We'll contact selected chefs by email after the deadline."),
        ("What is the competition format?", "Chefs have 45 minutes per round to cook. Rounds may start with a mystery ingredient basket or a pantry run. Judges score each dish, and guests taste and vote for the Crowd's Choice Award."),
        ("What does the winner get?", f"Local bragging rights, the Chef Battle: {city} title and the opportunity to compete at the World Chef Cup."),
    ]
    form = f'''
<form action="{e(cp["endpoint"])}" method="POST" data-ajax data-mailto="hello@globalchefleague.com" data-mailto-all data-mail-subject="Chef Battle: {e(city)} application" data-success="Application received! Thanks for applying to Chef Battle: {e(city)}. We'll be in touch by email after applications close {e(cp["deadline"])}." class="stack-lg" style="align-items:stretch">
  <input type="hidden" name="event" value="Chef Battle: {e(city)}">
  <input type="hidden" name="_subject" value="Chef Battle: {e(city)}: new chef application">
  <input type="text" name="_gotcha" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true">
  <h3 class="h3 ap-h">01 · About You</h3>
  <div class="form-grid">
    {f("a-name","Full name","name",req=True,extra='autocomplete="name"')}
    {f("a-email","Email","email","email",req=True,extra='autocomplete="email"')}
    {f("a-phone","Mobile phone","phone","tel",req=True,extra='autocomplete="tel"')}
    {f("a-city","City and state","city",req=True,ph_="e.g. Appleton, WI")}
    {f("a-biz","Restaurant or business","business",ph_="Where you cook now")}
    {f("a-title","Your title","title",ph_="e.g. Executive Chef, Private Chef")}
  </div>
  <h3 class="h3 ap-h">02 · Your Cooking</h3>
  <div class="form-grid">
    {sel("a-years","Years cooking professionally","experience",["Less than 2","2–5","5–10","10–20","20+"])}
    {f("a-style","Cuisine or specialty","specialty",req=True,ph_="e.g. Modern Midwest, BBQ, Italian")}
    {sel("a-comp","Competition experience","competition_experience",["This would be my first","1–2 competitions","3 or more competitions"])}
    {f("a-ig","Instagram","instagram",ph_="@yourhandle")}
    {ta("a-bio","Short chef bio","bio",req=True,hint="A few sentences about your background, training and where you cook. We may use this to introduce you if you're selected.",rows=5)}
    {ta("a-compd","Tell us about any competitions you've done","competition_details",hint="Event names, years and results. Leave blank if this is your first.",rows=3)}
    {ta("a-why","Why do you want to compete at Chef Battle?","why",req=True,hint="And what makes your cooking stand out?",rows=5)}
    {f("a-web","Website","website","url",ph_="https://",span2=True)}
    <div class="field span2"><label for="a-headshot">Headshot <span class="req">*</span></label><span class="hint">A clear, well-lit photo of you, ideally in your chef coat. JPG or PNG, up to 8 MB. We may use it to announce you if you're selected.</span><input class="input" id="a-headshot" name="headshot" type="file" accept="image/jpeg,image/png,image/webp,image/heic" required data-max-mb="8"></div>
    {f("a-photo","Link to photos of your food (optional)","photo_link","url",ph_="Instagram post, Google Drive or Dropbox link",span2=True)}
  </div>
  <h3 class="h3 ap-h">03 · Membership &amp; Availability</h3>
  <div class="form-grid">
    {sel("a-mem","Global Chef League membership","membership",["Yes, I'm a League Chef","Not yet, I'll join if selected"],span2=True)}
  </div>
  <label class="check"><input type="checkbox" name="available" value="Yes" required> <span>I'm available to compete on {e(date_short)}, at {e(venue)} in {e(ev["locality"])}, {e(ev["region"])}. <span class="req">*</span></span></label>
  <label class="check"><input type="checkbox" name="agree" value="Yes" required> <span>I understand all competing chefs must be Global Chef League members, and I agree that photos and video of me from the event may be used to promote Chef Battle and Global Chef League. <span class="req">*</span></span></label>
  <div class="form-msg" aria-live="polite"></div>
  <div><button class="btn btn--primary btn--lg" type="submit">Submit Application</button></div>
</form>'''
    body = f'''
<section class="bg-navy page-hero">
  <div class="wrap submit-head">
    <div class="stack" style="gap:10px"><div class="eyebrow" style="color:#fff">Chef Battle: {e(city)} · {e(ev["short_date"])}</div>
    <h1 class="h1 h1--sm">Apply to Compete at Chef Battle: {e(city)}<span class="dot">.</span></h1></div>
    <div class="stack" style="gap:14px">
      <p>We're selecting <strong>{cp["spots"]} chefs</strong> to compete live at {e(venue)} in {e(ev["locality"])}, {e(ev["region"])}, on {e(date_short)}. Applications close <strong>{e(cp["deadline"])}</strong>.</p>
      <p>45 minutes on the clock. A room full of hungry voters. Local bragging rights and a shot at the World Chef Cup.</p>
      <p>No entry fee. Competing chefs must be <a href="{{R}}join/" style="color:#fff">Global Chef League members</a>.</p>
    </div>
  </div>
</section>
<section class="section--md">
  <div class="wrap ap-cols">
    <aside class="ap-side">
      <div class="ap-card"><div class="eyebrow">At a Glance</div>
        <ul class="ap-list">
          <li><b>Event</b>{e(ev["date_text"])}</li>
          <li><b>Venue</b>{e(venue)}, {e(ev["address"])}, {e(ev["locality"])}, {e(ev["region"])}</li>
          <li><b>Spots</b>{cp["spots"]} chefs</li>
          <li><b>Apply by</b>{e(cp["deadline"])}</li>
          <li><b>Cost</b>No entry fee · League Chef membership required</li>
        </ul>
        <a class="ap-link" href="{{R}}chef-battle/{slug}/">Event details →</a>
      </div>
    </aside>
    <div>{form}</div>
  </div>
</section>'''
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": f"Apply to Compete at Chef Battle: {city}",
           "about": {"@type": "Event", "name": f"Chef Battle: {city}", "startDate": ev["start_iso"], "url": f"{SITE_URL}/chef-battle/{slug}/"},
           "publisher": {"@type": "Organization", "name": "Global Chef League", "url": SITE_URL + "/"}}]
    page(f"chef-battle/{slug}/compete/index.html", f"Apply to Compete: Chef Battle {city} | Chefs Wanted",
         f"Chefs: apply to compete at Chef Battle: {city}, {date_short}, at {venue}. {cp['spots']} spots, no entry fee. Applications close {cp['deadline']}.",
         body, active="Chef Battle", image=ev["share_img"], jsonld=ld, faqs=faqs,
         crumbs=[("Home", ""), ("Chef Battle", "chef-battle/"), (city, f"chef-battle/{slug}/"), ("Apply to Compete", f"chef-battle/{slug}/compete/")])
