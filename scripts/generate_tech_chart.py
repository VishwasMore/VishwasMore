import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
projects = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
counts = Counter(tag for project in projects for tag in project["technologies"])
palette = {
    "Machine Learning": "#00D9FF",
    "Deep Learning": "#A78BFA",
    "NLP": "#34D399",
    "Computer Vision": "#FB7185",
    "Data Analytics": "#FBBF24",
    "Application Development": "#60A5FA",
}
items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
max_count = max(counts.values(), default=1)

width, height = 900, 100 + len(items) * 76
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
    '<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#080D1D"/><stop offset="1" stop-color="#17133A"/></linearGradient></defs>',
    f'<rect width="{width}" height="{height}" rx="22" fill="url(#bg)"/>',
    '<text x="38" y="48" fill="#EAF7FF" font-family="Arial,sans-serif" font-size="24" font-weight="700">TECHNOLOGY DISTRIBUTION</text>',
    f'<text x="38" y="75" fill="#91A4C7" font-family="Arial,sans-serif" font-size="13">{len(projects)} projects • categories may overlap</text>',
]
for i, (label, count) in enumerate(items):
    y = 125 + i * 76
    color = palette.get(label, "#A5B4FC")
    bar_width = 570 * count / max_count
    parts.extend([
        f'<text x="38" y="{y}" fill="#DCE8FF" font-family="Arial,sans-serif" font-size="17">{label}</text>',
        f'<rect x="38" y="{y+15}" width="690" height="17" rx="8" fill="#27314D"/>',
        f'<rect x="38" y="{y+15}" width="{bar_width:.1f}" height="17" rx="8" fill="{color}"/>',
        f'<text x="760" y="{y+30}" fill="{color}" font-family="Arial,sans-serif" font-size="19" font-weight="700">{count} projects</text>',
    ])
parts.append('<text x="38" y="%d" fill="#7183A8" font-family="Arial,sans-serif" font-size="11">Update data/projects.json to add or edit project technology tags.</text>' % (height-22))
parts.append("</svg>")
(ROOT / "assets/technology-distribution.svg").write_text("\\n".join(parts), encoding="utf-8")
