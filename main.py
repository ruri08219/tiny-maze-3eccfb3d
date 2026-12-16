import os
u=os.environ.get('MAKEFUN_INPUT_DIR','/input');z,=os.listdir(u);t=open(u+'/'+z).read().split();w=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+z[:-2]+'out','w');i=1
while t[i:]:
 h=int(t[i]);m=len(t[i:=i+2])+1;l=list('#'.join(t[i:(i:=i+h)])+m*'#');q=l.index('E');v=[l.index('S')];o=[0]*len(l)
 for a in v:
  for d in a+m,a-m,a+1,a-1:
   if l[d]>'#':o[d]=o[a]+1;l[d]='';v+=[d]
 print(o[q] or -1, file=w)