(() => {
  const STORAGE_KEY = "bookloop-theme";
  const validThemes = ["light", "dark", "system"];
  const media = window.matchMedia("(prefers-color-scheme: dark)");

  function getPreference() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      return validThemes.includes(saved) ? saved : "system";
    } catch {
      return "system";
    }
  }

  let preference = getPreference();

  function applyTheme() {
    const effectiveTheme =
      preference === "system"
        ? (media.matches ? "dark" : "light")
        : preference;

    document.documentElement.dataset.theme = effectiveTheme;
    document.documentElement.dataset.themePreference = preference;
    document.documentElement.style.colorScheme = effectiveTheme;

    return effectiveTheme;
  }

  // Apply the saved preference before the page is rendered.
  applyTheme();

  function createThemeControl() {
    if (document.querySelector(".bookloop-theme-widget")) return;

    const widget = document.createElement("div");
    widget.className = "bookloop-theme-widget";

    widget.innerHTML = `
      <div class="bookloop-theme-menu" id="bookloop-theme-menu"
           role="group" aria-label="Choose appearance" hidden>
        <p class="bookloop-theme-title">Appearance</p>
        <button type="button" data-theme-choice="light">
          <span aria-hidden="true">☀</span><span>Light</span>
        </button>
        <button type="button" data-theme-choice="dark">
          <span aria-hidden="true">☾</span><span>Dark</span>
        </button>
        <button type="button" data-theme-choice="system">
          <span aria-hidden="true">◐</span><span>System</span>
        </button>
      </div>
      <button class="bookloop-theme-trigger" type="button"
              aria-label="Appearance settings"
              aria-expanded="false"
              aria-controls="bookloop-theme-menu"
              title="Appearance settings">
        <span class="bookloop-theme-trigger-icon" aria-hidden="true">◐</span>
      </button>
    `;

    document.body.appendChild(widget);

    const trigger = widget.querySelector(".bookloop-theme-trigger");
    const menu = widget.querySelector(".bookloop-theme-menu");
    const icon = widget.querySelector(".bookloop-theme-trigger-icon");
    const choices = [...widget.querySelectorAll("[data-theme-choice]")];

    function updateControl() {
      const effective = applyTheme();

      icon.textContent =
        effective === "dark" ? "☾" :
        preference === "system" ? "◐" : "☀";

      choices.forEach((button) => {
        button.setAttribute(
          "aria-pressed",
          String(button.dataset.themeChoice === preference)
        );
      });
    }

    function closeMenu() {
      menu.hidden = true;
      trigger.setAttribute("aria-expanded", "false");
    }

    trigger.addEventListener("click", () => {
      const isOpen = !menu.hidden;
      menu.hidden = isOpen;
      trigger.setAttribute("aria-expanded", String(!isOpen));
    });

    choices.forEach((button) => {
      button.addEventListener("click", () => {
        preference = button.dataset.themeChoice;

        try {
          localStorage.setItem(STORAGE_KEY, preference);
        } catch {
          // The current page can still use the selected theme.
        }

        updateControl();
        closeMenu();
      });
    });

    document.addEventListener("click", (event) => {
      if (!widget.contains(event.target)) closeMenu();
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        closeMenu();
        trigger.focus();
      }
    });

    updateControl();
  }

  media.addEventListener?.("change", () => {
    if (preference === "system") applyTheme();
    const trigger = document.querySelector(".bookloop-theme-trigger");
    if (trigger) {
      const icon = trigger.querySelector(".bookloop-theme-trigger-icon");
      icon.textContent = media.matches ? "☾" : "◐";
    }
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", createThemeControl);
  } else {
    createThemeControl();
  }
})();
