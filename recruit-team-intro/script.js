const image=document.getElementById('deck-image');
const prev=document.getElementById('prev');
const next=document.getElementById('next');
const counter=document.getElementById('page-number');
let page=1;
function show(p){
  page=Math.min(16,Math.max(1,p));
  image.src='assets/slides/slide-'+String(page).padStart(2,'0')+'.jpg';
  image.alt='採用チーム＋ サービス資料 '+page+'ページ目';
  counter.textContent=page+' / 16';
  prev.disabled=page===1;
  next.disabled=page===16;
}
prev.addEventListener('click',()=>show(page-1));
next.addEventListener('click',()=>show(page+1));
document.getElementById('deck-controls').addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){e.preventDefault();show(page-1)}if(e.key==='ArrowRight'){e.preventDefault();show(page+1)}});
show(1);
