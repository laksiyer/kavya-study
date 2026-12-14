from pathlib import Path
from html import escape as E
import json,shutil,re,sys,base64
BASE=Path(__file__).resolve().parent;ROOT=BASE.parent
DEV=str.maketrans('0123456789','०१२३४५६७८९')
def dev(n):return str(n).translate(DEV)
def detail(cl,title,body):return f'<details class="{cl}"><summary>{title}</summary>{body}</details>'
def txt(s):return '<div class="inner">'+E(s)+'</div>'
def table(rows,cols):
 if not rows:return '<p class="muted">विश्लेषणं क्रमशः योज्यते।</p>'
 return '<div class="tablewrap"><table><thead><tr>'+''.join('<th>'+E(t)+'</th>' for t in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+E(str(c))+'</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def clickable_split(v):
 words=re.split(r'(\s+|[।॥])',v['split']);known={g['word'] for g in v['grammar']}
 return '<div class="inner splitwords">'+''.join(f'<button type="button" class="wordlink" data-word="{E(w,quote=True)}">{E(w)}</button>' if w in known else E(w) for w in words)+'</div><div class="wordresult muted" aria-live="polite"></div>'
def verb_index(data):
 rows=[]
 for v in data:
  for g in v['grammar']:
   if not g['compound'] and re.match(r'^(लट्|लृट्|लोट्|लङ्|विधिलिङ्),',g['analysis']):
    rows.append((g['base'],g['word'],g['analysis'],v['id']))
 rows.sort(key=lambda r:(r[0],r[3],r[1]))
 return '<details id="verbindex" class="analysis"><summary>तिङन्तसूची · '+dev(len(rows))+' प्रयोगाः</summary><p class="muted">धातुं, पदं, लकारं वा अन्विष्यतु। श्लोकसङ्ख्यां नुदतु।</p><input type="search" id="verbsearch" placeholder="धातुः / तिङन्तम् / लकारः" aria-label="तिङन्तान्वेषणम्"><div class="tablewrap"><table><thead><tr><th>धातुः / धात्वङ्गम्</th><th>तिङन्तम्</th><th>रूपविवरणम्</th><th>श्लोकः</th></tr></thead><tbody>'+''.join(f'<tr><td>{E(b)}</td><td>{E(w)}</td><td>{E(a)}</td><td><a href="#v{n}" class="versejump">{dev(n)}</a></td></tr>' for b,w,a,n in rows)+'</tbody></table></div></details>'
def study_indices(data):
 groups=[('krd','कृदन्तसूची',lambda g:not g['compound'] and bool(re.search(r'कृदन्त|कृत्यम्|क्तप्रत्यय|क्त्वा|ल्यबन्त|ल्यप्|तुमुन्|तव्य|अनीयर्|शतृ|शानच्|ण्यत्|ण्वुल्|घञ्',g['base']+' '+g['analysis'])) and not re.match(r'^(लट्|लृट्|लोट्|लङ्|विधिलिङ्),',g['analysis'])),('san','सन्नन्तप्रयोगाः',lambda g:not g['compound'] and bool(re.search(r'सन्नन्त|\+ सन्(?:$|[ ,;])',g['base']+' '+g['analysis']))),('nom','सुबन्तसूची',lambda g:not g['compound'] and bool(re.search(r'प्रथमा|द्वितीया|तृतीया|चतुर्थी|पञ्चमी|षष्ठी|सप्तमी',g['analysis'])) and not re.match(r'^(लट्|लृट्|लोट्|लङ्|विधिलिङ्),',g['analysis'])),('comp','समाससूची',lambda g:g['compound']),('avy','अव्ययसूची',lambda g:not g['compound'] and g['analysis']=='अव्ययम्')]
 result=[]
 for ident,title,pred in groups:
  rows=sorted([(g['base'],g['word'],g['analysis'],v['id']) for v in data for g in v['grammar'] if pred(g)],key=lambda r:(r[0],r[3],r[1]))
  result.append('<details class="analysis studyindex" id="idx-'+ident+'"><summary>'+title+' · '+dev(len(rows))+' प्रयोगाः</summary><input class="indexsearch" type="search" placeholder="पदम् / विवरणम्" aria-label="'+title+'"><div class="tablewrap"><table><thead><tr><th>आधारः / विग्रहः</th><th>पदम्</th><th>विवरणम्</th><th>श्लोकः</th></tr></thead><tbody>'+''.join(f'<tr><td>{E(b)}</td><td>{E(w)}</td><td>{E(a)}</td><td><a href="#v{n}" class="versejump">{dev(n)}</a></td></tr>' for b,w,a,n in rows)+'</tbody></table></div></details>')
 return ''.join(result)
def sandhi_table(rows):
 if not rows:return '<p class="muted">विश्लेषणं क्रमशः योज्यते।</p>'
 def cell(r):
  if not r.get('sutra'):return '—'
  num=r['sutra'];return '<a href="https://ashtadhyayi.com/sutraani/'+E(num)+'" target="_blank" rel="noopener noreferrer">'+E(r['sutraText'])+' ('+E(dev(num))+')</a>'
 return '<div class="tablewrap"><table><thead><tr><th>पदम्</th><th>विच्छेदः</th><th>सन्धिः</th><th>मुख्यसूत्रम्</th></tr></thead><tbody>'+''.join('<tr><td>'+E(r['word'])+'</td><td>'+E(r['split'])+'</td><td>'+E(r['rule'])+'</td><td>'+cell(r)+'</td></tr>' for r in rows)+'</tbody></table></div>'
def build(out,public=True,standalone=False):
 data=json.loads((BASE/'data.json').read_text(encoding='utf8')); art=json.loads((BASE/'art/manifest.json').read_text(encoding='utf8'))
 assert [v['id'] for v in data]==list(range(1,103)); nav=[];parts=[];theme=None;out=Path(out);out.mkdir(parents=True,exist_ok=True)
 def image(fn):
  assert re.fullmatch(r'v\d{3}-\d+\.webp',fn)
  path=BASE/'art'/fn
  return 'data:image/webp;base64,'+base64.b64encode(path.read_bytes()).decode() if standalone else 'art/'+fn
 for v in data:
  n=v['id'];t=v['theme'];
  if t!=theme:
   if theme is not None:parts.append('</section>')
   theme=t;nav.append(f'<option value="theme-{n}">{E(t)} · {dev(n)}</option>');parts.append(f'<section class="theme" id="theme-{n}"><h2>{E(t)}</h2>')
  if str(n) in art:parts.append('<figure>'+''.join(f'<img src="{image(fn)}" alt="{E(t)} — चित्रम्" loading="lazy">' for fn in art[str(n)])+'</figure>')
  parts.append(f'<article id="v{n}" data-id="{n}" data-dev="{dev(n)}"><div class="num"><a href="#v{n}">॥ {dev(n)} ॥</a> · अनुष्टुप्</div><div class="verse">{E(v["mula"])} ॥ {dev(n)} ॥</div>')
  parts.append(detail('split','पदच्छेदः',clickable_split(v))+detail('anvaya','अन्वयः',txt(v['anvaya']))+detail('meaning','तात्पर्यम्',txt(v['meaning']))+detail('literary','व्यङ्ग्यार्थः · काव्यविचारः',txt(v['literary'])))
  parts.append(detail('sandhi analysis','सन्धिविच्छेदविवरणम्',sandhi_table(v['sandhi'])))
  parts.append(detail('compound analysis','समासविग्रहः',table([(x['word'],x['base'],x['analysis']) for x in v['grammar'] if x['compound']],['समस्तपदम्','विग्रहः','समासः'])))
  parts.append(detail('grammar analysis','व्याकरणदीपिका',table([(x['word'],x['base'],x['analysis']) for x in v['grammar'] if not x['compound']],['पदम्','धातुः / प्रातिपदिकम्','रूपविवरणम्'])))
  parts.append(detail('foot','टिप्पण्यः · पाठान्तराणि','<p>वसुदेवसम्पादितं मुद्रितसंस्करणम् (२००५), पृ. '+dev(v['printedPage'])+' · <a href="https://claysanskritlibrary.org/wp-content/uploads/2021/05/CSLSatiresNilakantha.pdf#page='+str((v['printedPage']-320)//2*2+8)+'" target="_blank" rel="noopener noreferrer">सन्दर्भः</a></p>'+''.join('<p>'+E(x)+'</p>' for x in v['notes'])))
  parts.append(detail('personal','मम टिप्पण्यः','<p>Saved locally in this browser profile; anyone sharing the profile may read them. No website upload. Use the backup tools at the bottom.</p><textarea aria-label="मम टिप्पण्यः" placeholder="अत्र लिखतु…"></textarea><button class="clear" type="button">विलोपः</button> <small class="savestatus" aria-live="polite"></small>')+'</article>')
 parts.append('</section>'); cover=''
 if not public:
  src=ROOT/'private/kalividambanam/v000-1.webp'
  if src.is_file():shutil.copyfile(src,out/'cover.webp');cover='<figure><img src="cover.webp" alt="मूलपत्रस्य मुखचित्रम्"></figure>'
 s=(BASE/'reader.html').read_text(encoding='utf8').replace('<!--NAV-->',''.join(nav)).replace('<!--CONTENT-->',''.join(parts)).replace('<!--HOME-->','../index.html' if public else '../../docs/index.html').replace('<!--COVER-->',cover).replace('<!--VERBINDEX-->',verb_index(data)+study_indices(data))
 (out/'index.html').write_text(s,encoding='utf8')
 if not standalone:
  (out/'art').mkdir(exist_ok=True)
  for f in art.values():
   for fn in f:shutil.copyfile(BASE/'art'/fn,out/'art'/fn)
 print('KALIVIDAMBANAM BUILD OK:',len(data),'verses;',sum(map(len,art.values())),'illustrations;',sum(len(v['grammar']) for v in data),'grammar/compound entries;',sum(len(v['sandhi']) for v in data),'sandhi entries')
 return out/'index.html'
def add_public(out):
 out=Path(out);build(out/'kalividambanam');p=out/'index.html';s=p.read_text(encoding='utf8');anchor='</a></div><details><summary>ग्रन्थसन्दर्भाः';assert s.count(anchor)==1,'Library template differs'
 card='</a><a class="book" href="kalividambanam/index.html"><svg viewBox="0 0 90 62" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M45 52Q26 39 8 45V10Q28 4 45 18Q62 4 82 10V45Q64 39 45 52Z M45 18V52 M18 20L35 24 M18 30L35 34 M55 24L72 20 M55 34L72 30"/></svg><span class="sub">महाकविः नीलकण्ठदीक्षितः · व्यङ्ग्यकाव्यम्</span><h2>कलिविडम्बनम्</h2><p>सचित्रम् · १०२ श्लोकाः</p><p class="sub">व्याकरणदीपिका · मम टिप्पण्यः</p><span class="enter">अध्ययनम् →</span></a></div><details><summary>ग्रन्थसन्दर्भाः'
 p.write_text(s.replace(anchor,card,1),encoding='utf8')
if __name__=='__main__':
 try:build(ROOT/'private/kalividambanam',False)
 except Exception as e:print('BUILD STOPPED:',e);sys.exit(1)
