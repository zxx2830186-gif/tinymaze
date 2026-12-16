I=input
def f():
 R,W=map(int,I().split());W+=1;g=[*'#'.join(eval("I(),"*R))+'#'*-~W]
 for i,d in(q:=[(g.index('S'),0)]):
  for j in i+1,i-1,i+W,i-W:
   if'E'==g[j]:return d+1
   if'.'==g[j]:g[j]=0;q+=(j,d+1),
 return-1
exec("print(f());"*int(I()))
