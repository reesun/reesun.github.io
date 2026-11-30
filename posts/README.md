只在这个目录写文章。生成的 HTML 只在 `docs/`，不要手改，也不要再复制到仓库根目录。

文件名：`YYYY-MM-DD-slug.md`。slug 只用小写英文和短横线。

```markdown
---
title: 标题
category: 技术
description: 一句话摘要，会同时出现在目录、RSS 和页面简介里。
---

正文。支持标题、列表、链接、行内代码和围栏代码块。
```

`category` 只能是：技术、管理、随笔、阅读。

写完运行：

```bash
python3 scripts/build.py
```

第一次如果提示缺少 Markdown：

```bash
python3 -m pip install --user 'Markdown>=3.4,<4'
```

推送到 `master` 后，GitHub Action 也会跑同一条命令。2015–2016 的旧文没有 Markdown 源，不要为了统一格式去改写它们。
