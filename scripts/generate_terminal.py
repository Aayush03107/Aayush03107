from pathlib import Path
from datetime import datetime, timezone

focus = [
    "Distributed systems & Raft consensus",
    "Go · Kubernetes · backend infrastructure",
    "System Design & Cloud Native",
]
lines = "".join(
    f'<text x="48" y="{111 + i * 34}" fill="#ddd" font-family="monospace" font-size="17">→ {line}</text>'
    for i, line in enumerate(focus)
)
timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="235" viewBox="0 0 1000 235">
<rect width="1000" height="235" rx="10" fill="#0d1117" stroke="#444"/><path d="M0 42H1000" stroke="#444"/>
<circle cx="22" cy="21" r="5" fill="#777"/><circle cx="40" cy="21" r="5" fill="#555"/><circle cx="58" cy="21" r="5" fill="#333"/>
<text x="82" y="26" fill="#888" font-family="monospace" font-size="13">aayush@github: ~/now</text>
<text x="28" y="77" fill="#aaa" font-family="monospace" font-size="17">$ currently --building</text>
{lines}
<text x="28" y="208" fill="#aaa" font-family="monospace" font-size="17">$ updated {timestamp}</text>
</svg>'''
Path("assets/terminal.svg").write_text(svg, encoding="utf-8")
