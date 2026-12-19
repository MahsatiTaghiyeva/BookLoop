const homeCarousel = document.getElementById("home-book-carousel");

if (homeCarousel) {
  const featuredSlides = [...homeCarousel.querySelectorAll(".home-carousel-slide")];
  const dots = [...homeCarousel.querySelectorAll("[data-slide-index]")];
  const previous = homeCarousel.querySelector(".home-carousel-prev");
  const next = homeCarousel.querySelector(".home-carousel-next");
  const play = homeCarousel.querySelector(".home-carousel-play");
  const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let active = 0;
  let paused = motion.matches;
  let timer;
  let transitionTimer;
  let transitioning = false;

  function updateDots() {
    dots.forEach((dot, position) => {
      if (position === active) dot.setAttribute("aria-current", "true");
      else dot.removeAttribute("aria-current");
    });
  }

  function finishTransition(outgoing, finish) {
    outgoing.removeEventListener("transitionend", finish);
    outgoing.hidden = true;
    outgoing.classList.remove("is-leaving-next", "is-leaving-previous");
    transitioning = false;
    clearTimeout(transitionTimer);
  }

  function show(index) {
    if (transitioning || featuredSlides.length < 2) return;
    const target = (index + featuredSlides.length) % featuredSlides.length;
    if (target === active) return;

    const outgoing = featuredSlides[active];
    const incoming = featuredSlides[target];
    const direction = target > active ? "next" : "previous";
    transitioning = true;

    incoming.hidden = false;
    incoming.classList.remove(
      "is-active", "is-entering-next", "is-entering-previous",
      "is-leaving-next", "is-leaving-previous"
    );
    incoming.classList.add(direction === "next" ? "is-entering-next" : "is-entering-previous");

    // Force the initial off-screen position to be painted before moving the slide.
    void incoming.offsetWidth;

    const finish = event => {
      if (event && event.propertyName !== "transform") return;
      finishTransition(outgoing, finish);
    };

    outgoing.addEventListener("transitionend", finish);
    requestAnimationFrame(() => {
      outgoing.classList.remove("is-active");
      outgoing.classList.add(direction === "next" ? "is-leaving-next" : "is-leaving-previous");
      incoming.classList.remove("is-entering-next", "is-entering-previous");
      incoming.classList.add("is-active");
    });

    active = target;
    updateDots();
    transitionTimer = window.setTimeout(() => {
      if (transitioning) finishTransition(outgoing, finish);
    }, motion.matches ? 0 : 760);
  }

  function restart() {
    clearInterval(timer);
    if (!play) return;
    paused = paused || motion.matches;
    play.setAttribute("aria-label", paused ? "Start automatic rotation" : "Pause automatic rotation");
    if (play.firstElementChild) {
      play.firstElementChild.textContent = paused ? "play_arrow" : "pause";
    }
    if (!paused && !homeCarousel.matches(":hover, :focus-within") && !document.hidden) {
      timer = setInterval(() => show(active + 1), 5000);
    }
  }

  featuredSlides.forEach((slide, position) => {
    slide.hidden = position !== 0;
    slide.classList.toggle("is-active", position === 0);
  });

  previous?.addEventListener("click", () => show(active - 1));
  next?.addEventListener("click", () => show(active + 1));
  dots.forEach(dot => dot.addEventListener("click", () => show(Number(dot.dataset.slideIndex))));
  play?.addEventListener("click", () => {
    paused = !paused;
    restart();
  });
  motion.addEventListener("change", event => {
    paused = event.matches;
    restart();
  });
  ["mouseenter", "mouseleave", "focusin", "focusout"].forEach(eventName => {
    homeCarousel.addEventListener(eventName, () => setTimeout(restart, 0));
  });
  document.addEventListener("visibilitychange", restart);
  restart();
}
