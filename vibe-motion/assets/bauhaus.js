function scene(t){
 const paper='#f2e9cc',black='#171812',red='#f33a23',blue='#2043c7',gold='#ffbd00',beat=t*2
 rect(0,0,1920,1080,paper)
 for(let i=0;i<6;i++)for(let j=0;j<5;j++){
 let n=i+j*6,x=739+192*i,y=60+192*j,p=e(beat-i-.65*j),wave=e(beat-10-i*.6-j*.55)
 layer(x+96,y+96,0,()=>{
 rect(-96,-96,192,192,'#18181813');rect(-95,-95,190,190,paper)
 c.scale(p,p);c.rotate((F(hash(n)*4)+e(beat-5-i*.6-j*.25)+2*wave)*P/2)
 let a=[blue,red,black,gold][F(hash(n*7)*4)]
 switch(n%7){
 case 0:case 4:rect(-96,-96,192,192,a);disk(0,0,96,black===a?gold:paper);disk(0,0,40,a);break
 case 1:case 6:for(let r=192;r>0;r-=32)disk(-96,-96,r,r%64?paper:a,0,P/2);break
 case 2:for(let k=0;k<6;k++)rect(-96+k*32,-96,16,192,a);break
 case 3:c.fillStyle=a;c.fill(new Path2D('M-96 -96L96 96H-96Z'));disk(54,-54,38,black);break
 default:rect(-96,-96,192,192,a);disk(0,0,96,paper,0,P);disk(0,0,48,black,P,T)
 }
 })
 }
 for(let [i,s] of ['TAKT','WERK'].entries())layer(46,396+i*199,0,()=>{
 c.beginPath();c.rect(0,-179,680,195);c.clip();type(s,0,190*(1-e(beat-i-1)),243,black,900,'left','Arial',637)})
 line(60,135,60+610*e(beat),135,6,black);type('FORM   /   06',58,106,41,black);type('120 BPM',665,106,35,black,700,'right')
 layer(172,861,(e(beat%1)+F(beat))*P/2*(beat<16?1:0),()=>{disk(0,0,107,red);rect(-107,-15,214,30,black)})
 type('RHYTHM',340,863,61,black);type('IN MODULES',340,919,42,black)
}
