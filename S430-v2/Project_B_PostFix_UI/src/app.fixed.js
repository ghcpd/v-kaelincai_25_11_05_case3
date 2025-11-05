// Listen for focus on input fields and scroll them into view if obscured
function ensureVisible(el){
  try{
    el.scrollIntoView({behavior: 'smooth', block: 'center'});
  }catch(e){
    window.scrollTo({top:el.getBoundingClientRect().top + window.scrollY - 100, behavior:'smooth'})
  }
}

Array.from(document.querySelectorAll('input')).forEach(inp => {
  inp.addEventListener('focus', () => {
    // Wait a frame for keyboard overlay simulation
    setTimeout(()=>{
      ensureVisible(inp)
      // Add bottom padding to body equal to keyboard overlay if present
      const kb = document.getElementById('keyboard-overlay');
      if(kb){
        document.documentElement.style.setProperty('--keyboard-height', kb.getBoundingClientRect().height + 'px');
        document.body.style.paddingBottom = kb.getBoundingClientRect().height + 'px';
      }
    }, 120)
  })
})

// Confirm button handling
const confirmBtn = document.getElementById('confirm');
confirmBtn.addEventListener('click', ()=>{
  const note = document.getElementById('confirmed') || document.createElement('div');
  note.id = 'confirmed';
  note.style.position = 'fixed';
  note.style.top = '10px';
  note.style.right = '10px';
  note.style.background = '#4caf50';
  note.style.color = '#fff';
  note.style.padding = '8px';
  note.style.borderRadius = '4px';
  note.textContent = 'Payment Confirmed';
  document.body.appendChild(note);
})
