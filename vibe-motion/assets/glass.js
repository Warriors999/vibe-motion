function scene(t){
 rect(0,0,1920,1080,'#06092a')
 let u=t<8?t:8+.5*S(Math.min(1,(t-8))*P/2)
 function lights(){
 glow(560+320*K(u),510+300*S(u),770,'#004aff');glow(1260+320*S(u),390+180*K(u),700,'#fa45c6');glow(1060-280*K(u),740,560,'#10e8ff')
 type('LENS',960,750,610,'#faffff',900,'center','Arial')}
 lights()
 back.getContext("2d").drawImage(canvas,0,0,1920,1080)
 for(let j=0;j<27;j++){
 let x=96+j*64,off=1320*(1-e((t-j*.055)/1.4))-1330*e((t-5.7-j*.048)/1.45),y=off+170+40*K(j*.32+u)
 layer(x,y,0,()=>{
 c.beginPath();c.roundRect(0,0,64,745,32);c.clip()
 for(let i=0;i<8;i++){
 let dx=(i-4)*8
 c.drawImage(back,x+32+dx*.38+S(j+u)*20,Math.max(0,y),5,745,i*8,Math.max(0,-y),8,745)}
 let g=c.createLinearGradient(0,0,64,0);['#ffffffb0','#ffffff26','#253e9321','#08113966','#ffffff91'].forEach((s,k)=>g.addColorStop(k/4,s));rect(0,0,64,745,g)
 c.strokeStyle='#ffffff70';c.lineWidth=3;c.stroke()})
 }
 type('OPTICAL LAB    /    Nº 04',96,104,34,'white',500);type('REFRACTION',1820,1000,34,'white',500,'right')
}
const back=document.createElement('canvas');back.width=1920;back.height=1080
