function scene(t){
 t=F(t*12)/12
 let ink='#14130e',paper='#efe2c6',red='#ff492b'
 rect(0,0,1920,1080,paper)
 for(let i=0;i<14500;i++)rect(hash(i)*1920,hash(i+400)*1080,3,3,'#32180915')
 layer(1310,530,.1,()=>{
 disk(0,0,445,red)
 for(let i=0;i<48;i++)layer(0,0,T*i/48+.16*t,()=>rect(220,0,280,6,ink))
 for(let i=0;i<2;i++)layer(0,0,i?-.07:.07,()=>{
 c.beginPath();c.moveTo(-504,0);c.quadraticCurveTo(-40,-478,504,0);c.quadraticCurveTo(40,478,-504,0);c.fillStyle=i?paper:ink;c.fill()
 })
 let x=110*(e((t-2)*4)-e((t-4)*4)*2+e((t-6)*4))
 disk(x,0,190,ink);for(let i=0;i<100;i++)layer(x,0,T*i/100,()=>rect(85,0,64+36*hash(i),2,paper));disk(x-44,-47,32,paper)
 let blink=1-A(e((t-4.8)*5)*2-1)
 if(blink)for(let d of [-1,1])rect(-512,d*300,1024,-d*301*blink,red)
 })
 ;['LOOK','AGAIN'].forEach((s,i)=>layer(64+800*(e((t-.6*i)*3)-1),224+i*310,i?.04:-.06,()=>{
 rect(6,15,748,268,'#35260646');rect(0,0,748,268,i?red:ink);type(s,18,226,260,i?ink:paper,900,'left','Arial',706)}))
 type('FIG. 03     /     THE OBSERVER',82,987,38,ink,700,'left','Courier')
 for(let i=0;i<3;i++)layer(883+70*i,873,-.26,()=>{if(t>1+i*.5)rect(0,0,224,68,'#eed171ba')})
}
