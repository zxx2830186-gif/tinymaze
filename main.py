import sys;d=sys.stdin.read().splitlines();i=1
for _ in[0]*int(d[0]):
 R,C=map(int,d[i].split());g=d[i+1:i+R+1];i+=R+1
 s=[(r,c)for r in range(R)for c in range(C)if g[r][c]=='S'][0]
 q=[(*s,0)];v={s};a=-1
 for r,c,n in q:
  if g[r][c]=='E':a=n;break
  for x,y in(r+1,c),(r-1,c),(r,c+1),(r,c-1):
   if R>x>=0<=y<C and g[x][y]!='#'and(x,y)not in v:v|={(x,y)};q+=[(x,y,n+1)]
 print(a)
