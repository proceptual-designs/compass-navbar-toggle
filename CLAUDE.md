# Compass Navbar Toggle

A minimal Manifest V3 Chrome extension. One toolbar button toggles the `hidden`
attribute on `#productNavBar` on compass.education pages, so a mispositioned
Compass learning-task window's close button (which the navbar can end up
covering) becomes reachable again. Ported from the bookmarklet at
https://gist.github.com/simonjtyler/704181b38ee5e3d3ce8e0e627fe02202.

## Files

- `manifest.json` — MV3 manifest.
- `background.js` — service worker. Registers a `declarativeContent` rule on
  install that greys out the toolbar icon everywhere except
  `compass.education` (and subdomains), then toggles the navbar on click.
- `icons/` — 16/48/128px PNGs, background made transparent from a
  user-supplied source image (not the AI-generated placeholder from earlier
  iterations).
- `scripts/build-dist.py` — packages `manifest.json` + `background.js` +
  `icons/` into `dist/<name>-<version>.zip`, named from the manifest's
  `name`/`version`. Run with `python scripts/build-dist.py` after any release
  change. Keeps docs and the script itself out of the upload.
- `PRIVACY.md` — the extension's privacy policy (collects nothing). Written
  for hosting at a public URL for the Chrome Web Store submission form.
- `STORE_LISTING.md` — reference notes for the Web Store Developer Dashboard
  submission: descriptions, category, per-permission justifications,
  privacy-practices answers, and a recommendation to publish as **Unlisted**
  rather than Public (this is a niche tool for one site, not meant for
  discovery).
- `blog-post-blogger.html` — the same "what/why/privacy" content as an
  announcement post, pre-scoped for pasting into Blogger's HTML view (classes
  prefixed `cnt-*`, no bare `body`/`*`/`:root` selectors so it won't leak into
  the blog's theme). Icon is inlined as base64. Published at
  https://proceptualdivide.blogspot.com/.

## Permissions (kept minimal deliberately)

- `activeTab` — access only to the tab the user clicked the icon on, only for
  that click. No standing access.
- `scripting` — lets the toggle script be injected.
- `declarativeContent` — used only to grey out/enable the icon based on tab
  URL; does not read page content. Chosen over `host_permissions` +
  `tabs`/URL-polling because it doesn't require a standing host grant or the
  install-time "read and change your data" warning.

If changing permissions, update the justifications in `STORE_LISTING.md` and
`PRIVACY.md` to match — the Web Store submission form requires them to agree.

## Conventions / decisions made in this project

- No content script / host_permissions: injection happens only via
  `activeTab` from a user-initiated click, kept deliberately narrow rather
  than granting standing access to compass.education.
- Distribution: recommended as **Unlisted** on the Chrome Web Store, or
  shared as the `dist/` zip for manual "Load unpacked" installs — see the
  distribution options discussion (Unlisted vs Private/Trusted testers vs
  enterprise force-install vs load-unpacked) captured in project history if
  this needs revisiting.
- Version bumps: update `manifest.json` `version`, then re-run
  `scripts/build-dist.py` to produce the correctly-named zip before
  re-submitting to the Web Store.
