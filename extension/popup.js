// Show tab switch count in popup
chrome.storage.local.get(["tabSwitchCount"], (result) => {
  document.getElementById("count").innerText = result.tabSwitchCount || 0;
});