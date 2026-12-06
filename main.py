import json,os,sys,urllib.request
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
def P(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(r))
def nm(i):
 r=i>>2
 return F[2*(i&3)+(r&1)]+str(r+1)
NB=[]
for i in range(32):
 r=i>>2;f=2*(i&3)+(r&1);row=[]
 for df,dr in ((1,1),(-1,1),(1,-1),(-1,-1)):
  nf,nr=f+df,r+dr
  row.append(nr*4+(nf>>1) if 0<=nf<8 and 0<=nr<8 else -1)
 NB.append(row)
COL=(-1,1,1,2,2);MAN=(0,1,0,1,0);CT=(0,2,3,5,5,3,2,0)
def J(b,i,s,m,land,caps,out):
 f=0
 for d in ((0,1) if s==1 else (2,3)) if m else (0,1,2,3):
  j=NB[i][d]
  if j<0:continue
  t=b[j]
  if t and COL[t]!=s:
   k=NB[j][d]
   if k>=0 and not b[k]:
    f=1
    cr=m and ((s==1 and k>27) or (s==2 and k<4))
    c=b[:];c[i]=0;c[j]=0
    if cr:
     c[k]=2 if s==1 else 4
     out.append((land+(k,),caps+(j,)))
    else:
     c[k]=1 if s==1 else 3
     J(c,k,s,m,land+(k,),caps+(j,),out)
 if not f:out.append((land,caps))
def gen(b,s):
 caps=[];steps=[]
 for i in range(32):
  p=b[i]
  if not p or COL[p]!=s:continue
  m=MAN[p]
  for d in ((0,1) if s==1 else (2,3)) if m else (0,1,2,3):
   j=NB[i][d]
   if j<0:continue
   t=b[j]
   if not t:steps.append(((i,j),()))
   elif COL[t]!=s:
    k=NB[j][d]
    if k>=0 and not b[k]:
     cr=m and ((s==1 and k>27) or (s==2 and k<4))
     c=b[:];c[i]=0;c[j]=0
     if cr:
      c[k]=2 if s==1 else 4
      caps.append(((i,k),(j,)))
     else:
      c[k]=1 if s==1 else 3
      J(c,k,s,m,(i,k),(j,),caps)
 return caps or steps
def ap(b,m,s):
 land,caps=m;f=land[0];p=b[f];sv=[(f,p)];b[f]=0
 for x in caps:sv.append((x,b[x]));b[x]=0
 e=land[-1]
 if MAN[p] and ((s==1 and e>27) or (s==2 and e<4)):p=2 if s==1 else 4
 b[e]=p
 return sv,e
def un(b,sv,e):
 b[e]=0
 for s,p in sv:b[s]=p
def ev(b,s):
 t=0;mk=[0,0];mn=[0,0]
 for i in range(32):
  p=b[i]
  if not p:continue
  c=COL[p];r=i>>2;f=2*(i&3)+(r&1)
  if MAN[p]:
   ad=r if c==1 else 7-r
   v=100+ad*5+CT[f]+(8 if (c==1 and r==0) or (c==2 and r==7) else 0)
   if ad==6:v+=30
   mn[c-1]+=1
  else:
   v=172+(3-abs(f-3))+(3-abs(r-3))
   mk[c-1]+=1
  t+=v if c==s else -v
 if mk[s-1]>mk[2-s]:t+=12*(mk[s-1]-mk[2-s])
 if mn[s-1]<mn[2-s] and mk[s-1]>=mk[2-s]:t+=15
 return t+3
class S(Exception):pass
TT={};K=[[None,None] for _ in range(80)];H={}
def ng(b,s,d,a,bt,ply,N,cap):
 N[0]+=1
 if N[0]>cap:raise S
 ms=gen(b,s)
 if not ms:return -2000+ply
 if len(ms)==1:d+=1
 key=(bytes(b),s)
 e=TT.get(key);bm=None;a0=a
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=bt:return e[1]
   if e[2]==2 and e[1]<=a:return e[1]
  bm=e[3]
 if d<=0 and not ms[0][1]:return ev(b,s)
 k1,k2=K[ply]
 def mv(m):
  if m==bm:return 10**9
  if m==k1:return 5*10**8
  if m==k2:return 4*10**8
  if m[1]:return 10**6+len(m[1])
  return H.get(m,0)
 best=-9999;bv=None
 for m in sorted(ms,key=mv,reverse=True):
  sv,en=ap(b,m,s)
  v=-ng(b,3-s,d-1,-bt,-a,ply+1,N,cap)
  un(b,sv,en)
  if v>best:best=v;bv=m
  if v>a:a=v
  if a>=bt:
   if not m[1]:
    if m!=k1:K[ply][1]=k1;K[ply][0]=m
    H[m]=H.get(m,0)+d*d
   break
 TT[key]=(d,best,2 if best<=a0 else (1 if best>=bt else 0),bv)
 return best
def go(b,s,cap):
 N=[0];ms=gen(b,s)
 if len(ms)<2:return ms[0] if ms else None
 bm=ms[0]
 for d in range(1,60):
  try:
   a=-9999;bb=None
   for m in (([bm]+[x for x in ms if x!=bm]) if bm in ms else ms):
    sv,en=ap(b,m,s)
    v=-ng(b,3-s,d-1,-9999,-a,1,N,cap)
    un(b,sv,en)
    if v>a:a=v;bb=m
   bm=bb
   if abs(a)>1500:break
  except S:break
 return bm
def parse(pos):
 f=pos.split()
 return [{".":0,"b":1,"B":2,"w":3,"W":4}[ch] for ch in f[0]],1 if f[1]=="b" else 2
CAP=int(os.environ.get("TCNODES","9000"))
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=parse(g["position"])
  m=go(b,s,CAP) or gen(b,s)[0]
  mv="".join(nm(x) for x in m[0])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})