# Miknatis Sudoku - PDF etkinlik sayfalari (mavi kalem, tek cozum garantili)
import random, subprocess, os, html, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 2026)
HERE=os.path.dirname(os.path.abspath(__file__))
CFG={4:dict(els=['N','S','Fe','Cu'],reg=['AABB','AABB','CCDD','CCDD'],tools=['N','S']),
     5:dict(els=['N','S','Fe','Cu','Al'],reg=['AABBB','AABBC','ADDCC','DDECC','DEEEE'],tools=['N','S','T'])}
R={'N':{'N':'iter','S':'çeker','Fe':'çeker','Cu':'tepki yok','Al':'tepki yok'},
   'S':{'N':'çeker','S':'iter','Fe':'çeker','Cu':'tepki yok','Al':'tepki yok'},
   'T':{'N':'ağır','S':'ağır','Fe':'ağır','Cu':'ağır','Al':'hafif'}}
AD={'N':'N kutbu','S':'S kutbu','Fe':'Demir','Cu':'Bakır','Al':'Alüminyum'}
def txt(t,o): return f"Terazi: {o}" if t=='T' else f"{t} ile {o}"
def grids(n):
    reg=CFG[n]['reg'];out=[];g=[-1]*(n*n)
    def ok(k,v):
        r,c=divmod(k,n)
        for i in range(k):
            ri,ci=divmod(i,n)
            if g[i]==v and (ri==r or ci==c or reg[ri][ci]==reg[r][c]):return False
        return True
    def rec(k):
        if k==n*n: out.append(tuple(g));return
        for v in range(n):
            if ok(k,v): g[k]=v;rec(k+1);g[k]=-1
    rec(0);return out
def nsol(G,n,clues):
    els=CFG[n]['els']
    return sum(1 for g in G if all(R[t][els[g[c]]]==o for c,t,o in clues))
def puzzle(G,n):
    els=CFG[n]['els'];sol=random.choice(G)
    pool=[(c,t,R[t][els[sol[c]]]) for c in range(n*n) for t in CFG[n]['tools']]
    pool=[p for p in pool if not (p[1]=='T' and p[2]=='ağır')]   # 'agir' cok zayif ipucu
    random.shuffle(pool);clues=[]
    for p in pool:
        clues.append(p)
        if nsol(G,n,clues)==1:break
    for p in clues[:]:
        test=[q for q in clues if q!=p]
        if nsol(G,n,test)==1: clues=test
    return sol,clues
def board(n,clues,sol=None,mm=150,small=False):
    els=CFG[n]['els'];reg=CFG[n]['reg'];cs=mm/n;B='#1d4fc4'
    s=[f'<svg width="{mm}mm" height="{mm}mm" viewBox="-1 -1 {mm+2} {mm+2}" xmlns="http://www.w3.org/2000/svg">']
    byc={}
    for c,t,o in clues: byc.setdefault(c,[]).append(txt(t,o))
    fs=cs*0.135 if not small else cs*0.32
    for i in range(n*n):
        r,c=divmod(i,n);x,y=c*cs,r*cs
        s.append(f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" fill="none" stroke="{B}" stroke-width="0.3"/>')
        if sol is not None:
            s.append(f'<text x="{x+cs/2}" y="{y+cs/2+fs*0.35}" font-size="{fs}" text-anchor="middle" fill="{B}" font-weight="700">{els[sol[i]]}</text>')
        else:
            for k,tx in enumerate(byc.get(i,[])):
                w=len(tx)*fs*0.52; fit=f' textLength="{cs*0.9:.2f}" lengthAdjust="spacingAndGlyphs"' if w>cs*0.9 else ''
                s.append(f'<text x="{x+cs/2}" y="{y+fs*1.25+k*fs*1.3}" font-size="{fs}" text-anchor="middle" fill="{B}" font-weight="600"{fit}>{html.escape(tx)}</text>')
    for r in range(n):
        for c in range(n):
            x,y=c*cs,r*cs
            if r==0 or reg[r-1][c]!=reg[r][c]: s.append(f'<line x1="{x}" y1="{y}" x2="{x+cs}" y2="{y}" stroke="{B}" stroke-width="1.4" stroke-linecap="square"/>')
            if c==0 or reg[r][c-1]!=reg[r][c]: s.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+cs}" stroke="{B}" stroke-width="1.4" stroke-linecap="square"/>')
    s.append(f'<rect x="0" y="0" width="{mm}" height="{mm}" fill="none" stroke="{B}" stroke-width="1.4"/></svg>')
    return ''.join(s)
