# UKKV Wien

Static, trilingual association overview: Hungarian at the root, Austrian German at `de-at/`, English at `en/`. External destination language is described explicitly when no matching language version is available. The project is in formation: the public overview lists proposed officer roles, not registration, tax recognition or funding approval.

Rebuild after editing the copy or verified project links:

```sh
python3 build.py
python3 -m http.server 8113
```

The generated HTML is committed for static hosting. The intended canonical origin is `https://www.ukkv.at/`. The one-line `CNAME` records the intended GitHub Pages custom domain; the repository file alone does not establish DNS ownership, HTTPS availability or a live deployment. If the canonical domain changes, update `base` in `links.json` and the fallback in `build.py`, then regenerate the canonical, Open Graph and hreflang metadata. No analytics scripts, external fonts or private dossier records. See below for the separately gated contact form. The decorative vector artwork is local. No deployment workflow or DNS credentials are included.

## Topic artwork

The 15 reusable motif families under `assets/topic/` are visual source material, not repeated backgrounds. Each semantic block assigns a stable key with `topics.mark` in the page template. `topic_variants.py` combines the family with a key-derived composition; it rejects a reused key with a different family or duplicate SVG geometry. Corresponding HU/DE-AT/EN blocks share a key. Press keys are derived from the source URL, date and original headline; event keys use the published slug. Shared chrome intentionally stays consistent.

Run `python3 build.py` after adding a block or editing a motif. Commit the generated HTML and `assets/topic-variants.css`; the build adds its cache fingerprint to each document. The single compressed stylesheet contains the vector artwork; no request to a remote image service or runtime script is needed. Keep the contrast rules and check the new block at small and wide viewport sizes.

## Project chronology and press archive

The project dates distinguish founding, programme launch and public development. maMUT: [founder's biography](https://www.musicaltarsulat.at/tarsulat). VIPACH: [BMI photo club started in 2024](https://volksgruppen.orf.at/magyarok/stories/3332313/), [name adopted in 2026](https://www.vipach.at/bemutatkozas). Bécsi Szelet: [publisher's masthead](https://www.becsiszelet.at/). DÖR: [public repository](https://github.com/880rzz/DORAPP), created in 2026. Be Smart Kids Club: [published community programme timeline](https://www.banhalmi.art/community.html) and [contemporary reporting](https://rolunk.at/aktualis/a-fiataloknak-ma-mar-bizonyitek-kell-egy-becsi-kreativ-kozosseg-uj-generaciot-epit/). Art Without Borders Vienna remains planned. VIPACH for Business and VIPACH Form are planned digital market-entry initiatives of the founding team of UKKV Wien, an association in formation, supporting Hungarian businesses entering the Austrian market. The transfer of legal operation and data processing remains to be verified; do not infer association registration or common consent.

Maintain the editorial press index in `press.json` and regenerate the language pages with `python3 build.py`. Include verified name mentions, bylines and named photo credits from the three sources. Preserve original headlines and publication or issue dates; the short descriptions are editorial summaries. This index covers material located in publicly accessible online and print archives, not an assertion that all print issues or withdrawn articles were searchable.

Press cards distinguish editorial stories about the founders or their initiatives from third-party stories in which their contribution is only a photo or video. The existing `credit: true` field controls the separate community-documentation archive. It is not a claim that the association commissioned or owned the earlier work.

The full press archive is served at `/sajto/`, `/de-at/presse/` and `/en/press/`; the shortest route to the visual credits is each edition's `#documentation` anchor. Legacy home anchors now point to the respective archive entry cards. H1/H2 sizing follows the VIPACH editorial scale while retaining the UKKV system-font stack.

Project card previews are optimized local copies of the respective sites' advertised Open Graph artwork: maMUT, Bécsi Szelet (HU and DE), DÖR, Be Smart Kids Club (the school programme page) and VIPACH for Business. The VIPACH project uses the supplied VIPACH Community hero across all three editions. Art Without Borders Vienna uses newly typeset 1200 × 630 previews in HU, DE-AT and EN, based only on the concept-illustration asset, without private proposal copy or partner marks.

The full name, central email, project enquiry aliases and localized identity/privacy copy are kept in `public_trust.py`. Do not copy partner registration numbers onto UKKV pages. Once the UKKV ZVR number is officially issued, update the localized status and structured data together. The public notices are website-specific and do not assign legal responsibility for independent external registrations.

## Contact form release gate

The floating **News / Contact** panel is generated centrally. Its localized contact form and standalone routes (`/kapcsolat/`, `/de-at/kontakt/`, `/en/contact/`) are disabled unless `links.json` sets `"contact_enabled": true`. If the switch is absent or false, all three routes stay out of the generated site and no contact launcher or third-party verification scripts are included. The currently committed switch enables the form. The existing LinkedIn, WhatsApp and map items are unaffected.

Only flip the switch **after** a successful closed pilot has independently verified delivery of the message and automatic confirmation, and the correct Apps Script deployment is ready for public requests. With the switch enabled, set `endpoint` to that public Workspace deployment and `sitekey` to the corresponding public Turnstile key in `assets/ukkv-contact-config.js`, run `python3 build.py`, and verify the actual guest form before release. Never add private tokens, logs, personal data or the Turnstile secret to this repository. The form only requests third-party verification after the visitor starts it, and uses the existing Apps Script form POST contract. To roll back, remove or disable the switch and rebuild. The generator removes its own standalone contact files and leaves unrelated pages untouched.
