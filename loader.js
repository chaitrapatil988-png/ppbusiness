
(function() {
  // Show loader every page load (remove sessionStorage check for one-time per session)
  const loader = document.getElementById('page-loader');
  if (!loader) return;

  // Prevent scroll while loading
  document.body.style.overflow = 'hidden';

  window.addEventListener('load', function() {
    setTimeout(function() {
      loader.classList.add('loader-hide');
      document.body.style.overflow = '';
      setTimeout(function() {
        loader.style.display = 'none';
      }, 800);
    }, 1800);
  });
})();
