// Simulate no scroll corrections — broken pre-fix
document.querySelectorAll('input,textarea').forEach(el=>{
  el.addEventListener('focus',()=>{
    console.log('Focused', el.id);
    // intentionally do not scrollIntoView to demonstrate bug
  })
})
