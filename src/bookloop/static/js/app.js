document.addEventListener('DOMContentLoaded',()=>{
 const toggle=document.querySelector('.menu-toggle'),nav=document.getElementById('mainNav');
 if(toggle&&nav){toggle.addEventListener('click',()=>{const open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));});}
 document.querySelectorAll('.flash-close').forEach(b=>b.addEventListener('click',()=>b.closest('.flash')?.remove()));
 document.querySelectorAll('form[data-confirm]').forEach(form=>form.addEventListener('submit',e=>{if(!window.confirm(form.dataset.confirm||'Are you sure?'))e.preventDefault();}));
 document.querySelectorAll('.thumb[data-image]').forEach(button=>button.addEventListener('click',()=>{const main=document.getElementById('mainListingImage');if(main)main.src=button.dataset.image;}));
 document.querySelectorAll('img[data-cover-fallback]').forEach(image => {
   const useFallback = () => {
     if (image.getAttribute('src') !== image.dataset.coverFallback) {
       image.src = image.dataset.coverFallback;
     }
   };
   image.addEventListener('error', useFallback, { once: true });
   if (image.complete && image.naturalWidth === 0) useFallback();
 });
 // Do not submit the listing form with a hidden price field when the listing is exchange-only.
 const type=document.getElementById('listingType'),price=document.getElementById('price');
 if(type&&price){const sync=()=>{const exchangeOnly=type.value==='for_exchange';price.required=!exchangeOnly;if(exchangeOnly)price.value='';};type.addEventListener('change',sync);sync();}
});


// Shared BookLoop header: mobile search toggle.
document.addEventListener("DOMContentLoaded", () => {
  const searchButton = document.querySelector(".bookloop-mobile-search");
  const searchForm = document.querySelector(".bookloop-search");
  if (searchButton && searchForm) {
    searchButton.addEventListener("click", () => {
      const isOpen = searchForm.classList.toggle("mobile-search-open");
      searchButton.setAttribute("aria-expanded", String(isOpen));
      if (isOpen) searchForm.querySelector('input[name="q"]')?.focus();
    });
  }

  const menuButton = document.querySelector(".bookloop-menu-toggle");
  const nav = document.querySelector(".bookloop-main-nav");
  if (menuButton && nav) {
    menuButton.addEventListener("click", () => {
      const isOpen = nav.classList.toggle("mobile-nav-open");
      menuButton.setAttribute("aria-expanded", String(isOpen));
    });
  }
});
