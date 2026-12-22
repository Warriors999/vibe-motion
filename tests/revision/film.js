const c=document.querySelector('canvas'), g=c.getContext('2d'), P='#f5eedb',K='#141419',R='#e63620',B='#1640b5',Y='#ffbf00',Q=Math.PI/2
function box(x,y,w,h,k=K){g.fillStyle=k;g.fillRect(x,y,w,h)}
function disk(x,y,r,k,a=4){g.fillStyle=k;g.beginPath();g.moveTo(x,y);g.arc(x,y,r,0,a*Q);g.fill()}
function go(x,y,a,fn,s=1){g.save();g.translate(x,y);g.rotate(a*Q);g.scale(s,s);fn();g.restore()}
function letter(l){
 if(l=='O'){disk(120,120,120,K);disk(120,120,55,P);return}
 if(l=='T'){box(0,0,210,60);box(75,0,60,240);return}
 if(l=='A'){g.fillStyle=K;g.fill(new Path2D('M0 240 L90 0 H150 L240 240 H170 L156 200 H84 L70 240Z M100 150 H140 L120 84Z'),'evenodd');return}
 box(0,0,60,240)
 if(l=='B'){for(const y of [66,174]){box(30,y-66,96,132);disk(126,y,66,K);disk(120,y,18,P);box(60,y-18,60,36,P)}return}
 box(0,0,180,55);box(0,94,156,52);if(l=='E')box(0,185,180,55)
}
function render(f){
 function hit(end,n=10){const u=Math.min(1,Math.max(0,1+(f-end)/n));return u<.5?2*u*u:1-2*(1-u)**2}
 function beats(a,b){let u=0;for(let i=a;i<=b;i++)u+=hit(i*15-7,8);return u}
 box(0,0,1920,1080,P)
 for(let i=0;i<20;i++)box(120+i*84,990,72,30,i>f/15?K:i===Math.floor(f/15)?R:B)
 if(f<165)go(960,540,beats(1,4),()=>{
  disk(-180,0,180,R);disk(-180,0,60,K);disk(-180,0,12,P)
  go(180,0,beats(5,10),()=>{g.fillStyle=B;g.fill(new Path2D('M-180 -180L180 180H-180Z'))})
  for(let i=0;i<2;i++)go(0,0,i*2+beats(5,10),()=>disk(0,0,180,i?K:Y,1),hit(68+i*15))
  disk(-180,0,12,P)
 },1-hit(165,15))
 for(let i=0;i<7;i++)for(let j=0;j<3;j++){
  let h=hit(158+i*5+j*3,12),v=hit(232+i*3+j*2)
  let a=(i+j)%4+hit(203+i*2+j*3)*2
  let k=[K,R,B,Y,K,B,R][(i+j*2)%7]
  go(240+240*i,300+240*j,0,()=>{
    g.beginPath();g.rect(-120,-120,240,240);g.clip();box(-121,-121,242,242,k);g.rotate(Q*a)
    box(-120,-120,240,240,k)
    disk(-120,-120,240,k===K?Y:P,1);disk(-120,-120,120,k===K?R:K,1)
  },h*(i<4?1-v:1))
 }
 const peak=hit(203,14)*(1-hit(227,12))
 if(peak>0) go(960,540,0,()=>{
  disk(0,0,248,P);disk(0,0,240,R);disk(0,0,84,K);disk(0,0,16,P)
 },peak)
 if(f>=219){
  const m=hit(240,21)
  go(960-720*m,540-180*m,0,()=>{disk(0,0,120,K);disk(0,0,55,P)},hit(240,21))
 }
 for(const [i,l] of [...'OFFBEAT'].entries()){
 if(!i)continue;let x=[120,390,600,120,339,540,800][i]
 go(x,i<3?240:540,0,()=>letter(l),hit(239+4*i))
 }
 return c.toDataURL().split(',')[1]
}
