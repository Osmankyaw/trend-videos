# Who Climbs the Endless Stairs? Motivation, Talent, Discipline
from engine import *
LINES=[("A hundred steps. Three climbers. Only one reaches the top.",.45),
("Motivation explodes off the start. Fast, loud, full of fire.",.35),
("But fire without fuel burns out. Close to the top, the feeling is gone.",.6),
("Talent finds it easy. Too easy. So it skips steps.",.35),
("And every skipped step is a place to fall.",.9),
("Discipline is not exciting. One step. Then the next. Rain or shine.",.5),
("It passes Talent. It passes Motivation. It just keeps going.",.6),
("Motivation starts the climb. Discipline finishes it.",.7),
("Which one are you?",0)]
TAIL=1.6
SW,SH,HIP=58,40,84;N=100
RED,YEL,CYA=(255,86,74),(255,196,61),(54,211,224)
NAMES=(("MOTIVATION",RED),("TALENT",YEL),("DISCIPLINE",CYA))
def keys(t,K):
    if t<=K[0][0]:return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b:return lerp(x,y,(t-a)/(b-a))
    return K[-1][1]
def plan(T):
    go=T[1][0]-.1;fall=lerp(T[4][0],T[4][1],.62);top=T[7][0]+1.0
    return go,fall,top
def pos(T):
    go,fall,top=plan(T)
    mot=[(go,0),(T[1][1],56),(T[2][0]+1.2,69),(T[2][0]+2.6,75),(T[2][1]-.3,78)]
    tal=[(go,0),(T[2][1],40),(T[3][0],46),(fall,88)]
    return mot,tal,[(go,0),(top,N)]
def gx(s):return s*SW
def gy(s):return -s*SH
def stepf(c,s,stride,t,color,lean,air=0.,wind=1.,mood="calm",x0=0,moving=True):
    """climbing pose at step position s with a stride of `stride` steps"""
    k=math.floor(s/stride);f=s/stride-k;f=smooth(f)*.6+f*.4 if moving else f
    b=(k-.5+f)*stride;hop=math.sin(math.pi*f)*air
    line=lambda u:gy(u)
    hip=(gx(b)+x0,line(b)-HIP-hop+(4*math.cos(4*math.pi*f) if moving else 0))
    st=(gx(k*stride)+x0,gy(max(0,k*stride))-6);u=lerp((k-1)*stride,(k+1)*stride,smooth(f))
    sw=(gx(u)+x0,gy(max(0,u))-6-math.sin(math.pi*f)*(34+hop*.5))
    if hop>0:st=(st[0]+hop*.25*(2*f-1)*2,st[1]-hop*.9)
    odd=k%2;feet=(st,sw) if odd else (sw,st)
    a=math.sin(math.pi*f-math.pi/2)*(1 if odd else -1)*(.9 if moving else 0);sx=hip[0]+math.sin(lean)*60;sy=hip[1]-58
    hands=[(sx+20+d*46,sy+44-abs(d)*18) for d in(-a,a)]
    return figure(c,hip,feet,hands,lean,color,t,wind=wind,mood=mood)
def sit(c,s,color,t,p,dim):
    x,y=gx(s),gy(s);hip=(x-8,y-14);b=math.sin(t*2)*2
    figure(c,hip,[(x-SW-26,y+SH-6),(x-SW-6,y+SH-6)],[(x-58,y-2+b),(x-46,y+2+b)],lerp(.1,.5,p),color,t,face=-1,nod=.75*p,wind=.12,dim=dim,mood="out" if p>.6 else "calm")
def stand(c,x,y,color,t,up=0.,wind=.5,ph=0,mood="calm"):
    b=math.sin(t*3+ph)*2;hip=(x,y-HIP-26+b*.6)
    hn=[(x-22,hip[1]+10),(x+24,hip[1]+8)];hu=[(x-44,hip[1]-128+math.sin(t*9)*6),(x+44,hip[1]-132-math.sin(t*9)*6)]
    return figure(c,hip,[(x-16,y-6),(x+16,y-6)],[(lerp(p[0],q[0],up),lerp(p[1],q[1],up)) for p,q in zip(hn,hu)],.02,color,t,wind=wind,mood=mood)
