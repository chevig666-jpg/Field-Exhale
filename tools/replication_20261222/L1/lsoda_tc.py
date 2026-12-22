"""IC-L. Frozen LSODA settings, tight coupling only. Requires the extracted IC1 kit.
The code never calls solve_k or rhs_full. No spectra or projection.
"""
import argparse,sys,os,time,math,hashlib,json,tempfile
from pathlib import Path
from itertools import combinations
from datetime import datetime,timezone

import numpy as np
from scipy.integrate import solve_ivp
import scipy

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
TREE=ROOT if (ROOT/'Linux').is_dir() else Path.cwd()
sys.path.insert(0,str(TREE/'Linux/Расчётные-машины/Независимый-эталон-C'))
import c_linear_sync as orig
import c_validate as gate
from c_initial_check import verify_files,sha,measure,compare,encode
from c_constraint_transport import budget

LEVELS={'std':(1e-10,1e-14),'tight':(1e-11,1e-15),'extra':(1e-12,1e-16)}
DATES={'a7':1e-7,'a6':1e-6,'a5':1e-5}
T=orig.A_TC
TAU=1e-6
FILES={'third/ic1b.json':'06bfaa150b8e797bbc15fd4347c38dc1be61200b9c94b0bf5422a543900b8dd7',
       'B2b/b2b.json':'59f88f20a89e7d25921a26925681a97eea1f6aaab2c4d256f992be81dea9d2e4',
       'L1/harness.json':'caadbdc383c0d7432e2d1d9860970dad5ea445c8f55de9975543430e558eb1e7'}
LIMIT={'seed_share':1.,'variation_share':1.,'transport_share':1.,
       'constraint':TAU,'state':1e-5,'field':1e-3}
MARGIN=.1

def now():return datetime.now(timezone.utc).isoformat()
def must(condition,msg):
    if not condition:raise ValueError(msg)

def check():
    verify_files()
    must((orig.C_METHOD_TC,orig.C_RTOL,orig.C_ATOL)==('LSODA',*LEVELS['std']),'LSODA settings')
    for rel,key in FILES.items():must(sha(ROOT/rel)==key,'archive changed '+rel)
    h=json.loads((HERE/'harness.json').read_text())
    must(h['ok'] and h['summary']=='6/6' and len(h['checks'])==6,'harness')
    gate.background()

def grid(a,b):
    # Same eval_tc as the first stage of solve_k.
    N=np.unique(np.r_[orig.make_grid(a_start=a),b.N[b.rec_index],0.])
    t0,t1=math.log(a),math.log(T)
    return np.unique(np.concatenate(([t0],N[(N>t0)&(N<t1)],[t1])))

def evolve(level,seed,a,b,k,L,reference):
    y=np.asarray(seed['vec'][:-5],float)
    must(y.shape==(L.size,) and seed['a']==a,'wrong initial state')
    rtol,atol=LEVELS[level]
    times=grid(a,b)
    plan=budget(b,a,T)
    t0,t1=math.log(a),math.log(T)
    start=time.monotonic()
    sol=solve_ivp(orig.rhs_tc,(t0,t1),y,method=orig.C_METHOD_TC,
        rtol=rtol,atol=atol,t_eval=times,args=(k,b,L),dense_output=True)
    wall=time.monotonic()-start
    must(sol.success and sol.status==0 and np.array_equal(sol.t,times) and
         sol.y.shape==(L.size,len(times)) and np.isfinite(sol.y).all(),str(sol.message))
    # Dense output reconstructed at solver breakpoints. Use the true seed and
    # actual requested endpoint exactly, avoiding roundtrip exp(log(a)).
    nodes=sol.sol.ts
    must(nodes[0]==t0 and nodes[-1]==t1 and np.all(np.diff(nodes)>0),'solver nodes')
    H0=plan['first']['H_conf']
    path=[[t0,seed['lhs'],seed['norm'],1.,seed['lhs']]]
    end=measure(sol.y[:,-1],k,b,L,T)
    for t,interp in zip(nodes[1:-1],sol.sol.interpolants[:-1],strict=True):
        u=math.exp(t)
        z=measure(interp(t),k,b,L,u)
        G=(a/u)*(H0/float(b.Hc(math.log(u))))**2
        path.append([float(t),z['lhs'],z['norm'],G,z['lhs']/G])
    gain=plan['gain']
    path.append([t1,end['lhs'],end['norm'],gain,end['lhs']/gain])
    variation=math.fsum(abs(m[-1]-n[-1]) for m,n in zip(path,path[1:]))
    prior=plan['raw_sufficient']
    residual=path[-1][-1]-seed['lhs']
    return dict(level=level,steps=len(nodes)-1,outputs=len(times),nfev=sol.nfev,
        njev=sol.njev,nlu=sol.nlu,solver_seconds=wall,endpoint=end,trace=path,
        gain=gain,allowance=prior,B0=seed['lhs'],variation=variation,R_in=residual,
        same_start=compare(end,reference,L),seed_share=abs(seed['lhs'])/prior,
        variation_share=variation/prior,transport_share=abs(residual)/prior,
        peak=max(abs(u[1])/u[2] for u in path))

