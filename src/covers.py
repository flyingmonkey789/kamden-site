F='font-family="Inter, -apple-system, Segoe UI, sans-serif"'
def SH(i): return f'<defs><filter id="{i}" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.12"/></filter></defs>'
def bar(x,y,w,c='#ececea',h=6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>'
def card(i,x,y,w,h,r=10): return f'<g filter="url(#{i})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'
def incident(i):
    o=SH(i)
    o+=card(i,70,40,180,140)+f'<text x="86" y="64" font-size="10" font-weight="600" fill="#111" {F}>Similar organizations</text>'
    for k,(c,l,s) in enumerate([('#E5533D','Water utility','Ransomware'),('#FF5A1F','Mfg · 2,000 emp','OT intrusion'),('#F5B73B','Energy co-op','Phishing')]):
        y=78+k*32
        o+=f'<rect x="86" y="{y}" width="148" height="26" rx="7" fill="#f7f7f5"/><circle cx="98" cy="{y+13}" r="4" fill="{c}"/><text x="108" y="{y+11}" font-size="8.5" font-weight="500" fill="#111" {F}>{l}</text><text x="108" y="{y+21}" font-size="7.5" fill="#888" {F}>{s}</text>'
    o+=card(i,232,92,104,60)+f'<text x="246" y="112" font-size="8.5" fill="#888" {F}>Peer incidents</text><text x="246" y="136" font-size="20" font-weight="600" fill="#111" {F}>12</text><rect x="276" y="128" width="46" height="12" rx="6" fill="#fdecea"/><text x="299" y="137" text-anchor="middle" font-size="7.5" font-weight="600" fill="#E5533D" {F}>+3 this wk</text>'
    return o
def news(i):
    o=SH(i)+card(i,90,30,220,160)
    o+=f'<text x="106" y="52" font-size="10" font-weight="600" fill="#111" {F}>OT news feed</text><circle cx="290" cy="48" r="4" fill="#1FC7A0"/><text x="250" y="52" font-size="8" fill="#888" {F}>Live</text>'
    for k,(c,w) in enumerate([('#2F5BFF',150),('#FF5A1F',126),('#7B5CFF',140),('#1FC7A0',112)]):
        y=66+k*30
        o+=f'<rect x="106" y="{y}" width="20" height="20" rx="5" fill="{c}" opacity="0.9"/>'+bar(134,y+3,w,'#d4d4cf')+bar(134,y+13,w-40)
    o+=card(i,248,150,92,26,13)+f'<text x="294" y="167" text-anchor="middle" font-size="8.5" font-weight="500" fill="#111" {F}>50+ sources</text>'
    return o
def jargon(i):
    o=SH(i)+card(i,60,48,170,112)
    o+=f'<text x="76" y="70" font-size="9" font-weight="600" fill="#111" {F}>Announcement</text>'
    o+=bar(76,82,138)+f'<rect x="76" y="94" width="54" height="9" rx="2" fill="#efeaff"/>'+bar(134,95,80)+bar(76,108,40)+f'<rect x="120" y="106" width="64" height="9" rx="2" fill="#efeaff"/>'+bar(76,122,120)+bar(76,136,90)
    o+=f'<path d="M234 104 L262 104" stroke="#c9c9c4" stroke-width="2" stroke-linecap="round"/><path d="M256 98 L263 104 L256 110" fill="none" stroke="#c9c9c4" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=card(i,268,58,90,92)+f'<text x="280" y="78" font-size="9" font-weight="600" fill="#111" {F}>Plain English</text>'+bar(280,90,66,'#d4d4cf')+bar(280,102,56)+bar(280,114,62)
    o+=f'<rect x="280" y="126" width="46" height="13" rx="6.5" fill="#7B5CFF"/><text x="303" y="135.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#fff" {F}>Context</text>'
    return o
def calendar(i):
    o=SH(i)+card(i,90,32,220,156)
    o+=f'<text x="106" y="54" font-size="10" font-weight="600" fill="#111" {F}>This week</text>'
    for k,ch in enumerate('MTWTFSS'):
        o+=f'<text x="{116+k*28}" y="74" text-anchor="middle" font-size="8" fill="#999" {F}>{ch}</text>'
    for r in range(3):
        for k in range(7):
            o+=f'<rect x="{104+k*28}" y="{82+r*32}" width="24" height="28" rx="5" fill="#f7f7f5"/>'
    for (k,r,c) in [(1,0,'#2F5BFF'),(3,0,'#FF5A1F'),(0,1,'#1FC7A0'),(4,1,'#2F5BFF'),(5,1,'#7B5CFF'),(2,2,'#FF5A1F'),(6,2,'#1FC7A0')]:
        o+=f'<rect x="{106+k*28}" y="{98+r*32}" width="20" height="8" rx="3" fill="{c}"/>'
    for k,c in enumerate(['#2F5BFF','#FF5A1F','#1FC7A0']):
        o+=f'<g filter="url(#{i})"><circle cx="{262+k*14}" cy="50" r="8" fill="{c}" stroke="#fff" stroke-width="2"/></g>'
    return o
def globe(i):
    F='font-family="Inter, -apple-system, Segoe UI, sans-serif"'
    s=SH(i)+card(i,64,28,170,164)
    cx,cy,r=149,110,62
    s+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f7f7f5" stroke="#d4d4cf" stroke-width="1.2"/>'
    for rx in (22,44):
        s+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{r}" fill="none" stroke="#e2e2de" stroke-width="1"/>'
    s+=f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="#e2e2de" stroke-width="1"/>'
    for dy,rx in ((-32,53),(0,62),(32,53)):
        s+=f'<ellipse cx="{cx}" cy="{cy+dy}" rx="{rx}" ry="6" fill="none" stroke="#e2e2de" stroke-width="1"/>'
    for x,y,c in ((124,84,'#E5533D'),(170,92,'#E5533D'),(136,116,'#F5B73B'),(182,124,'#2F5BFF'),(110,132,'#F5B73B'),(160,146,'#2F5BFF'),(190,100,'#F5B73B')):
        s+=f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
    s+=card(i,268,72,104,82)
    s+=f'<text x="281" y="92" font-size="9" font-weight="600" fill="#111" {F}>Frameworks</text>'
    for k,(lab,c) in enumerate((('Mandatory','#E5533D'),('Voluntary','#2F5BFF'),('Planned','#F5B73B'))):
        y=108+k*15
        s+=f'<circle cx="285" cy="{y-3}" r="3.5" fill="{c}"/><text x="294" y="{y}" font-size="8" fill="#555" {F}>{lab}</text>'
    return s
def research(i):
    o=SH(i)+card(i,50,34,180,152)
    o+=f'<text x="66" y="56" font-size="7" font-weight="600" letter-spacing="1.2" fill="#1B2F5E" {F}>PORT 502 RESEARCH</text>'
    o+=f'<text x="66" y="74" font-size="10" font-weight="600" fill="#111" {F}>Advisories by sector</text>'
    for k,(lab,w,c) in enumerate([('Energy',100,'#D7322A'),('Water',80,'#1B2F5E'),('Comms',64,'#1B2F5E'),('Transport',50,'#1B2F5E')]):
        y=88+k*22
        o+=f'<text x="66" y="{y+8}" font-size="7.5" fill="#888" {F}>{lab}</text>'+f'<rect x="106" y="{y+1}" width="{w}" height="9" rx="3" fill="{c}"/>'
    o+=card(i,248,64,110,84)
    o+=f'<text x="262" y="84" font-size="9" font-weight="600" fill="#111" {F}>502 Engine</text>'
    for k,(lab,c) in enumerate((('Advisories','#D7322A'),('Threat feeds','#1B2F5E'),('Market data','#F5B73B'))):
        y=100+k*15
        o+=f'<circle cx="266" cy="{y-3}" r="3.5" fill="{c}"/><text x="275" y="{y}" font-size="8" fill="#555" {F}>{lab}</text>'
    return o
def svg(fn,i,vb='0 0 400 220',lift=False):
    inner=fn(i)
    if lift:
        d=inner.find('</defs>')+7
        inner=inner[:d]+'<g transform="translate(200 98) scale(0.88) translate(-200 -110)">'+inner[d:]+'</g>'
    return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{inner}</svg>'
PROJECTS=[
 ('OT/ICS Security News Aggregation','OT Security','#1FC7A0','An AI-powered aggregator that collects OT security stories from 50+ sources, filters for relevance, and publishes hourly.',news,'https://otnewswire.com'),
 ('Port 502 Research','Research','#1B2F5E','An independent firm publishing free OT security research, backed by a context and retrieval engine I built on public data.',research,'https://port502.com/'),
 ('OT Security Framework World Map','OT Security','#F5B73B','An interactive globe covering mandatory, voluntary, and planned OT/ICS security frameworks broken down by each country and region.',globe,'https://otsecuritymap.com/'),
 ('Contextualized Incident Reporting','Cybersecurity','#E5533D','A platform for discovering cybersecurity incidents involving organizations with comparable firmographic characteristics.',incident,'#'),
 ('Collaborative Family Calendar','Productivity','#2F5BFF','A lightweight shared scheduling tool that shows upcoming events and availability across multiple people in one view.',calendar,'https://github.com/flyingmonkey789/shared-schedule/tree/main'),
]
