// Set this to the published Rackets+ product URL at launch.
const appStoreURL = "";
if (appStoreURL) {
  const button = document.querySelector(".store");
  button.href = appStoreURL;
  button.removeAttribute("aria-disabled");
  button.textContent = "App Store ↗";
}
