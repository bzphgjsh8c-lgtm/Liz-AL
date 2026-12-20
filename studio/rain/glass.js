// Umbrella insert. Light paths in the water reverse the street and its horizon.
const glassDust=rng(310);
function lens(x,y,r,s=1,twist=0){
 box(x,y,r/10,twist,r/10*s);
 dot(1,1,10,'#37264252',10.2);
 dot(0,0,10,grad(0,-10,0,10,'#9cb1f069','#1e254994','#ece9feac','#ffe7be'));
 dot(-3,-5,3,'#fffcf2e0',1.8,-.45);
 stroke('M-8 2 Q-6 9 1 9','#fff9d0',.82); dot(5,4,1.3,'#fff8e7');pop()
}
function hanging(t){
 const fill=cue(t,8.44,10.17),grow=cue(t,9.85,10.65),dt=t-10.65;
 const fall=max(0,dt);
 const r=38+fill*64,dy=r*.80+grow*114+fall*fall*10700;
 const wav=fall===0?0:sin(51*fall)*.1;
 const stretch=1+grow*.27-.24*cue(t,10.65,10.74)+wav;
 const sx=r*(1-wav)*.01,sy=r*stretch*.01;
 let neck=clamp(1-fall*19);
 if(dt>.32)return;
 box(0,dy,sx,0,sy);
 const tip=-dy/sy;
 const d= dt<0?
  `M${-86+79*grow} ${tip} C${-70+69*grow} ${tip+14+61*grow} -103 -63 -99 8 C-94 136 92 136 99 8 C102 -61 ${70-69*grow} ${tip+16+61*grow} ${86-79*grow} ${tip} Z`:
  `M0 ${-96-neck*47} C-49 -93 -101 -59 -99 5 C-93 133 94 136 99 5 Q102 -71 0 ${-96-neck*47}Z`;
 box();c.clip(new Path2D(d));rect(-135,-200,270,344,'#564766');
 box(0,0,1,PI);
 c.drawImage(blurred[1],-199,-114,398,224);pop();
 rect(-110,-190,220,310,grad(-90,0,105,0,'#fff3d6aa','#8d53764c','#1d2b6f47','#c5faffb1'));
 rect(-100,-150,200,260,grad(0,-90,0,105,'#1b2352ad','#63567600','#33164427','#ffe0c980'));
 dot(-28,64,120,null,165,.5,'#ffdddbaa',5);
 halo(43,48,63,'#ffdbb0ae','#fcb09137');
 path('M-99 20 Q-91 104 4 97 Q-79 72 -77 17Z','#f8ffff75');
 path('M93 -29 Q109 39 38 77 Q81 34 93 -29Z','#ffffedf0');
 dot(-62,-28,9,'#fffff4ef',22,.52);dot(-78,2,4,'#fff7e4');
 dot(69,40,6,'#ffffee',3,-.65);pop();
 stroke(d,'#52436e',3);stroke(d,'#d5e9ff',1.6);
 glint(58,69,11+8*cos(t*5)**4);glint(-65,-19,6);
 pop()
}
function macro(t){
 const u=t-8,dt=t-10.65;
 box(1050-28*u,421-6*u-85*cue(t,10.28,10.94),1+u*.036);
 const panel='M-1500 -920 H1320 V-106 Q511 -12 0 0 Q-554 -128 -1500 224Z';
 path(panel,grad(-800,-252,780,100,'#ffcc8564','#da9ea763','#656ca267','#6087c690','#a7cfff58'));
 box();c.clip(new Path2D(panel));
 path('M-1382 -11 Q-316 -169 0 0 Q-459 -115 -1382 129 M7 -8 Q215 -68 1176 -190 L763 -92Z','#f9e9ff28');
 path('M-853 -560 Q-486 -309 -387 -38 L-272 -50 -357 -163 -244 -57 -21 -7Z','#ffe9d014');
 stroke('M-660 -731 Q-97 -392 0 0','#252346',18);
 stroke('M-660 -731 Q-97 -392 0 0','#6c6690',10);
 stroke('M-648 -731 Q-87 -392 7 0','#f4f1ed',4);
 stroke('M-644 -731 Q-83 -392 11 0','#a1f3ff6b',6);
 for(const [x,y,r,s,b,h] of glassDust){
   const X=x*1990-1111,Y=-y*459+17+sin(t*2+8*r)*1.1;
   lens(X,Y,1.28+r**5*12,1+s*.6,-.5+b);
   if(s>.89)glint(X,Y,2+8*cos(t*2+12*h)**8);
 }
 for(const [start,offset] of [[8.04,86],[8.76,37],[9.3,100]]){
   const v=cue(t,start,start+.92);
   if(v<1){
     const y=-460*(1-v);
     let x=.35*y+offset*(1-v)+.00055*y**2;
     stroke(`M${x-14} ${y-220} Q${x-42} ${y-143} ${x} ${y}`,'#ebe6ff59',3);
     lens(x,y,12+12*v,1.6,.1)
   }
 }
 pop();
 stroke(panel,'#30294ec7',15);
 stroke(panel,grad(-816,0,712,0,'#ffbd72','#fffce7','#c4efff','#f6daff','#98d7ff'),6.3);
 stroke('M-1360 179 Q-540 -144 0 -17 Q712 -46 1200 -106','#efe5ff99',2);
 for(const x of [-940,-867,-728,-506,-367,-334,256,385,689,713,836]){
   const y=x<0?.221*x+.000237*x*x:-.025*x-.000041*x*x;
   lens(x,y+4,7+10*sin(x)**2,1.1+.35*sin(t*2+x))
 }
 path('M-25 -19 L23 -19 27 4 Q5 21 -30 6Z',grad(-29,0,26,0,'#bc8060','#ffebc2','#352c50','#7179a4','#c3e4ff'),'#24203d',2);
 if(dt>=0)lens(0,11,13,1+exp(-23*dt)*2);
 hanging(t);
 glint(-391,-47,12+9*sin(2*t));glint(327,-12,4+19*cos(3*t)**8,'#ecfcff');
 box();c.globalCompositeOperation='screen';
 halo(-460,-44,520,'#ffb44955','#fd9c422d');halo(462,-98,514,'#5496ff49','#7ab3f521');
 pop();pop()
}
