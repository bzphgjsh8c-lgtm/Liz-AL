// All coordinates are in a 1920 x 1080 frame. Animation has no mutable timeline.
const W=1920,H=1080,plate=document.images[0],screenCanvas=document.querySelector('canvas');
let c=screenCanvas.getContext('2d',{alpha:false,willReadFrequently:true});
const {sin,cos,PI,pow,abs,max,min,exp,sqrt}=Math, tau=2*PI;
const box=(a=0,b=0,s=1,angle=0,sy=s)=>{c.save();c.translate(a,b);c.rotate(angle);c.scale(s,sy)};
const pop=()=>c.restore();
const clamp=x=>max(0,min(1,x)), smooth=x=>clamp(x)**2*(3-2*clamp(x)), cue=(t,a,b)=>smooth((t-a)/(b-a));
const mix=(x,y,t)=>x+(y-x)*t;
const rect=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)};
const path=(d,fill,line,w=1)=>{
  const p=typeof d==='string'?new Path2D(d):d;
  if(fill){c.fillStyle=fill;c.fill(p)}
  if(line){c.strokeStyle=line;c.lineWidth=w;c.stroke(p)}
  return p;
};
const stroke=(d,col,w=1)=>path(d,null,col,w);
const dot=(x,y,r,col,ry=r,a=0,line=null,w=1)=>{
  const p=new Path2D();p.ellipse(x,y,r,ry,a,0,tau);return path(p,col,line,w)
};
function stops(g,cols){cols.forEach((v,i)=>g.addColorStop(i/(cols.length-1),v));return g}
const grad=(x,y,u,v,...cols)=>stops(c.createLinearGradient(x,y,u,v),cols);
const halo=(x,y,r,col,mid=col.slice(0,7)+'35')=>dot(x,y,r,stops(c.createRadialGradient(x,y,0,x,y,r),[col,mid,col.slice(0,7)+'00']));
function randomStream(seed){return ()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)}
const rnd=randomStream(77);
const rng=n=>Array.from({length:n},()=>Array.from({length:6},rnd));
const drops=rng(420), pools=rng(116), lights=rng(62), flecks=rng(92);
function buffer(w,h,fn){
  const old=c,can=document.createElement('canvas');can.width=w;can.height=h;
  c=can.getContext('2d');fn();c=old;return can
}
const grain=buffer(384,384,()=>{
  const img=c.createImageData(384,384);
  for(let i=0;i<img.data.length;i+=4){let v=rnd()*255;img.data.set([v,v,v,255],i)}
  c.putImageData(img,0,0)
});
// Optical defocus layers. Keep bright wet-window highlights warm.
const blurred=[0,2,8,22,46].map(r=>buffer(W,H,()=>{
  if(r)c.filter='blur('+r+'px)';
  c.drawImage(plate,-2*r,-2*r,W+4*r,H+4*r)
}));
function rain(t,strength=1,near=false){
  if(strength<=0)return;
  box();
  for(const [a,b,d,e,h,j] of drops){
    if(h>strength*(near?.09:.93))continue;
    const z=near?2.8:1;
    let x=(a*2320+2320-(t*62*z*(1+d))%2320)%2320-160, y=(b*1500+t*(600+720*d)*z)%1500-170;
    c.globalAlpha=clamp(strength*3)*(.13+.40*j);
    const l=(6+e*29)*z;
    stroke('M'+x+' '+y+'l'+(-.12*l)+' '+l,grad(x,y,x,y+l,'#c2e3ff00','#fff8ed'),(.55+1.3*d)*z);
  }
  pop()
}
function city(t,layer,scale,x,y){
  box(960+x,540+y,scale);
  c.drawImage(blurred[layer],-960,-540);
  c.translate(-960,-540);
  c.globalCompositeOperation='screen';
  const drift=.85+.09*sin(t*2.7);
  c.globalAlpha=drift;
  halo(1477,195,250,'#ffac606c','#ffab5420');
  halo(389,548,230,'#ffc46a47','#ff73411d');
  halo(1322,550,221,'#81deff4e','#577dfb15');
  if(layer<=1){
    for(const [a,b,r,h,j,k] of pools){
      let p=(h+t*(.69+j*.34))%1;
      const pos=680+b*420;
      const X=960+(a-.5)*(325+3.7*(pos-640));
      let w=(.1+b)*(14+58*p)*(1+r);
      if(k<.6){
        c.globalAlpha=(1-p)*.49*clamp(1.2-.12*t);
        dot(X,pos,w,null,w*.13,-.022,'#ffdcba',.4+b);
        if(p>.28)dot(X,pos,w*.62,null,w*.087,-.022,'#b4daff',.75);
      }
      c.globalAlpha=.25*(1+sin(a*22+t*3));
      dot(X,pos+15,2+9*r,a<.5?'#ffb277':'#ffc0da',.35+b);
    }
  }
  pop()
}
const bcolors=['#ffca83','#ffb78b','#ff939e','#a1deff','#e8edff','#efadf7'];
function bokeh(t,drift,radius,opacity=1){
  box();c.globalCompositeOperation='screen';
  for(const [a,b,d,e,h,j] of lights){
    const x=-240+a*2380+drift*(.8+e),y=170+b*940+11*sin(t*.8+d*6);
    const r=(.28+d*d)*radius,col=bcolors[x<740?~~(j*3):~~(j*6)];
    c.globalAlpha=opacity*(.27+.56*h)*(.89+.11*sin(1.7*t+j*6));
    dot(x,y,r,stops(c.createRadialGradient(x,y,0,x,y,r),[col+'90',col+'86',col+'7e',col+'89',col+'ac',col+'00']));
    if(e>.56)halo(x,y,r*2.3,col+'47',col+'15')
  }
  pop()
}
function dust(t){
  box();c.globalCompositeOperation='screen';
  for(const [a,b,d,e,h,j] of flecks){
    let x=a*2200-100+24*sin(t*.7+d*9)-10*t,y=b*1210-60+18*sin(t+e*8);
    c.globalAlpha=clamp(.1+.45*sin(2*t+j*12));
    halo(x,y,2+d*8,'#fff3cb','#ffca8055');
  }
  pop()
}
function finish(t){
  box();
  rect(0,0,W,H,stops(c.createRadialGradient(970,475,190,960,540,1180),['#10122e00','#1013330b','#0809236b']));
  c.globalCompositeOperation='soft-light';
  rect(0,0,W,H,grad(0,0,0,1080,'#ad99ca46','#f7b08926','#28265564'));
  c.globalAlpha=.024;
  c.translate(-((t*24*37)%384),-((t*24*113)%384));
  rect(0,0,W+400,H+400,c.createPattern(grain,'repeat'));pop();
}
