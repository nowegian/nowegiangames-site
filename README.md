# nowegiangames.com

Studio website for Nowegian Games, served by GitHub Pages on nowegiangames.com (CNAME; Cloudflare is DNS only).
Plain static files, no server. Preview: launch config `StudioSite` (port 8778).

- All pages are edited directly (no build step). Font: Inter, self-hosted in `assets/fonts/` (SIL Open Font
  License; copied from CasinoApp/fonts_cache, so no Google servers are contacted).
- Game pages: `four-realms/`, `stock-scoop/`, `sinister-schemes/`, each `index.html` (help & FAQ) + `privacy.html`,
  styled by `assets/site.css` (the home page keeps its own inline styles). The Four Realms and Stock Scoop apps and
  store listings still link the older copies on nowegian.github.io/fourrealms/ and /chart-chasers/ (built from
  CasinoApp/src and chart-chasers/src): when a policy or FAQ changes, change BOTH copies until the apps and listings
  are moved here.
- Screenshots: `assets/shots/<game>_<n>.webp` (360 wide) + `_lg.webp` (720, opened by `assets/gallery.js`), cut from
  the raw store shots (CasinoApp/store/play/phone_*, chart-chasers/app/store/shots/phone/, LairLord/app/store/shots/phone/).
  Retake them after a big visual change to a game.
- Images in `assets/` come from `py tools/make_assets.py`: logos from `art_in/logo_full|mark|wide.png` (ChatGPT,
  transparent, git-ignored), game cards from `../website_title_screens/<game>_banner.png` (the store feature graphics).
- Store buttons: "Coming soon" ones are plain text; swap one for a link (`<a class="store" href=...>`) when that
  store release is live. Four Realms is Android only (no App Store button).
- Never link the unlisted play folders (play-k7m2, play-r4q9) from here.
