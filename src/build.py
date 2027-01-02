import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from covers import PROJECTS, svg
photo='assets/kamden.jpg'
notes=[('Dec 2026','Technology','#7B5CFF','Observations on AI Adoption in Critical Industries','Discussing sentiment toward and interest in AI among OT/ICS security teams, and where they see it helping or adding new risk.'),
('Nov 2026','Pricing','#FF5A1F','Lessons from an AI Pricing Post-Mortem','Sharing insights on pricing AI capabilities in cybersecurity platforms, from packaging and metering to how buyers weigh the value.'),
('Oct 2026','Assets','#2F5BFF','Trends in Asset Count Accuracy','Analyzing trends in asset counts before and after implementation, and what the gap says about visibility in most environments.'),
('Sep 2026','OT Security','#1FC7A0','Common Objectives for Mapping the IT/OT Boundary','Outlining what teams hope to understand about assets across IT and OT, and the questions that come up first when mapping the boundary.')]
IC={'Technology':'<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M18.5 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
'Pricing':'<path d="M3.5 12.2V4.5a1 1 0 0 1 1-1h7.7l8.3 8.3a1 1 0 0 1 0 1.4l-7.3 7.3a1 1 0 0 1-1.4 0z"/><circle cx="8" cy="8" r="1.5"/>',
'Assets':'<path d="M12 3.5l8.5 4.5-8.5 4.5L3.5 8z"/><path d="M3.5 12.5l8.5 4.5 8.5-4.5"/><path d="M3.5 16.5l8.5 4.5 8.5-4.5"/>',
'OT Security':'<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.4-7.5 9.5-4.3-1.1-7.5-4.9-7.5-9.5V6z"/><path d="M9 12l2.2 2.2L15.5 10"/>'}
def ic(tg): return f'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[tg]}</svg>'
from thumbs import THUMBS
from shared import COPY_EMAIL_JS
from writing import slug, build as build_writing
fn=''.join(f'''          <li class="wr-item"><a class="wr-link" href="writing/{slug(t)}.html"><span class="wr-text"><span class="wr-date">{d}</span><h3>{t.rsplit(" ",1)[0]} <span class="wr-last">{t.rsplit(" ",1)[1]}<svg class="wr-arrow" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11L11 3"/><path d="M4.5 3H11v6.5"/></svg></span></h3><p>{de}</p></span></a></li>
''' for d,tg,c,t,de in notes)
def link(n,u): return f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' if u.startswith('http') else n
pj=''.join(f'''        <article class="pj{' flip' if k%2 else ''}">
          <div class="pj-cover" style="background:{c};">{svg(fnc,f"pj{k}",lift=True)}<span class="pj-tag">{tag}</span></div>
          <div class="pj-text"><h3>{n}</h3><p>{d}</p><a class="pj-cta" href="{u}"{' target="_blank" rel="noopener"' if u.startswith("http") else ""}>View project <span>&rarr;</span></a></div>
        </article>
''' for k,(n,tag,c,d,fnc,u) in enumerate(PROJECTS))
html=f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Kamden Schewitz</title>
  <meta name="description" content="Kamden Schewitz - product marketer in Raleigh, NC." />
  <meta name="robots" content="noindex, nofollow" />
  <link rel="icon" type="image/svg+xml" href="https://kamden.io/favicon.svg?v=3" />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300..700&display=swap" rel="stylesheet" />
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{ --accent: #2F5BFF; }}
    body {{ background: #fff; color: #111; font-family: 'Inter', Arial, sans-serif; -webkit-font-smoothing: antialiased; }}
    .layout {{ display: grid; grid-template-columns: 180px minmax(0, 680px); column-gap: 44px; max-width: 980px; margin: 0 auto; padding: 56px 40px 64px; }}
    .pfp {{ display: block; width: 104px; height: 104px; border-radius: 22px; overflow: hidden; background: #f3f3f1; }}
    .pfp img {{ width: 100%; height: 100%; object-fit: cover; object-position: 50% 25%; display: block; }}
    .head {{ display: flex; flex-direction: column; align-items: flex-start; gap: 14px; min-height: 104px; }}
    .role {{ display: grid; }}
    .role-item {{ grid-area: 1 / 1; display: inline-flex; align-items: center; gap: 12px; opacity: 0; transition: opacity 1.2s cubic-bezier(0.4, 0, 0.2, 1); pointer-events: none; }}
    .role-item.on {{ opacity: 1; pointer-events: auto; }}
    .role-pill {{ display: inline-flex; align-items: center; height: 30px; padding: 0 14px; border-radius: 999px; background: var(--c); color: #fff; font-size: 14px; font-weight: 500; }}
    .role-text {{ font-size: 16px; font-weight: 500; color: #111; }}
    .toast {{ position: fixed; left: 50%; bottom: 28px; z-index: 100; transform: translate(-50%, 12px); padding: 10px 16px; border-radius: 999px; background: #111; color: #fff; font-size: 14px; font-weight: 500; box-shadow: 0 10px 28px rgba(0,0,0,0.18); opacity: 0; pointer-events: none; transition: opacity 0.2s, transform 0.2s; }}
    .toast.show {{ opacity: 1; transform: translate(-50%, 0); }}
    .hicons {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 2px; }}
    .hicons a {{ display: inline-flex; align-items: center; gap: 7px; height: 32px; padding: 0 13px 0 11px; border: 1px solid #d9d9d5; border-radius: 999px; font-size: 13px; font-weight: 500; color: #222; text-decoration: none; transition: border-color 0.18s, background 0.18s, color 0.18s; }}
    .hicons a:hover {{ border-color: #111; background: #111; color: #fff; }}
    .hicons svg {{ width: 15px; height: 15px; }}
    .meta {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    .chip {{ display: inline-flex; align-items: center; gap: 7px; font-size: 13px; font-weight: 400; color: #333; border-radius: 999px; padding: 5px 12px; background: color-mix(in srgb, var(--c) 10%, #fff); border: 1px solid color-mix(in srgb, var(--c) 22%, #fff); text-decoration: none; }}
    .chip b {{ font-weight: 500; color: var(--c); }}
    .chip i {{ width: 7px; height: 7px; border-radius: 50%; background: var(--c); }}
    .status {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px 14px; font-size: 14px; color: #555; }}
    .status a {{ color: #555; text-decoration: none; display: inline-flex; align-items: center; gap: 7px; }}
    .status a:hover {{ color: #111; }}
    .status i {{ width: 8px; height: 8px; border-radius: 2px; background: var(--c); }}
    .live {{ position: relative; width: 8px; height: 8px; border-radius: 50%; background: #3FAE4A; }}
    .live::after {{ content: ''; position: absolute; inset: -4px; border-radius: 50%; background: #3FAE4A; opacity: 0.25; animation: pulse 2s ease-out infinite; }}
    @keyframes pulse {{ from {{ transform: scale(0.5); opacity: 0.4; }} to {{ transform: scale(1.4); opacity: 0; }} }}
    .name {{ font-size: 26px; line-height: 1; margin-top: 2px; font-weight: 600; letter-spacing: -0.02em; color: #111; }}
    .side {{ padding-top: 64px; }}
    .nav {{ list-style: none; position: sticky; top: 40px; }}
    .nav li + li {{ margin-top: 14px; }}
    .nav a {{ position: relative; font-size: 15px; color: #111; text-decoration: none; transition: color 0.18s; }}
    .nav a:hover {{ color: var(--accent); }}
    .nav a.on {{ color: var(--accent); }}
    .nav a.on::before {{ content: ''; position: absolute; left: -16px; top: 50%; width: 6px; height: 6px; margin-top: -3px; border-radius: 50%; background: var(--accent); }}
    .main {{ padding-top: 64px; min-height: 60vh; }}
    .panel {{ display: none; }}
    .panel.on {{ display: block; animation: fade 0.25s ease; }}
    @keyframes fade {{ from {{ opacity: 0; transform: translateY(4px); }} to {{ opacity: 1; transform: none; }} }}
    .panel > p {{ font-size: 16px; font-weight: 400; line-height: 1.6; color: #1a1a1a; letter-spacing: -0.005em; }}
    .panel > p + p {{ margin-top: 18px; }}
    .panel > p.mob {{ display: none; }}
    .panel > p a {{ color: var(--accent); font-weight: 400; text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent) 45%, transparent); transition: text-decoration-color 0.18s; }}
    .panel > p a:hover {{ text-decoration-color: var(--accent); }}
    .list {{ list-style: none; }}
    .item {{ display: grid; grid-template-columns: 76px minmax(0, 1fr); gap: 20px; padding: 20px 0; border-bottom: 1px solid #ececea; }}
    .item:first-child {{ padding-top: 4px; }}
    .item.solo {{ grid-template-columns: 1fr; }}
    .date {{ font-size: 13px; color: #999; padding-top: 3px; font-variant-numeric: tabular-nums; }}
    .item h3 {{ font-size: 17px; font-weight: 500; letter-spacing: -0.01em; margin-bottom: 4px; }}
    .item h3 a {{ color: var(--accent); text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent) 45%, transparent); }}
    .item h3 a:hover {{ text-decoration-color: var(--accent); }}
    .item p {{ font-size: 15px; font-weight: 300; line-height: 1.7; color: #222; }}
    .pj {{ display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); gap: 36px; align-items: center; }}
    .pj + .pj {{ margin-top: 48px; }}
    .panel > p + .pj {{ margin-top: 36px; }}
    .pj.flip {{ grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); }}
    .pj.flip .pj-cover {{ order: 2; }}
    .pj-cover {{ position: relative; aspect-ratio: 400 / 240; border-radius: 16px; overflow: hidden; }}
    .pj-cover::before {{ content: ''; position: absolute; inset: 0; background-image: radial-gradient(circle at 1px 1px, rgba(255,255,255,0.22) 1px, transparent 0); background-size: 16px 16px; }}
    .pj-cover svg {{ position: relative; display: block; width: 100%; height: 100%; }}
    .pj-tag {{ position: absolute; left: 12px; bottom: 12px; font-size: 11px; font-weight: 500; color: #111; background: rgba(255,255,255,0.92); border-radius: 999px; padding: 4px 10px; }}
    .pj-text h3 {{ font-size: 17px; font-weight: 500; letter-spacing: -0.01em; margin-bottom: 8px; }}
    .pj-text h3 a {{ color: var(--accent); text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent) 45%, transparent); }}
    .pj-text h3 a:hover {{ text-decoration-color: var(--accent); }}
    .pj-text p {{ font-size: 15px; font-weight: 400; line-height: 1.6; color: #3a3a3a; }}
    .pj-cta {{ display: inline-flex; align-items: center; gap: 6px; margin-top: 14px; font-size: 14px; font-weight: 500; color: var(--accent); text-decoration: none; }}
    .pj-cta span {{ transition: transform 0.2s; }}
    .pj-cta:hover span {{ transform: translateX(3px); }}
    .fx {{ list-style: none; }}
    .panel > p + .fx {{ margin-top: 32px; }}
    .wr-item {{ border-top: 1px solid #e5e5e5; }}
    .wr-item:last-child {{ border-bottom: 1px solid #e5e5e5; }}
    .wr-link {{ display: block; padding: 24px 0 23px; text-decoration: none; color: inherit; }}
    .wr-date {{ display: block; font-size: 12px; line-height: 1.4; font-weight: 400; color: #8a8a8a; margin-bottom: 11px; font-variant-numeric: tabular-nums; }}
    .wr-text h3 {{ font-size: 18px; font-weight: 450; letter-spacing: -0.02em; line-height: 1.3; margin: 0 0 4px; color: #0d0d0d; }}
    .wr-last {{ white-space: nowrap; }}
    .wr-arrow {{ display: inline-block; width: 11px; height: 11px; margin-left: 9px; vertical-align: 0.05em; color: #0d0d0d; transition: transform 0.2s ease; }}
    .wr-link:hover .wr-arrow {{ transform: translate(2px, -2px); }}
    .wr-link:hover h3 {{ text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 5px; text-decoration-color: #bdbdbd; }}
    .wr-text p {{ max-width: 560px; font-size: 14px; line-height: 1.55; color: #6b6b6b; letter-spacing: -0.003em; }}
    .wr-thumb {{ position: relative; display: block; aspect-ratio: 360 / 200; border-radius: 10px; overflow: hidden; }}
    .wr-thumb::before {{ content: ''; position: absolute; inset: 0; background-image: radial-gradient(circle at 1px 1px, rgba(255,255,255,0.22) 1px, transparent 0); background-size: 14px 14px; }}
    .wr-thumb svg {{ position: relative; display: block; width: 100%; height: 100%; }}
    .vis {{ position: relative; width: 56px; height: 56px; border-radius: 14px; background: #111; display: grid; place-items: center; color: #fff; font-size: 17px; font-weight: 600; letter-spacing: 0.02em; }}
    .vis span {{ position: absolute; right: -6px; bottom: -6px; width: 26px; height: 26px; border-radius: 50%; background: var(--c); border: 3px solid #fff; display: grid; place-items: center; }}
    .vis span svg {{ width: 13px; height: 13px; }}
    .tag {{ display: inline-flex; align-items: center; gap: 6px; margin-top: 10px; font-size: 12px; color: #555; background: #f3f3f1; border-radius: 999px; padding: 3px 10px; }}
    .tag::before {{ content: ''; width: 6px; height: 6px; border-radius: 50%; background: var(--td); }}
    footer {{ grid-column: 2; margin-top: 96px; display: flex; justify-content: space-between; align-items: center; gap: 16px; font-size: 14px; color: #999; }}
    .icons {{ display: flex; gap: 14px; }}
    .icons a {{ color: #999; display: inline-flex; transition: color 0.18s; }}
    .icons a:hover {{ color: #111; }}
    .icons svg {{ width: 20px; height: 20px; }}
    @media (max-width: 760px) {{
      .layout {{ grid-template-columns: minmax(0, 1fr); padding: 36px 20px 48px; }}
      .side, .main {{ grid-column: 1 / -1; }}
      .head {{ gap: 16px; }}
      .side {{ padding-top: 28px; }}
      .nav {{ position: static; display: flex; gap: 22px; padding-bottom: 20px; border-bottom: 1px solid #ececea; }}
      .nav li + li {{ margin-top: 0; }}
      .nav a.on::before {{ left: 50%; top: auto; bottom: -11px; margin: 0 0 0 -3px; }}
      .main {{ padding-top: 28px; min-height: 0; }}
      .name {{ font-size: 23px; }}
      .pfp {{ width: 80px; height: 80px; border-radius: 18px; }}
      .head {{ min-height: 0; margin-top: 18px; }}
      .head .role, .head .hicons {{ display: none; }}
      .name {{ margin-top: 0; }}
      footer {{ grid-column: 1 / -1; margin-top: 64px; }}
      .item {{ grid-template-columns: 1fr; gap: 6px; }}
      .pj {{ grid-template-columns: 1fr; gap: 16px; }}
      .panel > p {{ font-size: 14px; color: #333; }}
      .panel > p.desk {{ display: none; }}
      .panel > p.mob {{ display: block; }}
      .panel > p.desk + p.mob {{ margin-top: 0; }}
      .wr-text p, .pj-text p {{ font-size: 14px; color: #555; }}
      .wr-text h3 {{ font-size: 16px; }}
      .wr-date {{ margin-bottom: 10px; }}
      .pj-text h3 {{ font-size: 15px; }}
      .wr-link {{ padding: 20px 0 20px; }}
      .wr-date {{ font-size: 12px; margin-bottom: 8px; }}
      .wr-thumb {{ border-radius: 6px; }}
      .vis {{ width: 44px; height: 44px; border-radius: 12px; font-size: 14px; padding-bottom: 4px; padding-right: 4px; }}
      .vis span {{ width: 22px; height: 22px; right: -6px; bottom: -6px; }}
      .vis span svg {{ width: 11px; height: 11px; }}
      .pj.flip {{ grid-template-columns: 1fr; }}
      .pj.flip .pj-cover {{ order: 0; }}
      .pj + .pj {{ margin-top: 40px; }}
    }}
    @media (prefers-reduced-motion: reduce) {{ .panel.on {{ animation: none; }} .role-item {{ transition: none; }} }}
  </style>
</head>
<body>
  <div class="layout">
    <a class="pfp" href="#home" aria-label="Home"><img src="{photo}" alt="Kamden Schewitz" /></a>
    <div class="head"><h1 class="name">Kamden Schewitz</h1>{{META}}<div class="hicons"><a href="https://www.linkedin.com/in/kschewitz/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1Zm1.5 7v8.5h3V10h-3ZM7 5.5a1.75 1.75 0 1 0 0 3.5 1.75 1.75 0 0 0 0-3.5ZM10.5 10v8.5h3v-4.3c0-1.2.4-2.1 1.6-2.1 1.1 0 1.4.9 1.4 2.2v4.2h3v-4.8c0-2.7-1.3-3.9-3.3-3.9-1.4 0-2.2.7-2.7 1.4V10h-3Z"/></svg><span>LinkedIn</span></a><a href="https://github.com/flyingmonkey789" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.9 1.53 2.35 1.09 2.92.83.09-.65.35-1.09.64-1.34-2.22-.25-4.56-1.11-4.56-4.95 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.85-2.34 4.7-4.57 4.94.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg><span>GitHub</span></a><a href="mailto:kamdenschewitz@icloud.com" data-copy-email="kamdenschewitz@icloud.com"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5h18a1 1 0 0 1 1 1v.4l-10 6.1L2 6.4V6a1 1 0 0 1 1-1Zm-1 3.7 9.5 5.8a1 1 0 0 0 1 0L22 8.7V18a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V8.7Z"/></svg><span>Email</span></a></div></div>

    <aside class="side">
      <ul class="nav">
        <li><a href="#home" data-tab="home">Home</a></li>
        <li><a href="#projects" data-tab="projects">Projects</a></li>
        <li><a href="#about" data-tab="about">About</a></li>
      </ul>
    </aside>

    <main class="main">
      <section class="panel" id="about">
        <p class="desk">I&rsquo;m a product and market strategist based in Raleigh, NC, focused on <a href="https://www.axonius.com/platform/cyber-physical-assets" target="_blank" rel="noopener">cyber-physical security</a>, AI governance, and exposure management at Axonius.</p>
        <p class="desk">I previously spent four years at Cisco, focused on growing our secure networking architecture across SASE, NAC, and campus switching.</p>
        <p class="desk">Outside of my day job, I maintain the <a href="https://otnewswire.com/" target="_blank" rel="noopener">OT News Wire</a>, a news platform for keeping up with security developments in operational technology. I also publish independent research through <a href="https://port502.com/" target="_blank" rel="noopener">Port 502 Research</a>, powered by a context and retrieval engine I built to collect, correlate, and analyze information from across the web.</p>
        <p class="desk">I am drawn to technology that matters, like the infrastructure powering the internet and the software that keeps it secure.</p>
        <p class="desk">Away from work, I enjoy hiking, golfing, and, more recently, playing pickleball.</p>
        <p class="mob">I&rsquo;m a product and market strategist based in Raleigh, focused on <a href="https://www.axonius.com/platform/cyber-physical-assets" target="_blank" rel="noopener">cyber-physical security</a>, AI governance, and exposure management at Axonius.</p>
        <p class="mob">I previously spent four years at Cisco Meraki, focused on growing our secure networking architecture across SASE, NAC, and switching.</p>
        <p class="mob">Outside my day job, I run <a href="https://otnewswire.com/" target="_blank" rel="noopener">OT News Wire</a>, a curated feed of security developments in operational technology, and publish independent research through <a href="https://port502.com/" target="_blank" rel="noopener">Port 502 Research</a>, backed by a context engine I built to collect, correlate, and analyze information from across the web.</p>
        <p class="mob">I am drawn to technology that matters, like the infrastructure powering the internet and the software that keeps it secure.</p>
        <p class="mob">Away from work, I enjoy hiking, golfing, and, more recently, playing pickleball.</p>
      </section>

      <section class="panel" id="home">
        <p>Insights and perspectives informed by conversations with security teams, analyst briefings, ongoing market research, and aggregated public data.</p>
        <ul class="fx">
{fn}        </ul>
      </section>

      <section class="panel" id="projects">
        <p>Tools, resources, and side projects built to explore ideas, solve problems, share information, and experiment with emerging technologies.</p>
{pj}      </section>
    </main>

    <footer>
      <span>&copy; 2026 Kamden Schewitz.</span>
      <div class="icons">
        <a href="https://www.linkedin.com/in/kschewitz/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1Zm1.5 7v8.5h3V10h-3ZM7 5.5a1.75 1.75 0 1 0 0 3.5 1.75 1.75 0 0 0 0-3.5ZM10.5 10v8.5h3v-4.3c0-1.2.4-2.1 1.6-2.1 1.1 0 1.4.9 1.4 2.2v4.2h3v-4.8c0-2.7-1.3-3.9-3.3-3.9-1.4 0-2.2.7-2.7 1.4V10h-3Z"/></svg></a>
        <a href="https://github.com/flyingmonkey789" target="_blank" rel="noopener" aria-label="GitHub"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.9 1.53 2.35 1.09 2.92.83.09-.65.35-1.09.64-1.34-2.22-.25-4.56-1.11-4.56-4.95 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.85-2.34 4.7-4.57 4.94.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg></a>
        <a href="mailto:kamdenschewitz@icloud.com" data-copy-email="kamdenschewitz@icloud.com" aria-label="Email"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5h18a1 1 0 0 1 1 1v.4l-10 6.1L2 6.4V6a1 1 0 0 1 1-1Zm-1 3.7 9.5 5.8a1 1 0 0 0 1 0L22 8.7V18a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V8.7Z"/></svg></a>
      </div>
    </footer>
  </div>

  <script>
    (function() {{
      var ids = ['home', 'projects', 'about'];
      function show() {{
        var id = (location.hash || '#home').slice(1);
        if (ids.indexOf(id) < 0) id = 'home';
        ids.forEach(function(k) {{
          document.getElementById(k).classList.toggle('on', k === id);
          document.querySelector('[data-tab="' + k + '"]').classList.toggle('on', k === id);
        }});
      }}
      window.addEventListener('hashchange', function() {{ show(); window.scrollTo(0, 0); }});
      show();
      var roles = document.querySelectorAll('.role-item'), ri = 0;
      if (roles.length > 1) setInterval(function() {{
        roles[ri].classList.remove('on'); ri = (ri + 1) % roles.length; roles[ri].classList.add('on');
      }}, 5000);
    }})();
  </script>
{COPY_EMAIL_JS}
</body>
</html>
"""
OPT_MAIN='<div class="role" aria-live="polite"><div class="role-item on"><span class="role-pill" style="--c:#F0673A;">Currently</span><span class="role-text">PMM @ Axonius</span></div><div class="role-item"><span class="role-pill" style="--c:#2F5BFF;">Previously</span><span class="role-text">PMM @ Cisco Meraki</span></div></div>'
META=OPT_MAIN
out=html.replace('{META}',META)
open(os.path.join(HERE,'..','index.html'),'w').write(out)
build_writing(notes, os.path.join(HERE,'..'), out)
