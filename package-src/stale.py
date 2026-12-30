import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import re,glob,subprocess,sys,os,zipfile
P=sys.argv[1] if len(sys.argv)>1 else ROOT_+'/package-src/pkg'
import openpyxl
T={}
for r,_,fs in os.walk(P):
    for f in fs:
        p=os.path.join(r,f); k=p[len(P)+1:]
        if f.endswith('.pdf'): T[k]=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout
        elif f.endswith('.xlsx'):
            wb=openpyxl.load_workbook(p,data_only=False); T[k]='\n'.join(f'[{ws.title}!{c.coordinate}] {c.value}' for ws in wb for row in ws.iter_rows() for c in row if isinstance(c.value,str))
        elif f.endswith(('.md','.py','.sh','.txt','.csv')): T[k]=open(p,errors='replace').read()
pats={'old plasma or circuit text':r'95 to 4[15]0 ?V|19 s in wake|4 to 23 kV|[Nn]either circuit is designed|circuit (is )?not designed|Circuit not designed','old numbers':r'likely 27 s|27 s likely|38 to 46|1\.5 mA,? into the palm|0\.84 mA|0\.9 to 1\.5|0\.86 to 1\.5(?!, with| into)|0\.37 to 0\.8|5\.4 (over|if|mA)|11 to 18 times|0\.27 mA over|0\.46 mA|2\.5 and 2\.1|twelve (100|resistors)|40 mm long|(?<![\d.])4\.7 (mA|if)|1\.2 to 4\.9|0\.35 to 0\.75|0\.7 to 1\.3|8 to 15 times|7 to 8 mA|2\.8 to 4\.9|2\.1 to 4\.6|\b12 runs|[Tt]welve runs|up to 1\.3 mA|5\.4 percent|11 to 15 times|4\.6 or 14','900 mm wand':r'0\.29 mA|0\.15 to 0\.29|42 cm|\b420 (mm|inside|rim)|160 mm (tip|long)|51 to 82|33 to 39 s|\b900 (mm|overall|long)|ten resistors|1,400 to 3,500|1\.4 to 3\.5 A|[Cc]ount(s|ing)? (15|fifteen)|32 to 59|26 N releases|19 to 37 N|0\.8 m from|48 to 57 s|45 to 62 s|120 mm above|56 (parts|lines)|14\.82 kg|17\.79 kg|2\.2 \(1\.7|7\.8 \(7\.1|10 of 216|22 single|0\.41 to 0\.66|1\.7 to 2\.9','short runs':r'(?<![\d.])25 ns','old files':r'er20long|h50long|(?<![\w])long_\.','placeholders':r'\b(FOAM|WIDE3|WIDE17|SIDE) mA|\bSIDE\b|TODO|XXX','dashes':'[\u2013\u2014]','private':r'/Users/|/private/|walle3|zoom\.us|passcode|gmail','emoji':'[\U0001F300-\U0001FAFF]'}
# wording that is right as it stands: a comparison with an earlier size, or a saved table
OK=r'not 200|0\.28 and 0\.29 mA|[Tt]he earlier\s+900 mm|runs the\s+earlier 900|earlier 900 mm wand|8 steps \||10 ns average'
for n,p in pats.items():
    for k,t in sorted(T.items()):
        for m in re.finditer(p,t):
          if not re.search(OK,t[max(0,m.start()-160):m.end()+160]): print(n,'|',k,'|',t[max(0,m.start()-80):m.end()+60].replace('\n',' '))
for k,t in T.items():
    if k.startswith(('supplement','submission')):
        for m in re.finditer(r'\b[Jj]udge|review/|coach',t): print('tone |',k,'|',t[max(0,m.start()-60):m.end()+60].replace('\n',' '))
print(len(T),'files read')
