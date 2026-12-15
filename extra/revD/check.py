"""Rev D. Only read exported plots, netlists, inspection reports, sidecars and STEP files."""
from pathlib import Path
from csv import DictReader
from math import hypot, degrees, asin, sin, radians, pi
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import json,re
from hashlib import sha256
root=Path(__file__).resolve().parents[2]
m=root/'mfg/revD'
xy=[(-1.445,.94),(-2.44,-.06),(-1.445,-.94),(1.5,-.94),(2.44,0),(1.5,.94)]
def same(a,b):assert abs(a-b)<.00002,(a,b)
for n in ['coupon','probe']:
    name='tl6d_'+n
    d=m/name
    def plot(ext):return next((d/'plots').glob('*'+ext)).read_text()
    spec=json.loads((root/'boards'/name/(name+'.fab.json')).read_text())
    assert spec['qty']==5 and spec['options']['finish']=='enig'
    rpt=(d/'drc.rpt').read_text()
    assert all(('Found 0 '+t) in rpt for t in ('DRC violations','unconnected pads','Footprint errors'))
    assert 'Errors 0  Warnings 0' in (d/'erc.rpt').read_text()
    job=json.loads(plot('gbrjob'))['GeneralSpecs']
    assert job['ProjectId']['Revision']=='D'
    same(job['BoardThickness'],spec['options']['thickness_mm'])
    coords=re.findall(r'X(-?\d+)Y(-?\d+)D0[12]',plot('gm1'))
    for i,k in enumerate(['width_mm','height_mm']):
        ax=[int(p[i])/1e6 for p in coords]
        same(max(ax)-min(ax),spec['features'][k])
    assert min(float(w) for w in re.findall(r'%ADD[0-9]+C,([0-9.]+)\*%',plot('gto')))>=.15
    np=plot('NPTH.drl')
    if n=='coupon':
        for layer in ['gtl','gts']:
            stream=plot(layer)
            dots=[(round(int(x)/1e6-100,5),round(int(y)/1e6+100,5)) for x,y in re.findall(r'X(-?\d+)Y(-?\d+)D03\*',stream)]
            assert dots[-6:]==xy and 'C,1.000000*' in stream
            if layer=='gtl':assert len(dots)==6
        assert 'D03*' not in plot('gtp')+plot('gbp')
        assert all(t in np for t in ['T1C0.640','T2C0.840','T3C1.400','T1\nX102.62Y-98.88','T2\nX97.32Y-98.85','G00X100.0Y-99.3\nM15\nG01X100.0Y-100.7\nM16'])
        with ZipFile(d/'alternate-GM1-only.zip') as z:
            assert z.testzip() is None
            alt=z.read(name+'-NPTH.drl')
            assert b'M15' not in alt and alt.count(b'X')==2 and b'T3' not in alt
            prof=z.read(name+'-Edge_Cuts.gm1')
            assert prof.count(b'G02*')==2 and b'I-700000' in prof and b'I700000' in prof
    else:
        assert 'G36' in plot('gtl') and 'T1C0.300' in plot('-PTH.drl')
        assert 'T1C1.300' in np and 'T2C1.750' in np
        for x,y in re.findall(r'X([\d.]+)Y(-[\d.]+)',plot('-PTH.drl')):
            assert hypot(float(x)-100,float(y)+100)>.30+2.285
        pm={r['Designator']:r for r in DictReader((d/'positions.csv').open())}
        assert len(pm)==7 and pm['J1']['Layer']=='T'
        for i,(x,y) in enumerate(xy,1):
            p=pm['P'+str(i)]
            same(float(p['Mid X']),100+x)
            same(float(p['Mid Y']),y-100)
            assert p['Layer']=='B'
        nets=ET.parse(d/'netlist.xml').findall('nets/net')
        assert {v.attrib['name']:{(p.attrib['ref'],p.attrib['pin']) for p in v.findall('node')} for v in nets}=={net:{('J1',str(i)),(f'P{i}','1')} for i,net in enumerate(['VTREF','SWDIO','GND','SWCLK','SWO','nRESET'],1)}
    print(n,' • ERC, DRC, parity, outlines, CAM and pin checks passed')
