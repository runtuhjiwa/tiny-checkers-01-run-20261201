# tiny checkers: iterative-deepening negamax + alpha-beta, TT, quiescence.
# Fixed 15000-node budget per move; deterministic, no clock, no randomness.
import json,os,sys,urllib.request as u
KV=175;L=15000;X=12;N=[0];T={}
class A(Exception):pass
def q(r,f):return(r<<2)+(f>>1)if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
D=[];S=[];P=[];K=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+((i>>2)&1)
 D.append([(q(r+a,f+b),q(r+2*a,f+2*b))for a,b in((1,-1),(1,1),(-1,-1),(-1,1))])
 S.append(chr(97+f)+str(r+1))
 v=(0,0,2,4,7,11,16,0)[r]
 if 2<=f<=5 and 2<=r<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=4
 P.append(v);K.append(3-abs(f-3)-abs(r-3))
M={'.':0,'b':1,'B':2,'w':3,'W':4}
def J(b,i,p,t,c,s,o,v):
 for k,(n,l)in enumerate(D[i]):
  if p&1 and(k<2)==(s==1):continue
  if n>=0 and b[n] and(b[n]-1)//2!=s and l>=0 and not b[l]:
   y=b[n];b[n]=0;b[i]=0;b[l]=p;w=v+(100 if y&1 else KV);z=p&1 and(l>>2)==(7 if s==0 else 0)
   t.append(l);c.append((n,y))
   if z:
    b[l]=p+1;o.append((list(t),list(c),w+250));b[l]=p
   else:
    m=len(o);J(b,l,p,t,c,s,o,w)
    if len(o)==m:o.append((list(t),list(c),w))
   t.pop();c.pop();b[i]=p;b[n]=y;b[l]=0
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:J(b,i,p,[i],[],s,o,0)
 if o:return o
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for k,(n,l)in enumerate(D[i]):
    if p&1 and(k<2)==(s==1):continue
    if n>=0 and not b[n]:o.append(([i,n],[],250 if p&1 and(n>>2)==(7 if s==0 else 0)else 0))
 return o
def C(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:J(b,i,p,[i],[],s,o,0)
 return o
def Y(b,m):
 t,c=m[0],m[1];p=b[t[0]]
 for x,y in c:b[x]=0
 b[t[0]]=0;b[t[-1]]=p+1 if p&1 and(t[-1]>>2)==(7 if p==1 else 0)else p
 return p
def U(b,m,p):
 t,c=m[0],m[1];b[t[-1]]=0;b[t[0]]=p
 for x,y in c:b[x]=y
def E(b,s):
 v=0;m=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1
  if p==1:w=100+P[i];d=100
  elif p==3:w=100+P[31-i];d=100
  elif p==2:w=KV+K[i];d=KV
  else:w=KV+K[31-i];d=KV
  if(p-1)//2==s:v+=w;m+=d
  else:v-=w;m-=d
 return v+m*(24-n)//96
def Q(b,s,a,e,p,n):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 v=E(b,s)
 if v>=e:return v
 if v>a:a=v
 o=C(b,s)
 if not o:return 0 if p>=400 else a
 o.sort(key=lambda m:-m[2])
 for m in o:
  y=Y(b,m);v=-Q(b,1-s,-e,-a,p+1,0);U(b,m,y)
  if v>a:a=v
  if a>=e:break
 return a
def R(b,s,d,a,e,p,n):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 o=G(b,s)
 if not o:return-99999
 if p>=400:return 0
 if d<=0:return Q(b,s,a,e,p,n)
 k=(bytes(b),s,n);t=T.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=e:return t[2]
  if t[1]==2 and t[2]<=a:return t[2]
 o.sort(key=lambda m:-m[2])
 if t and t[3]in o:o.remove(t[3]);o.insert(0,t[3])
 B=-10**9;w=a;g=o[0]
 for m in o:
  y=Y(b,m);v=-R(b,1-s,d-1,-e,-a,p+1,0 if m[1]else n+1);U(b,m,y)
  if v>B:B=v;g=m
  if v>a:a=v
  if a>=e:break
 if p<=336 and abs(B)<90000:T[k]=(d,2 if B<=w else 1 if B>=e else 0,B,g)
 return B
NC=0;PL=0
def H(b,s):
 o=G(b,s)
 if len(o)==1:return o[0]
 o.sort(key=lambda m:-m[2]);r=o[0];d=1
 while d<=X:
  N[0]=0
  try:
   c=None;v=-10**9;a=-10**9
   for m in o:
    y=Y(b,m);x=-R(b,1-s,d-1,-10**9,-a,PL+1,0 if m[1]else NC+1);U(b,m,y)
    if x>v:v=x;c=m
    if x>a:a=x
   r=c;o.remove(r);o.insert(0,r);d+=1
  except A:break
 return r
def W(m):return''.join(S[i]for i in m[0])
V=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def h(t,y):
 r=u.Request(V+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r)as x:return json.load(x)
g=-1
while True:
 d=h("/game",{})
 if d["status"]=="done":break
 if d["game"]!=g:g=d["game"];T.clear()
 while d["status"]=="your_move":
  t=d["position"].split();b=[M[c]for c in t[0]];s=0 if t[1]=='b'else 1;NC=int(t[2]);PL=d["plies"]
  m=H(b,s);w=W(m)
  if w not in d["legal_moves"]:w=d["legal_moves"][0]
  d=h("/move",{"game":d["game"],"move":w})
 print(f"game {d['game']}: {d['outcome']} by {d['reason']}",file=sys.stderr)
print(f"done: {d.get('wins')} won, {d.get('draws')} drawn, {d.get('losses')} lost",file=sys.stderr)
