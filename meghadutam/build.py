"""Build an offline, text-only reader from editable Markdown. Standard library only."""
from pathlib import Path
import html, re, json, sys, csv
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'private'/'meghadutam'
ESC=html.escape
FILE_RE=re.compile(r'MD_([12])\.([1-9]\d*)\.md')
DEV=str.maketrans('0123456789','०१२३४५६७८९')
SECTION=re.compile(r'^## ([^\n]+)\n',re.M)

REFERENCES = {}
KALE = {}
KALE_LOCAL = {}
GRAMMAR = {}

def inline(s):
    # Tokenize links before escaping; never render raw HTML or executable URLs.
    pattern=re.compile(r'!?(?:\[\[([^\]\n]+)\]\])|\[([^\]\n]+)\]\((https?://(?:[^()\s<>]|\([^()\s<>]*\))+)\)|\*\*([^*\n]+)\*\*|`([^`\n]+)`')
    out=[]; pos=0
    for m in pattern.finditer(s):
        out.append(ESC(s[pos:m.start()])); pos=m.end()
        wiki,label,url,bold,code=m.groups()
        if wiki is not None: out.append('<span class="wikiref" title="मूल-Obsidian-सन्दर्भः; पृथक् सञ्चिका न प्राप्ता">'+ESC(wiki)+'</span>')
        elif url: out.append(f'<a href="{ESC(url,quote=True)}" target="_blank" rel="noopener noreferrer">{ESC(label)}</a>')
        elif bold: out.append('<strong>'+ESC(bold)+'</strong>')
        else: out.append('<code>'+ESC(code)+'</code>')
    out.append(ESC(s[pos:]));return ''.join(out)

def markup(s):
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    out=[]; para=[]
    def flush():
        if para: out.append('<p>'+'<br>'.join(inline(x.strip()) for x in para)+'</p>');para.clear()
    for ln in s.splitlines():
        if not ln.strip():flush();continue
        if re.fullmatch(r'\s*-{3,}\s*',ln):flush();continue
        embed=re.fullmatch(r'\s*!\[\[([^\]\n]+)\]\]\s*',ln)
        if embed and embed.group(1) in REFERENCES:
            flush(); key=embed.group(1); ref=REFERENCES[key]
            title=key.replace('#',' · ')
            quote='<br>'.join(ESC(line) for line in ref['text'].splitlines())
            src=ESC(ref['source'])+' · पृष्ठम् '+str(ref['page']).translate(DEV)
            out.append('<details class="refquote"><summary>'+ESC(title)+'</summary><div class="reftext">'+quote+'</div><small class="muted">अध्ययनलेखात् उद्धरणम् · '+src+' · पाठपरीक्षा अपेक्षिता</small></details>');continue
        m=re.match(r'^(#{3,6})\s+(.+)',ln)
        if m:flush();out.append('<h4>'+inline(m.group(2))+'</h4>');continue
        para.append(ln)
    flush();return '\n'.join(out)

def parse(path):
    m=FILE_RE.fullmatch(path.name)
    if not m: raise ValueError('Unexpected note file name: '+path.name)
    part,n=map(int,m.groups()); text=path.read_text(encoding='utf-8-sig'); heads=list(SECTION.finditer(text)); sec=[]; seen=set()
    for j,h in enumerate(heads):
        name=h[1].strip(); body=text[h.end():heads[j+1].start() if j+1<len(heads) else len(text)].strip()
        if name in seen:raise ValueError('Duplicate main heading: '+path.name+' / '+name)
        seen.add(name)
        if body and not re.fullmatch(r'<!--.*?-->',body,flags=re.S):sec.append((name,body))
    mulas=[b for k,b in sec if k=='मूलम्'];
    if len(mulas)!=1:raise ValueError('Expected one मूलम् section: '+path.name)
    lines=[l.strip() for l in mulas[0].splitlines() if l.strip()]
    if len(lines)!=4: raise ValueError('Expected four pādas in मूलम्: '+path.name)
    return part,n,lines,[(k,b) for k,b in sec if k!='मूलम्']

def panel(name,body,opened=False):
    return '<details'+(' open' if opened else '')+'><summary>'+ESC(name)+'</summary><div class="content">'+markup(body)+'</div></details>'

def kale_source_link(page,label):
    href='sources/kale-1934/The-Meghaduta-kAle.pdf#page='+str(int(page))
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer">{ESC(label)}</a>'

