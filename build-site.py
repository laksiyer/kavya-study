"""Generate only allowlisted public assets. Standard-library Python 3.8+."""
import json, re, shutil, tempfile, os, sys
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent
PRIVATE=ROOT/'private'
DOCS=ROOT/'docs'
KEYS={'padaccheda','mallinatha','mallinatha_en','kale_translation','kale_notes','translation','grammar','alankara','rasa','dhvani','metre','anvaya','dhatus','pratipadikas'}
LICENSES={'CC0','Public domain','CC BY 4.0','CC BY-SA 4.0','CC BY 2.0','CC BY 3.0','CC BY-SA 3.0','Own work / permission'}
LICENSE_URLS={'CC BY 2.0':'https://creativecommons.org/licenses/by/2.0/','CC0':'https://creativecommons.org/publicdomain/zero/1.0/','CC BY 4.0':'https://creativecommons.org/licenses/by/4.0/','CC BY-SA 4.0':'https://creativecommons.org/licenses/by-sa/4.0/','CC BY 3.0':'https://creativecommons.org/licenses/by/3.0/','CC BY-SA 3.0':'https://creativecommons.org/licenses/by-sa/3.0/'}

def readjs(path, variable, extra=False):
    text=path.read_text(encoding='utf-8-sig')
    m=re.match(r'\s*window\.'+re.escape(variable)+r'\s*=\s*', text)
    if not m: raise ValueError('Unexpected JS data format: '+path.name)
    data,end=json.JSONDecoder().raw_decode(text[m.end():])
    tail=text[m.end()+end:].strip()
    if tail not in ('',';') and not (extra and re.fullmatch(r';\s*window\.KAVYA_COVER\s*=\s*"[A-Za-z0-9._-]+"\s*;?',tail)):
        raise ValueError('Unexpected trailing content: '+path.name)
    return data

def writejs(path,var,data):
    path.write_text('window.'+var+' = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n',encoding='utf8')

def http(url):
    return isinstance(url,str) and urlsplit(url).scheme in ('https','http') and bool(urlsplit(url).netloc)

def layer(obj):
    if not isinstance(obj,dict): raise ValueError('Invalid scholarly record')
    result={k:obj[k] for k in ('status','text','english') if isinstance(obj.get(k),str)}
    if 'sources' in obj:
        result['sources']=[{'label':r['label'],'url':r['url']} for r in obj['sources'] if isinstance(r.get('label'),str) and http(r.get('url'))]
    return result

def replace(text,old,new):
    if text.count(old)!=1: raise ValueError('Reader template changed; review public adaptation: '+old[:90])
    return text.replace(old,new)

def render_public(template):
    t=template
    for a,b in [
      ('कुमारसम्भवम् · ०.३','कुमारसम्भवम् · ०.७'),
      ('<img id="cover" alt="Original manuscript cover illustration">',''),
      (" $('cover').src=img(window.KAVYA_COVER);",' '),
      ('<strong>Private study prototype.</strong> Images are the author\'s original selections; publication rights are not yet verified. The text and notes are transcribed from the manuscript, not yet collated against an edition.','<strong>अध्ययनसंस्करणम् · पाठपरीक्षा प्रचलति।</strong> चित्राणि प्रकाशनानुमत्यनन्तरं योज्यन्ते। <details><summary>English: scope and editorial status</summary><p>Himālaya description, verses 1–17: draft translations, padaccheda, selected verbal and nominal analyses, and extended English commentary renderings. Digital source imports, when present, are provisional and require collation. Only rights-cleared images are included. Original study notes are separately preserved.</p></details>'),
      ('Version 0.3 · Private study','Version 0.7 · First-release candidate'),
      ('सञ्जीविनी: स्थानीय आयातः · पाठपरीक्षा अपेक्षिता। Kale import pending.','सञ्जीविनी · पाठपरीक्षा अपेक्षिता। <details><summary>English: sources and attribution</summary><p>Editorial study material is provisional. Sanskrit Wikisource transcription excerpts are attributed through the linked source pages and their contribution histories; <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a> applies to the transcription material as applicable. No full commentary or Kale notes are claimed unless actually supplied.</p><p><a href="credits.html">Image credits and source information</a></p></details>'),
      ('<script src="himalaya-study.js"></script>',''),('<script src="himalaya-17.js"></script>',''),('<script src="private/kale-import.js"></script>',''),('src="private/data.js"','src="data.js"'),('src="private/scholarship.js"','src="scholarship.js"'),('src="private/mallinatha-import.js"','src="mallinatha-import.js"'),
      ("img=f=>'private/images/'","img=f=>'images/'"),
      ("'१.'+dev(v.number)+' · Original image '",'\'१.\'+dev(v.number)+\' · Image \''),
      ('aria-label="Enlarge original image ${i+1}"','aria-label="Enlarge image ${i+1}"'),
      ('मूलचित्रम् ${dev(i+1)} · private','चित्रम् ${dev(i+1)} · <a href="credits.html#${esc(f)}">स्रोतः</a>'),
      ('${v.id} · manuscript','${v.id} · पाठपरीक्षा अपेक्षिता'),
      ("${!images?' · No embedded picture in this verse.':''}","${!images?'चित्राणि अद्यापि न प्रकाशितानि।':''}"),
    ]: t=replace(t,a,b)
    t=t.replace('</style>','.intro{grid-template-columns:1fr}.private details{margin-top:8px;padding-bottom:0}.private summary{font-size:14px}</style>',1)
    # Don't display English visual descriptions outside a dropdown in the public edition.
    t=t.replace('${esc(v.visual_intent)}${!images?', '${!images?')
    t=t.replace("img=f=>'images/'+encodeURIComponent(f)+'.webp'","img=f=>'images/'+encodeURIComponent(f)+(f.startsWith('ks-')?'':'.webp')")
    if 'private/' in t: raise ValueError('Public template contains private path')
    return t

