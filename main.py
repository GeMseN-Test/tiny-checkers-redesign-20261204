import base64,json,os,urllib.request as u
from array import array
B="nG7HUNXr=s&k-5U5h%?OgQ`kIn=;aUMud(nNUJNxz9{vtCAFO~nw>S-uO{i8Cz-q|eY+>jz9rkNC2OoSZki-cek8taC7Z1_nu#->o(G<u18kco^ZGx%`+wg1Q`Wx*%j!6w?}RGb0shMX_2^6g{tn*n1ijo8?ad+m&jkC=1NqBf{meh!&kerc0+qfY@6QYFzXI*Q0pi_9+|LH?zXz+o0=T{uUcUuTt^<6&5M9m@ax{^HFUGaUYZewpa%z^sc#4skn1wd2*hRcjRkVXys$zzKv}TZmXqF~+nR$4JHCU7eMzj@Nqa{g|BuSJ7MzRG~q7_SnGB%_kB*ZdCvJy+AR%c^ZNO?zDWyV)zWH_NlNrk3Yl+$*SVm7)(NT`%(h7p!ygeRdUd}8H<#8GC>;#IY>X|95#!$Wjtb&GK$!?!=e@kmwf_@?ddR+qju&D?dYRwS>UhRum)jcB(2;_2}8_xt_;0t5yL4G|U|@fk56p}!2~(bs(-0t^!t5d;YU"
r=base64.b85decode(B)
S1,S2=[(r[i]|r[i+1]<<8)/1e5 for i in(0,2)]
CB,WA,WB,B1=[array('b',r[a:b])for a,b in((364,380),(380,386),(386,392),(392,398))]
B0=int.from_bytes(r[398:],'little',signed=1)
Y=[CB[(r[4+i//2]>>4)if i%2==0 else(r[4+i//2]&15)]for i in range(720)]+[0]*6
P=[sum((Y[f*6+k]+32)<<(16*k)for k in range(6))for f in range(121)]
R=[i//4 for i in range(32)];F=[i%4*2+(i//4&1)for i in range(32)]
I=lambda a,b:a*4+(b-(a&1))//2
D4=((1,-1),(1,1),(-1,-1),(-1,1))
def Z(p,q,v):
 j=q if v>0 else I(7-R[q],7-F[q])
 if abs(p)==1 and R[j]==7:return 120
 return j+(28 if abs(p)==2 else 0)+(0 if(p>0)==(v>0)else 60)
def C(b,s,i,e,y,o):
 for d,f in D4:
  if abs(e)==1 and d!=s:continue
  a2,c2=R[i]+2*d,F[i]+2*f
  if 0<=a2<8 and 0<=c2<8:
   j=I(a2,c2);m=I(R[i]+d,F[i]+f)
   if b[m]and(b[m]>0)!=(s>0)and not b[j]:
    w=abs(e)==1 and R[j]==7*(s>0)
    q=b[m];b[j]=e;b[i]=0;b[m]=0;y.append(j)
    if w:o.append(tuple(y))
    else:
     n=len(o);C(b,s,j,e,y,o)
     if len(o)==n:o.append(tuple(y))
    y.pop();b[m]=q;b[i]=e;b[j]=0
def G(b,s):
 o=[]
 for i in range(32):
  p=b[i]
  if p and(p>0)==(s>0):C(b,s,i,p,[i],o)
 if o:return o
 o=[]
 for i in range(32):
  p=b[i]
  if p and(p>0)==(s>0):
   for d,e in D4:
    a,c=R[i]+d,F[i]+e
    if 0<=a<8 and 0<=c<8:
     j=I(a,c)
     if not b[j]and(abs(p)==2 or d==s):o.append((i,j))
 return o
def A(b,m):
 p=b[m[0]];b[m[0]]=0;t=[]
 for k in range(1,len(m)):
  a,c=m[k-1],m[k]
  if abs(R[c]-R[a])==2:
   q=I((R[a]+R[c])//2,(F[a]+F[c])//2);t.append((q,b[q]));b[q]=0
 z=m[-1];w=0
 if abs(p)==1 and((p>0 and R[z]==7)or(p<0 and R[z]==0)):p=2 if p>0 else-2;w=1
 b[z]=p;return m[0],t,w
def U(b,m,u):
 a,t,w=u;z=m[-1];p=b[z]
 if w:p=1 if p>0 else-1
 b[z]=0
 for q,v in t:b[q]=v
 b[a]=p
def V(b,s):
 a=c=0;n=0
 for i,p in enumerate(b):
  if p:n+=1;a+=P[Z(p,i,s)];c+=P[Z(p,i,-s)]
 t=B0*S2
 for z,W in((a,WA),(c,WB)):
  for k in range(6):
   x=((((z>>(16*k))&65535)-32*n)*.25+B1[k])*S1;h=min(max(x,0.),1.);t+=W[k]*S2*h*h
 return t*1500
TT={};NC=[0];L=12000;M=9999
K=lambda b,s:bytes([x+2 for x in b]+[s+2])
K2=lambda m:len(m)>2 or abs(R[m[1]]-R[m[0]])==2
class X(Exception):pass
def S(b,s,d,al,be,y):
 NC[0]+=1
 if NC[0]>=L:raise X
 if d<=0:
  st=V(b,s)
  if st>=be:return be
  if st>al:al=st
  for m in[m for m in G(b,s)if K2(m)]:
   u=A(b,m);sc=-S(b,-s,0,-be,-al,y+1);U(b,m,u)
   if sc>=be:return be
   if sc>al:al=sc
  return al
 k=K(b,s);e=TT.get(k)
 if e and e[0]>=d and(not e[3]or(e[1]>=be if e[3]>0 else e[1]<=al)):return e[1]
 ms=G(b,s)
 if not ms:return-M+y
 ms.sort(key=lambda m:not K2(m))
 be2=-M;bm=ms[0];al2=al
 for q,m in enumerate(ms):
  u=A(b,m)
  if q==0:sc=-S(b,-s,d-1,-be,-al2,y+1)
  else:
   sc=-S(b,-s,d-1,-al2-1,-al2,y+1)
   if al2<sc<be:sc=-S(b,-s,d-1,-be,-al2,y+1)
  U(b,m,u)
  if sc>al2:al2=sc;be2=sc;bm=m
  if al2>=be:break
 TT[k]=(d,be2,bm,(be2>=be)-(be2<=al))
 return be2
def Bm(g):
 ps=g['position'].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[ch]for ch in ps[0]];s=1 if ps[1]=='b' else-1
 ms=g['legal_moves']
 if len(ms)==1:return ms[0]
 NC[0]=0;TT.clear();bm=None
 for d in range(1,13):
  try:S(b,s,d,-M,M,0)
  except X:break
  e=TT.get(K(b,s))
  if e:bm=e[2]
 if not bm:return ms[0]
 mv=''.join('abcdefgh'[F[i]]+str(R[i]+1)for i in bm)
 return mv if mv in ms else ms[0]
W=os.environ['MAKEFUN_ENV_URL']
def H(p,y):
 return json.load(u.urlopen(W+p,json.dumps(y).encode()))
while True:
 g=H('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  try:m=Bm(g)
  except Exception:m=g['legal_moves'][0]
  g=H('/move',{'game':g['game'],'move':m})
