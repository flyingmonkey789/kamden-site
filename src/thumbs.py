# Flat thumbnail art for Writing entries (viewBox 360x200).
DG, MINT, NAVY, PALE, INK = '#18352D', '#7DE3A8', '#121B3B', '#EFF7F2', '#0F241E'


def _wrap(bg, body):
    return (f'<svg viewBox="0 0 360 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<rect width="360" height="200" fill="{bg}"/>{body}</svg>')


def ai_adoption():
    b = ''
    # factory silhouette
    b += f'<path d="M78 150V102l26 16V102l26 16V86h18v64z" fill="#23463C"/>'
    b += ''.join(f'<rect x="{x}" y="128" width="8" height="8" fill="{MINT}" opacity="0.55"/>' for x in (88, 112, 136))
    # chip
    b += f'<rect x="188" y="62" width="76" height="76" rx="8" fill="{MINT}"/>'
    for k in range(5):
        x = 196 + k * 14
        b += f'<rect x="{x}" y="52" width="4" height="10" fill="{MINT}"/><rect x="{x}" y="138" width="4" height="10" fill="{MINT}"/>'
        y = 70 + k * 14
        b += f'<rect x="178" y="{y}" width="10" height="4" fill="{MINT}"/><rect x="264" y="{y}" width="10" height="4" fill="{MINT}"/>'
    b += f'<rect x="206" y="80" width="40" height="40" rx="4" fill="{DG}"/>'
    b += f'<path d="M226 88l3.6 10.4L240 102l-10.4 3.6L226 116l-3.6-10.4L212 102l10.4-3.6z" fill="{MINT}"/>'
    # connector
    b += f'<path d="M148 118h30" stroke="{MINT}" stroke-width="3" stroke-dasharray="4 4"/>'
    b += f'<line x1="60" y1="150" x2="300" y2="150" stroke="{MINT}" stroke-width="2" opacity="0.5"/>'
    return _wrap(DG, b)


def pricing():
    b = ''
    # price tag
    b += f'<path d="M96 70h70l40 34-40 34H96z" fill="{DG}"/>'
    b += f'<circle cx="182" cy="104" r="7" fill="{MINT}"/>'
    b += f'<text x="128" y="117" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="38" font-weight="700" fill="{MINT}">$</text>'
    # coin stack
    for k in range(4):
        y = 146 - k * 12
        b += f'<ellipse cx="248" cy="{y}" rx="24" ry="8" fill="{DG}"/><ellipse cx="248" cy="{y - 4}" rx="24" ry="8" fill="{PALE}" stroke="{DG}" stroke-width="2"/>'
    # sparkline up
    b += f'<path d="M84 160l26-10 22 6 30-14" fill="none" stroke="{DG}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    return _wrap(MINT, b)


def asset_counts():
    b = ''
    # rack
    b += f'<rect x="84" y="50" width="70" height="104" rx="4" fill="#1C2850"/>'
    for k in range(5):
        y = 58 + k * 19
        b += f'<rect x="92" y="{y}" width="54" height="13" rx="2" fill="#26346A"/><circle cx="99" cy="{y + 6.5}" r="2.2" fill="{MINT}"/>'
        b += ''.join(f'<rect x="{106 + j * 7}" y="{y + 5}" width="4" height="3" fill="#5A6BA8"/>' for j in range(5))
    # bars before/after
    for k, (h, c) in enumerate([(46, '#3A4A86'), (62, '#3A4A86'), (58, '#3A4A86'), (92, MINT)]):
        x = 186 + k * 24
        b += f'<rect x="{x}" y="{154 - h}" width="16" height="{h}" rx="2" fill="{c}"/>'
    b += f'<line x1="178" y1="154" x2="286" y2="154" stroke="#5A6BA8" stroke-width="2"/>'
    return _wrap(NAVY, b)


def it_ot_boundary():
    b = ''
    # IT side: monitor
    b += f'<rect x="64" y="66" width="84" height="56" rx="5" fill="#23463C"/><rect x="72" y="74" width="68" height="40" rx="2" fill="{PALE}"/>'
    b += ''.join(f'<rect x="80" y="{82 + k * 9}" width="{w}" height="4" rx="2" fill="#9FBFB2"/>' for k, w in enumerate((44, 32, 38)))
    b += f'<rect x="98" y="122" width="16" height="12" fill="#23463C"/><rect x="86" y="134" width="40" height="5" rx="2" fill="#23463C"/>'
    # OT side: PLC / tower
    b += f'<rect x="222" y="74" width="66" height="62" rx="4" fill="#23463C"/>'
    b += ''.join(f'<rect x="{230 + j * 14}" y="82" width="9" height="20" rx="1.5" fill="{MINT}" opacity="{0.9 - j * 0.15}"/>' for j in range(4))
    b += ''.join(f'<circle cx="{234 + j * 12}" cy="120" r="3" fill="{MINT}"/>' for j in range(4))
    # boundary + shield
    b += f'<line x1="180" y1="44" x2="180" y2="160" stroke="{MINT}" stroke-width="2" stroke-dasharray="5 6"/>'
    b += f'<path d="M180 78l18 7v14c0 11-8 19-18 22-10-3-18-11-18-22V85z" fill="{MINT}"/>'
    b += f'<path d="M172 100l6 6 10-11" fill="none" stroke="{DG}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
    return _wrap(DG, b)


THUMBS = {
    'Observations on AI Adoption in Critical Industries': ai_adoption,
    'Lessons from an AI Pricing Post-Mortem': pricing,
    'Trends in Asset Count Accuracy': asset_counts,
    'Common Objectives for Mapping the IT/OT Boundary': it_ot_boundary,
}
