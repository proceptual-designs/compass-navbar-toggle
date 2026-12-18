chrome.runtime.onInstalled.addListener(() => {
  // Firefox has no declarativeContent. There the icon stays enabled
  // everywhere, and the URL check in onClicked limits it to Compass.
  if (!chrome.declarativeContent) return;

  chrome.action.disable();
  chrome.declarativeContent.onPageChanged.removeRules(undefined, () => {
    chrome.declarativeContent.onPageChanged.addRules([
      {
        conditions: [
          new chrome.declarativeContent.PageStateMatcher({
            pageUrl: { hostEquals: "compass.education", schemes: ["https"] }
          }),
          new chrome.declarativeContent.PageStateMatcher({
            pageUrl: { hostSuffix: ".compass.education", schemes: ["https"] }
          })
        ],
        actions: [new chrome.declarativeContent.ShowAction()]
      }
    ]);
  });
});

chrome.action.onClicked.addListener((tab) => {
  if (!tab.id) return;

  const url = tab.url || "";
  if (!/^https:\/\/([a-z0-9-]+\.)*compass\.education\//i.test(url)) {
    console.warn("Compass Navbar Toggle: only works on https://*.compass.education/ domains.");
    return;
  }

  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: toggleNavbar
  });
});

// See original bookmarklet version at 
// https://gist.github.com/simonjtyler/704181b38ee5e3d3ce8e0e627fe02202"
function toggleNavbar() {
  const nav = document.getElementById("productNavBar");
  if (!nav) {
    console.warn("Compass Navbar Toggle: #productNavBar not found on this page.");
    return;
  }
  if (nav.getAttribute("hidden") != null) {
    nav.removeAttribute("hidden");
  } else {
    nav.setAttribute("hidden", true);
  }
}
