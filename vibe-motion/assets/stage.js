const canvas=document.querySelector('canvas'),c=canvas.getContext('2d'),{PI:P,sin:S,cos:K,abs:A,floor:F}=Math,T=2*P,
cl=x=>Math.max(0,Math.min(x,1)),e=x=>.5-.5*K(P*cl(x)),hash=i=>S(745*i+4)*1e4-F(S(745*i+4)*1e4)
function rect(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
function disk(x,y,r,col,a=0,b=T){c.beginPath();if(b-a<T)c.moveTo(x,y);c.arc(x,y,r,a,b);c.fillStyle=col;c.fill()}
function line(x,y,u,v,w,color){c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.lineWidth=w;c.strokeStyle=color;c.stroke()}
function type(s,x,y,h,col,w=800,align='left',font='Helvetica Neue,Arial,sans-serif',max=1800){
 c.fillStyle=col;c.font=w+' '+h+'px '+font;c.textAlign=align;c.fillText(s,x,y,max)}
function layer(x,y,a,fn){c.save();c.translate(x,y);c.rotate(a);fn();c.restore()}
function glow(x,y,r,col){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');disk(x,y,r,g)}
function frame(i){c.resetTransform();c.scale(canvas.width/1920,canvas.height/1080);c.save();scene(i/30);c.restore()}
