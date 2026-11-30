#!/usr/bin/env python3
"""Render posts/*.md into docs/, the only published HTML tree."""

import html
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "docs"
POSTS = ROOT / "posts"
WRITING = SITE_DIR / "writing"
SITE = "https://www.reesun.xyz"
CSS_HREF = "/css/site.css?v=7"

CATEGORIES = {
    "技术": ("/tech/", "tech"),
    "管理": ("/manage/", "manage"),
    "随笔": ("/essay/", "essay"),
    "阅读": ("/reading/", "reading"),
}
CATEGORY_BLURB = {
    "技术": "工具、系统和架构相关的记录。",
    "管理": "做事和解决问题时记下的话。",
    "随笔": "技术、管理和阅读之外的记录。",
    "阅读": "读过的书，和读的时候记下的话。",
}
NAV = [
    ("/", "首页"),
    ("/tech/", "技术"),
    ("/manage/", "管理"),
    ("/essay/", "随笔"),
    ("/reading/", "阅读"),
]
NAME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")


def esc(text):
    return html.escape(text, quote=True)


def unescape_all(text):
    previous = None
    while previous != text:
        previous = text
        text = html.unescape(text)
    return text


def ordered_posts(posts):
    return sorted(sorted(posts, key=lambda item: item["slug"]), key=lambda item: item["date"], reverse=True)


def require_markdown():
    try:
        import markdown
    except ImportError:
        sys.exit("缺少 Markdown。先运行：python3 -m pip install --user 'Markdown>=3.4,<4'")
    return markdown


def css_href():
    text = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    match = re.search(r'href="(/css/site\.css\?v=\d+)"', text)
    return match.group(1) if match else CSS_HREF


def nav(current):
    lines = ['    <nav class="menu">']
    for href, label in NAV:
        attr = ' aria-current="page"' if href == current else ""
        lines.append(f'      <a href="{href}"{attr}>{label}</a>')
    lines.append('      <a href="https://github.com/reesun">GitHub</a>')
    lines.append("    </nav>")
    return "\n".join(lines)


def head(title, description, canonical, css):
    page_title = title if title == "梦开始的地方" else f"{title} · 梦开始的地方"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page_title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="alternate" type="application/rss+xml" title="梦开始的地方" href="/rss.xml">
  <meta property="og:title" content="{esc(page_title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="梦开始的地方">
  <meta name="theme-color" content="#ffffff">
  <link rel="stylesheet" href="{css}">
</head>"""


def footer(beian=False):
    if beian:
        left = """    <div>
      <span>© 2015–2026 Alexander</span>
      <p class="beian">
        <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">京ICP备18032089号-4</a>
        <span>reesun视界随笔</span>
      </p>
    </div>"""
    else:
        left = "    <span>© 2015–2026 Alexander</span>"
    return f"""  <footer class="site-footer">
{left}
    <a href="mailto:huang@reesun.xyz">huang@reesun.xyz</a>
  </footer>"""


def parse_front_matter(text, path):
    if not text.startswith("---\n"):
        sys.exit(f"{path.name} 缺少开头的 --- front matter")
    end = text.find("\n---\n", 4)
    if end < 0:
        sys.exit(f"{path.name} 的 front matter 没有结束 ---")
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            sys.exit(f"{path.name} 无法解析：{line}")
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    body = text[end + 5 :]
    if body.startswith("\n"):
        body = body[1:]
    return meta, body


def load_markdown(md, css):
    posts = []
    if not POSTS.is_dir():
        return posts
    for path in sorted(POSTS.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        match = NAME_RE.match(path.name)
        if not match:
            sys.exit(f"{path.name} 须命名为 YYYY-MM-DD-slug.md，slug 只用小写英文和短横线")
        published, slug = match.group(1), match.group(2)
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"), path)
        title = meta.get("title", "").strip()
        category = meta.get("category", "").strip()
        description = meta.get("description", "").strip()
        if not title or not description:
            sys.exit(f"{path.name} 需要 title 和 description")
        if category not in CATEGORIES:
            allowed = "、".join(CATEGORIES)
            sys.exit(f"{path.name} 的 category 必须是：{allowed}")
        href_path, _folder = CATEGORIES[category]
        filename = f"{published}-{slug}.html"
        html_body = md.markdown(
            body,
            extensions=["fenced_code", "tables", "sane_lists"],
            output_format="html",
        ).strip()
        posts.append({
            "source": path.name,
            "filename": filename,
            "date": published,
            "slug": slug,
            "title": title,
            "category": category,
            "description": description,
            "href": f"/writing/{filename}",
            "category_href": href_path,
            "html": html_body,
            "generated": True,
        })
    return posts


def render_article(post, css):
    canonical = f"{SITE}{post['href']}"
    shown = post["date"].replace("-", ".")
    body = post["html"]
    return f"""{head(post['title'], post['description'], canonical, css)}
