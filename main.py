import os,json,urllib.request
M=[chr(97+2*(i%4)+(i//4&1))+str(i//4+1) for i in range(32)]
D=[]
for r in range(8):
 for c in range(4):
  f=2*c+(r&1);e=[]
  for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
   a=l=-1;r2,f2=r+dr,f+df
   if 0<=r2<8 and 0<=f2<8:
    a=r2*4+f2//2;r3,f3=r2+dr,f2+df
    if 0<=r3<8 and 0<=f3<8:l=r3*4+f3//2
   e.append((a,l))
  D.append(e)
N=[0];LIM=15000
class A(Exception):pass
def jp(b,s,ds,p,C,x,pa,ca):
 for d in ds:
  a,l=D[x][d]
  if a>=0 and l>=0 and b[a]*s<0 and b[l]==0:
   nb=b[:];nb[x]=0;nb[a]=0;nb[l]=p
   if abs(p)==1 and l//4==(7 if s>0 else 0):
    nb[l]=2*s;C.append((pa+(l,),ca+(a,)))
   else:
    n0=len(C);jp(nb,s,ds,p,C,l,pa+(l,),ca+(a,))
    if len(C)==n0:C.append((pa+(l,),ca+(a,)))
def gen(b,s):
 C=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  ds=range(4) if abs(p)==2 else(0,1) if s>0 else(2,3)
  jp(b,s,ds,p,C,i,(i,),())
 if C:return C,[]
 Q=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  ds=range(4) if abs(p)==2 else(0,1) if s>0 else(2,3)
  for d in ds:
   a,_=D[i][d]
   if a>=0 and b[a]==0:
    q=((i,a),())
    if abs(p)==1 and a//4==(7 if s>0 else 0):Q.insert(0,q)
    else:Q.append(q)
 return C,Q
def ap(b,m):
 nb=b[:];p=nb[m[0][0]];nb[m[0][0]]=0
 for c in m[1]:nb[c]=0
 e=m[0][-1]
 if abs(p)==1 and e//4==(7 if p>0 else 0):p*=2
 nb[e]=p;return nb
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;v=100 if abs(p)==1 else 275
   if abs(p)==1:v+=(r if p>0 else 7-r)*7
   else:v+=4-abs(r-3)-abs(i%4-1)
   t+=v if p>0 else-v
 return t*s
def sr(b,s,d,a,be,nc,y):
 N[0]+=1
 if N[0]>LIM:raise A
 C,Q=gen(b,s)
 if not C and not Q:return -10000+y
 if nc>=40:return 0
 if d<=0:
  if not C:return ev(b,s)
  ms=C
 else:ms=C or Q
 if C:ms.sort(key=lambda m:-len(m[1]))
 best=-10**9
 for m in ms:
  v=-sr(ap(b,m),-s,d-1,-be,-a,0 if m[1] else nc+1,y+1)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def rt(b,s):
 C,Q=gen(b,s);ms=C or Q
 if len(ms)==1:return ''.join(M[i] for i in ms[0][0])
 if C:ms.sort(key=lambda m:-len(m[1]))
 bm=ms[0]
 for d in range(1,10):
  N[0]=0
  try:
   nb=bm;ns=-10**9
   for m in ms:
    v=-sr(ap(b,m),-s,d-1,-10**9,10**9,0 if m[1] else 1,1)
    if v>ns:ns=v;nb=m
   bm=nb
  except A:break
 return ''.join(M[i] for i in bm[0])
U=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=9) as r:return json.load(r)
def main():
 while 1:
  try:g=post('/game',{})
  except Exception:return
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   ps=g['position'].split();bd=[{'b':1,'B':2,'w':-1,'W':-2,'.':0}[c] for c in ps[0]];s=1 if ps[1]=='b' else-1
   lg=g.get('legal_moves')or[]
   mv=rt(bd,s)
   if mv not in lg and lg:mv=lg[0]
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:
    for x in lg:
     if x!=mv:
      try:g=post('/move',{'game':g['game'],'move':x});break
      except Exception:pass
    else:return
if __name__=='__main__':main()
