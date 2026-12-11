"""Import the openly available Sanskrit Wikisource transcription into the private reader.
No third-party Python libraries. No personal data uploaded. Does not alter original notes.
Usage: py -3 import-mallinatha.py [optional saved chapter plain text file]
"""
import datetime, json, pathlib, re, sys, urllib.parse, urllib.request
from html.parser import HTMLParser
from kavya_download import download
ROOT=pathlib.Path(__file__).resolve().parent
TITLE='कुमारसम्भवम् - मल्लिनाथः/प्रथमः सर्गः'
API='https://sa.wikisource.org/w/api.php'
URL='https://sa.wikisource.org/wiki/'+urllib.parse.quote(TITLE.replace(' ','_'))
LICENSE='https://creativecommons.org/licenses/by-sa/4.0/'
class TextParser(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.parts=[]
    def handle_data(self,s): self.parts.append(s)
    def handle_starttag(self,t,a):
        if t in ('p','br','div','li','tr','h2','h3','blockquote'): self.parts.append('\n')
    def handle_endtag(self,t):
        if t in ('p','div','li','tr','blockquote'): self.parts.append('\n')

def extract(raw):
    starts=list(re.finditer(r'मल्लि\s*[oO०0॰°]\s*[-–—]*\s*',raw))
    end=re.compile(r'(?:॥|।\s*।|\|\|)\s*[१1]\s*\.\s*([०-९0-9]+)\s*(?:॥|।\s*।|\|\|)')
    trans=str.maketrans('०१२३४५६७८९','0123456789')
    out={}
    seen=[]
    issues=[]
    pilot_order=[]
    for i,m in enumerate(starts):
        chunk=raw[m.end(): starts[i+1].start() if i+1<len(starts) else len(raw)]
        hit=end.search(chunk)
        if not hit: continue
        n=int(hit.group(1).translate(trans))
        text=re.sub(r'\s+',' ',chunk[:hit.start()]).strip()
        if n in seen:
            if 1 <= n <= 17:
                raise ValueError(f'Duplicate commentary number {n} within pilot; inspect source.')
            issues.append(f'Duplicate commentary number {n} outside pilot; not imported.')
        seen.append(n)
        if not 1 <= n <= 17:
            continue
        if len(text)<60: raise ValueError(f'Suspiciously short commentary {n}; inspect source.')
        pilot_order.append(n)
        out[n]=text
    if pilot_order != list(range(1,18)):
        raise ValueError(f'Unexpected pilot numbering/order {pilot_order}; inspect source. Existing reader unchanged.')
    return out, seen, issues

def fetch():
    args={'action':'parse','page':TITLE,'prop':'text|revid','format':'json','formatversion':'2','redirects':'1'}
    result=json.loads(download(API+'?'+urllib.parse.urlencode(args),headers={'User-Agent':'KavyaStudyLocal/0.7 (educational Sanskrit study; single page download)'},timeout=40))['parse']
    parser=TextParser(); parser.feed(result['text']); return ''.join(parser.parts), result.get('revid')

def main():
    if len(sys.argv)>1:
        raw=pathlib.Path(sys.argv[1]).read_text(encoding='utf-8-sig'); rev=None
    else: raw,rev=fetch()
    # Store complete source chapter separately for later checking, including non-pilot verses.
    archive=ROOT/'private'/'sources'; archive.mkdir(exist_ok=True)
    (archive/'mallinatha-sarga01-wikisource.txt').write_text(raw,encoding='utf8')
    out,seen,issues=extract(raw)
    for issue in issues: print("WARNING:",issue)
    missing=sorted(set(range(1,18))-out.keys())
    if missing: raise ValueError(f'Could not confidently map pilot verses {missing}. Raw text saved to private/sources; existing reader unchanged.')
    source=URL if rev is None else 'https://sa.wikisource.org/w/index.php?oldid='+str(rev)
    data={f'KS-01-{n:03}':{'status':'विकिस्रोतः · पाठपरीक्षा अपेक्षिता','text':out[n],'sources':[{'label':f'विकिस्रोतः · सञ्जीविनी · १.{n}','url':source},{'label':'Wikisource transcription · CC BY-SA','url':LICENSE}]} for n in range(1,18)}
    target=ROOT/'private'/'mallinatha-import.js'; temp=target.with_suffix('.tmp')
    temp.write_text('window.KAVYA_MALLINATHA_IMPORT = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n',encoding='utf8'); temp.replace(target)
    (archive/'mallinatha-import-report.json').write_text(json.dumps({'source':source,'revision':rev,'imported_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'recognized_commentary_numbers':seen,'numbering_warnings':issues,'displayed':list(range(1,18)),'status':'uncollated digital witness; whitespace normalized only','license':LICENSE},ensure_ascii=False,indent=2),encoding='utf8')
    print(f'Success: {len(out)} pilot verse commentaries imported (1.1-1.17). Source remains uncollated. Run build-site.bat.')
if __name__=='__main__':
    try: main()
    except Exception as e: print('IMPORT NOT COMPLETED:',e); sys.exit(1)
