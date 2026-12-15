from pathlib import Path
import csv,json,shutil,sys,subprocess
ROOT=Path(__file__).resolve().parent.parent; BASE=ROOT/'private/meghadutam'; SEED=BASE/'v07-seed'
def main():
    if '/private/' not in (ROOT/'.gitignore').read_text(encoding='utf-8-sig').splitlines(): raise ValueError('private/ must be ignored.')
    if not (BASE/'notes/MD_1.6.md').is_file():raise ValueError('Install Meghadutam v0.6 first.')
    backup=BASE/'integration-backup/v07';backup.mkdir(parents=True,exist_ok=True)
    for folder in ['notes','scholarship']:
        for src in (SEED/folder).glob('*.md'):
            dst=BASE/folder/src.name
            if dst.exists() and dst.read_bytes()!=src.read_bytes():raise ValueError('Existing local file differs; review before merging: '+str(dst))
    pub=ROOT/'publish-site.py';text=pub.read_text(encoding='utf-8-sig')
    files=['meghadutam/install-v07.py','setup-meghadutam-v07.bat','shared-audio/reader.js','shared-audio/reader.css','shared-audio/panel.html','shared-audio/README.md','shared-audio/test.cjs','shared-audio/manifest.example.json']
    anchor='def allowed(p):\n    return '
    if 'SHARED_AUDIO_FILES = ' not in text:
        if text.count(anchor)!=1:raise ValueError('Unknown publish checker structure.')
        text=text.replace(anchor,'SHARED_AUDIO_FILES = '+repr(files)+'\n'+anchor+'p in SHARED_AUDIO_FILES or ',1)
    compile(text,str(pub),'exec')
    for folder in ['notes','scholarship']:
        for src in (SEED/folder).glob('*.md'):
            dst=BASE/folder/src.name
            if not dst.exists():shutil.copy2(src,dst)
    gf=BASE/'scholarship/grammar.tsv'
    with gf.open(encoding='utf-8-sig',newline='') as f:old=list(csv.DictReader(f,delimiter='\t'))
    with (SEED/'grammar.tsv').open(encoding='utf-8-sig',newline='') as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;new=list(r)
    key=lambda x:tuple(x[k] for k in fields)
    keys={key(x) for x in old}; verses={x['verse'] for x in new};existing={key(x) for x in old if x['verse'] in verses}
    if existing and not existing.issubset({key(x) for x in new}):raise ValueError('Local grammar rows for verses 7–10 differ; merge manually.')
    if not (backup/gf.name).exists():shutil.copy2(gf,backup/gf.name)
    with gf.open('w',encoding='utf8',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(old+[x for x in new if key(x) not in keys])
    mf=BASE/'approved-files.json';manifest=json.loads(mf.read_text(encoding='utf-8-sig'))
    if not (backup/mf.name).exists():shutil.copy2(mf,backup/mf.name)
    for i in range(7,11):
        name=f'MD_1.{i}.md'
        if name not in manifest['approved']:manifest['approved'].append(name)
    mf.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    if not (backup/pub.name).exists():shutil.copy2(pub,backup/pub.name)
    pub.write_text(text,encoding='utf8')
    print('Meghadutam 7–10 and shared audio ready. Run existing build-site.bat. Existing notes retained.')
if __name__=='__main__':
    try:main()
    except Exception as e:print('SETUP STOPPED:',e);sys.exit(1)
