// No keyboard handling or focus management - demonstrates broken behavior
console.log('Broken UI loaded');

document.getElementById('confirm').addEventListener('click', ()=>{
  // In the broken UI the button may be obscured and unreachable
  document.body.insertAdjacentHTML('beforeend','<div id="confirmed" style="position:fixed;top:10px;right:10px;background:#4caf50;color:#fff;padding:8px;border-radius:4px">Payment Confirmed</div>')
});
