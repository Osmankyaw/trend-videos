import sys,subprocess,numpy as np,soundfile as sf,math,json
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
# usage: python make.py videos/YYYY-MM-DD [tts] [stills] [check] [render] [finish]
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.abspath(sys.argv[1])+"/";sys.path.insert(0,OUT)
import content
from content import S,THUMB
VERT=getattr(content,"VERTICAL",False)  # True: 1080x1920 YouTube Short
SP=OUT+".work/";MODELS=HERE+"/.models/"
os.makedirs(SP,exist_ok=True)
W,H,FPS=(1080,1920,30) if VERT else (1920,1080,30)
SR=24000
def tts():
    import sherpa_onnx as s
    d=MODELS+"kokoro-en-v0_19/"
    t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=d+"model.onnx",voices=d+"voices.bin",tokens=d+"tokens.txt",data_dir=d+"espeak-ng-data"),num_threads=4)))
    out=[];T=0;audio=[];
    for sc in S:
        st=T;audio.append(np.zeros(int(.5*SR)));T+=.5;caps=[]
        for cap,sp in sc[4]:
            a=t.generate(sp or cap,sid=1,speed=1.0);x=np.array(a.samples);assert a.sample_rate==SR
            caps.append((T,T+len(x)/SR,cap));audio+= [x,np.zeros(int(.3*SR))];T+=len(x)/SR+int(.3*SR)/SR
        audio.append(np.zeros(int(.6*SR)));T+=.6
        out.append((st,T,caps))
    v=np.concatenate(audio);v=v/np.abs(v).max()*.85
    n=len(v);tt=np.arange(n)/SR;m=np.zeros(n)
    ch=[[110,220,261.6,329.6],[87.3,174.6,220,261.6],[130.8,196,261.6,329.6],[98,196,246.9,293.7]]
    L=6
    for k in range(int(tt[-1]/L)+1):
        a=max(0,int((k*L-1)*SR));b=min(n,int(((k+1)*L+1)*SR));q=tt[a:b]-k*L
        e=np.clip((q+1)/2,0,1)*np.clip((L+1-q)/2,0,1)
        for f in ch[k%4]:m[a:b]+=e*(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.003*q)+.2*np.sin(4*np.pi*f*q))
    m=m/np.abs(m).max()*.07*np.clip(tt/2,0,1)*np.clip((tt[-1]-tt)/3,0,1)
    sf.write(SP+"mix.wav",np.clip(v+m,-1,1),SR);sf.write(SP+"voice.wav",v,SR)
    json.dump(out,open(SP+"t.json","w"));print("duration",T)
def F(sz,b="Bold"):return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{b}.otf",sz)
_c={}
def f(sz,b="Bold"):
    if (sz,b) not in _c:_c[sz,b]=F(sz,b)
    return _c[sz,b]
def ease(x):x=min(1,max(0,x));return 1-(1-x)**3
BG=(14,17,28);WH=(245,246,250);MU=(160,167,186)
def mix(c,a,b=BG):return tuple(int(b[i]+(c[i]-b[i])*a) for i in range(3))
def bgimg(ac):
    y,x=np.mgrid[0:H,0:W];gx,gy=(800,350) if VERT else (1500,250);g=np.exp(-(((x-gx)/900)**2+((y-gy)/700)**2))[...,None]*.2
    return Image.fromarray((np.array(BG)*(1-g)+np.array(ac)*g).astype('uint8'))
_b={}
def wrap(d,t,ft,w):
    L=[""]
    for q in t.split():
        c=(L[-1]+" "+q).strip()
        if d.textlength(c,font=ft)<=w:L[-1]=c
        else:L.append(q)
    return L
def fit(d,t,sz,w,b="ExtraBold"):
    while d.textlength(t,font=f(sz,b))>w:sz-=4
    return f(sz,b)
