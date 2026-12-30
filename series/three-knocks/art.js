// Draws every frame of THREE KNOCKS on a 1080x1920 canvas. draw(ep, t) is pure: same input, same picture.
const W=1080,H=1920,cv=document.getElementById('c'),X=cv.getContext('2d',{alpha:false});
let c=X;const TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-(1-cl(x))**3,lerp=(a,b,t)=>a+(b-a)*t;
const rnd=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const lin=(x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,k])=>g.addColorStop(o,k));return g};
const rad=(x,y,r,...s)=>{const g=c.createRadialGradient(x,y,0,x,y,r);s.forEach(([o,k])=>g.addColorStop(o,k));return g};
const box=(x,y,w,h,f)=>{c.fillStyle=f;c.fillRect(x,y,w,h)};
const rr=(x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}};
const poly=(p,f)=>{c.beginPath();p.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();if(f){c.fillStyle=f;c.fill()}};
const circ=(x,y,r,f)=>{c.beginPath();c.arc(x,y,r,0,TAU);if(f){c.fillStyle=f;c.fill()}};
const ell=(x,y,a,b,f,r=0)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,TAU);if(f){c.fillStyle=f;c.fill()}};
const P=(d,f)=>{const p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}return p};
const glow=(x,y,r,col,a=1)=>{c.save();c.globalCompositeOperation='screen';c.globalAlpha=a;c.fillStyle=rad(x,y,r,[0,col],[1,'rgba(0,0,0,0)']);c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const txt=(s,x,y,sz,f,w=800,al='center',fam='Inter')=>{c.font=`${w} ${sz}px ${fam}`;c.textAlign=al;c.textBaseline='middle';c.fillStyle=f;c.fillText(s,x,y)};

// ---------- people ----------
const LOOK={
 clark:{skin:'#cf9a7b',sh:'#84503f',hair:'#15110f',hl:'#3a302c',eye:'#5fa6d6',m:1},
 evelyn:{skin:'#f0cdb9',sh:'#b98272',hair:'#3d271f',hl:'#6d4836',eye:'#6d8a7a',lip:'#93343a'},
 mara:{skin:'#a86f4e',sh:'#6d3f30',hair:'#17131b',hl:'#3b3347',eye:'#4a2d1d',lip:'#8d3a3c'},
 adrian:{skin:'#deb08e',sh:'#986450',hair:'#a98249',hl:'#dfc083',eye:'#7f97a8',m:1},
 eleanor:{skin:'#e8bfa6',sh:'#a8786a',hair:'#b9bcc6',hl:'#eef0f5',eye:'#4f7f96',lip:'#94353c',old:1},
 guard:{skin:'#8a5a40',sh:'#56342a',hair:'#141013',hl:'#2c2529',eye:'#2d1c14',m:1},
};
const MOOD={ // brow inner lift, brow outer, lid openness, mouth curve
 calm:[0,0,1,0],fear:[-15,5,1.22,-6],weak:[-10,4,.5,-4],stern:[13,-2,.85,-4],soft:[-7,0,.9,7],tired:[-5,4,.68,-4],hurt:[-15,7,.84,-8],
 cold:[8,-6,.74,-1],smile:[-2,-5,.86,14],angry:[19,-7,1.05,-9],cry:[-19,9,.84,-11],sad:[-14,6,.8,-8]};
const OUT={suit:{clark:'#d9dde4',evelyn:'#d9dde4',mara:'#d9dde4',adrian:'#262d3d',eleanor:'#2a2337',guard:'#101218'},beard:'#6f7681',coat:{clark:'#2c3a44',eleanor:'#4c1d2c'},tux:'#0f1118',gown:{evelyn:'#8d1830',mara:'#1c5a56'},shirt:'#35506b',sweater:{evelyn:'#a88f78',mara:'#4c5c78'},jacket:{evelyn:'#43505c',mara:'#6b4a2e'}};
function shade(h,k){const n=parseInt(h.slice(1),16),f=v=>Math.round(cl(k<0?v*(1+k):v+(255-v)*k,0,255));return`rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`}
function torso(q,L,rim){
 const o=q.look,base=q.duty?'#d9dde4':typeof OUT[o]=='string'?OUT[o]:(OUT[o]||{})[q.who]||'#333a48',w=L.m?338:268,ny=L.m?214:196;
 const bare=o=='gown';
 const body=new Path2D(`M${-w} 1300 C${-w-14} 720 ${-w-6} 470 ${-w+34} 400 C${-w+80} 340 -150 312 -84 ${ny+42} L84 ${ny+42} C150 312 ${w-80} 340 ${w-34} 400 C${w+6} 470 ${w+14} 720 ${w} 1300Z`);
 c.fillStyle=bare?L.skin:base;c.fill(body);c.save();c.clip(body);
 if(bare){
  c.fillStyle=L.sh;c.globalAlpha=.55;c.fillRect(20,150,500,1200);c.globalAlpha=1;
  P(`M${-w-30} 1300 L${-w-30} 560 C-210 500 -160 470 -128 430 C-96 520 -44 566 0 580 C44 566 96 520 128 430 C160 470 210 500 ${w+30} 560 L${w+30} 1300Z`,base);
  P(`M20 575 C60 560 100 510 128 430 C160 470 210 500 ${w+30} 560 L${w+30} 1300 L60 1300Z`,shade(base,-.4));
  c.lineWidth=9;c.strokeStyle=base;for(const s of[-1,1]){c.beginPath();c.moveTo(s*128,440);c.lineTo(s*112,300);c.stroke()}
  c.fillStyle='#ffe9b0';for(let i=-6;i<=6;i++)circ(i*13,322-Math.abs(i)*7+42,4.5,'#ffe9b0');
 }else{
  P(`M40 200 C70 500 30 800 80 1300 L520 1300 L520 200Z`,shade(base,-.38));
  if(o=='suit'&&(q.duty||['clark','evelyn','mara'].includes(q.who))){
   const ac=L.m?'#1b2a4a':'#54161f';
   P(`M${-w-20} 480 C${-w+30} 400 -230 350 -165 330 L-205 470 L${-w+40} 620 L${-w-20} 640Z`,ac);P(`M${w+20} 480 C${w-30} 400 230 350 165 330 L205 470 L${w-40} 620 L${w+20} 640Z`,shade(ac,-.35));
   P('M-112 214 C-70 300 70 300 112 214 L150 318 C90 392 -90 392 -150 318Z',ac);
   if(L.m){c.lineWidth=26;c.strokeStyle=lin(-150,0,150,0,[0,'#e8ecf2'],[.35,'#8d95a3'],[.55,'#dfe4ea'],[1,'#4b5261']);c.beginPath();c.moveTo(-134,262);c.bezierCurveTo(-80,352,80,352,134,262);c.stroke()}
   else for(let i=0;i<5;i++)for(const k of[-1,1]){c.save();c.translate(k*(62+i*17),318-i*13);c.rotate(k*-.35);box(-5,-17,10,34,k<0?'#e9edf2':'#a9aeb9');c.restore()}
   c.strokeStyle='rgba(60,66,84,.55)';c.lineWidth=4;c.beginPath();c.moveTo(-6,372);c.lineTo(-6,1300);c.moveTo(8,372);c.lineTo(8,1300);c.moveTo(-205,470);c.bezierCurveTo(-150,560,-70,540,-10,600);c.moveTo(205,470);c.bezierCurveTo(150,560,70,540,14,600);c.stroke();
   rr(-200,520,104,36,7,'#1a2230');for(let i=0;i<3;i++){circ(-176+i*28,538,6,'#7fe0ff')}glow(-148,538,70,'#38b8ff',.5);
   P('M-148 584 l12 26 58 -20 -40 34 -14 4 -16 34 -16 -34 -14 -4 -40 -34 58 20Z','#8b93a1');
  }else if(o=='suit'||o=='tux'){
   if(q.who=='eleanor')P('M-84 240 L0 470 L84 240Z',L.skin);
   else{P('M-92 236 L0 640 L92 236Z','#e9ecf2');P('M10 330 L0 640 L92 236Z','#a9b0c0');}
   if(o=='tux'){P('M0 306 L-62 276 L-62 340Z','#08090d');P('M0 306 L62 276 L62 340Z','#08090d');circ(0,308,12,'#1b1d26')}
   else if(q.who!='eleanor')P('M-20 292 L20 292 L12 330 L30 560 L0 610 L-30 560 L-12 330Z',q.who=='adrian'?'#7e1f2b':'#0b0c10');
   P('M-98 232 L-170 300 L-150 420 L-190 430 L0 760 L-10 560Z',shade(base,.12));P('M98 232 L170 300 L150 420 L190 430 L0 760 L10 560Z',shade(base,-.18));
   if(q.who=='eleanor')for(let i=-5;i<=5;i++)circ(i*17,300-Math.abs(i)*9+52,8,'#f4efe6');
   if(q.who=='adrian'&&o=='suit')P('M-215 430 l14 28 31 4 -23 21 6 31 -28 -15 -28 15 6 -31 -23 -21 31 -4Z','#e6c15a');
  }else if(o=='coat'){
   P('M-84 240 L0 430 L84 240Z',q.who=='clark'?'#1a2027':L.skin);
   P(`M-96 206 L-210 300 L-176 520 L0 800 L-30 520 L-96 330Z`,shade(base,.13));P(`M96 206 L210 300 L176 520 L0 800 L30 520 L96 330Z`,shade(base,-.25));
  }else if(o=='shirt'){
   P('M-70 240 L0 400 L70 240Z',L.skin);P('M10 300 L0 400 L70 240Z',L.sh);P('M-92 226 L-140 300 L-60 400 L0 400Z',shade(base,.16));P('M92 226 L140 300 L60 400 L0 400Z',shade(base,-.2));
   box(-3,400,6,900,shade(base,-.5));for(let i=0;i<4;i++)circ(0,470+i*120,7,'#dfe6ee');
  }else if(o=='jacket'){
   P('M-90 240 L-40 1300 L40 1300 L90 240Z','#cfd3da');P('M10 240 L20 1300 L40 1300 L90 240Z','#8f97a6');P('M-96 220 L-180 320 L-90 430 L-46 420Z',shade(base,.14));P('M96 220 L180 320 L90 430 L46 420Z',shade(base,-.2));
  }else if(o=='sweater'){
   P('M-118 262 C-70 372 70 372 118 262 L140 296 C80 420 -80 420 -140 296Z',shade(base,.14));
  }else{c.strokeStyle='#3c424c';c.lineWidth=16;for(const s of[-1,1]){c.beginPath();c.moveTo(s*120,300);c.lineTo(s*170,1300);c.stroke()}P('M-120 262 C-70 350 70 350 120 262 L140 300 C80 400 -80 400 -140 300Z','#4e545e')}
 }
 c.lineWidth=20;c.strokeStyle=rim;c.globalAlpha=.75;c.stroke(body);c.restore();
}
function hairBack(q,L){
 if(q.who=='evelyn'){
  const up=true;
  if(up){P('M-150 -60 C-170 -260 170 -260 150 -60 C160 60 120 150 90 170 L-90 170 C-120 150 -160 60 -150 -60Z',L.hair);P('M-128 60 C-190 110 -176 190 -120 176 C-60 210 80 200 118 176 C176 170 190 110 132 50Z',L.hair);ell(86,150,62,56,L.hair);ell(76,136,30,24,L.hl)}
  else{P('M-158 -70 C-190 -290 190 -290 162 -60 C196 90 170 170 214 300 C230 400 170 470 120 470 L-128 470 C-190 450 -224 380 -200 280 C-172 160 -190 60 -158 -70Z',L.hair)}
 }
 if(q.who=='mara')P('M-166 -40 C-190 -290 190 -290 166 -40 C176 60 180 130 168 196 C110 226 -110 226 -168 196 C-180 130 -176 60 -166 -40Z',L.hair);
 if(q.who=='eleanor'){P('M-146 -30 C-176 -270 176 -270 146 -30 L110 110 L-110 110Z',L.hair);ell(0,-230,96,66,L.hair);ell(-16,-246,56,28,L.hl)}
 if(q.who=='clark'&&q.look=='beard')P('M-150 -60 C-180 -270 180 -270 150 -60 C168 60 158 160 138 210 L-138 210 C-158 160 -168 60 -150 -60Z',L.hair);
}
function hairFront(q,L,f){
 const g=(a,b)=>{P(a,L.hair);if(b)P(b,L.hl)};
 if(q.who=='clark'){
  g(`M-146 30 C-176 -110 -168 -226 -96 -252 C-70 -286 -10 -266 14 -282 C70 -296 150 -250 156 -176 C176 -110 158 -30 146 30 C140 -16 134 -52 122 -84 C112 -60 100 -52 92 -48 C96 -80 84 -104 ${62+f} -126 C${60+f} -92 ${40+f} -66 ${22+f} -52 C${30+f} -90 ${10+f} -116 ${-16+f} -128 C-30 -104 -66 -84 -84 -60 C-84 -84 -92 -92 -104 -100 C-126 -66 -138 -20 -146 30Z`,`M-112 -160 C-90 -226 -20 -250 40 -244 C0 -226 -40 -196 -56 -140 C-76 -128 -100 -138 -112 -160Z M66 -236 C110 -224 136 -186 134 -140 C118 -176 96 -206 66 -236Z`);
  c.strokeStyle=L.hair;c.lineWidth=5;c.lineCap='round';for(const[a,b,e,d]of[[-30,-130,-52,-34],[30,-130,2,-22],[70,-124,88,-24],[-90,-240,-128,-268],[40,-272,66,-306],[120,-244,158,-262]]){c.beginPath();c.moveTo(a+f*.6,b);c.quadraticCurveTo(a+f*.6+12,(b+d)/2,e+f*.6,d);c.stroke()}
  c.strokeStyle=L.hl;c.lineWidth=4;for(let i=0;i<6;i++){c.beginPath();c.moveTo(-20+i*28,-248+i*7);c.quadraticCurveTo(10+i*26,-200,-6+i*26,-142);c.stroke()}
 }
 if(q.who=='evelyn'){
  if(true)g(`M-144 0 C-176 -160 -120 -246 0 -246 C120 -246 176 -160 144 0 C134 -70 110 -130 ${40+f} -162 C-20 -120 -110 -110 -144 0Z`,'M-116 -110 C-96 -190 -40 -216 20 -218 C-20 -190 -70 -160 -116 -110Z M50 -212 C96 -200 128 -160 128 -104 C108 -150 84 -186 50 -212Z');
  c.strokeStyle=L.hair;c.lineCap='round';for(const[a,b,m,n,e,d,w]of[[-134,-40,-168,40,-146,132,9],[-126,-30,-140,60,-168,150,5],[134,-40,170,50,140,140,8],[128,-20,136,60,166,120,4],[-60,-232,-96,-262,-130,-240,4],[40,-240,80,-270,118,-240,4],[-20+f,-150,-70+f,-110,-88+f,-40,5]]){c.lineWidth=w;c.beginPath();c.moveTo(a,b);c.quadraticCurveTo(m,n,e,d);c.stroke()}
  if(false);
  else g(`M-144 60 C-182 -150 -120 -250 0 -250 C124 -250 184 -150 148 70 C156 160 178 230 176 330 C128 250 128 90 122 -30 C104 -90 70 -140 ${26+f} -166 C-20 -120 -96 -100 -120 -20 C-126 100 -130 250 -172 330 C-182 230 -156 150 -144 60Z`,'M-122 -100 C-100 -190 -40 -218 16 -222 C-20 -190 -84 -160 -122 -100Z M-150 120 C-146 200 -150 260 -164 300 C-172 240 -164 180 -150 120Z');
 }
 if(q.who=='mara')g(`M-150 110 C-186 -140 -130 -244 0 -248 C130 -244 186 -140 150 110 C136 60 132 -20 124 -70 C70 -76 -30 -84 ${-60+f} -140 C-90 -100 -124 -80 -130 -20 C-134 40 -140 80 -150 110Z`,'M-40 -216 C30 -226 90 -196 112 -130 C70 -170 20 -190 -40 -216Z');
 if(q.who=='adrian'){g(`M-142 40 C-176 -110 -160 -236 -50 -262 C70 -290 172 -226 156 -110 C162 -50 150 10 140 40 C140 -20 128 -70 112 -100 C90 -136 40 -150 ${-40+f} -172 C-70 -150 -106 -130 -118 -90 C-130 -50 -136 0 -142 40Z`,'M-100 -140 C-80 -210 20 -232 90 -196 C20 -206 -50 -190 -72 -142Z');
  c.lineWidth=5;c.lineCap='round';for(let i=0;i<8;i++){c.strokeStyle=i%2?'#7d5c2e':'#efd59c';c.beginPath();c.moveTo(-66+i*24+f*.4,-166+i*7);c.quadraticCurveTo(-30+i*26,-226,40+i*15,-246+i*13);c.stroke()}}
 if(q.who=='eleanor')g(`M-142 -10 C-164 -160 -110 -232 0 -234 C110 -232 164 -160 142 -10 C130 -80 96 -130 ${-10+f} -146 C-70 -140 -126 -90 -142 -10Z`,'M-112 -110 C-90 -180 -30 -204 40 -198 C-20 -180 -70 -156 -112 -110Z');
 if(q.who=='guard')g('M-138 -40 C-150 -170 -110 -216 0 -218 C110 -216 150 -170 138 -40 C130 -90 116 -124 96 -140 L-96 -140 C-116 -124 -130 -90 -138 -40Z');
}
function stubble(f,col){c.fillStyle=col;for(let i=0;i<340;i++){const a=rnd(i)*2-1,y=62+rnd(i+400)*132,x=a*(134-Math.max(0,y-80)*.55)+f*.6;if(Math.abs(x-f*1.1)<44&&y<122&&y>88)continue;c.globalAlpha=.25+.4*rnd(i+90);c.fillRect(x,y,2.6,5)}c.globalAlpha=1}
function face(q,L,t,mouth){
 const f=q.turn*42,md=MOOD[q.mood]||MOOD.calm,jw=L.m?1:.9;
 const head=new Path2D(`M${-138} -60 C${-140} -210 140 -210 138 -60 C140 20 ${134*jw} 80 ${104*jw} 128 C${84*jw} 166 ${46*jw} 196 ${f*.5} 200 C${-46*jw} 196 ${-84*jw} 166 ${-104*jw} 128 C${-134*jw} 80 -140 20 -138 -60Z`);
 for(const s of[-1,1]){if(s*q.turn>.45)continue;ell(s*138-f*.3,6,22,38,s<0?L.skin:L.sh);if(!L.m&&q.look!='suit'&&q.look!='jacket')circ(s*140-f*.3,52,7,'#ffe4a0')}
 c.fillStyle=L.skin;c.fill(head);c.save();c.clip(head);
 // shadow side, brow and cheek planes
 const sx=34+f*1.1;c.fillStyle=L.sh;P(`M${sx+34} -230 C${sx+52} -110 ${sx+10} -70 ${sx+26} -30 C${sx+44} 6 ${sx+62} 30 ${sx+42} 70 C${sx+20} 110 ${sx+34} 150 ${sx-20} 210 L300 210 L300 -230Z`,L.sh);
 if(L.m){c.globalAlpha=.34;P(`M-140 24 C-116 44 -96 66 ${-70+f} 118 C-84 122 -112 130 -140 90Z`,L.sh)}else{c.fillStyle=rad(-70+f,52,62,[0,'rgba(196,84,78,.34)'],[1,'rgba(196,84,78,0)']);c.fillRect(-160,-20,200,150)}c.globalAlpha=.45;c.fillStyle=rad(-70+f*.6,-110,120,[0,'rgba(255,238,220,.6)'],[1,'rgba(255,238,220,0)']);c.fillRect(-190,-230,240,240);c.fillStyle=rad(-76+f,30,46,[0,'rgba(255,238,220,.6)'],[1,'rgba(255,238,220,0)']);c.fillRect(-150,-20,140,100);c.globalAlpha=.5;P(`M-140 -110 L140 -110 L140 -78 C60 -98 -60 -98 -140 -78Z`,L.sh);c.globalAlpha=1;
 if(q.who=='clark'&&q.look!='suit'||q.who=='guard'){c.globalAlpha=q.look=='beard'?.95:.24;P(`M-142 10 C-120 40 -112 70 ${-70+f} 74 C${-40+f} 62 ${40+f} 62 ${70+f} 74 C112 70 124 40 142 10 L142 240 L-142 240Z`,L.hair);c.globalAlpha=1;if(q.look!='beard')stubble(f,L.hair);else P(`M${-40+f} 106 C${-20+f} 92 ${20+f} 92 ${40+f} 106 C${24+f} 134 ${-24+f} 134 ${-40+f} 106Z`,L.sh)}
 if(L.old){c.strokeStyle=L.sh;c.lineWidth=4;c.globalAlpha=.7;for(const s of[-1,1]){c.beginPath();c.moveTo(s*30+f,58);c.quadraticCurveTo(s*56+f,80,s*50+f,108);c.stroke();c.beginPath();c.moveTo(s*40+f,18);c.quadraticCurveTo(s*62+f,28,s*86+f,16);c.stroke()}c.globalAlpha=1}
 // eyes
 const bl=(t*.37+q.x*3+q.who.length*.21)%1.35,blink=bl<.05?Math.abs(bl-.025)/.025:1,gz=q.turn*9+Math.sin(t*.7+q.x*9)*2;
 for(const s of[-1,1]){
  const far=s*q.turn>0?1-.24*Math.abs(q.turn):1,x=s*60*far+f,w=35*far,h=17*md[2]*blink,y=-14;
  const eye=new Path2D(`M${x-w} ${y+3} C${x-w*.5} ${y-h*1.25} ${x+w*.5} ${y-h*1.25} ${x+w} ${y} C${x+w*.5} ${y+h*.85} ${x-w*.5} ${y+h*.85} ${x-w} ${y+3}Z`);
  c.fillStyle=s>0?'#c9c6cc':'#f3efec';c.fill(eye);c.save();c.clip(eye);
  circ(x+gz,y-1,15.5,shade(L.eye,-.35));circ(x+gz,y,12.5,L.eye);circ(x+gz,y-1,7,'#0c0a10');circ(x+gz-5,y-6,4.2,'#fff');c.globalAlpha=.55;circ(x+gz+4,y+5,3.4,shade(L.eye,.5));c.globalAlpha=1;
  c.globalAlpha=.4;c.fillStyle='#1c1220';c.fillRect(x-w,y-h*1.2,2*w,h*.55);c.restore();
  c.strokeStyle='#1d1216';c.lineWidth=L.m?6:8;c.lineCap='round';c.beginPath();c.moveTo(x-w-(s<0&&!L.m?6:0),y+(blink<.5?4:3)-(s<0&&!L.m?5:0));c.bezierCurveTo(x-w*.5,y-h*1.25,x+w*.5,y-h*1.25,x+w+(s>0&&!L.m?6:0),y-(s>0&&!L.m?5:0));c.stroke();
  c.strokeStyle=L.sh;c.lineWidth=3.5;c.beginPath();c.moveTo(x-w*.8,y-h*1.1-9);c.quadraticCurveTo(x,y-h*1.25-16,x+w*.8,y-h*1.1-9);c.stroke();
  if(q.mood=='cry'||q.mood=='weak'||q.mood=='tired'){c.globalAlpha=.35;c.strokeStyle=q.mood=='cry'?'#c43d3d':'#5d2f3c';c.lineWidth=7;c.beginPath();c.moveTo(x-w*.7,y+h*.8+4);c.quadraticCurveTo(x,y+h+9,x+w*.7,y+h*.8+3);c.stroke();c.globalAlpha=1}
  // brows: xi inner end
  const xi=x-s*w*.95,xo=x+s*w*1.12,yb=y-(L.m?38:44)-md[2]*5;c.fillStyle=q.who=='eleanor'?'#8b8d98':q.who=='adrian'?'#6f5029':L.hair;const th=L.m?19:9;
  c.beginPath();c.moveTo(xi,yb+md[0]*.9);c.quadraticCurveTo(x+s*4,yb-10+md[0]*.1,xo,yb+md[1]+6);c.quadraticCurveTo(x+s*4,yb-10+th+md[0]*.1,xi,yb+md[0]*.9+th);c.fill();
  if(q.mood=='cry'){const p=(t*.32+(s>0?.45:0))%1,ty=y+18+p*150,tx=x-s*4+s*p*10;c.fillStyle='rgba(225,242,255,.35)';c.fillRect(tx-3,y+16,6,ty-y-16);ell(tx,ty,7,11,'rgba(235,247,255,.92)')}
 }
 // nose
 P(`M${4+f*1.1} -10 C${16+f*1.4} 20 ${28+f*1.5} 42 ${30+f*1.35} 54 C${20+f*1.3} 68 ${-4+f*1.3} 66 ${-14+f*1.3} 62 C${2+f*1.3} 56 ${6+f*1.3} 40 ${4+f*1.1} -10Z`,L.sh);
 c.strokeStyle=shade(L.sh,-.35);c.lineWidth=4;c.beginPath();c.moveTo(-20+f*1.3,56);c.quadraticCurveTo(-14+f*1.3,66,-4+f*1.3,62);c.moveTo(24+f*1.3,58);c.quadraticCurveTo(18+f*1.3,66,8+f*1.3,62);c.stroke();
 c.globalAlpha=.4;c.strokeStyle='#ffeede';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(-2+f*1.1,-6);c.lineTo(8+f*1.35,44);c.stroke();c.globalAlpha=1;
 // mouth
 const mx=f*1.15,my=L.m?112:108,mw=(L.m?42:36)-mouth*6,op=mouth*24,cu=-md[3];
 if(op>2)P(`M${mx-mw} ${my+cu*.6} Q${mx} ${my-6-op*.2} ${mx+mw} ${my+cu*.6} Q${mx} ${my+op*1.5+4} ${mx-mw} ${my+cu*.6}Z`,'#3a1218');
 if(op>7){c.save();c.beginPath();c.rect(mx-mw,my-10,2*mw,12+op*.22);c.clip();P(`M${mx-mw*.8} ${my+cu*.5} Q${mx} ${my-6-op*.2} ${mx+mw*.8} ${my+cu*.5} Q${mx} ${my+op} ${mx-mw*.8} ${my+cu*.5}Z`,'#e8e2dd');c.restore()}
 const lip=L.lip||'#9a5a4e';
 P(`M${mx-mw} ${my+cu*.6} Q${mx-12} ${my-15-op*.25} ${mx} ${my-9-op*.25} Q${mx+12} ${my-15-op*.25} ${mx+mw} ${my+cu*.6} Q${mx} ${my-3-op*.2} ${mx-mw} ${my+cu*.6}Z`,lip);
 P(`M${mx-mw*.8} ${my+cu*.5+op*.4} Q${mx} ${my+op*1.35+2} ${mx+mw*.8} ${my+cu*.5+op*.4} Q${mx} ${my+16+op*1.55} ${mx-mw*.8} ${my+cu*.5+op*.4}Z`,L.lip?shade(L.lip,.13):lip);
 if(q.who=='clark'&&q.look!='suit'){c.strokeStyle='#f0b79c';c.lineWidth=5;c.beginPath();c.moveTo(-104+f,-72);c.lineTo(-84+f,-34);c.moveTo(-82+f,14);c.lineTo(-74+f,34);c.stroke()}
 c.restore();return head;
}
function bust(q,t,mouth,rim='#ff7a3c',key='rgba(0,0,0,0)'){
 const L=LOOK[q.who],b=Math.sin(t*1.5+q.x*7)*4;q={turn:0,tilt:0,...q};
 c.save();c.translate(q.x*W,q.y*H+b);c.scale(q.s*1.12,q.s*1.12);
 c.save();c.translate(0,190);c.rotate(q.tilt+Math.sin(t*.9+q.x)*.012);c.translate(0,-190);hairBack(q,L);c.restore();
 P(`M-66 110 L-84 ${L.m?270:256} L0 330 L84 ${L.m?270:256} L66 110Z`,L.skin);P('M-66 150 C-20 236 40 236 66 150 L84 270 L0 330 L-30 300Z',L.sh);
 torso(q,L,rim);
 c.save();c.translate(0,190);c.rotate(q.tilt+Math.sin(t*.9+q.x)*.012+mouth*.012);c.translate(0,-190);
 const h=face(q,L,t,mouth);hairFront(q,L,q.turn*30);
 c.save();c.clip(h);c.lineWidth=13;c.globalAlpha=.8;c.strokeStyle=rim;c.beginPath();c.rect(-300,0,190,400);c.clip();c.stroke(h);c.restore();c.restore();
 c.restore();
}
// back-view or front silhouettes for wide shots
function fig(x,y,s,col='#07080d',o={}){c.save();c.translate(x,y);c.scale(s*(o.flip?-1:1),s);const w=o.walk?Math.sin(o.walk)*16:0;c.fillStyle=col;
 circ(0,-292,25,col);if(o.long)P('M-28 -300 C-30 -335 30 -335 28 -300 L36 -232 L-36 -232Z',col);
 if(o.gown){P('M-34 -250 C-20 -262 20 -262 34 -250 L24 -170 C40 -110 74 -40 86 0 L-86 0 C-74 -40 -40 -110 -24 -170Z',col);P('M-34 -250 L-48 -150 L-38 -148 L-22 -210Z M34 -250 L48 -150 L38 -148 L22 -210Z',col)}
 else{P('M-12 -272 L12 -272 L48 -250 C56 -200 52 -160 54 -130 L40 -128 L36 -190 L'+(o.coat?'44 -70 L-44 -70':'30 -140 L-30 -140')+' L-36 -190 L-40 -128 L-54 -130 C-52 -160 -56 -200 -48 -250Z',col);
  P(`M-32 -150 L-2 -150 L${-6+w} 0 L${-32+w} 0Z M32 -150 L2 -150 L${6-w} 0 L${32-w} 0Z`,col)}c.restore()}

// ---------- places: still(bg) is painted once per shot, live(bg) every frame ----------
const stars=(n,h=H)=>{for(let i=0;i<n;i++){const r=rnd(i+.5);circ(rnd(i)*W,rnd(i+999)*h,r*r*3+.6,`rgba(255,255,255,${.25+r*.7})`)}};
function skyline(y,n,hmax,col,lit,seed=0){for(let i=0;i<n;i++){const w=W/n*1.35,x=i*W/n-20,h=hmax*(.35+.65*rnd(i+seed));box(x,y-h,w,h+900,col);if(lit)for(let a=0;a<w/26-1;a++)for(let b=0;b<h/34-1;b++)if(rnd(i*91+a*7+b*13+seed)>.62)box(x+12+a*26,y-h+16+b*34,12,18,lit)}}
function earth(x,y,r){c.save();circ(x,y,r);c.clip();box(x-r,y-r,2*r,2*r,lin(x-r,y-r,x+r*.6,y+r*.6,[0,'#7cc8ff'],[.3,'#2a74c4'],[.65,'#0c2a5c'],[1,'#030817']));
 c.globalAlpha=.55;for(let i=0;i<26;i++)ell(x-r+rnd(i+50)*2*r,y-r+rnd(i+80)*r*1.3,60+rnd(i)*170,12+rnd(i+9)*26,'#e8f5ff',-.3);c.globalAlpha=.5;for(let i=0;i<7;i++)ell(x-r*.8+rnd(i+5)*1.6*r,y-r*.85+rnd(i+8)*r,70+rnd(i)*100,40+rnd(i+3)*50,'#2f7a55',.5);
 c.globalAlpha=1;c.fillStyle=rad(x-r*.35,y-r*.45,r*1.5,[0,'rgba(0,0,10,0)'],[.6,'rgba(0,0,12,.25)'],[1,'rgba(0,0,12,.95)']);c.fillRect(x-r,y-r,2*r,2*r);c.restore();
 c.save();c.lineWidth=16;c.strokeStyle='rgba(130,205,255,.55)';c.shadowColor='#6cc2ff';c.shadowBlur=60;c.beginPath();c.arc(x,y,r,Math.PI*1.02,Math.PI*1.75);c.stroke();c.restore()}
function station(x,y,s,a=0){c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);
 for(const k of[-1,1])for(let i=0;i<2;i++){box(k*170+(k<0?-170:0),-150+i*180,170,120,'#1f3f78');c.strokeStyle='#8fb4e8';c.lineWidth=3;for(let j=0;j<=5;j++){c.beginPath();c.moveTo(k*170+(k<0?-170:0)+j*34,-150+i*180);c.lineTo(k*170+(k<0?-170:0)+j*34,-30+i*180);c.stroke()}}
 box(-340,-8,680,16,'#aab2bf');rr(-60,-230,120,460,40,lin(-60,0,60,0,[0,'#f2f4f8'],[.5,'#a8b0be'],[1,'#3b4356']));rr(-110,-50,220,100,24,lin(-110,0,110,0,[0,'#dfe4ec'],[1,'#4a5266']));
 for(let i=0;i<5;i++)circ(-26,-180+i*70,10,'#ffd58a');txt('MERIDIAN',0,0,28,'#24304a',900);c.restore()}
