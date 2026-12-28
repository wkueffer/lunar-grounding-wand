"""Builds the review package in scratchpad/pkg from the live sources. Run after build.sh."""
import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import shutil, subprocess, zipfile, hashlib, json, sys
from pathlib import Path
S=Path(ROOT_+'/package-src'); R=Path(ROOT_); E=R/'entry-src/entry'; P=S/'pkg'; SRC=S/'pkgsrc'
if P.exists(): shutil.rmtree(P)
sub=P/'submission'; sup=P/'supplement'; rev=P/'review'
for d in (sub,sup,rev): d.mkdir(parents=True)
UP=[('concept.pdf','01-concept.pdf'),('ENTRY-wand-in-cup.step','03-cad-model.step'),('drawings.pdf','04-drawings.pdf'),('bill-of-materials.xlsx','05-bill-of-materials.xlsx'),('conops.pdf','06-concept-of-operations.pdf'),('physical.pdf','07-physical-properties.pdf'),('electrical.pdf','08-electrical-analysis.pdf'),('electrical-data.xlsx','09-electrical-data.xlsx'),('risk.pdf','10-risk-overview.pdf'),('risk-matrix.xlsx','11-risk-matrix.xlsx'),('form.md','form-text.md')]
for a,b in UP: shutil.copy2(E/a,sub/b)
shutil.copytree(S/'code',sup/'code',ignore=shutil.ignore_patterns('__pycache__','*.npz','first-jolt-*-rerun','.DS_Store','tmp'))
shutil.move(sup/'code/results',sup/'results') if False else None
shutil.copy2(R/'cad/out/test-log.xlsx',sup/'bench-test-log.xlsx')
for f in sorted(SRC.glob('supplement/*')): shutil.copy2(f,sup/f.name)
for f in sorted(SRC.glob('review/*')): shutil.copy2(f,rev/f.name)
z=sub/'02-supplement.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as o:
    for f in sorted(sup.rglob('*')):
        if f.is_file(): o.write(f,'supplement/'+str(f.relative_to(sup)))
for f in sorted(P.rglob('*')):
    if f.is_file() and 'code' not in f.parts: print(f.stat().st_size,f.relative_to(P))
if (R/'submission').exists(): shutil.rmtree(R/'submission')
shutil.copytree(sub,R/'submission')   # the public copy of the current entry
print('files',sum(f.is_file() for f in P.rglob('*')),'MB',round(sum(f.stat().st_size for f in P.rglob('*') if f.is_file())/1e6,1))