def visual(d,v,ac,t):
    k=v[0];X0,X1=1010,1800;cx=(X0+X1)//2
    p=ease((t-1.2)/1.0);a=min(1,max(0,(t-1.0)/.5))
    if k=="years":
        d.text((cx-190,450),v[1],font=f(120),fill=mix(WH,a),anchor="mm")
        d.text((cx+190+20,450),v[2],font=f(120),fill=mix(WH,ease((t-1.8)/.8)),anchor="mm")
        d.line((cx-14,450,cx+34,450),fill=mix(MU,a),width=8)
        d.line((cx-190,560,cx-190+int(400*p),560),fill=mix(ac,a),width=8)
    elif k=="bars":
        d.text((X0,190),v[1],font=f(32,"Medium"),fill=mix(MU,a))
        for i,(l,val,s) in enumerate(v[2]):
            q=ease((t-1.2-i*.6)/1);x=X0+i*270;h=int(420*val/max(z[1] for z in v[2])*q)
            d.rounded_rectangle((x,730-h,x+200,730),10,fill=ac if (i==v[3] if len(v)>3 else val==max(z[1] for z in v[2])) else mix(ac,.45))
            if q>.05:
                d.text((x+100,715-h),s,font=f(48),fill=mix(WH,q),anchor="ms")
                d.text((x+100,750),l,font=f(30,"Medium"),fill=mix(MU,q),anchor="mt")
    elif k=="timeline":
        d.line((X0+20,230,X0+20,230+int(160*(len(v[1])-1)*ease((t-1)/5))),fill=mix(ac,.5),width=6)
        for i,(l,s) in enumerate(v[1]):
            q=ease((t-1.5-i*1.7)/.6);y=230+i*160
            if q>0:
                d.ellipse((X0+4,y-16,X0+36,y+16),fill=mix(ac,q))
                d.text((X0+80,y-8),l,font=f(50),fill=mix(WH,q),anchor="ls" if 0 else "lm")
                d.text((X0+80,y+44),s,font=f(36,"Medium"),fill=mix(MU,q),anchor="lm")
    elif k=="stats":
        n=len(v[1])
        for i,(b,s) in enumerate(v[1]):
            q=ease((t-1.2-i*.7)/.8);x=cx+(i-(n-1)/2)*380
            d.text((x,430),b,font=f(200 if n>1 else 170,"ExtraBold"),fill=mix(ac,q),anchor="mm")
            d.text((x,575 if n>1 else 300),s,font=f(44,"Medium"),fill=mix(WH,q),anchor="mm")
        d.text((cx,700),v[2],font=f(36,"SemiBold"),fill=mix(WH if n==1 else MU,ease((t-2.6)/.8)),anchor="mm")
    elif k=="split":
        n1,n2=v[2] if len(v)>2 else ("Dem","Rep")
        for i,(l,x,y) in enumerate(v[1]):
            q=ease((t-1.2-i*.8)/1.2);yy=280+i*250;w=X1-X0
            d.text((X0,yy-75),l,font=f(44),fill=mix(WH,a))
            m=int(w*x/(x+y))
            d.rectangle((X0,yy,X0+int(m*q),yy+90),fill=(74,134,232))
            d.rectangle((X1-int((w-m-6)*q),yy,X1,yy+90),fill=(214,72,72))
            if q>.6:
                d.text((X0+20,yy+45),f"{n1} {x}",font=f(42),fill=WH,anchor="lm")
                d.text((X1-20,yy+45),f"{n2} {y}",font=f(42),fill=WH,anchor="rm")
    elif k=="facts":
        y=230
        for i,s in enumerate(v[1]):
            q=ease((t-1.2-i*1.2)/.7)
            d.rounded_rectangle((X0,y+4,X0+10,y+52*len(wrap(d,s,f(44,"SemiBold"),740))),5,fill=mix(ac,q))
            for l in wrap(d,s,f(44,"SemiBold"),740):
                d.text((X0+45,y),l,font=f(44,"SemiBold"),fill=mix(WH,q));y+=56
            y+=44
    elif k=="score":
        d.text((cx,230),v[5],font=f(38,"Medium"),fill=mix(MU,a),anchor="mm")
        for x,n,s,c in((cx-210,v[1],v[2],ac),(cx+210,v[3],v[4],WH)):
            d.text((x,320),n,font=f(56),fill=mix(WH,a),anchor="mm")
            d.text((x,520),s,font=fit(d,max(v[2],v[4],key=len),280,340),fill=mix(c,p),anchor="mm")
        d.line((cx-28,520,cx+28,520),fill=mix(MU,a),width=10)
