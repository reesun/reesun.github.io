# reesun.github.io

Alexander 的个人站「梦开始的地方」，Hugo + PaperMod，发布在 https://www.reesun.xyz/。主题是 `themes/PaperMod`（git submodule）。文章只写 `content/<分类>/YYYY-MM-DD-slug.md`，然后运行 `hugo`。不要手改 `docs/`，也不要恢复已删掉的自定义版式。2015–2016 的旧文正文按原文保留，除非用户点名某一处。

## 发布

GitHub Pages 从 `/docs` 发布。`hugo` 的 `publishDir` 就是 `docs/`，并且会清空该目录后重写。`static/` 里的 `CNAME`、`.nojekyll`、`favicon.svg`、`css/site.css` 会复制进去。不要在仓库根目录再留一份 HTML。

```
hugo
```

本机预览：

```
python3 -m http.server 8765 --directory docs
```

Hugo 0.170.1。推到 `master` 且内容或模板有变动时，`.github/workflows/hugo.yml` 会再构建并提交 `docs/`。

## 发一篇新文章

文件放在分类目录，文件名 `YYYY-MM-DD-slug.md`：

- `content/tech/` 技术，地址 `/writing/YYYY-MM-DD-slug.html`
- `content/manage/` 管理
- `content/essay/` 随笔
- `content/reading/` 阅读

front matter：

```yaml
---
title: "标题"
date: 2026-11-30
category: 技术
description: "一句话摘要"
---
```

`category` 必须和目录一致：技术、管理、随笔、阅读。`description` 同时用于目录摘要、RSS 和页面简介。正文用 Markdown。旧文正文是保留下来的 HTML，不要为了统一格式改写。

然后运行 `hugo`。首页和分类页按日期倒序生成。同一天的文章如果顺序反了，给应排在前面的那篇加一个更晚的时间，例如 `2015-04-09T12:00:00+08:00`。

## 版式

- 主题是 PaperMod。不要在 `layouts/` 里覆盖 `baseof`、`single`、`list`，否则主题不会生效。只保留 `layouts/_partials/breadcrumbs.html`（去掉 ugly URL 的 `index.html`）和 `layouts/sitemap.xml`。
- 导航固定六项，顺序不要改：首页 `/`、技术 `/tech/`、管理 `/manage/`、随笔 `/essay/`、阅读 `/reading/`、GitHub。`/writing/` 是总目，不进导航。
- `uglyURLs = true` 必须是配置文件顶部的标量。文章输出必须是 `docs/writing/<slug>.html`，不能是目录。
- `disableKinds` 含 `taxonomy` 和 `term`。不要再开 tags/categories。
- `hugo` 会清空 `docs/`。`static/` 里的 `CNAME`、`.nojekyll`、`favicon.svg` 会复制进去。改主题后先 `git submodule update --init`。
- 链接都是 `/` 开头。预览必须把 `docs/` 当作站点根。

## 容易踩的地方

- `uglyURLs = true` 才能让文章输出成 `/writing/slug.html`。关掉后会变成目录，旧链接失效。改完用 `hugo config` 确认 `uglyurls = true`，再看输出路径。
- `disableKinds` 含 `taxonomy` 和 `term`。不要再开 tags/categories，分类已经是 section。
- `hugo` 会清空 `docs/`。不要把只存在于 `docs/` 的文件当源文件改。
- 链接都是 `/` 开头。预览必须把 `docs/` 当作站点根。
