const siteNav = document.querySelector("nav");
const menu = siteNav.querySelector("dialog");
const toggle = siteNav.querySelector(".menu-toggle");
const links = siteNav.querySelector(".nav-links");
const languages = siteNav.querySelector("details");
const mobile = matchMedia("(max-width: 760px)");

function layoutNavigation() {
  menu.close();
  toggle.hidden = !mobile.matches;
  if (mobile.matches) menu.append(links);
  else siteNav.insertBefore(links, languages);
}

toggle.addEventListener("click", () => {
  languages.open = false;
  menu.showModal();
});
menu.querySelector("button").addEventListener("click", () => menu.close());
menu.addEventListener("click", event => {
  if (event.clientX < menu.getBoundingClientRect().left) menu.close();
});
mobile.addEventListener("change", layoutNavigation);
layoutNavigation();
