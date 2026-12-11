"""Import the public-domain 1917 Kale translation and notes from the digitized chapter.
Preserves OCR text as-is apart from whitespace. Refuses ambiguous boundaries.
Optional arguments: two saved UTF-8 HTML or plain-text files (translation, notes).
"""
import json,re,sys,urllib.request,pathlib,datetime
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parent
BASE='https://vishvasa.github.io/purANam/shaivam/kAvyam/padyam/kAlidAsaH_kumAra-sambhavam/TIkAH/kAle/'
URLS=[BASE+'02_TRANSLATION/01/',BASE+'03_NOTES/01/']
class Reader(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True);self.parts=[];self.skip=[]
 def handle_starttag(self,t,a):
  if t in ('script','style','nav'): self.skip.append(t)
  if t in ('p','br','li','div','h1','h2','h3','article'): self.parts.append(' ')
 def handle_endtag(self,t):
  if self.skip and self.skip[-1]==t:self.skip.pop()
  if t in ('p','div','li','article'):self.parts.append(' ')
 def handle_data(self,s):
  if not self.skip:self.parts.append(s)
def as_text(raw):
 if '<html' in raw.lower() or '<body' in raw.lower():
  p=Reader();p.feed(raw);raw=''.join(p.parts)
 return re.sub(r'\s+',' ',raw).strip()
def parse(raw,kind):
 text=as_text(raw)
 if kind=='translation':
  # The inspected witness has lost the numbers of verses 3 and 9.
  if not re.search(r'\(\s*3\.\s*\)',text):text,n=re.subn(r'(?=Snow could not be a destroyer of beauty)', '(3.) ',text,count=1,flags=re.I)
  if not re.search(r'\(\s*9\.\s*\)',text):text,n=re.subn(r'(?=Where the odour, born of the milky juice)', '(9.) ',text,count=1,flags=re.I)
  pattern=r'\(\s*(\d{1,2})\.\s*\)'
 else:
  # OCR in the inspected witness renders the next boundary as ‘Sl. • (18.)’.
  text=re.sub(r'Sl\.\s*•\s*\(\s*18\.\s*\)', '(Sl.) 18.',text,flags=re.I)
  pattern=r'\(\s*Sl\s*\.?\s*\)\s*(\d{1,2})\s*\.?\s*'
 hits=list(re.finditer(pattern,text,re.I))
 # Find an unambiguous consecutive sequence 1...18, ignoring later material.
 candidates=[]
 for i,h in enumerate(hits):
  if int(h.group(1))!=1:continue
  selected=[];expected=1
  for j in hits[i:]:
   n=int(j.group(1))
   if n!=expected:break
   selected.append(j);expected+=1
   if expected==19:break
  if len(selected)==18:candidates.append(selected)
 if len(candidates)!=1:raise ValueError(f'{kind}: could not establish unique consecutive markers 1–18. Raw source saved for manual review.')
 selected=candidates[0];out={}
 for n,(a,b) in enumerate(zip(selected,selected[1:]),1):
  content=text[a.end():b.start()].strip()
  if len(content)<25:raise ValueError(f'{kind} {n}: suspiciously short block')
  out[n]=content
 return out
def main():
 archive=ROOT/'private'/'sources';archive.mkdir(parents=True,exist_ok=True)
 data={}; raw=[]
 for i,url in enumerate(URLS):
  if len(sys.argv)==3:s=pathlib.Path(sys.argv[i+1]).read_text(encoding='utf-8-sig')
  else:
   req=urllib.request.Request(url,headers={'User-Agent':'KavyaStudy/0.7 (public domain study text)'})
   with urllib.request.urlopen(req,timeout=45) as resp:s=resp.read().decode('utf-8')
  (archive/('kale-'+('translation' if i==0 else 'notes')+'-canto01.raw.txt')).write_text(s,encoding='utf8');raw.append(s)
 for i,kind in enumerate(('translation','notes')):
  for n,t in parse(raw[i],kind).items():
   data.setdefault(f'KS-01-{n:03}',{})['kale_'+kind]={'status':'Kale 1917 · uncorrected OCR; verify against print','text':t,'sources':[{'label':f'M. R. Kale · 1917 · {kind} I.{n} · digital transcription','url':URLS[i]},{'label':'1917 edition catalogue','url':'https://onlinebooks.library.upenn.edu/webbin/book/lookupid?key=olbp93921'}]}
 # Both layers complete before replacement.
 target=ROOT/'private'/'kale-import.js';tmp=target.with_suffix('.tmp');tmp.write_text('window.KAVYA_KALE_IMPORT = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n',encoding='utf8');tmp.replace(target)
 print('Kale: 17 verse translations and 17 note blocks imported; uncorrected OCR.')
if __name__=='__main__':
 try:main()
 except Exception as e: print('KALE IMPORT NOT COMPLETED:',e);sys.exit(1)
