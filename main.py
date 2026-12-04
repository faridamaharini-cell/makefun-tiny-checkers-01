import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
M=[];W=[]
for i in range(64):
 r=i//8+1;f=i%8;M.append(6*(r-1)+min(f,7-f,2)+(8 if r==1 else 0)+(25 if r==7 else 0));W.append(14-2*abs(f-3.5)-2*abs(r-4.5))
def E(b):
 t=0
 for i,p in enumerate(b):
  if p=='b':t+=100+M[i]
  elif p=='B':t+=300+W[i]
  elif p=='w':t-=100+M[63-i]
  elif p=='W':t-=300+W[63-i]
 return t
def H(b,s,p,c,o):
 q=b[p[-1]];k=q.isupper();f=0
 for d in(7,9,-7,-9):
  j=p[-1]+d;e=j+d
  if 0<=e<64 and abs(e%8-p[-1]%8)==2 and b[j]!='.' and (b[j] in 'bB')!=(s=='b') and b[e]=='.' and (k or (s=='b')==(d>0)):
   f=1;v=b[j];b[e]=q;b[p[-1]]='.';b[j]='.'
   w=(not k) and ((s=='b' and e>=56) or (s=='w' and e<8))
   if w:b[e]=q.upper();o.append((tuple(p+[e]),tuple(c+[j]),1))
   else:H(b,s,p+[e],c+[j],o)
   b[p[-1]]=q;b[e]='.';b[j]=v
 if not f and len(p)>1:o.append((tuple(p),tuple(c),0))
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p!='.' and (p in 'bB')==(s=='b'):H(b,s,[i],[],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p!='.' and (p in 'bB')==(s=='b'):
   k=p.isupper()
   for d in(7,9,-7,-9):
    j=i+d
    if 0<=j<64 and abs(j%8-i%8)==1 and b[j]=='.' and (k or (s=='b')==(d>0)):o.append(((i,j),(),(not k) and ((s=='b' and j>=56) or (s=='w' and j<8))))
 return o
def A(b,m):
 p=b[m[0][0]];v=[]
 for j in m[1]:v.append(b[j]);b[j]='.'
 b[m[0][0]]='.';b[m[0][-1]]=p.upper() if m[2] else p
 return p,v
def Z(b,m,t):
 p,v=t;b[m[0][-1]]='.';b[m[0][0]]=p
 for j,c in zip(m[1],v):b[j]=c
F=10**6;Y=900000;B=12000;N=0;T={};K=[[0,0] for _ in range(64)]
class O(Exception):pass
def V(b,s,d,a,e,y):
 global N;N+=1
 if N>B:raise O
 o='w' if s=='b' else 'b';k=''.join(b)+s;g=T.get(k);t=0
 if g and g[0]>=d:
  _,f,q,t=g
  if f==0:return q
  if f==1:a=max(a,q)
  else:e=min(e,q)
  if a>=e:return q
 m=G(b,s)
 if not m:return -Y+y
 if d<=0:return Q(b,s,a,e,y)
 def r(z):
  v=0
  if z==t:v+=10000
  if z in K[y]:v+=500
  if z[1]:v+=100+sum(300 if b[j].isupper() else 100 for j in z[1])
  if z[2]:v+=400
  return -v
 m.sort(key=r)
 n=-F;w=m[0];u=a
 for z in m:
  h=A(b,z);q=-V(b,o,d-1,-e,-a,y+1);Z(b,z,h)
  if q>n:n=q;w=z
  if q>a:a=q
  if a>=e:
   if not z[1]:K[y][1]=K[y][0];K[y][0]=z
   break
 if len(T)>200000:T.clear()
 if abs(n)<Y-1000:T[k]=(d,2 if n<=u else 1 if n>=e else 0,n,w)
 return n
def Q(b,s,a,e,y):
 global N;N+=1
 if N>B:raise O
 o='w' if s=='b' else 'b';m=G(b,s)
 if not m:return -Y+y
 v=E(b);z=v if s=='b' else -v
 if z>=e:return z
 if z>a:a=z
 c=[x for x in m if x[1]]
 if not c:return z
 c.sort(key=lambda x:-sum(300 if b[j].isupper() else 100 for j in x[1]))
 for x in c:
  h=A(b,x);q=-Q(b,o,-e,-a,y+1);Z(b,x,h)
  if q>=e:return q
  if q>a:a=q
 return a
def S(m):return ''.join('abcdefgh'[i%8]+str(i//8+1) for i in m[0])
def R(v,b,s):
 p=[]
 for i in range(0,len(v),2):p.append((int(v[i+1])-1)*8+'abcdefgh'.index(v[i]))
 q=[]
 for x,y in zip(p,p[1:]):
  if abs(y-x)>9:q.append((x+y)//2)
 z=b[p[0]];w=(not z.isupper()) and ((s=='b' and p[-1]>=56) or (s=='w' and p[-1]<8))
 return (tuple(p),tuple(q),w)
def X(p):
 b=['.']*64
 for i,c in enumerate(p):
  r=i//4+1;f=(i%4)*2+(r%2==0);b[(r-1)*8+f]=c
 return b
def P(t,y):
 q=urllib.request.Request(U+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q,timeout=9) as r:return json.load(r)
def C(b,s,l):
 global N
 if len(l)==1:return l[0]
 o='w' if s=='b' else 'b';m=[R(v,b,s) for v in l];n=m[0];N=0
 for d in range(1,13):
  try:
   a=-F;u=n
   for z in sorted(m,key=lambda z:0 if z==n else 1):
    h=A(b,z);q=-V(b,o,d-1,-F,-a,1);Z(b,z,h)
    if q>a:a=q;u=z
   n=u
  except O:break
 return S(n)
def main():
 while 1:
  try:g=P("/game",{})
  except Exception:return
  if g.get("status")=="done":return
  n=g.get("game")
  while g.get("status")=="your_move":
   l=g.get("legal_moves") or []
   if not l:break
   w=g["position"].split();b=X(w[0]);s=w[1]
   try:v=C(b,s,l)
   except Exception:v=l[0]
   try:g=P("/move",{"game":n,"move":v})
   except Exception:break
   if g.get("status")=="error":
    try:g=P("/game",{})
    except Exception:return
    break
main()
