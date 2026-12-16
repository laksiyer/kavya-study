"""Unabridged companion: original transcription, shared chapter artwork, no inferred grammar."""
from pathlib import Path
import re, json, html, collections, base64, hashlib, unicodedata, sys
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
SOURCE=ROOT/'private/vikramarka/vavilla/vikramArkacaritram_vAvilla_proofread.md'
E=html.escape
D=str.maketrans('0123456789','०१२३४५६७८९')
def dev(s):return str(s).translate(D)
METRES=dict(zip(['Anuṣṭubh','Aupacchandasika','Drutavilambita','Gīti','Indravajrā','Mālinī','Puṣpitāgrā','Pṛthvī','Rathoddhatā','Sragdharā','Upajāti','Upajāti (Vaṃśastha-Indravaṃśā)','Upendravajrā','Vasantatilakā','Vaṃśastha','Viyoginī','Āryā','Śikhariṇī','Śālinī','Śārdūlavikrīḍita'],['अनुष्टुप्','औपच्छन्दसिकम्','द्रुतविलम्बितम्','गीतिः','इन्द्रवज्रा','मालिनी','पुष्पिताग्रा','पृथ्वी','रथोद्धता','स्रग्धरा','उपजातिः','उपजातिः (वंशस्थम्–इन्द्रवंशा)','उपेन्द्रवज्रा','वसन्ततिलका','वंशस्थम्','वियोगिनी','आर्या','शिखरिणी','शालिनी','शार्दूलविक्रीडितम्']))
def sections(s):
    body=s[s.index('## पीठिका'):];body=re.split(r'^## (?:Footnotes|Appendix).*$',body,maxsplit=1,flags=re.M)[0]
    parts=re.split(r'^## (.+)$',body,flags=re.M); result=list(zip(parts[1::2],parts[2::2]));assert len(result)==34;return result
def key(i):return 'p' if i==0 else 'e' if i==33 else str(i)
def parse(body):
    blocks=[x.strip() for x in re.split(r'\n\s*\n',body) if x.strip() and x.strip()!='---']; i=0
    while i<len(blocks):
        b=blocks[i];i+=1
        if b.startswith('>'):
            assert i<len(blocks) and re.fullmatch(r'\^v-\d+',blocks[i]),b[:100]
            vid=blocks[i][1:];i+=1
            m=re.search(r'`\[([^\]]+)\]`',b);assert m,vid
            t='\n'.join(re.sub(r'^>\s?','',l).rstrip() for l in b[:m.start()].rstrip().splitlines())
            yield ('verse',vid,m[1],t)
        else:
            assert not b.startswith('^'), b[:100]
            yield ('prose',None,None,b.strip('*') if b.startswith('*') else b)
def norm(t):
    t=re.sub(r'\[\^\d+\]','',t)
    t=unicodedata.normalize('NFC',t)
    return ''.join(c for c in t if '\u0900'<=c<='\u097f' and not c.isdigit() and c not in '।॥')
def foot(t):return re.sub(r'\[\^(\d+)\]',lambda m:f'<sup><a class="fnref" id="ref-{m[1]}" href="#fn-{m[1]}" aria-label="टिप्पणी {dev(m[1])}">{dev(m[1])}</a></sup>',E(t))
def build(out, preview=False):
    out=Path(out);out.parent.mkdir(parents=True,exist_ok=True)
    s=SOURCE.read_text(encoding='utf-8-sig'); secs=sections(s)
    cond=ROOT/'private/vikramarka/Vikramarka_Charitram.md'
    if not cond.exists():cond=ROOT/'private/vikramarka/release-seed/Vikramarka_Charitram.md'
    cv=collections.defaultdict(list)
    for i,(_,body) in enumerate(sections(cond.read_text(encoding='utf-8-sig'))):
        for kind,v,m,t in parse(body):
            if kind=='verse':cv[(key(i),norm(t))].append(v)
    artdir=ROOT/'vikramarka/art';art=json.loads((artdir/'manifest.json').read_text(encoding='utf8'));assert len(art)==34
    footnotes=dict(re.findall(r'^\[\^(\d+)\]:\s*(.+)$',s,re.M));assert len(footnotes)==41
    seen=set(); counts=collections.Counter(); meters=collections.defaultdict(list); nav=[]; chapters=[]; matches=0; chapter_counts=[]
    for i,(name,body) in enumerate(secs):
        k=key(i); cid='chapter-'+k;nav.append(f'<option value="{cid}">{E(dev(i)+" · " if 1<=i<=32 else "")}{E(name)}</option>'); blocks=[]; vc=0
        for j,(kind,vid,m,t) in enumerate(parse(body),1):
            if kind=='verse':
                assert vid not in seen;seen.add(vid);vc+=1;counts[m]+=1
                printed=re.search(r'॥\s*([०-९0-9]+)\s*॥',t)
                label=dev(printed[1]) if printed else '≈'+dev(int(vid[2:]))
                meters[m].append((vid,label)); refs=cv.get((k,norm(t)),[]); link=''
                if len(refs)==1:
                    matches+=1;link=f'<a class="parallel" href="index.html#{refs[0]}">संक्षिप्तपाठे समानपद्यम्</a>' if not preview else f'<span class="hint">संक्षिप्तपाठः · {refs[0]}</span>'
                blocks.append(f'<div class="passage verse" id="{vid}"><div class="vmeta"><a href="#{vid}">{label}</a><span>{E(METRES[m])}</span></div><div class="mula versebody">{foot(t)}</div>{link}</div>')
            else:
                blocks.append(f'<div class="passage prose" id="{cid}-b{j}"><div class="mula"><p>{foot(t)}</p></div></div>')
        a=art[k]; fn=a['file'];assert re.fullmatch(r'[a-z0-9-]+\.(?:svg|webp)',fn); p=artdir/fn;assert p.is_file(); url='art/'+fn
        if preview:url='data:'+('image/svg+xml' if fn.endswith('.svg') else 'image/webp')+';base64,'+base64.b64encode(p.read_bytes()).decode()
        art_html=f'<figure class="chapter-art"><img src="{url}" alt="{E(a["title"])}" loading="lazy"><figcaption><strong>{E(a["title"])}</strong><small>संक्षिप्तसंस्करणस्य चित्रम् · कथाप्रसङ्गस्य कलात्मकं निरूपणम्</small></figcaption></figure>'
        back=''
        chapters.append(f'<section class="chapter" id="{cid}"><div class="chapterhead"><span class="ornament">❦</span><h2>{E(name)}</h2><p>{dev(vc)} पद्यानि · विस्तृतपाठः</p>{back}</div>{art_html}{"".join(blocks)}</section>');chapter_counts.append(vc)
    assert len(seen)==345 and seen=={f'v-{i:03}' for i in range(1,346)}
    met=''.join(f'<details><summary>{E(METRES[m])} · {dev(len(v))}</summary><div class="verse-links">'+''.join(f'<a href="#{vid}">{label}</a>' for vid,label in v)+'</div></details>' for m,v in sorted(meters.items(),key=lambda a:-len(a[1])))
    apparatus=''.join(f'<article id="fn-{n}"><h3>टिप्पणी {dev(n)}</h3><p>{E(t).replace("`","")}</p><a href="#ref-{n}">मूलपाठं प्रति ↑</a></article>' for n,t in footnotes.items())
    template=(HERE/'template.html').read_text(encoding='utf8'); css=(HERE/'reader.css').read_text(encoding='utf8');
    data={'CSS':css,'NAV':''.join(nav),'METRES':met,'CHAPTERS':''.join(chapters),'FOOTNOTES':apparatus,'BACK':'<a href="../index.html">← काव्यसङ्ग्रहः</a>' if not preview else '<span>काव्याध्ययनम् · स्थानीयदर्शनम्</span>','MATCHES':dev(matches),'SHA':hashlib.sha256(SOURCE.read_bytes()).hexdigest()}
    for k,v in data.items():template=template.replace('<!--'+k+'-->',v)
    out.write_text(template,encoding='utf8'); print('VAVILLA BUILD OK:',len(secs),'sections;',len(seen),'verses;',len(footnotes),'footnotes;',len(art),'shared illustrations;',matches,'exact normalized verse matches.');print(dict(counts));return matches

