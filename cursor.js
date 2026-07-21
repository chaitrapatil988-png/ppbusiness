(function() {
  // Only initialize custom cursor on devices with a fine pointer (mouse/trackpad)
  if (window.matchMedia('(pointer: fine)').matches) {
    const cursorDot = document.createElement('div');
    cursorDot.className = 'cursor-dot';
    const cursorRing = document.createElement('div');
    cursorRing.className = 'cursor-ring';
    document.body.appendChild(cursorDot);
    document.body.appendChild(cursorRing);

    window.addEventListener('mousemove', e => {
      cursorDot.style.transform = `translate3d(${e.clientX}px, ${e.clientY}px, 9999px) translate(-50%, -50%)`;
      cursorRing.style.transform = `translate3d(${e.clientX}px, ${e.clientY}px, 9998px) translate(-50%, -50%)`;
    });

    window.bindInteractiveCursors = function() {
      const interactives = document.querySelectorAll('a, button, .btn, .work-card, .service-card, .insight-card, .phil-card');
      interactives.forEach(el => {
        if (el.dataset.cursorBound) return;
        el.dataset.cursorBound = 'true';
        el.addEventListener('mouseenter', () => {
          cursorRing.classList.add('hover');
          cursorDot.classList.add('hover');
        });
        el.addEventListener('mouseleave', () => {
          cursorRing.classList.remove('hover');
          cursorDot.classList.remove('hover');
        });
      });
    };

    // Initial binding
    window.bindInteractiveCursors();
  } else {
    // Expose a no-op fallback function to prevent errors on touch devices
    window.bindInteractiveCursors = function() {};
  }
})();