def kale_local_panels(part,n):
    ref=KALE_LOCAL.get('verses',{}).get(f'{part}.{n}')
    if not ref:return ''
    tr_page=ref['translation_pdf_page']; pages=ref['notes_print_pages']
    translation=(f'<details class="kale-panel" lang="en"><summary>English — M. R. Kale: translation (1934)</summary>'
        f'<div class="kale-content"><p class="muted">Original translation, manually transcribed from the supplied scan; typography normalized. Printed p. {tr_page-113}, PDF p. {tr_page}.</p>'
        f'<p>{ESC(ref["translation"])}</p><p>{kale_source_link(tr_page,"Compare printed translation")}</p></div></details>')
    scans=[]
    for page in pages:
        scans.append(f'<details class="kale-scan"><summary>Printed p. {page} · PDF p. {page+137}</summary><p>{kale_source_link(page+137,"Open original page in PDF")}</p>'
            f'<a href="sources/kale-1934/notes-{page:02d}.png" target="_blank" rel="noopener noreferrer"><img loading="lazy" src="sources/kale-1934/notes-{page:02d}.png" alt="Kale 1934 Notes, printed page {page}"></a></details>')
    transcript=BASE/'kale-transcription'/f'{part}.{n}.md'
    transcribed=''
    if transcript.is_file():
        transcribed=('<details class="kale-panel" lang="en"><summary>English — M. R. Kale: editable notes transcription (draft)</summary><div class="kale-content"><p class="muted">Transcribed from your 1934 scan. Wording and typography still need collation; bracketed passages mark missing or uncertain readings. Compare the complete facsimiles below. This text stays private.</p>'+markup(transcript.read_text(encoding='utf-8-sig'))+'</div></details>')
    notes=(f'<details class="kale-panel" lang="en"><summary>English — M. R. Kale: complete notes (1934 facsimile)</summary>'
        f'<div class="kale-content"><p class="muted">Printed pp. {pages[0]}–{pages[-1]}. Original pages, not summaries. Shared boundary pages may include the previous or next verse. Sanskrit quotations and footnotes are preserved. No OCR transcription has been substituted.</p>'
        f'<p>{kale_source_link(pages[0]+137,"Open complete notes in the supplied PDF")}</p>'+''.join(scans)+'</div></details>')
    return translation+transcribed+notes

def kale_panels(part,n,public=True):
    if not public and f'{part}.{n}' in KALE_LOCAL.get('verses',{}):return kale_local_panels(part,n)
    ref=KALE.get('verses',{}).get(f'{part}.{n}')
    if not ref:return ''
    edition=ESC(KALE['edition'])
    def link(url,label):
        if not url.startswith('https://archive.org/'):raise ValueError('Unexpected Kale source URL')
        return f'<a href="{ESC(url,quote=True)}" target="_blank" rel="noopener noreferrer">{ESC(label)}</a>'
    def section(title,page,kind,body):
        src=link(ref[kind+'_url'],'Open original English OCR at this passage')
        scan=link(KALE['scan'],'Open scanned edition')
        return (f'<details class="kale-panel" lang="en"><summary>{ESC(title)}</summary>'
            f'<div class="kale-content"><p class="muted">{edition} · {ESC(page)}</p>{body}'
            f'<p>{src} · {scan}</p><p class="muted">The link opens the source; if text highlighting is unavailable, use the printed page number or search within the OCR. '
            'Original wording is not reproduced here; the OCR needs checking against the scan.</p></div></details>')
    tr=section('English — M. R. Kale: translation (original source)','Translation, p. '+ref['translation_pages'],'translation','')
    notes=section('English — M. R. Kale: notes (original source)','Notes, pp. '+ref['notes_pages'],'notes',
        '<p><strong>Editorial reading guide (summary, not Kale’s wording)</strong></p><p>'+ESC(ref['summary'])+'</p>')
    return tr+notes

def editorial_panels(part,n):
    p=BASE/'scholarship'/f'{part}.{n}.md'
    if not p.is_file():return ''
    text=p.read_text(encoding='utf-8-sig'); heads=list(SECTION.finditer(text))
    return ''.join(panel(h[1].strip(),text[h.end():heads[i+1].start() if i+1<len(heads) else len(text)].strip()) for i,h in enumerate(heads))

def grammar_panel(part,n):
    rows=GRAMMAR.get(f'{part}.{n}',[])
    if not rows:return ''
    labels=['सर्वाणि','तिङन्तम्','कृदन्तम्','अन्तर्गतकृदन्तम्','सुबन्तम्','अव्ययम्','अव्ययवत्']
    filters=''.join(f'<button type="button" data-filter="{ESC(x)}">{ESC(x)}</button>' for x in labels if x=='सर्वाणि' or any(r['category']==x for r in rows))
    items=[]
    for r in rows:
        items.append('<tr data-cat="'+ESC(r['category'])+'">'+''.join('<td>'+ESC(r[k])+'</td>' for k in ['padam','category','base','analysis','meaning'])+'</tr>')
    return ('<details class="grammar-panel"><summary>व्याकरणदीपिका · पदपरिचयः</summary><div class="content"><p class="muted">सम्पादकीयप्रारूपम् । पदच्छेदाधारितः परिचयः; समासान्तर्गतकृदन्तानि पृथक्। कृदन्तानामपि सुबन्तरूपत्वं सम्भवति। पाठपरीक्षा अपेक्षिता।</p><div class="grammar-filters">'+filters+'</div><div class="grammar-scroll"><table><thead><tr><th>पदम्</th><th>प्रकारः</th><th>धातुः / प्रातिपदिकम्</th><th>रूपविवरणम्</th><th>अर्थः</th></tr></thead><tbody>'+''.join(items)+'</tbody></table></div></div></details>')

