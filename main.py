import json as j,urllib.request as ur
import os
NB,JP,NM,MR,KP=[],[],[],[],[]
for i in range(32):
 r,k=divmod(i,4);c=2*k+(r&1)
 NM.append(chr(97+c)+str(r+1));MR.append((7-r)*4+3-k)
 KP.append(12-(abs(2*r-7)+abs(2*c-7))//2)
 nb,jp=[],[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  nb.append((r+dr)*4+(c+dc)//2 if 0<=r+dr<8 and 0<=c+dc<8 else -1)
  jp.append((r+2*dr)*4+(c+2*dc)//2 if 0<=r+2*dr<8 and 0<=c+2*dc<8 else -1)
 NB.append(nb);JP.append(jp)
MP=[6,8,8,6,4,6,6,4,6,10,10,6,9,13,13,9,13,17,17,13,19,25,25,19,29,35,35,29,0,0,0,0]
I=1<<30
TT,KL={},{}
NC,CP,ST=[0],[18000],[False]
def Z():
 NC[0]+=1
 if NC[0]>CP[0]:ST[0]=True
 return ST[0]
def E(b):
 s=n=m=0
 for i,p in enumerate(b):
  if p:
   n+=1;v=100 if abs(p)==1 else 290;j=i if p>0 else MR[i]
   t=v+(MP[j] if abs(p)==1 else KP[j])
   s+=t if p>0 else -t
   m+=v if p>0 else -v
 s+=m*(24-n)//48
 return s
def J(b,s,p,pa,ca,o):
 e=False
 for d in range(4):
  m,l=NB[s][d],JP[s][d]
  if l<0:continue
  v=b[m]
  if not v or (v>0)==(p>0) or b[l]:continue
  b[s]=0;b[m]=0
  cr=abs(p)==1 and (l//4==7 if p>0 else l//4==0)
  b[l]=p*2 if cr else p;e=True
  if cr:o.append((pa+(l,),ca+(m,)))
  else:J(b,l,b[l],pa+(l,),ca+(m,),o)
  b[s]=p;b[m]=v;b[l]=0
 if not e and len(pa)>1:o.append((pa,ca))
def G(b,sd):
 o=[]
 for s in range(32):
  p=b[s]
  if p and (p>0)==(sd>0):J(b,s,p,(s,),(),o)
 if o:return o
 for s in range(32):
  p=b[s]
  if not p or (p>0)!=(sd>0):continue
  for d in (range(4) if abs(p)==2 else((0,1) if sd>0 else(2,3))):
   t=NB[s][d]
   if t>=0 and not b[t]:o.append(((s,t),()))
 return o
def A(b,m):
 b=b[:];p=b[m[0][0]];b[m[0][0]]=0
 for c in m[1]:b[c]=0
 e=m[0][-1]
 if abs(p)==1 and (e//4==7 if p>0 else e//4==0):p*=2
 b[e]=p
 return b
def Q(b,sd,a,be,pl):
 if Z():return 0
 ms=G(b,sd)
 if not ms:return -100000+pl
 if not ms[0][1]:
  v=E(b)
  return v if sd>0 else -v
 ms.sort(key=lambda m:-max(abs(b[c]) for c in m[1]))
 bs=-I
 for m in ms:
  v=-Q(A(b,m),-sd,-be,-a,pl+1)
  if ST[0]:return 0
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def S(b,sd,nc,dp,a,be,pl):
 if Z():return 0
 if nc>=40:return 0
 ms=G(b,sd)
 if not ms:return -100000+pl
 if dp<=0:return Q(b,sd,a,be,pl)
 ky=(*b,sd,nc);en=TT.get(ky);tm=en[2] if en else None
 if en and en[0]>=dp:
  v,fl=en[1],en[3]
  if fl==0:return v
  if fl==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 def sc(m):
  return -((I if m[0]==tm else 0)+(1e6+max(abs(b[c]) for c in m[1])*1000 if m[1] else 0)+(1e5 if m[0] in KL.get(pl,()) else 0))
 ms.sort(key=sc)
 bs,bm,aa=-I,ms[0][0],a
 fst=True
 for m in ms:
  ncc=0 if m[1] else nc+1
  if fst:v=-S(A(b,m),-sd,ncc,dp-1,-be,-aa,pl+1);fst=False
  else:
   v=-S(A(b,m),-sd,ncc,dp-1,-aa-1,-aa,pl+1)
   if not ST[0] and aa<v<be:v=-S(A(b,m),-sd,ncc,dp-1,-be,-aa,pl+1)
  if ST[0]:return 0
  if v>bs:bs,bm=v,m[0]
  if v>aa:aa=v
  if aa>=be:
   if not m[1]:
    kl=KL.setdefault(pl,[])
    if m[0] not in kl:kl.insert(0,m[0]);del kl[2:]
   break
 TT[ky]=(dp,bs,bm,2 if bs<=a else(1 if bs>=be else 0))
 return bs
def M(m):return ''.join(NM[s] for s in m[0])
def C(b,sd,nc):
 NC[0]=0;ST[0]=False
 rk=(*b,sd,nc)
 if v:=KL.get(rk):return v
 if len(TT)>2e5:TT.clear()
 ms=G(b,sd)
 if len(ms)==1:return M(ms[0])
 bs=ms[0];d=1
 while not ST[0] and d<60:
  a,bm=-I,bs
  for m in ms:
   ncc=0 if m[1] else nc+1
   if a==-I:v=-S(A(b,m),-sd,ncc,d-1,-I,I,1)
   else:
    v=-S(A(b,m),-sd,ncc,d-1,-a-1,-a,1)
    if not ST[0] and v>a:v=-S(A(b,m),-sd,ncc,d-1,-I,-a,1)
   if ST[0]:break
   if v>a:a,bm=v,m
  if not ST[0]:bs=bm
  d+=1
 KL[rk]=M(bs);return KL[rk]
def P(s):
 a,b,c=s.split()
 return [(0,1,2,-1,-2)['.bBwW'.find(x)]for x in a],(b=='b')*2-1,int(c)
def R():
 u=os.environ['MAKEFUN_ENV_URL']
 def post(pa,ob):
  rq=ur.Request(u+pa,data=j.dumps(ob).encode(),headers={'Content-Type':'application/json'})
  return j.loads(ur.urlopen(rq).read())
 while True:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   b,sd,nc=P(g['position']);mv=C(b,sd,nc);lm=g.get('legal_moves')
   if lm and mv not in lm:mv=lm[0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':R()
