const homeCarousel = document.getElementById("home-book-carousel");

if (homeCarousel) {
  const featuredSlides = [...homeCarousel.querySelectorAll(".home-carousel-slide")];
  const dots = [...homeCarousel.querySelectorAll("[data-slide-index]")];
  const play = homeCarousel.querySelector(".home-carousel-play");
  const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let active = 0;
  let paused = motion.matches;
  let timer;

  function show(index) {
    active = (index + featuredSlides.length) % featuredSlides.length;
    featuredSlides.forEach((slide, position) => {
      slide.hidden = position !== active;
    });
    dots.forEach((dot, position) => {
      if (position === active) dot.setAttribute("aria-current", "true");
      else dot.removeAttribute("aria-current");
    });
  }

  function restart() {
    clearInterval(timer);
    play.setAttribute("aria-label", paused ? "Start automatic rotation" : "Pause automatic rotation");
    play.firstElementChild.textContent = paused ? "play_arrow" : "pause";
    if (!paused && !homeCarousel.matches(":hover, :focus-within") && !document.hidden) {
      timer = setInterval(() => show(active + 1), 5500);
    }
  }

  homeCarousel.querySelector(".home-carousel-prev").addEventListener("click", () => show(active - 1));
  homeCarousel.querySelector(".home-carousel-next").addEventListener("click", () => show(active + 1));
  dots.forEach(dot => dot.addEventListener("click", () => show(Number(dot.dataset.slideIndex))));
  play.addEventListener("click", () => {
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