function pod(x,y,s,a=0,open=0){c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);
 P('M-150 160 C-190 0 -120 -210 0 -230 C120 -210 190 0 150 160Z',lin(-170,0,170,0,[0,'#e9edf3'],[.45,'#9aa3b1'],[1,'#2d3444']));P('M-164 160 L164 160 L140 214 L-140 214Z','#3a3230');P('M-160 160 L-100 160 L-70 40 L-120 -30Z','rgba(30,20,20,.35)');
 circ(0,-40,74,'#2a3040');circ(0,-40,58,rad(-20,-60,80,[0,'#8fc4e6'],[1,'#12233a']));rr(-54,70,108,58,8,'#e0672f');txt('POD 07',0,100,25,'#fff',900);c.restore()}
function handleArt(cold,t){
 const g=lin(0,0,W,H,[0,cold?'#39414f':'#5a4a4a'],[.5,cold?'#1d232e':'#33262a'],[1,'#0b0d13']);box(0,0,W,H,g);
 c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=2;for(let i=0;i<70;i++){c.beginPath();c.moveTo(0,i*29);c.lineTo(W,i*29+rnd(i)*30-15);c.stroke()}
 for(let i=0;i<8;i++)for(const x of[70,W-70]){circ(x,130+i*240,20,'#0c0e14');circ(x-4,126+i*240,15,'#596273')}
 c.save();c.beginPath();c.rect(150,300,W-300,120);c.clip();for(let i=-2;i<16;i++)poly([[i*90,300],[i*90+45,300],[i*90-15,420],[i*90-60,420]],i%1?'#000':'#d9a02c');c.globalAlpha=.6;box(150,300,W-300,120,'rgba(0,0,0,.35)');c.restore();
 rr(150,450,W-300,250,14,'#cfd3d8');rr(166,466,W-332,218,8,null);c.strokeStyle='#a3241e';c.lineWidth=8;c.stroke();txt('MANUAL RELEASE',W/2,535,74,'#a3241e',900);txt('EXTERIOR ONLY',W/2,620,74,'#17191f',900);
 rr(230,860,W-460,560,40,'#0a0c12');rr(250,880,W-500,520,30,lin(0,880,0,1400,[0,'#12151d'],[1,'#2a303c']));
 for(const x of[300,W-380]){rr(x,920,80,440,20,lin(x,0,x+80,0,[0,'#7a8494'],[.5,'#3e4654'],[1,'#1c212b']))}
 rr(270,1070,W-540,140,70,cold?lin(0,1070,0,1210,[0,'#a6564a'],[.5,'#5c2a26'],[1,'#1f1012']):lin(0,1070,0,1210,[0,'#ffd08a'],[.45,'#ff5a24'],[1,'#8c1a10']));
 if(cold){c.globalAlpha=.75;c.fillStyle='#0d0808';for(let i=0;i<4;i++)rr(405+i*70,1058,56,164,28,'#120a0a');c.globalAlpha=1}}
