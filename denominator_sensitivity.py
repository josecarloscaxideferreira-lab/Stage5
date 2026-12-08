# POST HOC DIAGNOSTIC, NOT PART OF THE FROZEN VERDICT.
# Compares observed and predicted quantities under two consistent normalisations:
#   (li)  denominator li(10x) - li(x) for both observed numerator and prediction (matches the frozen prediction normalisation);
#   (cnt) denominator pi(10x) - pi(x) (actual prime count) for both observed numerator and prediction.
import numpy as np, json, math, os, sys, warnings
warnings.filterwarnings('ignore')
from scipy.integrate import quad
from scipy.special import expi
from scipy.stats import spearmanr
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
sys.path.insert(0,'reproduce')
from stage5_code import dl3,dl5,dl7,dl11
P_all=np.load('data/primes_1p8e8.npy').astype(np.int64)
P=P_all[(P_all<=10**8)&(P_all%3!=0)&(P_all%5!=0)&(P_all%7!=0)&(P_all%11!=0)]
xs=np.logspace(5,7,600); ys=10*xs; L=math.log(10)
den_li=expi(np.log(ys))-expi(np.log(xs))
nx,ny=np.searchsorted(P,xs,side='right'),np.searchsorted(P,ys,side='right')
cnt=(ny-nx).astype(float)
nxsq,nysq=np.searchsorted(P,np.sqrt(xs),side='right'),np.searchsorted(P,np.sqrt(ys),side='right')
nxcu,nycu=np.searchsorted(P,xs**(1/3),side='right'),np.searchsorted(P,ys**(1/3),side='right')
A=ys/np.log(ys)**2+xs/np.log(xs)**2; B=2*np.sqrt(10)*xs/(np.log(ys)*np.log(xs))
def li_asym(w):
    term=np.ones_like(w); s=np.ones_like(w); best=np.full(w.shape,np.inf,dtype=complex)
    for k in range(1,25):
        term=term*k/w; m=np.abs(term)<np.abs(best)
        s=np.where(m,s+term,s); best=np.where(m,term,best)
    return np.exp(w)/w*s
def tail_int(d,lo,hi=2000.0):
    dens=lambda g:(1/(2*np.pi))*np.log(d*g/(2*np.pi))
    edges=np.linspace(lo,hi,400); I0=I1=0.0
    for a,b in zip(edges[:-1],edges[1:]):
        I0+=quad(lambda g: dens(g)/(0.25+g*g),a,b,limit=200)[0]
        I1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),a,b,limit=200)[0]
    I0+=quad(lambda g: dens(g)/(0.25+g*g),hi,np.inf,limit=200)[0]
    I1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),hi,np.inf,limit=200)[0]
    return I0,I1
sample=json.load(open('frozen/sample_5.json'))
out={}
for sid in range(1,21):
    j3,k5,l7,e11=sample[str(sid)]
    phase=j3*dl3[P%3]/2+k5*dl5[P%5]/4+l7*dl7[P%7]/6+e11*dl11[P%11]/10
    chi=np.exp(2j*np.pi*phase); c1=np.cumsum(chi); c2=np.cumsum(chi**2); c3=np.cumsum(chi**3)
    Sp=lambda n,nsq,ncu: c1[n-1]+0.5*c2[nsq-1]+(1/3)*c3[ncu-1]
    num=np.abs(Sp(ny,nysq,nycu)-Sp(nx,nxsq,nxcu))**2*np.log(xs)
    O_cnt=float(np.mean(num/cnt)); O_li=float(np.mean(num/den_li))
    z=json.load(open(f'zeros5/char_{sid:02d}.json')); d=z['chi']['d']
    gam=np.concatenate([np.array(z['chi']['zeros']),-np.array(z['conj']['zeros'])]); rho=0.5+1j*gam
    Delta=li_asym(rho[None,:]*np.log(ys)[:,None])-li_asym(rho[None,:]*np.log(xs)[:,None])
    row={'id':sid,'d':d,'O_cnt':O_cnt,'O_li':O_li}
    for H in (100,150):
        m=np.abs(gam)<=H; D=np.abs(Delta[:,m].sum(1))**2*np.log(xs)
        I0,I1=tail_int(d,H); T_li=2*(A*I0-B*I1)*np.log(xs)/den_li; T_cnt=2*(A*I0-B*I1)*np.log(xs)/cnt
        row[f'P_li{H}']=float(np.mean(D/den_li+T_li)); row[f'P_cnt{H}']=float(np.mean(D/cnt+T_cnt))
    out[sid]=row
    print(f"id {sid:2d} d={d:4d}  R_li={O_li/row['P_li150']:.4f}  R_cnt={O_cnt/row['P_cnt150']:.4f}", flush=True)
json.dump(out,open('outputs/diag_denominator.json','w'),indent=1)
def summarise(tag,Okey,Pkey100,Pkey150):
    R150=np.array([out[i][Okey]/out[i][Pkey150] for i in range(1,21)])
    R100={i:out[i][Okey]/out[i][Pkey100] for i in range(1,21)}
    s1=bool(np.all((R150>=0.95)&(R150<=1.05))); s2=max(abs(R150[i-1]-R100[i]) for i in [1,7,11,15,19])<0.02
    agree=sum(np.sign(out[b][Pkey150]-out[a][Pkey150])==np.sign(out[b][Okey]-out[a][Okey]) for a,b in [(2*k-1,2*k) for k in range(1,11)])
    rho,_=spearmanr([out[i]['P_li150'] and 0 for i in range(1,21)],[0]*20) if False else (None,None)
    print(f"{tag}: S1 {'PASS' if s1 else 'FAIL'} (range {R150.min():.4f}-{R150.max():.4f}); S2 {'PASS' if s2 else 'FAIL'}; S3 {agree}/10")
    return dict(S1=s1,S2=s2,S3_agree=int(agree),R_min=float(R150.min()),R_max=float(R150.max()))
res={'li_consistent':summarise('li-consistent (prediction li, observed li)','O_li','P_li100','P_li150'),
     'cnt_consistent':summarise('count-consistent (prediction count, observed count)','O_cnt','P_cnt100','P_cnt150')}
json.dump(res,open('outputs/diag_denominator_summary.json','w'),indent=1)
