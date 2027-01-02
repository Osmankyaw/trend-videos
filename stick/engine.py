"""Stick-figure Shorts engine. Usage: python stick/engine.py stick/YYYY-MM-DD [tts] [sheet] [check] [render]
The folder holds scene.py with LINES (narration), TAIL (seconds after the last line), draw(c,t,T) and sfx(T)."""
import sys,os,json,math,subprocess
from multiprocessing import Pool
import numpy as np,soundfile as sf,skia
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
W,H,FPS,SR=1080,1920,30,24000
WHITE=(244,246,252)
# ---------- helpers ----------
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
def lerp(a,b,x):return a+(b-a)*x
def mixc(a,b,x):return tuple(lerp(p,q,x) for p,q in zip(a,b))
def rnd(n):x=math.sin(n*127.1)*43758.5453;return x-math.floor(x)
def col(c,a=1.):return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(255*clamp(a)))
def P(c,a=1.,w=0,blur=0,add=False):
    p=skia.Paint(AntiAlias=True,Color=col(c,a))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if add:p.setBlendMode(skia.BlendMode.kPlus)
    return p
def path(pts,close=False):
    p=skia.Path();p.moveTo(*pts[0])
    for q in pts[1:]:p.lineTo(*q)
    if close:p.close()
    return p
_tf={}
def font(sz,kind="title"):
    if kind not in _tf:
        _tf[kind]=skia.Typeface.MakeFromFile(HERE+"/fonts/"+("Anton-Regular.ttf" if kind=="title" else "Montserrat-Bold.ttf"))
    f=skia.Font(_tf[kind],sz);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
def text(c,s,x,y,sz,color=WHITE,a=1.,kind="title",align="c",pop=1.,maxw=980):
    if a<=0:return
    f=font(sz,kind);w=f.measureText(s)
    if w>maxw:sz*=maxw/w;f=font(sz,kind);w=f.measureText(s)
    c.save();c.translate(x,y);c.scale(pop,pop);ox={"c":-w/2,"l":0,"r":-w}[align]
    c.drawString(s,ox,4,f,P((0,0,0),a*.8,w=sz*.13));c.drawString(s,ox,0,f,P(color,a));c.restore()
def pop(t):  # overshoot scale for text that appears at t=0
    return 0.01 if t<=0 else 1+.18*math.exp(-9*t)*math.cos(16*t)-math.exp(-16*t)
def glow(c,x,y,r,color,a=.5):
    sh=skia.GradientShader.MakeRadial((x,y),r,[col(color,a),col(color,a*.35),col(color,0)],[0,.35,1])
    c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=sh,BlendMode=skia.BlendMode.kPlus))
def vgrad(c,stops,y0=0,y1=H):
    n=len(stops);c.drawRect(skia.Rect(0,y0,W,y1),skia.Paint(Dither=True,Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[col(s) for s in stops],[i/(n-1) for i in range(n)])))
def cross(c,x,y,r,color=(255,77,77),p=1.):
    for k,(a,b) in enumerate((((-r,-r),(r,r)),((r,-r),(-r,r)))):
        q=clamp(p*2-k)
        if q>0:c.drawLine(x+a[0],y+a[1],x+lerp(a[0],b[0],q),y+lerp(a[1],b[1],q),P(color,w=r*.38))
# ---------- figure ----------
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1];d=max(1e-3,math.hypot(dx,dy));m=min(d,(l1+l2)*.999)
    b=(a[0]+dx/d*m,a[1]+dy/d*m);k=(l1*l1-l2*l2+m*m)/(2*m);h=math.sqrt(max(0,l1*l1-k*k))*bend
    return (a[0]+dx/d*k-dy/d*h,a[1]+dy/d*k+dx/d*h),b