function hand(x,y,s,skin,sh,a=0,o={}){c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);if(o.sleeve)P('M-120 330 L120 330 L170 1100 L-170 1100Z',o.sleeve);P('M-112 60 C-130 200 -100 300 -108 360 L108 360 C100 290 128 200 112 60Z',skin);P('M20 60 C50 200 30 300 40 360 L108 360 C100 290 128 200 112 60Z',sh);
 for(let i=0;i<4;i++){const l=[150,180,172,130][i];rr(-114+i*58,-l+70,54,l+(o.grip?-20:20),27,i>2?sh:skin);c.strokeStyle=sh;c.lineWidth=5;c.beginPath();c.moveTo(-108+i*58,20);c.lineTo(-66+i*58,20);c.stroke()}
 c.save();c.translate(-118,150);c.rotate(-.75);rr(-30,-130,56,180,28,skin);c.restore();c.restore()}
const RIM={corridor:'#ff6a3c',podinside:'#ffb070',control:'#4aa8ff',wreck:'#5fa8d8',cityblur:'#ff4f8b',gate:'#ffc46b',ballroom:'#ffcf7d',limo:'#7fb4ff',office:'#ffb27a',apartment:'#6f9cff',car:'#5c8dff',museumblur:'#8fc4ff',hangar:'#ffb45e'};
const TINT={corridor:'rgba(150,20,10,.30)',podinside:'rgba(140,60,20,.12)',control:'rgba(10,40,100,.32)',wreck:'rgba(10,45,80,.36)',cityblur:'rgba(50,20,90,.32)',gate:'rgba(40,24,50,.28)',ballroom:'rgba(100,50,10,.15)',limo:'rgba(16,34,86,.34)',office:'rgba(90,40,30,.14)',apartment:'rgba(16,24,80,.36)',car:'rgba(10,16,60,.42)',museumblur:'rgba(16,40,80,.30)',hangar:'rgba(110,55,10,.13)'};
const still={
 corridor(){box(0,0,W,H,'#16090b');const vx=W/2,vy=720;for(let i=9;i>=0;i--){const k=.1+i*i*.017,w=W*k,h=1100*k;poly([[vx-w,vy-h],[vx-w*.72,vy-h*1.25],[vx+w*.72,vy-h*1.25],[vx+w,vy-h],[vx+w,vy+h],[vx+w*.72,vy+h*1.25],[vx-w*.72,vy+h*1.25],[vx-w,vy+h]],null);c.strokeStyle=shade('#7a3028',-.75+.07*(9-i)+.1);c.lineWidth=26*k+6;c.stroke()}
  glow(vx,vy,560,'#ff4a1c',.8);for(const s of[-1,1])for(let i=0;i<4;i++)poly([[vx+s*(250+i*90),vy-330-i*110],[vx+s*(320+i*90),vy-330-i*140],[vx+s*(320+i*90),vy-300-i*138],[vx+s*(250+i*90),vy-306-i*108]],'#ff6a4a')},
 podinside(){box(0,0,W,H,lin(0,0,0,H,[0,'#1c2028'],[.6,'#3b2f2d'],[1,'#120d10']))},
 control(){box(0,0,W,H,'#070d1a');for(let r=0;r<4;r++)for(let i=0;i<3;i++){const x=30+i*350,y=80+r*250;rr(x,y,320,210,8,'#0d2744');c.strokeStyle='#2f86d8';c.lineWidth=3;c.beginPath();for(let k=0;k<=30;k++)c.lineTo(x+10+k*10,y+105+Math.sin(k*.6+i+r*2)*40*rnd(k+r));c.stroke();if((r+i)%3==0)txt('SIGNAL LOST',x+160,y+170,28,'#ff5d4f',800)}glow(W/2,500,800,'#1c5fae',.6)},
 wreck(){box(0,0,W,H,lin(0,0,W,H,[0,'#1c2c3a'],[1,'#05080d']));rr(620,180,380,430,190,'#04070e');c.save();rr(645,205,330,380,165);c.clip();earth(980,640,330);stars(40,500);c.restore();c.strokeStyle='#7f98a8';c.lineWidth=5;for(let r=0;r<9;r++)for(let i=0;i<7;i++){const x=60+i*74,y=150+r*120;for(let k=0;k<4;k++){c.beginPath();c.moveTo(x+k*12,y);c.lineTo(x+k*12+rnd(k+i)*5,y+58);c.stroke()}c.beginPath();c.moveTo(x-8,y+48);c.lineTo(x+46,y+8);c.stroke()}c.lineWidth=18;c.strokeStyle='#10161d';for(let i=0;i<5;i++){c.beginPath();c.moveTo(W,900+i*70);c.bezierCurveTo(800,700+i*90,900,1300,560+i*100,H);c.stroke()}},
 city(sh){box(0,0,W,H,lin(0,0,0,H,[0,'#0a0f26'],[.6,'#3b1d4e'],[1,'#120a1c']));skyline(1240,9,1000,'#141735','#ffcf7d33',3);skyline(1330,6,640,'#0b0d22','#8fd0ff44',9);
  rr(110,250,860,620,16,'#05060a');c.save();rr(132,272,816,576,8);c.clip();screenArt(sh);c.restore();box(480,870,30,480,'#05060a');box(580,870,30,480,'#05060a');
  box(0,1340,W,600,lin(0,1340,0,H,[0,'#2a1a3c'],[1,'#07060d']));c.save();c.globalAlpha=.4;c.translate(0,2210);c.scale(1,-1);rr(132,300,816,560,8,sh.screen=='cleared'?'#5a8ec0':sh.screen=='couple'?'#a87a4a':'#a03038');c.restore();for(let i=0;i<60;i++)box(rnd(i)*W,1350+rnd(i+7)*560,60+rnd(i+3)*180,3,'rgba(255,255,255,.07)')},
 cityblur(){box(0,0,W,H,lin(0,0,0,H,[0,'#0b0e24'],[1,'#2a1238']));for(let i=0;i<46;i++)circ(rnd(i)*W,rnd(i+40)*1300,30+rnd(i+80)*70,['rgba(255,79,139,.20)','rgba(90,170,255,.20)','rgba(255,190,90,.20)'][i%3])},
 memorial(sh){const f=sh.flowers;box(0,0,W,H,f?lin(0,0,0,H,[0,'#6f9ccc'],[.6,'#f3cfa4'],[1,'#8c7a78']):lin(0,0,0,H,[0,'#131a2c'],[.7,'#39415a'],[1,'#10131c']));skyline(1180,10,420,f?'#8d9cba':'#1d2438',f?null:'#ffcf7d33',5);
  box(0,1180,W,800,f?'#a99a90':'#1b202c');if(!f){box(700,900,280,320,'#4a5162');box(670,870,340,40,'#5d657a');fig(840,875,1.75,'#6f7890',{});box(815,300,50,50,'rgba(0,0,0,0)');poly([[888,430],[925,255],[945,262],[920,440]],'#6f7890');txt('ADRIAN COLE',840,985,36,'#e4c98a',800);txt('HE BROUGHT',840,1045,28,'#c9cfdd',600);txt('THEM HOME',840,1085,28,'#c9cfdd',600)}else{box(700,900,280,320,'#7d7a80');box(670,870,340,40,'#8c8990');poly([[770,870],[800,790],[835,870]],'#6d6a70');poly([[850,870],[880,820],[900,870]],'#6d6a70')}
  rr(70,430,520,790,10,f?'#3a3d48':'#0c0f17');txt('MERIDIAN',330,500,54,'#d9dde6',800);for(let i=0;i<19;i++)box(120+(i%2)*225,560+Math.floor(i/2)*38,150+rnd(i)*50,12,'rgba(217,221,230,.45)');
  box(120,1010,420,140,f?'#5b606e':'#1c212d');txt('CLARK HALE',330,1080,56,f?'#fff':'#8d93a3',800);if(!f){c.strokeStyle='#c0322c';c.lineWidth=12;c.lineCap='round';c.beginPath();c.moveTo(130,1030);c.lineTo(530,1130);c.moveTo(530,1036);c.lineTo(136,1126);c.stroke();txt('TRAITOR',330,1195,50,'#c0322c',900)}
  else for(let i=0;i<70;i++){const x=60+rnd(i)*560,y=1200+rnd(i+30)*180;box(x-2,y,4,46,'#3f7048');for(let k=0;k<5;k++)circ(x+Math.cos(k*1.256)*12,y+Math.sin(k*1.256)*12,10,['#fff','#e8566a','#f3c24f','#b78be0'][i%4]);circ(x,y,7,'#f7e08a')}},
 gate(){box(0,0,W,H,lin(0,0,0,H,[0,'#0c1022'],[1,'#1c1420']));rr(220,120,640,1700,320,'#ffcf7d');c.save();rr(245,145,590,1700,295);c.clip();box(0,0,W,H,lin(0,0,0,H,[0,'#ffe9b8'],[1,'#c97b35']));c.restore();box(530,150,20,1700,'#6b3f1c');for(const x of[90,990]){box(x-7,560,14,1400,'#0a0b10');glow(x,540,300,'#ffc46b',.8);circ(x,540,34,'#ffe8b8')}},
 ballroom(){box(0,0,W,H,lin(0,0,0,H,[0,'#2a1712'],[.6,'#6b3c22'],[1,'#1c0e0c']));for(let i=0;i<3;i++){const x=60+i*350;rr(x,360,260,980,130,'#e2ab5c');rr(x+14,374,232,960,116,lin(0,374,0,1330,[0,'#101a3c'],[1,'#3f3560']));c.save();rr(x+14,374,232,960,116);c.clip();skyline(1330,9,330,'#0c1024','#ffcf7daa',i*3);c.restore();box(x+126,374,8,960,'#e2ab5c')}
  for(const[x,y,s]of[[270,170,1],[810,210,.9]]){box(x-3,0,6,y,'#d8a04c');for(let r=0;r<3;r++)for(let i=-5;i<=5;i++){circ(x+i*(34-r*8)*s,y+r*46*s+Math.abs(i)*-4,9*s,'#fff2cc');box(x+i*(34-r*8)*s-1,y+r*46*s,3,26,'#ffd98a')}glow(x,y+40,420,'#ffc56b',.7)}
  c.globalAlpha=.8;for(let i=0;i<9;i++)fig(60+i*124,1500+rnd(i)*40,1.45+rnd(i+4)*.15,'#1a0d0e',{gown:i%2,long:i%2});c.globalAlpha=1;for(let i=0;i<30;i++)circ(rnd(i)*W,300+rnd(i+20)*900,12+rnd(i+8)*36,'rgba(255,215,140,.10)')},
 doorway(){box(0,0,W,H,'#0d0708');const g=lin(0,300,0,1500,[0,'#c4dcff'],[1,'#5f7fc0']);poly([[330,330],[750,330],[750,1420],[330,1420]],g);for(const s of[0,1]){poly(s?[[750,330],[930,250],[930,1560],[750,1420]]:[[330,330],[150,250],[150,1560],[330,1420]],'#3b2216');poly(s?[[775,400],[900,345],[900,900],[775,890]]:[[305,400],[180,345],[180,900],[305,890]],'#54301d')}poly([[330,1420],[750,1420],[1080,1920],[0,1920]],lin(0,1420,0,H,[0,'#7f9fd8'],[1,'#141526']));glow(540,850,800,'#8fb4ff',.5);
  for(let i=0;i<4;i++){fig(40+i*70,1840,2.1,'#080406',{gown:i%2,long:i%2});fig(840+i*75,1850,2.1,'#080406',{gown:(i+1)%2,long:(i+1)%2})}},
 limo(){box(0,0,W,H,lin(0,0,0,H,[0,'#0a1024'],[1,'#141a2e']));for(let i=0;i<34;i++)circ(rnd(i)*W,200+rnd(i+40)*900,20+rnd(i+80)*50,['rgba(120,170,255,.17)','rgba(255,200,120,.17)'][i%2]);P('M-50 1500 L-50 1010 C200 960 330 760 480 750 L1130 750 L1130 1500Z','#07090f');P('M260 990 C360 830 420 800 520 800 L1130 800 L1130 990Z','#1a2540');c.strokeStyle='#5f7db8';c.lineWidth=5;c.beginPath();c.moveTo(-50,1010);c.bezierCurveTo(200,960,330,760,480,750);c.lineTo(1130,750);c.stroke();P('M90 520 C200 130 880 130 990 520 C890 470 800 470 720 520 C640 465 440 465 360 520 C280 470 190 470 90 520Z','#0a0b12');c.strokeStyle='#3f5688';c.lineWidth=4;c.beginPath();c.moveTo(540,220);c.lineTo(360,520);c.moveTo(540,220);c.lineTo(720,520);c.stroke();box(870,470,12,900,'#1b2236')},
 tower(){box(0,0,W,H,lin(0,0,0,H,[0,'#1b3a6b'],[.5,'#e88a5a'],[.8,'#ffd49a'],[1,'#7a4a4a']));glow(300,1050,800,'#ffd08a',.8);circ(300,1080,90,'#fff3d4');skyline(1500,9,620,'#5a3f5e',null,2);skyline(1640,8,480,'#33263f','#ffd58a55',6);
  poly([[560,1920],[590,330],[700,190],[840,330],[880,1920]],lin(560,0,880,0,[0,'#ffc78f'],[.35,'#6c7fae'],[1,'#141d38']));for(let i=0;i<48;i++)box(596,370+i*32,272,5,'rgba(10,16,40,.45)');c.save();c.translate(714,480);txt('VANCE',0,0,74,'#fff',900);txt('AEROSPACE',0,56,34,'#ffe0b8',700);c.restore();skyline(1880,6,260,'#150f1d','#ffd58a55',1)},
 office(){box(0,0,W,H,lin(0,0,0,H,[0,'#2d4d80'],[.55,'#f0a070'],[1,'#6b4048']));skyline(1300,10,520,'#5a4260',null,4);skyline(1400,8,330,'#33263f','#ffd58a66',8);for(let i=0;i<4;i++)box(i*350-10,0,26,H,'#150f18');box(0,560,W,14,'#150f18');box(0,1330,W,700,'#1a1118');c.save();c.translate(170,1330);c.scale(1.2,1.2);P('M-40 0 L-40 -190 C-40 -270 0 -330 0 -330 C0 -330 40 -270 40 -190 L40 0Z','#e8e4e0');P('M-40 -60 L-84 0 L-40 0Z M40 -60 L84 0 L40 0Z','#e0672f');c.restore()},
 apartment(){box(0,0,W,H,lin(0,0,0,H,[0,'#0d1226'],[1,'#1c1a30']));rr(80,200,560,900,6,'#0a1840');c.save();rr(80,200,560,900,6);c.clip();skyline(1100,8,600,'#0b1228','#ffcf7d88',12);circ(500,360,60,'#dfe8ff');c.restore();c.strokeStyle='#2c3354';c.lineWidth=18;c.strokeRect(80,200,560,900);box(352,200,14,900,'#2c3354');box(780,900,20,500,'#14162a');poly([[690,900],[890,900],[850,740],[730,740]],'#ffcf8a');glow(790,860,520,'#ffb45e',.75);rr(740,300,250,300,6,'#2c2436');rr(758,318,214,264,2,'#6c7f9f');fig(840,582,.75,'#26304a',{});fig(900,582,.7,'#26304a',{long:1,gown:1});box(0,1380,W,600,'#0b0c18')},
 tv(sh){box(0,0,W,H,'#0a0c18');glow(W/2,850,900,'#2f66c0',.6);rr(60,480,960,720,18,'#020306');c.save();rr(84,504,912,672,8);c.clip();c.translate(-60,218);c.scale(1.115,1.115);screenArt({screen:'heir'});c.restore();box(0,1420,W,500,'#05060c');rr(180,1330,720,100,8,'#11131f');box(500,1200,80,140,'#020306');for(const x of[250,830])P(`M${x-160} 1920 C${x-170} 1680 ${x-100} 1610 ${x-50} 1590 C${x-110} 1450 ${x+110} 1450 ${x+50} 1590 C${x+100} 1610 ${x+170} 1680 ${x+160} 1920Z`,'#010207')},
 car(){box(0,0,W,H,'#05060c');rr(-60,180,760,640,60,'#101a3c');c.save();rr(-60,180,760,640,60);c.clip();for(let i=0;i<20;i++)circ(rnd(i)*700,240+rnd(i+9)*520,16+rnd(i+3)*50,['rgba(255,190,90,.3)','rgba(90,140,255,.3)'][i%2]);c.restore();rr(760,180,500,640,60,'#0c1430');P('M0 1050 C300 960 800 960 1080 1050 L1080 1920 L0 1920Z','#120f16');c.strokeStyle='#2a2530';c.lineWidth=6;for(let i=0;i<8;i++){c.beginPath();c.moveTo(i*150,1010);c.lineTo(i*150-10,1920);c.stroke()}},
 museum(){box(0,0,W,H,'#060a14');poly([[400,0],[680,0],[960,1440],[120,1440]],lin(0,0,0,1440,[0,'rgba(170,205,255,.5)'],[1,'rgba(120,165,230,.10)']));ell(540,1440,430,80,'#26364f');for(const x of[60,1020]){box(x-50,0,100,1500,'#0d1424')}pod(540,1090,1.65);rr(330,1470,420,84,6,'#c9a45a');txt('THE HERO’S POD',540,1512,40,'#1a130a',800);station(200,330,.42,.3);c.fillStyle='rgba(6,10,20,.6)';c.fillRect(0,130,390,400);box(0,1560,W,400,lin(0,1560,0,H,[0,'#131c2e'],[1,'#04060c']))},
 museumblur(){box(0,0,W,H,lin(0,0,0,H,[0,'#070d1a'],[1,'#0f1a2e']));c.save();c.filter='blur(14px)';poly([[250,0],[700,0],[900,1500],[60,1500]],'rgba(140,180,240,.26)');pod(480,900,2.1);box(960,0,130,1920,'#0b1324');c.restore();box(0,0,W,H,'rgba(5,9,20,.42)')},
 recorder(){box(0,0,W,H,lin(0,0,0,H,[0,'#0e1420'],[1,'#05070c']));rr(120,480,840,760,30,'#2b3240');rr(140,500,800,720,22,lin(0,500,0,1220,[0,'#39424f'],[1,'#171c26']));rr(190,570,700,330,12,'#04110c');rr(190,940,330,70,8,'#e0672f');txt('POD 07 RADIO',355,976,34,'#fff',800);for(let i=0;i<4;i++){circ(240+i*100,1110,34,'#0a0d13');circ(236+i*100,1106,26,'#667084')}for(let i=0;i<9;i++)box(620+i*28,960,12,190,'#0a0d13')},
 phone(){box(0,0,W,H,lin(0,0,0,H,[0,'#0c1322'],[1,'#05070d']));glow(540,800,900,'#c03a4a',.35);rr(210,230,660,1240,70,'#030408');c.save();rr(232,252,616,1196,54);c.clip();still.museumblur();c.restore()},
 hangardoor(){box(0,0,W,H,lin(0,0,0,H,[0,'#31406a'],[.5,'#e0885c'],[1,'#3a2a34']));box(90,300,900,1240,'#2a3140');for(let i=0;i<10;i++)box(90,300+i*124,900,8,'#171c27');for(let i=0;i<4;i++)box(130+i*250,300,10,1240,'#3b4456');txt('VANCE',540,640,150,'rgba(255,225,190,.5)',900);txt('HANGAR 7',540,770,60,'rgba(255,225,190,.4)',800);box(0,1540,W,400,'#19151e')},
 hangar(){box(0,0,W,H,lin(0,0,0,H,[0,'#2b2431'],[1,'#1a141c']));poly([[180,260],[900,260],[900,1420],[180,1420]],lin(0,260,0,1420,[0,'#7fa4d8'],[.6,'#ffc58c'],[1,'#ffe8c4']));circ(420,1130,80,'#fff6e0');glow(420,1130,700,'#ffcf8a',.8);c.save();c.translate(690,1420);c.scale(1.3,1.3);P('M-60 0 L-60 -480 C-60 -590 0 -680 0 -680 C0 -680 60 -590 60 -480 L60 0Z',lin(-60,0,60,0,[0,'#fff3e0'],[1,'#7a7d96']));P('M-60 -130 L-120 0 L-60 0Z M60 -130 L120 0 L60 0Z','#e0672f');circ(0,-470,24,'#22324e');c.restore();for(let i=0;i<6;i++){box(0,40+i*40,W,8,'#0f0b12')}poly([[180,1420],[900,1420],[1080,1920],[0,1920]],'#5c4540');box(0,250,180,1700,'#17111a');box(900,250,180,1700,'#17111a')},
};
function screenArt(sh){const k=sh.screen;if(k=='cleared'||k=='heir')box(130,270,820,580,lin(130,270,950,850,[0,'#2f6fb0'],[1,'#122a55']));else if(k=='couple')box(130,270,820,580,lin(130,270,950,850,[0,'#e0a35c'],[1,'#5a2a34']));else box(130,270,820,580,lin(130,270,950,850,[0,'#7a1a20'],[1,'#1c0a14']));
 c.save();c.beginPath();c.rect(130,270,820,460);c.clip();
 if(k=='couple'){bust({who:'adrian',look:'tux',x:.36,y:.265,s:.62,mood:'smile',turn:.3},1,0,'#ffcf7d');bust({who:'evelyn',look:'gown',x:.65,y:.275,s:.6,mood:'calm',turn:-.35},1,0,'#ffcf7d')}
 else bust({who:'clark',look:k=='traitor'?'suit':k=='heir'?'shirt':'coat',x:k=='heir'?.36:.5,y:.265,s:.66,mood:k=='traitor'?'cold':'calm',turn:.1},1,0,k=='traitor'?'#ff4a3c':'#9fd0ff');
 if(k=='heir'){txt('CLARK',735,430,64,'#fff',900);txt('VANCE',735,505,84,'#ffd58a',900);txt('$90 BILLION HEIR',735,580,32,'#fff',700)}c.restore();
 box(130,722,820,130,'#f4f5f8');box(130,722,170,130,'#c4202a');txt(k=='couple'?'TONIGHT':k=='traitor'?'NEWS':'LIVE',215,788,34,'#fff',900);txt({traitor:'19 DEAD. ONE TRAITOR.',couple:'COLE TO MARRY EVELYN HALE',cleared:'CLARK VANCE: INNOCENT',heir:'LOST VANCE HEIR IS ALIVE'}[k],625,788,k=='couple'?38:44,'#14161e',900)}
