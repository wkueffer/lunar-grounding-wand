import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import json,hashlib,datetime,re
from pathlib import Path
S=Path(ROOT_+'/package-src'); P=S/'pkg'
c=json.load(open(S/'reg/counts.json')); soft=0
day=datetime.date.fromisoformat(re.search(r'^## (\d{4}-\d\d-\d\d)',Path(ROOT_+'/CHANGELOG.md').read_text(),re.M)[1])
if (S/'pkgsrc/README.md').exists():   # the review copy, kept on the owner's computer
    f=json.load(open(S/'reg/find.json')); t=(S/'pkgsrc/README.md').read_text()
    soft=c['status']['not shown']+c['status']['assumption stated as such']
    for a,b in (('@DATE@',f'{day:%B} {day.day}, {day.year}'),('@ROWS@',str(c['rows'])),('@FIND@',str(f['n'])),('@SOFT@',str(soft))): assert a in t,a; t=t.replace(a,b)
    assert '@' not in t; (P/'README.md').write_text(t)
L=[f"{hashlib.sha256(x.read_bytes()).hexdigest()}  {x.relative_to(P)}" for x in sorted(P.rglob('*')) if x.is_file() and x.name!='checksums.txt']
(P/'checksums.txt').write_text('\n'.join(L)+'\n'); print('stamped',len(L),'soft',soft)
