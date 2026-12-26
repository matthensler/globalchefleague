#!/usr/bin/env python3
"""
Global Chef League — static site generator.

You do NOT need to run this to publish the site: every page is already built.
Run it only if you'd rather edit the settings, chefs, or events below once
and regenerate all pages:

    python3 _build/build.py

It rewrites the .html files in the site folder. Anything you hand-edited in
those .html files will be overwritten, so pick one way of editing and stick
with it.
"""
import html, os, json
from pathlib import Path

# ============================================================
# 1. SETTINGS — change these
# ============================================================
SITE_URL      = "https://www.globalchefleague.com"    # used for canonical links + sitemap
STRIPE_LINK   = "https://buy.stripe.com/aFa4gB5Kd0nX3OP5Y89ws02"
GTM_ID        = "GTM-PDL674QJ"   # Google Tag Manager container. "" to turn off.
GA4_ID        = "G-BXGJ6DNLDR"   # Google Analytics 4, loaded directly. Don't also add a GA4 tag for this ID inside GTM (double counting).
LANDING_MODE  = True   # True = recruitment landing page only (pre-launch). False = full 9-page site.
FORM_CONTACT  = "https://formspree.io/f/REPLACE_CONTACT_FORM_ID"
FORM_PROFILE  = "https://formspree.io/f/REPLACE_PROFILE_FORM_ID"
SOCIAL = [("Instagram", "https://www.instagram.com/globalchefleague/"), ("Facebook", "https://www.facebook.com/globalchefleague")]
CONTACT_EMAIL = "hello@globalchefleague.com"
BASE_PATH     = "/"   # site root path. "/" for a custom domain (globalchefleague.com).
                      # For a github.io project URL use "/REPO-NAME/". Only the 404 page uses this.
YEAR          = "2026"

# ============================================================
# 2. CONTENT DATA
# ============================================================
SERVICES = ["Private dining", "Catering and special events", "Cooking classes", "Corporate events", "Culinary experiences"]
ROLES = ["League Chef", "League Champion"]
TOPICS = ["League Chef membership", "Chef profiles", "Chef Battle", "Sponsorships & partnerships", "Other"]
COUNTRIES = ["United States", "Canada", "Mexico", "United Kingdom", "Other"]

# Sample chefs — illustrative only. Replace with real members.
# primary_role: "League Chef" or "Chapter President". achievements: ["League Champion"] etc.
CHEFS = [
    dict(slug="james-rivera", no="01", name="James Rivera", city="Los Angeles, California", region="California",
         primary_role="League Chef", achievements=[], titles=[], chapter="",
         specialty="Modern Mexican", rate="From $95/guest", stat_rate="$95 / guest", area="Greater Los Angeles",
         bio="James grew up cooking in his family's taquería in Boyle Heights and went on to run kitchens across Los Angeles. Today he cooks modern Mexican tasting menus for private dinners and small events, built around heirloom corn, wood-grilled proteins and salsas made to order.",
         services=[("Private dining", "From $95/guest"), ("Catering and special events", "From $65/guest"), ("Cooking classes", "From $80/person")],
         specialties=["Modern Mexican", "Heirloom corn", "Wood-fired", "Tasting menus"],
         email="james@example.com", phone="", website="#", instagram="#", booking=""),
    dict(slug="maria-santos", no="02", name="Maria Santos", city="Miami, Florida Chapter", region="Florida",
         primary_role="Chapter President", achievements=[], titles=[], chapter="Miami",
         specialty="Latin Caribbean", rate="From $85/guest", stat_rate="$85 / guest", area="South Florida",
         bio="Maria spent twelve years running banquet kitchens on Miami Beach before launching her own catering company. Her menus pull from her Cuban and Puerto Rican roots, cooked over live fire for groups of ten to four hundred. As Miami Chapter President she hosts the city's Chef Battle qualifiers.",
         services=[("Catering and special events", "From $85/guest"), ("Private dining", "From $140/guest"), ("Corporate events", "Contact for Pricing"), ("Culinary experiences", "Contact for Pricing")],
         specialties=["Cuban", "Puerto Rican", "Live-fire", "Seafood", "Large-format events"],
         email="maria@example.com", phone="", website="#", instagram="#", booking="#"),
    dict(slug="darnell-brooks", no="03", name="Darnell Brooks", city="Chicago, Illinois", region="Illinois",
         primary_role="League Chef", achievements=["League Champion"], titles=["Chicago Chef Battle Champion"], chapter="",
         specialty="Southern, Live-fire", rate="Contact for Pricing", stat_rate="Contact for Pricing", area="Chicagoland",
         bio="Darnell cooks Southern food the long way: whole-hog smoke, cast iron and slow braises. After years on the line in Chicago's West Loop he started a live-fire catering business, and he took the Chicago Chef Battle title on the strength of a smoked short rib nobody has stopped talking about.",
         services=[("Catering and special events", "Contact for Pricing"), ("Corporate events", "Contact for Pricing"), ("Culinary experiences", "Contact for Pricing")],
         specialties=["Southern", "Live-fire", "Smoked meats", "Cast iron"],
         email="darnell@example.com", phone="", website="#", instagram="#", booking=""),
    dict(slug="aiko-tanaka", no="04", name="Aiko Tanaka", city="Vancouver, Canada", region="British Columbia",
         primary_role="League Chef", achievements=[], titles=[], chapter="",
         specialty="Japanese, Plant-based", rate="From $120/class", stat_rate="$120 / class", area="Metro Vancouver",
         bio="Aiko trained in Osaka before moving to Vancouver, where she now teaches hands-on Japanese cooking classes with a plant-based focus. Her classes cover dashi, knife work and seasonal vegetable dishes, and she cooks private omakase-style dinners for small groups.",
         services=[("Cooking classes", "From $120/class"), ("Private dining", "From $150/guest"), ("Culinary experiences", "Contact for Pricing")],
         specialties=["Japanese", "Plant-based", "Knife skills", "Seasonal"],
         email="aiko@example.com", phone="", website="#", instagram="#", booking="#"),
    dict(slug="priya-nair", no="05", name="Priya Nair", city="London, United Kingdom", region="London",
         primary_role="League Chef", achievements=[], titles=[], chapter="",
         specialty="South Indian", rate="From £70/guest", stat_rate="£70 / guest", area="Greater London",
         bio="Priya cooks the South Indian food she grew up with in Kerala: coconut curries, fresh dosa and seafood moilee. She runs supper clubs across London and caters weddings and corporate events with menus built around regional spice blends she grinds herself.",
         services=[("Private dining", "From £70/guest"), ("Catering and special events", "From £45/guest"), ("Corporate events", "Contact for Pricing")],
         specialties=["South Indian", "Kerala", "Seafood", "Supper clubs"],
         email="priya@example.com", phone="", website="#", instagram="#", booking=""),
    dict(slug="luca-bianchi", no="06", name="Luca Bianchi", city="Pasadena, California", region="California",
         primary_role="League Chef", achievements=[], titles=[], chapter="",
         specialty="Italian, Fresh pasta", rate="From $110/guest", stat_rate="$110 / guest", area="San Gabriel Valley",
         bio="Luca learned to roll pasta in his grandmother's kitchen in Bologna and has been doing it by hand ever since. He cooks private Italian dinners across the San Gabriel Valley and teaches fresh-pasta classes for groups, couples and corporate team events.",
         services=[("Private dining", "From $110/guest"), ("Cooking classes", "From $95/person"), ("Corporate events", "Contact for Pricing")],
         specialties=["Italian", "Fresh pasta", "Emilia-Romagna", "Hand-rolled"],
         email="luca@example.com", phone="", website="#", instagram="#", booking="#"),
]
HECTOR_BIO = "My culinary journey began at the age of five, standing beside my father in our family kitchen. My father was a chef in Cuba, and he taught me something that has stayed with me throughout my life: great cooking isn't just about ingredients or techniques—it's about love, family, and the memories we create around the table.\n\nAs a second-generation Cuban American chef, I have dedicated over 37 years to the culinary profession, blending the bold, soulful flavors of my Cuban heritage with the precision and elegance of classical French cuisine.\n\nI am a proud graduate of Johnson & Wales University, but I often say that while culinary school taught me technique, my father taught me how to cook with my heart.\n\nThroughout my career, I've had the privilege of cooking for an extraordinary range of guests, from intimate family gatherings and elegant weddings to corporate events and high-profile clientele, including George Foreman, Stevie Wonder, and the Washington Nationals.\n\nToday, as the Founder and Executive Chef of Moya’s Maison de Sabor, based in Spotsylvania, Virginia, I specialize in private dining, catering, personalized culinary experiences, and hands-on cooking classes.\n\nMy signature dish, Ropa Vieja, holds a special place in my heart. It was one of the first dishes my father taught me to prepare, and every time I make it, I honor his legacy and the traditions that shaped me.\n\nWhat makes my cooking unique is my philosophy: Keep it simple, respect the ingredients, and let the flavors speak for themselves. I believe exceptional food doesn't need to be complicated. It needs to be prepared with patience, skill, authenticity, and passion.\n\nFor me, being a chef has never been just a profession. It's my way of connecting people, preserving traditions, and making everyone who sits at my table feel like family.\n\nI am the chef I am today because of my father. His lessons are the foundation of everything I create.\n\nAt Moya’s Maison de Sabor, we don't just serve meals. We tell stories, celebrate cultures, and create unforgettable experiences—one plate at a time.\n\nTaste the Tradition. Feel the Soul.\n\n“There's always room for one more at my table!”\n\n— Chef Hector Moya"

