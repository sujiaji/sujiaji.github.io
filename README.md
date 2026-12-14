# minimal al-folio

<div align="center">

https://alshedivat.github.io/al-folio/

**A simple, clean, and responsive [Jekyll](https://jekyllrb.com/) theme for academics.**

</div>

## License

The theme is available as open source under the terms of the [MIT License](https://github.com/alshedivat/al-folio/blob/master/LICENSE).

Originally, **al-folio** was based on the [\*folio theme](https://github.com/bogoli/-folio) (published by [Lia Bogoev](https://liabogoev.com) and under the MIT license). Since then, it got a full re-write of the styles and many additional cool features.

## Academic data

Edit academic records in the adjacent `Academic_CV/data/` directory. From the `Academic_CV` root, run `.venv/bin/python scripts/sync.py` to refresh the following files. Add `--check` for a read-only comparison or `--papers-only` to update just the bibliography.

| Generated file | Where it appears |
| --- | --- |
| `assets/json/resume.json` | Web CV, including visiting appointments, grants, service and languages |
| `_data/talks.yml` | Talks on Research |
| `_data/teaching.yml` | Courses on Teaching |
| `_bibliography/papers.bib` | Publications and selected papers |
| `assets/pdf/CV.pdf` | Downloadable CV |

Commit the generated files with the site. Jekyll builds without the CV checkout. Edit layouts, biography, news and posts directly in this repository. Keep existing publication keys for stable page anchors.

## Build and preview without Docker

The [site workflow](.github/workflows/deploy.yml) builds the production site on GitHub Actions, runs PurgeCSS and checks the rendered pages before deploying. Pull requests build without publishing to Pages. To preview a branch, run **Deploy site** with that branch selected. Manual runs on `master` or `main` also deploy. The workflow attempts to save the `static-site` artifact for seven days.

Download and extract the artifact, then run the following in the folder containing `index.html`. Open <http://127.0.0.1:8000/>. This preview uses the compiled files and needs no Ruby installation.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

With a local Jekyll environment, use `JEKYLL_ENV=production bundle exec jekyll build` followed by `bundle exec ruby bin/check-site.rb _site`. Docker Compose remains optional.

## Optional static mirror

The [Pages deployment action](https://github.com/JamesIves/github-pages-deploy-action) publishes the compiled site on the `gh-pages` branch. The optional [mirror script](bin/mirror.py) uses Git and Python 3.9+ on a Linux host. It pulls that branch over HTTPS, exports the tracked files, checks key pages and the CV, and switches a symlink. No inbound deployment endpoint or SSH key in Actions is needed. The workflow does not install or schedule this script.

1. Give a non-root deployment account a dedicated directory outside the existing document root. Copy the reviewed script separately. Example paths are `/srv/sujiaji` for data and `/opt/sujiaji/mirror.py` for the script.
2. Run `python3 /opt/sujiaji/mirror.py /srv/sujiaji` once as that account. The default is the public GitHub repository. Use `--repo` only for a trusted alternative source.
3. Point a test virtual host at **only** `/srv/sujiaji/current`. Keep the Git cache and the releases directory outside the public root. Serve static files only, with index.html for directory requests. An example Nginx location inside an existing HTTPS server block is below.
4. Check the home page, `/cv/`, `/research/`, `/teaching/`, `/assets/pdf/CV.pdf` and TLS on the test host. Verify the deployment account can reach GitHub reliably. Then schedule the command with a timer or cron, for example every five minutes. A failed download or failed validation leaves the active symlink unchanged.
5. Keep the previous release for rollback. To roll back, pause the timer, create a temporary symlink to a known good release, then rename it over `current` on the same filesystem. The script retains old releases. Monitor disk usage and prune unused copies after verification.

```nginx
root /srv/sujiaji/current;
index index.html;
location / {
    try_files $uri $uri/ =404;
}
error_page 404 /404.html;
```

The public site uses absolute paths from the domain root. Before changing production routing, review the [Pages custom-domain configuration](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) and certificate renewal on both origins. Do not change DNS automatically. Benchmark external CSS, font and script requests separately from HTML delivery.
