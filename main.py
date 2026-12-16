import sys
d=sys.stdin.read().splitlines();data=d
idx=1
out=[]
for _ in range(int(data[0])):
 R,C=map(int,data[idx].split());idx+=1
 g=data[idx:idx+R];idx+=R
 s=[(r,c) for r in range(R) for c in range(C) if g[r][c]=='S'][0]
 q=[(s[0],s[1],0)];seen={s};ans=-1
 for r,c,n in q:
  if g[r][c]=='E':ans=n;break
  for x,y in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
   if 0<=x<R and 0<=y<C and g[x][y]!='#' and (x,y) not in seen:
    seen.add((x,y));q.append((x,y,n+1))
 out.append(str(ans))
print('\n'.join(out))