def walk(c,s,t,e):
    x,y=gx(s),gy(N);q=e*3;k=int(q);f=q-k;L=46;st=(x+L*(.5-f),y-6);sw=(x+L*(f-.5),y-6-math.sin(math.pi*f)*22)
    a=math.sin(math.pi*(f-.5))*(1 if k%2 else -1);hip=(x,y-HIP-24+abs(f-.5)*6)
    figure(c,hip,(st,sw) if k%2 else (sw,st),[(x+8+d*34,hip[1]-2-abs(d)*10) for d in(-a,a)],.06,CYA,t,wind=.45)
def flame(c,x,y,r,t,a=1.):
    glow(c,x,y,r*5,(255,120,40),.35*a)
    for q,cc in((1,(255,96,40)),(.62,(255,170,50)),(.32,(255,236,170))):
        h=r*q*(1+.18*math.sin(t*23+q*9));p=skia.Path();p.moveTo(x-h*1.1,y-h*1.9)
        p.quadTo(x+h*1.0,y-h*.6,x+h*.75,y+h*.3);p.quadTo(x,y+h*1.3,x-h*.75,y+h*.3);p.quadTo(x-h*.9,y-h*.6,x-h*1.1,y-h*1.9);c.drawPath(p,P(cc,a))
def talent(c,t,T,fall,tal):
    if t<fall:
        s=keys(t,tal);stepf(c,s,3,t,YEL,.16,air=46 if t>plan(T)[0] else 0,wind=1.1,moving=t>plan(T)[0],x0=0);return s
    u=t-fall;s0,s1=88,70;d=1.5
    if u<d:
        e=u/d;s=lerp(s0,s1,e);hp=abs(math.sin(math.pi*(e*3+.35)))*70*(1-e*.7)
        c.save();c.translate(gx(s),gy(s)-52-hp);c.rotate(-e*360*2.2)
        figure(c,(0,20),[(-50,70+10*math.sin(t*20)),(46,62)],[(-62,-50),(64,-58+12*math.sin(t*22))],.1,YEL,t,wind=.9);c.restore();return s
    sit(c,s1,YEL,t,smooth((u-d)/.6),smooth((u-d-1)/1)*.35);return s1
def where(t,T):
    go,fall,top=plan(T);m,ta,di=pos(T);s=keys(t,ta) if t<fall else lerp(88,70,clamp((t-fall)/1.5))
    return keys(t,m),s,keys(t,di)
def camera(t,T):
    """centre of view in world pixels and zoom"""
    a=lambda i,x:(gx(x),gy(x)-70)
    def target(i,t):
        m,ta,d=where(t,T)
        if i==0:return (-90,-60,1.38)
        s,z=(m,1.5) if i in(1,2) else (ta,1.38) if i in(3,4) else (d,1.45) if i<=6 else (N+2.4,1.3)
        return (gx(s)+30,gy(s)-60,z)
    i=max([k for k in range(9) if t>=T[k][0]-.35] or [0]);p=target(i,t)
    if i:
        e=smooth((t-(T[i][0]-.35))/.8)
        if e<1:q=target(i-1,t);p=tuple(lerp(x,y,e) for x,y in zip(q,p))
    return p
def backdrop(c,t,cx,cy,dawn,storm):
    vgrad(c,[mixc(mixc((9,12,30),(8,9,17),storm),(46,44,92),dawn),mixc(mixc((24,32,66),(18,22,36),storm),(206,110,92),dawn),mixc(mixc((40,48,84),(26,31,46),storm),(255,190,112),dawn)],0,1500)
    for i in range(90):
        x=(rnd(i)*1300-cx*.015)%1180-50;y=(rnd(i+500)*1250-cy*.02)%1250
        c.drawCircle(x,y,1.2+rnd(i+9)*1.8,P((220,228,255),(.25+.5*rnd(i+3)*(.6+.4*math.sin(t*2+i)))*(1-storm*.85)*(1-dawn*.8)))
    a=(1-storm*.8)*(1-dawn);glow(c,850,560,230,(150,170,230),.4*a);c.drawCircle(850,560,50,P((226,232,250),a))
    for l,(amp,base,k,cc) in enumerate(((150,1120,.03,(30,38,74)),(120,1290,.06,(20,26,54)))):
        pts=[(-20,1940)]
        for x in range(-20,1101,20):
            u=(x+cx*k)/170.+l*7;pts.append((x,base-amp*(.6*math.sin(u)+.35*math.sin(u*2.3+1)+.14*math.sin(u*5.1))-cy*k*.35))
        pts.append((1100,1940));c.drawPath(path(pts,True),P(mixc(mixc(cc,(14,17,27),storm),(112,66,94),dawn*.8)))
