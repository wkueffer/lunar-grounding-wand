"""Recalculate every formula in the three workbooks with a tiny evaluator, check the cached values, then type in
good and bad readings and confirm PASS or FAIL. cache_values() is also used by partslist.py and testlog.py."""
import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import sys; sys.dont_write_bytecode=True
import re, os, zipfile, csv, glob, openpyxl
from xml.sax.saxutils import escape
from openpyxl.utils import range_boundaries, get_column_letter as L
T=re.compile(r"\s*('[^']+'!|[A-Za-z]+!)?(\$?[A-Z]{1,2}\$?\d+(?::\$?[A-Z]{1,2}\$?\d+)?)(?![A-Za-z(])|\s*(\d+\.?\d*(?:[eE][-+]?\d+)?)|\s*\"([^\"]*)\"|\s*([A-Z]+)\(|\s*(<=|>=|<>|[-+*/^=<>(),])")
class Err(Exception): pass
def rel(o,x,y):
    e=(x in (None,'') and y in (None,'')) or x==y
    if o in ('=','<>'): return e if o=='=' else not e
    x,y=(0 if v is None else v for v in (x,y))
    if isinstance(x,str)!=isinstance(y,str): x,y=isinstance(x,str),isinstance(y,str)   # Excel ranks any text above any number
    return {'<':x<y,'>':x>y,'<=':x<=y,'>=':x>=y}[o]
class Book:
    def __init__(s,p): s.wb=openpyxl.load_workbook(p)
    def get(s,sh,a):
        v=s.wb[sh][a.replace('$','')].value
        return s.calc(sh,v) if isinstance(v,str) and v.startswith('=') else v
    def rng(s,sh,r):
        a,b,c,d=range_boundaries(r.replace('$','')); return [s.get(sh,f'{L(x)}{y}') for y in range(b,d+1) for x in range(a,c+1)]
    def calc(s,sh,f):
        k=[];i=1
        while i<len(f):
            m=T.match(f,i); assert m,(f,i); k.append(m.groups()); i=m.end()
        p=[0]; num=lambda v:0 if v is None else v
        def peek(): return k[p[0]][5] if p[0]<len(k) else None
        def cmp_():
            a=add()
            while (o:=peek()) in ('=','<','>','<=','>=','<>'):
                p[0]+=1; b=add(); a=(lambda a=a,b=b,o=o:rel(o,a(),b()))
            return a
        def binop(nxt,ops):
            def g():
                a=nxt()
                while (o:=peek()) in ops:
                    p[0]+=1; b=nxt(); a=(lambda a=a,b=b,o=o:op(o,num(a()),num(b())))
                return a
            return g
        def op(o,x,y):
            if isinstance(x,str) or isinstance(y,str) or (o=='/' and y==0): raise Err(f)
            return {'+':x+y,'-':x-y,'*':x*y,'/':x/y if o=='/' else 0,'^':x**y if o=='^' else 0}[o]
        def atom():
            sheet,ref,n,st,fn,o=k[p[0]]; p[0]+=1
            if ref:
                q=sheet[:-1].strip("'") if sheet else sh; return (lambda:s.rng(q,ref)) if ':' in ref else (lambda:s.get(q,ref))
            if n: return lambda:float(n)
            if st is not None and not fn and not o: return lambda:st
            if fn:
                a=[]
                while peek()!=')':
                    a.append(cmp_()); 
                    if peek()==',': p[0]+=1
                p[0]+=1; fl=lambda:[x for g in a for x in (g() if isinstance(g(),list) else [g()]) if isinstance(x,(int,float))]
                return {'IF':lambda:a[1]() if a[0]() else a[2](),'OR':lambda:any(g() for g in a),'AND':lambda:all(g() for g in a),'ABS':lambda:abs(a[0]()),'MAX':lambda:max(fl()),'MIN':lambda:min(fl()),'SUM':lambda:sum(fl()),'COUNT':lambda:len(fl()),'COUNTA':lambda:sum(x not in (None,'') for x in a[0]()),'COUNTIF':lambda:sum(x==a[1]() for x in a[0]()),'N':lambda:a[0]() if isinstance(a[0](),(int,float)) else 0,'ROUND':lambda:round(a[0]()+1e-9,int(a[1]())),
                    'SUMIF':lambda:sum(v for c,v in zip(a[0](),a[2]()) if c==a[1]()),'SUMIFS':lambda:sum(v for v,c,d in zip(a[0](),a[1](),a[3]()) if c==a[2]() and d==a[4]())}[fn]
            if o=='(' : g=cmp_(); p[0]+=1; return g
            if o=='-': g=atom(); return lambda:-g()
            raise Err(f)
        g=cmp_ ; global add; mul=binop(binop(atom,('^',)),('*','/')); add=binop(mul,('+','-')); r=g(); assert p[0]==len(k),f; return r()
    def all(s): return {(w.title,c.coordinate):s.get(w.title,c.coordinate) for w in s.wb for r in w.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('=')}
