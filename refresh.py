"""Run python3 refresh.py to update the data regions and charts in the profile."""

from collections import Counter
from datetime import date
from email.utils import parsedate_to_datetime
from html import escape
import json
from math import cos, sin, tau
import os
from pathlib import Path
import re
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
CATALOG = "https://thimley.github.io/ruleset"
ROOKWAY = "https://github.com/thimley/rookway-releases/releases"
RELEASES_API = "https://api.github.com/repos/thimley/rookway-releases/releases?per_page=100"
BLOG = "https://blog-mesh-nu.vercel.app"
ORANGE, BLUE, MINT = "#ff9056", "#92bcff", "#59dbbd"


def fetch(url):
    request = urllib.request.Request(url)
    if url == RELEASES_API and os.getenv("GH_TOKEN"):
        request.add_unredirected_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    with urllib.request.urlopen(request, timeout=25) as response:
        return response.read().decode("utf-8")


def chart(title, marks, compact):
    # The SVG viewport follows the rendered image width, even inside a README.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 116" width="280" height="116">
<title>{escape(title)}</title>
<style>
.compact {{display:none}}
@media (max-width:200px) {{ .compact {{display:inline}} .full {{display:none}} }}
</style>
<rect width="280" height="116" rx="10" fill="#13171e"/>
<g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14" font-weight="500" fill="#e0e8f0">
<g class="full">
{chr(10).join(marks)}
</g>
<g class="compact">
{chr(10).join(compact)}
</g>
</g>
</svg>
"""


def thumbnail(name, url, title):
    return (f'<a href="{url}"><img align="right" width="31%" '
            f'src="./assets/{name}.svg" alt="{title}"></a>')


def rules(manifest):
    paths = {file["path"] for file in manifest["files"]}
    groups = Counter(p.split("/")[2] for p in paths if p.startswith("Internal/rules/") and p.endswith(".json"))
    if set(groups) != {"domainset", "non_ip", "ip"}:
        raise ValueError("Unexpected RuleMesh partitions")
    total = sum(groups.values())
    counts = f'{groups["domainset"]} domain, {groups["non_ip"]} non-IP and {groups["ip"]} IP'
    title = f'{counts} rule sets'
    marks = []
    compact = [f'<text x="140" y="59" font-size="39" font-weight="600" text-anchor="middle">{total} sets</text>']
    left = 24
    for y, key, label, color in [(28, "domainset", "Domain", ORANGE),
                                  (58, "non_ip", "Non-IP", MINT), (88, "ip", "IP", BLUE)]:
        n = groups[key]
        span = 232 * n / total
        compact.append(f'<path d="M{left:.1f} 83h{span - 3:.1f}" stroke="{color}" stroke-width="11"/>')
        left += span
        width = 144 * n / max(groups.values())
        marks.extend([
            f'<text x="16" y="{y + 4}">{label}</text>',
            f'<path d="M76 {y}h144" stroke="#303843" stroke-width="14" stroke-dasharray="3 2"/>',
            f'<path d="M76 {y}h{width:.1f}" stroke="{color}" stroke-width="14" stroke-dasharray="3 2"/>',
            f'<text x="263" y="{y + 4}" text-anchor="end" fill="{color}">{n}</text>'
        ])

    titles = (title, f'域名 {groups["domainset"]} 组，非 IP {groups["non_ip"]} 组，IP {groups["ip"]} 组')
    clients = [f"**{total} rule sets** · {counts}\n", f"**{total} 组规则** · {titles[1]}\n"]
    for client, folder, ext in [("Surge", "surge", "conf"), ("Shadowrocket", "Shadowrocket", "conf"),
                                ("Mihomo", "mihomo", "yaml"), ("sing-box", "singbox", "json")]:
        standard = f"Config/{folder}/standard.{ext}"
        ads = f"Config/{folder}/advertising.{ext}"
        for path in (standard, ads):
            if path not in paths:
                raise ValueError(f"Missing published template {path}")
        for i, (base, extra) in enumerate([("Standard", "Ad block"), ("标准", "广告拦截")]):
            clients[i] += f"\n- **{client}** · [{base}]({CATALOG}/{standard}) · [{extra}]({CATALOG}/{ads})"
    return {
        "rules": [thumbnail("rules", CATALOG + "/#rules", t) for t in titles],
        "catalog": [
            f"I use TypeScript to publish **{total} routing rule sets** for Surge, Shadowrocket, Mihomo and sing-box.",
            f"我用 TypeScript 维护 **{total} 组分流规则**，为 Surge、Shadowrocket、Mihomo 和 sing-box 生成配置。",
        ],
        "clients": clients,
    }, chart(title, marks, compact)


def releases(items):
    # GitHub's latest endpoint does not include the macOS preview.
    channels = {"CLI": [], "Mac": []}
    for item in items:
        if item["draft"] or not item["published_at"]:
            continue
        match = re.fullmatch(r"(rookway-)?v(\d+\.\d+\.\d+)", item["tag_name"])
        if match and (match[1] or not item["prerelease"]):
            channels["Mac" if match[1] else "CLI"].append(
                (item["published_at"], item["tag_name"], match[2], item["prerelease"]))
    if not all(channels.values()):
        raise ValueError("Missing CLI or desktop release")

    # Plot actual publication dates. Stack releases published on the same day.
    history = sorted(channels["CLI"] + channels["Mac"])[-10:]
    first, last = (date.fromisoformat(row[0][:10]) for row in (history[0], history[-1]))
    title = f"{len(history)} Rookway releases from {first} to {last}"
    marks = []
    compact = []
    links = [[], []]
    for name, y, color in [("CLI", 36, ORANGE), ("Mac", 72, MINT)]:
        latest = max(channels[name])
        for i, preview in enumerate([" preview", " 预览版"]):
            status = preview if latest[3] else ""
            links[i].append(f"[{name} {latest[2]}{status}]({ROOKWAY}/tag/{latest[1]})")
        marks.extend([
            f'<text x="16" y="{y + 4}">{name}</text>',
            f'<path d="M58 {y}H257" stroke="#495565" stroke-dasharray="2 3"/>'
        ])
        counts = Counter(date.fromisoformat(row[0][:10]) for row in history if row in channels[name])
        # Keep nearby releases legible even when they span several months.
        span = max(1, (last - first).days)
        columns = Counter()
        for day, count in counts.items():
            columns[round(18 * (day - first).days / span)] += count
        for col, count in columns.items():
            x = 58 + 199 * col / 18
            radius = min(4, 14 / count)
            for i in range(count):
                cy = y - i * radius * 2.2
                marks.append(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="{color}"/>')
        top = 50 if name == "CLI" else 94
        compact.append(f'<text x="24" y="{top}" font-size="34" fill="{color}">{name}</text>')
        compact.append(f'<text x="255" y="{top}" font-size="34" text-anchor="end">{latest[2]}</text>')
    for pos, day, anchor in [(53, first, "start"), (263, last, "end")]:
        stamp = day.isoformat()
        marks.append(f'<text x="{pos}" y="102" fill="#a3aeba" font-size="12" text-anchor="{anchor}">{stamp}</text>')
    links[0].append(f"[All releases]({ROOKWAY})")
    links[1].append(f"[所有版本]({ROOKWAY})")
    titles = (title, f"{first} 至 {last} 期间的 {len(history)} 次 Rookway 版本发布")
    return {
        "history": [thumbnail("releases", ROOKWAY, t) for t in titles],
        "releases": [" · ".join(items) for items in links],
    }, chart(title, marks, compact)


def poetry(tang, song):
    marks = []
    people = connections = 0
    for source, cx, label, color in [(tang, 72, "Tang", ORANGE), (song, 208, "Song", MINT)]:
        # Read the same node and edge lists as the 3D view, never execute source files.
        nodes = re.findall(r"\bid: '([a-z0-9]+)', name:", source)
        edges = re.findall(r"E\('([a-z0-9]+)', '([a-z0-9]+)'\)", source)
        if not nodes or not edges or len(set(nodes)) != len(nodes):
            raise ValueError(f"Invalid {label} graph")
        people += len(nodes)
        connections += len(edges)
        positions = {}
        for i, node in enumerate(nodes):
            a = tau * i / len(nodes)
            positions[node] = f"{cx + 39 * sin(a):.1f} {49 - 39 * cos(a):.1f}"
        marks.append(f'<g stroke="{color}" stroke-opacity=".62" fill="none">')
        for a, b in edges:
            marks.append(f'<path d="M{positions[a]}Q{cx} 49 {positions[b]}"/>')
        marks.append('</g>')
        for point in positions.values():
            x, y = point.split()
            marks.append(f'<circle cx="{x}" cy="{y}" r="1.9" fill="{color}"/>')
        marks.append(f'<text x="{cx}" y="107" text-anchor="middle">{label} · {len(nodes)}</text>')
    title = f"{people} poets and {connections} connections in the Tang and Song graphs"
    url = "https://github.com/thimley/poems/tree/main/src/data"
    text = [f"I used Three.js to map **{connections} connections** between **{people} Tang and Song poets**. "
            "Pick a poet in the map to read their verses.",
            f"我用 Three.js 把 **{people} 位唐宋诗人**之间的 **{connections} 条关系**画成星图。"
            "点开诗人，就能读到他们写给亲友的诗。"]
    compact = [f'<text x="140" y="54" text-anchor="middle" font-size="36" fill="{ORANGE}">{people} poets</text>',
               f'<text x="140" y="95" text-anchor="middle" font-size="36" fill="{MINT}">{connections} links</text>']
    return {
        "graph": [thumbnail("poets", url, title), thumbnail("poets", url, "唐宋诗人关系图")],
        "poets": text,
    }, chart(title, marks, compact)


def writing(feed):
    posts = {}
    for item in ET.fromstring(feed).findall("./channel/item"):
        url = item.findtext("link", "").strip()
        title = " ".join(item.findtext("title", "").split())
        if not title or not re.fullmatch(re.escape(BLOG) + r"/writing/[a-z0-9-]+/?", url):
            continue
        posts[url] = (parsedate_to_datetime(item.findtext("pubDate")).date(), title)
    if not posts:
        raise ValueError("Blog feed contains no published articles")
    rows = []
    for link in sorted(posts, key=lambda url: posts[url][0], reverse=True)[:3]:
        date_, title = posts[link]
        rows.append(f'<code>{date_}</code> &nbsp; <a href="{link}">{escape(title)}</a>')
    return "<p>" + "<br>\n".join(rows) + "</p>"


def replace_block(text, key, content):
    start, end = f"<!-- {key}:start -->", f"<!-- {key}:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        raise ValueError(f"Missing or duplicate markers for {key}")
    return text.split(start)[0] + start + "\n\n" + content + "\n\n" + end + text.split(end)[1]


def main():
    rule_data, rule_chart = rules(json.loads(fetch(f"{CATALOG}/Internal/artifact-manifest.json")))
    release_data, release_chart = releases(json.loads(fetch(RELEASES_API)))
    poets = "https://raw.githubusercontent.com/thimley/poems/main/src/data"
    poem_data, poem_chart = poetry(fetch(f"{poets}/tang.ts"), fetch(f"{poets}/song.ts"))
    articles = writing(fetch(f"{BLOG}/rss.xml"))

    blocks = {**rule_data, **release_data, **poem_data, "writing": (articles, articles)}
    # Prepare both pages before writing anything. Keep the previous snapshot on error.
    files = {}
    for lang, name in enumerate(["README.md", "README.zh-CN.md"]):
        path = ROOT / name
        text = path.read_text()
        for key, values in blocks.items():
            text = replace_block(text, key, values[lang])
        files[path] = text
    for name, svg in [("rules", rule_chart), ("releases", release_chart), ("poets", poem_chart)]:
        files[ROOT / "assets" / f"{name}.svg"] = svg
    for path, content in files.items():
        path.write_text(content)


if __name__ == "__main__":
    main()
