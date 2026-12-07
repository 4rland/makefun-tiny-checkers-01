import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
FN="abcdefgh"
def q(p,b):
 r=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(U.urlopen(r))
def sq(i):return FN[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
NE=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d,(df,dr) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  nf=f+df;nr=r+dr
  if 0<=nf<8 and 0<=nr<8:NE[i][d]=nr*4+(nf>>1)
CL=(-1,1,1,2,2);MN=(0,1,0,1,0);CN=(0,2,3,5,5,3,2,0)
def jump(b,i,s,land,caps,out):
 n=0
 ds=(0,1) if s==1 else (2,3)
 if not MN[b[i]]:ds=(0,1,2,3)
 for d in ds:
  j=NE[i][d]
  if j<0:continue
  t=b[j]
  if t and CL[t]!=s:
   k=NE[j][d]
   if k>=0 and not b[k]:
    n=1;p=b[i]
    crown=MN[p] and ((k>>2)==7 if s==1 else (k>>2)==0)
    c=b[:];c[i]=0;c[j]=0;c[k]=p+1 if crown else p
    if crown:out.append((land+(k,),caps+(j,)))
    else:jump(c,k,s,land+(k,),caps+(j,),out)
 if not n:out.append((land,caps))
def gen(b,s):
 caps=[];st=[]
 for i in range(32):
  p=b[i]
  if not p or CL[p]!=s:continue
  ds=(0,1) if s==1 else (2,3)
  if not MN[p]:ds=(0,1,2,3)
  for d in ds:
   j=NE[i][d]
   if j<0:continue
   t=b[j]
   if not t:st.append(((i,j),()))
   elif CL[t]!=s:
    k=NE[j][d]
    if k>=0 and not b[k]:
     crown=MN[p] and ((k>>2)==7 if s==1 else (k>>2)==0)
     c=b[:];c[i]=0;c[j]=0;c[k]=p+1 if crown else p
     if crown:caps.append(((i,k),(j,)))
     else:jump(c,k,s,(i,k),(j,),caps)
 return caps or st
def ap(b,m,s):
 land,caps=m
 f=land[0];p=b[f];sv=[(f,p)];b[f]=0
 for x in caps:sv.append((x,b[x]));b[x]=0
 e=land[-1]
 if MN[p] and ((e>>2)==7 if s==1 else (e>>2)==0):p+=1
 b[e]=p
 return sv,e
def un(b,sv,e):
 b[e]=0
 for i,p in sv:b[i]=p
def ev(b,s):
 t=0;km=[0,0];mn=[0,0]
 for i in range(32):
  p=b[i]
  if not p:continue
  c=CL[p];r=i>>2;f=(i&3)*2+(r&1)
  if MN[p]:
   adv=r if c==1 else 7-r
   v=104+adv*6+CN[f]
   if adv==6:v+=26
   if (c==1 and r==0) or (c==2 and r==7):v+=10
   mn[c-1]+=1
  else:
   v=176-2*abs(f-3)-2*abs(r-3)
   km[c-1]+=1
  t+=v if c==s else -v
 if km[s-1]>km[1-s]:t+=10*(km[s-1]-km[1-s])
 if mn[s-1]<mn[1-s] and km[s-1]>=km[1-s]:t+=18
 return t
class Cut(Exception):pass
TT={};K=[[0,0] for _ in range(64)];H={}
def ne(b,s,d,a,bt,ply,N,cap):
 N[0]+=1
 if N[0]>cap:raise Cut
 ms=gen(b,s)
 if not ms:return -1900+ply*20
 if len(ms)==1:d+=1
 key=bytes(b)+bytes([s])
 e=TT.get(key);bm=-1;a0=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=bt:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 if e:bm=e[3]
 if d<=0 and not ms[0][1]:return ev(b,s)
 k1,k2=K[ply]
 def sc(m):
  if m==bm:return 1<<20
  if m==k1:return 1<<18
  if m==k2:return 1<<17
  if m[1]:return 1<<15
  return H.get(m,0)
 best=-9999;bv=None
 for m in sorted(ms,key=sc,reverse=True):
  sv,en=ap(b,m,s)
  v=-ne(b,3-s,d-1,-bt,-a,ply+1,N,cap)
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
def pick(b,s,cap):
 N=[0];ms=gen(b,s)
 if len(ms)<2:return ms[0] if ms else None
 bm=ms[0]
 for d in range(1,48):
  try:
   a=-9999;bb=None
   for m in [bm]+[x for x in ms if x!=bm]:
    sv,en=ap(b,m,s)
    v=-ne(b,3-s,d-1,-9999,-a,1,N,cap)
    un(b,sv,en)
    if v>a:a=v;bb=m
   bm=bb
   if abs(a)>1700:break
  except Cut:break
 return bm
def ps(pos):
 f=pos.split()
 return [{".":0,"b":1,"B":2,"w":3,"W":4}[c] for c in f[0]],1 if f[1]=="b" else 2
CAP=int(os.environ.get("TCNODES","6000"))
while 1:
 g=q("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,s=ps(g["position"])
  m=pick(b,s,CAP)
  mv="".join(sq(x) for x in m[0]) if m else ""
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=q("/move",{"game":g["game"],"move":mv})
