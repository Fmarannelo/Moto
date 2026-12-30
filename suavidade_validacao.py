#!/usr/bin/env python3
"""Valida offline a nota de suavidade v1.3 (mesma formula do app).
Volta 23/12/2026 = 8,0 por calibracao (pedido do Luis)."""
import csv, math
from collections import deque

def metricas(amostras):
    mov=pa=pb=pj=0.0; rev=0; estado=0; ant=None
    for t,v,a in amostras:
        if ant is None: ant=(t,v,a); continue
        dt=t-ant[0]
        if dt<=0 or dt>3: ant=(t,v,a); continue
        if v>3 or ant[1]>3:
            mov+=dt
            ea=max(0,min(a,4)-1.0); eb=max(0,min(-a,4)-1.0)
            ej=max(0,min(abs((a-ant[2])/dt),3)-0.5)
            pa+=ea*ea*dt; pb+=eb*eb*dt; pj+=ej*ej*dt
            e=1 if a>0.5 else (-1 if a<-0.5 else 0)
            if e:
                if estado and e!=estado: rev+=1
                estado=e
        ant=(t,v,a)
    rev10=rev/(mov/600)
    na=10*math.exp(-14.2934*pa/mov); nf=10*math.exp(-11.9112*pb/mov)
    nj=10*math.exp(-9.5289*pj/mov); nt=10*math.exp(-0.4169*max(0,rev10-15)/15)
    geral=0.30*na+0.30*nf+0.15*nj+0.25*nt
    return geral,na,nf,(0.15*nj+0.25*nt)/0.40,mov/60,rev

def do_app(p):
    out=[]; ult=None
    for r in csv.DictReader(open(p)):
        if r.get('fonte_velocidade')!='gps': continue
        t=int(r['timestamp_ms'])/1000
        if ult is not None and t-ult<0.9: continue
        ult=t
        out.append((t,float(r['velocidade_suavizada_kmh'] or 0),
                    float(r['aceleracao_ms2'] or 0)))
    return out

def do_sensor(p):
    out=[]; vs=None; hist=deque()
    for r in csv.DictReader(open(p)):
        t=float(r['seconds_elapsed']); v=float(r['speed'] or 0)
        vs=v if vs is None else 0.65*vs+0.35*v
        hist.append((t,vs))
        while hist and t-hist[0][0]>8: hist.popleft()
        velho=None
        for h in hist:
            if t-h[0]>=3.5: velho=h
            else: break
        if velho is None or t-velho[0]<3: continue
        out.append((t,vs*3.6,(vs-velho[1])/(t-velho[0])))
    return out

base='/home/hatch/workspace/user/files/'
for nome,am in [('volta 23/12 (calibracao)',do_app(base+'trajeto_20261223_173433.csv')),
                ('ida 23/12',do_app(base+'trajeto_20261223_085138.csv')),
                ('volta 21/12',do_sensor(base+'Location-8ca5aa45.csv')),
                ('ida 21/12',do_sensor(base+'Location.csv'))]:
    g,a,f,t,mov,rev=metricas(am)
    print(f"{nome}: geral {g:.2f} | A {a:.2f} F {f:.2f} T {t:.2f} | "
          f"{mov:.1f} min mov, {rev} reversoes")
