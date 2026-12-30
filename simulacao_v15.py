#!/usr/bin/env python3
"""Simulacao v1.4 x v1.5: base revisada + lateral minima."""
import csv,math,sys
from datetime import datetime,timezone,timedelta
TZ=timezone(timedelta(hours=-3))
# nome,lat,lon,lim,rumo14(None=ausente),rumo15
R=[
 ("Amazonas 3960",-19.93091,-43.97023,60,255,255),("Teresa Cristina novo",-19.922752,-43.973954,60,None,256),
 ("Teresa Cristina 888",-19.91722,-43.96528,60,-1,-1),("JK 4333",-19.92399,-43.98251,60,-1,88),
 ("JK 6585",-19.93589,-44.02637,60,57,None),("JK 7201",-19.93577,-44.02612,60,57,None),
 ("JK novo 1",-19.9317,-43.9939,60,None,-1),("JK novo 2",-19.9329,-44.0198,60,None,-1),
 ("JK novo 3",-19.936845,-44.031268,60,None,-1),("Via Expressa 509/1095",-19.93351,-44.03537,60,-1,146),
 ("Via Expressa 9100",-19.92795,-44.04298,60,-1,-1),("Via Expressa 3550",-19.91886,-44.05180,60,-1,-1),
 ("Via Expressa 4435",-19.91949,-44.05751,60,51,51),("Via Expressa 12311",-19.92144,-44.05933,60,18,18),
 ("Via Expressa 5480/5500",-19.92661,-44.06710,60,-1,-1),("Via Expressa 3050/7000",-19.93044,-44.07884,60,-1,220),
 ("Via Expressa 7401/11180",-19.93334,-44.08077,60,-1,25),("Via Expressa Tropical",-19.931759,-44.095328,60,None,306),
 ("Via Expressa novo km22",-19.926902,-44.105868,60,None,-1),("Via Expressa 2190",-19.92667,-44.11010,60,-1,-1),
 ("Via Expressa 11365",-19.92687,-44.11561,60,89,89),("Via Expressa 12122",-19.92657,-44.12344,60,-1,-1),
 ("Via Expressa 1235 Ipiranga",-19.929639,-44.137674,60,None,257),("Via Expressa futuro terminal",-19.934757,-44.143237,60,None,257),
 ("Mater Dei",-19.9414,-44.1471,60,None,-1),("Alterosa",-19.9508,-44.1522,60,None,207),
 ("BR-381 Contorno Betim",-19.957736,-44.152079,80,None,226),("BR-381 Bandeirantes",-19.9666,-44.1789,80,None,220),
 ("BR-381 km 493,3",-20.03263,-44.23952,80,238,238)]
def dist(a,b,c,d):
 Rr=6371000;p1,p2=map(math.radians,[a,c]);x=math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(math.radians(d-b)/2)**2;return 2*Rr*math.asin(math.sqrt(x))
def rumo_ate(a,b,c,d):
 p1,p2=map(math.radians,[a,c]);dl=math.radians(d-b);y=math.sin(dl)*math.cos(p2);x=math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl);return (math.degrees(math.atan2(y,x))+360)%360
def dif(a,b):
 d=abs(a-b)%360;return 360-d if d>180 else d
def sim(path,v):
 rows=list(csv.DictReader(open(path)));pos=[(float(r['lat']),float(r['lon'])) for r in rows]
 der=[]
 for i,(la,lo) in enumerate(pos):
  rd=-1
  for j in range(i+1,min(i+200,len(pos))):
   if dist(la,lo,*pos[j])>=30: rd=rumo_ate(la,lo,*pos[j]);break
  der.append(rd)
 bip=[False]*len(R);latmin=[1e18]*len(R);ult=-10**18;out=[]
 for n,r in enumerate(rows):
  la,lo=pos[n];vel=float(r['velocidade_gps_ms'])*3.6;rumo=float(r.get('rumo_graus') or -1)
  if rumo<0:rumo=der[n]
  ts=int(r['timestamp_ms']);dists=[dist(la,lo,x[1],x[2]) for x in R]
  for i,d in enumerate(dists):
   if d>550:bip[i]=False;latmin[i]=1e18
  idx,menor=-1,1e18
  for i,x in enumerate(R):
   rf=x[4] if v==14 else x[5]
   if rf is None:continue
   if rf>=0 and (vel<=10 or rumo<0 or dif(rumo,rf)>60):continue
   if vel>10 and rumo>=0:
    lat=dists[i]*abs(math.sin(math.radians(dif(rumo,rumo_ate(la,lo,x[1],x[2])))))
    if v==15:latmin[i]=min(latmin[i],lat);lat=min(lat,latmin[i])
    if lat>45:continue
   if dists[i]<menor:menor,idx=dists[i],i
  if menor<=300 and idx>=0 and not bip[idx]:
   for i,x in enumerate(R):
    if dist(R[idx][1],R[idx][2],x[1],x[2])<=200:bip[i]=True
   if ts-ult>=15000:
    ult=ts;out.append((datetime.fromtimestamp(ts/1000,TZ).strftime('%H:%M:%S'),R[idx][0],menor,float(r['velocidade_suavizada_kmh'])))
 return out
for p in sys.argv[1:]:
 print('\n==',p.split('/')[-1])
 for v in (14,15):
  b=sim(p,v);print(f'v1.{v-10}: {len(b)} bips');[print(f'  {h} {n} a {d:.0f} m, {vel:.0f} km/h') for h,n,d,vel in b]