def cache_values(path):
    """Put the computed value beside every formula so previews that do not recalculate still show it.
    Run last: saving again with openpyxl drops the values."""
    b=Book(path); vals=b.all(); names={f'xl/worksheets/sheet{i}.xml':w.title for i,w in enumerate(b.wb.worksheets,1)}
    with zipfile.ZipFile(path) as zi, zipfile.ZipFile(path+'.tmp','w',zipfile.ZIP_DEFLATED) as zo:
        for it in zi.namelist():
            d=zi.read(it)
            if it in names:
                s=d.decode()
                for (sn,cell),v in vals.items():
                    if sn!=names[it]: continue
                    t,v=(' t="str"',escape(v)) if isinstance(v,str) else (' t="b"',int(v)) if isinstance(v,bool) else ('',v)
                    s,c=re.subn(rf'<c r="{cell}"([^>]*?)>(<f>.*?</f>)<v\s*/?>(</v>)?',lambda m:f'<c r="{cell}"{re.sub(chr(32)+chr(116)+"="+chr(34)+"[a-zA-Z]+"+chr(34),"",m[1])}{t}>{m[2]}<v>{v}</v>',s); assert c==1,(path,sn,cell)
                d=s.encode()
            zo.writestr(it,d)
    os.replace(path+'.tmp',path)

