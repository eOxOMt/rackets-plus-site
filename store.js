const appStoreURL = "";
if (appStoreURL) {
  const button = document.querySelector(".store");
  button.href = appStoreURL;
  button.removeAttribute("aria-disabled");
  button.textContent = "App Store ↗";
}
