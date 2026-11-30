# 梦开始的地方

Alexander 的个人站点，发布在 [https://www.reesun.xyz/](https://www.reesun.xyz/)。

Hugo + [PaperMod](https://adityatelange.github.io/hugo-PaperMod/about/)。文章写在 `content/`，生成结果在 `docs/`，GitHub Pages 从 `/docs` 发布。自定义域名在 `static/CNAME`：`www.reesun.xyz`。

```bash
git submodule update --init
hugo
python3 -m http.server 8765 --directory docs
```

新文章放在对应分类目录，例如 `content/tech/2026-11-30-slug.md`。分类目录是 `tech`、`manage`、`essay`、`reading`。2015–2016 的旧文按当时的文字保留。
