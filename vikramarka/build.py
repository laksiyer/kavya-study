"""Vikramarka reader: preserve source text; separate reviewed/draft reading aids."""
import re,json,html,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'private/vikramarka'
E=html.escape
DEV=str.maketrans('0123456789','०१२३४५६७८९')
def dev(x):return str(x).translate(DEV)
# Display-only labels; the source transliteration and metre grouping stay intact.
METRE_NAMES = {
    'Anuṣṭubh': 'अनुष्टुप्',
    'Anuṣṭubh (ardhaśloka)': 'अनुष्टुप् (अर्धश्लोकः)',
    'Upajāti': 'उपजातिः',
    'Upajāti (Vaṃśastha-Indravaṃśā)': 'उपजातिः (वंशस्थम्–इन्द्रवंशा)',
    'Gīti': 'गीतिः',
    'Vasantatilakā': 'वसन्ततिलका',
    'Mālinī': 'मालिनी',
    'Śārdūlavikrīḍita': 'शार्दूलविक्रीडितम्',
    'Upendravajrā': 'उपेन्द्रवज्रा',
    'Vaṃśastha': 'वंशस्थम्',
    'Viyoginī': 'वियोगिनी',
}
def metre_name(name):
    if name not in METRE_NAMES:
        raise ValueError('Add a Devanagari display label for metre: '+name)
    return METRE_NAMES[name]