def rain(c,t,a):
    p=P((170,195,235),.34*a,w=2.5)
    for i in range(110):
        v=1500+600*rnd(i);x=(rnd(i+70)*1400-t*v*.22)%1300-60;y=(rnd(i+7)*2100+t*v)%2100-100;c.drawLine(x,y,x-11,y+48,p)
def draw(c,t,T):
    go,fall,top=plan(T);cx,cy,z=camera(t,T);m,ta,d=where(t,T)
    dawn=smooth((t-(top-2.2))/3);storm=smooth((t-T[5][0]-1.2)/1.5)*(1-smooth((t-T[6][1]+.8)/1.6))
    sh=14*math.exp(-6*(t-fall-.45)) if t>fall+.45 else 0
    backdrop(c,t,cx,cy,dawn,storm)
    c.save();c.translate(540+math.sin(t*70)*sh,1010+math.cos(t*61)*sh);c.scale(z,z);c.translate(-cx,-cy)
    # stairs
    a=max(0,int((cx-700)/SW));b=min(N,int((cx+760)/SW)+1);bot=cy+1100
    edge=mixc(mixc((116,134,190),(84,98,130),storm),(255,206,140),dawn);face=mixc((27,33,58),(66,42,66),dawn)
    pts=[(-900,bot),(-900,SH)]
    if a==0:pts=[(-900,bot),(-900,0),(gx(.5),0)];a=1
    else:pts=[(gx(a-.5),bot),(gx(a-.5),gy(a))]
    for k in range(a,b+1):pts+=[(gx(k-.5),gy(k)),(gx(k+.5),gy(k))]
    if b==N:pts+=[(gx(N+30),gy(N))]
    top_=pts[1:];pts+=[(pts[-1][0],bot)]
    c.drawPath(path(pts,True),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(cx,cy+40),(cx,cy+720)],[col(face),col((8,10,20))])))
    c.drawPath(path(top_),P(edge,w=6))
    for k in range(10,N+1,10):
        if a-1<=k<=b:text(c,str(k),gx(k),gy(k)+SH+10,30,edge,.9)
    # summit beacon
    if b==N:
        fx=gx(N+4.3);lit=smooth((t-top)/.5)
        glow(c,fx,gy(N)-190,620,(255,190,90),.25+.45*lit)
        c.drawLine(fx,gy(N),fx,gy(N)-230,P(WHITE,w=9));q=[(fx,gy(N)-228)]
        for i in range(8):q.append((fx+i*17,gy(N)-228+math.sin(t*7-i*.7)*i*1.5))
        q+=[(x,y+70) for x,y in q[::-1]];c.drawPath(path(q,True),P(mixc((255,196,61),CYA,lit)))
    # climbers: hook line-up on the ground, then the climb
    if t<go:
        for i,(n,k) in enumerate(NAMES):
            x=-330+i*150;r=stand(c,x,0,k,t,ph=i*2);text(c,n,x,-262-(i%2)*36,32,k,smooth((t-.3-i*.25)/.3))
    else:
        off=1-smooth((t-go)/.8)
        # motivation
        rest=T[2][1]-.3
        c.save();c.translate(-330*off,0)
        if t<rest+.25:
            p=where(t,T)[0];v=(keys(t+.05,pos(T)[0])-p)/.05;hot=clamp(v/9)
            stepf(c,p,1 if v<6 else 2,t,RED,.1+.24*hot,air=12*hot,wind=.15+1.1*hot,mood="fierce" if hot>.4 else "calm")
            for j in range(5):
                if hot>.05:flame(c,gx(p)-46-j*26,gy(p)-96-math.sin(t*20+j)*10+j*17,(24-j*3.4)*(.35+.65*hot),t+j,hot**.5*(1-j*.13))
            if hot<.5:
                for j in range(5):
                    u=(t*.7+j*.2)%1;c.drawCircle(gx(p)-30-u*20,gy(p)-150-u*130,8+u*20,P((170,174,190),.3*(1-u)*(1-hot*2)))
        else:sit(c,m,RED,t,smooth((t-rest-.25)/.7),smooth((t-rest-1.3)/1)*.35)
        c.restore();c.save();c.translate(-180*off,0);talent(c,t,T,fall,pos(T)[1]);c.restore()
        if fall<t<fall+.5:text(c,"!",gx(88)+80,gy(88)-210,110,YEL,1-smooth((t-fall-.3)/.2))
        # discipline
        if t<top:stepf(c,d,1,t,CYA,.12,x0=-30*off,wind=.35+storm*.7)
        else:
            e=smooth((t-top)/1.0);s=N+e*1.8
            if e<1:walk(c,lerp(N-.5,N+1.8,(t-top)/1.0),t,(t-top)/1.0)
            else:stand(c,gx(s)-SW*.0,gy(N),CYA,t,up=smooth((t-top-1)/.35),wind=.7)
    c.restore()
    if storm>0:rain(c,t,storm)
    # vignette behind the text
    c.drawRect(skia.Rect(0,0,W,620),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,620)],[col((5,7,16),.82-.35*dawn),col((5,7,16),0)])))
    c.drawRect(skia.Rect(0,1380,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1380),(0,1560)],[col((5,7,16),0),col((5,7,16),.85)])))
    # headline
    def head(big,k,sub,t0,t1):
        if t0<=t<t1:u=t-t0;text(c,big,540,330,118,k,pop=pop(u));text(c,sub,540,412,54,WHITE,smooth((u-.25)/.25),kind="sub")
    S=[x[0]-.1 for x in T];rest=T[2][1]-.3
    if t<S[1]:text(c,"WHO CLIMBS THE",540,290,96,pop=pop(t+.35));text(c,"ENDLESS STAIRS?",540,412,128,YEL,pop=pop(t+.15))
    head("MOTIVATION",RED,"starts on fire.",S[1],S[2]);head("MOTIVATION",RED,"runs out of fuel.",S[2],S[3])
    head("TALENT",YEL,"skips steps.",S[3],fall);head("TALENT",YEL,"finds the gap.",fall,S[5])
    head("DISCIPLINE",CYA,"one step. Then the next.",S[5],S[6]);head("DISCIPLINE",CYA,"just keeps going.",S[6],S[7])
    if S[7]<=t<S[8]:
        head("MOTIVATION STARTS IT.",RED,"",S[7],T[7][0]+1.55);head("DISCIPLINE FINISHES IT.",CYA,"",T[7][0]+1.55,S[8])
    if t>=S[8]:text(c,"WHICH ONE",540,310,120,pop=pop(t-S[8]));text(c,"ARE YOU?",540,450,140,CYA,pop=pop(t-S[8]-.15))
    if rest<t<S[3]:cross(c,540,520,48,p=(t-rest)/.3)
    if fall+1.5<t<S[5]:cross(c,540,520,48,p=(t-fall-1.5)/.3)
    # scoreboard: steps out of 100
    if t>go:
        A=smooth((t-go)/.4);out=(t>rest,t>fall+1.5,False)
        for i,((n,k),s) in enumerate(zip(NAMES,(m,ta,d))):
            x=210+i*330;cc=mixc(k,(95,100,118),.65) if out[i] else k
            text(c,n,x,1500,40,cc,A);c.drawRoundRect(skia.Rect(x-130,1520,x+130,1534),7,7,P((60,66,88),A))
            c.drawRoundRect(skia.Rect(x-130,1520,x-130+max(14,260*min(1,s/N)),1534),7,7,P(cc,A));text(c,f"STEP {int(min(s,N))}",x,1578,34,(200,206,222) if out[i] else WHITE,A,kind="sub")
def sfx(T):
    go,fall,top=plan(T);M,A,D=pos(T);o=[(0.05,"whoosh",.5),(go,"whoosh",.9)]
    def steps(K,a,b,stride,g):
        last=None;t=a
        while t<b:
            k=math.floor(keys(t,K)/stride)
            if last is not None and k!=last:o.append((t,"step",g))
            last=k;t+=.01
    steps(M,go,T[2][1]-.3,2,.55);steps(A,T[3][0]-.3,fall,3,.7);steps(D,T[5][0]-.3,top,1,.8)
    o+=[(T[i][0]-.1,"pop",.3) for i in(1,2,3,5,6,8)]
    o+=[(T[2][1]-.3,"fail",.45),(fall,"whoosh",1.)]+[(fall+x,"thud",g) for x,g in((.35,.7),(.85,.6),(1.35,.8))]+[(fall+1.6,"fail",.45)]
    o+=[(T[5][0]+1,f"rain{T[6][1]+.6-T[5][0]-1:.2f}",.16),(top+.6,"chime",.7)]
    return o
