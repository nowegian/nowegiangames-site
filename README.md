# nowegiangames.com

Studio website for Nowegian Games, served by GitHub Pages on nowegiangames.com (CNAME; Cloudflare is DNS only).
Plain static files, no server. Preview: launch config `StudioSite` (port 8778).

- All pages are edited directly (no build step). Font: Inter, self-hosted in `assets/fonts/` (SIL Open Font
  License; copied from CasinoApp/fonts_cache, so no Google servers are contacted).
- Game pages: `four-realms/`, `sinister-schemes/`, `profit-prestige/`, `barn-to-big-time/`, each `index.html` (help & FAQ) + `privacy.html`,
  styled by `assets/site.css` (the home page keeps its own inline styles). The Four Realms app and store listing
  still link the older copy on nowegian.github.io/fourrealms/ (built from CasinoApp/src): when a policy or FAQ
  changes, change BOTH copies until the app and listing are moved here.
- Stock Scoop was dropped 2026-12-19: everything about it is gone from the site EXCEPT `stock-scoop/privacy.html`
  (noindex, linked from nowhere), kept because its Play/App Store listings name that URL as the app's privacy policy.
  Delete it only once the app is off both stores.
- Screenshots: `assets/shots/<game>_<n>.webp` (360 wide) + `_lg.webp` (720, opened by `assets/gallery.js`), cut from
  the raw store shots (CasinoApp/store/play/promo_v2/0*.png, LairLord/app/store/shots/phone/, HockeyGame/app/store/shots/phone/).
  Retake them after a big visual change to a game.
  When an image is replaced under the same file name, change the `?v=<date>` on its links so browsers drop the old copy.
- Images in `assets/` come from `py tools/make_assets.py`: logos from `art_in/logo_full|mark|wide.png` (ChatGPT,
  transparent, git-ignored), game cards from `../website_title_screens/<game>_banner.png` (the store feature graphics).
- Store buttons: "Coming soon" ones are plain text; swap one for the store badge (`<a class="badge" href=...>` with
  `assets/badge-googleplay.png` or `badge-appstore.svg`, never altered) when that store release is live, and keep the trademark line in the footer. Four Realms is Android only (no App Store button).