def vframe(i,T,t):
    # Short layout: text on top, visual in the middle, captions above the YouTube buttons
    rk,ti,sub,ac,_,v=S[i];st,en,caps=T[i]
    if i not in _b:_b[i]=bgimg(ac)
    im=_b[i].copy();d=ImageDraw.Draw(im);e=ease(t/.7);dx=int((1-e)*-80);a=min(1,t/.4);intro=v[0]=="intro"
    y=560 if intro else 170
    if rk:d.text((70+dx,y),f"#{rk}",font=f(210,"ExtraBold"),fill=mix(ac,a));y+=260
    sz=128 if intro else 92
    for l in wrap(d,ti,f(sz,"ExtraBold"),900):d.text((70+dx,y),l,font=f(sz,"ExtraBold"),fill=mix(WH,a));y+=int(sz*1.13)
    if intro:d.rectangle((70,y+25,70+int(300*e),y+37),fill=ac);y+=50
    for l in wrap(d,sub,f(46,"Medium"),900):d.text((70+dx,y+20),l,font=f(46,"Medium"),fill=mix(ac if intro else MU,ease((t-.4)/.6)));y+=58
    if not intro:
        # visual() draws in landscape coordinates: draw there on matching background, then place it
        box=(975,180,1835,790);w,h=950,674;px,py=65,max(760,y+70)
        lay=Image.new("RGB",(1920,1080),BG);lay.paste(_b[i].crop((px,py,px+w,py+h)).resize((box[2]-box[0],box[3]-box[1])),box[:2])
        visual(ImageDraw.Draw(lay),v,ac,t);im.paste(lay.crop(box).resize((w,h),Image.LANCZOS),(px,py))
    g=st+t
    for s,q,c in caps:
        if s-.1<=g<q+.25:
            L=wrap(d,c,f(52),880);yy=1590-len(L)*33
            for l in L:d.text((W//2,yy),l,font=f(52),fill=WH,anchor="mm");yy+=66
    d.rectangle((0,0,int(W*g/T[-1][1]),12),fill=ac)
    fd=min(1,(en-g)/.25)
    if fd<1:im=Image.blend(Image.new("RGB",(W,H),BG),im,max(0,fd))
    return im
def frame(i,T,t):
    if VERT:return vframe(i,T,t)
    rk,ti,sub,ac,_,v=S[i];st,en,caps=T[i]
    if i not in _b:_b[i]=bgimg(ac)
    im=_b[i].copy();d=ImageDraw.Draw(im);e=ease(t/.7);dx=int((1-e)*-80);a=min(1,t/.4)
    if rk or v[0]!="intro":
        if rk:d.text((120+dx,150),f"#{rk}",font=f(260,"ExtraBold"),fill=mix(ac,a))
        L=wrap(d,ti,f(96,"ExtraBold"),800);y=490 if rk else 300
        for l in L:d.text((120+dx,y),l,font=f(96,"ExtraBold"),fill=mix(WH,a));y+=108
        d.text((120+dx,y+20),sub,font=f(42,"Medium"),fill=mix(MU,ease((t-.4)/.6)))
        visual(d,v,ac,t)
    else:
        L=wrap(d,ti,f(150,"ExtraBold"),1500);y=250
        for l in L:d.text((120+dx,y),l,font=f(150,"ExtraBold"),fill=mix(WH,a));y+=170
        d.rectangle((120,y+30,120+int(300*e),y+42),fill=ac)
        d.text((120+dx,y+75),sub,font=f(56,"Medium"),fill=mix(ac,ease((t-.4)/.6)))
    g=st+t
    for s,q,c in caps:
        if s-.1<=g<q+.25:
            L=wrap(d,c,f(42,"SemiBold"),1560)
            if len(L)>1:L=wrap(d,c,f(42,"SemiBold"),d.textlength(c,font=f(42,"SemiBold"))/2+170)
            y=950-(len(L)-1)*28
            for l in L:d.text((W//2,y),l,font=f(42,"SemiBold"),fill=WH,anchor="mm");y+=56
    d.rectangle((0,H-10,int(W*g/T[-1][1]),H),fill=ac)
    fd=min(1,(en-g)/.25)
    if fd<1:im=Image.blend(Image.new("RGB",(W,H),BG),im,max(0,fd))
    return im
def seg(i):
    T=json.load(open(SP+"t.json"));a=round(T[i][0]*FPS);b=round(T[i][1]*FPS)
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-threads","1",f"{SP}s{i:02}.mp4"],stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(frame(i,T,n/FPS-T[i][0]).tobytes())
    p.stdin.close();assert p.wait()==0
if __name__=="__main__":
    if "tts" in sys.argv:tts()
    if "stills" in sys.argv:
        T=json.load(open(SP+"t.json"));cw,cx=(360,640) if VERT else (640,360);n=len(S) if VERT else 3;sh=Image.new("RGB",(cw*n,cx*math.ceil(len(S)/n)))
        for i in range(len(S)):sh.paste(frame(i,T,T[i][1]-T[i][0]-1.0).resize((cw,cx)),((i%n)*cw,(i//n)*cx))
        sh.save(SP+"sheet.png")
    if "render" in sys.argv:
        with Pool(4) as p:p.map(seg,range(len(S)),chunksize=1)
        open(SP+"l.txt","w").write("".join(f"file '{SP}s{i:02}.mp4'\n" for i in range(len(S))))
        subprocess.check_call(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",SP+"l.txt","-i",SP+"mix.wav","-c:v","copy","-af","loudnorm=I=-15:TP=-1.5","-ar","48000","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT+"video.mp4"])
    if "check" in sys.argv:
        import sherpa_onnx as s
        d=MODELS+"sherpa-onnx-whisper-base.en/base.en-"
        r=s.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",num_threads=4)
        x,sr=sf.read(SP+"voice.wav",dtype="float32")
        for a,b,c in json.load(open(SP+"t.json")):
            q=r.create_stream();q.accept_waveform(sr,x[int(a*sr):int(b*sr)]);r.decode_stream(q);print(q.result.text)
    if "finish" in sys.argv:
        T0=json.load(open(SP+"t.json"));print("duration",T0[-1][1])
        if VERT:sys.exit()  # Shorts take their cover from a video frame
        im=bgimg((255,196,61));d=ImageDraw.Draw(im)
        for y,t,sz,c in zip((130,330,690),THUMB,(170,290,200),(WH,(255,196,61),WH)):
            d.text((100,y),t,font=fit(d,t,sz,1720),fill=c)
        im.resize((1280,720)).save(OUT+"thumbnail.png")
        L=[]
        for i,((a,b,c),q) in enumerate(zip(json.load(open(SP+"t.json")),S)):
            L.append(f"{int(a)//60}:{int(a)%60:02} "+(f"#{q[0]} {q[1]}" if q[0] else ("Intro" if i==0 else "Your turn" if i==len(S)-1 else q[1])))
        p=OUT+"description.txt";x=open(p).read().replace("@@CHAPTERS@@","\n".join(L));open(p,"w").write(x);print(x)