# Real, published League Chef members. Photos go in assets/img/chefs/ (leave "" until supplied).
MEMBERS = [
    dict(slug="hector-moya", no="01", name="Hector Moya", sample=False,
         tagline="Founder & Executive Chef, Moya’s Maison de Sabor",
         city="Spotsylvania, Virginia", region="Virginia",
         primary_role="League Chef", achievements=[], titles=[], chapter="",
         specialty="Cuban", rate="From $85", stat_rate="From $85", area="Northern Virginia",
         bio=HECTOR_BIO,
         services=[(x, "Contact for Pricing") for x in ["Private dining", "Catering and special events", "Cooking classes", "Corporate events", "Culinary experiences"]],
         specialties=["Authentic Cuban & Caribbean", "Classic French & Contemporary Fine Dining", "Italian & Mediterranean", "Latin American Fusion", "Private Chef Tasting Menus"],
         email="chef@moyas-maison-de-sabor.com", phone="+15402274798", phone_display="(540) 227-4798",
         website="https://www.moyas-maison-de-sabor.com", instagram="https://www.instagram.com/chefmoya1/", facebook="", booking="",
         photo="assets/img/chefs/hector-moya.jpg", photo_pos="center 22%",
         gallery=["assets/img/chefs/hector-moya-1.jpg"]),
    dict(slug="matt-neary", no="02", name="Matt Neary", sample=False,
         tagline="Louisville Chapter President",
         city="Louisville, Kentucky", region="Kentucky",
         primary_role="Chapter President", achievements=[], titles=[], chapter="Louisville",
         specialty="Fresh Pasta", rate="", stat_rate="", area="Louisville",
         bio=("Chef Matt brings a modern, imaginative approach to the culinary arts, pairing bold flavors with thoughtful technique and refined presentation. "
              "His creativity shines through unexpected ingredient combinations, contrasting textures, and fresh interpretations of familiar dishes.\n\n"
              "With a passion for fine dining and a drive to keep exploring, Matt approaches each plate as an opportunity to express his perspective. "
              "His culinary style balances precision with personality, creating food that is visually striking, full of flavor, and distinctly his own."),
         services=[(x, "Contact for Pricing") for x in ["Private dining", "Catering and special events", "Cooking classes", "Corporate events", "Culinary experiences"]],
         specialties=["Modern Cuisine", "Wood-Fired & Open Fire", "Tasting Menus", "Fresh Pasta", "Pizza"],
         email="louisville@globalchefleague.com", phone="", phone_display="",
         website="", instagram="", facebook="", booking="",
         photo="assets/img/chefs/matt-neary.jpg", photo_pos="center 20%",
         gallery=[]),
    dict(slug="steve-ingber", no="03", name="Steve Ingber", sample=False,
         tagline="Chef & Owner, MileHighCook",
         city="Denver, Colorado", region="Colorado",
         primary_role="League Chef", achievements=[], titles=[], chapter="",
         specialty="Tasting Menus", rate="From $100/person", stat_rate="From $100", area="Mountain West",
         bio=("I’m Steve Ingber, chef and owner of MileHighCook in Denver. I came to cooking after fifteen years as a marketing executive, trained at the Culinary Institute of America, and cooked in New York kitchens before bringing that cooking into people’s homes and mountain rentals across Colorado, Utah, Arizona and Wyoming. I’ve competed at Taste of Vail and cooked at the Food & Wine Classic in Aspen, and my team has cooked more than 500 dinners, ski weeks, weddings and cooking classes.\n\n"
              "My food is seasonal and built around where you are: local ranchers, regional farms, Colorado cheesemakers and small bakers I trust. Every menu is written for the people at the table, starting from what they love and what anyone can’t eat. I check every guest’s allergies twice, shop everything myself, serve it restaurant style, and leave the kitchen cleaner than I found it."),
         services=[("Private dining", "From $150/person"), ("Catering and special events", "From $100/person"), ("Cooking classes", "From $100/person"), ("Corporate events", "From $100/person"), ("Culinary experiences", "From $100/person")],
         specialties=["Seasonal Colorado Cooking", "Custom Tasting Menus", "Family-Style Dinner Parties", "Wedding & Event Catering", "Hands-On Cooking Classes"],
         email="steve@milehighcook.net", phone="+15169961202", phone_display="(516) 996-1202",
         website="https://milehighcook.net", instagram="https://www.instagram.com/themilehighcook/", facebook="https://www.facebook.com/MileHighCook", booking="https://milehighcook.net/contact-us",
         photo="assets/img/chefs/steve-ingber.jpg", photo_pos="center 20%",
         gallery=["assets/img/chefs/steve-ingber-1.jpg"]),
    dict(slug="chris-jones", no="04", name="Chris Jones", sample=False,
         tagline="Executive Chef & Concept Developer, Carrot & Daikon",
         city="Kansas City, Missouri", region="Missouri",
         primary_role="League Chef", achievements=["League Champion"], titles=["Kansas City Chef Battle Champion"], chapter="",
         specialty="Southeast Asian", rate="From $90", stat_rate="From $90", area="Greater Kansas City",
         bio='Chef Chris Jones is a Kansas City-based chef, culinary creative, and entrepreneur whose approach to food is driven by curiosity, craftsmanship, and a desire to challenge the expected.\n\nWith a background in executive chef leadership, restaurant development, catering, and independent culinary ventures, Chris has built his career around more than cooking. His experience spans the demands of running professional kitchens, developing culinary concepts, mentoring teams, designing menus, and creating experiences that leave a lasting impression.\n\nHis culinary identity draws inspiration from a broad range of traditions, with a particular appreciation for Southeast Asian cuisine, modern American cooking, and the intersection of global flavors. He enjoys taking familiar ingredients and techniques, looking at them from a different perspective, and creating something unexpected without losing the integrity of the food.\n\nThroughout his career, Chris has held executive culinary roles at Vivilore and Kahi-Noy, developing his ability to move between distinct culinary environments while maintaining a focus on quality, execution, and innovation.\n\nHis latest creative venture, Carrot & Daikon, represents an extension of that philosophy. Built around bold flavors, fresh ingredients, and approachable food, the concept explores the energy of Southeast Asian street food through a contemporary Kansas City lens.\n\nChris believes great cooking is about more than technical ability or beautiful presentation. It’s about understanding ingredients, respecting traditions, taking creative risks, and creating moments that bring people together.\n\nWhether leading a kitchen, developing a new concept, executing a private dining experience, or building an independent brand, his goal remains the same: to create food with intention, personality, and a point of view.',
         services=[("Private dining", "From $125/dinner"), ("Catering and special events", "Contact for Pricing"), ("Cooking classes", "Contact for Pricing"), ("Corporate events", "Contact for Pricing"), ("Culinary experiences", "From $150")],
         specialties=["Modern American", "Southeast Asian", "Southeast Asian Street Food", "Tasting Menus", "Global Flavors"],
         email="chrisejones816@gmail.com", phone="+18163790014", phone_display="(816) 379-0014",
         website="", instagram="https://www.instagram.com/carrot_daikon.kc/", facebook="", booking="",
         photo="assets/img/chefs/chris-jones.jpg", photo_pos="center 25%",
         gallery=["assets/img/chefs/chris-jones-1.jpg"]),
    dict(slug="christina-trikoris", no="05", name="Christina", sample=False,
         tagline="Baking & Pastry Chef · Army Veteran",
         city="Clarksville, Tennessee", region="Tennessee",
         primary_role="League Chef", achievements=[], titles=["2022 World Food Championship Jelly & Biscuit Queen Champion", "2021 World Food Championship, Biscuits & Jam: 2nd Place", "Top 20, Taste of America Challenge (Golden Ticket to the 2024 WFC Dessert Competition)"], chapter="",
         specialty="Baking & Pastry", rate="", stat_rate="", area="Clarksville, TN & Fort Campbell, KY",
         specialty_stat=True,  # show Specialty in the header instead of her first title
         bio="I'm originally from Alabama and an Army veteran. I've worked in restaurants and military kitchens, and taught Culinary Arts and Advanced Pastry. Baking has always been my passion. I love getting creative in the kitchen, trying different flavor combinations, and taking a traditional recipe and giving it my own spin.\n\nHonors include the Chairman of the Joint Chiefs of Staff Challenge Coin, presented by Admiral Michael G. Mullen (2009), and the 101st Sustainment Brigade Coin for Excellence (2008), received while serving as an Army cook in a dining facility.",
         services=[],
         specialties=["Baking & Pastry", "Southern Cuisine", "Greek Cuisine"],
         email="cltrikoris@crimson.ua.edu", phone="", phone_display="",
         website="", instagram="https://www.instagram.com/chaos_baker_/", facebook="", tiktok="https://www.tiktok.com/@chaos_baker_84", booking="",
         photo="assets/img/chefs/christina-trikoris.jpg", photo_pos="center 20%",
         gallery=["assets/img/chefs/christina-trikoris-1.jpg"]),
]

# ---- Profiles published automatically from the Google Form ----
# The "Global Chef League Profiles" Apps Script writes one JSON file per chef to _data/chefs/
# (public fields only) and its photos to assets/img/chefs/. A chef listed above always wins
# over a JSON file with the same slug, so hand-edited profiles are never overwritten.
FORM_DEFAULTS = dict(sample=False, tagline="", city="", region="", primary_role="League Chef",
                     achievements=[], titles=[], chapter="", specialty="", rate="", stat_rate="",
                     area="", bio="", services=[], specialties=[], email="", phone="",
                     phone_display="", website="", instagram="", facebook="", tiktok="",
                     booking="", photo="", photo_pos="center 25%", gallery=[], specialty_stat=True)



FAQ_LINKS = [("Host Communities page", "chef-battle/communities/"), ("Chef Battle Nationals page", "chef-battle/nationals/"),
             ("Chef Relief page", "chef-relief/"), ("Golden Spoon page", "food-travel/introducing-the-golden-spoon/")]
def faq_a(a):
    """Escape an FAQ answer for HTML and turn page names, site URLs and emails into links (FAQ schema keeps plain text)."""
    h = e(a)
    for label, path in FAQ_LINKS:
        h = h.replace(label, f'<a href="{{R}}{path}">{label}</a>')
    h = re.sub(r'(?<![\w@/])(?:www\.)?globalchefleague\.com/([\w\-/]*)', lambda m: f'<a href="{{R}}{m.group(1)}">{m.group(0)}</a>', h)
    h = re.sub(r'([\w.+-]+@globalchefleague\.com)', r'<a href="mailto:\1">\1</a>', h)
    return h

def nice_area(a):
    """Capitalize lowercase words in free-text service areas (e.g. 'carolinas' -> 'Carolinas'); keep small words and existing caps."""
    small = {"and", "or", "of", "the", "in", "to", "&"}
    ws = (a or "").split()
    return " ".join(w if (w != w.lower() or (i and w in small)) else w[:1].upper() + w[1:] for i, w in enumerate(ws))

def _load_form_chefs():
    folder = Path(__file__).resolve().parent.parent / "_data" / "chefs"
    have = {m["slug"] for m in MEMBERS}
    for f in sorted(folder.glob("*.json")) if folder.exists() else []:
        try:
            raw = json.loads(f.read_text(encoding="utf-8"))
        except ValueError as err:
            print(f"Skipping {f.name}: {err}")
            continue
        c = dict(FORM_DEFAULTS, **{k: v for k, v in raw.items() if k in FORM_DEFAULTS or k in ("slug", "name")})
        if not c.get("slug") or not c.get("name") or c["slug"] in have:
            continue
        c["services"] = [tuple(x) for x in c["services"]]
        # Drop junk titles like "N/A" that the form splits into "N" and "A"
        c["titles"] = [t for t in c.get("titles", []) if len(t.strip()) > 2 and t.strip().lower() not in ("n/a", "none", "not yet")]
        c["no"] = f"{len(MEMBERS) + 1:02d}"
        MEMBERS.append(c)
        have.add(c["slug"])

_load_form_chefs()

# Which chef is featured in the home hero card
FEATURED = "maria-santos"

# Sample events — replace with real dates. apply: link for the Apply button.
EVENTS = [
    dict(date="NOV 14", short="Nov 14", city="Pasadena", place="Pasadena, California", stage="City Battle", status="Applications open", apply="contact/?topic=Competitions"),
    dict(date="DEC 05", short="Dec 05", city="Las Vegas", place="Las Vegas, Nevada", stage="City Battle", status="Applications open", apply="contact/?topic=Competitions"),
    dict(date="JAN 23", short="Jan 23", city="Miami", place="Miami, Florida", stage="City Battle", status="Opening soon", apply="contact/?topic=Competitions"),
    dict(date="MAR 06", short="Mar 06", city="Chicago", place="Chicago, Illinois", stage="City Battle", status="Opening soon", apply="contact/?topic=Competitions"),
]

PILLARS = [
    ("01", "Compete", "Take on talented chefs in official Chef Battle competitions, with the opportunity to advance toward the World Chef Cup. No additional competition entry fees for members."),
    ("02", "Get Discovered", "Create your own League Chef profile to showcase your experience, specialties, and culinary services."),
    ("03", "Get Booked", "Promote your rates and contact information so customers can reach you directly. No booking commissions or middlemen."),
]
PATH = [("01", "Compete locally", "Chef Battle city events", ""), ("02", "Qualify for the World Chef Cup", "World Chef Cup", "gold")]
INCLUDES = [
    ("01", "Compete in Chef Battle", "Apply to compete in official Chef Battle events around the world without additional competition entry fees. Competition spots are limited and selection is not guaranteed."),
    ("02", "Get Your Own League Chef Profile", "Showcase your experience, photos, specialties, and culinary services on your own public profile."),
    ("03", "Promote Your Services", "List your rates and contact information for private dining, catering, cooking classes, and more."),
    ("04", "Keep What You Earn", "Customers contact and book you directly. Global Chef League doesn't take a commission."),
    ("05", "Work Toward the World Chef Cup", "Compete for recognition and the opportunity to qualify for the World Chef Cup."),
    ("06", "Stay Connected", "Get updates about upcoming competitions, league news, and opportunities for League Chefs."),
]
GLANCE = [("Annual membership", "$25/year", True), ("Membership title", "League Chef", False), ("Chef Battle entry fees", "Free for active members", True),
          ("Public chef profile", "Included", False), ("Promote culinary services", "Included", False), ("Booking commissions", "0%", True),
          ("Chapter President designation", "By appointment", False), ("League Champion recognition", "Earned through competition", False)]
