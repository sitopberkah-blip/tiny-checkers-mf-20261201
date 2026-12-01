import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
SN=[F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
N=[];M=[];PM=[];PK=[];A=[0,0,2,4,7,11,16,0]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-(a&1))//2;c=a+dr;e=b+df
   d.append((j,c*4+(e-(c&1))//2 if 0<=c<8 and 0<=e<8 else -1,dr))
 N.append(d);M.append((7-r)*4+3-i%4)
 PM.append(A[r]+(3 if 1<r<6 and 1<f<6 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0))
 PK.append(3*(min(f,7-f)+min(r,7-r))-6)
TT={};H={};ND=[0];CAP=[30000]
def jr(b,s,i,p,pa,ca,out):
 f=0
 for j,k,dr in N[i]:
  if k>=0 and(abs(p)==2 or dr*s>0)and b[j]*s<0 and b[k]==0:
   f=1;q=b[j];b[j]=0;b[i]=0;b[k]=p
   if abs(p)==1 and(k>=28 if s>0 else k<4):out.append((pa+(k,),ca+(j,)))
   else:jr(b,s,k,p,pa+(k,),ca+(j,),out)
   b[k]=0;b[i]=p;b[j]=q
 if not f and ca:out.append((pa,ca))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jr(b,s,i,p,(i,),(),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,k,dr in N[i]:
    if(abs(p)==2 or dr*s>0)and b[j]==0:m.append(((i,j),()))
 return m
def ap(b,m,s):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for q in m[1]:c[q]=0
 e=m[0][-1];c[e]=2*s if abs(p)==1 and(e>=28 if s>0 else e<4)else p
 return c
def ev(b):
 v=0;n=0;m=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p>0:v+=(130-30*(p==1))+(PM[i] if p==1 else PK[i]);m+=130-30*(p==1)
   else:v-=(130-30*(p==-1))+(PM[M[i]] if p==-1 else PK[M[i]]);m-=130-30*(p==-1)
 return v+m*(24-n)//96
def ordm(ms,bm,b):
 def k(m):
  v=0
  for q in m[1]:v+=300 if abs(b[q])==2 else 100
  e=m[0][-1];p=b[m[0][0]]
  if abs(p)==1 and(e>=28 or e<4):v+=60
  if bm and m==bm:return 9999
  return v*10+min(H.get((m[0][0],m[0][-1]),0),300)
 return sorted(ms,key=k,reverse=True)
def sr(b,s,d,a,be,pl,c):
 ND[0]+=1
 if ND[0]>CAP[0]:raise OverflowError
 if c>39:return 0
 if d<=0:return qs(b,s,a,be,pl,c)
 t=(tuple(b),s);e=TT.get(t)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=gen(b,s)
 if not ms:return-9999+pl
 bs=-10**9;fl=2;bm=None;ao=a
 for m in ordm(ms,TT.get(t,(0,0,0,None))[3] if e else None,b):
  v=-sr(ap(b,m,s),-s,d-1,-be,-a,pl+1,0 if m[1] else c+1)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=be:
   H[(m[0][0],m[0][-1])]=H.get((m[0][0],m[0][-1]),0)+d*d;fl=1;break
 if len(TT)>150000:TT.clear()
 TT[t]=(d,1 if fl==1 else(0 if bs>ao else 2),bs,bm)
 return bs
def qs(b,s,a,be,pl,c):
 ND[0]+=1
 if ND[0]>CAP[0]:raise OverflowError
 if c>39:return 0
 ms=gen(b,s)
 if not ms:return-9999+pl
 st=s*ev(b)
 if st>=be:return st
 if st>a:a=st
 if not ms[0][1]:return a
 for m in ordm(ms,None,b):
  v=-qs(ap(b,m,s),-s,-be,-a,pl+1,0 if m[1] else c+1)
  if v>a:a=v
  if a>=be:return a
 return a
def choose(pos,legal):
 f=pos.split();b=[0]*32
 for i,ch in enumerate(f[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if f[1]=='b' else-1;nc=int(f[2])
 ms=gen(b,s)
 if len(ms)==1:return txt(ms[0])
 bm=None
 CAP[0]=60000 if sum(1 for p in b if p)<16 else 30000
 for d in range(1,10):
  ND[0]=0
  try:
   bs=-10**9
   for m in ordm(ms,bm,b):
    v=-sr(ap(b,m,s),-s,d-1,-10**9,10**9,1,0 if m[1] else nc+1)
    if v>bs:bs=v;bm=m
   if ND[0]>(25000 if CAP[0]>30000 else 12000):break
  except OverflowError:break
 if bm is None:bm=ms[0]
 mv=txt(bm)
 if mv not in legal:return legal[0]
 return mv
def txt(m):return ''.join(SN[x] for x in m[0])
def post(p,body):
 r=U.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
