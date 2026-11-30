# reesun.github.io

Alexander 的个人站「梦开始的地方」，发布在 https://www.reesun.xyz/。新文章只写 `posts/*.md`，然后运行 `python3 scripts/build.py`。不要手改生成出来的 HTML。2015–2016 的旧文没有 Markdown 源，按原文保留，除非用户点名某一处。

## 发布

GitHub Pages 从 `/docs` 发布。HTML 只放在 `docs/`，不要在仓库根目录再留一份。`README.md` 和本文件只留在根目录，不要拷进 `docs/`。

`CNAME`（根目录和 `docs/CNAME`）是 `www.reesun.xyz`。不要改，除非用户明确要求。

仓库没有测试命令。页面仍是静态 HTML，由 `scripts/build.py` 生成。根目录和 `docs/` 都有空文件 `.nojekyll`；删掉后 Pages 会按 Jekyll 处理。不要加 Jekyll 或 `_config.yml`。

生成到 `docs/`：

```
python3 scripts/build.py
```

依赖见 `requirements.txt`。本机缺包时：`python3 -m pip install --user 'Markdown>=3.4,<4'`。没有新稿时这条命令不应改旧文措辞。推到 `master` 且 `posts/` 有变动时，`.github/workflows/build.yml` 会再跑一次。

不要在根目录再生成 HTML。预览从 `docs/` 提供站点根：

```
python3 -m http.server 8765 --directory docs
```

## 发一篇新文章

只新增 `posts/YYYY-MM-DD-slug.md`，不要手写 HTML。格式见 `posts/README.md`。`category` 只能是 `技术`、`管理`、`随笔`、`阅读`。摘要写在 front matter 的 `description`，目录、RSS 和页面简介都用这一句。

然后运行 `python3 scripts/build.py`。它只写入 `docs/`：文章页、首页、分类目录、RSS、sitemap。文章 URL 仍是 `/writing/YYYY-MM-DD-slug.html`。

旧文没有对应的 Markdown。不要为了统一来源把它们转写成 Markdown，除非用户要求迁移某一篇。

## 版式

- `lang="zh-CN"`。`<title>` 和 `og:title`：`{标题} · 梦开始的地方`。首页标题只有站名。
- `canonical` 和 `og:url` 用 `https://www.reesun.xyz/...`。
- 导航固定六项，顺序不要改：首页 `/`、技术 `/tech/`、管理 `/manage/`、随笔 `/essay/`、阅读 `/reading/`、GitHub。当前页加 `aria-current="page"`。`/writing/` 只留作旧链接总目，不放进导航。
- 文首链到对应分类：`<p class="meta"><a href="/tech/">技术</a> · <time datetime="YYYY-MM-DD">YYYY.MM.DD</time></p>`。管理、随笔、阅读换成各自的路径和标签。
- 分类标签：`技术`、`管理`、`随笔`、`阅读`。不要再用 `读书`，不要新造导航项。
- 正文放在 `<div class="prose">`。段落 `<p>`，标题 `<h2>` / `<h3>`，行内代码 `<code>`，代码块 `<pre><code>`。
- 文末链回对应分类：`返回技术`、`返回管理`、`返回随笔`、`返回阅读`。`<p class="colophon">写于 …，按当时的记录保留。</p>` 只属于旧文，新文章不要加。
- 导航、样式、图标用站点根路径：`/css/site.css?v=7`、`/favicon.svg`、`/rss.xml`。不要改成相对路径。
- 改 `docs/css/site.css` 时，把 `docs/` 里所有 HTML 的 `?v=7` 一起加一。不要在根目录再复制一份样式。
- 首页页脚才有备案 `京ICP备18032089号-4` 和 `reesun视界随笔`。文章页和写作目录没有，不要补上去。
- 站名、署名、邮箱保持：`梦开始的地方`、`Alexander`、`huang@reesun.xyz`。

## 容易踩的地方

- HTML 只在 `docs/`。不要把页面再复制回仓库根目录。
- 链接都是 `/` 开头。用 `file://` 打开 HTML，样式和导航会断。预览执行 `python3 -m http.server 8765 --directory docs`，打开 http://127.0.0.1:8765/。
- 近期提交说明是英文祈使句，主题一行，需要时用正文说明原因。例：`Update the site name, email, and homepage filing line.` 分支是 `master`。