<!-- source: posts/{post['source']} -->
<body>
  <div class="page">
<header class="site-header">
    <a class="wordmark" href="/">Alexander</a>
{nav(post['category_href'])}
  </header>
  <article class="article">
    <p class="meta"><a href="{post['category_href']}">{post['category']}</a> · <time datetime="{post['date']}">{shown}</time></p>
    <h1>{esc(post['title'])}</h1>
    <div class="prose">
{body}
    </div>
    <p class="back"><a href="{post['category_href']}">返回{post['category']}</a></p>
  </article>
{footer()}

  </div>
</body>
</html>
"""


def load_existing():
    posts = []
    for path in sorted(WRITING.glob("*.html")):
        if path.name == "index.html":
            continue
        text = path.read_text(encoding="utf-8")
        title = re.search(r"<h1>(.*?)</h1>", text, re.S)
        published = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})">', text)
        category = re.search(r'class="meta">(?:<a href="[^"]+">)?([^<·]+)', text)
        description = re.search(r'<meta name="description" content="([^"]*)"', text)
        if not (title and published and category and description):
            sys.exit(f"无法从 {path.name} 读取标题、日期或分类")
        label = category.group(1).strip()
        if label not in CATEGORIES:
            sys.exit(f"{path.name} 的分类 {label} 不在导航里")
        slug = path.name[11:-5]
        posts.append({
            "source": "",
            "filename": path.name,
            "date": published.group(1),
            "slug": slug,
            "title": unescape_all(title.group(1).strip()),
            "category": label,
            "description": unescape_all(description.group(1)),
            "href": f"/writing/{path.name}",
            "category_href": CATEGORIES[label][0],
            "html": "",
            "generated": False,
        })
    return posts


def index_list(posts):
    lines = ['  <ol class="index">']
    ordered = ordered_posts(posts)
    for number, post in enumerate(ordered, 1):
        shown = post["date"].replace("-", ".")
        lines.append(
            "<li>\n"
            f'      <a class="row" href="{post["href"]}">\n'
            f'        <span class="num">{number:02d}</span>\n'
            f'        <span class="when">{shown}<b>{esc(post["category"])}</b></span>\n'
            '        <span class="what">\n'
            f'          <span class="title">{esc(post["title"])}</span>\n'
            f'          <span class="excerpt">{esc(post["description"])}</span>\n'
            "        </span>\n"
            "      </a>\n"
            "    </li>"
        )
    lines.append("  </ol>")
    return "\n".join(lines)


def splice_index(path, posts):
    text = path.read_text(encoding="utf-8")
    updated, count = re.subn(
        r'  <ol class="index">.*?</ol>',
        index_list(posts),
        text,
        count=1,
        flags=re.S,
    )
    if count != 1:
        sys.exit(f"{path} 里没有目录列表")
    return updated


def render_category(label, posts, css):
    href, _folder = CATEGORIES[label]
    blurb = CATEGORY_BLURB[label]
    canonical = f"{SITE}{href}"
    items = [post for post in posts if post["category"] == label]
    return f"""{head(label, blurb, canonical, css)}
