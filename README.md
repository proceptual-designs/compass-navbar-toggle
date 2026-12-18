# Compass Navbar Toggle

A browser extension for Chrome and Firefox that hides or shows the Compass navigation bar with one
click. Sometimes a Compass learning-task window opens in the wrong place and its close button ends
up behind the navbar; hide the navbar, close the window, and show the navbar again.

Not affiliated with or endorsed by Compass Education.

## Install

### Chrome, Edge or another Chromium browser (version 121 or later)

1. Put this repository's `extension` folder somewhere it can stay (the browser loads it from that
   folder each time).
2. Open `chrome://extensions`, switch on **Developer mode** (top right), click **Load unpacked**
   and choose the `extension` folder (the one that contains `manifest.json`).

### Firefox (version 140 or later)

Open `about:debugging#/runtime/this-firefox`, click **Load Temporary Add-on…** and choose
`manifest.json` in the `extension` folder.

A temporary add-on is removed when Firefox closes. To keep it installed, it has to be signed by
Mozilla (addons.mozilla.org).

## Use

On any `compass.education` page, click the extension's toolbar icon to hide the navbar; click it
again to show it. In Chrome the icon is greyed out on other sites. In Firefox it stays enabled,
but does nothing outside Compass.

## Privacy

The extension collects no data. It acts only on the tab you click its icon in, only at that
moment. See [PRIVACY.md](PRIVACY.md).

## Development

Needs Node.js; run `npm install` once.

| Command         | What it does |
| --------------- | ------------ |
| `npm run lint`  | Checks the extension with Mozilla's add-on linter. |
| `npm run build` | Lints, then makes the store zip in `dist/`. The same zip suits the Chrome Web Store and addons.mozilla.org; it holds only the files in `extension`. |

Bump `version` in `extension/manifest.json` before each store upload. See [AGENTS.md](AGENTS.md)
for how the extension works and the rules for changing it.

## Licence

[MIT](LICENSE).
