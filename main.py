import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
Y=range(32);F="abcdefgh";R=[s>>2 for s in Y];L=[(s&3)*2+(s>>2&1)for s in Y];CR=(7,0)
ST=[[-1]*4 for _ in Y];JP=[[-1]*4 for _ in Y]
for s in Y:
 for d in range(4):
  a=1-d//2*2;f=-1+d%2*2;r,t=R[s]+a,L[s]+f
  if 0<=r<8 and 0<=t<8:ST[s][d]=r*4+(t>>1)
  r+=a;t+=f
  if 0<=r<8 and 0<=t<8:JP[s][d]=r*4+(t>>1)
MP=[0]*32;KP=[0]*32
for s in Y:
 r,f=R[s],L[s]
 MP[s]=[0,0,2,4,7,11,16,0][r]+(3 if 2<=r<6 and 2<=f<6 else 0)-(f%7==0)+(8 if r==0 and f%4==2 else 4 if r==0 and f==4 else 0)
 KP[s]=3*(min(f,7-f)+min(r,7-r))-6
def J(s,g,ds,oc,th,sd,pa,tk,o):
 a=0
 for d in ds:
  l=JP[s][d]
  if l<0 or oc>>l&1:continue
  m=ST[s][d]
  if not th>>m&1:continue
  a=1;n=tk|1<<m
  if not g and R[l]==CR[sd]:o.append((pa+(l,),n,1))
  else:J(l,g,ds,oc&~(1<<m),th&~(1<<m),sd,pa+(l,),n,o)
 if not a and tk:o.append((pa,tk,0))
def G(b,w,k,sd):
 us=b if sd==0 else w;th=w if sd==0 else b;oc=b|w;cp=[];ps=[]
 p=us
 while p:
  q=p&-p;s=q.bit_length()-1;p^=q;g=k>>s&1;ps.append((s,g))
  J(s,g,(0,1,2,3)if g else((0,1)if sd==0 else(2,3)),oc&~(1<<s),th,sd,(s,),0,cp)
 if cp:return cp
 o=[]
 for s,g in ps:
  ds=(0,1,2,3)if g else((0,1)if sd==0 else(2,3))
  for d in ds:
   t=ST[s][d]
   if t>=0 and not oc>>t&1:o.append(((s,t),0,1 if not g and R[t]==CR[sd]else 0))
 return o
def V(b,w,k,sd):
 ma=po=pc=0
 for m,sg in((b,1),(w,-1)):
  while m:
   q=m&-m;s=q.bit_length()-1;m^=q;pc+=1;z=s if sg>0 else 31-s
   if k>>s&1:ma+=sg*175;po+=sg*KP[z]
   else:ma+=sg*100;po+=sg*MP[z]
 v=ma+po+ma*(24-pc)//96
 return v if sd==0 else-v
def K(b,w,k,sd,fr,to,tk,cr):
 x=1<<fr|1<<to;wk=k&~tk
 if k>>fr&1:wk^=x
 elif cr:wk|=1<<to
 return(b^x,w&~tk,wk)if sd==0 else(b&~tk,w^x,wk)
TT={};KL=[None]*256;HI=[0]*2048;ND=[0];LM=20000;MT=100000
def S(b,w,k,sd,qu,gp,dp,al,be,pl):
 ND[0]+=1
 if ND[0]>=LM:raise ValueError
 if qu>=40:return 0
 ms=G(b,w,k,sd)
 if not ms:return-MT+pl
 if gp>=400:return 0
 if dp<=0 and not ms[0][1]:return V(b,w,k,sd)
 key=(b,w,k,sd,qu);e=TT.get(key);tm=None
 if e and e[0]>=dp:
  s=e[1]-pl if e[1]>MT-200 else e[1]+pl if e[1]<-MT+200 else e[1]
  if e[2]==1:return s
  if e[2]==2 and s>=be:return s
  if e[2]==3 and s<=al:return s
  tm=e[3]
 ms.sort(key=lambda m:10**7 if m==tm else(1000*m[1].bit_count()+500*(m[1]&k).bit_count()if m[1]else 0)+(800 if m[2]else 0)+(700 if m==KL[pl*2]else 600 if m==KL[pl*2+1]else HI[sd*1024+m[0][0]*32+m[0][-1]]),reverse=True)
 a0=al;best=-MT-1;bm=ms[0]
 for m in ms:
  pa,tk,cr=m;fr=pa[0];to=pa[-1]
  nb,nw,wk=K(b,w,k,sd,fr,to,tk,cr)
  s=-S(nb,nw,wk,sd^1,0 if tk else qu+1,gp+1,dp-1,-be,-al,pl+1)
  if s>best:best=s;bm=m
  if s>al:al=s
  if al>=be:
   if not tk and not cr:
    if KL[pl*2]!=m:KL[pl*2+1]=KL[pl*2];KL[pl*2]=m
    HI[sd*1024+fr*32+to]+=dp*dp+1
   break
 fl=3 if best<=a0 else 2 if best>=be else 1
 TT[key]=(dp,best+pl if best>MT-200 else best-pl if best<-MT+200 else best,fl,bm)
 return best
def T(b,w,k,sd,qu,gp):
 ms=G(b,w,k,sd)
 if len(ms)==1:return ms[0]
 TT.clear();KL[:]=[None]*256;HI[:]=[0]*2048
 best=ms[0];sc={}
 for d in range(1,9):
  ms.sort(key=lambda m:sc.get(m,0),reverse=True)
  ND[0]=0
  try:
   al=-MT-1;bs=-MT-1;bm=ms[0]
   for m in ms:
    pa,tk,cr=m;fr=pa[0];to=pa[-1]
    nb,nw,wk=K(b,w,k,sd,fr,to,tk,cr)
    s=-S(nb,nw,wk,sd^1,0 if tk else qu+1,gp+1,d-1,-MT-1,-al,1)
    sc[m]=s
    if s>bs:bs=s;bm=m
    if s>al:al=s
   best=bm
   if bs>=MT-200:break
  except ValueError:break
 return best
def P(p):
 t=p.split();b=w=k=0
 for i,ch in enumerate(t[0]):
  v="bBwW".find(ch)
  if v>=0:
   if v<2:b|=1<<i
   else:w|=1<<i
   if v%2:k|=1<<i
 return b,w,k,t[1]=="w",int(t[2])
def C(g):
 try:
  b,w,k,sd,qu=P(g["position"])
  mv=T(b,w,k,sd,qu,g["plies"])
  tx="".join(F[L[s]]+str(R[s]+1)for s in mv[0])
  if tx in g["legal_moves"]:return tx
 except Exception:pass
 return g["legal_moves"][0]
def Q(p,body):
 with u.urlopen(u.Request(E+p,json.dumps(body).encode(),{"content-type":"application/json"}))as r:return json.load(r)
while True:
 g=Q("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=Q("/move",{"game":g["game"],"move":C(g)})