def one(row,control,dc,base,early):
    tag=dc+'/'+row['kind']+'/'+str(row['index'])
    must(tag=='/'.join((control['dc'],control['kind'],str(control['index']))),'wrong crossing')
    k=row['k'];L=orig.LayoutTC(row['lmax'])
    must(row['k_mpc']==control['k_mpc']==float(gate.grid(row['kind'])[row['index']]),'k')
    reference=control['tracks']['2']['endpoint']
    runs={};pairs={};limits={}
    for level in LEVELS:
        group={}
        for name,a in DATES.items():
            b=early if name=='a7' else base
            group[name]=evolve(level,row['starts'][name]['direct'],a,b,k,L,row['switches'][name])
        runs[level]=group
        states={name:r['endpoint'] for name,r in group.items()}
        states['from_5e8']=reference
        comp={a+'_'+d:compare(states[a],states[d],L) for a,d in combinations(states,2)}
        pairs[level]=comp
        tests={n:max(r[n] for r in group.values()) for n in ('seed_share','variation_share','transport_share')}
        tests['constraint']=max(r['endpoint']['ham'] for r in group.values())
        for n,key in [('state','d'),('field','field')]:
            tests[n]=max(t[key] for t in [*comp.values(),*(r['same_start'] for r in group.values())])
        limits[level]=tests
    changes={}
    for i,j in combinations(LEVELS,2):
        for name in DATES:
            left,right=runs[i][name]['endpoint'],runs[j][name]['endpoint']
            val=compare(left,right,L)
            val['share']=abs(left['lhs']-right['lhs'])/(TAU/2)
            changes[i+'_'+j+'_'+name]=val
    return dict(id=tag,k_mpc=row['k_mpc'],lmax=L.lmax,runs=runs,pairs=pairs,tests=limits,changes=changes)

def summarize(rows):
    if len(rows)!=54:raise ValueError('incomplete sample')
    result={}
    for level in LEVELS:
        lines=[(r['id']+'/'+name,t) for r in rows for name,t in r['runs'][level].items()]
        must(len(lines)==162 and len({l for l,_ in lines})==162,'sample count')
        summary={}
        for test,limit in LIMIT.items():
            scores=[(r['tests'][level][test],r['id']) for r in rows]
            worst=max(scores)
            summary[test]=dict(maximum=worst[0],worst=worst[1],
                over_waves=sum(x>limit for x,_ in scores),limit=limit)
        cost={field:sum(r[field] for _,r in lines)
              for field in ('nfev','nlu','njev','steps','solver_seconds')}
        cost['traces_nlu_positive']=sum(r['nlu']>0 for _,r in lines)
        cost['over_V']=sum(r['variation_share']>1 for _,r in lines)
        cost['over_R']=sum(r['transport_share']>1 for _,r in lines)
        cost['over_h']=sum(r['endpoint']['ham']>TAU for _,r in lines)
        result[level]=dict(metrics=summary,totals=cost,passed=all(t['over_waves']==0 for t in summary.values()))
    deltas={}
    for i,j in combinations(LEVELS,2):
        cases=[(w['id']+'/'+n,w['changes'][i+'_'+j+'_'+n]) for w in rows for n in DATES]
        scores={}
        for name,lim in [('share',MARGIN),('d',LIMIT['state']),('field',LIMIT['field'])]:
            high,value=max(cases,key=lambda p:p[1][name])
            scores[name]=dict(maximum=value[name],worst=high,over=sum(a[name]>lim for _,a in cases),limit=lim)
        deltas[i+'_'+j]=scores
    return result,deltas

