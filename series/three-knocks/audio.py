"""Voices, timing, music, effects. usage: audio.py EP -> .work/epN.json, .work/epN.wav, epN.en.srt, epN.tr.srt"""
import sys,os,json,hashlib,numpy as np,soundfile as sf
from script import EPS
H=os.path.dirname(os.path.abspath(__file__))+"/";W=H+".work/";os.makedirs(W+"tts",exist_ok=True)
D=H+"../../.models/kokoro-en-v0_19/";SR=24000;FPS=24
V=dict(clark=6,evelyn=3,mara=4,adrian=10,eleanor=8,anchor=1,vendor=5,tech=0,guard=5,computer=7)
# tone: pitch shift in semitones, chest warmth, speed. Clark low and restrained, Adrian smooth, women brighter and quicker
TONE=dict(clark=(-2.6,.55,1.07),adrian=(.6,.3,1.1),evelyn=(1.6,.1,1.08),mara=(.8,.1,1.05),eleanor=(-.8,.2,1))
rng=np.random.default_rng(7)
def filt(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);return np.fft.irfft(X,len(x))
def conv(x,ir):
    n=len(x)+len(ir);m=1<<(n-1).bit_length();return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:len(x)]
def T(d):return np.arange(int(d*SR))/SR
IR=filt(rng.normal(size=int(2.6*SR))*np.exp(-T(2.6)*2.4),150,4500);IR/=np.sqrt((IR**2).sum())
def noise(d,lo,hi):x=filt(rng.normal(size=int(d*SR)),lo,hi);return x/np.abs(x).max()
def shift(x,st):
    """Time-domain pitch-synchronous overlap-add: moves pitch, keeps formants and length."""
    r=2**(st/12);n=len(x);hop=120;lo,hi=70,330;per=np.zeros(n//hop+1)
    for i in range(len(per)):
        c=i*hop;w=x[max(0,c-512):c+512]
        if len(w)<1024 or np.sqrt((w**2).mean())<.012:continue
        w=(w-w.mean())*np.hanning(1024);a=np.fft.irfft(np.abs(np.fft.rfft(w,4096))**2);k=lo+np.argmax(a[lo:hi]/(1-np.arange(lo,hi)/1024))
        if a[k]>.42*a[0]*(1-k/1024):per[i]=k
    P=lambda c:per[min(len(per)-1,int(c)//hop)]
    m=[];c=0
    while c<n:
        p=int(P(c)) or 120
        if P(c) and m:
            a,b=max(0,c-p//5),min(n,c+p//5+1);c=max(m[-1][0]+p//2,a+int(np.argmax(x[a:b])))
        m.append((c,p,bool(P(c))));c+=p
    pos=np.array([q[0] for q in m]);y=np.zeros(n+800);g=np.zeros(n+800);t=0.
    while t<n:
        j=int(np.argmin(np.abs(pos-t)));c,p,v=m[j];w=np.hanning(2*p+1);a=int(t)-p
        s=x[max(0,c-p):c+p+1]
        if len(s)==2*p+1 and a>=0:y[a:a+2*p+1]+=w*s;g[a:a+2*p+1]+=w
        t+=p/r if v else p
    return (y/np.maximum(g,.5))[:n]
def sfx(k):
    if k=="knock":t=T(.35);return .9*(np.sin(2*np.pi*95*t)*np.exp(-t*28)+.6*np.sin(2*np.pi*210*t)*np.exp(-t*45)+.3*noise(.35,300,2500)*np.exp(-t*90))
    if k=="boom":t=T(3.5);return .9*(np.sin(2*np.pi*(38*t+12*(1-np.exp(-t*5))))*np.exp(-t*1.6)+.7*noise(3.5,20,500)*np.exp(-t*1.8))
    if k=="hit":t=T(2.6);return .75*(np.sin(2*np.pi*(41*t+5*(1-np.exp(-t*9))))*np.exp(-t*1.7)+.25*noise(2.6,60,900)*np.exp(-t*8))
    if k=="heart":t=T(.8);b=lambda o:np.where(t>o,np.sin(2*np.pi*52*(t-o))*np.exp(-np.maximum(t-o,0)*16),0);return .9*b(0)+.7*b(.25)
    if k=="whoosh":t=T(2);return .45*noise(2,200,2500)*np.sin(np.pi*t/2)**2
    if k=="thunder":t=T(4);return .55*noise(4,25,350)*np.minimum(t*6,1)*np.exp(-t*.9)
    if k=="sizzle":t=T(1.6);return .22*noise(1.6,2500,9000)*np.minimum(t*8,1)*np.exp(-t*1.6)
    if k=="static":t=T(1);return .12*noise(1,800,6000)*np.exp(-t*2.5)
    if k=="ring":t=T(1.6);return .22*sum(np.sin(2*np.pi*f*t)*np.exp(-t*a) for f,a in((2637,4),(4186,6),(6271,9)))
    if k=="door":t=T(2);return .35*(noise(2,40,700)*np.exp(-t*2.2)+.5*np.sin(2*np.pi*60*t)*np.exp(-t*5))
    if k=="alarm":t=T(3.2);return .1*np.sign(np.sin(2*np.pi*np.where(t%.8<.4,620,465)*t))*np.minimum(1,(3.2-t))
def note(f,d,a=.004,k=1.6):
    t=T(d);return sum(np.sin(2*np.pi*f*(i+1)*t*(1+.0003*i*i))*np.exp(-t*k*(1+.55*i))/(i+1)**1.5 for i in range(6))*np.minimum(t/a,1)*np.minimum(1,(d-t)*8)
hz=lambda m:440*2**((m-69)/12)
def music(k,d):
    n=int(d*SR);x=np.zeros(n+SR*6);t=np.arange(len(x))/SR
    def put(s,y,g):
        a=int(s*SR)
        if a<n:e=min(len(x),a+len(y));x[a:e]+=g*y[:e-a]
    def pad(ch,L,g):
        for i in range(int(d/L)+1):
            q=T(L+2);e=np.minimum(q/2,1)*np.minimum(1,(L+2-q)/2)
            put(i*L,sum((np.sin(2*np.pi*hz(m)*q)+.5*np.sin(2*np.pi*hz(m)*1.004*q)+.25*np.sin(4*np.pi*hz(m)*.998*q)) for m in ch[i%len(ch)])*e,g)
    if k=="none":return x[:n]
    if k=="tense":
        pad([[38,45,50],[38,46,50]],4,.05)
        for i in range(int(d/.25)+1):put(i*.25,note(hz([38,38,50,38,41,38,49,38][i%8]),.3,k=9),.22 if i%4 else .34)
    if k=="dark":
        pad([[33,40,45],[32,39,44]],5,.075)
        for i in range(int(d/2.5)+1):put(i*2.5+.3,note(hz([69,68,64,65][i%4]),3,k=1.2),.09)
    if k=="sad":
        C=[[45,60,64,69,72],[41,57,60,65,69],[48,55,60,64,67],[43,55,59,62,67]];pad([c[:3] for c in C],4,.025)
        for i in range(int(d)+1):
            c=C[(i//4)%4];put(i,note(hz(c[[4,2,3,1][i%4]]),3.5),.2)
            if i%4==0:put(i,note(hz(c[0]),4),.25)
    if k=="waltz":
        C=[[48,64,67,72],[43,62,67,71],[45,60,64,69],[41,60,65,69]]
        for i in range(int(d/.42)+1):
            c=C[(i//3)%4];put(i*.42,note(hz(c[0] if i%3==0 else c[1+i%2]),1.4,k=3),.2);
            if i%3==0:put(i*.42,note(hz(c[3]+12),1.6,k=2.5),.13)
    if k=="hero":
        C=[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]];pad(C,3.2,.055)
        for i in range(int(d/.4)+1):put(i*.4,note(hz(C[(i//8)%4][[0,2,3,2][i%4]]+12),1.2,k=3),.13)
    return x[:n]
def main(n):
    t=None
    def say(text,sid,speed):
        """Every spoken line is cached, so remixing takes seconds."""
        nonlocal t
        f=W+"tts/"+hashlib.sha1(f"{text}|{sid}|{speed}".encode()).hexdigest()+".npy"
        if os.path.exists(f):return np.load(f)
        import sherpa_onnx as s
        t=t or s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=D+"model.onnx",voices=D+"voices.bin",tokens=D+"tokens.txt",data_dir=D+"espeak-ng-data"),num_threads=1)))
        x=np.array(t.generate(text,sid=sid,speed=speed).samples,dtype="float32");np.save(f,x);return x
    ep=EPS[n-1];at=2.6 if n>1 else 0.0;shots=[];vo=[];fx=[]
    # episode 1 opens cold; the others open on a 2.6s title card. All close on a 3.2s end card.
    if n>1:shots.append(dict(bg="title",ch=[],start=0,dur=2.6,lines=[],music="dark"));fx.append((0,"hit"))
    for q in ep["shots"]:
        q=dict(q);p=q.get("pre",.35);L=[]
        for who,en,tr,o in q["lines"]:
            p+=o.get("pause",0)
            x=say(o.get("say",en).replace("...",",") if len(en)>4 else en,V[who],round(o.get("speed",1)*TONE.get(who,(0,0,1))[2],3))
            st,warm,_=TONE.get(who,(0,0,1))
            if st:x=shift(x,st);x=x+warm*filt(x,70,260)+.25*filt(x,2500,7000)
            i=np.flatnonzero(np.abs(x)>.01);x=x[max(0,i[0]-400):i[-1]+1500]
            x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.14
            if o.get("fx")=="radio":x=np.tanh(filt(x,450,2600)*3)*.3+.012*noise(len(x)/SR,600,4000)[:len(x)]
            if o.get("fx")=="pa":x=filt(x,250,4200)*1.15
            e=np.array([np.sqrt((x[int(k*SR/FPS):int((k+1.5)*SR/FPS)]**2).mean()) for k in range(int(len(x)/SR*FPS))])
            L.append(dict(who=who,en=en,tr=tr,a=p,b=p+len(x)/SR,env=[round(float(v),2) for v in np.clip(e/.2,0,1)]))
            vo.append((at+p,x));p+=len(x)/SR+.3
        d=q.get("dur",p+q.get("post",.35));d=round(d*FPS)/FPS
        for a,k in q.get("sfx",[]):fx.append((at+(a if a>=0 else d+a),k))
        q.update(start=at,dur=d,lines=L);q.pop("sfx",0);shots.append(q);at+=d
    end=3.2 if n<6 else 5.0
    shots.append(dict(bg="end",ch=[],start=at,dur=end,lines=[],music=shots[-1]["music"]));at+=end
    N=int(at*SR);v=np.zeros(N);m=np.zeros(N);f=np.zeros(N)
    def put(b,s,x):a=int(s*SR);e=min(N,a+len(x));b[a:e]+=x[:e-a]
    for s_,x in vo:put(v,s_,x)
    for s_,k in fx:put(f,s_,sfx(k))
    i=0
    while i<len(shots):
        j=i
        while j+1<len(shots) and shots[j+1]["music"]==shots[i]["music"]:j+=1
        a=shots[i]["start"];d=shots[j]["start"]+shots[j]["dur"]-a+.6;x=music(shots[i]["music"],d);q=np.arange(len(x))/SR
        put(m,a,x*np.minimum(q/.5,1)*np.minimum(1,(d-q)/.6));i=j+1
    r=noise(at,400,7000)
    for q in shots:
        a,b=int(q["start"]*SR),int((q["start"]+q["dur"])*SR)
        if q.get("rain"):f[a:b]+=r[a:b]*.11
        if q["bg"]=="corridor":f[a:b]+=filt(r[a:b],30,300)*.5
    env=np.convolve(np.abs(v),np.ones(4800)/4800,"same");duck=1-.45*np.clip(env/.05,0,1)
    m=(m+.45*conv(m,IR))*duck;m*=.075/max(1e-9,np.sqrt((m**2).mean()))
    y=v+.07*conv(v,IR)+m+f*.6+.12*conv(f,IR);t_=np.arange(N)/SR;y*=np.minimum(1,(at-t_)/1.0)
    sf.write(W+f"ep{n}.wav",np.tanh(y*1.1)*.9,SR);sf.write(W+f"voice{n}.wav",v,SR)
    json.dump(dict(n=n,title=ep["title"],tr=ep["tr"],total=at,shots=shots),open(W+f"ep{n}.json","w"))
    ts=lambda z:f"{int(z)//3600:02}:{int(z)//60%60:02}:{int(z)%60:02},{int(z%1*1000):03}"
    for l in("en","tr"):
        o=[(q["start"]+x["a"],q["start"]+x["b"]+.25,x[l]) for q in shots for x in q["lines"]]
        open(H+f"ep{n}.{l}.srt","w").write("".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n\n" for i,(a,b,x) in enumerate(o)))
    print(n,ep["title"],round(at,1),"s")
if __name__=="__main__":main(int(sys.argv[1]))