def main():
    if DOCS.is_symlink() or PRIVATE.is_symlink(): raise ValueError('Symlinked output/input directory is not supported')
    config=PRIVATE/'public-release.json'
    settings=json.loads((config if config.exists() else ROOT/'public-release.example.json').read_text(encoding='utf-8-sig'))
    source=readjs(PRIVATE/'data.js','KAVYA_DATA',True)
    for v in readjs(ROOT/'himalaya-17.js','KAVYA_HIMALAYA_EXTRA'):
        if not any(x['id']==v['id'] for x in source): source.append(v)
    source.sort(key=lambda v:v['number'])
    scholar=readjs(PRIVATE/'scholarship.js','KAVYA_SCHOLARSHIP')
    for k,rec in readjs(ROOT/'himalaya-study.js','KAVYA_HIMALAYA_STUDY').items():
        scholar.setdefault(k,{}).update(rec)
    if (PRIVATE/'kale-import.js').is_file():
        for k,rec in readjs(PRIVATE/'kale-import.js','KAVYA_KALE_IMPORT').items():
            scholar.setdefault(k,{}).update({key:value for key,value in rec.items() if key in ('kale_notes','kale_translation')})
    imported=readjs(PRIVATE/'mallinatha-import.js','KAVYA_MALLINATHA_IMPORT') if settings.get('publish_imported_mallinatha',False) or settings.get('publish_himalaya_import',False) else {}
    approved=settings.get('approved_images',{})
    notes=settings.get('approved_notes',{})
    ids={v['id'] for v in source}
    if len(ids)!=len(source) or set(notes)-ids: raise ValueError('Duplicate verse or unknown note ID')
    replacements=json.loads((ROOT/'himalaya-image-sources.json').read_text(encoding='utf8'))
    replacement_by_original={a['original']:a for a in replacements}
    copied={}
    used=set(); data=[]; public_scholar={}; public_import={}
    for v in source:
        vid=v['id']; files=[]
        for f in v['images']:
            if f not in approved:
                alt=replacement_by_original.get(f)
                if alt and alt['verse']==vid:
                    fn=alt['replacement']; sourcefile=PRIVATE/'replacements'/fn
                    if sourcefile.is_file() and not sourcefile.is_symlink():
                        if not sourcefile.read_bytes().startswith(b'\xff\xd8\xff'): raise ValueError('Replacement is not a JPEG: '+fn)
                        files.append(fn); copied[fn]=sourcefile; approved[fn]={**alt,'approved':True}
                continue
            if not re.fullmatch(r'[A-Za-z0-9._-]+',f) or f in ('.','..'): raise ValueError('Invalid image filename')
            a=approved[f]
            if a.get('license') not in LICENSES or not http(a.get('source')) or not a.get('creator') or not a.get('credit') or a.get('approved') is not True:
                raise ValueError('Missing image approval, license or attribution: '+f)
            p=PRIVATE/'images'/(f+'.webp')
            if p.is_symlink() or not p.is_file(): raise ValueError('Missing approved image: '+f)
            files.append(f); used.add(f)
        # User approved the existing personal study notes for this pilot; future verses require explicit review.
        pilot_ids={f'KS-01-{i:03d}' for i in range(1,18)}
        n=notes.get(vid,v['original_notes'] if vid in pilot_ids and settings.get('publish_pilot_author_notes',True) else [])
        if not isinstance(n,list) or not all(isinstance(x,str) for x in n): raise ValueError('Approved notes must be text lists')
        data.append({'id':vid,'number':v['number'],'mula':v['mula'],'original_notes':n,'images':files,'links':[],'visual_intent':'; '.join(approved[f]['credit'] for f in files)})
        public_scholar[vid]={k:layer(o) for k,o in scholar.get(vid,{}).items() if k in KEYS}
        if vid in imported:
            rec=layer(imported[vid]); sources=rec.get('sources',[])
            if not any('sa.wikisource.org'==urlsplit(r['url']).hostname for r in sources) or not any('creativecommons.org/licenses/by-sa/' in r['url'] for r in sources): raise ValueError('Imported commentary missing source/license: '+vid)
            public_import[vid]=rec
    if set(approved)-used-set(copied): raise ValueError('Approval references images not used by current reader')
    html=render_public((ROOT/'index.html').read_text(encoding='utf-8'))
    from html import escape
    with tempfile.TemporaryDirectory(prefix='.public-build-',dir=ROOT) as tmp:
        out=Path(tmp)/'site';out.mkdir();(out/'images').mkdir()
        for f in sorted(used): shutil.copyfile(PRIVATE/'images'/(f+'.webp'),out/'images'/(f+'.webp'))
        for f,sourcefile in copied.items(): shutil.copyfile(sourcefile,out/'images'/f)
        (out/'index.html').write_text(html,encoding='utf8')
        writejs(out/'data.js','KAVYA_DATA',data);writejs(out/'scholarship.js','KAVYA_SCHOLARSHIP',public_scholar);writejs(out/'mallinatha-import.js','KAVYA_MALLINATHA_IMPORT',public_import)
        def license_html(name):
            return f'<a href="{LICENSE_URLS[name]}">{escape(name)}</a>' if name in LICENSE_URLS else escape(name)
        credits=''.join(f'<li id="{escape(f)}">{escape(approved[f]["credit"])} — {escape(approved[f]["creator"])} — {license_html(approved[f]["license"])}. <a href="{escape(approved[f]["source"],quote=True)}">Source</a></li>' for f in sorted(used|set(copied))) or '<li>No illustrations cleared for this release.</li>'
        (out/'credits.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Credits | Kavya Study</title><style>body{font:17px/1.7 system-ui;max-width:800px;margin:2rem auto;padding:0 1rem;background:#fffdfa;color:#304d40}</style><h1>चित्रस्रोतांसि · Image credits</h1><a href="index.html">Back to reader</a><ul>'+credits+'</ul><p>Commentary transcription references and licenses are shown in the reader.</p></html>',encoding='utf8')
        from meghadutam.build import add_public
        add_public(out)
        from vikramarka.build import add_public as add_vikramarka
        add_vikramarka(out)
        from vikramarka.vavilla.build import add_public as add_vavilla
        add_vavilla(out)
        from kalividambanam.build import add_public as add_kalividambanam
        add_kalividambanam(out)
        (out/'.nojekyll').touch()
        # Never merge into old output: stale images must disappear. Refuse to overwrite arbitrary folders.
        if DOCS.exists() and not (DOCS/'.kavya-generated').is_file(): raise ValueError('Existing docs folder not owned by this builder. Back it up and rename it first.')
        (out/'.kavya-generated').write_text('Generated by build-site.py; do not edit here.\n',encoding='utf8')
        old=Path(tmp)/'previous'
        if DOCS.exists(): DOCS.rename(old)
        try: out.rename(DOCS)
        except Exception:
            if old.exists(): old.rename(DOCS)
            raise
    print(f'PUBLIC BUILD OK: {len(data)} verses; {len(used)+len(copied)} approved images; {sum(bool(v["original_notes"]) for v in data)} approved note sets; {len(public_import)} imported commentaries.')
    print('Open docs/index.html to review. Nothing uploaded.')
if __name__=='__main__':
    try: main()
    except Exception as e: print('BUILD STOPPED:',e);sys.exit(1)
