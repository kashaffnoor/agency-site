// Raabta globe: the Raabta dot travels between cities and connects them.
// Edit the cities in C and the order in ROUTE.
(function(){
const LAND="106:|111:|116:00000000080000000000000000000|121:0000000008000000000000000000000|126:00000000060000000000000000000000|131:000000000380000000000000000000000|136:0000000000e00000000000000000000000|140:00000000007000000000000000000000010|145:00000000001c0000000000000000000000040|149:00000000000f00000000000000000000010060|153:000000000007c00000000000000000000010010|157:000000000003f8000000000000000000000e0010|161:000000000000fe0000000000000000000001f0000|165:0000000000007fc0000000100000000000803f0000|168:0000000000001ff00000000f80000000003c1fe000|171:0000000000001ff800000003f0000000000ffffc000|175:00000000000007fe00000000fe0000000001ffffc000|178:00000000000003ff800000007f80000000007ffff8000|180:00000000000001ffc00000007fc0000000003ffffe000|183:00000000000000fff80000001ff83000000007ffff0000|185:00000000000000fffe0000000ffe1800000001ffff80000|188:000000000000007fff80000007ff06000000000ffff0000|190:000000000000003fffc0000007ffc38000000001fff00000|192:000000000000007fffe0000003fff8e0000000007fdc0001|193:00000000000000fffff0000001fffc20000000000b8c00000|195:00000000000000fffff80000007ffe080000000000e200000|196:00000000000000fffffc0000003fff0000000000000100000|197:00000000000000fffffe0000003fff00000000000200100000|198:00000000000001ffffff0000003fff80000000038001f00000|199:00000000000001ffffff0000003fff80000000000000fa0000|200:00000000000001fffffe0000003fffc0000000060b01f00000|200:00000000000001ffffe00000007fffe00000000c7b06840000|200:00000000000001ffff800000007ffff00000001c7804000000|200:00000000000000ffff000000007ffff80000001c7c50000000|200:000000000000007fff000000003ffffc000000281800000000|199:000000000000007ffe00000121fffffc000000d81800000000|199:000000000000007fe0000007fffffffe000080100080000000|198:000000000000067f8000000ffffffffe000500401000000000|197:000000000000087d0000001ffffffffc000c00880000000000|195:00000000000030280000007fffffff8000380178280000000|194:000000000000f000000000fffffffee0007003f0300000000|192:00000000000ba000000001fffffff9f001e00fc080000000|191:00000000003f8000000001fffffff3f803f03f0100000000|189:0000000001f180c0000003ffffffcff807e0fc8000000000|186:0000000001e10c0000000fffffff7fe05fc7f8000000000|184:0000000003c0200000000ffffffcffc1ffffff40000000|182:000000002fc0100000001ffffffbf907fffffe80000000|179:000000005f80600000001fffffcfc3fffffff80000000|176:00000000ff80800000003fffffff7fffffffe0000000|173:00000000fff6000000003fffffffffffffff00000000|170:00000003fffe000000007ff307fffffffffc2000000|166:0000000ffffe00000000ff001fffffffffe0c00000|163:0000001ffffe000000007e003fffffffff1380000|159:0000007ffffc0000000e046ffffffffffd840000|155:000000fffff8000000780b7fffffffff9020000|151:000001fffff8000000f16fefffffffffc00000|147:000001fffff8000003e2783ffffffffe10000|142:000003fffff4000001f7cbfffffffff80000|138:000007fffff000000fffcfffffffffd0000|133:00000fffffe600007ffffffffffffc0000|129:00001fffff8000007ffffffffffff0000|124:00003fffdfe0002dfffffffffffe000|119:00007fff7f0000a3ffffffffffc100|114:0001fffcfc000104fffffffff0300|108:0207ffc3e000083fffffffff060|103:070fff07000005bffffffff060|98:0ffffe0c08003dffffffffe70|92:0ffffe086000fffffffffff|86:4ffffee182037ffffffff8|81:dffffc8f901f3fffffff8|75:9ffd373e007cffffffe|69:1e6e8cfc03015fff90|63:0018e3f0001ffcc0|57:004f0f80047a800|51:005c7e0003c60|45:013bf0001000|39:00ef840200";
const D2R=Math.PI/180;
const pts=[];{let lat=-58;for(const row of LAND.split('|')){const[nS,hx]=row.split(':');const n=+nS;
 if(hx){let bits='';for(const h of hx)bits+=parseInt(h,16).toString(2).padStart(4,'0');
  for(let i=0;i<n;i++)if(bits[i]==='1'){const lon=-180+(i+.5)*360/n;pts.push(vec(lat,lon))}}
 lat+=1.8}}
function vec(la,lo){la*=D2R;lo*=D2R;return[Math.cos(la)*Math.sin(lo),Math.sin(la),Math.cos(la)*Math.cos(lo)]}
const C={isb:['Islamabad',33.7,73.1],dxb:['Dubai',25.2,55.3],ber:['Berlin',52.5,13.4],ams:['Amsterdam',52.37,4.9],lon:['London',51.5,-.1],nyc:['New York',40.7,-74],sfo:['San Francisco',37.77,-122.4],chi:['Chicago',41.9,-87.6],tyo:['Tokyo',35.7,139.7]};
const ROUTE=['isb','dxb','ber','ams','lon','nyc','chi','sfo','tyo','isb'];
for(const k in C)C[k].v=vec(C[k][1],C[k][2]);
const cv=document.getElementById('globe');if(!cv)return;const g=cv.getContext('2d'),sec=cv.parentElement,ht=sec.querySelector('.htext'),routeEl=document.getElementById('route');
let W,H,R,cx0,cy0,dpr;
function fit(){dpr=Math.min(devicePixelRatio||1,2);W=sec.clientWidth;H=sec.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);
 if(W>=1000){R=Math.min(W*.24,H*.4);cx0=W*.74;cy0=H*.5}else{const top=ht.offsetTop+ht.offsetHeight+24,avail=H-top;R=Math.max(120,Math.min(W*.47,avail*1.15));cx0=W/2;cy0=top+R+8}}
let vis=true;new IntersectionObserver(e=>{vis=e[0].isIntersecting}).observe(sec);
fit();addEventListener('resize',fit);if(document.fonts)document.fonts.ready.then(fit);
const slerp=(a,b,t)=>{const d=Math.acos(Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2]));if(d<1e-6)return a;const s1=Math.sin((1-t)*d)/Math.sin(d),s2=Math.sin(t*d)/Math.sin(d);return[a[0]*s1+b[0]*s2,a[1]*s1+b[1]*s2,a[2]*s1+b[2]*s2]};
const ang=(a,b)=>Math.acos(Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2]));
let yaw=73.1*D2R,pitch=0,drag=0,dragV=0;
function rot(v,h=1){let[x,y,z]=v;const cy=Math.cos(yaw+drag),sy=Math.sin(yaw+drag);let x1=x*cy-z*sy,z1=x*sy+z*cy;const cp=Math.cos(pitch),sp=Math.sin(pitch);let y2=y*cp+z1*sp,z2=-y*sp+z1*cp;return[x1*h,y2*h,z2*h]}
const scr=p=>[cx0+p[0]*R,cy0-p[1]*R];
const visible=p=>p[2]>=0||(p[0]*p[0]+p[1]*p[1])>1;
// legs
const legs=[];for(let i=0;i<ROUTE.length-1;i++){const a=C[ROUTE[i]],b=C[ROUTE[i+1]],d=ang(a.v,b.v);legs.push({a,b,d,dur:1400+d*1300})}
let leg=0,t0=performance.now(),phase='fly',done=[],arrive=[];
const PAUSE=900;
function target(){const L=legs[leg],m=slerp(L.a.v,L.b.v,.5);const la=Math.asin(m[1]),lo=Math.atan2(m[0],m[2]);return[lo,(32*D2R)-la]}
function arcPts(L,t1){const out=[],n=Math.max(16,Math.round(L.d*40));const k=Math.min(.26,.06+L.d*.13);for(let i=0;i<=n*t1;i++){const t=i/n;const v=slerp(L.a.v,L.b.v,t);out.push(rot(v,1+k*Math.sin(Math.PI*t)))}
 if(t1<1){const v=slerp(L.a.v,L.b.v,t1);out.push(rot(v,1+k*Math.sin(Math.PI*t1)))}return out}
