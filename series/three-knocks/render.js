// node render.js stills OUTDIR ep[:t] ...   |   node render.js video ep part parts OUT.mp4
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),FPS=24;
(async()=>{
 const [mode,...a]=process.argv.slice(2),b=await chromium.launch(),p=await b.newPage();
 p.on('pageerror',e=>{console.error('PAGE',e.message);process.exit(1)});
 await p.setContent('<canvas id=c width=1080 height=1920></canvas>');await p.addScriptTag({path:__dirname+'/art.js'});
 const load=async n=>{const d=JSON.parse(fs.readFileSync(__dirname+`/.work/ep${n}.json`));await p.evaluate(async d=>{await Promise.all(['500','600','700','800','900'].map(w=>document.fonts.load(w+' 40px Inter')));setup(d)},d);return d};
 const grab=(T,q)=>p.evaluate(([T,q])=>{draw(T);return cv.toDataURL('image/jpeg',q).slice(23)},[T,q]).then(s=>Buffer.from(s,'base64'));
 if(mode=='stills'){const o=a.shift();for(const n of a){const d=await load(n);let i=0;for(const s of d.shots){const l=s.lines[0],t=s.start+(l?l.a+(l.b-l.a)*.45:s.dur*.72);fs.writeFileSync(`${o}/${n}-${String(i++).padStart(2,0)}.jpg`,await grab(t,.85))}}}
 else{const [n,k,m,out]=a,d=await load(n),N=Math.round(d.total*FPS),f0=Math.floor(N*k/m),f1=Math.floor(N*(+k+1)/m);
  const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-r',FPS,out],{stdio:['pipe','inherit','inherit']});
  const done=new Promise(r=>f.on('close',r));for(let i=f0;i<f1;i++){if(!f.stdin.write(await grab(i/FPS,.93)))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();if(await done)process.exit(1)}
 await b.close()})();
