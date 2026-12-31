const gallery = document.querySelector(".gallery");
const [previous, next] = document.querySelectorAll(".controls button");

function updateControls() {
  previous.disabled = gallery.scrollLeft < 1;
  next.disabled = gallery.scrollLeft + gallery.clientWidth >= gallery.scrollWidth - 1;
}

function move(direction) {
  const [first, second] = gallery.children;
  gallery.scrollBy({ left: direction * (second.offsetLeft - first.offsetLeft) });
}

previous.hidden = next.hidden = false;
previous.onclick = () => move(-1);
next.onclick = () => move(1);
gallery.addEventListener("scroll", updateControls);
new ResizeObserver(updateControls).observe(gallery);
updateControls();