function strokeArc(P,color,w){g.strokeStyle=color;g.lineWidth=w;g.beginPath();let pen=false;for(const p of P){if(!visible(p)){pen=false;continue}const[x,y]=scr(p);if(!pen){g.moveTo(x,y);pen=true}else g.lineTo(x,y)}g.stroke()}
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
// drag to spin
let dx=null;cv.addEventListener('pointerdown',e=>{dx=e.clientX;cv.setPointerCapture(e.pointerId)});
cv.addEventListener('pointermove',e=>{if(dx===null)return;dragV=(e.clientX-dx)*.005;drag+=dragV;dx=e.clientX});
const up=()=>{dx=null};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
function frame(now){
 if(!vis&&!reduce){requestAnimationFrame(frame);return}
 // timing
 let L=legs[leg],el=now-t0,tt=0;
 if(phase==='fly'){tt=Math.min(1,el/L.dur);if(tt>=1){phase='pause';t0=now;done.push(leg);arrive.push({c:L.b,t:now});routeEl.textContent=L.b[0]}}
 else if(el>PAUSE){leg=(leg+1)%legs.length;if(leg===0)done=[];phase='fly';t0=now;L=legs[leg];routeEl.textContent=L.a[0]+' → '+L.b[0]}
 if(reduce){done=legs.map((_,i)=>i);phase='pause'}
 // rotate toward the active leg
 const[ty,tp]=target();let dy=((ty-yaw+Math.PI*3)%(Math.PI*2))-Math.PI;yaw+=dy*.035;pitch+=(tp-pitch)*.035;
 if(dx===null){drag*=.96}
 g.clearRect(0,0,W,H);
 // atmosphere glow
 let gr=g.createRadialGradient(cx0,cy0,R*.92,cx0,cy0,R*1.35);gr.addColorStop(0,'rgba(232,69,111,.45)');gr.addColorStop(.35,'rgba(101,0,31,.22)');gr.addColorStop(1,'rgba(101,0,31,0)');
 g.fillStyle=gr;g.beginPath();g.arc(cx0,cy0,R*1.35,0,7);g.fill();
 // sphere body
 gr=g.createRadialGradient(cx0,cy0-R*.55,R*.1,cx0,cy0,R);gr.addColorStop(0,'#2a0a10');gr.addColorStop(.6,'#120607');gr.addColorStop(1,'#070404');
 g.fillStyle=gr;g.beginPath();g.arc(cx0,cy0,R,0,7);g.fill();
 // land dots
 const ds=Math.max(.9,R/260);
 for(const v of pts){const p=rot(v);if(p[2]<0)continue;const[x,y]=scr(p);if(y>H+4)continue;
  g.fillStyle=`rgba(242,239,237,${.12+p[2]*.7})`;g.fillRect(x-ds/2,y-ds/2,ds*1.1,ds*1.1)}
 // rim light
 gr=g.createLinearGradient(0,cy0-R,0,cy0+R*.2);gr.addColorStop(0,'rgba(255,170,180,.95)');gr.addColorStop(.25,'rgba(232,69,111,.8)');gr.addColorStop(1,'rgba(232,69,111,0)');
 g.strokeStyle=gr;g.lineWidth=2.2;g.beginPath();g.arc(cx0,cy0,R,0,7);g.stroke();
 gr=g.createRadialGradient(cx0,cy0,R*.8,cx0,cy0,R);gr.addColorStop(0,'rgba(232,69,111,0)');gr.addColorStop(1,'rgba(232,69,111,.22)');g.fillStyle=gr;g.beginPath();g.arc(cx0,cy0,R,0,7);g.fill();
 // finished arcs
 g.lineCap='round';
 for(const i of done)strokeArc(arcPts(legs[i],1),'rgba(232,69,111,.55)',1.6);
 // active arc + travelling dot
 if(phase==='fly'&&!reduce){const e=ease(tt),P=arcPts(L,e);strokeArc(P,'rgba(255,120,140,.95)',2.4);
  const h=P[P.length-1];if(visible(h)){const[x,y]=scr(h);g.save();g.shadowColor='#e8456f';g.shadowBlur=24;g.fillStyle='#e8456f';g.beginPath();g.arc(x,y,6.5,0,7);g.fill();g.restore();
   g.fillStyle='#fff';g.beginPath();g.arc(x,y,2.6,0,7);g.fill()}}
 // cities
 const seen=new Set([L.a,...done.map(i=>legs[i].b),...done.map(i=>legs[i].a)]);
 for(const c of seen){const p=rot(c.v);if(p[2]<0)continue;const[x,y]=scr(p);
  g.fillStyle='#f5f1f0';g.beginPath();g.arc(x,y,3,0,7);g.fill();g.strokeStyle='rgba(232,69,111,.9)';g.lineWidth=1.5;g.beginPath();g.arc(x,y,6,0,7);g.stroke();
  if(c===C.isb){const k=(now%2000)/2000;g.strokeStyle=`rgba(232,69,111,${1-k})`;g.beginPath();g.arc(x,y,6+k*22,0,7);g.stroke()}}
 // arrival ripples + labels
 arrive=arrive.filter(a=>now-a.t<2400);
 for(const a of arrive){const p=rot(a.c.v);if(p[2]<0)continue;const[x,y]=scr(p),k=(now-a.t)/2400;
  g.strokeStyle=`rgba(255,255,255,${.8*(1-k)})`;g.lineWidth=1.5;g.beginPath();g.arc(x,y,6+k*34,0,7);g.stroke();
  g.globalAlpha=Math.min(1,(1-k)*2);g.font='700 11px "Plus Jakarta Sans", sans-serif';g.textAlign='center';g.fillStyle='#fff';g.fillText(a.c[0].toUpperCase(),x,y-16);g.globalAlpha=1}
 {const p=rot(C.isb.v);if(p[2]>0){const[x,y]=scr(p);g.font='700 10px "Plus Jakarta Sans", sans-serif';g.textAlign='left';g.fillStyle='rgba(242,239,237,.85)';g.fillText('RAABTA HQ',x+12,y+4)}}
 if(!reduce)requestAnimationFrame(frame)}
requestAnimationFrame(frame);
})();
