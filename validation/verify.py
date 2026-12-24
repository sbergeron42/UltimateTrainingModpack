from pathlib import Path
import csv
base=Path(__file__).parent
out=base
def load(name):
 rows=list(csv.DictReader((out/(name+'.csv')).open()))
 for i,r in enumerate(rows[1:],1):
  for k in ['P1','CPU']:
   s=r[k].rstrip('_')
   old=rows[i-1][k].rstrip('_')
   if name=='jab' and i in (4,27,28):
    assert old==s
   elif i==1:
    assert len(s)==1
   else:
    assert s[:-1]==old,(name,i,k)
 return rows
def red(s,offset=0):
 return [i+1 for i,x in enumerate(s[offset:].replace('W','')) if x=='R']
j=load('jab')
assert j[3]['P1'].startswith('BBR_') and j[17]['P1'].startswith('BBRR'+'B'*11+'G_')
n=load('full')
assert red(n[-1]['P1'],4)==[10,11,18,19,26,27,36,37,38]
a=load('dair')
assert red(a[-1]['P1'],3)==[3,4,10,11,17,18,25,26]
assert [i for i in range(1,len(a)) if a[i]['newest_CPU']=='W' and a[i-1]['newest_CPU']!='W']==[6,20,41]
s=load('shield')
assert s[-1]['CPU'].startswith('GG'+'W'*8+'P'*4+'G')
assert s[-1]['P1'].index('G')==22
assert red(s[-1]['P1'])==[3,4]
print('Passed',sum(map(len,[j,n,a,s])),'samples including baselines, pause and hold controls')

