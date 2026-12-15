"""Derive a mutually exclusive mechanical-profile coupon CAM set from the KiCad Excellon route."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import re
root=Path(__file__).resolve().parents[2]/'mfg/revD/tl6d_coupon'
src=root/'plots'
drl=next(src.glob('*NPTH.drl'))
edge=next(src.glob('*.gm1'))
e=edge.read_text()
d=drl.read_text()
assert '%FSLAX46Y46*%' in e and '%MOMM*%' in e and e.count('M02*')==1
assert d.count('M15')==1 and d.count('T3C1.400')==1 and 'METRIC' in d
a=re.search(r'\nT3\nG00X([\d.]+)Y([-\d.]+)\nM15\nG01X([\d.]+)Y([-\d.]+)\nM16\nG05\nM30',d)
x,y0,x1,y1=[round(float(t)*1e6) for t in a.groups()]
r=700000
assert x==x1 and y0-y1==2*r
assert (x,y0,y1)==(100000000,-99300000,-100700000)
d=d[:a.start()]+'\nM30\n'
d=d.replace('; #@! TA.AperFunction,NonPlated,NPTH,ComponentDrill\nT3C1.400\n','')
e=e.replace('M02*',f"""G04 TL6 D alternate profile - unplated capsule, no duplicate Excellon route*
G75*
G01*
X{x-r}Y{y0}D02*
G02*
X{x+r}Y{y0}I{r}J0D01*
G01*
X{x+r}Y{y1}D01*
G02*
X{x-r}Y{y1}I{-r}J0D01*
G01*
X{x-r}Y{y0}D01*
M02*""")
assert 'T3' not in d and 'M15' not in d and e.count('G02*')==2
with ZipFile(root/'alternate-GM1-only.zip','w',ZIP_DEFLATED) as z:
    for f in sorted(src.iterdir()):
        if f==edge: z.writestr(f.name,e)
        elif f==drl: z.writestr(f.name,d)
        else: z.write(f,f.name)
