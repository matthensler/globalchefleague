# Global Chef League site: working notes

Static site built by `python3 _build/build.py` (modules: chefbattle, chefrelief, sweepstakes, markets, events, foodtravel). GitHub Pages; IndexNow runs on every HTML push.

## Food + Travel article rules (SEO / GEO / AEO): apply to EVERY article

Articles live in `_data/food-travel/YYYY-MM-DD-slug.md`. Owner's standing rule: every blog entry gets all of the following.

1. **One voice.** Byline is always "The Food + Travel Editors". No personal bylines unless asked. Don't date trips ("on a trip", not "recently").
2. **Facts only from the owner or verified sources.** Opinions/tasting notes come only from the owner. Look up names, addresses and status (e.g. closed places) before publishing. Never name competitors the owner has excluded (e.g. no World Food Championships; don't compare to Michelin in public copy).
3. **Title + SEO fields.** `title` (human), `seo_title` (primary keyword first, ~60 chars, ends "| Food + Travel"), `seo_desc` (~150 chars, answers the query, includes place/date when relevant).
4. **`dek`.** One sentence that directly answers "what is this / why read it".
5. **Key Takeaways.** 3 to 5 `summary:` lines in front matter: short, standalone, fact-dense sentences (these show as a box under the byline and feed the article abstract; AI answer engines quote them).
6. **Answer-first structure.** Open with the answer in the first 2 to 3 sentences. Use clear `##` sections (4+ sections auto-generates an "In This Story" table of contents). Prefer headings phrased the way people search.
7. **FAQ section.** End with `## Frequently Asked Questions` and 3 to 5 `### Question?` + short answer pairs. Builds FAQPage schema automatically.
8. **Places.** For any restaurant/venue guide, add one `place: Name | street | city | country | website` line per place (only Name required). Builds an ItemList of Restaurant schema.
9. **Specifics.** Real names, cities, dates, prices, times. Entities spelled consistently (Global Chef League, Chef Battle, Food + Travel, TASTE Guide, Golden Spoon, World Chef Cup).
10. **Internal links.** 2+ links to related GCL pages (events, other stories, /join/, /chef-relief/). External links only to official sources.
11. **Images.** Owner's own photos or images used with permission (no scraping restaurant sites/social). Descriptive `image_alt`; `caption` when useful.
12. **Freshness.** When an article is revised, add `updated: YYYY-MM-DD` (shows "Updated" and sets dateModified).
13. **Drafts.** If the owner says "don't push", build the preview in a throwaway copy (/tmp) and send screenshots; never commit drafts.

Automatic site-wide (no action needed): NewsArticle + BreadcrumbList schema, RSS/JSON feeds, sitemap, IndexNow, `/llms.txt` index for AI assistants, GA4 content group "Food + Travel".

## Other standing rules
- Commit as Matt Hensler <matthensler@users.noreply.github.com>; push with `git -c push.negotiate=true push origin main`.
- Fox Cities / partner logos: never stretch or recolor. Don't publish proprietary scoring criteria.
- Golden Spoon: recognition can't be bought. Keep comped visits out of Golden Spoon evaluations; comped Food + Travel features need a disclosure line.
- Every main page (not just articles) should have: a unique title (page() adds "| Global Chef League" when short), a ~150-char description, one H1, a share image, Organization/Event/Service schema as fits, and a visible FAQ via `page(..., faqs=[(q, a), ...])` (adds FAQPage schema).
- The world championship is the **World Chef Cup** (never "World Battle").