CSS='''@page{size:A4;margin:12mm}body{margin:0;font-family:"Segoe UI",Arial,sans-serif;color:#1d4fc4}
.pg{page-break-after:always;height:272mm;display:flex;flex-direction:column;align-items:center}
.pg:last-child{page-break-after:auto}
.hd{width:100%;display:flex;justify-content:space-between;border-bottom:1.2px solid #1d4fc4;padding-bottom:2mm;font-size:11pt}
h1{font-size:20pt;margin:3mm 0 1mm}h2{font-size:13pt;margin:4mm 0 2mm;align-self:flex-start}
.kural{font-size:10.5pt;width:100%;margin:0 0 2mm;line-height:1.4}
table{border-collapse:collapse;font-size:10pt}td,th{border:0.8px solid #1d4fc4;padding:1mm 2.5mm;text-align:center}
.cv{display:flex;flex-wrap:wrap;gap:8mm;justify-content:center}.cv div{text-align:center;font-size:10pt}'''
def kural(n):
    els=CFG[n]['els'];tl=CFG[n]['tools']
    hd='<tr><th></th>'+''.join(f'<th>{"Terazi" if t=="T" else t+" ucu ile"}</th>' for t in tl)+'</tr>'
    rows=''.join(f'<tr><th>{AD[e]} ({e})</th>'+''.join(f'<td>{R[t][e]}</td>' for t in tl)+'</tr>' for e in els)
    m=', '.join(f'{AD[e]} ({e})' for e in els)
    return (f'<p class="kural">Her kutuda bir malzeme var: {m}. <b>Her satırda, her sütunda ve kalın çizgili her bölgede</b> her malzeme bir kez bulunur. '
            f'Kutulardaki yazılar test sonucudur. Hepsi aynı kutu; şekline bakarak bilemezsin, ipucunu ve mantığı kullan. Her kutuya malzemenin simgesini yaz.</p>'
            f'<table>{hd}{rows}</table>')
def run(N4=6,N5=4):
    pages=[];key=[]
    for n,cnt,per in ((4,N4,2),(5,N5,2)):
        G=grids(n);ps=[puzzle(G,n) for _ in range(cnt)];ps.sort(key=lambda p:-len(p[1]))
        for k in range(0,cnt,per):
            body=f'<div class="hd"><span>Ad Soyad: ..............................</span><span>Tarih: ..............</span></div><h1>Mıknatıs Sudoku {n}x{n}</h1>'
            if k==0: body+=kural(n)
            for j,(sol,cl) in enumerate(ps[k:k+per]):
                no=len(key)+1;key.append((n,no,sol))
                body+=f'<h2>Bulmaca {no}</h2>'+board(n,cl,mm=(105 if k==0 else 122) if n==4 else (112 if k==0 else 122))
            pages.append(f'<div class="pg">{body}</div>')
    cv=''.join(f'<div>{board(n,[],sol,mm=42,small=True)}<br>Bulmaca {no}</div>' for n,no,sol in key)
    pages.append(f'<div class="pg"><h1>Cevap Anahtarı</h1><div class="cv">{cv}</div></div>')
    h=f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    hp=os.path.join(HERE,'etkinlik.html');open(hp,'w',encoding='utf-8').write(h)
    edge=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    pdf=os.path.join(HERE,'Miknatis_Sudoku_Etkinlik.pdf')
    subprocess.run([edge,'--headless=new','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}','file:///'+hp.replace('\\','/')],capture_output=True,timeout=120)
    print('PDF:',pdf,os.path.getsize(pdf))
run()
