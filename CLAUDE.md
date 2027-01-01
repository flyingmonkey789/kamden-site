# kamden-site

Static personal site for Kamden Schewitz, served by GitHub Pages from `main` (root).

## How the site is built
- `index.html` and `writing/*.html` are generated. Never edit them by hand.
- Edit copy, layout and styles in `src/build.py`; edit the project list and cover art in `src/covers.py`.
- Writing entries live in the `notes` list in `src/build.py`. Each one gets an article page at `writing/<slug>.html`, built by `src/writing.py` (template, slugs) with cover art from `src/thumbs.py`. Article body copy goes in `src/writing.py`.
- Regenerate with `python3 src/build.py`, then commit `index.html` together with the source change.
- Images live in `assets/` and are referenced by relative path (for example `assets/kamden.jpg`).

## Before committing
- Open the page at desktop (1280px) and phone (390px) widths and check that nothing overflows sideways and there are no console errors.
- Keep `<meta name="robots" content="noindex, nofollow">` until Kamden says the site is ready to go public.

## Style rules
- Font: Inter. Accent blue `#2F5BFF`. Body text Ramp-style: weight 400, line-height 1.6.
- Sentence case, plain language, no em dashes.
- New pages go in the repo root (or a folder) as their own `.html` files and should reuse the same header, colors and footer.

## Portfolio (`portfolio/`)
- A separate page that lives at `/portfolio`. It is an addition: work on it must not change the homepage or the writing pages, and nothing in `src/` builds it.
- `portfolio/index.html` is edited directly. HTML, CSS and JavaScript are all in that one file, with styles scoped under `#ks-portfolio`. Content is 900px wide and the phone breakpoint is 760px.
- Images and video live in `portfolio/assets/`. Use relative paths and never embed them as base64.
- Each case study is `portfolio/<name>/index.html`, served at `/portfolio/<name>`, and shares `portfolio/case-study.css`. To add one, copy an existing folder and link it from Featured Work. The write-up goes inside `.story`.
- Section order: hero, "Learn about Kamden's" picker (`.learn`, four categories with typed answers in the `T` list), about with speaker badge, Featured Work, A Week in the Life, Speaking and Evangelism, Skills and Expertise, Technical Acumen, Content Samples, After Hours, FAQ, footer.
- Colors: blue `#2F5BFF`, orange `#F0622D` (`#C55025` behind white text), green `#1FB592` (`#0F846A` behind white text), dark `#17181c`. No pastels. Section headings here use title case.

## Working with Kamden
- When he asks for options or variations, show them separately. Don't change a page until he picks one.
- Use his copy close to word for word. Fix typos and capitalization only, and mention anything else.

## Kitchen homescreen (`home-assistant/`)
- `home-assistant/index.html` is a standalone page at `/home-assistant`, built for a landscape iPad. Edit it directly. It has its own styles and shares only `groceries/lists.js` with the other pages.
- The schedule uses the same Google Sheet as `/schedule`. The page asks for the sheet link once, then keeps it in the browser (`schedule-link-id`) and after the `#` in the address. This repo is public, so never commit the sheet link, real events or an access key.
- Weather is live from Open-Meteo (no key). Meals and the shopping list come from `groceries/lists.js`.

## Meals and groceries (`groceries/`)
- `groceries/index.html` is the phone page at `/groceries`, styled like a notes app with the system font and a yellow accent. `groceries/lists.js` holds the data and syncing for both it and the kitchen homescreen, so test both after changing it.
- `groceries/Code.gs` is the Apps Script backend. It runs in its own Google Sheet, separate from the schedule. Changing it here does nothing until it is pasted in and deployed as a new version.
- Each device keeps its own copy of the sheet link (`lists-link-id`). Never commit that link.