def snapshot(path,header,rows):
    # Reuse the already validated strings for earlier rows.
    text=encode(header)[:-1]+',"rows":['+','.join(rows)+']}\n'
    with tempfile.NamedTemporaryFile('w',dir=path.parent,encoding='utf-8',delete=False) as out:
        out.write(text);out.flush();os.fsync(out.fileno())
    Path(out.name).replace(path)

def run(out,protocol):
    code=sha(Path(__file__))
    must(code in protocol.read_text(),'unregistered code')
    check()
    old=json.loads((ROOT/'third/ic1b.json').read_text())
    other=json.loads((ROOT/'B2b/b2b.json').read_text())
    must(old['status']==other['status']=='complete' and old['decision']==other['decision']=='PASS',
         'incomplete controls')
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as stream:stream.write('{"status":"partial"}\n')
    t0=time.monotonic()
    head=dict(status='partial',experiment='IC-L',code=code,protocol=sha(protocol),
        source=gate.fingerprint(),started=now(),expected=486,completed=0,expected_waves=54,
        levels=LEVELS,dates=DATES,tc=T,method=orig.C_METHOD_TC,files=FILES,limits=LIMIT,
        margin=MARGIN,numpy=np.__version__,scipy=scipy.__version__,
        trace=['ln_a','B','S','G','B_over_G'],affinity=sorted(os.sched_getaffinity(0)))
    rows=[];encoded=[]
    try:
        for dc in ('000','006'):
            base,early=gate.load_bg(dc),gate.load_bg(dc,True)
            ref=[q for q in other['rows'] if q['dc']==dc]
            grid=old['groups'][dc]['rows']
            must([(r['kind'],r['index']) for r in grid]==[(g,i) for g,q in gate.INDEX.items() for i in q],
                 'selection')
            for d,e in zip(grid,ref,strict=True):
                item=one(d,e,dc,base,early)
                encoded.append(encode(item));rows.append(item)
                head['completed']+=9
                snapshot(out,head,encoded)
                if len(rows)==1:
                    restored=json.loads(out.read_text())
                    must(restored['status']=='partial' and restored['completed']==9 and
                         len(restored['rows'])==1 and restored['rows'][0]['id']==item['id'],'first checkpoint')
                    print('first snapshot checked',flush=True)
                if len(rows)%9==0:print(item['id'],head['completed'],round(time.monotonic()-t0,2),flush=True)
        results,differences=summarize(rows)
        must(head['completed']==head['expected'] and sha(Path(__file__))==code,'changed execution')
        passes=all(t['passed'] for t in results.values()) and all(x['over']==0
             for compare_levels in differences.values() for x in compare_levels.values())
        head.update(ended=now(),seconds=time.monotonic()-t0,status='complete',summary=results,
                   differences=differences,decision='PASS' if passes else 'FAIL / STOP')
        snapshot(out,head,encoded)
        final=json.loads(out.read_text())
        must(len(final['rows'])==54 and final['summary']==results and
             final['differences']==differences and final['completed']==486,'final snapshot')
        print(head['decision'],head['completed'],sha(out),flush=True)
        return 0 if passes else 2
    except BaseException as ex:
        head.update(status='error',decision='STOP',ended=now(),reason=repr(ex))
        snapshot(out,head,encoded)
        raise
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--protocol',required=True,type=Path)
    args=p.parse_args()
    sys.exit(run(args.out,args.protocol))
