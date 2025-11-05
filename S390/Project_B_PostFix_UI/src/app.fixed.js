function onConfirm() {
  const el = document.getElementById('status');
  if (!el) {
    const s = document.createElement('div');
    s.id = 'status';
    s.textContent = 'Confirmed (Fixed UI)';
    document.body.appendChild(s);
  } else {
    el.textContent = 'Confirmed (Fixed UI)';
  }
}

// Ensure focused inputs are scrolled into view, especially when on-screen keyboard appears.
document.addEventListener('focusin', (e) => {
  const target = e.target;
  if (target && (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA')) {
    setTimeout(() => {
      try {
        target.scrollIntoView({behavior: 'smooth', block: 'center'});
      } catch (err) {
        // fallback
        window.scrollTo({top: target.offsetTop - 120, behavior: 'smooth'});
      }
    }, 300);
  }
});

// Also dynamically adjust bottom padding if a keyboard-overlay is detected by tests
function adjustForKeyboard(height) {
  document.querySelector('.checkout').style.paddingBottom = `calc(${height}px + 20px)`;
}

window.__adjustForKeyboard = adjustForKeyboard;