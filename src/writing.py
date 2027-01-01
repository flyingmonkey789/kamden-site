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
    .cs { padding: 0 0 24px; }
    .back { display: inline-flex; align-items: center; gap: 6px; font-size: 14px; color: #888; text-decoration: none; transition: color 0.18s; }
    .back:hover { color: #111; }
    .art-head { margin-top: 28px; }
    .pill { display: inline-flex; align-items: center; gap: 7px; font-size: 13px; color: #555; background: #f3f3f1; border-radius: 999px; padding: 5px 12px; }
    .pill::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: var(--c); }
    .art-title { font-size: clamp(28px, 4.2vw, 40px); font-weight: 500; letter-spacing: -0.03em; line-height: 1.12; margin: 0 0 14px; text-wrap: balance; }
    .dek { font-size: 17px; line-height: 1.6; color: #555; text-wrap: pretty; }
    .meta { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: 28px; border-top: 1px solid #ececea; border-bottom: 1px solid #ececea; }
    .meta div { padding: 14px 0; }
    .meta div + div { padding-left: 20px; border-left: 1px solid #ececea; }
    .meta dt { font-size: 11px; font-weight: 500; letter-spacing: 0.1em; text-transform: uppercase; color: #aaa; margin-bottom: 6px; }
    .meta dd { font-size: 14px; color: #111; }
    .cover { position: relative; margin-top: 36px; aspect-ratio: 360 / 190; border-radius: 16px; overflow: hidden; }
    .cover::before { content: ''; position: absolute; inset: 0; background-image: radial-gradient(circle at 1px 1px, rgba(255,255,255,0.22) 1px, transparent 0); background-size: 16px 16px; }
    .cover svg { position: relative; display: block; width: 100%; height: 100%; }
    .art-body { margin-top: 40px; }
    .art-body h2 { font-size: 20px; font-weight: 500; letter-spacing: -0.02em; margin: 40px 0 12px; }
    .art-body p { font-size: 16px; line-height: 1.6; color: #1a1a1a; margin: 0 0 18px; letter-spacing: -0.005em; }
    .art-body a { color: var(--accent); text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent) 45%, transparent); }
    .soon { display: inline-flex; align-items: center; gap: 8px; margin-bottom: 18px; font-size: 12px; font-weight: 500; letter-spacing: 0.06em; text-transform: uppercase; background: #f3f3f1; border-radius: 999px; padding: 6px 14px; }
    .soon i { width: 7px; height: 7px; border-radius: 50%; background: var(--c); animation: pulse 2s ease-out infinite; }
    @keyframes pulse { 0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--c) 45%, transparent); } 100% { box-shadow: 0 0 0 8px transparent; } }
    .related { margin-top: 72px; padding-top: 28px; border-top: 1px solid #ececea; }
    .related-head { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 18px; }
    .related-head span { font-size: 15px; color: #888; }
    .related-head a { font-size: 14px; color: #888; text-decoration: none; }
    .related-head a:hover { color: #111; }
    .grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
    .card { display: flex; flex-direction: column; gap: 10px; text-decoration: none; color: #111; }
    .card-thumb { position: relative; aspect-ratio: 360 / 200; border-radius: 10px; overflow: hidden; transition: transform 0.2s, box-shadow 0.2s; }
    .card-thumb::before { content: ''; position: absolute; inset: 0; background-image: radial-gradient(circle at 1px 1px, rgba(255,255,255,0.22) 1px, transparent 0); background-size: 12px 12px; }
    .card-thumb svg { position: relative; display: block; width: 100%; height: 100%; }
    .card:hover .card-thumb { transform: translateY(-2px); box-shadow: 0 8px 22px rgba(0,0,0,0.08); }
    .card h3 { font-size: 14px; font-weight: 500; line-height: 1.4; letter-spacing: -0.01em; text-wrap: balance; }
    .card:hover h3 { color: var(--accent); }
    @media (max-width: 760px) {
      .art-title { font-size: 26px; }
      .dek { font-size: 15px; }
      .meta div + div { padding-left: 12px; }
      .meta dd { font-size: 13px; }
      .cover { margin-top: 28px; aspect-ratio: 360 / 220; border-radius: 12px; }
      .art-body p { font-size: 14px; color: #333; }
      .related { margin-top: 56px; }
      .grid { grid-template-columns: 1fr; gap: 18px; }
      .card { flex-direction: row; align-items: center; gap: 14px; }
      .card-thumb { flex: 0 0 112px; border-radius: 6px; }
    }
    @media (prefers-reduced-motion: reduce) { .soon i { animation: none; } .card-thumb { transition: none; } }
"""


def _shell(index_html):
    """Pull the shared page shell (styles, profile header, side nav, footer, role script) from the homepage."""
    style = re.search(r'<style>(.*?)</style>', index_html, re.S).group(1)
    body = index_html[index_html.index('<body>'):]
    pfp = re.search(r'<a class="pfp".*?</a>', body, re.S).group(0)
    head = body[body.index('<div class="head">'):body.index('<aside')].strip()
    footer = re.search(r'<footer>.*?</footer>', body, re.S).group(0)
    pfp = pfp.replace('href="#about"', 'href="../previous.html#about"').replace('src="assets/', 'src="../assets/')
    head = head.replace('<h1 class="name">Kamden Schewitz</h1>', '<p class="name">Kamden Schewitz</p>')
    nav = ('<aside class="side">\n      <ul class="nav">\n'
           '        <li><a href="../previous.html#about">About</a></li>\n'
           '        <li><a href="../previous.html#writing" class="on" aria-current="page">Writing</a></li>\n'
           '        <li><a href="../previous.html#projects">Projects</a></li>\n'
           '      </ul>\n    </aside>')
    return style, pfp, head, nav, footer


ROLE_JS = """
  <script>
    (function() {
      var roles = document.querySelectorAll('.role-item'), ri = 0;
      if (roles.length > 1) setInterval(function() {
        roles[ri].classList.remove('on'); ri = (ri + 1) % roles.length; roles[ri].classList.add('on');
      }, 5000);
    })();
  </script>"""


def build(notes, root, index_html):
    style, pfp, head, nav, footer = _shell(index_html)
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
  <style>{style}{CSS}  </style>
</head>
<body>
  <div class="layout">
    {pfp}
    {head}

    {nav}

    <main class="main">
      <article class="cs" style="--c:{c};">
        <a class="back" href="../previous.html#writing">&larr; All writing</a>

        <header class="art-head">
          <h1 class="art-title">{t}</h1>
          <p class="dek">{de}</p>
          <dl class="meta">
            <div><dt>Published</dt><dd>{MONTHS[mon]} {yr}</dd></div>
            <div><dt>Topic</dt><dd>{tg}</dd></div>
            <div><dt>Read time</dt><dd>TBD</dd></div>
          </dl>
        </header>

        <div class="cover" style="background:{c};">{THUMBS[t](c).replace('viewBox="0 0 360 200"', 'viewBox="0 5 360 190"')}</div>

        <div class="art-body">
          <div class="soon"><i></i>Coming soon</div>
          <p>This piece is being written. Check back soon for the full write-up.</p>
          <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.</p>
          <p>Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.</p>
        </div>

        <section class="related">
          <div class="related-head"><span>More writing</span><a href="../previous.html#writing">View all &rarr;</a></div>
          <div class="grid">{cards}</div>
        </section>
      </article>
    </main>

    {footer}
  </div>
{ROLE_JS}
</body>
</html>
"""
        open(os.path.join(root, 'writing', slug(t) + '.html'), 'w').write(page)
