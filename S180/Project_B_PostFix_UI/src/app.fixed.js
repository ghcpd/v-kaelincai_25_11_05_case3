// Fixed: ensure focused input scrolls into view and accessible when keyboard appears
function ensureVisibility(el){
  setTimeout(()=>{
    el.scrollIntoView({behavior:'smooth',block:'center'});
    console.log('Scrolled into view', el.id);
  }, 50);
}

document.querySelectorAll('input,textarea').forEach(el=>{
  el.addEventListener('focus',()=>ensureVisibility(el));
});

// Make sure confirm button is reachable and accessible
const confirm = document.getElementById('confirm');
confirm.addEventListener('click',()=>{
  alert('Payment confirmed (demo)');
});
