import numpy as np, json, sys, time
from zerofind import primitive_vals, zeros_upto
FROZEN=[(1,(0,3,0),5),(2,(0,2,0),5),(3,(0,0,3),7),(4,(0,0,2),7),(5,(2,0,0),9),(6,(1,0,0),9),
        (7,(3,2,0),15),(8,(3,1,0),15),(9,(3,0,5),21),(10,(3,0,4),21),(11,(0,3,1),35),(12,(0,2,3),35),
        (13,(5,3,0),45),(14,(4,1,0),45),(15,(5,0,3),63),(16,(5,0,2),63),(17,(3,1,4),105),(18,(3,2,4),105),
        (19,(1,2,1),315),(20,(5,3,5),315)]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for sid,(j,k,l),cond in FROZEN:
    if not (lo<=sid<=hi): continue
    t0=time.time()
    out={}
    for tag,(jj,kk,ll) in (("chi",(j,k,l)),("conj",((-j)%6,(-k)%4,(-l)%6))):
        if tag=="conj" and (jj,kk,ll)==(j,k,l):
            out["conj"]=out["chi"]; continue
        d,vals,par=primitive_vals(jj,kk,ll)
        z=zeros_upto(d,vals,par,100)
        T=100.0
        N_rvm=T/(2*np.pi)*(np.log(d*T/(2*np.pi))-1)
        out[tag]={"d":d,"parity":par,"zeros":z.tolist(),"count_100":int(len(z)),"rvm_100":round(float(N_rvm),2)}
    out["id"]=sid; out["mod630"]=[j,k,l]; out["conductor"]=cond
    json.dump(out,open(f"zeros20/char_{sid:02d}.json","w"))
    print(f"id {sid:2d} (j,k,l)=({j},{k},{l}) d={cond}: chi zeros<=100 = {out['chi']['count_100']} (RvM {out['chi']['rvm_100']}), conj = {out['conj']['count_100']} (RvM {out['conj']['rvm_100']}), {round(time.time()-t0,1)} s", flush=True)