def card(record,public=True):
    part,n,lines,sec=record; id=f'MD-{part:02d}-{n:03d}'; num=f'{part}.{n}'.translate(DEV)
    # Source categories are visible and separate. English and mixed study notes remain closed by default.
    core=[]; notes=[]; other=[]
    for name,body in sec:
        if name in ('पदच्छेदः','अन्वयः','वाक्यविन्यासः','सरलार्थः') or name.startswith('सञ्जीविनी'):core.append(panel(name,body,name=='अन्वयः'))
        elif 'अध्ययनलेखात्' in name or name.startswith(('स्वाध्यायटिप्पण्यः','प्रश्नाः')):notes.append(panel(name.replace(' (अध्ययनलेखात्)',''),body))
        else:other.append(panel(name,body))
    author='<details class="study"><summary>स्वाध्यायटिप्पण्यः · अध्ययनसङ्ग्रहः</summary><p class="muted">मूलाध्ययनलेखात् । मिश्रस्रोतांसि; पाठपरीक्षा अपेक्षिता।</p>'+''.join(notes)+'</details>' if notes else ''
    return f'<article class="verse" id="{id}" data-num="{part}.{n}"><div class="versehead"><strong>{num}</strong><small>{"पूर्वमेघः" if part==1 else "उत्तरमेघः"} · मन्दाक्रान्ता</small></div><div class="mula">'+''.join('<div tabindex="0" data-audio-id="'+id+'-p'+str(i+1)+'">'+ESC(l)+'</div>' for i,l in enumerate(lines))+'</div><div class="layers">'+''.join(core)+editorial_panels(part,n)+kale_panels(part,n,public)+grammar_panel(part,n)+author+''.join(other)+'</div></article>'

