# 学术主页维护约定

- 本仓库维护 Jekyll / al-folio 源站，当前源分支为 `master`。GitHub Actions 构建 `_site` 并发布到 `gh-pages`。不要手工编辑发布分支，也不要求在本机安装 Docker。
- 开始前检查本仓库和相邻 `../Academic_CV` 的 Git 状态，保留已有修改。提交、推送、DNS 和服务器操作按用户授权范围执行。不要将密钥放入仓库。
- 个人介绍、新闻、博客在 `_pages/about.md`、`_news/`、`_posts/` 手工维护。页面结构和样式由本站模板负责，注意保留备案信息、读者可访问的资源链接和移动端布局。
- 学术事实以 `Academic_CV/data/` 为准。不要直接修改 `assets/json/resume.json`、`assets/pdf/CV.pdf`、`_data/talks.yml`、`_data/teaching.yml`、`_bibliography/papers.bib`。在 CV 根目录运行 `.venv/bin/python scripts/sync.py`，再用 `--check` 检查。只有主页仓库时仍能独立构建。生成文件和对应的 Liquid 模板应一起交付。
- 公开的论文记录保留摘要、外部资源、代码、预览图、精选标记和引用键。CV 专用的贡献标记、审稿备注不应进入网页 BibTeX。核对 Download CV 链接，网页访问经历使用 `experience` 字段。
- 运行 `git diff --check` 并复核未跟踪文件。若已有 Jekyll 环境，按 README 构建并运行 `bundle exec ruby bin/check-site.rb _site`。缺少环境时可在本地验证数据和模板，并说明完整构建留待 GitHub Actions。不要将尚未执行的远端检查描述为已通过。
- 服务器镜像只应读取构建后的静态文件。保留域名、解析和 GitHub Pages 设置，除非用户要求变更。维护文档和部署工具不要出现在公开站点中。
