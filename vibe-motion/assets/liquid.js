function scene(t){
 rect(0,0,1920,1080,'#100b29')
 let u=t-.96*e(t-8),q=1-e((t-6)/2)
 for(let i=0;i<168;i++){
 let p=i/168
 c.beginPath()
 for(let x=-10;x<1950;x+=6){
 let z=x/300-u*.86,r=310*K(z*.7+u+3*p)+120*S(2*z-4*p)
 let y=540+420*S(z*.83+p*2.8+u*.6)+r*(.8+q*.4)+70*S(z*2+p*5+u)
 c.lineTo(x,y)}
 c.lineTo(1950,1800);c.lineTo(-10,1800)
 c.fillStyle='hsl('+(233+110*p+20*S(t))+',95%,'+(36+20*S(p*17)+32*Math.pow(A(K(p*13)),8))+'%)';c.fill()
 }
 c.globalCompositeOperation='screen';glow(300+130*t,512,650,'#ff66994d');c.globalCompositeOperation='source-over'
 type('01    /    FLUID STUDIES',92,118,34,'white',500)
 layer(960,635+110*(1-e(t)),0,()=>{c.globalAlpha=e(t);type('Undertow',0,0,356,'white',500,'center','Times New Roman')})
 type('FLOW     +     PRESSURE',960,974,30,'white',600,'center')
}
