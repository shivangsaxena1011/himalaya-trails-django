document.addEventListener("DOMContentLoaded", function () {
  const navToggle = document.querySelector("[data-nav-toggle]");
  const navMenu = document.querySelector("[data-nav-menu]");

  if (navToggle && navMenu) {
    navToggle.addEventListener("click", function () {
      const expanded = navToggle.getAttribute("aria-expanded") === "true";
      navToggle.setAttribute("aria-expanded", String(!expanded));
      navMenu.classList.toggle("hidden");
    });
  }

  const accordionButtons = document.querySelectorAll("[data-accordion-trigger]");
  accordionButtons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      const panelId = btn.getAttribute("aria-controls");
      const panel = panelId ? document.getElementById(panelId) : null;
      const icon = btn.querySelector("[data-accordion-icon]");
      if (!panel) return;

      const isOpen = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!isOpen));
      panel.classList.toggle("hidden", isOpen);
      if (icon) {
        icon.classList.toggle("rotate-180", !isOpen);
      }
    });
  });

  const mainImage = document.querySelector("[data-gallery-main]");
  const mainCaption = document.querySelector("[data-gallery-caption]");
  const thumbs = document.querySelectorAll("[data-gallery-thumb]");

  if (mainImage && thumbs.length) {
    thumbs.forEach(function (thumb) {
      thumb.addEventListener("click", function () {
        const src = thumb.getAttribute("data-src");
        const caption = thumb.getAttribute("data-caption") || "";
        if (src) {
          mainImage.setAttribute("src", src);
          mainImage.setAttribute("alt", caption);
        }
        if (mainCaption) {
          mainCaption.textContent = caption;
        }
        thumbs.forEach(function (item) {
          item.classList.remove("ring-2", "ring-accent");
        });
        thumb.classList.add("ring-2", "ring-accent");
      });
    });
  }
});