LEG,ARM,TORSO,HEAD=54,40,70,24
def figure(c,hip,feet,hands,lean,color,t,face=1,nod=0.,wind=1.,dim=0.,mood="calm"):
    """hip, feet[back,front], hands[back,front] in pixels; lean in radians (positive = forward)."""
    w=mixc(WHITE,(60,66,86),dim);b=mixc((150,158,182),(45,50,68),dim);k=mixc(color,(50,54,72),dim*.75)
    nk=(hip[0]+math.sin(lean)*TORSO*face,hip[1]-math.cos(lean)*TORSO)
    hl=lean+nod;hd=(nk[0]+math.sin(hl)*34*face,nk[1]-math.cos(hl)*34);sh=(lerp(hip[0],nk[0],.9),lerp(hip[1],nk[1],.9))
    def limb(a,q,l,bend,cc,wd):
        m,e=ik(a,q,l,l,bend);c.drawPath(path([a,m,e]),P(cc,w=wd));return e
    limb(hip,feet[0],LEG,-face,b,13);limb(sh,hands[0],ARM,face,b,11)
    # scarf tails
    for j in(0,1):
        q=min(1,wind*1.6);pts=[(nk[0]-face*(6+i*(4+11*q)),nk[1]-4+j*9+i*(13-11*min(1,wind))+math.sin(t*9-i*.9+j)*i*2.6*wind) for i in range(6)]
        c.drawPath(path(pts),P(k,.95 if j else .8,w=11-j*2))
    c.drawLine(*hip,*nk,P(w,w=15));limb(hip,feet[1],LEG,-face,w,14)
    c.drawLine(nk[0]-9,nk[1]-3,nk[0]+9,nk[1]-1,P(k,w=14))
    c.drawCircle(*hd,HEAD,P(k))
    ex,ey=hd[0]+face*10,hd[1]-3+nod*6
    if mood=="out":c.drawLine(ex-4,ey+2,ex+6,ey+2,P((16,18,30),w=4))
    else:
        c.drawCircle(ex,ey,5,P((16,18,30)))
        if mood=="fierce":c.drawLine(ex-7*face,ey-11,ex+8*face,ey-6,P((16,18,30),w=4))
    limb(sh,hands[1],ARM,face,w,12)
    return dict(neck=nk,head=hd)
# ---------- audio ----------
def tts(S,OUT,SP):
    import sherpa_onnx as s
    d=ROOT+"/.models/kokoro-en-v0_19/"
    m=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=d+"model.onnx",voices=d+"voices.bin",tokens=d+"tokens.txt",data_dir=d+"espeak-ng-data"),num_threads=4)))
    a=[np.zeros(int(.25*SR))];n=len(a[0]);T=[]
    for ln,gap in S.LINES:
        x=np.array(m.generate(ln,sid=getattr(S,"VOICE",6),speed=getattr(S,"SPEED",1.0)).samples)
        T.append((n/SR,(n+len(x))/SR));g=np.zeros(int(gap*SR));a+=[x,g];n+=len(x)+len(g)
    a.append(np.zeros(int(S.TAIL*SR)));v=np.concatenate(a);v=v/np.abs(v).max()*.85;N=len(v)
    json.dump(dict(T=T,dur=N/SR),open(SP+"t.json","w"));sf.write(SP+"voice.wav",v,SR)
    fx=np.zeros(N+SR*4);rng=np.random.default_rng(1)
    def put(t,x,g):i=int(max(0,t)*SR);x=x[:max(0,len(fx)-i)];fx[i:i+len(x)]+=x*g
    def tt(d):return np.arange(int(d*SR))/SR
    def lp(x,k):
        q=np.exp(-np.arange(int(6*k))/k);return np.convolve(x,q/q.sum())[:len(x)]
    def snd(n):
        if n=="step":q=tt(.09);return np.sin(2*np.pi*(150-500*q)*q)*np.exp(-q*55)+lp(rng.normal(size=len(q)),6)*np.exp(-q*70)
        if n=="thud":q=tt(.6);return np.sin(2*np.pi*(75*q-30*q*q))*np.exp(-q*8)*1.3+lp(rng.normal(size=len(q)),14)*np.exp(-q*18)*2
        if n=="whoosh":q=tt(.5);return lp(rng.normal(size=len(q)),9)*np.sin(np.pi*q/.5)**2*2.2
        if n=="pop":q=tt(.12);return np.sin(2*np.pi*(420+1600*q)*q)*np.exp(-q*30)
        if n=="fail":q=tt(.7);return (np.sin(2*np.pi*(196*q-60*q*q))+.4*np.sin(4*np.pi*(196*q-60*q*q)))*np.exp(-q*4.5)
        if n=="chime":
            q=tt(2.6);o=np.zeros(len(q))
            for i,f in enumerate((523.3,659.3,784,1046.5)):
                u=np.clip(q-i*.09,0,None);o+=np.sin(2*np.pi*f*u)*np.exp(-u*2.4)*(q>=i*.09)
            return o*.5
        if n.startswith("rain"):q=tt(float(n[4:]));e=np.clip(q/1.2,0,1)*np.clip((q[-1]-q)/1.2,0,1);return lp(rng.normal(size=len(q)),2)*e
        raise KeyError(n)
    for t,n,g in S.sfx(T):put(t,snd(n),g)
    fx=fx[:N];q=np.arange(N)/SR;mu=np.zeros(N);L=4.;CH=[(110,220,261.6,329.6),(87.3,174.6,261.6,349.2),(130.8,196,261.6,329.6),(98,196,246.9,293.7)]
    for k in range(int(N/SR/L)+1):
        a=max(0,int((k*L-.6)*SR));b=min(N,int(((k+1)*L+.6)*SR));u=q[a:b]-k*L;e=np.clip((u+.6)/1.2,0,1)*np.clip((L+.6-u)/1.2,0,1)
        for f in CH[k%4]:mu[a:b]+=e*(np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*1.004*u))
    beat=np.zeros(N)
    for i in range(int(N/SR/.5)):
        j=int(i*.5*SR);r=CH[int(i*.5/L)%4];f=r[1+(i*2)%3]*2;u=tt(.45);x=np.sin(2*np.pi*f*u)*np.exp(-u*9)*.6
        if i%2==0:x=x+np.sin(2*np.pi*(55*u+4*np.exp(-u*30)))*np.exp(-u*11)*1.6
        x=x[:N-j];beat[j:j+len(x)]+=x
    bed=(mu/np.abs(mu).max()*.5+beat/np.abs(beat).max()*.6)*np.clip(q/.5,0,1)*np.clip((q[-1]-q)/1.5,0,1)
    duck=1-.45*np.clip(np.convolve(np.abs(v),np.ones(2400)/2400,"same")*12,0,1)
    sf.write(SP+"mix.wav",np.clip(v+bed*.16*duck+fx*.5,-1,1),SR);print("duration",N/SR,T)
