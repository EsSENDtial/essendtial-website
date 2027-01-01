
const player=document.querySelector('video'),modal=document.querySelector('dialog'),links=[];
const names=["Understanding Different Minds", "Dyslexia", "ADHD", "Autism", "Dyscalculia", "Dyspraxia", "Sensory processing difficulties", "Through My Eyes","Sensory overload","Autism","ADHD","Dyslexia","Anxiety","Low self-esteem","School avoidance"];
for(const b of document.querySelectorAll('[data-i]')) b.onclick=()=>{
const n=+b.dataset.i;
links[n]=n>=7?'/assets/video/eyes-'+(n-7)+'.mp4':'/assets/video/minds-'+n+'.mp4';
document.getElementById('title').textContent=names[n];player.setAttribute('aria-label',names[n]);player.src=links[n];modal.showModal();player.play().catch(()=>{})};
function stopVideo(){player.pause();player.removeAttribute('src');player.load();modal.close()}modal.querySelector('button').onclick=stopVideo;modal.oncancel=stopVideo;
modal.onclick=e=>{if(e.target===modal)stopVideo()};
