"""Read-only exact SolidCraft shape inspections. Run in the project after exporting."""
from pathlib import Path
import subprocess as sp,json,sys
from hashlib import sha256
from math import isclose
root=Path(__file__).resolve().parents[2]
out=root/'mfg/revD/clearance.json'
rows=[]
def case(name,model,t=1.2,d=1.2,a=0,c=.50,shift=None,reverse=False,expect=0):
    moves=[]
    def move(b,angle,delta):
        moves.append(dict(command='solid.move',params=dict(bodies=b,angle=angle,axis=[0,0,1],origin=[0,0,0],translate=delta,name='Inspection pose')))
    if model=='assembly' and a: move(['Drawbar','Button'],a,[0,0,0])
    if shift or reverse:move(['Coupon']+['Land '+str(i) for i in range(1,7)],180 if reverse else 0,shift or [0,0,0])
    params=dict(boardT=t,drop=d,compression=c)
    args=['solidcraft-cli','run','-','--in',root/'mech'/f'd_{model}.sc','--results']
    for k,v in params.items():args+=['--param',f'{k}={v}']
    req=moves+[dict(command='inspect.interference',params=dict(budget_s=30)),dict(command='inspect.measure',params={})]
    res=json.loads(sp.check_output(args,input=json.dumps(dict(commands=req)),text=True))
    hits,m=res[-2:]
    hits.pop('slowest',None)
    bodies=m['bodies']
    bounds={b['name']:[[round(x,7) for x in b['bbox'][k]] for k in ['min','max']] for b in bodies}
    rows.append(dict(name=name,model=model,sha256=sha256((root/'mech'/f'd_{model}.sc').read_bytes()).hexdigest(),angle=a,expected=expect,parameters=params,closed=sum(b['closed'] for b in bodies),bodies=len(bodies),**hits,bounds=bounds))
    print(name,len(bodies),hits['count'],[(p['a'],p['b']) for p in hits['interferences']],flush=True)
for n,a,c in [('coupon',0,.5),('plug_locked',0,.5),('entry',-90,0),('ready',-90,.50),('solder_setup',0,0),('bond_setup',-90,0)]:
    case(n,n,d=1.2 if n in ['coupon','plug_locked'] else 0,a=a,c=c)
for t in [.72,1.20,1.76]:
    for d,a in [(t,0)]+[(2.30,-x) for x in range(0,91,15)]:
        case(f't{t}d{d}a{a}','assembly',t,d,a)
for k,delta in [('X',[.02,0,0]),('Y',[0,-.02,0]),('minusX',[-.02,0,0]),('plusY',[0,.02,0])]:
    case('shift_'+k,'assembly',.72,.72,shift=delta)
case('reverse','entry',d=0,a=-90,c=0,reverse=True,expect=2)
for k,d,a in [('blocked_open',2.3,-93),('blocked_lock',2.3,3),('detent',1.76,-4),('index',0,-86),('partial',2,-45)]:
    case(k,'assembly',1.76,d,a,expect=1)
out.write_text('[\n'+',\n'.join(json.dumps(x,separators=(',',':')) for x in rows)+'\n]\n')