# ---------- render ----------
def frame(S,t,T,w=W):
    s=skia.Surface(w,round(w*H/W));c=s.getCanvas();c.scale(w/W,w/W);S.draw(c,t,T)
    return s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
def load(d):sys.path.insert(0,d);import scene;return scene
def seg(a):
    d,i,x,y,T=a;S=load(d)
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-threads","1",f"{d}/.work/s{i:02}.mp4"],stdin=subprocess.PIPE)
    for n in range(x,y):p.stdin.write(frame(S,n/FPS,T).tobytes())
    p.stdin.close();assert p.wait()==0
if __name__=="__main__":
    sys.modules["engine"]=sys.modules["__main__"]
    OUT=os.path.abspath(sys.argv[1]);SP=OUT+"/.work/";os.makedirs(SP,exist_ok=True);S=load(OUT)
    if "tts" in sys.argv:tts(S,OUT,SP)
    J=json.load(open(SP+"t.json"));T,D=J["T"],J["dur"]
    if "sheet" in sys.argv:
        from PIL import Image
        n=24;m=Image.new("RGB",(8*300,3*534))
        for i in range(n):m.paste(Image.fromarray(frame(S,(i+.5)*D/n,T,296)),(i%8*300,i//8*534))
        m.save(SP+"sheet.png")
    if "check" in sys.argv:
        import sherpa_onnx as s
        d=ROOT+"/.models/sherpa-onnx-whisper-base.en/base.en-"
        r=s.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",num_threads=4)
        for f in("voice","mix"):
            x,sr=sf.read(SP+f+".wav",dtype="float32");print("--",f)
            for a,b in T:
                q=r.create_stream();q.accept_waveform(sr,x[int(max(0,a-.1)*sr):int((b+.15)*sr)]);r.decode_stream(q);print(q.result.text)
    if "render" in sys.argv:
        N=round(D*FPS);k=12;e=[round(N*i/k) for i in range(k+1)]
        with Pool(os.cpu_count()) as p:p.map(seg,[(OUT,i,e[i],e[i+1],T) for i in range(k)],chunksize=1)
        open(SP+"l.txt","w").write("".join(f"file '{SP}s{i:02}.mp4'\n" for i in range(k)))
        subprocess.check_call(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",SP+"l.txt","-i",SP+"mix.wav","-c:v","copy","-af","loudnorm=I=-14:TP=-1.5","-ar","48000","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT+"/video.mp4"]);print("ok",N/FPS)
