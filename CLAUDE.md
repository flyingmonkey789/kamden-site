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
