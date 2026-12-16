import os
n=os.environ.get('MAKEFUN_INPUT_DIR','/input');c,=os.listdir(n);p=open(n+'/'+c).read().split();w=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+c[:-2]+'out','w');i=1
while p[i:]:
 j=int(p[i]);k=len(p[i:=i+2])+1;s=list('#'.join(p[i:(i:=i+j)])+k*'#');b=s.index('E');e=[s.index('S')];r=[0]*len(s)
 for a in e:
  for d in a-k,a+k,a-1,a+1:
   if s[d]>'#':r[d]=r[a]+1;s[d]='';e+=[d]
 print(r[b] or -1, file=w)