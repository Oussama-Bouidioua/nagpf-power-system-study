"""Phase 6 hand predictions for the NAGPF study (hypothetical facility; not a design).

This script reproduces the Phase 6 HAND values only. It does not reproduce any ETAP
result, and the other hand calculations live as formulas in the workbooks in data/.

Component data come from the Phase 1, 4 and 5 workbooks. Cable R and X are REF
(datasheets); cable lengths, utility, transformer and motor data are ASM.
Constants marked inside the functions, for example the S1 voltage and current used
by the motor-start function, are ETAP values from the S1 load-flow report.

Requires Python 3, standard library only.
Run:  python scripts/phase6_hand_calc.py
"""
import math
K30=(5.5/30)**2; K04=(0.4/5.5)**2
Z=lambda R,X: complex(R,X)
par=lambda *z: 1/sum(1/x for x in z)

def sc(SkQ=500,Vk=8.0,L1=1.0,cMV=1.10,cLV=1.05):
    """Three-phase I"k in kA: sources behind shared elements are combined first (Phase 4 v2 method)."""
    ZQ=cMV*900/SkQ; RQ=ZQ/math.sqrt(101); ZQ30=Z(RQ,RQ*10)
    C1=Z(.247*L1,.125*L1); C3=Z(.247*.03,.125*.03)
    zt=Vk/100*5.5**2/6.3; xT=(zt*10/math.sqrt(101))/(5.5**2/6.3); KT=0.95*cMV/(1+0.6*xT)
    r=zt/math.sqrt(101); TR30=Z(KT*r,KT*r*10)
    C5=Z(.128*.03/2,.093*.03/2); C7=Z(.247*.15,.103*.15); C8=Z(.342*.1,.107*.1); C10=Z(.342*.05,.107*.05)
    R4=.0096/math.sqrt(26); xT4=R4*5/0.4**2; kt4=0.95*cLV/(1+0.6*xT4)
    TR04mv=Z(R4,R4*5); TR04lv=Z(kt4*R4,kt4*R4*5)
    C12=Z(.0663*.015/3,.08*.015/3); C14=Z(.1294*.06/2,.08*.06/2); C15=Z(.3428*.04,.08*.04); C17=Z(2.3335*.03,.08*.03)
    mot=lambda U,ILR,pf:(lambda m:Z(m*pf,m*math.sqrt(1-pf**2)))(U*1000/(math.sqrt(3)*ILR))
    M1=mot(5.5,1319.49,.16); M2=mot(5.5,219.2,.18); M3=mot(.4,4191.3,.4); M4=mot(.4,1130.9,.38); M5=mot(.4,302.4,.45)
    I=lambda U,c,b: abs(c*U/math.sqrt(3)*sum(1/x for x in b))
    gridA=((ZQ30+C1+C3)*K30+TR30+C5)
    lv55=(par(M4+C15,M5+C17)+C12+TR04mv)/K04+C10
    mot55=par(M1+C7,M2+C8,lv55)
    zn=par(gridA,M1+C7,M2+C8)
    return {'30kV A':I(30,cMV,[ZQ30+C1,(mot55+C5+TR30)/K30+C3]),
            '5.5kV A':I(5.5,cMV,[gridA,M1+C7,M2+C8,lv55]),
            '0.4kV A':I(0.4,cLV,[(zn+C10)*K04+TR04lv+C12,M4+C15,M5+C17]),
            '0.4kV B':I(0.4,cLV,[(gridA+C10)*K04+TR04lv+C12,M3+C14])}