def build(out, public=True):
    source=(BASE/'Vikramarka_Charitram.md').read_text(encoding='utf-8-sig')
    aids=json.loads((BASE/'reading-aids.json').read_text(encoding='utf-8-sig'))
    refs=dict(re.findall(r'\[\[#\^(v-\d+)\\?\|([^\]]+)\]\]',source[:source.index('## पीठिका')]))
    main,appendix=source.split('## Appendix — Reconstructions & Verifications from the 1944 Vavilla Edition',1)
    parts=re.split(r'^## (.+)$',main[main.index('## पीठिका'):],flags=re.M)
    sections=list(zip(parts[1::2],parts[2::2]));assert len(sections)==34,'Expected prologue, 32 stories and epilogue'
    intro=source.split('\n\n')[1].lstrip('> ');intro=re.sub(r'\[\[#Appendix[^|]+\|([^\]]+)\]\]',r'\1',intro).replace('*','').replace('`','')
    artdir=Path(__file__).parent/'art'
    art=json.loads((artdir/'manifest.json').read_text(encoding='utf8'))
    translations=json.loads((Path(__file__).parent/'translations.json').read_text(encoding='utf8'))
    studies=json.loads((Path(__file__).parent/'chapter-study.json').read_text(encoding='utf8'))
    summaries=json.loads((Path(__file__).parent/'chapter-summaries.json').read_text(encoding='utf8'))
    extra=json.loads((Path(__file__).parent/'extra-study.json').read_text(encoding='utf8'))
    assert set(summaries)=={'p','e'}|{str(i) for i in range(1,33)}
    nav=[]; chapters=[]; meters={}; seen=set(); used=set(); count=0
    def render_aid(key,original):
        nonlocal count
        matched=[(i,a) for i,a in enumerate(aids) if a['section']==key and a['original']==original]
        if len(matched)>1:raise ValueError('Duplicate aid')
        if not matched:return ''
        i,a=matched[0];used.add(i);count+=1
        scope=E(a['scope']);status=E(a['status'])
        split='<aside class="aid split" hidden><h4>सन्धिविच्छेदः <small>'+scope+' · '+status+'</small></h4><div class="splittext">'+E(a['split'])+'</div></aside>' if a['split'] else ''
        comp='<aside class="aid compounds" hidden><h4>समासविग्रहः <small>चयनिताः समासाः · '+status+'</small></h4><dl>'+''.join('<dt>'+E(c['word'])+'</dt><dd>'+E(c['vigraha'])+'<small>'+E(c['note'])+'</small></dd>' for c in a['compounds'])+'</dl></aside>' if a['compounds'] else ''
        return split+comp
    for i,(name,body) in enumerate(sections):
        key='p' if i==0 else 'e' if i==33 else str(i);cid='chapter-'+key
        nav.append(f'<option value="{cid}">'+E((dev(i)+' · ' if 1<=i<=32 else '')+name)+'</option>')
        blocks=[b.strip() for b in re.split(r'\n\s*\n',body) if b.strip() and b.strip()!='---']; rendered=[]; n=0;j=0
        while j<len(blocks):
            b=blocks[j];j+=1;n+=1
            if b.startswith('>'):
                if j>=len(blocks) or not re.fullmatch(r'\^v-\d+',blocks[j]):raise ValueError('Missing verse identifier '+b[:50])
                vid=blocks[j][1:];j+=1
                if vid in seen:raise ValueError('Duplicate verse ID '+vid)
                seen.add(vid);m=re.search(r'`\[([^\]]+)\]`',b)
                if not m:raise ValueError('No chandas '+vid)
                meter=m[1]; verse=re.sub(r'`\[[^\]]+\]`','',b);verse='\n'.join(re.sub(r'^>\s?','',l).rstrip() for l in verse.splitlines())
                label=refs.get(vid,vid);meters.setdefault(meter,[]).append((vid,label))
                rendered.append(f'<div class="passage verse" id="{vid}"><div class="vmeta"><a href="#{vid}">{E(dev(label))}</a><span>{E(metre_name(meter))}</span></div><div class="mula versebody">{E(verse)}</div>'+render_aid(key,vid)+'</div>')
            elif b.startswith('^'):raise ValueError('Unexpected standalone anchor')
            else:
                # Preserve every source character other than Markdown emphasis and display-only whitespace.
                cls='colophon' if b.startswith('*') else 'prose'
                text=b.strip('*') if cls=='colophon' else b
                # Insert visual line breaks after complete sentences in long prose, without changing the text.
                lines=re.split(r'(?<=[।॥])\s+',text);chunks=[];cur=''
                for line in lines:
                    if cur and len(cur)+len(line)>440:chunks.append(cur);cur=line
                    else:cur=(cur+' '+line).strip()
                if cur:chunks.append(cur)
                rendered.append(f'<div class="passage {cls}" id="{cid}-b{n}"><div class="mula">'+''.join('<p>'+E(x)+'</p>' for x in chunks)+'</div>'+render_aid(key,b)+'</div>')
        illustration=''
        if key in art:
            item=art[key]; fn=item['file']; assert re.fullmatch(r'[a-z0-9-]+\.(?:svg|webp)',fn)
            assert item['quote'] in main, ('Caption not found in source', key)
            illustration=f'<figure class="chapter-art"><img src="art/{E(fn)}" alt="{E(item["title"])}" loading="lazy"><figcaption><strong>{E(item["title"])}</strong><div>{E(item["quote"])}</div><small>{E(item["note"])}</small></figcaption></figure>'
        study=''
        for rec in ([studies[key]] if key in studies else [])+extra.get(key,[]):
            assert rec['quote'] in body, ('Selected prose no longer matches local source',key)
            study+='<aside class="aid study" hidden><h4>व्याकरणदीपिका · चयनितं गद्यवाक्यम् <small>सम्पादकीयप्रारूपम्</small></h4><p class="excerpt">'+E(rec['quote'])+'</p><details class="excerpt-split"><summary>सन्धिविच्छेदः</summary><div class="splittext">'+E(rec['split'])+'</div></details>'
            if rec['compounds']:
                study+='<details><summary>समासविग्रहः</summary><dl>'+''.join('<dt>'+E(c['word'])+'</dt><dd>'+E(c['vigraha'])+'<small>'+E(c['note'])+'</small></dd>' for c in rec['compounds'])+'</dl></details>'
            study+='<div class="word-buttons">'+''.join('<details class="word-entry"><summary>'+E(g['word'])+'</summary><div><b>'+E(g['base'])+'</b><p>'+E(g['analysis'])+'</p></div></details>' for g in rec['grammar'])+'</div></aside>'
        notes='<details class="personal" data-note="'+E(key)+'"><summary>मम टिप्पण्यः</summary><textarea rows="4" aria-label="मम टिप्पण्यः" placeholder="अत्र स्वटिप्पणीं लिखतु…"></textarea><small class="note-status">अस्मिन् ब्राउजरे एव सुरक्षिताः ।</small></details>'
        translation=''
        if key in translations:
            translation='<aside class="aid translation" lang="en" hidden><h4>English translation <small>Independent draft</small></h4>'+''.join('<p>'+E(x)+'</p>' for x in translations[key])+'</aside>'
        rec=summaries[key]
        synopsis='<details class="chapter-summary"><summary>कथासारः · '+E(rec['title'])+'</summary><p>'+E(rec['sa'])+'</p></details>'
        english='<aside class="aid translation english-summary" lang="en" hidden><h4>English synopsis <small>Summary, not a full translation</small></h4><p>'+E(rec['en'])+'</p></aside>'
        chapters.append(f'<section class="chapter" id="{cid}"><div class="chapterhead"><span class="ornament">❦</span><p>विक्रमार्कचरित्रम्</p><h2>{E(name)}</h2><span class="coverage">'+('पद्यपदच्छेदः · चयनितं गद्यसाहाय्यम् · प्रारूपम्' if any(a['section']==key for a in aids) else 'चयनितं गद्यसाहाय्यम् · प्रारूपम्')+'</span></div>'+illustration+synopsis+english+''.join(rendered)+translation+study+notes+ '</section>')
    assert len(seen)==124 and set(refs)==seen,('verse mismatch',len(seen),len(refs))
    assert len(used)==len(aids),'Reading aid no longer matches source; review before building'
    metre=''.join('<details><summary>'+E(metre_name(k))+' · '+dev(len(v))+'</summary><div class="verse-links">'+''.join(f'<a href="#{vid}">{E(dev(label))}</a>' for vid,label in v)+'</div></details>' for k,v in sorted(meters.items()))
    # The original editorial apparatus is reproduced as a readable searchable table.
    rows=[]
    for line in appendix.splitlines():
        if re.match(r'^\|\s*\d+\s*\|',line):
            cells=[c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells)!=7:raise ValueError('Unexpected appendix cell count '+line[:80])
            rows.append('<tr>'+''.join('<td>'+E(c)+'</td>' for c in cells)+'</tr>')
    assert len(rows)==121
    app='<div class="tablewrap"><table><thead><tr>'+''.join('<th>'+x+'</th>' for x in ['#','Section','1905 edition','1944 edition','Reading','Context','Editorial reason'])+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>'
    template=(Path(__file__).parent/'reader.html').read_text(encoding='utf8')
    throne=(artdir/'throne.svg').read_text(encoding='utf8')
    assert len(re.findall(r'data-step="\d+"',throne))==32
    assert len(re.findall(r'<use href="#maiden"',throne))==32
    throne=re.sub(r'(<g id="step-(\d+)" data-step="\d+">.*?</g>)',lambda m: '<a href="#chapter-'+m[2]+'" aria-label="उपाख्यानम् '+dev(m[2])+'"><title>उपाख्यानम् '+dev(m[2])+'</title>'+m[1]+'</a>',throne,flags=re.S)
    assert len(re.findall(r'<a href="#chapter-\d+"',throne))==32
    all_studies=[(k,r) for k,r in studies.items()]+[(k,r) for k,rs in extra.items() for r in rs]
    verb_index='<div class="verb-list">'+''.join('<a href="#chapter-'+E(k)+'">'+E(g['word'])+' · '+E(g['base'])+' <small>'+E(g['analysis'])+'</small></a>' for k,r in all_studies for g in r['grammar'] if any(x in g['analysis'] for x in ['लिट्','लट्','लुङ्','लङ्','लोट्','लृट्']))+'</div>'
    result=template.replace('<!--NAV-->',''.join(nav)).replace('<!--CHAPTERS-->',''.join(chapters)).replace('<!--METRES-->',metre).replace('<!--APPENDIX-->',app).replace('<!--INTRO-->',E(intro)).replace('<!--THRONE-->',throne).replace('<!--VERBS-->',verb_index).replace('<!--HOME-->','../index.html' if public else '../../docs/index.html').replace('<!--EDITION-->','अध्ययनसंस्करणम्' if public else 'स्थानीयाध्ययनम्')
    out=Path(out);out.mkdir(parents=True,exist_ok=True);(out/'index.html').write_text(result,encoding='utf8')
    dest=out/'art';dest.mkdir(exist_ok=True)
    for item in art.values(): shutil.copyfile(artdir/item['file'],dest/item['file'])
    print(f'VIKRAMARKA BUILD OK: {len(sections)} sections; {len(seen)} verse entries; {len(rows)} apparatus rows; {count} annotated passages.')
    print(f'Illustrations: {len(art)}; complete draft translations: {len(translations)}.')
    return out/'index.html'

