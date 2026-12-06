import json as j,os,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL","http://127.0.0.1:8080")
G=int(os.environ.get("CK_BUDGET","30000"))
K=150
C=[];D=[]
for i in range(32):
 a,b=i//4,2*(i%4)+((i//4)&1);n=[];t=[]
 for c,d in((1,-1),(1,1),(-1,-1),(-1,1)):
  e,f=a+c,b+d
  if 0<=e<8 and 0<=f<8:
   t.append(e*4+f//2);g,h=a+2*c,b+2*d;n.append((e*4+f//2,g*4+h//2)if 0<=g<8 and 0<=h<8 else(-1,-1))
  else:t.append(-1);n.append((-1,-1))
 C.append(n);D.append(t)
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:
   a,f=i//4,2*(i%4)+((i//4)&1)
   if abs(p)==1:
    x=31-i if p<0 else i;c,d=x//4,2*(x%4)+((x//4)&1)
    v=100+[0,3,6,10,16,24,34,0][c]+(4 if 2<=d<=5 else-2 if d in(0,7)else 0)+(5 if c==0 else 0)
   else:v=K+(8 if 2<=f<=5 and 2<=a<=5 else-2 if f in(0,7)or a in(0,7)else 0)
   s+=v if p>0 else-v
 return s
def P(b,w):
 o=[]
 def d(s,p,q):
  f=0
  for e in range(4):
   if p==1 and e>1 or p==-1 and e<2:continue
   m,l=C[s][e]
   if l<0 or b[l] or b[m]*w>=0:continue
   f=1;c=b[m];b[m]=0;b[s]=0;b[l]=p;d(l,p,q+(l,));b[l]=0;b[m]=c;b[s]=p
  if not f and len(q)>1:o.append(q)
 for s in range(32):
  p=b[s]
  if p*w>0:d(s,p,(s,))
 return o
def M(b,w):
 c=P(b,w)
 if c:return c
 o=[]
 for s in range(32):
  p=b[s]
  if p*w<=0:continue
  for e in range(4):
   if p==1 and e>1 or p==-1 and e<2:continue
   t=D[s][e]
   if t>=0 and not b[t]:o.append((s,t))
 return o
def A(b,m):
 c=[];p=b[m[0]];b[m[0]]=0
 for a,e in zip(m,m[1:]):
  for d in range(4):
   x,l=C[a][d]
   if l==e:
    if b[x]:c.append((x,b[x]));b[x]=0
    break
 w=0;l=m[-1]
 if p==1 and l>=28:p=2;w=1
 elif p==-1 and l<4:p=-2;w=1
 b[l]=p;return c,w
def Z(b,m,c,w):
 l=m[-1];p=b[l]
 if w:p=1 if p==2 else-1
 b[l]=0;b[m[0]]=p
 for x,q in c:b[x]=q
def O(b,v):
 def k(m):
  s=0
  for a,e in zip(m,m[1:]):
   for d in range(4):
    x,l=C[a][d]
    if l==e and b[x]:s+=100 if abs(b[x])==1 else K
  return-s-I.get(m,0)
 return sorted(v,key=k)
n=0;z=0;H={};Y={};I={}
def q(b,w,a,B,d):
 global n,z
 n+=1
 if n>=G:z=1;return 0
 s=E(b)*w
 if s>=B:return B
 if s>a:a=s
 if d<=0:return a
 for m in O(b,P(b,w)):
  c,k=A(b,m);v=-q(b,-w,-B,-a,d-1);Z(b,m,c,k)
  if z:return 0
  if v>=B:return B
  if v>a:a=v
 return a
def S(b,w,d,a,B):
 global n,z
 n+=1
 if n>=G:z=1;return 0
 if d<=0:return q(b,w,a,B,24)
 k=(bytes([p+2 for p in b]),w,d);e=H.get(k)
 if e:
  v,f=e
  if f==0:return v
  if f==1 and v>=B:return v
  if f==-1 and v<=a:return v
 v=M(b,w)
 if not v:return-100000-d
 v=O(b,v)
 if d in Y:v=[m for m in Y[d] if m in v]+[m for m in v if m not in Y[d]]
 o=a;y=-10**9
 for m in v:
  c,k=A(b,m);x=-S(b,-w,d-1,-B,-a);Z(b,m,c,k)
  if z:return 0
  if x>y:y=x
  if x>a:a=x
  if a>=B:
   Y.setdefault(d,[m]);Y[d]=[m]+[q for q in Y[d] if q!=m][:1];I[m]=min(90,I.get(m,0)+d*d);break
 if len(H)<300000:H[k]=(y,0 if y<=o else 1 if y>=B else-1)
 return y
def F(b,w):
 v=M(b,w)
 if not v:return None
 if len(v)==1:return v[0]
 global n,z
 n=0;z=0;y=v[0];d=1
 while not z:
  x=-10**9;y2=y;a=-10**9
  for m in O(b,v):
   c,k=A(b,m);t=-S(b,-w,d-1,-10**9,-a);Z(b,m,c,k)
   if z:break
   if t>x:x,y2=t,m
   if t>a:a=t
  if not z:y=y2;d+=1
  if d>40:break
 return y
def Q(i):
 a,f=i//4,2*(i%4)+((i//4)&1);return"abcdefgh"[f]+str(a+1)
def V(p):
 q=p.split();b=[0]*32
 for i,c in enumerate(q[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if q[1]=="b" else-1
def W(t,o):
 q=r.Request(U+t,data=j.dumps(o).encode(),headers={"Content-Type":"application/json"},method="POST")
 with r.urlopen(q,timeout=30) as x:return j.load(x)
def main():
 while 1:
  g=W("/game",{})
  if g.get("status")=="done":break
  n=g["game"]
  while g.get("status")=="your_move":
   b,w=V(g["position"]);m=F(b,w)
   if m is None:W("/resign",{"game":n});break
   g=W("/move",{"game":n,"move":"".join(Q(i)for i in m)})
if __name__=="__main__":main()
