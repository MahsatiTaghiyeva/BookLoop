const carousel = document.getElementById("home-book-carousel");

if (carousel) {
  const slides = [...carousel.querySelectorAll(".home-carousel-slide")];
  const dots = [...carousel.querySelectorAll("[data-slide-index]")];
  const prev = carousel.querySelector(".home-carousel-prev");
  const next = carousel.querySelector(".home-carousel-next");
  const play = carousel.querySelector(".home-carousel-play");

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  let active = 0;
  let paused = reducedMotion.matches;
  let animating = false;
  let timer;

  function updateDots() {
    dots.forEach((dot, i) => {
      if (i === active) dot.setAttribute("aria-current", "true");
      else dot.removeAttribute("aria-current");
    });
  }

  function show(index, direction = 1) {
    if (animating || slides.length < 2) return;

    const target = (index + slides.length) % slides.length;
    if (target === active) return;

    animating = true;

    const outgoing = slides[active];
    const incoming = slides[target];

    incoming.classList.remove(
      "is-active", "is-entering-next", "is-entering-previous",
      "is-leaving-next", "is-leaving-previous"
    );

    incoming.classList.add(
      direction === 1 ? "is-entering-next" : "is-entering-previous"
    );

    incoming.hidden = false;
    void incoming.offsetWidth;

    requestAnimationFrame(() => {
      outgoing.classList.remove("is-active");
      outgoing.classList.add(
        direction === 1 ? "is-leaving-next" : "is-leaving-previous"
      );

      incoming.classList.remove("is-entering-next", "is-entering-previous");
      incoming.classList.add("is-active");

      window.setTimeout(() => {
        outgoing.hidden = true;
        outgoing.classList.remove("is-leaving-next", "is-leaving-previous");
        animating = false;
      }, reducedMotion.matches ? 0 : 750);
    });

    active = target;
    updateDots();
  }

  function restart() {
    clearInterval(timer);

    if (play) {
      play.setAttribute(
        "aria-label",
        paused ? "Start automatic rotation" : "Pause automatic rotation"
      );

      const icon = play.querySelector("span");
      if (icon) icon.textContent = paused ? "play_arrow" : "pause";
    }

    if (!paused && !document.hidden && slides.length > 1) {
      timer = setInterval(() => show(active + 1, 1), 4000);
    }
  }

  slides.forEach((slide, i) => {
    slide.hidden = i !== 0;
    slide.classList.toggle("is-active", i === 0);
  });

  next?.addEventListener("click", () => {
    show(active + 1, 1);
    restart();
  });

  prev?.addEventListener("click", () => {
    show(active - 1, -1);
    restart();
  });

  dots.forEach(dot => {
    dot.addEventListener("click", () => {
      show(Number(dot.dataset.slideIndex), 1);
      restart();
    });
  });

  play?.addEventListener("click", () => {
    paused = !paused;
    restart();
  });

  document.addEventListener("visibilitychange", restart);

  updateDots();
  restart();
}