const live={
 corridor(t){glow(W/2,300,1100,'#ff2010',.35+.35*Math.sin(t*7.8));sparks(t,40)},
 control(t){box(0,0,W,H,`rgba(255,40,30,${.05+.05*Math.sin(t*5)})`)},
 wreck(t){for(let i=0;i<30;i++)circ((rnd(i)*W+t*12*(rnd(i+5)-.5))%W,rnd(i+30)*1500+Math.sin(t*.6+i)*20,2+rnd(i+9)*4,'rgba(190,220,240,.45)');const b=t*.45%1;c.globalAlpha=.16*(1-b);for(let i=0;i<4;i++)circ(410-b*120+i*20,1020-b*60-i*12,40+b*90,'#dfefff');c.globalAlpha=1},
 podinside(t,s){ // round window in the hatch, two seats in the foreground
  const q=s.ch[0];c.save();circ(540,640,372);c.clip();box(100,200,900,900,'#2a0f0d');glow(540,560,620,'#ff5a24',.75+.2*Math.sin(t*8));sparksIn(t);bust(q,t,mouthOf(s,'clark',t),'#ff7a3c');
  if(q.knock){const k=[.9,1.5,2.1].reduce((m,z)=>Math.max(m,1-Math.abs(t-z)/.16),0);hand(700,930-14*k,.62*(1+.09*Math.max(0,k)),'#cf9a7b','#84503f',-.12,{sleeve:'#d9dde4'})}
  poly([[250,260],[420,220],[300,1100],[120,1100]],'rgba(255,255,255,.07)');c.restore();
  c.lineWidth=56;c.strokeStyle='#4a505c';circ(540,640,396);c.stroke();c.lineWidth=12;c.strokeStyle='#9aa3b1';circ(540,640,372);c.stroke();for(let i=0;i<16;i++)circ(540+Math.cos(i*TAU/16)*398,640+Math.sin(i*TAU/16)*398,11,'#1b1f27');
  for(const[x,k]of[[270,'evelyn'],[810,'mara']]){const L=LOOK[k],a=k=='evelyn'?.16:0;rr(x-220,1130,440,900,90,'#14161d');c.save();c.translate(x,1330+Math.sin(t*1.4+x)*5);c.rotate(a);
   if(k=='evelyn'){P('M-118 50 C-150 -170 150 -170 118 50 C130 120 70 160 0 160 C-70 160 -130 120 -118 50Z',L.hair);ell(6,40,70,58,shade(L.hair,.13));ell(-12,22,34,18,L.hl)}else P('M-122 40 C-150 -170 150 -170 122 40 L128 130 C60 160 -60 160 -128 130Z',L.hair);
   P(k=='evelyn'?'M-60 -80 C-40 -120 20 -130 60 -100 C20 -90 -30 -70 -50 0Z':'M-40 -96 C0 -130 60 -110 84 -50 C40 -80 0 -80 -40 -96Z',L.hl);c.restore();P(`M${x-230} 1920 C${x-230} 1640 ${x-170} 1560 ${x-70} 1540 L${x+70} 1540 C${x+170} 1560 ${x+230} 1640 ${x+230} 1920Z`,'#aeb4c0');}
  glow(540,640,900,'#ff6a2c',.18+.08*Math.sin(t*8))},
 handle(t,s){handleArt(s.cold,t);if(!s.cold){const g=ez((t-3)/1.4);glow(540,1140,620,'#ff5a24',.6+.15*Math.sin(t*9));if(t>2.8){const y=lerp(2050,1190,g);hand(540,y,1.75,'#cf9a7b','#84503f',0,{sleeve:'#d9dde4',grip:1});if(g>.95){glow(540,1130,480,'#ff8a3c',.6);smoke(540,1050,t-4.3)}}}
  else if(s.palm){const g=ez((t-.4)/1.4);hand(540,lerp(2000,1190,g),1.6,'#f0cdb9','#b98272',.02,{sleeve:'#43505c',grip:1})}else glow(340+t*60,560,700,'#cfe2ff',.35);sparks(s.cold?-1:t,18)},
 space(t,s){box(0,0,W,H,'#02040c');stars(170);
  if(s.mode=='explode'){earth(300,1720,900);const e=t-2.6;if(e<0||e<.12)station(660,560,1.15,-.25+t*.01);
   const px=lerp(600,330,eo(t/5.6)),py=lerp(690,1190,eo(t/5.6));if(e>0){for(let i=0;i<60;i++){const a=rnd(i)*TAU,d=eo(e/3.2)*(150+rnd(i+7)*760);c.save();c.translate(660+Math.cos(a)*d,560+Math.sin(a)*d);c.rotate(a+e*3*rnd(i));box(-14,-6,20+rnd(i)*40,8+rnd(i+2)*16,i%3?'#8d96a8':'#ffb45e');c.restore()}glow(660,560,cl(e*4,0,1)*900,'#ffb45e',cl(1.25-e*.35));circ(660,560,eo(e/1.5)*200,`rgba(255,250,235,${cl(1-e*.7)})`);c.strokeStyle=`rgba(255,220,170,${cl(.8-e*.3)})`;c.lineWidth=10;ell(660,560,eo(e/3)*900,eo(e/3)*240,null,-.25);c.stroke()}
   glow(px+46,py-100,170,'#7fd0ff',cl(1-t/4));pod(px,py,.42,.35+t*.05);if(e>0&&e<.35)box(0,0,W,H,`rgba(255,248,230,${1-e/.35})`)}
  else{earth(540,2130,1250);const k=ez(t/4.4),x=lerp(1000,420,k),y=lerp(150,1080,k),a=Math.atan2(930,-580);c.save();c.globalCompositeOperation='screen';c.translate(x,y);c.rotate(a);for(let i=0;i<7;i++){c.fillStyle=c.createLinearGradient(0,0,-900,0);c.fillStyle.addColorStop;const g=c.createLinearGradient(60,0,-760-i*30,0);g.addColorStop(0,['#fff4d0','#ffb347','#ff5a24'][i%3]);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.globalAlpha=.3;const w=30+i*13+Math.sin(t*30+i)*8;c.beginPath();c.moveTo(50,0);c.quadraticCurveTo(20,-w,-760-i*30,Math.sin(t*20+i)*20);c.quadraticCurveTo(20,w,50,0);c.fill()}c.restore();glow(x,y,260+Math.sin(t*25)*20,'#ff9a4a',.9);circ(x,y,30,'#1b1210')}},
 city(t,s){if(Math.sin(t*37)>.96)box(132,272,816,576,'rgba(255,255,255,.12)');glow(540,560,900,s.screen=='cleared'?'#4f9be8':s.screen=='couple'?'#e0a35c':'#e03040',.28);for(let i=0;i<7;i++)fig(60+i*160+Math.sin(i)*30,1500+rnd(i)*50,.95,'#0d0a18',{coat:i%2});if(s.screen!='cleared')fig(540,1850,2.25,'#030307',{coat:1})},
 memorial(t,s){if(s.flowers){fig(690,1560,1.35,'#4a3f50',{long:1,coat:1});fig(840,1570,1.45,'#3f3646',{coat:1});fig(935,1570,.85,'#4a3f50',{})}else{fig(480,1840,2.2,'#05060b',{coat:1});fig(830,1760,1.75,'#0b0e18',{})}},
 doorway(t){fig(540,1470+ez(t/4)*60,2.5+ez(t/4)*.35,'#05060c',{coat:1,walk:t<3?t*4:0});c.globalAlpha=.4;for(let i=0;i<50;i++)box(340+rnd(i)*400,330+((rnd(i+5)*1000+t*1500)%1050),2,40,'#fff');c.globalAlpha=1},
 ring(t,s){box(0,0,W,H,s.hand?lin(0,0,0,H,[0,'#ffcf9a'],[1,'#7a4a40']):lin(0,0,0,H,[0,'#3a1d16'],[1,'#120807']));if(s.hand){glow(700,300,900,'#fff0c8',.8);hand(540,1150,2.5,'#f0cdb9','#b98272',0,{sleeve:'#43505c'})}else{for(let i=0;i<18;i++)circ(rnd(i)*W,rnd(i+7)*800,40+rnd(i+3)*60,'rgba(255,205,125,.13)');box(0,1080,W,900,lin(0,1080,0,H,[0,'#efe6da'],[1,'#8d7a6c']));rr(700,520,30,570,8,'rgba(255,255,255,.35)');ell(715,1105,110,26,'rgba(255,255,255,.35)');P('M600 300 L830 300 C830 470 780 540 715 540 C650 540 600 470 600 300Z','rgba(255,236,190,.35)')}
  const y=s.hand?1230:lerp(900,1330,t<.8?(t/.8)**2:1),r=s.hand?92:150,sq=s.hand?.55:.42;ell(540+14,y+r*sq+10,r*1.1,r*sq*.6,'rgba(20,8,6,.4)');c.lineWidth=s.hand?22:32;c.strokeStyle='#8f5f1f';ell(540,y+9,r,r*sq);c.stroke();c.strokeStyle=lin(390,0,690,0,[0,'#fff1b8'],[.4,'#e0a63c'],[.7,'#fff1b8'],[1,'#b87a26']);ell(540,y,r,r*sq);c.stroke();const k=(t*.6)%1;glow(540-r+k*2*r,y-r*sq*.8,90,'#fff',Math.sin(k*Math.PI)*.9)},
 museum(t){fig(300,1850,1.9,'#04060c',{long:1});fig(800,1860,1.85,'#04060c',{});for(const[x,k]of[[345,1],[760,-1]]){const tx=540+Math.sin(t*1.1+k)*130;c.save();c.globalCompositeOperation='screen';poly([[x,1480],[tx-120,960],[tx+120,960]],lin(x,1480,tx,960,[0,'rgba(255,240,200,.45)'],[1,'rgba(255,240,200,.05)']));c.restore();glow(tx,1000,200,'#ffe9b8',.4)}},
 recorder(t,s){c.strokeStyle='#59ff9c';c.lineWidth=5;c.shadowColor='#59ff9c';c.shadowBlur=20;const m=Math.max(mouthOf(s,'clark',t),mouthOf(s,'adrian',t));c.beginPath();for(let i=0;i<=136;i++)c.lineTo(205+i*5,735+Math.sin(i*.55+t*30)*Math.sin(i*.13+t*7)*(4+m*140));c.stroke();c.shadowBlur=0;const a=s.lines.find(l=>t<l.b+.4);txt(a?a.who=='clark'?'CH 1  MERIDIAN':'CH 2  DIR. COLE':'END OF RECORDING',540,610,32,'#59ff9c',700,'center','JetBrains Mono');circ(840,860,10,t%1<.5?'#ff4a3c':'#401010');glow(540,735,600,'#2fbf70',.2+m*.2)},
 phone(t,s){c.save();rr(232,252,616,1196,54);c.clip();bust({who:'adrian',look:'suit',x:.5,y:.4,s:.95,mood:'fear',turn:Math.sin(t)*.15},t,0,'#8fc4ff');box(232,1130,616,330,lin(0,1130,0,1460,[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.8)']));rr(270,300,130,56,10,'#e02638');txt('LIVE',335,330,34,'#fff',900);rr(415,300,240,56,10,'rgba(0,0,0,.6)');txt((2000000+Math.floor(t*31873)).toLocaleString('en-US'),535,330,34,'#fff',700);
  ['he KNEW','oh my god','Clark was innocent','19 families, Adrian','ARREST HIM'].forEach((m,i)=>{const y=1400-((t*.9)-i)*72;if(t*.9>i&&y>1090)txt(m,275,y,36,'#fff',600,'left')});for(let i=0;i<9;i++){const p=(t*.4+rnd(i))%1;txt('♥',770+Math.sin(p*9+i)*36,1400-p*560,50*(1-p*.4),`rgba(255,80,110,${1-p})`)}c.restore();
  hand(800,1560,1.5,'#a86f4e','#6d3f30',-.5,{sleeve:'#6b4a2e'})},
 hangardoor(t){const o=ez((t-3.5)/1.1);if(o>0){box(540-o*200,300,o*400,1240,'#ffdca8');glow(540,900,900*o,'#ffd08a',.8)}const k=[1,1.6,2.2].reduce((m,z)=>Math.max(m,1-Math.abs(t-z)/.15),0);fig(540,1690,2.15,'#0a0810',{long:1});c.save();c.strokeStyle='#0a0810';c.lineWidth=36;c.lineCap='round';c.beginPath();c.moveTo(620,1180);c.lineTo(690,1110);c.lineTo(665-14*Math.max(0,k),1010-10*Math.max(0,k));c.stroke();c.restore()},
 walkaway(t){box(0,0,W,H,lin(0,0,0,H,[0,'#3a5c96'],[.45,'#ff9f68'],[.68,'#ffe2b0'],[.7,'#6b4a44'],[1,'#1c1218']));glow(540,1180,1000,'#ffd08a',.9);circ(540,1200,190,'#fff6e0');c.save();c.translate(840,1330);P('M-60 0 L-60 -640 C-60 -760 0 -850 0 -850 C0 -850 60 -760 60 -640 L60 0Z',lin(-60,0,60,0,[0,'#ffe2b8'],[1,'#5b5570']));P('M-60 -150 L-130 0 L-60 0Z M60 -150 L130 0 L60 0Z','#b84a24');box(90,-900,24,900,'#2c2230');for(let i=0;i<9;i++)box(60,-880+i*100,60,8,'#2c2230');c.restore();box(0,1330,W,600,lin(0,1330,0,H,[0,'#8a5a48'],[1,'#150d14']));poly([[500,1330],[580,1330],[1000,1920],[80,1920]],'rgba(255,215,160,.22)');
  const k=t/6.2,y=lerp(1640,1400,k),s=lerp(1.7,.72,k);poly([[540-20*s,y],[540+20*s,y],[560+80*s,y+330*s],[520-80*s,y+330*s]],'rgba(20,8,16,.35)');fig(540,y,s,'#120b14',{coat:1,walk:t*7});fig(240,1900,2.5,'#07050a',{long:1});fig(70,1910,2.3,'#07050a',{})},
 launch(t,s){const T=s.dur,k=cl((t-T*.52)/(T*.48));box(0,0,W,H,lin(0,0,0,H,[0,'#050a20'],[.6,'#2c3f7a'],[.85,'#e88a5a'],[1,'#ffd49a']));stars(90,1000);const y=1420-k*k*1500;
  if(t>T*.45){const p=cl((t-T*.45)/1.5);for(let i=0;i<46;i++){const a=rnd(i)*Math.PI,d=p*(120+rnd(i+4)*460)+t*8;circ(540+Math.cos(a)*d*1.25,1470-Math.abs(Math.sin(a))*d*.3,60+rnd(i+8)*90*p,`rgba(255,${205+i%30},${170+i%40},.33)`)}c.save();c.globalCompositeOperation='screen';poly([[508,y],[572,y],[540+22,y+330+Math.sin(t*40)*40+k*300],[540-22,y+330+k*300]],lin(0,y,0,y+640,[0,'#fff6d8'],[.4,'#ffab4a'],[1,'rgba(0,0,0,0)']));c.restore();glow(540,y+60,520,'#ffab4a',.9*p)}
  c.save();c.translate(540,y);c.scale(.8,.8);P('M-50 0 L-50 -420 C-50 -520 0 -600 0 -600 C0 -600 50 -520 50 -420 L50 0Z',lin(-50,0,50,0,[0,'#fff'],[1,'#69708c']));P('M-50 -110 L-104 0 L-50 0Z M50 -110 L104 0 L50 0Z','#e0672f');circ(0,-420,18,'#22324e');for(let i=0;i<8;i++)box(-12,-300+i*32,24,14,'#22324e');c.restore();if(k<=.02){box(596,900,20,540,'#141627')}box(0,1480,W,500,'#0c0a16');fig(200,1840,1.9,'#04040a',{coat:1});fig(350,1850,1.75,'#04040a',{gown:1})},
};
function sparks(t,n){if(t<0)return;c.save();c.globalCompositeOperation='screen';for(let i=0;i<n;i++){const p=(t*(.35+rnd(i)*.5)+rnd(i+3))%1,x=rnd(i+9)*W+Math.sin(p*6+i)*40;circ(x,H*(1.02-p*1.1),2+rnd(i+1)*5,`rgba(255,${120+rnd(i)*120|0},50,${1-p})`)}c.restore()}
function sparksIn(t){for(let i=0;i<20;i++){const p=(t*.6+rnd(i))%1;circ(200+rnd(i+4)*680,1000-p*760,3+rnd(i)*4,`rgba(255,190,80,${1-p})`)}}
function smoke(x,y,t){for(let i=0;i<14;i++){const p=(t*.5+i/14)%1;if(t<0)return;circ(x-180+rnd(i)*360+Math.sin(p*5+i)*30,y-p*620,30+p*90,`rgba(230,215,205,${.16*(1-p)})`)}}
function rain(t){c.strokeStyle='rgba(190,215,255,.34)';c.lineWidth=2.5;c.beginPath();for(let i=0;i<110;i++){const v=1700+rnd(i)*900,y=(rnd(i+7)*2100+t*v)%2100-100,x=rnd(i+3)*1250-y*.08;c.moveTo(x,y);c.lineTo(x-6,y+60+rnd(i)*50)}c.stroke()}
const mouthOf=(s,who,t)=>{const l=s.lines.find(l=>l.who==who&&t>=l.a&&t<l.b);if(!l)return 0;const f=(t-l.a)*24,i=Math.floor(f),e=l.env;return cl(lerp(e[i]||0,e[i+1]||0,f-i)*1.15)};
const pages=en=>{ // break a line into short captions
 const w=en.split(' '),o=[];let b='';for(const x of w){if((b+' '+x).length>34&&b){o.push(b);b=x}else b=b?b+' '+x:x;if(/[.!?]$/.test(x)&&b.length>8){o.push(b);b=''}}if(b){if(o.length&&b.length<9)o[o.length-1]+=' '+b;else o.push(b)}return o};
function caption(s,t){const l=s.lines.find(l=>t>=l.a-.05&&t<l.b+.2);if(!l)return;const p=pages(l[LANG]),n=p.reduce((a,x)=>a+x.length,0);let k=cl((t-l.a)/(l.b-l.a),0,.999)*n,i=0;while(i<p.length-1&&k>=p[i].length){k-=p[i].length;i++}
 const x=p[i].replace(/([^.])[.,]$/,'$1');let z=56;c.font=`500 ${z}px Inter`;const w=c.measureText(x).width;if(w>960)z*=960/w;c.save();c.shadowColor='rgba(0,0,0,.95)';c.shadowBlur=12;c.shadowOffsetY=3;txt(x,W/2,1400,z,'#fff',500);txt(x,W/2,1400,z,'#fff',500);c.restore()}
let LANG='tr';
let EP=null,KEY=-1,BG=null,VIG=null,GR=[];
function setup(ep){EP=ep;KEY=-1;const o=document.createElement('canvas');o.width=W;o.height=H;VIG=o;let k=o.getContext('2d');const g=k.createRadialGradient(W/2,H*.43,420,W/2,H*.45,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,6,.8)');k.fillStyle=g;k.fillRect(0,0,W,H);const b=k.createLinearGradient(0,1300,0,H);b.addColorStop(0,'rgba(0,0,6,0)');b.addColorStop(.5,'rgba(0,0,6,.38)');b.addColorStop(1,'rgba(0,0,6,.8)');k.fillStyle=b;k.fillRect(0,1300,W,H)}
function card(s,t,last){box(0,0,W,H,'#05060b');glow(540,820,900,last?'#7a2c18':'#16406e',.5);
 const k=eo(t/.5);c.globalAlpha=k;if(!last){for(let i=0;i<3;i++){const a=cl((t-.15-i*.28)/.2);circ(460+i*80,620,14,`rgba(255,180,94,${a})`)}txt('ÜÇ VURUŞ',540,740,92,'#fff',900);box(540-220*k,815,440*k,5,'#ffb45e');txt(EP.n+'. BÖLÜM',540,890,44,'#ffb45e',800);wrapc(EP.tr,970,58,'#e8eaf2',700)}
 else if(EP.n<6){txt('ÜÇ VURUŞ',540,700,80,'#fff',900);box(320,765,440,5,'#ffb45e');txt('Sıradaki: '+(EP.n+1)+'. Bölüm',540,850,56,'#ffb45e',800);wrapc(['','“Dört yıl sonra geri döndü.”','“O vuruş...”','“Clark Hale aslında Clark Vance.”','“Birinin dışarıda kalması gerekiyordu.”','“Orada hep sadece iki koltuk vardı.”'][EP.n],960,48,'#d5d9e6',600)}
 else{for(let i=0;i<3;i++)circ(460+i*80,640,14,'#ffb45e');txt('ÜÇ VURUŞ',540,760,92,'#fff',900);txt('SON',540,870,52,'#ffb45e',800);txt('Sen olsan kapıyı açar mıydın?',540,1010,48,'#d5d9e6',600);txt('Kurgudur. Sesler yapay zekâ ile üretilmiştir.',540,1500,30,'#8b91a3',500)}c.globalAlpha=1}
function wrapc(s,y,sz,f,w){c.font=`${w} ${sz}px Inter`;const L=[''];for(const x of s.split(' ')){const z=(L[L.length-1]+' '+x).trim();if(c.measureText(z).width<880)L[L.length-1]=z;else L.push(x)}L.forEach((x,i)=>txt(x,540,y+i*sz*1.25,sz,f,w))}
function draw(T){
 let i=EP.shots.findIndex(s=>T<s.start+s.dur-1e-6);if(i<0)i=EP.shots.length-1;const s=EP.shots[i],t=T-s.start,k=t/s.dur;
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 if(s.bg=='title'||s.bg=='end'){card(s,t,s.bg=='end');const f=s.bg=='end'?0:cl((t-s.dur+.25)/.25);box(0,0,W,H,`rgba(0,0,0,${f})`);return}
 if(KEY!=i){KEY=i;BG=document.createElement('canvas');BG.width=W;BG.height=H;c=BG.getContext('2d');box(0,0,W,H,'#000');if(still[s.bg])still[s.bg](s);c=X}
 const dir=i%2?-1:1,hs=s.shake?s.shake*(6+22*Math.exp(-t*2)):0,z=1.05+.07*ez(k),px=dir*18*(k-.5)*2+Math.sin(t*31)*hs*.5,py=Math.sin(t*37+1)*hs*.5;
 const cam=(p)=>{const q=1+(z-1)*p;X.setTransform(q,0,0,q,W/2*(1-q)+px*p,H*.45*(1-q)+py*p)};
 box(0,0,W,H,'#000');cam(.75);X.drawImage(BG,0,0);
 if(live[s.bg]){if(s.bg=='podinside')cam(1);live[s.bg](t,s)}
 if(s.bg!='podinside'&&s.ch.length){cam(1.25);for(const q of s.ch)bust(q,t,mouthOf(s,q.who,t),RIM[s.bg]||'#fff')}
 X.setTransform(1,0,0,1,0,0);
 if(TINT[s.bg]){c.save();c.globalCompositeOperation='multiply';c.globalAlpha=.55;box(0,0,W,H,TINT[s.bg].replace(/[\d.]+\)$/,'1)').replace(/rgba\((\d+),(\d+),(\d+)/,(_,r,g,b)=>`rgba(${130+r*.8|0},${130+g*.8|0},${130+b*.8|0}`));c.restore();if(s.ch.some(q=>q.under)){c.save();c.globalCompositeOperation='multiply';box(0,0,W,H,lin(0,300,0,1300,[0,'#3a4668'],[1,'#ffffff']));c.restore()}}
 if(s.rain)rain(t);
 X.drawImage(VIG,0,0);
 const a=cl(1-t/.16),b=cl((t-s.dur+.12)/.12);if(a||b)box(0,0,W,H,`rgba(0,0,0,${Math.max(a,b)*.85})`);
 caption(s,t)}