FAQS = [
    ("Who can become a League Chef?", "Membership is open to professional chefs, private chefs, caterers, culinary students, and aspiring chefs. Individual competitions may have additional eligibility requirements."),
    ("Do I need to be a League Chef to compete in Chef Battle?", "Yes. Active Global Chef League membership is required to compete in official Chef Battle competitions."),
    ("Is there an additional competition entry fee?", "No. Active League Chefs do not pay additional Chef Battle competition entry fees. Travel, accommodations, and personal expenses are not included."),
    ("Can I promote my culinary services?", "Yes. Your membership includes a public League Chef profile where you can showcase your experience, services, rates, and contact information."),
    ("Does Global Chef League take a commission on bookings?", "No. Customers contact you directly, and you manage your own bookings and payments."),
    ("Will I receive guaranteed bookings?", "No. Your profile makes it easier for potential customers to discover you, but bookings are not guaranteed."),
    ("What is a Chapter President?", "Chapter Presidents are designated local leaders who help grow Global Chef League and support Chef Battle competitions in their markets."),
    ("What is a League Champion?", "League Champion is a recognition given to chefs who have earned an official championship title through a recognized competition."),
    ("Does membership renew automatically?", "Yes. Membership renews annually unless canceled before the next renewal date."),
    ("Can I cancel my membership?", "Yes. You can cancel future renewals through the subscription management link provided. Your membership remains active through the paid term, subject to the Membership Terms."),
    ("Can I get a refund?", "No. All sales are final. Membership fees are non-refundable, including for any unused part of a membership year. You can cancel future renewals at any time, and your membership stays active through the end of the term you paid for."),
    ("When will my profile be created?", "Your profile is created only after you submit your profile information. After checkout we'll email you a link to our profile form, where you add your photo, bio, services, rates and contact details. Once we receive your submission and verify your membership, we'll create and publish your profile. If you don't submit your information, we can't create your profile."),
]
ROLE_CARDS = [
    ("League Chef", "", "League Chefs", "The heart of Global Chef League. Culinary professionals who showcase their skills, promote their services, and participate in the league."),
    ("Chapter President", "navy", "Chapter Presidents", "Local leaders who help bring chefs together, grow the league, and support competitions in their communities."),
    ("League Champion", "gold", "League Champions", "Chefs recognized for earning official championship titles through competition."),
]

CTA_JOIN = "Become a League Chef — $25/Year"
SUPPORT = "Join Global Chef League for just $25 a year. Create your chef profile, promote your services, and apply to compete in Chef Battle events without additional entry fees."

# ============================================================
# 3. TEMPLATE HELPERS
# ============================================================
ROOT = Path(__file__).resolve().parent.parent
e = lambda s: html.escape(str(s), quote=True)

def badge(label, on_navy=False):
    if label == "Chapter President":
        cls = "badge--ink-inv" if on_navy else "badge--ink"
    elif label == "League Champion":
        cls = "badge--award"
    else:
        cls = "badge--outline-inv" if on_navy else "badge--outline"
    return f'<span class="badge {cls}">{e(label)}</span>'

def chef_badges(c, on_navy=False):
    labels = [c["primary_role"]] + c["achievements"]
    return '<div class="badges">' + "".join(badge(l, on_navy) for l in labels) + "</div>"

# Placeholder photos (free Unsplash License, loaded from Unsplash's CDN). Replace before launch.
UNSPLASH = "https://images.unsplash.com/{id}?auto=format&fit=crop&w={w}&q=70"
PHOTOS = {
    "profile":   "photo-1697898109582-40f15c65f174",   # chef in chef's hat holding a plated dish
    "dish":      "photo-1467003909585-2f8a72700288",   # salmon fillet with salsa
    "event1":    "photo-1555244162-803834f70033",      # catering buffet with chafing dishes
    "event2":    "photo-1503453776591-b4548af666a2",   # chef garnishing a dish
}

def ph(label, light=False, extra="", photo=None, w=900, pos="center"):
    img = ""
    if photo and PHOTOS.get(photo):
        src = UNSPLASH.format(id=PHOTOS[photo], w=w)
        img = f'<img src="{src}" alt="{e(label)}" loading="lazy" style="object-position:{pos}">'
    return f'<div class="ph{" ph--light" if light else ""}" {extra}>{e(label)}{img}</div>'

def head_block(title, rule_cls="rule", eyebrow=None, h="h2", hcls="h2", extra=""):
    eb = f'<div class="eyebrow">{e(eyebrow)}</div>' if eyebrow else ""
    return f'<div class="section-head">{eb}<{h} class="{hcls}">{title}<span class="dot">.</span></{h}><div class="{rule_cls}"></div>{extra}</div>'

def btn(label, href, kind="primary", size="", block=False, attrs=""):
    cls = f"btn btn--{kind}" + (f" btn--{size}" if size else "") + (" btn--block" if block else "")
    return f'<a class="{cls}" href="{e(href)}" {attrs}>{e(label)}</a>'

NAV = [("Find a Chef", "chefs/"), ("Competitions", "competitions/"), ("Membership", "membership/"), ("About", "about/")]
# Navigation while the site is in landing (recruitment) mode
LANDING_NAV = [("Chef Battle", "chef-battle/"), ("Food + Travel", "food-travel/"), ("Chef Relief", "chef-relief/"), ("For Chefs", "join/")]
# Extra pages to publish alongside the landing page. Turn on when ready
# (e.g. the Find a Chef directory once there are enough member profiles).
EXTRA_PAGES = {"directory": False, "membership": False, "about": False, "contact": False}


SOCIAL_ICONS = {
    "Instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.4" cy="6.6" r="1.3" fill="currentColor"/></svg>',
    "Facebook": '<svg viewBox="4 3.5 16 18" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1z"/></svg>',
}

def social_links():
    return '<div class="foot-social">' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="Global Chef League on {n}">{SOCIAL_ICONS[n]}</a>' for n, u in SOCIAL) + '</div>'

def page(path, title, desc, body, active=None, noindex=False, image=None, jsonld=None, crumbs=None,
         content_group=None, og_type="website", head_extra="", faqs=None):
    minimal = LANDING_MODE
    depth = path.count("/")  # "chefs/maria-santos/index.html" -> 2
    r = BASE_PATH if path == "404.html" else "../" * depth
    links = "".join(
        f'<a class="nav-link" href="{r}{href}"{" aria-current=\"page\"" if label == active else ""}>{label}</a>' for label, href in NAV)
    canonical = SITE_URL.rstrip("/") + "/" + path.replace("index.html", "")
    full_title = title if (title.startswith("Global Chef League") or len(title) + 21 > 65) else f"{title} | Global Chef League"
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    share = SITE_URL.rstrip("/") + "/" + (image or "assets/img/share/share-gcl.jpg")
    ld = list(jsonld or [])
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL.rstrip("/") + "/" + u} for i, (n, u) in enumerate(crumbs)]})
    if faqs:
        # Visible FAQ + FAQPage schema (AEO): short answers people (and answer engines) can quote.
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
        fq_html = "".join(f'<details><summary>{e(q)}</summary><p>{faq_a(a)}</p></details>' for q, a in faqs)
        body += f'''<section class="section" id="faq" style="scroll-margin-top:76px"><div class="wrap side-grid">
<div class="stack"><h2 class="h2 h2--sm">Frequently Asked Questions<span class="dot">.</span></h2><div class="rule"></div><p>More questions? Email <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>.</p></div>
<div class="faq">{fq_html}</div></div></section>'''
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    body = body.replace("{R}", r)
    if minimal:
        foot_extra = "".join(f'<a href="{r}{h}">{l}</a>' for k, l, h in [("directory", "Find a Chef", "chefs/"), ("membership", "Membership", "membership/"), ("about", "About", "about/"), ("contact", "Contact", "contact/")] if EXTRA_PAGES[k])
        llinks = "".join(
            f'<a class="nav-link" href="{r}{href}"{" aria-current=\"page\"" if label == active else ""}>{label}</a>' for label, href in LANDING_NAV)
        header = f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r or './'}" aria-label="Global Chef League home"><img src="{r}assets/img/gcl-logo-horizontal.svg" alt="Global Chef League" width="285" height="28"></a>
    <button class="nav-toggle" aria-controls="site-nav" aria-expanded="false" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {llinks}
      <a class="btn btn--primary btn--sm" href="{e(STRIPE_LINK)}">Join Now</a>
    </nav>
  </div>
</header>'''
        footer = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><img src="{r}assets/img/gcl-logo-stacked-white.svg" alt="Global Chef League" width="115" height="96"><p class="foot-tag">Compete. Get Discovered. Get Booked.</p>{social_links()}</div>
      <div class="foot-col"><div class="eyebrow">The League</div><a href="{e(STRIPE_LINK)}">Become a League Chef — $25/Year</a><a href="{r}join/#profile">See a Sample Profile</a><a href="{r}join/#faq">FAQ</a>{foot_extra}</div>
      <div class="foot-col"><div class="eyebrow">Programs</div><a href="{r}chef-battle/">Chef Battle</a><a href="{r}chef-battle/nationals/">Chef Battle Nationals</a><a href="{r}chef-relief/">Chef Relief</a><a href="{r}food-travel/">Food + Travel</a></div>
      <div class="foot-col"><div class="eyebrow">Questions</div><a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a><a href="{r}terms/">Terms &amp; Conditions</a><a href="{r}privacy/">Privacy Policy</a></div>
    </div>
    <div class="foot-bottom"><span>© <span id="year">{YEAR}</span> Global Chef League</span><span>A <a href="https://hoptoit.events" target="_blank" rel="noopener">Hop To It</a> Production</span></div>
  </div>
</footer>'''
    else:
        header = f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r or './'}" aria-label="Global Chef League home"><img src="{r}assets/img/gcl-logo-horizontal.svg" alt="Global Chef League" width="285" height="28"></a>
    <button class="nav-toggle" aria-controls="site-nav" aria-expanded="false" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <a class="btn btn--primary btn--sm" href="{r}membership/">Join Now</a>
    </nav>
  </div>
