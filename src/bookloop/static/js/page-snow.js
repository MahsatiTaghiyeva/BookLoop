(() => {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  if (reducedMotion.matches) return;

  let navigating = false;

  function showSnow() {
    if (document.querySelector(".bookloop-snow-transition")) return;
    const overlay = document.createElement("div");
    overlay.className = "bookloop-snow-transition";
    overlay.setAttribute("aria-hidden", "true");

    const count = window.innerWidth < 600 ? 22 : 36;
    const crystals = ["❄", "❅", "❆"];
    for (let i = 0; i < count; i += 1) {
      const flake = document.createElement("span");
      flake.className = "bookloop-snowflake";
      flake.textContent = crystals[i % crystals.length];
      flake.style.left = `${Math.random() * 100}%`;
      flake.style.fontSize = `${22 + Math.random() * 18}px`;
      flake.style.opacity = `${0.65 + Math.random() * 0.3}`;
      flake.style.setProperty("--snow-duration", `${650 + Math.random() * 700}ms`);
      flake.style.setProperty("--snow-drift", `${-45 + Math.random() * 90}px`);
      flake.style.animationDelay = `${Math.random() * 160}ms`;
      overlay.appendChild(flake);
    }
    document.body.appendChild(overlay);
    requestAnimationFrame(() => overlay.classList.add("is-visible"));
  }

  document.addEventListener("click", event => {
    const link = event.target.closest("a[href]");
    if (!link || event.defaultPrevented || event.button !== 0) return;
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (link.target && link.target !== "_self") return;
    if (link.hasAttribute("download")) return;

    let destination;
    try {
      destination = new URL(link.href, window.location.href);
    } catch (_) {
      return;
    }
    if (destination.origin !== window.location.origin) return;
    if (destination.pathname === window.location.pathname &&
        destination.search === window.location.search &&
        destination.hash) return;
    if (link.getAttribute("href").startsWith("#")) return;

    event.preventDefault();
    if (navigating) return;
    navigating = true;
    showSnow();
    window.setTimeout(() => window.location.assign(destination.href), 780);
  });

  // GET forms (search/filter/pagination) also navigate between pages.
  // POST forms are left untouched so login, cart, favourites and listing actions keep working.
  document.addEventListener("submit", event => {
    const form = event.target;
    if (!(form instanceof HTMLFormElement)) return;
    if ((form.method || "get").toLowerCase() !== "get") {
      // Show the effect without delaying or cancelling the original POST action.
      showSnow();
      return;
    }
    if (form.target && form.target !== "_self") return;
    showSnow();
  });
})();
