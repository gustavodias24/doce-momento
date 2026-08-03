const menu = document.querySelector(".mobile-menu");

if (menu) {
  menu.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => menu.removeAttribute("open"));
  });

  document.addEventListener("click", (event) => {
    if (menu.hasAttribute("open") && !menu.contains(event.target)) {
      menu.removeAttribute("open");
    }
  });
}

const header = document.querySelector(".site-header");
if (header) {
  const updateHeader = () => header.classList.toggle("is-scrolled", window.scrollY > 12);
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}
