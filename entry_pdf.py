"""Entry documents: HTML to PDF with Chrome, then a check of the contest's PDF rules on the finished file. (2026-12-27)
Usage: entry_pdf.py DIR name[:maxpages] ...      reads DIR/name.html, writes DIR/name.pdf, prints one line per rule."""
import sys, os, re, subprocess, tempfile, collections
C=os.environ.get("CHROME","/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
def make(d,n):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([C,'--headless=new','--disable-gpu','--no-pdf-header-footer',f'--user-data-dir={t}','--virtual-time-budget=4000',f'--print-to-pdf={d}/{n}.pdf',f'file://{d}/{n}.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
def words(pdf):
    x=subprocess.run(['pdftotext','-bbox-layout',pdf,'-'],capture_output=True,text=True).stdout; page=0; L=[]
    for m in re.finditer(r'<page |<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>',x,re.S):
        if m.group(0).startswith('<page'): page+=1; continue
        w=[(float(a),float(b),re.sub(r'&\w+;','x',s)) for a,b,s in re.findall(r'<word xMin="([\d.]+)" yMin="[\d.]+" xMax="([\d.]+)" yMax="[\d.]+">(.*?)</word>',m.group(5))]
        L.append((page,*map(float,m.groups()[:4]),w))
    return page,L
def check(d,n,maxp):
    p=f'{d}/{n}.pdf'; pages,L=words(p); bad=[]; worst=0; info=subprocess.run(['pdfinfo',p],capture_output=True,text=True).stdout
    size=re.search(r'Page size:\s+(.*)',info).group(1)
    html=open(f'{d}/{n}.html').read(); dash=[c for c in ('\u2014','\u2013') if c in html]
    svg=re.findall(r'data-figtext="([^"]*)"',html)
    for q in L:
        w=q[5]; s=' '.join(a[2] for a in w); wid=(q[3]-q[1])/72; k=len(s)/wid if wid>0 else 0
        if len(s)>=25: worst=max(worst,k)
        if len(s)>=25 and k>15: bad.append((round(k,1),q[0],s[:70]))
    # 11 pt rule: Georgia and Arial line boxes; line height seen in the box tells the font size
    hs=collections.Counter(round(q[4]-q[2],1) for q in L if len(q[5])>4)
    by=collections.defaultdict(list)
    for q in L:
        if q[3]-q[1]>300: by[q[0]].append(q[2])
    tight=[]
    for pg,y in by.items():
        y=sorted(y); 
        for a,b in zip(y,y[1:]):
            if 2<b-a<11.95: tight.append((pg,round(b-a,2)))
    x=subprocess.run(['pdftohtml','-xml','-stdout','-i','-zoom','1',p],capture_output=True,text=True).stdout; sz=dict(re.findall(r'<fontspec id="(\d+)" size="([-\d.]+)"',x)); use=collections.Counter()
    for i,s in re.findall(r'<text [^>]*font="(\d+)">(.*?)</text>',x): use[float(sz.get(i,0))]+=len(re.sub('<.*?>','',s))
    f=subprocess.run(['pdffonts',p],capture_output=True,text=True).stdout.splitlines()[2:]
    print(f"{n}: {pages} pages (limit {maxp}) {'OK' if not maxp or pages<=maxp else 'TOO LONG'} | {size} | densest line {worst:.1f} characters per inch {'OK' if not bad else 'OVER: '+str(bad[:4])} | line spacing {'OK' if not tight else 'TIGHT '+str(tight[:4])} | point sizes (characters) {dict(use.most_common(5))} | fonts {sorted({x.split()[0].split('+')[-1] for x in f})} | dashes {dash or 'none'}")
    last=[q for q in L if q[0]==pages]; print(f"   last page filled to {max(q[4] for q in last)/72:.1f} in of 11")
if __name__=='__main__':
    d=os.path.abspath(sys.argv[1])
    for a in sys.argv[2:]:
        n,_,m=a.partition(':'); make(d,n); check(d,n,int(m or 0))