def add_public(out):
    out=Path(out);build(out/'vikramarka',True)
    p=out/'index.html';s=p.read_text(encoding='utf8')
    anchor='</a></div><details><summary>ग्रन्थसन्दर्भाः'
    if s.count(anchor)!=1:raise ValueError('Library template differs; no existing reader overwritten.')
    card='''</a><a class="book" href="vikramarka/index.html"><svg viewBox="0 0 90 62" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 47H78V54H12Z M18 47V22Q18 17 24 17H32V9Q45 -1 58 9V17H66Q72 17 72 22V47 M25 26H65V41H25Z M8 59H82 M30 17V25 M60 17V25"/></svg><span class="sub">गद्यपद्यात्मकः कथाग्रन्थः</span><h2>विक्रमार्कचरित्रम्</h2><p>पीठिका · द्वात्रिंशदुपाख्यानानि · उपसंहारः</p><p class="sub">सन्धिविच्छेदः · समासविग्रहः</p><span class="enter">अध्ययनम् →</span></a></div><details><summary>ग्रन्थसन्दर्भाः'''
    p.write_text(s.replace(anchor,card,1),encoding='utf8')
if __name__=='__main__':
    try:build(BASE,False)
    except Exception as e:print('VIKRAMARKA BUILD STOPPED:',e);sys.exit(1)