OUT=ROOT_+'/cad/out/'
BOM=ROOT_+'/entry-src/entry/bill-of-materials.xlsx'
if __name__=='__main__':
    for p in (BOM,OUT+'parts-list.xlsx',OUT+'test-log.xlsx'):
        b=Book(p); calc=b.all(); v=openpyxl.load_workbook(p,data_only=True); n=0
        for (sh,a),x in calc.items():
            y=v[sh][a].value
            assert y==x or (x=='' and y is None) or (isinstance(x,float) and abs(x-y)<1e-6),(p,sh,a,x,y); n+=1
        bad=[(w.title,c.coordinate,c.value) for w in v for r in w.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('#')]
        assert not bad,bad
        text=' '.join(str(c.value) for w in b.wb for r in w.iter_rows() for c in r if c.value is not None)
        assert not re.search('[\u2013\u2014]',text),'dash'
        assert not re.search(r'(?i)\b(revision|spec|panel|advisor|agent|freeze|tau)\b',text),re.search(r'(?i)\b(revision|spec|panel|agent|freeze|tau)\b.{0,40}',text)[0]
        print('ok ',os.path.basename(p),'formulas',n,'cached values match, no error cells')
    m=openpyxl.load_workbook(BOM,data_only=True)['Maturity']
    print('maturity',[(m[f'A{i}'].value,m[f'B{i}'].value,f"{m[f'C{i}'].value:.0%}") for i in range(5,14)])
    t=openpyxl.load_workbook(OUT+'parts-list.xlsx',data_only=True)['Totals']
    tiers=[round(t[f'B{i}'].value,2) for i in (7,8,9)]; print('tier 1, tier 2 adds, both',tiers,'by basis (read, text, allowance)',[[round(t[f'{c}{i}'].value) for c in 'CDE'] for i in (7,8,9)])
    orders=[r for f in glob.glob(OUT+'orders/*.csv') for r in csv.DictReader(open(f))]
    assert abs(sum(float(r['line total USD']) for r in orders)-tiers[2])<.005,'csv files do not add up to the workbook'
    print('ok  order files add up,',len(orders),'lines')
    def t(sh,vals,out,want):
        b=Book(OUT+'test-log.xlsx')
        for a,v in vals.items(): b.wb[sh][a]=v
        got=b.get(sh,out); assert got==want,(sh,vals,got,want); t.n+=1
    t.n=0
    t('Build checks',dict(D5=2000),'E5','PASS'); t('Build checks',dict(D6=15),'E6','PASS'); t('Build checks',dict(D7=1010),'E7','PASS'); t('Build checks',dict(D7=2),'E7','FAIL'); t('Build checks',dict(D9=1.4),'E9','FAIL')
    t('Tip resistance',dict(B5=1e6),'D5','PASS'); t('Tip resistance',dict(B5=100),'D5','FAIL'); t('Tip resistance',dict(B5=1e6,C5=2e7),'D5','FAIL')
    t('1a Handling',dict(E5=4,F5=5),'L5','PASS'); t('1a Handling',dict(E5=4,F5=11),'L5','FAIL'); t('1a Handling',{f'E{i}':2 for i in range(5,14)},'L14','PASS'); t('1a Handling',{f'E{i}':10 for i in range(5,14)},'L14','FAIL')
    t('1a Seating',dict(C5=19),'E5','PASS'); t('1a Seating',dict(C5=18),'E5','FAIL')
    t('1a Latch',dict(C5=10,E5=30,F5=33,G5='yes'),'H5','PASS'); t('1a Latch',dict(C5=9,E5=30,F5=33,G5='yes'),'H5','FAIL'); t('1a Latch',dict(C5=10,E5=20,F5=33,G5='yes'),'H5','FAIL'); t('1a Latch',dict(C5=10,E5=30,F5=33,G5='no'),'H5','FAIL')
    t('1b Resistance',dict(D5=500*.01/1.31),'G5','PASS'); t('1b Resistance',dict(D5=500*.01/1.5),'G5','FAIL')
    t('2a Drain',dict(G5=.417,H5=1.11),'J5','PASS'); t('2a Drain',dict(B3=240,G5=.417,H5=1.11),'J5','FAIL'); t('2a Drain',dict(B3=240,G5=.417,H5=1.33),'J5','PASS'); t('2a Drain',dict(G15=2.083,H15=1.11),'J15','PASS')
    t('Lamps',dict(B5=78,C5=90),'E5','PASS'); t('Lamps',dict(B5=78,C5=110),'E5','FAIL')
    t('2b Lamp show',dict(E5=90,F5=60,G5=139,H5=2.1),'J5','PASS'); t('2b Lamp show',dict(E5=90,F5=60,G5=60,H5=2.1),'J5','FAIL'); t('2b Lamp show',dict(E5=90,F5=60,G5=139,H5=5),'J5','FAIL'); t('2b Lamp show',dict(G8=16,H8=1.2),'J8','PASS'); t('2b Lamp show',dict(G8=5,H8=1.2),'J8','FAIL')
    t('2c Early pull',{f'D{i}':'yes' for i in range(5,15)},'D15','PASS'); t('2c Early pull',{f'D{i}':('yes' if i<13 else 'no') for i in range(5,15)},'D15','FAIL')
    t('3a Cold',dict(B5=.1,C5=.103,D5=.1),'G5','PASS'); t('3a Cold',dict(B5=.1,C5=.11,D5=.1),'G5','FAIL'); t('3a Cold',dict(B5=.1,D5=.1),'G5','')
    t('Foam',dict(B5=786,C5=524),'D5',0.05/(262*0.05*0.0191))
    print('ok  test log: typed readings give the right PASS or FAIL,',t.n,'cases')