</header>'''
        footer = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><img src="{r}assets/img/gcl-logo-stacked-white.svg" alt="Global Chef League" width="115" height="96"><p class="foot-tag">Compete. Get Discovered. Get Booked.</p>{social_links()}</div>
      <div class="foot-col"><div class="eyebrow">Explore</div><a href="{r}chefs/">Find a Chef</a><a href="{r}competitions/">Competitions</a><a href="{r}membership/">Membership</a><a href="{r}about/">About</a><a href="{r}contact/">Contact</a></div>
      <div class="foot-col"><div class="eyebrow">Legal</div><a href="{r}terms/">Terms &amp; Conditions</a><a href="{r}privacy/">Privacy Policy</a><a href="{r}directory-disclaimer/">Directory Disclaimer</a></div>
      <div class="foot-col"><div class="eyebrow">The League</div><a href="{r}competitions/">Chef Battle</a><a href="{r}competitions/#world-chef-cup">World Chef Cup</a><span>ChefCon</span></div>
    </div>
    <div class="foot-bottom"><span>© <span id="year">{YEAR}</span> Global Chef League</span><span>A <a href="https://hoptoit.events" target="_blank" rel="noopener">Hop To It</a> Production</span></div>
  </div>
</footer>'''
    gtm_head = (f"""<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM_ID}');</script>
<!-- End Google Tag Manager -->
""" if GTM_ID else "")
    # Content group lets GA4 report sections (e.g. Food + Travel) on their own.
    cg = (", {'content_group':" + json.dumps(content_group) + "}") if content_group else ""
    if GA4_ID:
        gtm_head += f"""<!-- Google Analytics 4 -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4_ID}'{cg});</script>
"""
    gtm_body = (f"""<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
""" if GTM_ID else "")
    out = f"""<!doctype html>
<html lang="en">
<head>
{gtm_head}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<link rel="canonical" href="{e(canonical)}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Global Chef League">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{e(share)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(full_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(share)}">
{ld_html}
{head_extra}<meta name="theme-color" content="#0F1E3C">
<link rel="icon" href="{r}assets/img/gcl-icon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/montserrat-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/barlow-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{SITE_CSS.replace("../fonts/", r + "assets/fonts/")}</style>
</head>
<body>
{gtm_body}<a class="skip" href="#main">Skip to content</a>
{header}
<main id="main">
{body}
</main>
{footer}
<script src="{r}assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    PAGES.append((path, noindex))

PAGES = []
# Version tag added to the CSS/JS links so browsers always load the latest files after an upload.
import hashlib
SITE_CSS = (ROOT / "assets/css/styles.css").read_text(encoding="utf-8")
ASSET_V = hashlib.md5((ROOT / "assets/css/styles.css").read_bytes() + (ROOT / "assets/js/site.js").read_bytes()).hexdigest()[:8]

def chef_by(slug):
    return next(c for c in CHEFS if c["slug"] == slug)

def options(items, placeholder, selected=""):
    o = f'<option value="">{e(placeholder)}</option>'
    return o + "".join(f'<option{" selected" if i == selected else ""}>{e(i)}</option>' for i in items)

# ============================================================
# 4. PAGES
# ============================================================
def home():
    f = chef_by(FEATURED)
    ticker = "".join(f'<a href="{{R}}competitions/#upcoming">{e(ev["short"])} <span class="city">· {e(ev["city"])}</span></a>' for ev in EVENTS)
    pillars = "".join(f'<div class="pillar"><div class="num">{n}</div><h3 class="h3">{e(t)}</h3><p>{e(b)}</p></div>' for n, t, b in PILLARS)
    cards = "".join(f'''<a class="chef-card" href="{{R}}chefs/{c["slug"]}/"><div class="photo">{ph("Chef photo", True)}<div class="ph-no">{c["no"]}</div></div><div class="info"><div class="name">Chef {e(c["name"])}</div><div class="muted">{e(c["city"])}</div>{chef_badges(c)}</div></a>''' for c in CHEFS[:4])
    path = "".join(f'<div class="path-step"><div class="num {g}">{n}</div><div class="t">{e(t)}</div><div class="s">{e(s)}</div></div>' for n, t, s, g in PATH)
    body = f'''
<section class="bg-navy hero">
  <div class="wrap hero-grid">
    <div class="stack-lg">
      <span class="badge badge--brand badge--capsule">League Chef Membership</span>
      <h1 class="h-hero">Compete.<br>Get Discovered.<br>Get Booked<span class="dot">.</span></h1>
      <p>Join Global Chef League as a League Chef to showcase your talent, promote your services, and compete in Chef Battle events around the world.</p>
      <div class="btn-row">{btn("Join for $25/Year", STRIPE_LINK, "primary", "lg")}{btn("Find a Chef", "{R}chefs/", "inverse", "lg")}</div>
    </div>
    <a class="feature-card" href="{{R}}chefs/{f["slug"]}/">
      <div class="ph" style="height:380px">League Chef portrait<div class="ph-no">{f["no"]}</div></div>
      <div class="info"><div class="name">Chef {e(f["name"])}</div><div class="muted">{e(f["city"])}</div><div class="badges">{badge(f["primary_role"])}{badge("League Chef") if f["primary_role"] != "League Chef" else ""}</div></div>
    </a>
  </div>
</section>
<div class="ticker" aria-label="Upcoming Chef Battle events"><div class="wrap"><span style="color:var(--red)">Up next</span>{ticker}</div></div>

<section class="section bg-bone">
  <div class="wrap">
    {head_block("More Opportunities for Chefs", eyebrow="Why Join")}
    <div class="grid g-3">{pillars}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="roster-head">
      <div class="stack"><div class="eyebrow">The Roster</div><h2 class="h2">Meet Our League Chefs<span class="dot">.</span></h2><div class="lead">Discover culinary talent from around the world.</div></div>
      <div class="stack-lg" style="gap:20px"><p>Explore chef profiles, browse services and rates, and connect directly with chefs for private dining, catering, cooking classes, and more.</p>{btn("Find a Chef", "{R}chefs/", "secondary")}</div>
    </div>
    <div class="grid g-4" style="gap:24px">{cards}</div>
    <p class="legal" style="margin-top:20px">Illustrative profiles; not actual GCL members.</p>
  </div>
</section>

<section class="section bg-navy">
  <div class="wrap split-72">
    <div class="stack" style="gap:20px">
      <div class="eyebrow">Chef Battle</div>
      <h2 class="h2">Take Your Skills to the Next Level<span class="dot">.</span></h2>
      <p style="font-size:18px">Chef Battle gives League Chefs the opportunity to compete, gain recognition, and work toward the World Chef Cup.</p>
      <p style="font-size:18px">Explore upcoming competitions and see where the next Chef Battle is happening.</p>
      {btn("Explore Competitions", "{R}competitions/")}
    </div>
    <div class="path-grid">{path}</div>
  </div>
</section>

<section class="section bg-bone">
  <div class="wrap join-grid">
    <div class="price-big" aria-label="$25 per year"><span class="cur">$</span><span class="amt">25</span><span class="per">/YEAR</span></div>
    <div class="stack" style="gap:18px">
      <div class="eyebrow">Just $25 Per Year</div>
      <h2 class="h2">Join Global Chef League<span class="dot">.</span></h2>
      <p class="measure" style="font-size:18px">{e(SUPPORT)}</p>
      {btn(CTA_JOIN, STRIPE_LINK, "primary", "lg")}
      <p class="legal measure">Competition participation is subject to eligibility, selection, and availability. Membership does not guarantee bookings or competition placement.</p>
    </div>
  </div>
</section>'''
    page("index.html", "Global Chef League — Compete. Get Discovered. Get Booked.",
         "Join Global Chef League as a League Chef for $25 a year. Showcase your talent, promote your culinary services, and compete in Chef Battle events.", body, active=None)

def family_top():
    """Top of the home page: the whole Global Chef League family, then the League Chef sign-up below."""
    fam = [("chef-battle/crowd-night.jpg", "center", "Live Competition", "Chef Battle", "Local chefs, a 45-minute clock and a crowd that tastes and votes. Win your city and chase the World Chef Cup.", "chef-battle/", "Explore Chef Battle"),
           ("chef-battle/dishes.jpg", "center", "The Publication", "Food + Travel", "Restaurants, destinations, food events and chef stories, with the chefs of the league as your guides.", "food-travel/", "Read Food + Travel"),
           ("food-travel/golden-spoon.jpg", "center", "Recognition", "TASTE Guide · Golden Spoon", "Independent recognition for the restaurants, chefs and signature dishes worth seeking out. Earned, never bought.", "food-travel/introducing-the-golden-spoon/", "Meet the Golden Spoon"),
           ("chef-battle/fish.jpg", "center", "Giving Back", "Chef Relief", "Emergency financial help for chefs facing unexpected hardship. Chefs take care of everyone; we take care of chefs.", "chef-relief/", "Support Chef Relief")]
    cards = "".join(f'''<a class="fam-card" href="{{R}}{u}"><div class="fam-pic"><img src="{{R}}assets/img/{img}" alt="" loading="lazy" style="object-position:{pos}"></div>
<div class="fam-txt"><div class="eyebrow">{e(k)}</div><h3 class="fam-t">{e(t)}</h3><p>{e(d)}</p><span class="fam-go">{e(cta)} →</span></div></a>''' for img, pos, k, t, d, u, cta in fam)
    arts = _load_articles()[:3]
    stories = "".join(_card(a) for a in arts)
    stories_html = f'''<section class="section"><div class="wrap"><div class="ft-head"><h2 class="ft-h2">Latest from Food + Travel<span class="dot">.</span></h2><a class="ft-more" href="{{R}}food-travel/">All Stories →</a></div><div class="ft-cards">{stories}</div></div></section>''' if arts else ""
    HOME_CHEFS = ["hector-moya", "christina-trikoris", "matt-neary"]   # featured on the home page, in this order
    chefs = [next(c for c in MEMBERS if c["slug"] == sl) for sl in HOME_CHEFS]
    ch = "".join(f'''<a class="ft-chef" href="{{R}}chefs/{e(c["slug"])}/"><img src="{{R}}{e(c["photo"])}" alt="Chef {e(c["name"])}" loading="lazy"><div><div class="ft-cat">{e(c.get("primary_role") or "League Chef")}</div><div class="ft-chef-t">Chef {e(c["name"])}</div><p>{e(c.get("city") or "")}</p></div></a>''' for c in chefs)
    chefs_html = f'''<section class="section bg-bone"><div class="wrap"><div class="ft-head"><h2 class="ft-h2">Meet the League Chefs<span class="dot">.</span></h2><a class="ft-more" href="{{R}}join/">Become a League Chef →</a></div><div class="ft-chefs">{ch}</div></div></section>''' if ch else ""
    return f'''
<section class="gcl-hero">
  <div class="gcl-hero-bg" style="background-image:url({{R}}assets/img/chef-battle/chef-at-station.jpg)"></div>
  <div class="wrap gcl-hero-in">
    <div class="eyebrow" style="color:#fff">Global Chef League</div>
    <h1 class="h-hero">Where Chefs Compete, Get Discovered &amp; Get Celebrated<span class="dot">.</span></h1>
    <p>Live cooking competitions, a food and travel publication, culinary recognition and a fund that looks after chefs, all built around the people who cook.</p>
    <div class="btn-row">{btn("Chef Battle Tickets", "{R}chef-battle/fox-cities/", "primary", "lg", attrs='data-track="home_tickets"')}{btn("Become a League Chef", "{R}join/", "inverse", "lg")}</div>
  </div>
</section>
{upcoming_events_strip()}
<section class="section">
  <div class="wrap">
    {head_block("The Global Chef League Family", eyebrow="One League. Four Ways In")}
    <div class="fam-grid">{cards}</div>
  </div>
</section>
{stories_html}
{chefs_html}
'''

def landing():
    c = dict(chef_by("james-rivera"))
    # Landing version: no Chapter President references
    c.update(primary_role="League Chef", chapter="", city=c["city"].replace(" Chapter", ""),
             bio=c["bio"].replace(" As Miami Chapter President she hosts the city's Chef Battle qualifiers.", ""))
    first, rest = c["name"].split()[0], " ".join(c["name"].split()[1:])
    pillars = [
        ("01", "Get Discovered", "Your League Chef profile puts your photo, experience and specialties in the Global Chef League directory, so customers can find you by city, specialty and service."),
        ("02", "Promote Your Services", "Private dining, catering, cooking classes, corporate events. List what you offer and what you charge, priced your way."),
        ("03", "Get Booked Directly", "Customers contact you directly from your profile. No middlemen and no booking commissions. You keep what you earn."),
    ]
    pil = "".join(f'<div class="pillar"><div class="num">{n}</div><h3 class="h3">{e(t)}</h3><p>{e(b)}</p></div>' for n, t, b in pillars)
    order = ["02", "03", "04", "06", "01", "05"]
    incd = {n: (t, b) for n, t, b in INCLUDES}
    inc = "".join(f'<div class="inc"><div class="num">0{i+1}</div><div class="t">{e(incd[n][0])}</div><p>{e(incd[n][1])}</p></div>' for i, n in enumerate(order))
    glance = [("Public chef profile", "Included", False), ("Chef directory listing", "Included", False), ("Promote culinary services", "Included", False),
              ("Booking commissions", "0%", True), ("Annual membership", "$25/year", True), ("Membership title", "League Chef", False),
              ("Chef Battle entry fees", "Free for active members", True), ("League Champion recognition", "Earned through competition", False)]
    gl = "".join(f'<div class="glance-row"><span class="b">{e(b)}</span><span class="d{" hi" if hi else ""}">{e(d)}</span></div>' for b, d, hi in glance)
    faqs = [FAQS[3], FAQS[4], FAQS[5], FAQS[0],
            ("What goes on my profile?", "Your photo, a short bio, the services you offer with starting rates, your culinary specialties, a photo gallery, and how customers can reach you: email, phone, website, booking link and social media."),
            FAQS[11], FAQS[1], FAQS[2], FAQS[8], FAQS[9], FAQS[10]]
    fq = "".join(f'<details><summary>{e(q)}</summary><p>{faq_a(a)}</p></details>' for q, a in faqs)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    svcs = "".join(f'<div class="svc"><span class="n">{e(n)}</span><span class="r">{e(r)}</span></div>' for n, r in c["services"])
    specs = "".join(f'<span class="badge badge--wash">{e(x)}</span>' for x in c["specialties"])
    svc_tags = "".join(f'<span class="svc-tag">{e(x)}</span>' for x in SERVICES)
    steps = [("01", "Join for $25/Year", "Check out securely through Stripe. Your membership starts right away."),
             ("02", "Build Your Profile", "Add your photo, bio, services, rates, specialties and how customers can reach you."),
             ("03", "Get Listed & Get Booked", "We verify your membership and publish your profile in the League Chef directory.")]
    how = "".join(f'<div class="pillar"><div class="num">{n}</div><h3 class="h3">{e(t)}</h3><p>{e(b)}</p></div>' for n, t, b in steps)
    path = "".join(f'<div class="path-step"><div class="num {g}">{n}</div><div class="t">{e(t)}</div><div class="s">{e(x)}</div></div>' for n, t, x, g in PATH)
    body = f'''
<section class="bg-navy hero" id="join">
  <div class="wrap hero-grid">
    <div class="stack-lg">
      <span class="badge badge--brand badge--capsule">For Chefs · Now Accepting League Chef Profiles</span>
      <h1 class="h-hero">Get Discovered.<br>Get Booked<span class="dot">.</span></h1>
      <p>Promote yourself and your culinary services with a League Chef profile in the Global Chef League directory. Showcase your experience, list your services and rates, and let customers contact you directly, with no booking commissions.</p>
      <div class="btn-row">{btn("Join Now — $25/Year", STRIPE_LINK, "primary", "lg")}{btn("See a Sample Profile", "#profile", "inverse", "lg")}</div>
      <p class="legal">Secure checkout through Stripe. Renews yearly; cancel anytime. All sales final. See our <a href="{{R}}terms/" style="color:inherit">Terms &amp; Conditions</a>.</p>
    </div>
    <div class="price-card">
      <div class="top"><span>League Chef Membership</span><span class="badge badge--brand">Annual</span></div>
      <div class="price-big" aria-label="$25 per year"><span class="cur">$</span><span class="amt">25</span><span class="per">/YEAR</span></div>
      <ul class="ticks">
        <li>Your own public chef profile</li>
        <li>Listed in the League Chef directory</li>
        <li>Promote your services and rates</li>
        <li>0% booking commissions</li>
        <li>Plus: Chef Battle with no entry fees</li>
      </ul>
      {btn("Join Now", STRIPE_LINK, "primary", "lg", block=True)}
    </div>
  </div>
</section>

<section class="svc-strip">
  <div class="wrap"><span class="label">Get found for</span>{svc_tags}</div>
</section>

<section class="section" id="profile" style="scroll-margin-top:76px">
  <div class="wrap">
    <div class="roster-head">
      <div class="stack"><div class="eyebrow">Your Profile</div><h2 class="h2">Your Profile. Your Business<span class="dot">.</span></h2><div class="rule"></div></div>
      <p style="font-size:18px">Every League Chef gets a public profile page in the Global Chef League directory. It works like your own chef website: your story, your services, your rates and your contact details in one shareable link. Here's what yours could look like.</p>
    </div>
    <div class="mock" aria-label="Sample League Chef profile">
      <div class="mock-bar"><span></span><span></span><span></span><div class="mock-url">globalchefleague.com/chefs/{c["slug"]}</div></div>
      <div class="mock-hero">
        <div class="mock-photo">{ph("Your profile photo", photo="profile", w=700, pos="center 20%")}<span class="pin">1</span></div>
        <div class="stack" style="gap:18px">
          <div class="crumbs">Find a Chef / {e(c["region"])}</div>
          <div class="badges">{badge("League Chef", True)}</div>
          <div class="mock-h1">Chef {e(first)}<br>{e(rest)}<span class="dot">.</span></div>
          <div class="profile-loc">{e(c["city"])}</div>
          <div class="stats"><div class="stat"><span class="label">Starting at</span><span class="v">{e(c["stat_rate"])}</span></div><div class="stat"><span class="label">Service area</span><span class="v">{e(nice_area(c["area"]))}</span></div><div class="stat"><span class="label">Specialty</span><span class="v">{e(c["specialty"])}</span></div></div>
        </div>
      </div>
      <div class="mock-body">
        <div>
          <div class="p-sec"><h2>About Me</h2><div class="rule rule--sm"></div><p>{e(c["bio"])}</p></div>
          <div class="p-sec"><h2>My Services <span class="pin pin--inline">2</span></h2><div class="rule rule--sm"></div><div class="svc-list">{svcs}</div></div>
          <div class="p-sec" style="margin-bottom:32px"><h2>Culinary Specialties</h2><div class="rule rule--sm"></div><div class="badges" style="gap:8px">{specs}</div></div>
          <div class="gallery mock-gallery">{ph("Signature dish", True, photo="dish", w=1000, pos="center 80%")}{ph("Event photo", True, photo="event1", w=600)}{ph("Event photo", True, photo="event2", w=600)}<span class="pin pin--gallery">3</span></div>
        </div>
        <div class="contact-card mock-card">
          <span class="pin pin--corner">4</span>
          <div class="eyebrow">Contact &amp; Bookings</div>
          <div class="t">Interested in working with Chef {e(c["name"])}?</div>
          <p>Contact the chef directly to discuss services, availability, and pricing.</p>
          <span class="btn btn--primary btn--lg btn--block" aria-hidden="true">Contact Chef</span>
          <div class="contact-links"><span>Website</span><span>Instagram</span><span>Booking Website</span></div>
          <p class="legal">This chef operates independently. All inquiries, bookings, payments, and service arrangements are handled directly with the chef.</p>
        </div>
      </div>
    </div>
    <div class="grid g-4 callouts">
      <div><span class="pin pin--inline">1</span><div class="t">Your photo &amp; story</div><p>A headshot and bio that show who you are, where you cook and what makes your food yours.</p></div>
      <div><span class="pin pin--inline">2</span><div class="t">Services &amp; rates</div><p>List each service with a starting rate, or "Contact for Pricing". You set your prices.</p></div>
      <div><span class="pin pin--inline">3</span><div class="t">Your best work</div><p>A gallery of signature dishes and events so customers can see what they're booking.</p></div>
      <div><span class="pin pin--inline">4</span><div class="t">Direct contact</div><p>Email, phone, website, Instagram and booking link. Customers reach you, not us.</p></div>
    </div>
    <p class="legal" style="margin-top:28px">Sample profile for illustration. Not an actual Global Chef League member.</p>
    <div style="margin-top:40px">{btn("Create Your Profile — $25/Year", STRIPE_LINK, "primary", "lg")}</div>
  </div>
</section>

<section class="section bg-bone">
  <div class="wrap">
    {head_block("Promote Yourself. Keep What You Earn", eyebrow="Why Join")}
    <div class="grid g-3">{pil}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head_block("How It Works", eyebrow="Three Steps")}
    <div class="grid g-3">{how}</div>
  </div>
</section>

<section class="section bg-bone">
  <div class="wrap">
    {head_block("Your League Chef Membership Includes", hcls="h2 h2--sm")}
    <div class="grid g-3" style="gap:48px 40px">{inc}</div>
  </div>
</section>

<section class="section bg-navy">
  <div class="wrap split-72">
    <div class="stack" style="gap:20px">
      <div class="eyebrow">Plus: Chef Battle</div>
      <h2 class="h2">Put Your Skills to the Test<span class="dot">.</span></h2>
      <p style="font-size:18px">Your membership also makes you eligible for Chef Battle, our live cooking competitions, with no additional entry fees. Compete locally and qualify for the World Chef Cup.</p>
      {btn("Explore Chef Battle", "{R}chef-battle/", "inverse")}
    </div>
    <div class="path-grid">{path}</div>
  </div>
</section>

<section class="section">
  <div class="wrap side-grid">
    <div class="stack"><div class="eyebrow">Membership at a Glance</div><h2 class="h2 h2--sm">One Membership<span class="dot">.</span></h2><div class="rule"></div><p>Join Global Chef League for just $25 a year. Create your chef profile, promote your services, and get booked directly, plus apply to compete in Chef Battle events without additional entry fees.</p></div>
    <div class="glance"><div class="glance-row head"><span>Benefit</span><span>Details</span></div>{gl}</div>
  </div>
</section>

<section class="section--band bg-navy">
  <div class="wrap band-grid">
    <div class="stack" style="gap:14px">
      <h2 class="h2">Get Listed for $25/Year</h2>
      <p style="font-size:18px">Your own League Chef profile, your services and rates, and direct bookings with no commissions. One annual membership.</p>
      <p class="legal" style="margin-top:8px">Membership renews automatically each year unless canceled. All sales are final. Your profile is created after you submit your profile information. Membership does not guarantee bookings. Competition participation is subject to eligibility, selection, and availability.</p>
    </div>
    {btn("Join Now", STRIPE_LINK, "primary", "lg")}
  </div>
</section>

<section class="section" id="faq" style="scroll-margin-top:76px">
  <div class="wrap side-grid">
    <div class="stack"><h2 class="h2 h2--sm">Frequently Asked Questions<span class="dot">.</span></h2><div class="rule"></div><p>Still have questions? Email <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>.</p></div>
    <div class="faq">{fq}</div>
  </div>
</section>
<script type="application/ld+json">{faq_ld}</script>'''
    org = {"@context": "https://schema.org", "@type": ["Organization", "SportsOrganization"], "name": "Global Chef League",
           "url": SITE_URL.rstrip("/") + "/", "logo": SITE_URL.rstrip("/") + "/assets/img/share/share-gcl.jpg", "email": CONTACT_EMAIL,
           "sport": "Food sport (competitive cooking)",
           "description": "Global Chef League is home to Chef Battle live cooking competitions, Food + Travel, the TASTE Guide's Golden Spoon, Chef Relief and League Chef profiles.",
           "subOrganization": [{"@type": "Organization", "name": "Chef Battle", "url": SITE_URL.rstrip("/") + "/chef-battle/"},
                               {"@type": "Organization", "name": "Food + Travel", "url": SITE_URL.rstrip("/") + "/food-travel/"},
                               {"@type": "Organization", "name": "TASTE Guide", "url": SITE_URL.rstrip("/") + "/food-travel/introducing-the-golden-spoon/"},
                               {"@type": "Organization", "name": "Chef Relief", "url": SITE_URL.rstrip("/") + "/chef-relief/"}],
           "parentOrganization": {"@type": "Organization", "name": "Hop To It Events", "url": "https://hoptoit.events/"},
           "sameAs": [u for _, u in SOCIAL]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Global Chef League", "url": SITE_URL.rstrip("/") + "/"}
    for_chefs = f'''<section class="section--band bg-navy">
  <div class="wrap band-grid">
    <div class="stack" style="gap:14px"><div class="eyebrow">For Chefs</div>
      <h2 class="h2">Get Discovered. Get Booked<span class="dot">.</span></h2>
      <p style="font-size:18px">Become a League Chef for $25/year: your own chef profile, your services and rates, direct bookings with no commissions, and Chef Battle with no entry fees.</p></div>
    <div class="btn-row">{btn("Become a League Chef", "{R}join/", "primary", "lg")}{btn("See a Sample Profile", "{R}join/#profile", "inverse", "lg")}</div>
  </div>
</section>'''
    page("index.html", "Global Chef League | Chef Battle, Food + Travel & League Chefs",
         "Global Chef League is home to Chef Battle live cooking competitions, Food + Travel, the Golden Spoon and Chef Relief. Chefs: join for $25/year and get booked.",
         family_top() + for_chefs, jsonld=[org, site])
    page("join/index.html", "Become a League Chef: $25/Year Chef Profile",
         "Become a League Chef for $25/year: your own chef profile and directory listing, direct bookings with 0% commissions, and free Chef Battle entry.",
         body, active="For Chefs", crumbs=[("Home", ""), ("Become a League Chef", "join/")])

def directory():
    rows = ""
    listed = MEMBERS + ([] if LANDING_MODE else CHEFS)
    has_samples = any(c.get("sample", True) for c in listed)
    for c in listed:
        roles = [c["primary_role"]] + c["achievements"]
        rows += f'''<div class="dir-row" data-name="{e(c["name"])}" data-city="{e(c["city"])}" data-specialty="{e(c["specialty"] + " " + " ".join(c["specialties"]))}" data-services="{e("|".join(s for s, _ in c["services"]))}" data-roles="{e("|".join(roles))}">
  <span class="dir-no">{c["no"]}</span>
  <div class="dir-chef"><div class="dir-thumb">{(f'<div class="ph ph--light"><img src="{{R}}{e(c["photo"])}" alt="" style="object-position:{c.get("photo_pos", "center")}"></div>') if c.get("photo") else ph("", True)}</div><div><a class="dir-name" href="{{R}}chefs/{c["slug"]}/">Chef {e(c["name"])}</a>{chef_badges(c)}</div></div>
  <span class="dir-cell"><span class="k">Location</span>{e(c["city"])}</span>
  <span class="dir-cell"><span class="k">Specialty</span>{e(c["specialty"])}</span>
  <span class="dir-cell c-rate"><span class="k">Starting rate</span>{e(c["rate"])}</span>
  {btn("View Chef Profile", "{R}chefs/" + c["slug"] + "/", "secondary", "sm")}
</div>'''
    tags = "".join(f'<button type="button" class="badge badge--tag" data-service="{e(s)}" aria-pressed="false">{e(s)}</button>' for s in SERVICES)
    body = f'''
<section class="bg-navy page-hero page-hero--search">
  <div class="wrap stack" style="gap:22px">
    <div class="eyebrow">Discover Culinary Talent Near You.</div>
    <h1 class="h1">Find a League Chef<span class="dot">.</span></h1>
    <p>Looking for a private chef, caterer, or cooking instructor? Explore Global Chef League members, browse their services and rates, and contact chefs directly.</p>
  </div>
</section>
<section style="padding-bottom:96px">
  <div class="wrap">
    <form class="search-panel" id="dir-form" role="search">
      <div class="field"><label for="f-search">Search</label><input class="input" id="f-search" name="q" type="search" placeholder="Search by chef name, city, or specialty."></div>
      <div class="field"><label for="f-service">Service</label><select class="select" id="f-service" name="service">{options(SERVICES, "All services")}</select></div>
      <div class="field"><label for="f-role">Designation</label><select class="select" id="f-role" name="designation">{options(ROLES, "All chefs")}</select></div>
      <button class="btn btn--primary btn--lg" type="submit">Search</button>
    </form>
    <div class="filter-tags"><span class="label">Find chefs offering:</span>{tags}</div>
    <div class="dir-count">Explore Our League Chefs · <span id="dir-count-n">{len(listed)} profile{"" if len(listed) == 1 else "s"}</span></div>
    <div class="dir" id="directory">
      <div class="dir-row dir-head"><span>No.</span><span>Chef</span><span>Location</span><span>Specialty</span><span class="c-rate">Starting rate</span><span></span></div>
      {rows}
    </div>
    <p class="dir-empty" id="dir-empty">No chefs match that search yet. Try a different city, specialty, or service.</p>
    {'<p class="legal" style="margin-top:20px">Illustrative profiles; not actual GCL members.</p>' if has_samples else '<p class="legal" style="margin-top:20px">New League Chef profiles are added as members join.</p>'}
    <div class="cta-band" style="margin-top:72px">
      <div class="stack"><h2 class="h2">Are You a Chef?</h2><p style="font-size:18px">Join Global Chef League, create your own League Chef profile, and promote your services to customers looking for culinary talent.</p></div>
      {btn(CTA_JOIN, STRIPE_LINK, "primary", "lg")}
    </div>
    <p class="legal" style="margin-top:24px">Bookings and payments are arranged directly with each chef. Global Chef League does not manage or guarantee services.</p>
  </div>
</section>'''
    page("chefs/index.html", "Find a Chef", "Find a League Chef for private dining, catering, cooking classes, corporate events and culinary experiences. Contact chefs directly — no booking commissions.", body, active="Find a Chef")

def profile(c):
    c = dict(dict(sample=True, tagline="", phone_display="", facebook="", tiktok="", photo="", photo_pos="center 25%", gallery=[], extra_stat=None), **c)
    first = c["name"].split()[0]
    rest = " ".join(c["name"].split()[1:])
    is_cp = c["primary_role"] == "Chapter President" and c["chapter"] and (not LANDING_MODE or not c["sample"])
    stats = [("Starting at", c["stat_rate"], "")] if c["stat_rate"] else []
    if is_cp: stats.append(("Chapter", c["chapter"], ""))
    if c["area"] and not (is_cp and c["area"] == c["chapter"]): stats.append(("Service area", nice_area(c["area"]), ""))
    if c["titles"] and not c.get("specialty_stat"):
        stats.append(("Title", c["titles"][0], "gold sm"))
    else:
        stats.append(("Specialty", c["specialty"], ""))
    stat_html = "".join(f'<div class="stat"><span class="label">{e(k)}</span><span class="v {g}">{e(v)}</span></div>' for k, v, g in stats)
    svcs = "".join(f'<div class="svc"><span class="n">{e(n)}</span><span class="r">{e(r)}</span></div>' for n, r in c["services"])
    specs = "".join(f'<span class="badge badge--wash">{e(x)}</span>' for x in c["specialties"])
    roles = [c["primary_role"]] + c["achievements"]
    if LANDING_MODE and c["sample"]:
        roles = [r for r in roles if r != "Chapter President"] or ["League Chef"]
    if "League Chef" not in roles: roles.append("League Chef")
    badges_hdr = "".join(badge(l, True) for l in roles)
    if c["email"]:
        contact_href = f'mailto:{c["email"]}?subject=' + "Inquiry%20via%20Global%20Chef%20League"
    elif c["phone"]:
        contact_href = "tel:" + c["phone"]
    else:
        contact_href = (c["booking"] or c["website"] or c["instagram"] or c["tiktok"] or c["facebook"]
                        or f"mailto:{CONTACT_EMAIL}?subject=" + f"Contact%20Chef%20{c['name']}".replace(" ", "%20"))
    links = []
    if c["website"]: links.append(f'<a href="{e(c["website"])}" target="_blank" rel="noopener">Website</a>')
    if c["instagram"]: links.append(f'<a href="{e(c["instagram"])}" target="_blank" rel="noopener">Instagram</a>')
    if c["facebook"]: links.append(f'<a href="{e(c["facebook"])}" target="_blank" rel="noopener">Facebook</a>')
    if c["tiktok"]: links.append(f'<a href="{e(c["tiktok"])}" target="_blank" rel="noopener">TikTok</a>')
    if c["booking"]: links.append(f'<a href="{e(c["booking"])}" target="_blank" rel="noopener">Booking Website</a>')
    direct = ""
    if not c["sample"] and (c["email"] or c["phone"]):
        rows_ = ""
        if c["email"]: rows_ += f'<div class="cline"><span class="label">Email</span><a href="mailto:{e(c["email"])}">{e(c["email"])}</a></div>'
        if c["phone"]: rows_ += f'<div class="cline"><span class="label">Phone</span><a href="tel:{e(c["phone"])}">{e(c["phone_display"] or c["phone"])}</a></div>'
        direct = f'<div class="clines">{rows_}</div>'
    titles = ""
    if c["titles"]:
        titles = '<div class="p-sec"><h2>Titles &amp; Awards</h2><div class="rule rule--sm"></div><div class="badges">' + "".join(f'<span class="badge badge--award" style="height:auto;min-height:30px;padding:7px 12px;font-size:13px;line-height:1.3;white-space:normal;text-align:left;max-width:100%">★ {e(t)}</span>' for t in c["titles"]) + "</div></div>"
    bio = "".join(f"<p>{e(par.strip())}</p>" for par in c["bio"].split("\n\n") if par.strip())
    def img(label, src, light=False, pos="center"):
        if src:
            return f'<div class="ph{" ph--light" if light else ""}">{e(label)}<img src="{{R}}{e(src)}" alt="{e(label)}" style="object-position:{pos}"></div>'
        return ph(label, light)
    if c["gallery"]:
        gal = f'<div class="gallery gallery--{min(len(c["gallery"]),3)}">' + "".join(img(f"{c['name']} — photo {i+1}", g, True) for i, g in enumerate(c["gallery"][:3])) + "</div>"
    elif c["sample"]:
        gal = f'<div class="gallery">{ph("Signature dish", True)}{ph("Event photo", True)}{ph("Event photo", True)}</div>'
    else:
        gal = ""
    crumbs = (f'<a href="{{R}}chefs/">Find a Chef</a> / {e(c["region"])}' if (EXTRA_PAGES["directory"] or not LANDING_MODE) else f'League Chef / {e(c["region"])}')
    body = f'''
<section class="bg-navy profile-hero">
  <div class="wrap profile-grid">
    <div class="profile-photo">{img("Chef " + c["name"], c["photo"], pos=c["photo_pos"])}</div>
    <div class="stack" style="gap:22px;padding-bottom:8px">
      <div class="crumbs">{crumbs}</div>
      <div class="badges">{badges_hdr}</div>
      <h1 class="h-hero">{(f"Chef {e(first)}<br>{e(rest)}") if rest else (f"Chef<br>{e(first)}")}<span class="dot">.</span></h1>
      {f'<div class="profile-tagline">{e(c["tagline"])}</div>' if c["tagline"] else ""}
      <div class="profile-loc">{e(c["city"])}</div>
      <div class="stats{" two" if len(stats) == 2 else ""}">{stat_html}</div>
    </div>
  </div>
</section>
<section class="profile-body">
  <div class="wrap profile-cols">
    <div>
      {'<p class="sample-note">Sample profile for layout. Not an actual Global Chef League member.</p>' if c["sample"] else ""}
      <div class="p-sec p-bio"><h2>About Me</h2><div class="rule rule--sm"></div>{bio}</div>
      {titles}
      {f'<div class="p-sec"><h2>My Services</h2><div class="rule rule--sm"></div><div class="svc-list">{svcs}</div></div>' if svcs else ""}
      <div class="p-sec"><h2>Culinary Specialties</h2><div class="rule rule--sm"></div><div class="badges" style="gap:8px">{specs}</div></div>
      {gal}
    </div>
    <aside class="contact-card">
      <div class="eyebrow">Contact &amp; Bookings</div>
      <div class="t">Interested in working with Chef {e(c["name"])}?</div>
      <p>Contact the chef directly to discuss services, availability, and pricing.</p>
      {btn("Contact Chef", contact_href, "primary", "lg", block=True)}
      {direct}
      {'<div class="contact-links">' + "".join(links) + '</div>' if links else ""}
      <p class="legal">This chef operates independently. All inquiries, bookings, payments, and service arrangements are handled directly with the chef.</p>
    </aside>
  </div>
</section>'''
    person = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": {"@type": "Person", "name": f"Chef {c['name']}",
              "jobTitle": c.get("tagline") or "Chef", "address": {"@type": "PostalAddress", "addressLocality": c["city"].split(",")[0], "addressRegion": c["region"]},
              "memberOf": {"@type": "Organization", "name": "Global Chef League"},
              "sameAs": [u for u in [c["website"], c["instagram"], c["facebook"], c["tiktok"]] if u and u != "#"],
              **({"image": SITE_URL.rstrip("/") + "/" + c["photo"]} if c.get("photo") else {})}}
    page(f"chefs/{c['slug']}/index.html", f"Chef {c['name']}", f"Chef {c['name']}, {c['specialty']} chef in {c['city']}" + (f", {c['tagline']}" if c['primary_role'] == "Chapter President" and not c['sample'] else "") + (f". {c['rate']}" if c['rate'] else "") + ". View services and contact the chef directly.", body, active="Find a Chef", noindex=c["sample"] and LANDING_MODE, jsonld=[] if c["sample"] else [person], image=c["photo"] or None)

def competitions():
    rows = "".join(f'''<div class="ev-row">
  <span class="ev-date">{e(ev["date"])}</span>
  <div><span class="ev-name">Chef Battle {e(ev["city"])}</span><span class="muted">{e(ev["place"])}</span></div>
  <span class="dir-cell ev-stage">{e(ev["stage"])}</span>
  <span class="ev-status{" open" if ev["status"] == "Applications open" else ""}">{e(ev["status"])}</span>
  {btn("Apply", "{R}" + ev["apply"], "primary" if ev["status"] == "Applications open" else "secondary", "sm")}
</div>''' for ev in EVENTS)
    body = f'''
<section class="bg-navy page-hero">
  <div class="wrap stack" style="gap:22px">
    <div class="eyebrow">Chef Battle · World Chef Cup</div>
    <h1 class="h1">Ready to<br>Compete?</h1>
    <p>Put your skills to the test, take on other talented chefs, and compete for recognition on the road to the World Chef Cup.</p>
  </div>
</section>
<section class="section">
  <div class="wrap grid g-2" style="gap:56px">
    <div class="comp-card" id="chef-battle">
      <div class="photo" style="width:100%">{ph("Chef Battle — live service")}</div>
      <span class="badge badge--brand">Chef Battle</span>
      <h2 class="h2">Your City. Your Competition.</h2>
      <p>Chef Battle brings chefs together for live culinary competitions in cities around the world.</p>
      <p>Show off your skills, compete in front of judges and an audience, and earn the opportunity to advance.</p>
      {btn("Find a Competition", "#upcoming")}
    </div>
    <div class="comp-card" id="world-chef-cup">
      <div class="photo" style="width:100%">{ph("World Chef Cup — finals stage")}</div>
      <span class="badge badge--award">World Chef Cup</span>
      <h2 class="h2">The Global Stage Awaits.</h2>
      <p>The World Chef Cup brings qualifying chefs together to compete for international recognition and the championship title.</p>
      {btn("Learn More", "{R}about/", "secondary")}
    </div>
  </div>
</section>
<section class="section bg-bone" id="upcoming" style="scroll-margin-top:76px">
  <div class="wrap">
    <div class="roster-head">
      <div class="stack"><h2 class="h2">Upcoming Competitions<span class="dot">.</span></h2><p style="font-size:18px">Find an upcoming Chef Battle event near you and apply to compete.</p></div>
    </div>
    <div class="events">
      <div class="ev-row ev-head"><span>Date</span><span>Event</span><span>Stage</span><span>Status</span><span></span></div>
      {rows}
    </div>
    <p class="legal" style="margin-top:20px">Sample listings for layout only.</p>
  </div>
</section>
<section class="section--band bg-navy">
  <div class="wrap band-grid">
    <div class="stack" style="gap:14px"><h2 class="h2">Want to Compete?</h2><p style="font-size:18px">Become a League Chef to be eligible to participate in official Chef Battle events.</p><p class="legal">Competition participation and advancement are subject to official rules and qualification requirements.</p></div>
    {btn(CTA_JOIN, STRIPE_LINK, "primary", "lg")}
  </div>
</section>'''
    page("competitions/index.html", "Competitions", "Compete in Chef Battle city events and qualify for the World Chef Cup. See upcoming competitions and apply.", body, active="Competitions")

def membership():
    inc = "".join(f'<div class="inc"><div class="num">{n}</div><div class="t">{e(t)}</div><p>{e(b)}</p></div>' for n, t, b in INCLUDES)
    gl = "".join(f'<div class="glance-row"><span class="b">{e(b)}</span><span class="d{" hi" if hi else ""}">{e(d)}</span></div>' for b, d, hi in GLANCE if "Chapter" not in b)
    faqs = [f for f in FAQS if "Chapter President" not in f[0]]
    fq = "".join(f'<details><summary>{e(q)}</summary><p>{faq_a(a)}</p></details>' for q, a in faqs)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    body = f'''
<section class="bg-bone page-hero">
  <div class="wrap hero-grid mem-grid">
    <div class="stack" style="gap:22px">
      <div class="eyebrow">More Exposure. More Opportunities. One Membership.</div>
      <h1 class="h1">Become a League Chef<span class="dot">.</span></h1>
      <p class="body-lg">Whether you're an executive chef, private chef, caterer, or just getting started, Global Chef League helps you showcase your skills, connect with potential customers, and compete.</p>
    </div>
    <div class="price-card">
      <div class="top"><span>League Chef Membership</span><span class="badge badge--brand">Annual</span></div>
      <div class="price-big" aria-label="$25 per year"><span class="cur">$</span><span class="amt">25</span><span class="per">/YEAR</span></div>
      <div class="note">No additional Chef Battle competition entry fees. No booking commissions.</div>
      {btn(CTA_JOIN, STRIPE_LINK, "primary", "lg", block=True)}
      <p class="legal">Renews yearly; cancel anytime. All sales final. See our <a href="{{R}}terms/" style="color:inherit">Terms &amp; Conditions</a>.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {head_block("Your League Chef Membership Includes", hcls="h2 h2--sm")}
    <div class="grid g-3" style="gap:48px 40px">{inc}</div>
  </div>
</section>
<section style="padding-bottom:104px">
  <div class="wrap side-grid">
    <div class="stack"><div class="eyebrow">Membership at a Glance</div><h2 class="h2 h2--sm">One Membership<span class="dot">.</span></h2><div class="rule"></div><p>{e(SUPPORT)}</p></div>
    <div class="glance"><div class="glance-row head"><span>Benefit</span><span>Details</span></div>{gl}</div>
  </div>
</section>
<section class="section--band bg-navy">
  <div class="wrap band-grid">
    <div class="stack" style="gap:14px">
      <h2 class="h2">Join Today for $25/Year</h2>
      <p style="font-size:18px">Become an official League Chef with one annual membership.</p>
      <p style="font-size:18px">No additional Chef Battle competition entry fees. No booking commissions.</p>
      <p class="legal" style="margin-top:8px">Membership renews automatically each year unless canceled. All sales are final. Your profile is created after you submit your profile information. Competition participation is subject to eligibility, selection, and availability.</p>
    </div>
    {btn(CTA_JOIN, STRIPE_LINK, "primary", "lg")}
  </div>
</section>
<section class="section" id="faq">
  <div class="wrap side-grid">
    <div class="stack"><h2 class="h2 h2--sm">Frequently Asked Questions<span class="dot">.</span></h2><div class="rule"></div><p>Still have questions? <a href="{{R}}contact/">Contact us</a>.</p></div>
    <div class="faq">{fq}</div>
  </div>
</section>
<script type="application/ld+json">{faq_ld}</script>'''
    page("membership/index.html", "Membership — $25/Year", "Become a League Chef for $25 a year: a public chef profile, no Chef Battle entry fees, and 0% booking commissions.", body, active="Membership")

def about():
    roles = "".join(f'<div class="role {rc}">{badge(b)}<div class="t">{e(t)}</div><p>{e(d)}</p></div>' for b, rc, t, d in ROLE_CARDS if b != "Chapter President")
    body = f'''
<section class="section--md">
  <div class="wrap about-intro">
    <h1 class="h1">Built for Chefs<span class="dot">.</span></h1>
    <div class="stack" style="gap:18px">
      <p>Global Chef League gives chefs more ways to showcase their talent, grow their reputation, and connect with new opportunities.</p>
      <p>Through Chef Battle competitions, the World Chef Cup, and our online chef directory, we're creating a place where culinary professionals can compete, get discovered, and promote what they do best.</p>
      <p>Whether you're an established chef or building your career, there's a place for you in the league.</p>
    </div>
  </div>
</section>
<div class="wrap"><div class="wide-photo pic"><img src="{{R}}assets/img/chef-battle/competition-floor.jpg" alt="Chefs competing at a Chef Battle event" style="object-position:center 40%"></div></div>
<section class="section">
  <div class="wrap">
    {head_block("Our League", eyebrow="League Roles")}
    <div class="grid g-2" style="margin-bottom:56px">{roles}</div>
    <div class="btn-row">{btn("Become a League Chef", "{R}membership/", "primary", "lg")}{btn("Explore Chef Battle", "{R}chef-battle/", "secondary", "lg")}</div>
  </div>
</section>'''
    page("about/index.html", "About", "Global Chef League brings the excitement, prestige and community of professional sports to the culinary industry through Chef Battle, the World Chef Cup and our chef directory.", body, active="About")

def contact():
    body = f'''
<div class="contact-split">
  <section class="bg-navy left">
    <h1 class="h1 h1--sm">Get in Touch<span class="dot">.</span></h1>
    <p>Have a question about League Chef membership, chef profiles, Chef Battle, or sponsorships and partnerships?</p>
    <p>Send us a message and we'll be happy to help.</p>
    <p class="legal" style="margin-top:auto">Or email <a href="mailto:{e(CONTACT_EMAIL)}" style="color:#fff">{e(CONTACT_EMAIL)}</a></p>
  </section>
  <section class="right">
    <form action="{e(FORM_CONTACT)}" method="POST" data-ajax data-mailto="{e(CONTACT_EMAIL)}" data-success="Thanks! Your message has been sent. We'll get back to you soon." class="stack-lg" style="align-items:stretch">
      <input type="hidden" name="_subject" value="GCL website — contact form">
      <input type="text" name="_gotcha" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="form-grid">
        <div class="field"><label for="c-name">Name <span class="req">*</span></label><input class="input" id="c-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="c-email">Email <span class="req">*</span></label><input class="input" id="c-email" name="email" type="email" required autocomplete="email"></div>
      </div>
      <div class="field"><label for="c-topic">Topic</label><select class="select" id="c-topic" name="topic">{options(TOPICS, "Choose a topic")}</select></div>
      <div class="field"><label for="c-msg">Message <span class="req">*</span></label><textarea class="textarea" id="c-msg" name="message" rows="7" required></textarea></div>
      <div class="form-msg" aria-live="polite"></div>
      <div><button class="btn btn--primary btn--lg" type="submit">Send Message</button></div>
    </form>
  </section>
</div>
<script>
(function(){{var t=new URLSearchParams(location.search).get('topic');if(t){{var s=document.getElementById('c-topic');for(var i=0;i<s.options.length;i++){{if(s.options[i].text===t){{s.selectedIndex=i}}}}}}}})();
</script>'''
    page("contact/index.html", "Contact", "Questions about League Chef membership, chef profiles, Chef Battle or partnerships? Contact Global Chef League.", body, active="Contact")

def welcome():
    steps = [("01", "Membership purchased", "done"), ("02", "Watch for our email with your profile form", "now"), ("03", "Submit your profile information", ""), ("04", "We verify and publish your profile", "")]
    st = "".join(f'<div class="step {c}"><span class="num">{n}</span><span class="t">{e(t)}</span><span class="tick">{"✓" if c == "done" else ""}</span></div>' for n, t, c in steps)
    body = f'''
<section class="section--md bg-bone">
  <div class="wrap welcome-grid">
    <div class="stack" style="gap:22px">
      <span class="badge badge--brand badge--capsule">Thanks for joining!</span>
      <h1 class="h1 h1--sm">You're In! Welcome to Global Chef League<span class="dot">.</span></h1>
      <p class="lead">You're officially on your way to becoming a published League Chef.</p>
      <p class="body-lg">Next, we'll email you a link to our profile form. Keep an eye on your inbox, and check your spam or promotions folder if you don't see it.</p>
      <p class="body-lg">On the form you'll add your photo, experience, specialties, rates, and contact information. Once we receive it and verify your membership, we'll create and publish your League Chef profile.</p>
      <p class="body-lg">Questions in the meantime? Email <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>.</p>
    </div>
    <div class="stack-lg" style="align-items:stretch">
      <div class="steps">{st}</div>
      <div class="stack" style="gap:14px"><p>{"Watch your email for league updates and the first Chef Battle competition announcements." if LANDING_MODE else "In the meantime, explore upcoming Chef Battle competitions and watch your email for league updates."}</p>{"" if LANDING_MODE else btn("Explore Competitions", "{R}competitions/", "secondary")}</div>
    </div>
  </div>
</section>'''
    page("welcome/index.html", "Welcome to the League", "Thanks for joining Global Chef League. Watch your email for your profile form.", body, noindex=True)

def submit_profile():
    secs = [("01", "The Basics", "basics"), ("02", "Your Cooking", "cooking"), ("03", "Rates & Contact", "rates")]
    idx = "".join(f'<a href="#{a}"><span class="num">{n}</span><span class="t">{e(t)}</span></a>' for n, t, a in secs)
    checks = "".join(f'<label class="check"><input type="checkbox" name="services[]" value="{e(s)}"> {e(s)}</label>' for s in SERVICES)
    def inp(id_, label, name, type_="text", req=False, ph_="", extra=""):
        r = ' <span class="req">*</span>' if req else ""
        return f'<div class="field"><label for="{id_}">{e(label)}{r}</label><input class="input" id="{id_}" name="{name}" type="{type_}"{" required" if req else ""}{f" placeholder=\"{e(ph_)}\"" if ph_ else ""} {extra}></div>'
    body = f'''
<section class="bg-navy page-hero">
  <div class="wrap submit-head">
    <h1 class="h1 h1--sm">Create Your League Chef Profile<span class="dot">.</span></h1>
    <div class="stack" style="gap:14px">
      <p>Tell us about yourself, your culinary background, and the services you offer.</p>
      <p>Your profile will give potential customers a place to discover your work, see your rates, and contact you directly.</p>
      <p>Once submitted, our team will review your information and publish your profile after confirming your active membership.</p>
    </div>
  </div>
</section>
<section class="section--md">
  <div class="wrap submit-cols">
    <nav class="sec-index" aria-label="Form sections">{idx}</nav>
    <form action="{e(FORM_PROFILE)}" method="POST" enctype="multipart/form-data" data-ajax data-success="Profile submitted! We'll verify your membership and email you when your profile is live.">
      <input type="hidden" name="_subject" value="GCL website — new League Chef profile">
      <input type="text" name="_gotcha" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="fsec" id="basics">
        <div class="fsec-title"><span class="num">01</span> The Basics</div>
        <div class="basics">
          <div class="field"><span class="flabel">Profile photo <span class="req">*</span></span>
            <label class="upload"><input type="file" id="photo" name="photo" accept="image/*" required><span class="plus">+</span><span class="label">Upload profile photo</span><span class="hint">JPG or PNG, portrait, at least 800px wide</span></label>
          </div>
          <div class="form-grid" style="align-content:start">
            {inp("p-name", "Chef name", "chef_name", req=True, extra='autocomplete="name"')}
            {inp("p-email-private", "Your email (private)", "account_email", "email", req=True, extra='autocomplete="email"')}
            {inp("p-city", "City", "city", req=True)}
            {inp("p-state", "State/Region", "state_region")}
            <div class="field"><label for="p-country">Country <span class="req">*</span></label><select class="select" id="p-country" name="country" required>{options(COUNTRIES, "Select country")}</select></div>
            <div class="field"><span class="flabel">League designation</span><div class="desig"><span class="badge badge--outline">League Chef</span><span class="hint">Assigned on approval</span></div></div>
          </div>
        </div>
      </div>
      <div class="fsec" id="cooking">
        <div class="fsec-title"><span class="num">02</span> Your Cooking</div>
        <div class="field"><label for="p-bio">Biography <span class="req">*</span></label><textarea class="textarea" id="p-bio" name="biography" rows="5" required></textarea><span class="hint">Professional background, culinary experience, and specialties.</span></div>
        <div class="field"><span class="flabel">Services offered <span class="req">*</span></span><div class="checks" data-require-one>{checks}</div></div>
        {inp("p-spec", "Culinary specialties", "specialties", req=True, ph_="e.g. Latin Caribbean, Live-fire, Seafood")}
      </div>
      <div class="fsec" id="rates">
        <div class="fsec-title"><span class="num">03</span> Rates &amp; Contact</div>
        <div class="form-grid">
          {inp("p-rate", "Starting rates", "starting_rates", ph_="From $85/guest or Contact for Pricing")}
          {inp("p-area", "Service area", "service_area")}
          {inp("p-pemail", "Public contact email", "public_email", "email", extra="data-contact-method")}
          {inp("p-phone", "Public phone", "public_phone", "tel", extra="data-contact-method")}
          {inp("p-web", "Website", "website", "url", ph_="https://")}
          {inp("p-book", "Booking link", "booking_link", "url", ph_="https://", extra="data-contact-method")}
          <div class="field span2"><label for="p-social">Social media</label><input class="input" id="p-social" name="social_media" placeholder="Instagram, TikTok, Facebook URLs"></div>
        </div>
        <p class="hint">At least one public contact method or booking link is required for publication.</p>
      </div>
      <div class="submit-bar">
        <label class="check"><input type="checkbox" name="permission" value="yes" required> Only include photos and contact information that you have permission to publish.</label>
        <div class="form-msg" aria-live="polite" style="width:100%"></div>
        <button class="btn btn--primary btn--lg" type="submit">Submit My Profile</button>
      </div>
    </form>
  </div>
</section>'''
    page("submit-profile/index.html", "Create Your League Chef Profile", "Submit your League Chef profile to Global Chef League.", body, noindex=True)

LEGAL = {
    "membership-terms": ("Membership Terms", None),
    "privacy": ("Privacy Policy", None),
    "terms": ("Terms & Conditions", None),
    "directory-disclaimer": ("Directory Disclaimer", [
        "Global Chef League provides an online directory where League Chefs can showcase their experience, services, rates, and contact information.",
        "Chefs listed in the directory operate independently. All inquiries, bookings, payments, and service arrangements are handled directly between the customer and the chef.",
        "Bookings and payments are arranged directly with each chef. Global Chef League does not manage or guarantee services, and does not take a commission on bookings.",
        "Designations such as League Chef and League Champion describe a chef's role or recognition within Global Chef League. They are not a guarantee of the quality, safety, licensing, or insurance of any service.",
        "Customers are responsible for confirming a chef's qualifications, licensing, insurance, and availability before booking.",
    ]),
}

def md_to_html(md, subheads=False):
    """Small Markdown converter for legal pages: #/## headings, - and 1. lists, **bold**, links, paragraphs.
    subheads=True turns short sentence-case bold lines into small subheadings."""
    import re
    def inline(t):
        t = e(t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(https?://[^\s<]+[^\s<.,;:)])", r'<a href="\1">\1</a>', t)
        t = re.sub(r"(?<![\w.@/])([\w.+-]+@[\w-]+\.[\w.]+[a-z])", r'<a href="mailto:\1">\1</a>', t)
        return t
    out, lst = [], []
    kind = [None]
    def flush():
        if lst:
            tag = kind[0]
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in lst) + f"</{tag}>"); lst.clear()
    for line in md.splitlines():
        t = line.strip()
        if not t:
            flush(); continue
        if t.startswith("# "):
            flush(); continue  # page title comes from the hero
        if t.startswith("#"):
            flush(); out.append(f"<h2>{inline(t.lstrip('#').strip())}</h2>"); continue
        m = re.match(r"^(\d+)\.\s+(.*)", t)
        if t.startswith("- ") or m:
            k = "ol" if m else "ul"
            if lst and kind[0] != k: flush()
            kind[0] = k
            lst.append(m.group(2) if m else t[2:]); continue
        flush()
        if t.startswith("**Effective"):
            out.append(f'<p class="legal-date">{inline(t)}</p>')
        elif t.startswith("**") and t.endswith("**"):
            inner = t[2:-2]
            if subheads and inner != inner.upper() and len(inner) < 60:
                out.append(f'<h3 class="legal-sub">{inline(inner)}</h3>')
            else:
                out.append(f'<p class="legal-callout">{inline(t)}</p>')
        else:
            out.append(f"<p>{inline(t)}</p>")
    flush()
    return "".join(out)

def legal_pages():
    for slug, (title, paras) in LEGAL.items():
        src = Path(__file__).parent / "content" / f"{slug}.md"
        if src.exists():
            content = md_to_html(src.read_text(encoding="utf-8"))
            body = f'''
<section class="bg-navy page-hero" style="padding:72px 0"><div class="wrap"><h1 class="h1 h1--sm">{e(title)}<span class="dot">.</span></h1></div></section>
<section class="section--md"><div class="wrap legal-body">{content}</div></section>'''
            desc = {"privacy": "How Global Chef League collects, uses and protects your information.",
                    "terms": "Global Chef League membership Terms & Conditions, including fees, refunds, competitions and member profiles."}.get(slug, f"Global Chef League {title}.")
            page(f"{slug}/index.html", title, desc, body)
            continue
        if slug == "membership-terms":
            body = f'''
<section class="bg-navy page-hero" style="padding:72px 0"><div class="wrap"><h1 class="h1 h1--sm">Membership Terms<span class="dot">.</span></h1></div></section>
<section class="section--md"><div class="wrap legal-body"><p>Our membership terms are part of the Global Chef League <a href="{{R}}terms/">Terms &amp; Conditions</a>.</p></div></section>
<script>location.replace("../terms/");</script>'''
            page(f"{slug}/index.html", "Membership Terms", "Global Chef League membership terms.", body, noindex=True)
            continue
        if paras:
            content = "".join(f"<p>{e(p)}</p>" for p in paras)
            note = '<p class="sample-note">Draft for review — have your attorney approve before launch.</p>'
        else:
            content = f'<p>The full {e(title)} will be published here before launch.</p><p>Questions in the meantime? <a href="mailto:{e(CONTACT_EMAIL)}">Email us</a>.</p>'
            note = '<p class="sample-note">Placeholder — paste your attorney-approved text here.</p>'
        body = f'''
<section class="bg-navy page-hero" style="padding:72px 0"><div class="wrap"><h1 class="h1 h1--sm">{e(title)}<span class="dot">.</span></h1></div></section>
<section class="section--md"><div class="wrap legal-body">{note}{content}</div></section>'''
        page(f"{slug}/index.html", title, f"Global Chef League {title}.", body, noindex=not paras)

def not_found():
    body = f'''
<section class="bg-navy page-hero" style="padding:120px 0">
  <div class="wrap stack" style="gap:22px">
    <div class="eyebrow">Error 404</div>
    <h1 class="h1">Off the Menu<span class="dot">.</span></h1>
    <p>We couldn't find that page. It may have moved, or the link may be out of date.</p>
    <div class="btn-row">{btn("Back to Home", "{R}", "primary", "lg")}{"" if LANDING_MODE else btn("Find a Chef", "{R}chefs/", "inverse", "lg")}</div>
  </div>
</section>'''
    page("404.html", "Page Not Found", "Page not found.", body, noindex=True)

def sitemap():
    import datetime
    today = datetime.date.today().isoformat()
    urls = "".join(f"  <url><loc>{SITE_URL.rstrip('/')}/{p.replace('index.html', '')}</loc><lastmod>{today}</lastmod></url>\n" for p, ni in PAGES if not ni)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL.rstrip('/')}/sitemap.xml\n")

exec(open(Path(__file__).parent / "chefbattle.py", encoding="utf-8").read())
exec(open(Path(__file__).parent / "chefrelief.py", encoding="utf-8").read())
exec(open(Path(__file__).parent / "sweepstakes.py", encoding="utf-8").read())
exec(open(Path(__file__).parent / "markets.py", encoding="utf-8").read())
exec(open(Path(__file__).parent / "events.py", encoding="utf-8").read())
exec(open(Path(__file__).parent / "foodtravel.py", encoding="utf-8").read())

if __name__ == "__main__":
    if LANDING_MODE:
        landing(); welcome(); legal_pages(); not_found()
        for m in MEMBERS: profile(m)
        if EXTRA_PAGES["directory"]: directory()
        if EXTRA_PAGES["membership"]: membership()
        if EXTRA_PAGES["about"]: about()
        if EXTRA_PAGES["contact"]: contact()
        chef_battle_pages()
        chef_relief_page()
        sweepstakes_pages()
        market_pages()
        event_pages()
        food_travel_pages()
    else:
        home(); directory()
        for c in MEMBERS + CHEFS: profile(c)
        competitions(); membership(); about(); contact(); welcome(); submit_profile(); legal_pages(); not_found()
        chef_battle_pages()
    sitemap()
    print(f"Built {len(PAGES)} pages into {ROOT}")
