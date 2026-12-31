# Builds one article page per Writing entry into /writing/<slug>.html.
# Layout follows the case-study template: top bar, back link, centered header
# with category pill, title and dek, a meta row, a large cover, the body, and
# a "More writing" grid.
import os, re
from thumbs import THUMBS

SLUGS = {
    'Observations on AI Adoption in Critical Industries': 'ai-adoption-critical-industries',
    'Lessons from an AI Pricing Post-Mortem': 'ai-pricing-post-mortem',
    'Trends in Asset Count Accuracy': 'asset-count-accuracy',
    'Common Objectives for Mapping the IT/OT Boundary': 'mapping-it-ot-boundary',
}
MONTHS = {'Jan': 'January', 'Feb': 'February', 'Mar': 'March', 'Apr': 'April', 'May': 'May', 'Jun': 'June',
          'Jul': 'July', 'Aug': 'August', 'Sep': 'September', 'Oct': 'October', 'Nov': 'November', 'Dec': 'December'}


def slug(title):
    return SLUGS[title]


CSS = """
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    :root { --accent: #2F5BFF; }
    html { -webkit-text-size-adjust: 100%; }
    body { background: #fff; color: #111; font-family: 'Inter', Arial, sans-serif; -webkit-font-smoothing: antialiased; }
    .wrap { max-width: 980px; margin: 0 auto; padding: 0 40px; }

    .top { position: sticky; top: 0; z-index: 20; background: rgba(255,255,255,0.93); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
    .top .wrap { display: flex; align-items: center; justify-content: space-between; height: 64px; }
    .brand { display: inline-flex; align-items: center; gap: 10px; text-decoration: none; color: #111; transition: opacity 0.2s; }
    .brand:hover { opacity: 0.6; }
    .brand img { width: 30px; height: 30px; border-radius: 8px; object-fit: cover; object-position: 50% 25%; }
    .brand span { font-size: 15px; font-weight: 500; letter-spacing: -0.01em; }
    .contact { display: inline-flex; align-items: center; height: 34px; padding: 0 18px; border: 1.5px solid #111; border-radius: 999px; font-size: 14px; color: #111; text-decoration: none; transition: background 0.2s, color 0.2s; }
    .contact:hover { background: #111; color: #fff; }

    .cs { padding: 32px 0 96px; }
    .back { display: inline-flex; align-items: center; gap: 6px; font-size: 14px; color: #888; text-decoration: none; transition: color 0.18s; }
    .back:hover { color: #111; }
    .head { max-width: 720px; margin: 40px auto 0; text-align: center; }
    .pill { display: inline-flex; align-items: center; gap: 7px; font-size: 13px; color: #555; background: #f3f3f1; border-radius: 999px; padding: 5px 12px; }
    .pill::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: var(--c); }
    h1 { font-size: clamp(30px, 5vw, 48px); font-weight: 500; letter-spacing: -0.035em; line-height: 1.1; margin: 20px 0 16px; text-wrap: balance; }
    .dek { max-width: 600px; margin: 0 auto; font-size: 18px; line-height: 1.6; color: #555; text-wrap: balance; }
    .meta { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); max-width: 600px; margin: 36px auto 0; border-top: 1px solid #ececea; border-bottom: 1px solid #ececea; }
    .meta div { padding: 16px 8px; text-align: center; }
    .meta div + div { border-left: 1px solid #ececea; }
    .meta dt { font-size: 11px; font-weight: 500; letter-spacing: 0.1em; text-transform: uppercase; color: #aaa; margin-bottom: 6px; }
    .meta dd { font-size: 14px; color: #111; }

    .cover { position: relative; margin-top: 48px; aspect-ratio: 360 / 180; border-radius: 20px; overflow: hidden; }
    .cover::before { content: ''; position: absolute; inset: 0; background-image: radial-gradient(circle at 1px 1px, rgba(255,255,255,0.22) 1px, transparent 0); background-size: 18px 18px; }
    .cover svg { position: relative; display: block; width: 100%; height: 100%; }

    .body { max-width: 640px; margin: 64px auto 0; }
    .body h2 { font-size: 22px; font-weight: 500; letter-spacing: -0.02em; margin: 44px 0 14px; }
    .body p { font-size: 17px; line-height: 1.7; color: #1a1a1a; margin: 0 0 20px; }
    .body a { color: var(--accent); text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent) 45%, transparent); }
    .soon { display: inline-flex; align-items: center; gap: 8px; margin-bottom: 20px; font-size: 12px; font-weight: 500; letter-spacing: 0.06em; text-transform: uppercase; background: #f3f3f1; border-radius: 999px; padding: 6px 14px; }
    .soon i { width: 7px; height: 7px; border-radius: 50%; background: var(--c); animation: pulse 2s ease-out infinite; }
    @keyframes pulse { 0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--c) 45%, transparent); } 100% { box-shadow: 0 0 0 8px transparent; } }

    .related { margin-top: 96px; padding-top: 36px; border-top: 1px solid #ececea; }
    .related-head { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 18px; }
    .related-head span { font-size: 15px; color: #888; }
    .related-head a { font-size: 14px; color: #888; text-decoration: none; }
    .related-head a:hover { color: #111; }
    .grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
    .card { display: flex; flex-direction: column; gap: 12px; text-decoration: none; color: #111; }
    .card-thumb { position: relative; aspect-ratio: 360 / 200; border-radius: 10px; overflow: hidden; transition: transform 0.2s, box-shadow 0.2s; }
    .card-thumb::before { content: ''; position: absolute; inset: 0; background-image: radial-gradient(circle at 1px 1px, rgba(255,255,255,0.22) 1px, transparent 0); background-size: 12px 12px; }
    .card-thumb svg { position: relative; display: block; width: 100%; height: 100%; }
    .card:hover .card-thumb { transform: translateY(-2px); box-shadow: 0 8px 22px rgba(0,0,0,0.08); }
    .card h3 { font-size: 15px; font-weight: 500; line-height: 1.4; letter-spacing: -0.01em; text-wrap: balance; }
    .card:hover h3 { color: var(--accent); }

    footer { display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 24px 0 40px; border-top: 1px solid #ececea; font-size: 14px; color: #999; }
    .icons { display: flex; gap: 14px; }
    .icons a { color: #999; display: inline-flex; transition: color 0.18s; }
    .icons a:hover { color: #111; }
    .icons svg { width: 20px; height: 20px; }

    @media (max-width: 760px) {
      .wrap { padding: 0 20px; }
      .top .wrap { height: 56px; }
      .head { margin-top: 28px; }
      .dek { font-size: 16px; }
      .meta div { padding: 12px 4px; }
      .meta dd { font-size: 13px; }
      .cover { margin-top: 32px; aspect-ratio: 360 / 220; border-radius: 14px; }
      .body { margin-top: 40px; }
      .body p { font-size: 15px; color: #333; }
      .related { margin-top: 64px; }
      .grid { grid-template-columns: 1fr; gap: 20px; }
      .card { flex-direction: row; align-items: center; gap: 14px; }
      .card-thumb { flex: 0 0 112px; border-radius: 6px; }
    }
    @media (prefers-reduced-motion: reduce) { .soon i { animation: none; } .card-thumb { transition: none; } }
"""


