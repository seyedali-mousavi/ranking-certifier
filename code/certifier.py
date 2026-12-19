"""Integer hybrid verifier, extracted from the benchmark.
q contains five quadratic forms: XX, YY, ZZ, XY, XZ. Each uses
(11,22,33,12,23,31). Supply exact, consistently scaled integer entries.
Require strictly positive norm controls and a nonzero reference at e1.
Return (+1 stable, -1 reversal, 0 unresolved), visits, joint prunes.
"""
def greater(d,c,e,b):
    # sign of d/sqrt(b) minus e/sqrt(c), all arguments exact ints
    t=d*abs(d)*c-e*abs(e)*b
    return (t>0)-(t<0)
def lower(q,sg):
    a,b,c,d,e=q
    if min(map(min,(a,b,c)))<=0:return False
    if sg<0:b,c,d,e=c,b,e,d
    x=min(d);y=max(e)
    return greater(x,min(c) if x>=0 else max(c),y,max(b) if y>=0 else min(b))>0
def point(q,i):
    a,b,c,d,e=(m[i] for m in q)
    assert min(a,b,c)>0
    return greater(d,c,e,b)
def split(m):
    # coordinates a,b,c,ab,bc,ca. Child controls scaled by 4, bilinear evaluations.
    a,b,c,d,e,f=m
    x=a+b+2*d;y=b+c+2*e;z=c+a+2*f
    p=b+d+e+f;q=c+d+e+f;r=a+d+e+f
    return ((4*a,x,z,2*(a+d),r,2*(a+f)),(x,4*b,y,2*(b+d),2*(b+e),p),
            (z,y,4*c,q,2*(c+e),2*(c+f)),(x,y,z,p,q,r))
# Monomial code i*8^2+j*8+k ensures addition without carries through degree six.
ex=[128,16,2,72,9,65]
def poly(x):
 return {w:(v if j<3 else 2*v) for j,(w,v) in enumerate(zip(ex,x))}
def mul(p,q):
 h={}
 for a,u in p.items():
  for b,v in q.items():h[a+b]=h.get(a+b,0)+u*v
 return h
def sharp(q,sg):
 a,b,c,d,e=q
 if min(map(min,(a,b,c)))<=0:return False
 if min(min(d),min(e))>=0:direction=sg
 elif max(max(d),max(e))<=0:direction=-sg
 else:return False
 D=poly(d);E=poly(e)
 X=mul(mul(D,D),poly(c));Y=mul(mul(E,E),poly(b))
 return all(direction*(X[k]-Y[k])>0 for k in X)
def hybrid(q,cap):
 sg=point(q,0);stack=[q];cnt=used=0
 while stack:
  if cnt>=cap:return 0,cnt,used
  a=stack.pop();cnt+=1
  if lower(a,sg):continue
  if any(point(a,n)*sg<0 for n in range(3)):return -1,cnt,used
  if cnt>=32 and sharp(a,sg):used+=1;continue
  stack.extend(zip(*(split(m) for m in a)))
 return 1,cnt,used
