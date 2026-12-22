# alexlaut.com

Personal site of Alex Laut — engineer & physicist working on fusion-enabling technologies and particle accelerators. Built with [Astro](https://astro.build), hosted on Cloudflare Pages.

## Develop

```sh
npm install
npm run dev      # local dev server at http://localhost:4321
npm run build    # static build to ./dist
npm run preview  # preview the production build
```

## Structure

- `src/pages/index.astro` — the single-page site (content arrays at the top of the file)
- `src/content/pages/` — projects and notes in Markdown + LaTeX; the file path is the URL, matching the former alaut.github.io addresses
- `src/pages/[...slug].astro` — layout for those pages
- `src/layouts/Base.astro` — head, fonts, and design tokens (light/dark)
- `src/components/Figure.astro` — journal-style captioned figures
- `public/_redirects` — old Google Sites paths
- `public/images/` — photos and simulation figures