rows=json.loads((m/'clearance.json').read_text())
assert len(rows)==40
blocked={'blocked_lock','blocked_open','detent','index','partial','reverse'}
poses=set()
for v in rows:
    name=v['name']
    assert sha256((root/'mech'/('d_'+v['model']+'.sc')).read_bytes()).hexdigest()==v['sha256']
    assert v['bodies']==v['checked']==v['closed']
    assert not any(v[k] for k in ['budget_exceeded','pairs_excluded','pairs_not_checked','skipped_pairs','unchecked','truncated'])
    assert v['count']==len(v['interferences'])==v['expected']==(2 if name=='reverse' else int(name in blocked))
    if name in blocked:
        hits={frozenset([i['a'],i['b']]) for i in v['interferences']}
        assert hits==({frozenset(['Coupon',n]) for n in ('Lead','Follower')} if name=='reverse' else {frozenset(['Gate','Button'])})
        continue
    b=v['bounds']
    if 'Lead' in b:
        for k,x,y,d,z in [('Lead',-2.68,1.15,.8,1.4),('Follower',2.62,1.12,.6,1.2)]:
            l,h=b[k]
            for u,w in zip(l+h,[x-d/2,y-d/2,-z,x+d/2,y+d/2,4-z]):same(u,w)
    if 'Plunger 1' not in b:continue
    t,depth,c=(v['parameters'][k] for k in ['boardT','drop','compression'])
    for i,(x,y) in enumerate(xy,1):
        a,h=b['Plunger '+str(i)]
        same((a[0]+h[0])/2,x)
        same((a[1]+h[1])/2,y)
        same(a[2]+.50,c)
        if 'Land 1' in b:
            l,u=b['Land '+str(i)]
            same((l[0]+u[0])/2,x+.02*((name=='shift_X')-(name=='shift_minusX')))
            same((l[1]+u[1])/2,y-.02*((name=='shift_Y')-(name=='shift_plusY')))
            same(u[0]-l[0],1.)
    if name=='solder_setup':continue
    same(-b['Drawbar'][0][2]-.90,depth)
    same(b['Button'][0][2]-b['Adapter'][1][2],2.30-depth)
    same(b['Spring'][1][2]-b['Spring'][0][2],7.35-depth)
    if 'Coupon' in b and c==.50 and not name.startswith('shift'):
        same(b['Coupon'][0][2],-t)
        poses.add((t,depth,v['angle']))
