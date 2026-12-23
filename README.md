# cv/dev — Portfolio & Resume Site

Independent software developer — web, desktop, mobile, games, backend, graphics, automation and infrastructure.

**Live site:** [![GitHub Pages](https://img.shields.io/badge/GITHUB%20PAGES-depressiveforever.github.io%2Fportfolio-101017?style=for-the-badge&logo=github&logoColor=9b7cff)](https://depressiveforever.github.io/portfolio/)

**Mirror:** [![Cloudflare Workers](https://img.shields.io/badge/CLOUDFLARE%20WORKERS-portfolio.convulsivever.workers.dev-101017?style=for-the-badge&logo=cloudflare&logoColor=f38020)](https://portfolio.convulsivever.workers.dev/)

Both hosts publish the same build from `main` — same pages, same assets, same behaviour.

**Support:** [![Support my work](https://img.shields.io/badge/SUPPORT%20MY%20WORK-9b7cff?style=for-the-badge&logo=tether&logoColor=white)](https://depressiveforever.github.io/portfolio/donate.html) — donations in USDT (TRON TRC20 / BNB Smart Chain BEP20), fully voluntary. Pages: [`donate.html`](https://depressiveforever.github.io/portfolio/donate.html) · [`donate-ru.html`](https://depressiveforever.github.io/portfolio/donate-ru.html) · Workers mirror: [`donate.html`](https://portfolio.convulsivever.workers.dev/donate.html) · [`donate-ru.html`](https://portfolio.convulsivever.workers.dev/donate-ru.html)

## About

Personal portfolio and resume site, built as a static multi-page site with no build step and no runtime dependencies — plain HTML, CSS and JavaScript, with all styles and scripts inlined per page. Six content pages are published in English / Russian pairs: the main profile (`en.html` / `ru.html`), case studies (`portfolio.html` / `portfolio-ru.html`) and donations (`donate.html` / `donate-ru.html`), plus a language-redirect root (`index.html`) and a custom `404.html`. The same files are served by GitHub Pages and Cloudflare Workers (static assets, configured via `wrangler.jsonc`).

Architecture, languages and stack are chosen per project: the site lists the directions I work in rather than a fixed toolchain, and separates the small stack this repository is built with from the wider engineering capability map.

## Repository stack (this site)

![HTML5](https://img.shields.io/badge/-HTML5-101017?style=flat-square&logo=html5&logoColor=e34f26)
![CSS3](https://img.shields.io/badge/-CSS3-101017?style=flat-square&logo=css3&logoColor=1572b6)
![JavaScript](https://img.shields.io/badge/-JavaScript-101017?style=flat-square&logo=javascript&logoColor=f7df1e)
![Cloudflare](https://img.shields.io/badge/-Cloudflare%20Workers-101017?style=flat-square&logo=cloudflare&logoColor=f38020)
![GitHub%20Pages](https://img.shields.io/badge/-GitHub%20Pages-101017?style=flat-square&logo=github&logoColor=ffffff)

No framework, no bundler, no runtime dependencies. Brand icons are vendored locally in `assets/icons/` (Simple Icons, CC0 1.0; Cloudflare D1 and R2 product marks from the official `cloudflare/cloudflare-docs` repository, CC BY 4.0, recoloured to brand orange), so the pages make no third-party requests.

## Engineering capabilities

**Languages**

![Rust](https://img.shields.io/badge/-Rust-101017?style=flat-square&logo=rust&logoColor=dea584)
![C](https://img.shields.io/badge/-C-101017?style=flat-square&logo=c&logoColor=a8b9cc)
![C++](https://img.shields.io/badge/-C%2B%2B-101017?style=flat-square&logo=cplusplus&logoColor=659ad2)
![C#](https://img.shields.io/badge/-C%23-101017?style=flat-square&logo=dotnet&logoColor=9b7cff)
![Python](https://img.shields.io/badge/-Python-101017?style=flat-square&logo=python&logoColor=3776ab)
![TypeScript](https://img.shields.io/badge/-TypeScript-101017?style=flat-square&logo=typescript&logoColor=3178c6)
![JavaScript](https://img.shields.io/badge/-JavaScript-101017?style=flat-square&logo=javascript&logoColor=f7df1e)
![Go](https://img.shields.io/badge/-Go-101017?style=flat-square&logo=go&logoColor=00add8)
![Java](https://img.shields.io/badge/-Java-101017?style=flat-square&logo=openjdk&logoColor=ea2d2e)
![Kotlin](https://img.shields.io/badge/-Kotlin-101017?style=flat-square&logo=kotlin&logoColor=7f52ff)
![Swift](https://img.shields.io/badge/-Swift-101017?style=flat-square&logo=swift&logoColor=f05138)
![PHP](https://img.shields.io/badge/-PHP-101017?style=flat-square&logo=php&logoColor=777bb4)
![Lua](https://img.shields.io/badge/-Lua-101017?style=flat-square&logo=lua&logoColor=9b7cff)

**Web & backend**

![React](https://img.shields.io/badge/-React-101017?style=flat-square&logo=react&logoColor=61dafb)
![Next.js](https://img.shields.io/badge/-Next.js-101017?style=flat-square&logo=nextdotjs&logoColor=ffffff)
![Vue](https://img.shields.io/badge/-Vue-101017?style=flat-square&logo=vuedotjs&logoColor=4fc08d)
![Svelte](https://img.shields.io/badge/-Svelte-101017?style=flat-square&logo=svelte&logoColor=ff3e00)
![Node.js](https://img.shields.io/badge/-Node.js-101017?style=flat-square&logo=node.js&logoColor=339933)
![FastAPI](https://img.shields.io/badge/-FastAPI-101017?style=flat-square&logo=fastapi&logoColor=009688)
![NestJS](https://img.shields.io/badge/-NestJS-101017?style=flat-square&logo=nestjs&logoColor=e0234e)
![GraphQL](https://img.shields.io/badge/-GraphQL-101017?style=flat-square&logo=graphql&logoColor=e10098)
![WebAssembly](https://img.shields.io/badge/-WebAssembly-101017?style=flat-square&logo=webassembly&logoColor=654ff0)

**Desktop & mobile**

![Tauri](https://img.shields.io/badge/-Tauri-101017?style=flat-square&logo=tauri&logoColor=ffc131)
![Electron](https://img.shields.io/badge/-Electron-101017?style=flat-square&logo=electron&logoColor=9feaf9)
![Qt](https://img.shields.io/badge/-Qt-101017?style=flat-square&logo=qt&logoColor=41cd52)
![.NET](https://img.shields.io/badge/-.NET-101017?style=flat-square&logo=dotnet&logoColor=9b7cff)
![Flutter](https://img.shields.io/badge/-Flutter-101017?style=flat-square&logo=flutter&logoColor=54c5f8)
![Android](https://img.shields.io/badge/-Android-101017?style=flat-square&logo=android&logoColor=3ddc84)
![Kotlin%20Multiplatform](https://img.shields.io/badge/-Kotlin%20Multiplatform-101017?style=flat-square&logo=kotlin&logoColor=7f52ff)

**Games, graphics & 3D**

![Unreal%20Engine](https://img.shields.io/badge/-Unreal%20Engine-101017?style=flat-square&logo=unrealengine&logoColor=ffffff)
![Unity](https://img.shields.io/badge/-Unity-101017?style=flat-square&logo=unity&logoColor=ffffff)
![Godot](https://img.shields.io/badge/-Godot-101017?style=flat-square&logo=godotengine&logoColor=478cbf)
![Bevy](https://img.shields.io/badge/-Bevy-101017?style=flat-square&logo=bevy&logoColor=ffffff)
![Blender](https://img.shields.io/badge/-Blender-101017?style=flat-square&logo=blender&logoColor=ea7600)
![Vulkan](https://img.shields.io/badge/-Vulkan-101017?style=flat-square&logo=vulkan&logoColor=ff6f61)
![OpenGL](https://img.shields.io/badge/-OpenGL-101017?style=flat-square&logo=opengl&logoColor=5586a4)
![FFmpeg](https://img.shields.io/badge/-FFmpeg-101017?style=flat-square&logo=ffmpeg&logoColor=4fd18b)

**Data, AI & infrastructure**

![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-101017?style=flat-square&logo=postgresql&logoColor=4169e1)
![MySQL](https://img.shields.io/badge/-MySQL-101017?style=flat-square&logo=mysql&logoColor=4479a1)
![SQLite](https://img.shields.io/badge/-SQLite-101017?style=flat-square&logo=sqlite&logoColor=6fb0d4)
![MongoDB](https://img.shields.io/badge/-MongoDB-101017?style=flat-square&logo=mongodb&logoColor=47a248)
![Redis](https://img.shields.io/badge/-Redis-101017?style=flat-square&logo=redis&logoColor=dc382d)
![ClickHouse](https://img.shields.io/badge/-ClickHouse-101017?style=flat-square&logo=clickhouse&logoColor=ffd700)
![Elasticsearch](https://img.shields.io/badge/-Elasticsearch-101017?style=flat-square&logo=elasticsearch&logoColor=4c9bd4)
![PyTorch](https://img.shields.io/badge/-PyTorch-101017?style=flat-square&logo=pytorch&logoColor=ee4c2c)
![OpenCV](https://img.shields.io/badge/-OpenCV-101017?style=flat-square&logo=opencv&logoColor=5c3ee8)
![Ollama](https://img.shields.io/badge/-Ollama-101017?style=flat-square&logo=ollama&logoColor=ffffff)
![Docker](https://img.shields.io/badge/-Docker-101017?style=flat-square&logo=docker&logoColor=2496ed)
![Kubernetes](https://img.shields.io/badge/-Kubernetes-101017?style=flat-square&logo=kubernetes&logoColor=326ce5)
![Linux](https://img.shields.io/badge/-Linux-101017?style=flat-square&logo=linux&logoColor=fcc624)
![Nginx](https://img.shields.io/badge/-Nginx-101017?style=flat-square&logo=nginx&logoColor=4fd18b)
![Terraform](https://img.shields.io/badge/-Terraform-101017?style=flat-square&logo=terraform&logoColor=7b42bc)
![n8n](https://img.shields.io/badge/-n8n-101017?style=flat-square&logo=n8n&logoColor=ea4b71)

The list is a capability map, not a claim of production experience in every item — the stack is selected per project.

## Structure

| File | Purpose |
|---|---|
| `index.html` | Root redirect — sends visitors to `en.html` or `ru.html` based on browser language |
| `en.html` / `ru.html` | Main profile page (EN / RU): hero, about, stack, work, process, contact |
| `portfolio.html` / `portfolio-ru.html` | Case studies pages (EN / RU) |
| `donate.html` / `donate-ru.html` | Donations pages (EN / RU): USDT TRON TRC20 and BNB Smart Chain BEP20 wallets, inline QR codes, copy-to-clipboard |
| `404.html` | Custom 404 page (both hosts) |
| `assets/` | OG preview, vendored brand icons (`assets/icons/`), case covers and screenshot galleries (`assets/cases/`) |
| `github/profile-README.md` | Source of the GitHub profile README (published separately, not part of the site bundle) |
| `deploy/` | Publication copy for manual upload, rebuilt by `tools/sync-deploy.py` |
| `tools/sync-deploy.py` | Syncs publishable files into `deploy/` (`--dry-run` supported) |
| `tools/project-order.json` | Single source of truth for project/capability/case order and numbering |
| `tools/apply-project-order.py` | Applies the manifest to the four listing pages (`--check` verifies without writing) |
| `robots.txt`, `sitemap.xml` | Indexing hints with hreflang alternates and all published pages |
| `.assetsignore` | Files excluded from Cloudflare Workers static assets publishing |
| `wrangler.jsonc` | Cloudflare Workers configuration |
| `LICENSE` | Repository license |

## Deploy

Both hosts publish the same commit from `main`, so a change only needs to be merged once:

```bash
python tools/sync-deploy.py --dry-run   # preview publishable file list
python tools/sync-deploy.py             # rebuild deploy/
npx wrangler deploy                     # Cloudflare Workers (GitHub Pages redeploys on push)
```

`deploy/` is an optional manual-upload copy for hosting without git; `.assetsignore` keeps service files (config, docs, internal folders) out of the Workers bundle. GitHub Pages serves the repository root.

## Project order

Card priority and the leading `NN / …` numbers live in [`tools/project-order.json`](./tools/project-order.json). The manifest lists each numbered group and which groups appear on each page: `projects` and `capabilities` on `en.html` / `ru.html`, `cases` on `portfolio.html` / `portfolio-ru.html`. Numbers run continuously through the groups in page order, so a new project automatically shifts the capability numbers after it.

After adding, removing, or moving a card, give it `data-order-group` and `data-order-key` attributes, update the manifest, then run from the repository root:

```bash
python tools/apply-project-order.py          # reorder cards and rewrite only the leading number
python tools/apply-project-order.py --check  # verify the pages already match the manifest
```

The script is stdlib-only and deterministic: it preserves card markup, captions, links, and line endings, and refuses to write if any page does not match the manifest. Commit the manifest together with the regenerated pages. Nothing runs in the browser.
## Sections

- **About** — approach and positioning
- **Stack** — grouped capability map: languages, web, backend, desktop, mobile, games, graphics, data, AI, infrastructure, systems, security
- **Work** — BOARD (own full-stack social platform live at board.convulsivever.workers.dev), Sendora Software (mail-infrastructure platform in production, moving to Rust/Tauri — private commercial, closed source), Sonar Parser (Rust + Tauri 2 lead parser — private commercial, closed source), FANMOTORS (live dealership site, fan-motors.ru), MÉRO, a fictional coffee-shop concept (interactive demo, mero-coffee-demo.convulsivever.workers.dev), Action Cam+ (Garry's Mod addon, Steam Workshop), Discord bots & automation, API integrations, database design, security & ops
- **Process** — discovery → architecture → development → security review → QA → deployment
- **Contact** — GitHub, Reddit, X, Instagram, Discord, Telegram
- **Donate** (`donate.html` / `donate-ru.html`) — voluntary USDT support: two networks (TRON TRC20, BNB Smart Chain BEP20), wallet address, inline QR code and copy button per wallet, plus a network/payment warning

## Assets & QR codes

- `assets/icons/` holds vendored brand icons (Simple Icons, CC0 1.0) as standalone SVG files: Tether, TRON, BNB Chain, plus Lucide interface icons under ISC. Product marks for Cloudflare D1 and R2 come from `cloudflare/cloudflare-docs` (CC BY 4.0) and keep the Cloudflare orange `#F38020`. Files are referenced with relative paths and inlined into the pages, so no third-party requests are made.
- Wallet QR codes are generated once, offline, from the published addresses (`qrcode`, error-correction level M, version 3, quiet zone 4) and stored inline as SVG in `donate.html` / `donate-ru.html`. They are not generated in the browser, and decoding them yields exactly the address shown next to each code.
- Copy buttons use the Clipboard API with a hidden-textarea fallback; the copied payload equals the displayed address.

## Topics

`portfolio` `personal-website` `html-css-js` `static-site` `bilingual` `web-development` `cloudflare-workers` `github-pages` `rust` `tauri` `software-engineering` `desktop-apps` `mobile-apps` `backend` `game-dev` `automation`

## License

See [`LICENSE`](./LICENSE) for details.