def build(notes, root, index_html):
    footer = re.search(r'<footer>.*?</footer>', index_html, re.S).group(0)
    os.makedirs(os.path.join(root, 'writing'), exist_ok=True)
    for d, tg, c, t, de in notes:
        others = [n for n in notes if n[3] != t]
        cards = ''.join(
            f'<a class="card" href="{slug(ot)}.html"><span class="card-thumb" style="background:{oc};">{THUMBS[ot](oc)}</span><h3>{ot}</h3></a>'
            for od, otg, oc, ot, ode in others)
        mon, yr = d.split()
        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{t} | Kamden Schewitz</title>
  <meta name="description" content="{de}" />
  <meta name="robots" content="noindex, nofollow" />
  <link rel="icon" type="image/svg+xml" href="https://kamden.io/favicon.svg?v=3" />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300..700&display=swap" rel="stylesheet" />
  <style>{CSS}  </style>
</head>
<body>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="../#about"><img src="../assets/kamden.jpg" alt="" /><span>Kamden Schewitz</span></a>
      <a class="contact" href="mailto:kamdenschewitz@icloud.com">Contact</a>
    </div>
  </header>

  <main class="wrap">
    <article class="cs" style="--c:{c};">
      <a class="back" href="../#writing">&larr; All writing</a>

      <header class="head">
        <span class="pill">{tg}</span>
        <h1>{t}</h1>
        <p class="dek">{de}</p>
        <dl class="meta">
          <div><dt>Published</dt><dd>{MONTHS[mon]} {yr}</dd></div>
          <div><dt>Topic</dt><dd>{tg}</dd></div>
          <div><dt>Read time</dt><dd>TBD</dd></div>
        </dl>
      </header>

      <div class="cover" style="background:{c};">{THUMBS[t](c).replace('viewBox="0 0 360 200"', 'viewBox="0 10 360 180"')}</div>

      <div class="body">
        <div class="soon"><i></i>Coming soon</div>
        <p>This piece is being written. Check back soon for the full write-up.</p>
        <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.</p>
        <p>Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.</p>
      </div>

      <section class="related">
        <div class="related-head"><span>More writing</span><a href="../#writing">View all &rarr;</a></div>
        <div class="grid">{cards}</div>
      </section>
    </article>

    {footer}
  </main>
</body>
</html>
"""
        open(os.path.join(root, 'writing', slug(t) + '.html'), 'w').write(page)
