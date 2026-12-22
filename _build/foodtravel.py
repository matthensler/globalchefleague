# Food + Travel: "A Global Chef League Publication".
# Articles live in _data/food-travel/*.md (front matter + Markdown body). One voice: "the Food + Travel editors".
# The TASTE Guide sits inside Food + Travel (teaser for now).
# Builds /food-travel/, one page per article, plus feed.xml (RSS) and feed.json
# (Hop To It Events reads feed.json to show teasers that link back here, so there's no duplicate content).
import re, datetime
from urllib.parse import quote

FT_DIR = ROOT / "_data" / "food-travel"
FT_GROUP = "Food + Travel"
FT_CATS = ["Eat", "Travel", "Experience", "Drink", "Guides", "Chef Stories", "TASTE Guide"]
FT_AUTHOR = "The Food + Travel Editors"
FT_SHARE = "assets/img/share/share-food-travel.jpg"

def _md_inline(t):
    t = e(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    def link(m):
        label, url = m.group(1), m.group(2).replace("&amp;", "&")
        ext = url.startswith("http") and "globalchefleague.com" not in url
        return f'<a href="{e(url)}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}>{label}</a>'
    return re.sub(r"\[(.+?)\]\((.+?)\)", link, t)

def md(text):
    """Small Markdown subset: ## / ### headings, paragraphs, - lists, 1. lists, > quotes, **bold**, *italic*, [links](url)."""
    out, para, lst, lt = [], [], [], None
    def flush():
        nonlocal para, lst, lt
        if para: out.append("<p>" + _md_inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append(f"<{lt}>" + "".join(f"<li>{_md_inline(x)}</li>" for x in lst) + f"</{lt}>"); lst = []; lt = None
    for line in text.strip().splitlines():
        s = line.strip()
        if not s: flush(); continue
        m = re.match(r"^(#{2,3})\s+(.*)", s)
        if m:
            flush(); lvl = len(m.group(1)); hid = re.sub(r"[^a-z0-9]+", "-", m.group(2).lower()).strip("-")
            out.append(f'<h{lvl} id="{hid}">{_md_inline(m.group(2))}</h{lvl}>'); continue
        m = re.match(r'^!\[(.*?)\]\((\S+?)(?:\s+"(.*?)")?\)$', s)
        if m:
            flush(); cap = f"<figcaption>{_md_inline(m.group(3))}</figcaption>" if m.group(3) else ""
            out.append(f'<figure class="ft-fig"><img src="{{R}}assets/img/{e(m.group(2))}" alt="{e(m.group(1))}" loading="lazy">{cap}</figure>'); continue
        if s.startswith("> "):
            flush(); out.append(f"<blockquote>{_md_inline(s[2:])}</blockquote>"); continue
        m = re.match(r"^(-|\d+\.)\s+(.*)", s)
        if m:
            kind = "ul" if m.group(1) == "-" else "ol"
            if para: flush()
            if lt and lt != kind: flush()
            lt = kind; lst.append(m.group(2)); continue
        if lst: flush()
        para.append(s)
    flush()
    return "\n".join(out)

def _faqs(text):
    """Q&A pairs from a '## FAQ' / '## Frequently Asked Questions' section: each ### heading is a question,
    the paragraphs under it are the answer. Used for FAQPage structured data (answer engines read this)."""
    m = re.search(r"^##\s+(?:FAQ|FAQs|Frequently Asked Questions)\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    if not m:
        return []
    out = []
    for q, ans in re.findall(r"^###\s+(.+?)\s*$(.*?)(?=^###\s|\Z)", m.group(1), re.M | re.S):
        plain = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", " ".join(ans.split())).replace("**", "").replace("*", "")
        if plain:
            out.append((q.strip(), plain))
    return out

def _load_articles():
    arts = []
    if not FT_DIR.exists():
        return arts
    for f in sorted(FT_DIR.glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not m:
            continue
        meta = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); v = v.strip()
                if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'": v = v[1:-1]
                k = k.strip()
                if k in ("summary", "place", "award"):
                    meta.setdefault(k, []).append(v)
                else:
                    meta[k] = v
        if meta.get("draft", "").lower() == "true":
            continue
        a = dict(meta)
        a["slug"] = meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", f.stem)
        a["body_md"] = m.group(2)
        a["body"] = md(m.group(2))
        words = len(re.findall(r"\w+", m.group(2)))
        a["read"] = max(2, -(-words // 230))
        a["dt"] = datetime.date.fromisoformat(meta["date"])
        a["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
        a["url"] = f"food-travel/{a['slug']}/"
        a["summary"] = meta.get("summary", [])
        # place: Name | street address | city | country | website (only Name required)
        a["places"] = [dict(zip(["name", "street", "city", "country", "url"], [x.strip() for x in pl.split("|")])) for pl in meta.get("place", [])]
        # award: Name | what it is (Restaurant / Signature Dish / Chef) | spoons (1-3)
        a["awards"] = [dict(zip(["name", "kind", "n"], [x.strip() for x in aw.split("|")])) for aw in meta.get("award", [])]
        for aw in a["awards"]: aw["n"] = max(1, min(3, int(aw.get("n") or 1)))
        a["faqs"] = _faqs(m.group(2))
        a["h2s"] = [(re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-"), h) for h in re.findall(r"^##\s+(.+)$", m.group(2), re.M)]
        arts.append(a)
    arts.sort(key=lambda a: a["dt"], reverse=True)
    return arts

def _date(d):
    return d.strftime("%B %-d, %Y")

def _img(a):
    return a.get("image") or "chef-battle/competition-floor.jpg"

def _card(a, cls="ft-card"):
    return f'''<a class="{cls}" href="{{R}}{a["url"]}"><div class="ft-card-pic"><img src="{{R}}assets/img/{e(_img(a))}" alt="{e(a.get("image_alt", ""))}" loading="lazy"></div>
<div class="ft-cat">{e(a["category"])}</div><h3 class="ft-card-t">{e(a["title"])}</h3><p>{e(a["dek"])}</p><div class="ft-meta">{e(_date(a["dt"]))} · {a["read"]} min read</div></a>'''

SPOON = '<svg viewBox="0 0 20 56" aria-hidden="true"><ellipse cx="10" cy="11" rx="8" ry="10.5"/><rect x="7.6" y="19" width="4.8" height="35" rx="2.4"/></svg>'

def _taste_band():
    tiers = [("One Golden Spoon", "An exceptional culinary experience worth discovering."),
             ("Two Golden Spoons", "Outstanding culinary excellence worth going out of your way for."),
             ("Three Golden Spoons", "Extraordinary, destination-worthy dining at the highest level of culinary excellence.")]
    rows = "".join(f'''<div class="ft-spoon"><div class="ft-spoon-icons">{SPOON * (n + 1)}</div><div><div class="ft-spoon-t">{e(t)}</div><p>{e(d)}</p></div></div>''' for n, (t, d) in enumerate(tiers))
    principles = ["Rated by independent, trained culinary evaluators", "Recognition is free and earned on merit. It can't be bought.",
                  "Restaurants, individual chefs and signature dishes", "Beyond the big cities and traditional fine dining destinations"]
    pl = "".join(f"<li>{e(x)}</li>" for x in principles)
    return f'''<section class="section ft-taste" id="taste-guide">
  <div class="wrap ft-taste-in">
    <div class="ft-taste-copy">
      <div class="ft-cat" style="color:#BFD6C9">Inside Food + Travel</div>
      <h2 class="ft-h2" style="margin:10px 0 14px">The TASTE Guide<span class="dot">.</span></h2>
      <p>Culinary discovery and independent recognition from Global Chef League. Our top honor is the <strong>Golden Spoon</strong>, awarded to the restaurants, chefs and signature dishes worth seeking out, wherever they are.</p>
      <ul class="ft-taste-list">{pl}</ul>
      <p class="ft-taste-soon">The first Golden Spoon recipients are coming soon.</p>
      <div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:18px">{btn("About the Golden Spoon", "{R}food-travel/introducing-the-golden-spoon/", "primary", "")}{btn("Nominate a Place", "mailto:hello@globalchefleague.com?subject=" + quote("Golden Spoon nomination"), "inverse", "")}</div>
    </div>
    <div class="ft-spoons">{rows}</div>
  </div>
</section>'''

def _partner_band():
    return f'''<section class="section--band bg-ink-dark">
  <div class="wrap band-grid">
    <div class="stack" style="gap:12px"><div class="eyebrow">Advertise &amp; Partner</div>
      <h2 class="h2" style="color:#fff">Reach People Who Travel to Eat<span class="dot">.</span></h2>
      <p style="color:#C9C9CF;font-size:18px">Destinations, hotels, restaurants and brands: sponsored features and city guide partnerships. Sponsored content is always clearly labeled.</p></div>
    {btn("Partner With Us", "mailto:hello@globalchefleague.com?subject=" + quote("Food + Travel partnership"), "primary", "lg")}
  </div>
</section>'''

def _publisher_ld():
    return {"@type": "Organization", "name": "Global Chef League", "url": SITE_URL + "/",
            "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/img/gcl-icon.svg"}}

def food_travel_pages():
    arts = _load_articles()
    feed_link = f'<link rel="alternate" type="application/rss+xml" title="Food + Travel" href="{SITE_URL}/food-travel/feed.xml">\n'

    # ---- article pages
    for i, a in enumerate(arts):
        related = [x for x in arts if x is not a][:3]
        share_url = SITE_URL + "/" + a["url"]
        q = quote(share_url); qt = quote(a["title"])
        share = (f'<div class="ft-share"><span class="ft-meta">Share</span>'
                 f'<a href="https://www.facebook.com/sharer/sharer.php?u={q}" target="_blank" rel="noopener" data-share="facebook">Facebook</a>'
                 f'<a href="https://twitter.com/intent/tweet?url={q}&amp;text={qt}" target="_blank" rel="noopener" data-share="x">X</a>'
                 f'<a href="mailto:?subject={qt}&amp;body={q}" data-share="email">Email</a>'
                 f'<button type="button" data-copy="{e(share_url)}">Copy Link</button></div>')
        evbox = ""
        ev = next((x for x in EVENTS if x["slug"] == a.get("event")), None) if a.get("event") else None
        if ev:
            evbox = f'''<aside class="ft-evbox"><div class="ft-cat" style="color:var(--red)">Get Tickets</div>
<div class="ft-evbox-t">Chef Battle: {e(ev["city"])}</div><p>{e(ev["date_text"])}<br>{e(ev["venue"])}, {e(ev["locality"])}, {e(ev["region"])}</p>
{btn("Tickets & Details", "{R}chef-battle/" + ev["slug"] + "/", "primary", "", attrs='data-track="ft_event_click"')}</aside>'''
        rel = "".join(_card(x) for x in related)
        rel_html = f'''<section class="section--md bg-bone"><div class="wrap"><div class="ft-head"><h2 class="ft-h2">More from Food + Travel<span class="dot">.</span></h2><a class="ft-more" href="{{R}}food-travel/">All Stories →</a></div><div class="ft-cards">{rel}</div></div></section>''' if related else ""
        caption = f'<figcaption>{e(a["caption"])}</figcaption>' if a.get("caption") else ""
        takeaways = (f'<aside class="ft-key"><div class="ft-cat">Key Takeaways</div><ul>' +
                     "".join(f"<li>{_md_inline(x)}</li>" for x in a["summary"]) + "</ul></aside>") if a["summary"] else ""
        SPN = ["One", "Two", "Three"]
        award_box = (f'<aside class="ft-award"><div class="ft-award-h"><span class="ft-cat">TASTE Guide</span><span class="ft-award-k">Golden Spoon Award</span></div>' +
                     "".join(f'<div class="ft-award-row"><div class="ft-spoon-icons" aria-label="{SPN[aw["n"]-1]} Golden Spoon{"s" if aw["n"] > 1 else ""}">{SPOON * aw["n"]}</div><div><div class="ft-award-kind">{e(aw["kind"])}</div><div class="ft-award-name">{e(aw["name"])}</div><div class="ft-award-n">{SPN[aw["n"]-1]} Golden Spoon{"s" if aw["n"] > 1 else ""}</div></div></div>' for aw in a["awards"]) +
                     f'<a class="ft-award-more" href="{{R}}food-travel/introducing-the-golden-spoon/">What the Golden Spoon means →</a></aside>') if a.get("awards") else ""
        toc = (f'<nav class="ft-toc" aria-label="In this story"><div class="ft-cat">In This Story</div><ol>' +
               "".join(f'<li><a href="#{hid}">{_md_inline(h)}</a></li>' for hid, h in a["h2s"]) + "</ol></nav>") if len(a["h2s"]) >= 4 else ""
        body = f'''<article class="ft-article">
<header class="wrap ft-art-head">
  <a class="ft-kicker" href="{{R}}food-travel/"><img src="{{R}}assets/img/brands/food-travel.png" alt="Food + Travel" width="90" height="72"></a>
  <div class="ft-cat">{e(a["category"])}{(" · " + e(a["city"])) if a.get("city") else ""}</div>
  <h1 class="ft-art-t">{e(a["title"])}</h1>
  <p class="ft-dek">{e(a["dek"])}</p>
  <div class="ft-byline"><span>By {e(FT_AUTHOR)}</span><span>{e(_date(a["dt"]))}</span>{f'<span>Updated {e(_date(datetime.date.fromisoformat(a["updated"])))}</span>' if a.get("updated") else ""}<span>{a["read"]} min read</span></div>
  {award_box}{takeaways}
</header>
<figure class="ft-art-pic wrap"><img src="{{R}}assets/img/{e(_img(a))}" alt="{e(a.get("image_alt", ""))}">{caption}</figure>
<div class="wrap ft-art-grid">
  <div class="ft-body">{toc}{a["body"]}{share}</div>
  <div class="ft-side">{evbox}<div class="ft-side-box"><div class="ft-cat">Food + Travel</div><p>Restaurants, destinations, drinks and chef stories from Global Chef League.</p><a class="ft-more" href="{{R}}food-travel/">More Stories →</a></div></div>
</div>
</article>
{rel_html}
{_partner_band()}
<script>document.querySelectorAll("[data-copy]").forEach(function(b){{b.addEventListener("click",function(){{navigator.clipboard&&navigator.clipboard.writeText(b.dataset.copy).then(function(){{b.textContent="Copied!";}});window.gtag&&gtag("event","share",{{method:"copy_link",content_type:"article"}});}});}});
document.querySelectorAll("[data-share]").forEach(function(a){{a.addEventListener("click",function(){{window.gtag&&gtag("event","share",{{method:a.dataset.share,content_type:"article"}});}});}});</script>'''
        img_abs = SITE_URL + "/assets/img/" + _img(a)
        ld = [{"@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title"], "description": a["dek"],
               "image": [img_abs], "datePublished": a["dt"].isoformat(), "dateModified": (a.get("updated") or a["dt"].isoformat()),
               "author": {"@type": "Organization", "name": FT_AUTHOR, "url": SITE_URL + "/food-travel/"},
               "publisher": _publisher_ld(), "articleSection": a["category"], "keywords": ", ".join(a["tags"]),
               "isPartOf": {"@type": "Periodical", "name": "Food + Travel", "url": SITE_URL + "/food-travel/", "publisher": _publisher_ld()},
               "mainEntityOfPage": share_url, "inLanguage": "en-US", "wordCount": len(re.findall(r"\w+", a["body_md"]))}]
        if a["summary"]:
            ld[0]["abstract"] = " ".join(re.sub(r"\*|\[|\]\(.*?\)", "", x) for x in a["summary"])
        if a["places"]:
            ld[0]["mentions"] = [{"@type": "Restaurant", "name": pl["name"]} for pl in a["places"]]
            ld.append({"@context": "https://schema.org", "@type": "ItemList", "name": a["title"], "itemListOrder": "https://schema.org/ItemListOrderAscending",
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {k: v for k, v in {
                           "@type": "Restaurant", "name": pl["name"], "url": pl.get("url") or None,
                           "address": {k2: v2 for k2, v2 in {"@type": "PostalAddress", "streetAddress": pl.get("street") or None,
                                       "addressLocality": pl.get("city") or None, "addressCountry": pl.get("country") or None}.items() if v2} if (pl.get("street") or pl.get("city")) else None}.items() if v}}
                                           for i, pl in enumerate(a["places"])]})
        if a.get("awards") and a["places"]:
            pl = a["places"][0]
            rest = {k: v for k, v in {"@type": "Restaurant", "name": pl["name"], "url": pl.get("url") or None,
                    "address": {k2: v2 for k2, v2 in {"@type": "PostalAddress", "streetAddress": pl.get("street") or None,
                                "addressLocality": pl.get("city") or None, "addressCountry": pl.get("country") or None}.items() if v2},
                    "award": [f'{SPN[aw["n"]-1]} Golden Spoon{"s" if aw["n"] > 1 else ""}, TASTE Guide by Global Chef League ({aw["name"]})' for aw in a["awards"]]}.items() if v}
            r_aw = next((aw for aw in a["awards"] if aw["kind"].lower() == "restaurant"), a["awards"][0])
            ld.append({"@context": "https://schema.org", "@type": "Review", "name": a["title"], "url": share_url, "datePublished": a["dt"].isoformat(),
                       "itemReviewed": rest, "author": {"@type": "Organization", "name": FT_AUTHOR, "url": SITE_URL + "/food-travel/"},
                       "publisher": _publisher_ld(), "reviewBody": a["dek"],
                       "reviewRating": {"@type": "Rating", "ratingValue": r_aw["n"], "bestRating": 3, "worstRating": 1, "name": "Golden Spoon"}})
        if a["faqs"]:
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]})
        page(a["url"] + "index.html", a.get("seo_title") or a["title"], a.get("seo_desc") or a["dek"], body,
             active="Food + Travel", image=a.get("share_image") or FT_SHARE, jsonld=ld, og_type="article",
             crumbs=[("Home", ""), ("Food + Travel", "food-travel/"), (a["title"], a["url"])],
             content_group=FT_GROUP, head_extra=feed_link +
             f'<meta property="article:published_time" content="{a["dt"].isoformat()}">\n<meta property="article:section" content="{e(a["category"])}">\n')

    # ---- landing
    lead = arts[0] if arts else None
    rest = arts[1:]
    used = [c for c in FT_CATS if any(a["category"] == c for a in arts)]
    catnav = "".join(f'<a href="#latest" data-cat="{e(c)}">{e(c)}</a>' for c in used)
    lead_html = f'''<section class="section--md"><div class="wrap ft-lead">
  <a class="ft-lead-pic" href="{{R}}{lead["url"]}"><img src="{{R}}assets/img/{e(_img(lead))}" alt="{e(lead.get("image_alt", ""))}"></a>
  <div class="ft-lead-txt"><div class="ft-cat">{e(lead["category"])} · Latest</div>
    <h2 class="ft-lead-t"><a href="{{R}}{lead["url"]}">{e(lead["title"])}</a></h2><p>{e(lead["dek"])}</p>
    <div class="ft-meta">By {e(FT_AUTHOR)} · {e(_date(lead["dt"]))} · {lead["read"]} min read</div>
    {btn("Read the Story", "{R}" + lead["url"], "primary")}</div>
</div></section>''' if lead else ""
    latest = f'''<section class="section--md" id="latest" style="padding-top:0"><div class="wrap">
  <div class="ft-head"><h2 class="ft-h2">Latest stories<span class="dot">.</span></h2></div>
  <div class="ft-cards">{"".join(_card(a) for a in rest)}</div></div></section>''' if rest else ""
    ev_live = [x for x in EVENTS if x["date_text"]]
    evs = "".join(f'<a class="ev-up" href="{{R}}chef-battle/{x["slug"]}/"><span class="label">{e(x.get("short_date") or x["date_text"])}</span><strong>Chef Battle: {e(x["city"])}</strong><span class="ev-up-where">{e(x["venue"])} · {e(x["locality"])}, {e(x["region"])}</span><span class="ev-up-go">Tickets &amp; Info →</span></a>' for x in ev_live)
    ev_html = f'<section class="section--band bg-bone"><div class="wrap"><div class="ft-head"><h2 class="ft-h2">Food events worth the trip<span class="dot">.</span></h2></div><div class="ev-ups">{evs}</div></div></section>' if ev_live else ""
    chefs = [c for c in MEMBERS if c.get("photo") and not c.get("sample")][:3]
    ch = "".join(f'''<a class="ft-chef" href="{{R}}chefs/{e(c["slug"])}/"><img src="{{R}}{e(c["photo"])}" alt="Chef {e(c["name"])}" loading="lazy"><div><div class="ft-cat">League Chef</div><div class="ft-chef-t">Chef {e(c["name"])}</div><p>{e(c.get("tagline") or c.get("specialty") or "")}</p></div></a>''' for c in chefs)
    chefs_html = f'<section class="section"><div class="wrap"><div class="ft-head"><h2 class="ft-h2">Meet the chefs<span class="dot">.</span></h2></div><div class="ft-chefs">{ch}</div></div></section>' if ch else ""
    body = f'''<div class="ft-page">
<section class="ft-mast">
  <div class="wrap ft-mast-grid">
    <img class="ft-logo" src="{{R}}assets/img/brands/food-travel.png" alt="Food + Travel, a Global Chef League publication" width="713" height="570">
    <div class="ft-mast-copy">
      <div class="ft-tagline">Eat. Explore. Discover<span class="dot">.</span></div>
      <h1 class="ft-mast-h">Food + Travel from Global Chef League</h1>
      <p>Restaurants, destinations, drinks, food events and chef stories, with the chefs of the Global Chef League as your guides.</p>
    </div>
  </div>
</section>
{f'<nav class="ft-catnav" aria-label="Sections"><div class="wrap">{catnav}</div></nav>' if len(used) > 1 else ""}
{lead_html}
{latest}
{ev_html}
{chefs_html}
{_taste_band()}
{_partner_band()}
</div>'''
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Food + Travel", "url": SITE_URL + "/food-travel/",
           "description": "Food + Travel is the Global Chef League publication for dining, destinations, drinks, food events and chef stories.",
           "isPartOf": {"@type": "WebSite", "name": "Global Chef League", "url": SITE_URL + "/"},
           "hasPart": [{"@type": "NewsArticle", "headline": a["title"], "url": SITE_URL + "/" + a["url"], "datePublished": a["dt"].isoformat()} for a in arts]}]
    page("food-travel/index.html", "Food + Travel: A Global Chef League Publication",
         "Food + Travel is the Global Chef League publication for restaurants, destinations, drinks, food events and chef stories.",
         body, active="Food + Travel", image=FT_SHARE, jsonld=ld, content_group=FT_GROUP, head_extra=feed_link,
         crumbs=[("Home", ""), ("Food + Travel", "food-travel/")])

    # ---- llms.txt: a plain-language map of the site for AI assistants and answer engines (GEO)
    lines = ["# Global Chef League", "",
             "> Global Chef League is home to Chef Battle live cooking competitions, Food + Travel (its food and travel publication), the TASTE Guide and Golden Spoon recognition, Chef Relief, and League Chef profiles for professional chefs.", "",
             "## Key pages", f"- [Chef Battle]({SITE_URL}/chef-battle/): live cooking competitions where local chefs cook for 45 minutes while guests taste and vote.",
             f"- [Food + Travel]({SITE_URL}/food-travel/): restaurants, destinations, food events and chef stories.",
             f"- [Golden Spoon]({SITE_URL}/food-travel/introducing-the-golden-spoon/): the TASTE Guide's recognition for restaurants, chefs and signature dishes. Recognition can't be bought.",
             f"- [Chef Relief]({SITE_URL}/chef-relief/): emergency financial help for chefs facing unexpected hardship.",
             f"- [Become a League Chef]({SITE_URL}/join/): $25/year chef profile and directory listing with no booking commissions.", ""]
    lines += ["## Upcoming events"] + [f"- [Chef Battle: {x['city']}]({SITE_URL}/chef-battle/{x['slug']}/): {x['date_text']}, {x['venue']}, {x['locality']}, {x['region']}." for x in EVENTS if x["date_text"]] + [""]
    lines += ["## Food + Travel stories"] + [f"- [{a['title']}]({SITE_URL}/{a['url']}): {a['dek']}" for a in arts] + [""]
    lines += ["## Contact", "- hello@globalchefleague.com", ""]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")

    # ---- feeds (RSS for readers/media; JSON for the Hop To It teaser block)
    def rfc(d): return datetime.datetime.combine(d, datetime.time(12)).strftime("%a, %d %b %Y %H:%M:%S +0000")
    items = "".join(f'''<item><title>{e(a["title"])}</title><link>{SITE_URL}/{a["url"]}</link><guid>{SITE_URL}/{a["url"]}</guid><pubDate>{rfc(a["dt"])}</pubDate><category>{e(a["category"])}</category><description>{e(a["dek"])}</description><enclosure url="{SITE_URL}/assets/img/{e(_img(a))}" type="image/jpeg" length="0"/></item>\n''' for a in arts)
    (ROOT / "food-travel" / "feed.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Food + Travel</title><link>{SITE_URL}/food-travel/</link>
<atom:link href="{SITE_URL}/food-travel/feed.xml" rel="self" type="application/rss+xml"/><description>A Global Chef League publication: restaurants, destinations, drinks, food events and chef stories.</description><language>en-us</language>
{items}</channel></rss>
''', encoding="utf-8")
    (ROOT / "food-travel" / "feed.json").write_text(json.dumps({
        "version": "https://jsonfeed.org/version/1.1", "title": "Food + Travel", "home_page_url": SITE_URL + "/food-travel/",
        "feed_url": SITE_URL + "/food-travel/feed.json",
        "items": [{"id": SITE_URL + "/" + a["url"], "url": SITE_URL + "/" + a["url"], "title": a["title"], "summary": a["dek"],
                   "image": SITE_URL + "/assets/img/" + _img(a), "date_published": a["dt"].isoformat(), "tags": [a["category"]] + a["tags"]} for a in arts]},
        indent=1, ensure_ascii=False), encoding="utf-8")
