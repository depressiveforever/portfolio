# cv/dev — Portfolio & Resume Site

Full-Stack Developer & Web Designer & Game Modding & Cybersecurity & System Administration

**Live site:** [portfolio.convulsivever.workers.dev](https://portfolio.convulsivever.workers.dev/)

## About

Personal portfolio and resume site, built as a static single-page-per-language site (English / Russian) with no build step or dependencies — plain HTML, CSS and JS, deployed on Cloudflare Workers (static assets), configured via `wrangler.jsonc`.

## Stack

**Languages**

![Rust](https://img.shields.io/badge/-Rust-101017?style=flat-square&logo=rust&logoColor=dea584)
![Python](https://img.shields.io/badge/-Python-101017?style=flat-square&logo=python&logoColor=3776ab)
![Java](https://img.shields.io/badge/-Java-101017?style=flat-square&logo=openjdk&logoColor=ea2d2e)
![Lua](https://img.shields.io/badge/-Lua-101017?style=flat-square&logo=lua&logoColor=2c2d72)
![C#](https://img.shields.io/badge/-C%23-101017?style=flat-square&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMDAgMTAwIj48cG9seWdvbiBwb2ludHM9IjUsMjYgNTAsMiA5NSwyNiA1MCw1MCIgZmlsbD0iIzlCNTlCNiIvPjxwb2x5Z29uIHBvaW50cz0iOTUsMjYgOTUsNzQgNTAsOTggNTAsNTAiIGZpbGw9IiM2ODIxN0EiLz48cG9seWdvbiBwb2ludHM9IjUwLDk4IDUsNzQgNSwyNiA1MCw1MCIgZmlsbD0iIzVDMkQ4MiIvPjxwYXRoIGQ9Ik01OCAzNEEyMCAyMCAwIDEgMCA1OCA2NiIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjkiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIvPjxnIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI0IiBzdHJva2UtbGluZWNhcD0icm91bmQiPjxsaW5lIHgxPSI3MiIgeTE9IjUwIiB4Mj0iNzIiIHkyPSI3MCIvPjxsaW5lIHgxPSI4MyIgeTE9IjUwIiB4Mj0iODMiIHkyPSI3MCIvPjxsaW5lIHgxPSI2NSIgeTE9IjU3IiB4Mj0iOTAiIHkyPSI1NyIvPjxsaW5lIHgxPSI2NSIgeTE9IjY1IiB4Mj0iOTAiIHkyPSI2NSIvPjwvZz48L3N2Zz4%3D)
![C++](https://img.shields.io/badge/-C%2B%2B-101017?style=flat-square&logo=cplusplus&logoColor=00599c)

**Web**

![JavaScript](https://img.shields.io/badge/-JavaScript-101017?style=flat-square&logo=javascript&logoColor=f7df1e)
![TypeScript](https://img.shields.io/badge/-TypeScript-101017?style=flat-square&logo=typescript&logoColor=3178c6)
![Node.js](https://img.shields.io/badge/-Node.js-101017?style=flat-square&logo=node.js&logoColor=339933)
![HTML5](https://img.shields.io/badge/-HTML5-101017?style=flat-square&logo=html5&logoColor=e34f26)
![CSS3](https://img.shields.io/badge/-CSS3-101017?style=flat-square&logo=css3&logoColor=1572b6)

**Data & Platforms**

![MySQL](https://img.shields.io/badge/-MySQL-101017?style=flat-square&logo=mysql&logoColor=4479a1)
![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-101017?style=flat-square&logo=postgresql&logoColor=4169e1)
![SQLite](https://img.shields.io/badge/-SQLite-101017?style=flat-square&logo=sqlite&logoColor=003b57)
![Linux](https://img.shields.io/badge/-Linux-101017?style=flat-square&logo=linux&logoColor=fcc624)
![Windows](https://img.shields.io/badge/-Windows-101017?style=flat-square&logo=windows11&logoColor=0078d4)
![.NET](https://img.shields.io/badge/-.NET-101017?style=flat-square&logo=dotnet&logoColor=9b7cff)

## Structure

| File | Purpose |
|---|---|
| `index.html` | Root redirect — sends visitors to `en.html` or `ru.html` based on browser language |
| `en.html` | English version of the site |
| `ru.html` | Russian version of the site |
| `404.html` | Custom 404 page |
| `portfolio.html` / `portfolio-ru.html` | Case studies pages (EN / RU) |
| `assets/` | OG preview image and case covers |
| `deploy/` | Publication copy for manual upload |
| `.assetsignore` | Files excluded from Cloudflare Workers static assets publishing |
| `wrangler.jsonc` | Cloudflare Workers configuration |
| `LICENSE` | Repository license |

## Deploy

Publish the site to Cloudflare Workers static assets from the repository root:

```bash
npx wrangler deploy
```

`.assetsignore` keeps service files (config, docs, internal folders) out of the published bundle.

## Sections

- **About** — background and approach
- **Stack** — languages and tools
- **Work** — Sonar Parser (Rust + Tauri lead parser), Sendora Software (C++ + Electron mail platform), FANMOTORS (live dealership site, fan-motors.ru), Discord bots & automation, API integrations, database design, security & ops
- **Contact** — GitHub, X, Instagram, Discord, Telegram

## License

See [`LICENSE`](./LICENSE) for details.
