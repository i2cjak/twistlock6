"""SolidCraft inspection sections and exploded view. Reference poses only."""
from pathlib import Path
import json,subprocess as sp
root=Path(__file__).resolve().parents[2]
mech=root/'mech'
out=root/'extra/revD/views'
names=json.loads((root/'mfg/revD/clearance.json').read_text())[6]['bounds']
ops=[]
def move(group,label,x=0,z=0):
    ops.append(dict(command='solid.move',params=dict(bodies=[n for n in names if n.startswith(group)],name=label,translate=[x,0,z])))
move(('Coupon','Land '),'Target',z=-16)
move('Nose','Guide block',z=-6)
move(('Lead','Follower'),'As supplied pins',z=-11)
move('Drawbar','Spindle',x=-13,z=-6)
move('Gate','Travel stops',x=5)
move('Button','Cam button',z=13)
move('Spring','Spring',z=7)
move(('Adapter','Socket','Contact ','Anchor ','Tail '),'Carrier',z=2.3)
ops.append(dict(command='inspect.interference',params=dict(budget_s=30)))
m=sp.check_output(['solidcraft-cli','run','-','--in',mech/'d_assembly.sc','--save',mech/'d_exploded.sc','--out',mech/'d_exploded.step','--results'],input=json.dumps(dict(commands=ops)),text=True)
assert json.loads(m)[-1]['count']==0
for n,part,s in [('y0','assembly','y=0,flip'),('keys','assembly','y=1.12,flip'),('rest','bond_setup','y=1.12,flip'),('free','entry','y=0,flip')]:
    sp.run(['solidcraft-cli','snapshot',mech/f'd_{part}.sc','--view','front','--section',s,'--no-axes','--no-grid','--width','2400','--height','1920','--out',out/f'{n}.png'],check=True)