def build(out,public=True):
    global REFERENCES, KALE, KALE_LOCAL, GRAMMAR
    GRAMMAR={}
    grammar_file=BASE/'scholarship/grammar.tsv'
    if grammar_file.is_file():
        with grammar_file.open(encoding='utf-8-sig',newline='') as fh:
            for r in csv.DictReader(fh,delimiter='\t'):
                GRAMMAR.setdefault(r['verse'],[]).append(r)
    kale_catalog=BASE/'kale-references.json'
    KALE=json.loads(kale_catalog.read_text(encoding='utf-8-sig')) if kale_catalog.is_file() else {}
    KALE_LOCAL={}
    local=BASE/'kale-local-source.json'
    if not public and local.is_file():
        KALE_LOCAL=json.loads(local.read_text(encoding='utf-8-sig'))
        local_source=BASE/'sources/kale-1934'
        if not (local_source/'The-Meghaduta-kAle.pdf').is_file():raise ValueError('Private Kale scan missing')
        for verse in KALE_LOCAL.get('verses',{}).values():
            for page in verse['notes_print_pages']:
                if not (local_source/f'notes-{page:02d}.png').is_file():raise ValueError('Private Kale notes page missing: '+str(page))
    catalog=BASE/'references-from-pdf.json' 
    REFERENCES=json.loads(catalog.read_text(encoding='utf-8-sig')) if catalog.is_file() else {}
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    folder=BASE/'notes'; manifest=BASE/'approved-files.json'
    if public:
        names=json.loads(manifest.read_text(encoding='utf-8-sig'))['approved']
        if not isinstance(names,list) or len(names)!=len(set(names)):raise ValueError('Invalid approval list')
        paths=[]
        for name in names:
            if not isinstance(name,str) or not FILE_RE.fullmatch(name):raise ValueError('Invalid approval filename')
            p=folder/name
            if p.is_symlink() or not p.is_file():raise ValueError('Missing approved note: '+name)
            paths.append(p)
    else:paths=[p for p in folder.glob('MD_*.md') if FILE_RE.fullmatch(p.name) and not p.is_symlink()]
    records=sorted([parse(p) for p in paths],key=lambda r:r[:2])
    if not records:raise ValueError('No Meghadutam verses')
    if len({r[:2] for r in records})!=len(records):raise ValueError('Duplicate verse ID')
    nav=''.join(f'<button class="navitem" data-target="MD-{p:02d}-{n:03d}"><small>{str(p).translate(DEV)}.{str(n).translate(DEV)}</small><span>{ESC(lines[0].split()[0])}…</span></button>' for p,n,lines,_ in records)
    page=(Path(__file__).parent/'reader.html').read_text(encoding='utf8').replace('<!--NAV-->',nav).replace('<!--VERSES-->', '\n'.join(card(r,public) for r in records)).replace('<!--BACK-->', '<a href="../index.html">कुमारसम्भवम्</a>' if public else '<a href="../../index.html">कुमारसम्भवम्</a>')
    local_nav=''
    if not public and KALE_LOCAL:
        links=''.join('<li>'+kale_source_link(n,k)+'</li>' for k,n in KALE_LOCAL['sections'].items())
        local_nav='<details class="notice" lang="en"><summary>M. R. Kale — complete source volume (private)</summary><p>1934 revised third edition, supplied scan. Original source stays local. Both parts are accessible here, independent of the six study verses.</p><ul>'+links+'</ul></details>'
        intro_transcript=BASE/'kale-transcription/introduction.md'
        if intro_transcript.is_file():local_nav+=panel('English — Kale: introductory notes (private transcription draft)',intro_transcript.read_text(encoding='utf-8-sig'))
        page=page.replace('Full transcription is not included because the 1934 revised edition’s republication rights have not been established.','In this private reader, Kale’s actual translations for 1–6 are transcribed and his full notes are available as facsimile pages and an editable transcription draft with marked gaps. The public reader retains the source links and summaries only.')
    page=page.replace('<!--KALE_LOCAL_NAV-->',local_nav)
    shared=ROOT/'shared-audio'
    if shared.is_dir():
        page=page.replace('<!--AUDIO_CSS-->',(shared/'reader.css').read_text(encoding='utf8'))
        page=page.replace('<!--AUDIO_PANEL-->',(shared/'panel.html').read_text(encoding='utf8'))
        page=page.replace('/* AUDIO_ENGINE */',(shared/'reader.js').read_text(encoding='utf8'))
        page=page.replace('/* AUDIO_INIT */',"SanskritAudio.mount(document.getElementById('audio-panel'),{targetRoot:document.getElementById('verses'),onActivate:el=>{const v=el.closest('.verse');if(v.hidden)select(verses.indexOf(v));}});")
    (out/'index.html').write_text(page,encoding='utf8');print(f'MEGHADUTAM BUILD OK: {len(records)} verses; text only.')

def add_public(out):
    # Existing KS assets remain in docs/ so its relative links remain valid.
    out=Path(out);build(out/'meghadutam',True)
    p=out/'index.html'; s=p.read_text(encoding='utf8')
    anchor='</section><div class="private">'
    if s.count(anchor)!=1:raise ValueError('Cannot locate library navigation in public reader')
    link='<div style="margin:12px 0"><a href="index.html" style="font-weight:600">काव्यसङ्ग्रहः</a> · <a href="meghadutam/index.html">मेघदूतम्</a></div>'
    (out/'kumarasambhava.html').write_text(s.replace(anchor,'</section>'+link+'<div class="private">',1),encoding='utf8')
    # Link back to the library rather than to the former root reader.
    mp=out/'meghadutam'/'index.html'
    md=mp.read_text(encoding='utf8').replace('<a href="../index.html">कुमारसम्भवम्</a>','<a href="../index.html">काव्यसङ्ग्रहः</a> · <a href="../kumarasambhava.html">कुमारसम्भवम्</a>')
    mp.write_text(md,encoding='utf8')
    data=(out/'data.js').read_text(encoding='utf-8-sig')
    ks=json.loads(data.split('=',1)[1].strip().rstrip(';').strip())
    ids=re.findall(r'<article class="verse" id="MD-(\d+)-(\d+)"',md)
    counts=[]
    for part,label in [(1,'पूर्वमेघः'),(2,'उत्तरमेघः')]:
        ns=[int(n) for pp,n in ids if int(pp)==part]
        if ns: counts.append(label+' '+str(len(ns)).translate(DEV)+' श्लोकाः')
    lib=(Path(__file__).parent/'library.html').read_text(encoding='utf8')
    lib=lib.replace('<!--KS_COUNT-->',str(len(ks)).translate(DEV)+' श्लोकाः').replace('<!--MD_COUNT-->',' · '.join(counts))
    p.write_text(lib,encoding='utf8')
    c=out/'credits.html'
    if c.exists():c.write_text(c.read_text(encoding='utf8').replace('href="index.html">Back to reader','href="kumarasambhava.html">Back to reader'),encoding='utf8')
    print('LIBRARY BUILD OK: both readers accessible from index.html.')
if __name__=='__main__':
    build(BASE,False)
