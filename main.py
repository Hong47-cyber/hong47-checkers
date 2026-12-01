import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
W=100000
N=[];J=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);n=[];j=[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b=r+d,f+e;m=a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else-1
  c,g=r+2*d,f+2*e;l=c*4+(g-(c&1))//2 if 0<=c<8 and 0<=g<8 else-1
  n.append(m);j.append((m,l))
 N.append(tuple(n));J.append(tuple(j))
M=[];K=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);M.append(2*r+4*(2<=r<=5 and 2<=f<=5)+5*(r==0)+3*(r>=6));K.append(8-max(abs(2*f-7),abs(2*r-7)))
M=tuple(M);K=tuple(K)
Q=(0,1,2,3)
R={1:(2,3),-1:(0,1),2:Q,-2:Q}
def E(b):
 s=0
 for i,p in enumerate(b):
  if p==1:
   s+=100+M[i];a=N[i][2];c=N[i][3]
   if(a<0 or b[a])and(c<0 or b[c]):s-=12
  elif p==2:s+=300+K[i]
  elif p==-1:
   s-=100+M[31-i];a=N[i][0];c=N[i][1]
   if(a<0 or b[a])and(c<0 or b[c]):s+=12
  elif p==-2:s-=300+K[31-i]
 return s
def G(b,i,p,t,c,o):
 a=0;f=7 if p>0 else 0
 for d in R[p]:
  m,l=J[i][d]
  if l<0:continue
  q=b[m]
  if q==0 or q*p>0 or b[l]:continue
  a=1;b[m]=0;b[i]=0;b[l]=p
  if abs(p)==1 and l//4==f:o.append((t+(l,),c+(m,)))
  else:G(b,l,p,t+(l,),c+(m,),o)
  b[m]=q;b[i]=p;b[l]=0
 if not a and c:o.append((t,c))
def A(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in R[p]:
    m,l=J[i][d]
    if l>=0 and not b[l] and b[m]*p<0:G(b,i,p,(i,),(),o);break
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in R[p]:
    j=N[i][d]
    if j>=0 and not b[j]:o.append(((i,j),()))
 return o
def D(b,m):
 t,c=m;p=b[t[0]];b[t[0]]=0;v=[]
 for x in c:v.append(b[x]);b[x]=0
 k=abs(p)==1 and t[-1]//4==(7 if p>0 else 0);b[t[-1]]=(2 if p>0 else-2)if k else p
 return(p,v,k)
def H(b,m,z):
 t,c=m;p,v,k=z;b[t[-1]]=0
 for x,w in zip(c,v):b[x]=w
 b[t[0]]=p
class X(Exception):pass
class S:
 def __init__(s,n):s.n=0;s.b=n;s.t={};s.k={}
 def q(s,b,v,a,z,n):
  s.n+=1
  if s.n>s.b:raise X()
  if n>=40:return 0
  c=[m for m in A(b,v) if m[1]]
  if not c:
   e=E(b)*v
   if e>=z:return z
   return a if a>e else e
  c.sort(key=lambda m:-len(m[1]))
  for m in c:
   w=D(b,m)
   try:r=-s.q(b,-v,-z,-a,0)
   finally:H(b,m,w)
   if r>a:
    a=r
    if a>=z:break
  return a
 def r(s,b,v,d,a,z,y,n):
  s.n+=1
  if s.n>s.b:raise X()
  if n>=40:return 0
  o=a;k=(tuple(b),v);h=s.t.get(k)
  if h and h[0]>=d:
   w,f=h[1],h[2]
   if f==0:return w
   if f==1 and w>a:a=w
   elif f==2 and w<z:z=w
   if a>=z:return w
  m=A(b,v)
  if not m:return-W+y
  if d<=0:return s.q(b,v,a,z,n)
  g=s.k.get(y)
  m.sort(key=lambda x:(0 if h and x==h[3] else 1,0 if g and x==g else 1,-len(x[1])))
  B=-W;V=None
  for x in m:
   w=D(b,x)
   try:r=-s.r(b,-v,d-1,-z,-a,y+1,0 if x[1] else n+1)
   finally:H(b,x,w)
   if r>B:B=r;V=x
   if r>a:a=r
   if a>=z:
    if not x[1]:s.k[y]=x
    break
  s.t[k]=(d,B,2 if B<=o else 1 if B>=z else 0,V)
  return B
 def c(s,b,v,m,n):
  if len(m)==1:return m[0]
  s.n=0
  if len(s.t)>2e5:s.t={}
  w=m[0];d=1
  while d<=20:
   try:
    a=-W;e=[]
    for x in m:
     z=D(b,x)
     try:r=-s.r(b,-v,d-1,-W,-a,1,0 if x[1] else n+1)
     finally:H(b,x,z)
     e.append((r,x))
     if r>a:a=r
    e.sort(key=lambda t:-t[0]);w=e[0][1]
   except X:break
   d+=1
  return w
def P(p,y):
 with u.urlopen(U+p,json.dumps(y).encode())as r:return json.load(r)
def O(t):
 b=[0]*32
 for i,c in enumerate(t.split()[0]):
  b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b
def V(m):
 t=[]
 for i in range(0,len(m),2):
  f=ord(m[i])-97;r=int(m[i+1])-1;t.append(r*4+(f-(r&1))//2)
 t=tuple(t);c=[]
 for a,x in zip(t,t[1:]):
  h,i=a//4,(a%4)*2+(a//4&1);j,k=x//4,(x%4)*2+(x//4&1)
  if abs(j-h)==2:
   e,g=(h+j)//2,(i+k)//2;c.append(e*4+(g-(e&1))//2)
 return(t,tuple(c))
def T(m):
 return"".join(F[(i%4)*2+(i//4&1)]+str(i//4+1)for i in m[0])
def main():
 s=S(30000)
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=O(g["position"]);v=1 if f[1]=="b" else-1;n=int(f[2])if len(f)>2 else 0
   m=[V(x) for x in g["legal_moves"]]
   g=P("/move",{"game":g["game"],"move":T(s.c(b,v,m,n))})
main()
