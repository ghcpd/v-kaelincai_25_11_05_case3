function onConfirm() {
  const el = document.getElementById('status');
  if (!el) {
    const s = document.createElement('div');
    s.id = 'status';
    s.textContent = 'Confirmed (Buggy UI)';
    document.body.appendChild(s);
  } else {
    el.textContent = 'Confirmed (Buggy UI)';
  }
}

// No automatic scroll behavior on focus (bug): intentionally absent.
// For real device keyboard UI, the content is not adjusted.
