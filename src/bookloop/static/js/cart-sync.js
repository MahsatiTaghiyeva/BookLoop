const cartAddLabel = document.getElementById("cart-add-label");

if (cartAddLabel) {
  const forms = [...document.querySelectorAll("[data-cart-listing-id]")];
  const counters = document.querySelectorAll("[data-cart-count]");
  const pending = new Set();
  let additions = Promise.resolve();
  let refreshRequest;

  function applyState({ cart_ids: listingIds, cart_count: count }) {
    const addedIds = new Set(listingIds.map(String));
    counters.forEach(counter => { counter.textContent = count; });

    forms.forEach(form => {
      const button = form.querySelector("button");
      const id = form.dataset.cartListingId;
      const isAdded = addedIds.has(id);
      if (isAdded !== (button.dataset.added === "true")) {
        if (isAdded) {
          button.textContent = "Added to Cart";
          button.dataset.added = "true";
        } else {
          button.replaceChildren(cartAddLabel.content.cloneNode(true));
          delete button.dataset.added;
        }
      }
      button.disabled = isAdded || pending.has(id);
    });
  }

  async function refreshCart() {
    if (pending.size || (!forms.length && !counters.length)) return;
    refreshRequest?.abort();
    const request = new AbortController();
    refreshRequest = request;
    try {
      const response = await fetch(cartAddLabel.dataset.stateUrl, {
        cache: "no-store",
        signal: request.signal,
      });
      if (!response.ok || response.redirected) return;
      const state = await response.json();
      if (!request.signal.aborted && !pending.size) applyState(state);
    } catch {
      // Keep the server-rendered state when a background check fails.
    }
  }

  forms.forEach(form => form.addEventListener("submit", event => {
    event.preventDefault();
    const id = form.dataset.cartListingId;
    const button = form.querySelector("button");
    if (button.disabled || pending.has(id)) return;

    refreshRequest?.abort();
    pending.add(id);
    button.disabled = true;
    form.setAttribute("aria-busy", "true");
    form.querySelector(".cart-feedback")?.remove();

    // A Flask session cookie is shared by the cart requests in this page.
    // Process them in order so each request receives the preceding update.
    additions = additions.then(async () => {
      try {
        const response = await fetch(form.action, {
          method: "POST",
          body: new FormData(form),
          headers: { "X-Requested-With": "XMLHttpRequest" },
        });
        if (response.redirected) {
          window.location.href = response.url;
          return;
        }
        if (!response.ok) throw new Error("Cart request failed");
        applyState(await response.json());
      } catch {
        const feedback = document.createElement("span");
        feedback.className = "cart-feedback field-error";
        feedback.setAttribute("role", "alert");
        feedback.textContent = "Could not add this book to your cart. Please try again.";
        form.append(feedback);
      } finally {
        pending.delete(id);
        form.removeAttribute("aria-busy");
        forms.filter(item => item.dataset.cartListingId === id).forEach(item => {
          const itemButton = item.querySelector("button");
          itemButton.disabled = itemButton.dataset.added === "true";
        });
      }
    });
  }));

  window.addEventListener("pageshow", refreshCart);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) refreshCart();
  });
}
