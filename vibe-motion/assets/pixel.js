function scene(t){
 let s=F(t*12),u=s/12
 c.scale(8,8)
 let g=c.createLinearGradient(0,0,0,133);['#211553','#8b388e','#ff7068','#ffce81'].forEach((v,i)=>g.addColorStop(i/3,v));rect(0,0,240,135,g)
 for(let i=0;i<72;i++)if((s+i)%36>7)rect(F(hash(i)*240),F(hash(i+81)*60),1,1,'#fff3cb')
 for(let y=-30;y<30;y++){let w=F(Math.sqrt(900-y*y));if(y<6||y%4)rect(167-w,62+y-F(18*e(u/7)),2*w,1,'#ffdf87')}
 for(let j=0;j<3;j++)for(let i=0;i<36;i++){
 let x=(i*9-F(s*[.25,.5,1][j])%324+324)%324-10,y=F(65+hash(i+17*j)*29+j*12)
 rect(x,y,10,128-y,['#ab477a','#522769','#1f173f'][j])
 for(let k=0;k<8;k++)if(hash(i*k+j)>.47)rect(x+2,y+k*4+2,2,1,'#ff9674')}
 rect(0,112,240,23,'#130f2c');for(let x=0;x<260;x+=18)rect(x-s*3%18,123,11,2,'#e85797')
 layer(F(-60+158*e(u/3)+230*e((u-7)/3)),99+(s%4===1?1:0),0,()=>{
 rect(-30,7,40,2,'#ff7178');rect(0,3,44,8,'#ff3461');rect(9,-2,24,7,'#ffc081');rect(12,-1,19,5,'#321453');rect(39,4,6,3,'#fff9b8')
 for(let x of [6,32]){rect(x,8,8,7,'#0e0b27');rect(x+2,10,4,3,'#bbacd9')}})
 c.scale(.125,.125)
 type('LAST EXIT',95,302,201,'#331455',900,'left','Courier')
 type('LAST EXIT',87,294,201,'#fff3c3',900,'left','Courier')
 type('STAGE  08   /   '+String(120-s).padStart(3,'0'),97,373,42,'white',700,'left','Courier')
}
