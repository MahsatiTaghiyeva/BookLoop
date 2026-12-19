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

  function prepareSlide(index) {
    const slide = slides[(index + slides.length) % slides.length];
    return Promise.allSettled([...slide.querySelectorAll("img")].map(async image => {
      image.loading = "eager";
      try {
        await image.decode();
      } catch {
        const fallback = image.dataset.fallback;
        if (fallback && image.getAttribute("src") !== fallback) image.src = fallback;
        if (fallback) await image.decode();
      }
    }));
  }

  function prepareNeighbors() {
    if (slides.length < 2) return;
    prepareSlide(active + 1);
    if (slides.length > 2) prepareSlide(active - 1);
  }

  async function show(index, direction = 1) {
    if (animating || slides.length < 2) return;

    const target = (index + slides.length) % slides.length;
    if (target === active) return;

    animating = true;
    await prepareSlide(target);

    const outgoing = slides[active];
    const incoming = slides[target];
    active = target;
    updateDots();

    outgoing.inert = true;
    incoming.inert = false;
    incoming.hidden = false;
    incoming.classList.add("is-active");

    const finish = () => {
      outgoing.hidden = true;
      outgoing.classList.remove("is-active");
      animating = false;
      prepareNeighbors();
    };
    if (reducedMotion.matches) {
      finish();
      return;
    }

    const distance = direction * 100;
    const timing = { duration: 700, fill: "forwards", easing: "cubic-bezier(.25, .8, .25, 1)" };
    const animations = [
      outgoing.animate([{ transform: "translateX(0)" }, { transform: `translateX(${-distance}%)` }], timing),
      incoming.animate([{ transform: `translateX(${distance}%)` }, { transform: "translateX(0)" }], timing),
    ];
    Promise.allSettled(animations.map(animation => animation.finished)).then(() => {
      finish();
      animations.forEach(animation => animation.cancel());
    });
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
    slide.inert = i !== 0;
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
  prepareNeighbors();
}
