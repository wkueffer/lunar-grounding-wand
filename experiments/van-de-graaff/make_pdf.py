"""README.md plus blank data sheets to van-de-graaff-procedure.pdf. Needs pandoc and Google Chrome (set CHROME if it is elsewhere). Run make_log.py first."""
import os, re, subprocess, tempfile, openpyxl
H = os.path.dirname(os.path.abspath(__file__)); CH = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
md = open(H + '/README.md').read(); md = re.sub(r'\*\*Contents:\*\*.*\n', '', md)
body = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html'], input=md, capture_output=True, text=True, check=True).stdout
body = re.sub(r'src="fig/', f'src="file://{H}/fig/', body); body = re.sub(r'<a\s+href="(?!http)[^"]*"[^>]*>(.*?)</a>', r'\1', body, flags=re.S)
sheets = '<h2>Blank data sheets</h2><p>Date ____________ Place ______________________ People ______________________________ Temperature ________ Humidity ________</p>'
for s in openpyxl.load_workbook(H + '/data-log.xlsx'):          # only the columns a person fills in
    top = [c.value for c in s[3]]; rows = [r for r in s.iter_rows(min_row=4, max_col=len(top)) if any(c.fill.fgColor.rgb == '00FFF2B3' for c in r)]
    keep = [i for i in range(len(top)) if any(r[i].fill.fgColor.rgb == '00FFF2B3' or (i < 3 and r[i].value not in (None, '') and not str(r[i].value).startswith('=')) for r in rows)]
    cell = lambda c: '' if c.value is None or str(c.value).startswith('=') else str(c.value)
    sheets += f'<table class="fill"><caption>{s["A1"].value.split(": every")[0]}</caption><thead><tr>' + ''.join(f'<th>{top[i]}</th>' for i in keep) + '</tr></thead>' + ''.join('<tr>' + ''.join(f'<td>{cell(r[i])}</td>' for i in keep) + '</tr>' for r in rows) + '</table>'
css = '''@page{size:letter;margin:14mm}body{font:10pt/1.4 Helvetica,Arial,sans-serif;color:#1d1719;margin:0}h1{font-size:20pt;margin:0 0 6pt}h2{font-size:14pt;margin:16pt 0 5pt;break-after:avoid;border-bottom:1.5pt solid #1d1719}h3{font-size:11.5pt;margin:11pt 0 4pt;break-after:avoid}
p{margin:0 0 6pt}ul,ol{margin:0 0 7pt;padding-inline-start:18pt}li{margin:2pt 0}table{border-collapse:collapse;width:100%;font-size:9pt;margin:5pt 0 9pt}th,td{border:.6pt solid #b99;padding:3pt 5pt;text-align:start;vertical-align:top}th{background:#fdf0f2}tr,img,li{break-inside:avoid}thead{display:table-header-group}
img{display:block;width:100%;max-height:95mm;object-fit:contain;margin:6pt 0}code{font:9pt Menlo,monospace}#run-cards{break-before:page}input{margin-inline-start:-14pt}.fill{break-inside:avoid;margin-top:12pt}.fill td{height:17pt}caption{font-weight:700;text-align:start;padding:4pt 0}'''
with tempfile.TemporaryDirectory() as t:
    open(t + '/p.html', 'w').write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Van de Graaff wand test: procedure</title><style>{css}</style><body>{body}{sheets}</body></html>')
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files', f'--user-data-dir={t}/c', f'--print-to-pdf={H}/van-de-graaff-procedure.pdf', f'file://{t}/p.html'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