def start(SkQ=500,V0=97.631,Irun=225.9,pfrun=.895,spf=.16,cMV=1.10):
    """NAG_001 DOL start, static, per phase at 5.5 kV: V=(V0+Zs*Irun)/(1+Zs/Zms). Returns motor, 5.5 kV A, 0.4 kV A (%)."""
    ZQ=cMV*900/SkQ; r=ZQ/math.sqrt(101)
    Zs=Z(.247*1.03,.125*1.03)*K30+Z(.99736*.38413/math.sqrt(101),.99736*.38413*10/math.sqrt(101))+Z(.00192,.001395)+Z(r,r*10)*K30
    FLC=1800/(math.sqrt(3)*5.5*.96*.895); zm=5500/(math.sqrt(3)*6*FLC); Zm=Z(zm*spf,zm*math.sqrt(1-spf**2)); Zms=Zm+Z(.03705,.01545)
    v0=V0/100*5500/math.sqrt(3); Ir=Irun*complex(pfrun,-math.sqrt(1-pfrun**2)); V=(v0+Zs*Ir)/(1+Zs/Zms)
    vb=abs(V)/(5500/math.sqrt(3))*100; vm=abs(V*Zm/Zms)/(5500/math.sqrt(3))*100
    return vm,vb,94.954*abs(V)/v0

def lf_vk(Vk,I,P,Q):
    """Voltage change (percentage points) at 5.5 kV when TR30 Vk changes from 8 % to Vk, load current I (A) with P, Q (MW, Mvar)."""
    z=lambda vk: vk/100*5.5**2/6.3
    R=lambda vk: z(vk)/math.sqrt(101)
    pf=P/math.hypot(P,Q); s=math.sqrt(1-pf**2)
    dR=R(Vk)-R(8); dX=10*R(Vk)-10*R(8)
    return -math.sqrt(3)*I*(dR*pf+dX*s)/5500*100

def lf_statics():
    """Statics constant Z -> constant kVA: extra current at the 0.4 kV buses and first-order voltage change (points)."""
    RT=.38413/math.sqrt(101); TR30=Z(RT,RT*10); R4=.0096/math.sqrt(26); TR04=Z(R4,R4*5)
    path=((Z(.247,.125)+Z(.00741,.00375))*K30+TR30+Z(.00192,.001395)+Z(.0171,.00535))*K04+TR04+Z(.0003315,.0004)
    dI=lambda P,pf,v:P/(math.sqrt(3)*.4*pf)*(1/v-v)
    dV=lambda I,pf:-I*(path.real*pf+path.imag*math.sqrt(1-pf**2))/(.4*1000/math.sqrt(3))*100
    a=dI(400,.85,.94073); b=dI(150,.9,.95578)+dI(60,.9,.95621)
    return (a,dV(a,.85)),(b,dV(b,.9))

def lf_feeder(L_m,I=59.6,pf=.865):
    drop=lambda L: math.sqrt(3)*I*(L/1000)*(.247*pf+.125*math.sqrt(1-pf**2))/30000*100
    return drop(1000)-drop(L_m)   # voltage change at 30 kV bus (points) against the 1000 m base

if __name__=='__main__':
    print('SC I"k (kA): base',{k:round(v,2) for k,v in sc().items()})
    for lab,kw in (('250 MVA',dict(SkQ=250)),('1500 MVA',dict(SkQ=1500)),('Vk 6',dict(Vk=6)),('Vk 10',dict(Vk=10)),('feeder 200 m',dict(L1=.2)),('feeder 5000 m',dict(L1=5))):
        print(lab,{k:round(v,2) for k,v in sc(**kw).items()})
    for lab,sk in (('base 500',500),('250',250),('1500',1500)):
        m,b,l=start(SkQ=sk); print('NAG_001 start',lab,'motor %.1f  5.5 kV A %.1f  0.4 kV A %.1f'%(m,b,l))
    for vk in (6,10): print('Vk',vk,'5.5 kV A %+.2f  5.5 kV B %+.2f'%(lf_vk(vk,325.3,2.665,1.427),lf_vk(vk,69.0,.562,.335)))
    (ia,da),(ib,db)=lf_statics(); print('statics const kVA: bus A +%.1f A -> %+.2f pt ; bus B +%.1f A -> %+.2f pt'%(ia,da,ib,db))
    for L in (200,5000): print('feeder A',L,'m: 30 kV bus A %+.2f pt'%lf_feeder(L), '; feeder B %+.2f pt'%lf_feeder(L,I=12.7,pf=.86))
