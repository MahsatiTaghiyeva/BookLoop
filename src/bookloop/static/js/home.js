(() => {
  const sidebar = document.getElementById('homeSidebar');
  const menuButton = document.getElementById('mobileMenu');
  const scrim = document.getElementById('sidebarScrim');

  if (!sidebar || !menuButton || !scrim) return;

  const closeMenu = () => {
    sidebar.classList.remove('is-open');
    scrim.classList.remove('is-visible');
    menuButton.setAttribute('aria-expanded', 'false');
  };

  menuButton.addEventListener('click', () => {
    const isOpen = sidebar.classList.toggle('is-open');
    scrim.classList.toggle('is-visible', isOpen);
    menuButton.setAttribute('aria-expanded', String(isOpen));
  });

  scrim.addEventListener('click', closeMenu);
  sidebar.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));
})();
