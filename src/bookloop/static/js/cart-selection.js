const cartSelection = document.getElementById("cart-selection");

if (cartSelection) {
  const selectAll = document.getElementById("cart-select-all");
  const selectAllLabel = document.getElementById("cart-select-all-label");
  const deleteButton = document.getElementById("cart-delete-selected");
  const items = [...cartSelection.elements].filter(element => element.name === "listing_ids");

  function updateSelection() {
    const checked = items.filter(item => item.checked).length;
    const allChecked = checked === items.length;
    selectAll.checked = allChecked;
    selectAll.indeterminate = checked > 0 && !allChecked;
    deleteButton.disabled = checked === 0;
    deleteButton.textContent = allChecked ? "Delete all" : "Delete selected";
  }

  selectAll.addEventListener("change", () => {
    items.forEach(item => { item.checked = selectAll.checked; });
    updateSelection();
  });
  items.forEach(item => item.addEventListener("change", updateSelection));
  selectAllLabel.hidden = false;
  updateSelection();
}
