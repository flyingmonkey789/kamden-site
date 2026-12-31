# Thumbnail art for Writing entries (viewBox 360x200).
# Same scheme as the project covers: solid brand color background with a white
# dot pattern (applied in CSS), white cards with a soft shadow, gray bars and
# small colored accents.
F = 'font-family="Inter, -apple-system, Segoe UI, sans-serif"'
G1, G2 = '#d4d4cf', '#ececea'


def _sh(i):
    return (f'<defs><filter id="{i}" x="-30%" y="-30%" width="160%" height="160%">'
            f'<feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.14"/></filter></defs>')


def _card(i, x, y, w, h, r=10):
    return f'<g filter="url(#{i})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'


def _bar(x, y, w, c=G2, h=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{c}"/>'


def _wrap(body):
    return f'<svg viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{body}</svg>'


def ai_adoption(c):
    i = 'th-ai'
    b = _sh(i) + _card(i, 70, 40, 150, 120)
    b += f'<text x="86" y="62" font-size="10" font-weight="600" fill="#111" {F}>AI sentiment</text>'
    for k, (lab, w, col) in enumerate([('Curious', 96, c), ('Cautious', 74, '#F5B73B'), ('Opposed', 40, '#E5533D')]):
        y = 76 + k * 24
        b += f'<text x="86" y="{y + 8}" font-size="7.5" fill="#888" {F}>{lab}</text>' + _bar(124, y + 2, w * 0.82, col, 8)
    b += _card(i, 230, 58, 80, 80, 12)
    b += f'<rect x="250" y="78" width="40" height="40" rx="7" fill="{c}"/>'
    for k in range(4):
        o = 255 + k * 9
        b += f'<rect x="{o}" y="70" width="3" height="7" rx="1" fill="{c}"/><rect x="{o}" y="119" width="3" height="7" rx="1" fill="{c}"/>'
        o = 83 + k * 9
        b += f'<rect x="242" y="{o}" width="7" height="3" rx="1" fill="{c}"/><rect x="291" y="{o}" width="7" height="3" rx="1" fill="{c}"/>'
    b += '<path d="M270 86l3 8.6 8.6 3-8.6 3-3 8.6-3-8.6-8.6-3 8.6-3z" fill="#fff"/>'
    return _wrap(b)


def pricing(c):
    i = 'th-pr'
    b = _sh(i) + _card(i, 66, 42, 156, 116)
    b += f'<text x="82" y="64" font-size="10" font-weight="600" fill="#111" {F}>AI add-on pricing</text>'
    for k, (lab, price, hi) in enumerate([('Per seat', '$12', False), ('Per asset', '$0.40', True), ('Flat tier', '$9k', False)]):
        y = 76 + k * 24
        b += f'<rect x="82" y="{y}" width="124" height="19" rx="6" fill="{"#fff1eb" if hi else "#f7f7f5"}"/>'
        b += f'<text x="90" y="{y + 12.5}" font-size="8" fill="#555" {F}>{lab}</text>'
        b += f'<text x="198" y="{y + 12.5}" text-anchor="end" font-size="8.5" font-weight="600" fill="{c if hi else "#111"}" {F}>{price}</text>'
    b += _card(i, 236, 92, 82, 48, 12)
    b += f'<text x="250" y="110" font-size="7.5" fill="#888" {F}>Attach rate</text>'
    b += f'<text x="250" y="129" font-size="15" font-weight="600" fill="#111" {F}>18%</text>'
    b += f'<path d="M284 128l7-6 6 3 9-9" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    return _wrap(b)


def asset_counts(c):
    i = 'th-as'
    b = _sh(i) + _card(i, 60, 36, 170, 128)
    b += f'<text x="76" y="58" font-size="10" font-weight="600" fill="#111" {F}>Assets discovered</text>'
    for k, (h, col) in enumerate([(30, G1), (36, G1), (34, G1), (40, G1), (78, c), (84, c)]):
        x = 80 + k * 22
        b += f'<rect x="{x}" y="{150 - h}" width="14" height="{h}" rx="3" fill="{col}"/>'
    b += f'<line x1="74" y1="150" x2="216" y2="150" stroke="{G2}" stroke-width="1.5"/>'
    b += '<line x1="166" y1="64" x2="166" y2="150" stroke="#bbb" stroke-width="1" stroke-dasharray="3 3"/>'
    b += _card(i, 244, 62, 78, 48, 12)
    b += f'<text x="258" y="80" font-size="7.5" fill="#888" {F}>After rollout</text>'
    b += f'<text x="258" y="99" font-size="15" font-weight="600" fill="#111" {F}>+2.1x</text>'
    return _wrap(b)


def it_ot_boundary(c):
    i = 'th-bd'
    b = _sh(i)
    b += _card(i, 50, 54, 104, 92)
    b += f'<text x="64" y="74" font-size="9" font-weight="600" fill="#111" {F}>IT</text>'
    for k, w in enumerate((74, 58, 66, 48)):
        b += f'<rect x="64" y="{84 + k * 13}" width="7" height="7" rx="2" fill="#2F5BFF"/>' + _bar(76, 85 + k * 13, w - 14, G1 if k == 0 else G2, 5)
    b += _card(i, 206, 54, 104, 92)
    b += f'<text x="220" y="74" font-size="9" font-weight="600" fill="#111" {F}>OT</text>'
    for k, w in enumerate((70, 54, 62, 44)):
        b += f'<rect x="220" y="{84 + k * 13}" width="7" height="7" rx="2" fill="#0B7A5E"/>' + _bar(232, 85 + k * 13, w - 14, G1 if k == 0 else G2, 5)
    b += '<line x1="180" y1="30" x2="180" y2="170" stroke="#fff" stroke-width="2" stroke-dasharray="5 6" opacity="0.9"/>'
    b += _card(i, 164, 84, 32, 32, 16)
    b += '<path d="M180 92l8 3v6c0 5-3.4 8.4-8 9.6-4.6-1.2-8-4.6-8-9.6v-6z" fill="#0B7A5E"/>'
    b += '<path d="M176.5 101l2.5 2.5 4.5-5" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return _wrap(b)


THUMBS = {
    'Observations on AI Adoption in Critical Industries': ai_adoption,
    'Lessons from an AI Pricing Post-Mortem': pricing,
    'Trends in Asset Count Accuracy': asset_counts,
    'Common Objectives for Mapping the IT/OT Boundary': it_ot_boundary,
}
