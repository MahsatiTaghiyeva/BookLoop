const homeSearch = document.getElementById("home-search");

if (homeSearch) {
  const input = homeSearch.elements.q;
  const panel = document.getElementById("home-search-suggestions");
  const list = panel.querySelector("ul");
  const message = panel.querySelector("p");
  const status = document.getElementById("home-search-status");
  let timer;
  let pending;

  function close() {
    clearTimeout(timer);
    pending?.abort();
    panel.hidden = true;
    status.textContent = "";
  }

  function showMessage(text) {
    list.replaceChildren();
    message.textContent = text;
    status.textContent = text;
    panel.hidden = false;
  }

  function showBooks(books) {
    const results = books.map(book => {
      const item = document.createElement("li");
      const link = document.createElement("a");
      const title = document.createElement("strong");
      const author = document.createElement("span");

      link.href = book.url;
      title.textContent = book.title;
      author.textContent = book.author;
      link.append(title, author);
      item.append(link);
      return item;
    });

    list.replaceChildren(...results);
    message.textContent = "";
    status.textContent = `${books.length} suggestions available. Press Down Arrow to browse.`;
    panel.hidden = false;
  }

  async function search(query) {
    const request = new AbortController();
    pending = request;
    const url = new URL(homeSearch.dataset.suggestionsUrl, window.location.href);
    url.searchParams.set("q", query);
    showMessage("Searching…");

    try {
      const response = await fetch(url, { signal: request.signal });
      if (!response.ok) throw new Error("Book suggestions unavailable.");
      const { books } = await response.json();
      if (request.signal.aborted) return;

      if (books.length) showBooks(books);
      else showMessage("No matching books. Press Enter to open the catalogue search.");
    } catch {
      if (!request.signal.aborted) {
        showMessage("Suggestions unavailable. Press Enter to search the catalogue.");
      }
    } finally {
      if (pending === request) pending = undefined;
    }
  }

  function scheduleSearch() {
    close();
    const query = input.value.trim();
    if (query.length >= 2) timer = setTimeout(() => search(query), 220);
  }

  input.addEventListener("input", event => {
    if (!event.isComposing) scheduleSearch();
  });
  input.addEventListener("compositionend", scheduleSearch);
  input.addEventListener("focus", () => {
    if (panel.hidden) scheduleSearch();
  });

  homeSearch.addEventListener("focusout", event => {
    if (!homeSearch.contains(event.relatedTarget)) close();
  });
  document.addEventListener("pointerdown", event => {
    if (!homeSearch.contains(event.target)) close();
  });

  homeSearch.addEventListener("keydown", event => {
    if (event.key === "Escape" && !panel.hidden) {
      event.preventDefault();
      if (document.activeElement !== input) input.focus();
      close();
    } else if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      if (panel.hidden) return;
      const links = [...list.querySelectorAll("a")];
      if (!links.length) return;

      const current = links.indexOf(document.activeElement);
      const next = event.key === "ArrowDown" ? current + 1 : current - 1;
      if (current < 0 && event.key === "ArrowUp") return;
      event.preventDefault();
      (next < 0 ? input : links[Math.min(next, links.length - 1)]).focus();
    }
  });
}
