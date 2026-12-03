import json as j,os
from urllib.request import Request as Q,urlopen as U
D=((1,1),(1,-1),(-1,1),(-1,-1))
S=tuple(tuple((r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 else -1 for a,b in D)for r in range(8)for f in range(8)if(r+f)%2==0)
J=tuple(tuple(S[S[q][e]][e] if S[q][e]>=0 else -1 for e in range(4))for q in range(32))
M="/848000/155247736::7;>>:?@@@000/"
Y="*03-063-06936<9339<63960-360-30*"
N=0;L=0;T={};K=[[0,0] for _ in range(128)];H=[0]*2048
class B(Exception):pass
def u(s,q,g,o,t,a,z,out):
 d=(0,1,2,3) if g else(0,1) if s==0 else(2,3);y=0
 for e in d:
  l=J[q][e]
  if l<0 or(o>>l)&1:continue
  n=S[q][e]
  if not(t>>n)&1:continue
  y=1;c=not g and(l>=28 if s==0 else l<4)
  if c:out.append((z|(l<<5)|1024,a|(1<<n)))
  else:u(s,l,g,o&~(1<<n),t&~(1<<n),a|(1<<n),z,out)
 if not y and a:out.append((z|(q<<5),a))
def G(b,w,k,s):
 v=b if s==0 else w;t=w if s==0 else b;o=b|w;m=[];c=[];e=set();n=v
 while n:
  l=n&-n;q=l.bit_length()-1;n^=l;g=(k>>q)&1;d=[]
  u(s,q,g,o&~(1<<q),t,0,q,d)
  for x,y in d:
   if(x,y)not in e:e.add((x,y));m.append(x);c.append(y)
 if m:return m,c,1
 d=(0,1) if s==0 else(2,3);n=v
 while n:
  l=n&-n;q=l.bit_length()-1;n^=l;g=(k>>q)&1;h=(0,1,2,3) if g else d
  for e in h:
   z=S[q][e]
   if z>=0 and not(o>>z)&1:
    m.append(q|(z<<5)|(1024 if not g and(z>=28 if s==0 else z<4)else 0));c.append(0)
 return m,c,0
def P(b,w,k,s,m,c):
 f=m&31;t=(m>>5)&31;r=(m>>10)&1
 if s==0:b2=b^(1<<f)^(1<<t);w2=w&~c
 else:w2=w^(1<<f)^(1<<t);b2=b&~c
 k2=k&~(1<<f)&~c
 if((k>>f)&1)or r:k2|=1<<t
 return b2,w2,k2
def V(b,w,k,s):
 a=p=0
 for n,g in((b,1),(w,-1)):
  while n:
   l=n&-n;q=l.bit_length()-1;n^=l;z=q if g>0 else 31-q
   if(k>>q)&1:a+=g*130;p+=g*(ord(Y[z])-48)
   else:a+=g*100;p+=g*(ord(M[z])-48)
 o=(b|w).bit_count();v=a+p+a*(24-o)//96
 return v if s==0 else-v
def O(m,c,s,y,z,k):
 d=[]
 for i,x in enumerate(m):
  v=1e5*(x==z)
  if c[i]:v+=1e4+c[i].bit_count()*100+(c[i]&k).bit_count()*200
  if(x>>10)&1:v+=5e3
  elif not c[i]:v+=4e3*(x in K[y])+H[s*1024+(x&1023)]
  d.append((-v,i))
 d.sort();return[i for _,i in d]
def F(b,w,k,s,d,a,e,y,q):
 global N
 N+=1
 if L and(N&1023)==0 and N>L:raise B
 if q>=40:return 0
 z=b|(w<<32)|(k<<64)|(s<<96)|(q<<97);t=T.get(z);q2=t[0] if t else -1
 if t and t[1]>=d and(t[3]==0 or(t[3]==1 and t[2]>=e)or(t[3]==2 and t[2]<=a)):return t[2]
 m,c,p=G(b,w,k,s)
 if not m:return -100000+y
 if d<=0 and not p:return V(b,w,k,s)
 v=-100001;x=m[0];o=a
 for i in O(m,c,s,y,q2,k):
  g=m[i];b2,w2,k2=P(b,w,k,s,g,c[i]);r=-F(b2,w2,k2,s^1,d-1,-e,-o,y+1,0 if c[i] else q+1)
  if r>v:v=r;x=g
  if v>o:o=v
  if o>=e:
   if not c[i]:
    if K[y][0]!=g:K[y][1]=K[y][0];K[y][0]=g
    H[s*1024+(g&1023)]+=d*d
   break
 if len(T)>400000:T.clear()
 T[z]=(x,d,v,2 if v<=a else 1 if v>=e else 0)
 return v
def R(b,w,k,s,C,q):
 global N,L
 m,c,_=G(b,w,k,s)
 if len(m)==1:return m[0],c[0]
 n=(b|w).bit_count();B0=7+(n<=16)+(n<=10);D=B0+1
 X,Y=m[0],c[0];O2=[*range(len(m))]
 for d in range(1,D+1):
  N=0;L=0 if d==1 else(C if d<=B0 else 6000)
  try:
   z=[];a=-100001;e=100001
   for i in O2:
    b2,w2,k2=P(b,w,k,s,m[i],c[i]);r=-F(b2,w2,k2,s^1,d-1,-e,-a,1,0 if c[i] else q+1);z.append((r,i))
    if r>a:a=r
   z.sort(key=lambda t:-t[0]);O2=[i for _,i in z];X,Y=m[O2[0]],c[O2[0]]
   if z[0][0]>99800:break
   if d>=B0 and N>2500:break
  except B:break
 return X,Y
def W(t):
 p=t.split();s=p[0];b=w=k=0
 for i,h in enumerate(s):
  if h=='.':continue
  z=1<<i
  if h in'bB':b|=z
  else:w|=z
  if h.isupper():k|=z
 return b,w,k,0 if p[1]=='b' else 1,int(p[2])
def E(m,c,g):
 f=m&31;t=(m>>5)&31
 for y in g:
  q=[(int(y[i+1])-1)*4+(ord(y[i])-97)//2 for i in range(0,len(y),2)]
  if q[0]==f and q[-1]==t:
   z=0
   for a,b in zip(q,q[1:]):
    if abs(a//4-b//4)==2:z|=1<<((a+b)//2+((a//4)&1)*((a%4+b%4)&1))
   if z==c:return y
 return g[0]
def H2(u,p,y):
 q=Q(u+p,data=j.dumps(y).encode())
 with U(q)as r:return j.load(r)
A=os.environ["MAKEFUN_ENV_URL"]
while 1:
 g=H2(A,"/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=W(g["position"])
  m,c=R(b,w,k,s,30000,q);g=H2(A,"/move",{"game":g["game"],"move":E(m,c,g["legal_moves"])})
