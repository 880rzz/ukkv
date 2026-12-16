# UKKV Wien

Static, trilingual association overview: Hungarian at the root, Austrian German at `de-at/`, English at `en/`. External destination language is described explicitly when no matching language version is available. The project is in formation: the public overview lists proposed officer roles, not registration, tax recognition or funding approval.

Rebuild after editing the copy or verified project links:

```sh
python3 build.py
python3 -m http.server 8113
```

The generated HTML is committed for static hosting. The intended canonical origin is `https://ukkv.vipach.at/`. The one-line `CNAME` records the intended GitHub Pages custom domain; the repository file alone does not establish DNS ownership, HTTPS availability or a live deployment. If the canonical domain changes, update `base` in `links.json` and the fallback in `build.py`, then regenerate the canonical, Open Graph and hreflang metadata. No runtime scripts, tracking, cookies, external fonts, form submissions, addresses or private dossier records. The decorative vector artwork is local. No deployment workflow or DNS credentials are included.
