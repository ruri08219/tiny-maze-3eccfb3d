import os;x=os.getenv('MAKEFUN_INPUT_DIR','/input');y=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(x);a=open(x+'/'+f).read().split();w=open(y+'/'+f[:-2]+'out','w');i=1
while a[i:]:
 r,v=map(int,a[i:(i:=i+2)]);v+=1;g=[*'#'*v+'#'.join(a[i:(i:=i+r)])+'#'*v];e=g.index('E');s=[g.index('S')];d=[0]*len(g)
 for p in s:
  for n in(p+1,p-1,p+v,p-v):
   if g[n]>'#':g[n]='';d[n]=d[p]+1;s+=n,
 print(d[e]or-1,file=w)