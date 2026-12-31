const tour = document.querySelector(".tour");
const slides = [...tour.children];
const dots = document.querySelector(".steps");
let current = 0;

function show(index) {
  tour.scrollTo({ left: index * tour.clientWidth });
}

const steps = slides.map((slide, index) => {
  const button = document.createElement("button");
  const label = slide.querySelector("h1, h2").innerText.replace(/\s+/g, " ");
  button.title = label;
  button.setAttribute("aria-label", label);
  button.onclick = () => show(index);
  dots.append(button);
  return button;
});

function update() {
  current = Math.round(tour.scrollLeft / tour.clientWidth);
  steps.forEach((button, i) => {
    button.setAttribute("aria-current", String(i === current));
    slides[i].inert = i !== current;
  });
}

document.addEventListener("keydown", event => {
  if (event.altKey || event.ctrlKey || event.metaKey || document.querySelector("details[open]")) return;
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  event.preventDefault();
  show(current + (event.key === "ArrowLeft" ? -1 : 1));
});
tour.addEventListener("scroll", update);
new ResizeObserver(update).observe(tour);
update();
