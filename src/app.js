{const s={d:null,p:null},m=document.getElementById('msg'),go=document.getElementById('go');
for(const g of ['d','p'])s[g]=document.getElementById(g+'0').dataset.v;
document.querySelector('.ask').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const g=b.dataset.g;
document.querySelectorAll('[data-g='+g+']').forEach(x=>x.setAttribute('aria-pressed',x===b));s[g]=b.dataset.v;
const t=m.dataset.t.replace('{d}',()=>s.d).replace('{p}',()=>s.p);m.textContent=t;go.href='https://wa.me/201116437366?text='+encodeURIComponent(t)})}