<body>
  <div class="page">
<header class="site-header">
    <a class="wordmark" href="/">Alexander</a>
{nav(href)}
  </header>
  <section class="page-head">
    <h1>{label}</h1>
    <p>{blurb}</p>
  </section>
{index_list(items)}
{footer()}

  </div>
</body>
</html>
"""


def render_rss(posts):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0">',
        "<channel>",
        "<title>梦开始的地方</title>",
        f"<link>{SITE}/</link>",
        "<description>Alexander 的笔记</description>",
    ]
    for post in sorted(ordered_posts(posts), key=lambda item: item["date"], reverse=True):
        lines.extend([
            "<item>",
            f"<title>{esc(post['title'])}</title>",
            f"<link>{SITE}{post['href']}</link>",
            f"<pubDate>{post['date']}</pubDate>",
            f"<description>{esc(post['description'])}</description>",
            "</item>",
        ])
    lines.extend(["</channel>", "</rss>", ""])
    return "\n".join(lines)


def render_sitemap(posts, lastmod):
    locs = [
        f"{SITE}/",
        f"{SITE}/writing/",
        f"{SITE}/tech/",
        f"{SITE}/manage/",
        f"{SITE}/essay/",
        f"{SITE}/reading/",
        f"{SITE}/404.html",
    ]
    locs.extend(f"{SITE}{post['href']}" for post in ordered_posts(posts))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    lines.extend(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>" for loc in locs)
    lines.extend(["</urlset>", ""])
    return "\n".join(lines)


def write_if_changed(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main():
    md = require_markdown()
    css = css_href()
    fresh = load_markdown(md, css)
    fresh_names = {post["filename"] for post in fresh}
    for post in fresh:
        changed = write_if_changed(WRITING / post["filename"], render_article(post, css))
        post["changed"] = changed
    for path in WRITING.glob("*.html"):
        if path.name == "index.html" or path.name in fresh_names:
            continue
        text = path.read_text(encoding="utf-8")
        if "<!-- source: posts/" in text:
            path.unlink()
    existing = [post for post in load_existing() if post["filename"] not in fresh_names]
    posts = existing + fresh
    write_if_changed(SITE_DIR / "index.html", splice_index(SITE_DIR / "index.html", posts))
    writing_index = splice_index(WRITING / "index.html", posts)
    years = sorted({post["date"][:4] for post in posts})
    if len(years) == 1:
        kicker = years[0]
        phrase = f"{years[0]} 年"
    else:
        kicker = f"{years[0]}–{years[-1]}"
        phrase = f"{years[0]} 到 {years[-1]} 年"
    writing_index = re.sub(
        r'(<p class="kicker">)[^<]+(</p>)',
        rf"\g<1>{kicker}\2",
        writing_index,
        count=1,
    )
    writing_index = re.sub(r"\d{4} 到 \d{4} 年", phrase, writing_index)
    write_if_changed(WRITING / "index.html", writing_index)
    for label, (_href, folder) in CATEGORIES.items():
        write_if_changed(SITE_DIR / folder / "index.html", render_category(label, posts, css))
    write_if_changed(SITE_DIR / "rss.xml", render_rss(posts))
    sitemap_path = SITE_DIR / "sitemap.xml"
    previous = sitemap_path.read_text(encoding="utf-8") if sitemap_path.exists() else ""
    lastmod_match = re.search(r"<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>", previous)
    lastmod = date.today().isoformat() if any(post.get("changed") for post in fresh) else (
        lastmod_match.group(1) if lastmod_match else date.today().isoformat()
    )
    write_if_changed(sitemap_path, render_sitemap(posts, lastmod))
    print(f"built {len(fresh)} markdown post(s); {len(posts)} on the site")


if __name__ == "__main__":
    main()
