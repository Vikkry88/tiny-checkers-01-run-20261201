import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as x:raise SystemExit(f"{p} {x}")
M=100000;ND=0;LM=0;AB=0;TT=0;KV=280;UU=(1<<32)-1
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
S=[-1]*128;J=[-1]*128;A=[0]*32;C=[0]*32;V=(0,0,3,6,10,15,22,0)
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=V[r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if r==0 and f in(2,6):v+=8
 A[q]=v;C[q]=3*(min(f,7-f)+min(r,7-r))
 for d in range(4):
  a=r+DR[d];b=f+DF[d]
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+(b>>1)
  a+=DR[d];b+=DF[d]
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+(b>>1)
def N(sd,l):return l>>2==7-7*sd
def E(B,W,K,sd):
 s=0;m=0
 for Q,g in((B,1),(W,-1)):
  x=Q
  while x:
   b=x&-x;q=b.bit_length()-1;x^=b
   if K>>q&1:v=KV;p=C[q]if g>0 else C[31-q];d=KV
   else:v=100;p=A[q]if g>0 else A[31-q];d=100
   s+=g*(v+p);m+=g*d
 s+=m*(24-(B|W).bit_count())//96
 return s if sd==0 else -s
def H(s,q,k,a,b,o,t,c,m,sd):
 n=0
 for d in range(a,b+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  y=S[q*4+d]
  if not t>>y&1:continue
  n=1;z=c|1<<y
  if not k and N(sd,l):m.append(s|l<<5|z<<10|1<<42)
  else:H(s,l,k,a,b,o&~(1<<y),t&~(1<<y),z,m,sd)
 if not n and c:m.append(s|q<<5|c<<10)
def G(B,W,K,sd):
 u=B if sd==0 else W;t=W if sd==0 else B;o=B|W;v=[];w=[];x=u
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;k=K>>q&1;a=0 if k or sd==0 else 2;e=3 if k else a+1;H(q,q,k,a,e,o,t,0,v,sd)
  for d in range(a,e+1):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:w.append(q|y<<5|((1<<42)if not k and N(sd,y)else 0))
 return v or w
def Y(B,W,K,sd,m):
 f=m&31;t=m>>5&31;c=m>>10&UU;g=m>>42&1;h=1<<f;i=1<<t
 if sd==0:B^=h|i;W&=~c
 else:W^=h|i;B&=~c
 K&=~c
 if K>>f&1:K^=h|i
 elif g:K|=i
 return B,W,K
Z=1<<18;TA=[-1]*Z;TB,TC,TD,TE=([0]*Z for _ in[0]*4)
KA=[0]*128;HH=[0]*2048
def R(B,W,K,sd,nc,dp,al,be,pl):
 global ND,AB
 ND+=1
 if LM and ND>=LM:AB=1;return 0
 if nc>=40:return 0
 v=G(B,W,K,sd)
 if not v:return -M+pl
 if dp<=0 and not v[0]>>10&UU:return E(B,W,K,sd)
 y=B|W<<32|K<<64|sd<<96|nc<<97;j=y&(Z-1);t=0
 if TA[j]==y:
  t=TE[j]
  if TB[j]>=dp:
   s=TD[j]
   if s>M-128:s-=pl
   elif s<-M+128:s+=pl
   g=TC[j]
   if g==1 or g==2 and s>=be or g==3 and s<=al:return s
 def O(m):
  if m==t:return 1<<30
  cc=m>>10&UU
  if cc:return(1<<29)+cc.bit_count()*16+(cc&K).bit_count()*8+(m>>42&1)*4
  if m>>42&1:return 1<<28
  if m==KA[pl]:return 1<<27
  return HH[sd*1024+(m&1023)]
 v.sort(key=O,reverse=True)
 a=al;b=-M-1;n=v[0]
 for m in v:
  B2,W2,K2=Y(B,W,K,sd,m)
  s=-R(B2,W2,K2,sd^1,0 if m>>10&UU else nc+1,dp-1,-be,-al,pl+1)
  if AB:return 0
  if s>b:b=s;n=m
  if s>al:al=s
  if al>=be:
   if not m>>10&UU and not m>>42&1:
    KA[pl]=m
    HH[sd*1024+(m&1023)]+=dp*dp+1
   break
 TA[j]=y;TB[j]=dp;TD[j]=b+pl if b>M-128 else b-pl if b<-M+128 else b;TE[j]=n;TC[j]=3 if b<=a else 2 if b>=be else 1
 return b
def X(s,B,W,K,sd):
 p=[(int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)];c=0
 for a,b in zip(p,p[1:]):
  if abs((b>>2)-(a>>2))==2:
   fa=(a&3)*2+((a>>2)&1);fb=(b&3)*2+((b>>2)&1);c|=1<<S[a*4+(2 if b<a else 0)+(1 if fb>fa else 0)]
 g=1 if not K>>p[0]&1 and N(sd,p[-1])else 0
 return p[0]|p[-1]<<5|c<<10|g<<42
def F(g):
 global LM,AB,ND,TT
 o=g["position"].split();B=W=K=0
 for i,ch in enumerate(o[0]):
  if ch!='.':
   if ch<'a':K|=1<<i
   if ch in'bB':B|=1<<i
   else:W|=1<<i
 sd=0 if o[1]=='b'else 1;nc=int(o[2]);L=g["legal_moves"]
 if len(L)==1:return L[0]
 pm={X(s,B,W,K,sd):s for s in L}
 v=list(pm);sc=[0]*len(v);od=[*range(len(v))]
 ND=0;NB=(15000,10000,6000,3000)[min(3,TT//4000000)]
 for d in range(1,65):
  LM=NB if d>1 else 0;AB=0;al=-M-1
  for i in od:
   m=v[i];B2,W2,K2=Y(B,W,K,sd,m)
   s=-R(B2,W2,K2,sd^1,0 if m>>10&UU else nc+1,d-1,-M-1,-al,1)
   if AB:break
   sc[i]=s
   if s>al:al=s
  if AB:break
  od.sort(key=lambda i:-sc[i]);bs=v[od[0]]
  if sc[od[0]]>=M-128:break
 TT+=ND
 return pm[bs]
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  g=P("/move",{"game":g["game"],"move":F(g)})