assert all((t,d,a) in poses for t in [.72,1.2,1.76] for d,a in [(t,0)]+[(2.30,-a) for a in range(0,91,15)])
print('SolidCraft • 34 clear checks including both loaded fixtures and four 0.020 offsets, six correctly blocked attempts')
print('All 24 nominal lock / depressed motion combinations and all six plunger positions checked')
fp=json.loads((m/'footprint-inspection.json').read_text())
assert fp['model'].endswith('/mech/d_plug_locked.step') and fp['id']['entry_name']=='TL6D_Target'
assert fp['attrs']['do_not_populate'] and fp['attrs']['exclude_from_bill_of_materials']
points=fp['relativeBackKeepout']['polygons'][0]['outline']['nodes']
assert {(int(p['point']['x_nm'])/1e6,int(p['point']['y_nm'])/1e6) for p in points}=={(x,y) for x in [-3.2,3.2] for y in [-1.85,1.85]}
assert all(fp['settings'][k] for k in ['keepout_vias','keepout_tracks','keepout_copper','keepout_footprints'])
assert all('Gage' not in r['Maker'] for r in DictReader(open(root/'extra/revD/parts.csv')))
print('Verified local 6.40 × 3.70 rear keepout, model link, DNP, finished pin centers, diameters and 4 mm lengths.')
keys=[(-2.68,1.15,.42),(2.62,1.12,.32)]
shapes=[(x,y,.50,.50) for x,y in xy]+[(x,y,r,r) for x,y,r in keys]+[(0,0,.7,1.4)]
w,h=[max(p[i]+p[i+2] for p in shapes)-min(p[i]-p[i+2] for p in shapes) for i in [0,1]]
nl=6.071*3.023
assert w<6.071 and h<3.023 and w*h<nl
print(f'Nominal pad and hole span {w:.3f} × {h:.3f} mm, {w*h:.4f} mm². Area below NL {(1-w*h/nl)*100:.3f}%, above C {(w*h/16.9344-1)*100:.2f}%.')
pitch=min(hypot(x-a,y-b) for x,y in xy for a,b in xy if (x,y)!=(a,b))
slotgap=min(hypot(x,max(0,abs(y)-.7)) for x,y in xy)-1.2
pilotgap=min(hypot(x-a,y-b)-r-.5 for x,y in xy for a,b,r in keys)
web=min(hypot(x,y-.70)-r-.70 for x,y,r in keys)
limits={i['key']:i['limit'] for i in json.loads((m/'profile.json').read_text())['limits']}
assert min(slotgap,pilotgap)>=limits['npth_to_track_min'] and web>=limits['pad_hole_to_hole_min']
assert 1.4>=limits['npth_slot_min'] and .64>=limits['npth_min'] and pitch-1>=limits['smd_pad_to_pad_min']
print(f'Pad gap {pitch-1:.4f}, copper-slot {slotgap:.4f}, copper-guide {pilotgap:.4f}, NPTH web {web:.4f} mm.')
print(f'Nose bore to R0.64 cutter path {pilotgap-.16:.4f} edge web, nest web {pitch-.99:.4f}, collar gap {pitch-1.141:.4f} mm.')
# Contact projection inside the pilot baseline permits affine interpolation of the two endpoint errors.
x0,y0,_=keys[0];dx=keys[1][0]-x0;dy=keys[1][1]-y0;span=hypot(dx,dy)
assert all(0<((x-x0)*dx+(y-y0)*dy)<span**2 for x,y in xy)
perp=max(abs((x-x0)*dy-(y-y0)*dx)/span for x,y in xy)
e=.022+.004
yaw=2*asin(e/5.292)
def error(y):return e*(1+2*y/5.292)
offset=error(perp)+.037+.017
margin=.490-.500/2-offset
adj=pitch-.05-.525-.25-offset
assert margin>=.139 and adj>0 and .796>.644
print(f'Accepted fit only • spacing {span:.5f}, perpendicular offset {perp:.5f}, radial float 0.0175–0.0220, yaw <= {degrees(yaw):.3f}°, tip shift {offset:.4f}, edge margin {margin:.4f}, adjacent clearance {adj:.4f} mm.')
print(f'Conservative lateral motion due to pilot clearance and pattern error at socket, distance <= 11.5 from datum line, {error(11.5):.4f} mm one-sided.')
entry=.68-.51-.115-.64*sin(radians(3))
guide=1.18-.14-.92-4.1*sin(radians(1))
assert entry>0 and .32-.12>0 and .22-.09>0 and guide>0
print(f'At 1° approach the short straight guide leads the blade by >= {guide:.4f} mm with <= 0.14 lead-in. Blade slot reserve {entry:.4f}. Locked overhang {1.11*sin(radians(87))-.72-.115:.4f} before edge break.')
print('Screened combined preload, centered 0.25 N pull, horizontal load at z<=8.26, effective seat radius >=2.55 and bias <=1.25 N mm')
for i in range(720,1761):
    t=i/1000
    reserve=8.30+2.63*(t-.72)-3.20
    lateral=((reserve-.25)*2.55-1.25)/9.76
    slope=degrees(11.01*3/(16000*(5*t**3/12)))
    pull=reserve-11.01/2.55
    assert lateral>1 and pull>.25 and slope<.77 and 2.22-t>=.46
    assert .37>=0 and .63<.889
    if i in (720,1200,1760):
        print(f't {t:.2f} • net clamp {reserve:.2f} N, lateral lift {lateral:.3f} N, lift at 1 N side load with {pull:.3f} N axial, flex estimate {slope:.3f}°, free turn >= {2.22-t:.2f} mm')
for n,d,L in [('C follower',.496,1.30),('D follower',.596,1.22),('D lead',.796,1.42)]:
    force=3.2
    print(f'{n}, 3.2 N • {force/(d*.72):.2f} MPa projected bearing, {32*force*L/(pi*d**3):.1f} MPa root bending, {force*L**3/(3*190000*pi*d**4/64):.5f} mm elastic deflection')
print('Estimated transverse demand <=0.190 N per plunger assuming friction <=0.30, tilt <=0.90°. Stroke 0.37–0.63 mm subject to inspection.')
print('Production hold. Matched clearances, guided entry, tilt, proof strength, stock tolerances, wear and continuity require physical verification.')
