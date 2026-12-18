# AGENTS.md

Notes for anyone (people or coding agents) changing this repository: how the extension works, why
it is built the way it is, and how to build, test and release it. User-facing documentation is in
[README.md](README.md).

## What it is

A Manifest V3 browser extension for Chrome (121+) and Firefox (140+, Android 142+). One toolbar
button toggles the `hidden` attribute on `#productNavBar` on compass.education pages, so a
mispositioned Compass learning-task window's close button (which the navbar can end up covering)
becomes reachable again. Ported from the bookmarklet at
https://gist.github.com/simonjtyler/704181b38ee5e3d3ce8e0e627fe02202.

## Layout

```
extension/            everything that ships; this folder is the extension and the zip's contents
  manifest.json       one manifest for both browsers
  background.js       service worker (Chrome) / background script (Firefox): all the logic
  icons/              16, 48, 128 px, from a user-supplied source image
PRIVACY.md            privacy policy; a public copy is linked from the store listings
LICENSE               MIT
package.json          dev tooling only: web-ext; the extension has no build step
dist/                 build output (git-ignored)
```

The shipped files must stay in `extension/`. Chrome's "Load unpacked" refuses any folder that
contains a file or folder name starting with `_`, and `node_modules` has many, so the extension
cannot live at the repository root next to the tooling.

## How it works

- On install, `background.js` registers a `declarativeContent` rule that greys out the toolbar
  icon everywhere except `https://compass.education` and its subdomains (any depth).
- On click, it checks the tab's URL against `^https://([a-z0-9-]+\.)*compass\.education/` (the
  same hosts as the rule) and injects `toggleNavbar()` with `chrome.scripting.executeScript`.
  `toggleNavbar()` flips the `hidden` attribute on `#productNavBar`, or logs a warning if the
  element is missing.

### Permissions (kept minimal deliberately)

- `activeTab`: access only to the tab the user clicked the icon on, only for that click.
- `scripting`: lets the toggle function be injected.
- `declarativeContent`: only greys out or enables the icon by URL; the browser does the
  matching, and the extension never sees page content or which sites are visited. Chosen over
  `host_permissions` + `tabs` because those need a standing host grant and the install-time
  "read and change your data" warning.

No content scripts and no `host_permissions`: injection happens only through `activeTab` from a
user's click. If permissions change, update `PRIVACY.md` (and its hosted copy) to match; the
store submission forms expect the policy and the permission justifications to agree.

### Chrome and Firefox

- `background` lists both `service_worker` (Chrome) and `scripts` (Firefox). Each browser uses
  its own key and ignores the other; Chrome does so from version 121, hence
  `minimum_chrome_version`. Chrome still shows a warning on `chrome://extensions`
  ("'background.scripts' requires manifest version of 2 or lower"); it is expected and harmless,
  and accepting it is the price of one manifest for both browsers.
- `browser_specific_settings.gecko` holds the add-on ID, `strict_min_version` 140 (the first
  desktop version that reads `data_collection_permissions`; `gecko_android` sets 142, the Android
  equivalent) and `data_collection_permissions: none`, which addons.mozilla.org requires for new
  add-ons. Chrome ignores the key.
- Firefox has no `declarativeContent`. `background.js` skips the icon greying there, so the icon
  stays enabled on every site; the click-time URL check keeps the toggle limited to Compass.

## Rules for changes

- **One codebase, one manifest, both browsers.** Use only APIs both support (`chrome.*` works in
  Firefox), or feature-detect as `background.js` does for `declarativeContent`.
- **The Firefox add-on ID `compass-navbar-toggle@proceptual.dev` must never change** once
  submitted: it identifies the add-on on addons.mozilla.org.
- Keep the click-time URL check and the `declarativeContent` rule matching the same hosts.
- No new permissions without a strong reason, and update `PRIVACY.md` when they change.

## Build

```
npm install        # once
npm run lint       # Mozilla's add-on linter (web-ext lint) on extension/
npm run build      # lint, then dist/compass_navbar_toggle-<version>.zip
```

The lint has 7 expected warnings, all from supporting Chrome and Firefox with one manifest:

- `MANIFEST_PERMISSIONS` for `declarativeContent`, and 5 `UNSUPPORTED_API` for its calls
  (Firefox doesn't have it; the code checks first).
- `BACKGROUND_SERVICE_WORKER_IGNORED` (Firefox uses `background.scripts` instead).

Any other warning is new and worth a look. The zip contains exactly the files in `extension/` and
is uploaded unchanged to both the Chrome Web Store and addons.mozilla.org.

## Test

There is no automated test. Compass needs a school login, the extension acts only on a toolbar
click, and the URL check rejects any local test page, so a scripted browser test would need
stored credentials or faked hostnames. Check by hand before each release:

1. **Chrome:** `chrome://extensions` → Developer mode → **Load unpacked** → `extension/`. The
   icon is greyed out on other sites and enabled on a Compass page; each click hides or shows
   the navbar. The `background.scripts` warning is expected (see above); anything else on the
   extension's Errors page is not.
2. **Firefox:** `about:debugging#/runtime/this-firefox` → **Load Temporary Add-on…** →
   `extension/manifest.json`. The icon is enabled everywhere but only acts on Compass; each click
   on Compass hides or shows the navbar. A warning about the `declarativeContent` permission is
   expected.
3. `npm run lint` shows only the 7 known warnings.

## Release

1. Bump `version` in `extension/manifest.json`. Both stores reject a version they have already
   received. Keep `package.json`'s version in step.
2. `npm run build`, then the manual checks above.
3. Upload `dist/compass_navbar_toggle-<version>.zip` to the Chrome Web Store (published as
   **Unlisted**: a niche tool for one site, not meant for discovery) and to addons.mozilla.org.
   The extension has no build step, so the zip is also the source if AMO asks for it.
4. If `PRIVACY.md` changed, update its hosted copy.
5. Commit and tag the release (`v<version>`).
