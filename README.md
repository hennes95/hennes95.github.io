# Hannes Maurer — Portfolio (V1.2)

Plain static site: no build step, no dependencies.

```
index.html          landing page
aliado/index.html   Aliado case study
js/dc-lite.js       tiny runtime that drives the landing page's interactions
assets/             images, videos, fonts
```

## Preview locally

```sh
cd site
python3 -m http.server 8000
# open http://localhost:8000
```

## Publish on GitHub Pages

1. Create a new **public** repository on github.com (e.g. `portfolio`). Free plans need a public repo for Pages; GitHub Pro allows private.
2. In this folder:
   ```sh
   git init
   git add .
   git commit -m "Portfolio V1.2"
   git branch -M main
   git remote add origin https://github.com/<you>/portfolio.git
   git push -u origin main
   ```
3. On GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → `main` / `/ (root)`** → Save.
4. After a minute the site is live at `https://<you>.github.io/portfolio/`.
   For a custom domain, add it under Settings → Pages and point a CNAME record at `<you>.github.io`.

All links are relative, so the site works both at the root of a domain and under `/portfolio/`.