# Keep the two readers independent internally, but present a single, consistent edition switch.
# Never carry an edition-specific verse or prose ID into the other edition.
TABS_CSS = """
.edition-switch{position:sticky;top:0;z-index:10;background:#f4efe3;border-bottom:1px solid #d3c3a0;padding:8px 12px;display:flex;justify-content:center;gap:5px;line-height:1.4}
.edition-switch a,.edition-switch span{display:block;min-width:0;text-align:center;padding:8px 18px;border:1px solid #c6b78f;border-radius:5px;color:#304d40;background:#fffdfa;text-decoration:none;font-size:17px}
.edition-switch [aria-current=page]{color:#fff4d5;background:#304d40;border-color:#304d40;font-weight:600}
.edition-switch a:hover{background:#eae2cb}.edition-switch a:focus-visible{outline:2px solid #8a4534;outline-offset:2px}
.chapter,.passage,#apparatus,.apparatus article,.fnref{scroll-margin-top:76px!important}
@media(min-width:761px){aside.nav{top:74px;max-height:calc(100vh - 90px)}}
@media(max-width:760px){.edition-switch{padding:6px 8px}.edition-switch a,.edition-switch span{flex:1;padding:8px 4px;font-size:16px}}
@media print{.edition-switch{display:none!important}}
"""
TABS_JS = """(()=>{const link=document.getElementById('edition-other'),select=document.getElementById('choose');if(!link||!select)return;const base=link.getAttribute('data-edition');function sync(){const c=select.value;link.href=base+(/^chapter-(?:p|e|[1-9]|[12][0-9]|3[012])$/.test(c)?'#'+c:'');}select.addEventListener('change',sync);window.addEventListener('hashchange',sync);link.addEventListener('click',sync);sync();})();"""
def edition_tabs(text, full=False):
    # A previous companion hook may have appended this header link; remove it to avoid duplicate choices.
    text=re.sub(r'<a id="vavilla-companion"[^>]*>.*?</a>','',text,count=1,flags=re.S)
    if 'id="edition-switch"' in text:return text
    a='संक्षिप्तपाठः';b='विस्तृतपाठः · १९४४'
    def current(label):return f'<span aria-current="page">{label}</span>'
    def other(label,path):return f'<a id="edition-other" data-edition="{path}" href="{path}">{label}</a>'
    bar='<nav class="edition-switch" id="edition-switch" aria-label="पाठभेदः">'+(other(a,'index.html')+current(b) if full else current(a)+other(b,'vavilla.html'))+'</nav>'
    assert text.count('</header>')==1 and text.count('</head>')==1 and text.count('</body>')==1
    text=text.replace('</header>','</header>'+bar,1).replace('</head>','<style>'+TABS_CSS+'</style></head>',1).replace('</body>','<script>'+TABS_JS+'</script></body>',1)
    return text

def add_public(out):
    out=Path(out)/'vikramarka'; build(out/'vavilla.html')
    for name,full in [('index.html',False),('vavilla.html',True)]:
        p=out/name;text=p.read_text(encoding='utf8');p.write_text(edition_tabs(text,full),encoding='utf8')
if __name__=='__main__':build(Path(sys.argv[1]),preview='--preview' in sys.argv)
