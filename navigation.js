const navigation = document.querySelector("nav");
const menu = navigation.querySelector("dialog");
const toggle = navigation.querySelector(".menu-toggle");
const links = navigation.querySelector(".nav-links");
const languages = navigation.querySelector("details");
const mobile = matchMedia("(max-width: 600px)");

function layoutNavigation() {
  menu.close();
  toggle.hidden = !mobile.matches;
  if (mobile.matches) menu.append(links);
  else navigation.insertBefore(links, languages);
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
