# kamden-site

Static personal site for Kamden Schewitz, served by GitHub Pages from `main` (root). What is on `main` is live, so make changes on a branch and merge when Kamden approves.

## Homepage
- `index.html` is the homepage. Edit it directly: HTML, CSS and JavaScript are all in this one file, with no build step.
- All styles are scoped under `#ks-portfolio`. Content is 900px wide (`.wrap`), and the phone breakpoint is 760px.
- Images and video live in `assets/` and are referenced by relative path. Never embed them as base64.
- Section order: hero, command line, about with speaker badge (`.about-split`), Featured Work (`.work`), A Week in the Life (`.week`), Speaking and Evangelism (`.speak`), Skills and Expertise (`.bg`), Technical Acumen (`.tech`, with pop-ups), Content Samples (`.samples`), After Hours (`.ooo`), FAQ (`.faq`), footer.

## Previous homepage
- `previous.html` and `writing/*.html` are the earlier site. They are generated, so don't edit them by hand.
- Edit `src/build.py`, `src/covers.py`, `src/thumbs.py` or `src/writing.py`, then run `python3 src/build.py`. It never touches `index.html`.

## Before committing
- Open the page at desktop (1280px) and phone (390px) widths. Check that nothing overflows sideways and there are no console errors.
- Keep `<meta name="robots" content="noindex, nofollow">` until Kamden says the site is ready to go public.

## Working with Kamden
- When he asks for options or variations, show them separately. Don't change `index.html` until he picks one.
- Use his copy close to word for word. Fix typos and capitalization only, and mention anything else.

## Style rules
- Font: Inter. Blue `#2F5BFF`, orange `#F0622D` (`#C55025` behind white text), green `#1FB592` (`#0F846A` behind white text), dark `#17181c`. No pastels.
- Title case for section headings. Plain language, no em dashes.
