import json as J,os
from urllib.request import Request as R,urlopen as U
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
Q=lambda s:(s&3)*2+((s>>2)&1)
ST=[[] for _ in range(32)];JU=[[] for _ in range(32)]
for s in range(32):
 r=s>>2;f=Q(s)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   t=a*4+(b>>1);ST[s].append((t,dr))
   c=r+2*dr;d=f+2*df
   if 0<=c<8 and 0<=d<8:JU[s].append((t,c*4+(d>>1)))
RB=(6,2,3,5,7,10,16,0);FB=(0,1,3,4,4,3,1,0);KB=(0,2,4,6,6,4,2,0)
PM=tuple(RB[s>>2]+FB[Q(s)] for s in range(32))
PK=tuple(KB[s>>2]+KB[Q(s)] for s in range(32))
TT={};N=0;LIM=6000;TOT=0;KL=[[0,0] for _ in range(64)]
K=lambda p:abs(p[1]-p[0])>5
def S(b,v,P,m):
 s=0
 while b:
  l=b&-b;i=l.bit_length()-1;s+=v+P[i if m else 31-i];b^=l
 return s
def ev(st,t):
 return S(st[0],100,PM,t==0)+S(st[1],200,PK,1)-S(st[2],100,PM,t==1)-S(st[3],200,PK,1)
def gen(st,t):
 om,ok,em,ek=st;occ=om|ok|em|ek;res=[];d=2 if t==0 else -2
 W=lambda s:s>=28 if t==0 else s<4
 def rec(s,om,ok,em,ek,occ,path,king):
  ex=0
  for ov,la in JU[s]:
   if (occ>>la)&1:continue
   if not ((em|ek)>>ov)&1:continue
   if not king and (la>>2)-(s>>2)!=d:continue
   ex=1
   nem=em&~(1<<ov);nek=ek&~(1<<ov)
   nocc=occ&~(1<<ov)&~(1<<s)|(1<<la)
   cr=not king and W(la)
   if cr:
    nm=om&~(1<<s);nk=ok|(1<<la);res.append((path+[la],(nem,nek,nm,nk)))
   else:
    if king:nm=om&~(1<<s);nk=ok&~(1<<s)|(1<<la)
    else:nm=om&~(1<<s)|(1<<la);nk=ok
    rec(la,nm,nk,nem,nek,nocc,path+[la],king)
  if not ex and len(path)>1:res.append((path,(em,ek,om,ok)))
 m=om|ok
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;rec(s,om,ok,em,ek,occ,[s],(ok>>s)&1)
 if res:return res
 m=om|ok
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;king=(ok>>s)&1
  for to,dr in ST[s]:
   if (occ>>to)&1:continue
   if not king and dr!=(1 if t==0 else -1):continue
   cr=not king and W(to)
   if cr:nm=om&~(1<<s);nk=ok|(1<<to)
   elif king:nm=om&~(1<<s);nk=ok&~(1<<s)|(1<<to)
   else:nm=om&~(1<<s)|(1<<to);nk=ok
   res.append(([s,to],(em,ek,nm,nk)))
 return res
def qs(st,t,a,b,nc,ply):
 global N
 N+=1
 if N>LIM:1/0
 if nc>=40:return 0
 s=ev(st,t)
 if s>=b:return b
 if s>a:a=s
 ms=gen(st,t)
 if not ms:return -99999+ply
 if not K(ms[0][0]):return a
 for p,ns in ms:
  v=-qs(ns,1-t,-b,-a,0,ply+1)
  if v>=b:return b
  if v>a:a=v
 return a
def ab(st,t,d,a,b,nc,ply):
 global N
 N+=1
 if N>LIM:1/0
 if nc>=40:return 0
 if d<=0:return qs(st,t,a,b,nc,ply)
 e=TT.get((st,t))
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(st,t)
 if not ms:return -99999+ply
 tm=e[3] if e else None
 ms.sort(key=lambda m:(m[0]!=tm,m[0] not in KL[ply],-len(m[0])))
 ao=a;best=-10**9;bm=None;fl=2
 for p,ns in ms:
  v=-ab(ns,1-t,d-1,-b,-a,0 if K(p) else nc+1,ply+1)
  if v>best:best=v;bm=p
  if v>a:a=v
  if a>=b:
   fl=1
   if not K(p):KL[ply][0],KL[ply][1]=p,KL[ply][0]
   break
 if best<=ao:fl=2
 elif fl!=1:fl=0
 if len(TT)>400000:TT.clear()
 TT[(st,t)]=(d,best,fl,bm)
 return best
def best(st,t,ms,nc):
 global N
 if len(ms)==1:return ms[0][0]
 bp=ms[0][0];N=0
 for d in range(1,40):
  try:
   a=-10**9;bb=0
   for j,(p,ns) in enumerate(ms):
    v=-ab(ns,1-t,d-1,-10**9,-a,0 if K(p) else nc+1,1)
    if v>a:a=v;bb=j
   bp=ms[bb][0];ms.insert(0,ms.pop(bb))
  except Exception:break
 return bp
def post(p,b):
 with U(R(E+p,data=J.dumps(b).encode())) as x:return J.load(x)
def parse(pos):
 f=pos.split();a=[0,0,0,0]
 for i,c in enumerate(f[0]):
  if c!='.':a["bBwW".index(c)]|=1<<i
 return tuple(a),0 if f[1]=='b' else 1,int(f[2])
cg=0
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:
   st,t,nc=parse(g["position"])
   if t==1:st=(st[2],st[3],st[0],st[1])
   if g["game"]!=cg:cg=g["game"];TT.clear()
   ms=gen(st,t)
   gl=24-g["game"];ml=gl*45+max(8,(110-g["plies"])//2)
   LIM=min(35000,max(4000,(22000000-TOT)//max(1,ml)))
   p=best(st,t,ms,nc);TOT+=N
   mv="".join(F[Q(s)]+str((s>>2)+1) for s in p)
  except Exception:
   mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
