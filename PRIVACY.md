# Privacy Policy — Compass Navbar Toggle

**Last updated: 2026-12-18**

Compass Navbar Toggle does not collect, store, transmit, or share any user data, browsing activity, or personal information.

## What the extension does

When you click the extension's toolbar icon, it checks that the tab's address is on `compass.education` and, if so, runs a single local script that toggles the `hidden` attribute on one page element (`#productNavBar`). The address is checked only at that moment and is not stored. Nothing is read from the page beyond checking that this element exists, and nothing leaves your browser.

## Permissions

- **activeTab** — lets the extension act on the tab you clicked the icon on, only for that one click. It does not grant standing access to any tab.
- **scripting** — lets the extension inject the toggle script described above into the active tab.
- **declarativeContent** (Chrome, Edge and other Chromium browsers) — lets the browser grey out the toolbar icon on sites other than `compass.education`. The browser does the address matching itself; the extension is not told which sites you visit and does not read page content. Browsers without this feature, such as Firefox, ignore it and leave the icon enabled everywhere.

The extension has no background network requests, no analytics, no remote code, and no third-party services.

## Contact

Questions about this policy can be sent to simonjtyler@gmail.com.
