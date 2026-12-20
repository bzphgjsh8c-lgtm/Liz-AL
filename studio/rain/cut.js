function film(t){
 c.lineJoin=c.lineCap='round';
 if(t<4||t>=16){
   const last=t>=16;
   let u=last?t-16:t;
   city(t,0,last?1.12-u*.025:1.015+u*.019,0,0);
   rain(t,clamp(1-t*.1));
   streetPair(t,last);
   rain(t,clamp(.95-t*.12),true);
 }else if(t<8){
   city(t,2,1.35,-100-18*(t-4),-112);
   bokeh(t,(t-4)*-18,32,.7);rain(t,.5-.08*(t-4));
   tracking(t);
   rain(t,clamp(.85-t*.107),true);
 }else if(t<11.75){
   city(t,4,1.55,170,-150);
   bokeh(t,(t-9.5)*-38,106,1.24);
   macro(t);
 }else{
   city(t,4,1.4,90,-155);bokeh(t,18*(t-14),68,1.07);
   dialogue(t);
 }
 dust(t);finish(t);
 letters(t);
 rect(0,0,W,H,'rgba(12,12,32,'+(1-cue(t,0,.46)*cue(t,19.99,19.34))+')')
}
function line(text,y,font,colour,spacing=0){
 c.textAlign='center';c.font=font;
 c.letterSpacing=spacing+'px';
 c.fillStyle=colour;
 c.shadowColor='#0c0a24';c.shadowBlur=9;c.shadowOffsetY=3;
 c.fillText(text,960+spacing/2,y);c.shadowBlur=0;c.shadowOffsetY=0;
}
function letters(t){
 for(const [a,b,ko,vi] of [[12.25,13.9,'비 그쳤어.','Mưa tạnh rồi mà.'],[14.55,15.8,'알아.','Tớ biết.']]){
   if(t<a||t>b)continue;
   box();c.globalAlpha=cue(t,a,a+.13)*cue(t,b,b-.15);
   rect(0,634,W,446,grad(0,634,0,1080,'#110c2800','#100c2759','#100c27c5'));
   line(ko,910,'50px "Noto Serif CJK KR"','#fff4dc',2);
   line(vi,981,'500 47px "Noto Sans"','#ffffff',.3);pop()
 }
 if(t>16.38){
   box();c.globalAlpha=cue(t,16.38,17.47)*cue(t,19.62,19.2);
   rect(0,0,W,472,grad(0,0,0,472,'#110d2abf','#100d3252','#110c2800'));
   c.translate(0,12*(1-cue(t,16.38,17.78)));
   line('비가 그친 뒤',189,'94px "Noto Serif CJK KR"','#fff5e3',12);
   line('SAU CƠN MƯA',258,'400 32px "Noto Sans"','#ffebc8',11);
   stroke('M670 245 H771 M1149 245 H1250','#ffd9aebf',1.4);
   glint(1250,245,6+3*cos(4*t));pop()
 }
}
