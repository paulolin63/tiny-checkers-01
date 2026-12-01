import json as n,os,urllib.request as u
M=100000;K=200;F='abcdefgh'
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
N=[int(c,32)-1 for c in "09591110266358847bb8cffbghhh1110"]
G=[int(c,32)-6 for c in "06936c936cf9cif99fic9fc639c63960"]
C=(0xF<<28,15);W=[0]*32
for q in range(32):
 for d in range(4):
  t=S[q*4+d]
  if t>=0:W[q]|=1<<t
T={};L={};H=[0]*2048;O=[0,0];R=1<<30
U=os.environ["MAKEFUN_ENV_URL"]
def a(q):
 r=q>>2;return F[(q&3)*2+(r&1)]+str(r+1)
def b(p):
 return ''.join(a(p>>(5*k)&31) for k in range(p>>70))
def c(p,l,q,k,f,g,o,t,n,w,z):
 y=0
 for d in range(f,g+1):
  v=J[q*4+d]
  if v<0:continue
  h=1<<v
  if o&h:continue
  m=S[q*4+d]
  if not t&1<<m:continue
  y=1;s=n|1<<m;x=p|v<<(5*l)
  if not k and w&h:z.append((x|((l+1)<<70),s))
  else:c(x,l+1,v,k,f,g,o&~(1<<m),t&~(1<<m),s,w,z)
 if not y and n:z.append((p|(l<<70),n))
def d(u,k,t,l,s):
 o=u|k|t|l;v=t|l;w=C[s];fi=2*s;z=[];y2=[];p=u|k
 while p:
  b=p&-p;q=b.bit_length()-1;p^=b
  y=(k&b)!=0
  if v&W[q]:c(q,1,q,y,0 if y else fi,3 if y else fi+1,o&~b,v,0,w,z)
  if not z:
   for d2 in range(4) if y else (fi,fi+1):
    t2=S[q*4+d2]
    if t2>=0 and not o&1<<t2:y2.append((q|t2<<5|2<<70,0))
 return z or y2
def e(u,k,t,l,s):
 m=p=0
 for z,kk,ow in ((u,k,1),(t,l,0)):
  while z:
   b=z&-z;q=b.bit_length()-1;z^=b
   ix=q if s!=ow else 31-q;sg=2*ow-1
   if kk&b:m+=sg*K;p+=sg*G[ix]
   else:m+=sg*100;p+=sg*N[ix]
 return m+p+int(m*(24-(u|k|t|l).bit_count())/96)
def f(v,w,x,y,s,l):
 def z(a):
  p,c=a
  if p==w and c==x:return 6*R
  n=p>>70;o=(p>>(5*(n-1)))&31
  if c:return 5*R+(c.bit_count()*4+(c&l).bit_count())*2+(1 if C[s]&1<<o else 0)
  if C[s]&1<<o:return 4*R
  kl=L.get(y)
  if kl:
   if kl[0]==a:return 3*R+1
   if len(kl)>1 and kl[1]==a:return 3*R
  return min(H[s*1024+(p&31|o<<5)],R-1)
 return sorted(v,key=z,reverse=True)
def mk(u,k,t,l,s,p,c):
 n=p>>70;f=p&31;o=(p>>(5*(n-1)))&31;a=1<<f;b=1<<o;w=(k&a)!=0;e=not w and C[s]&b
 return t&~c,l&~c,(u&~a)|b,(k&~a)|(b if w or e else 0),e,f,o
def g(u,k,t,l,s,q,v,a,b,y,z):
 O[0]+=1
 if O[0]>=O[1]:raise TimeoutError
 if q>=40 or z>=400:return 0
 m=(u,k,t,l,s,q);n=T.get(m);w=-1;x=0
 if n and n[0]>=v:
  sv=n[1]
  if sv>M-128:sv-=y
  elif sv<-M+128:sv+=y
  if n[2]==1 or n[2]==2 and sv>=b or n[2]==3 and sv<=a:return sv
  w,x=n[3:]
 o=d(u,k,t,l,s)
 if not o:return -M+y
 cp=o[0][1]!=0
 if v<=0 and not cp:return e(u,k,t,l,s)
 if v<0:v=0
 o=f(o,w,x,y,s,l);al=a;bt=-M-1;bp,bc=o[0]
 for pa,ca in o:
  nm,nn,nu,nk,cr,fr,to=mk(u,k,t,l,s,pa,ca)
  sc=-g(nm,nn,nu,nk,1-s,0 if ca else q+1,v-1,-b,-a,y+1,z+1)
  if sc>bt:bt=sc;bp=pa;bc=ca
  if sc>a:a=sc
  if a>=b:
   if not ca and not cr:
    kl=L.get(y,[])
    if not kl or kl[0]!=(pa,ca):L[y]=[(pa,ca)]+kl[:1]
    H[s*1024+(fr|to<<5)]+=v*v+1
   break
 ss=bt+y if bt>M-128 else bt-y if bt<-M+128 else bt
 fl=3 if bt<=al else 2 if bt>=b else 1
 T[m]=(v,ss,fl,bp,bc)
 return bt
def h(u,k,t,l,s,q,z):
 us,uk,th,tk=(u,k,t,l) if s==0 else (t,l,u,k)
 mv=d(us,uk,th,tk,s)
 if len(mv)==1:return mv[0]
 np=(u|k|t|l).bit_count();B=(8000,12000,20000)[(np<20)+(np<13)]
 O[0]=0;O[1]=B;om=mv;bt=mv[0]
 for dv in range(1,33):
  al=-M-1;sc=[]
  try:
   for pa,ca in om:
    nm,nn,nu,nk,cr,fr,to=mk(us,uk,th,tk,s,pa,ca)
    sv=-g(nm,nn,nu,nk,1-s,0 if ca else q+1,dv-1,-M-1,-al,1,z+1)
    sc.append((sv,pa,ca))
    if sv>al:al=sv
  except TimeoutError:break
  sc.sort(key=lambda x:-x[0]);om=[x[1:] for x in sc];bt=om[0]
  if sc[0][0]>=M-128:break
 return bt
def i(p):
 v=p.split();z=[0,0,0,0]
 for q,ch in enumerate(v[0]):
  d='bBwW'.find(ch)
  if d>=0:z[d]|=1<<q
 return *z,0 if v[1]=='b' else 1,int(v[2])
def j(p,b):
 q=u.Request(U+p,data=n.dumps(b).encode())
 with u.urlopen(q) as s:return n.load(s)
while 1:
 gm=j("/game",{})
 if gm["status"]=="done":break
 while gm["status"]=="your_move":
  bm,bk,wm,wk,sd,qt=i(gm["position"])
  pa,ca=h(bm,bk,wm,wk,sd,qt,gm["plies"])
  gm=j("/move",{"game":gm["game"],"move":b(pa)})
