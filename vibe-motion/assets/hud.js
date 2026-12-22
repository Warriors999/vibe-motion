function scene(t){
 let cyan='#7cfff3',rust='#ff6730',u=t*.47,hit=e((t-6)/1.5)
 rect(0,0,1920,1080,'#061719');glow(1180,540,670,'#14635c88')
 for(let i=0;i<1920;i+=60)line(i,0,i,1080,1,'#55dedf22')
 for(let i=0;i<1080;i+=60)line(0,i,1920,i,1,'#55dedf22')
 layer(1200,540,0,()=>{
 for(let j=0;j<160;j++)layer(0,0,j*T/160,()=>rect(448,0,j%5?10:32,2,cyan))
 for(let i=0;i<11000;i++){
 let a=i*2.39996+u,y=1-2*i/11000,r=Math.sqrt(1-y*y),z=r*K(a),x=r*S(a)
 let wave=S(16*y+5*S(a*4-u)+t),d=327+wave*28+40*S(6*a+u)*r
 if(z<-.2&&i%3)continue
 let size=z>0?3.5:2
 rect(d*x,d*y,size,size,wave>.87?rust:z>0?cyan:'#236560')}
 layer(0,0,Math.min(t,8)*P,()=>{for(let j=0;j<40;j++)layer(0,0,-j*.01,()=>rect(0,0,438,4,j?'#88fff715':rust))})
 for(let d of [-1,1])for(let h of [-1,1]){
 let l=418-139*hit;rect(d*l,h*l,-d*62,-h*6,rust);rect(d*l,h*l,-d*6,-h*62,rust)}
 })
 type('DEEP',97,427,160,cyan);type('SCAN',97,574,160,cyan)
 type(hit===1?'SIGNAL LOCKED':'SCANNING   '+F(100*cl(t/7.5))+'%',105,671,45,rust,600,'left','Courier')
 for(let i=0;i<60;i++)rect(110+i*7,844,4,-16-61*hash(i)*A(S(i/8+t)),cyan)
 type('RX   /   006',99,129,33,cyan,500,'left','Courier')
}
