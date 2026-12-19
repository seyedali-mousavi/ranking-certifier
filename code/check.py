"""Run with python code/check.py. Python 3.10+, no third-party packages."""
from pathlib import Path
import hashlib, json, statistics, csv
from certifier import hybrid,greater
root=Path(__file__).resolve().parents[1]
b=(root/'receipt.json').read_bytes()
assert hashlib.sha256(b).hexdigest()=='8bf1fdeaa259af5ea3c7242e9d981560e7e813424b8fb976b07414b69df95a3a'
d=json.loads(b)
def evaluate(m,w):
 a,b,c,u,v,t=m
 x,y,z=w
 return a*x*x+b*y*y+c*z*z+2*(u*x*y+v*y*z+t*z*x)
def sign(w):
 a,b,c,u,v=[evaluate(m,w) for m in Q]
 assert min(a,b,c)>0
 return greater(u,c,v,b)
Q=[tuple(map(int,m)) for m in d['exampleForms']]
assert all(min(m)>0 for m in Q[:3])
assert [sign(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]==[-1,-1,-1]
assert sign([0,1,19])==1
assert hybrid(Q,75000)[0]==-1
assert [j for j in range(1001) if sign((0,j,10000-j))>0]==list(range(323,555))
for m in [20,21]:
 values=[500*(i*i+j*j+(m-i-j)**2)-167*m*m for i in range(m+1) for j in range(m+1-i)]
 assert min(values)==(200 if m==20 else -147)
 assert len(values)==(231 if m==20 else 253)
assert all(sum(x)==1787 for x in d['tableIII'].values())
for name,f,p,o,ms,kib in d['tableII']:
 assert f+p+o==1787
 assert format(1000*statistics.median(d['passesSeconds'][name]),'.2f')==ms
with (root/'results/methods.csv').open() as fp:
 assert list(csv.reader(fp))[1:]==[list(map(str,row)) for row in d['tableII']]
print('PASS: receipt, measured witness, synthetic grids, timing medians, table totals and methods CSV')
