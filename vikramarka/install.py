"""Add third reader to existing library build; do not replace either existing reader."""
from pathlib import Path
import sys,shutil,re,json
ROOT=Path(__file__).resolve().parent.parent
BACKUP=ROOT/'private/vikramarka/integration-backup'
FILES={'vikramarka/build.py','vikramarka/install.py','vikramarka/reader.html','vikramarka/README.md','vikramarka/PROJECT_STATUS.md','vikramarka/AGENTS.md','setup-vikramarka.bat','open-vikramarka.bat','docs/vikramarka/index.html'}
def main():
    base=ROOT/'private/vikramarka'
    for name in ('Vikramarka_Charitram.md','reading-aids.json'):
        if not (base/name).exists(): shutil.copy2(base/'release-seed'/name,base/name)
    # Merge only new anchors; keep any local changes and back up the original aid file.
    aidfile=base/'reading-aids.json'
    local=json.loads(aidfile.read_text(encoding='utf-8-sig'))
    incoming=json.loads((base/'release-seed/reading-aids.json').read_text(encoding='utf-8-sig'))
    source=(base/'Vikramarka_Charitram.md').read_text(encoding='utf-8-sig')
    main=source.split('## Appendix — Reconstructions & Verifications from the 1944 Vavilla Edition',1)[0]
    parts=re.split(r'^## (.+)$',main[main.index('## पीठिका'):],flags=re.M)
    sections=list(zip(parts[1::2],parts[2::2]))
    if len(sections)!=34:raise ValueError('Unexpected section count; review local source first.')
    anchored={}
    for i,(_,body) in enumerate(sections):
        key='p' if i==0 else 'e' if i==33 else str(i)
        anchored[key]={b.strip() for b in re.split(r'\n\s*\n',body)}
        anchored[key].update(re.findall(r'^\^(v-\d+)$',body,flags=re.M))
    existing={(a['section'],a['original']) for a in local}
    new=[]; skipped=0
    for a in incoming:
        k=(a['section'],a['original'])
        if k in existing:continue
        if a['original'] not in anchored.get(a['section'],set()):
            skipped+=1;continue
        new.append(a);existing.add(k)
    if new:
        BACKUP.mkdir(parents=True,exist_ok=True)
        backup=BACKUP/'reading-aids-before-v06.json'
        if not backup.exists():shutil.copy2(aidfile,backup)
        aidfile.write_text(json.dumps(local+new,ensure_ascii=False,indent=2),encoding='utf8')
    print(f'Reading aids: {len(new)} new anchors merged; {skipped} source mismatches skipped; existing entries retained.')
    for item in json.loads((ROOT/'vikramarka/art/manifest.json').read_text(encoding='utf8')).values():
        fn=item['file']; assert re.fullmatch(r'[a-z0-9-]+\.(svg|webp)',fn)
        FILES.update({'vikramarka/art/'+fn,'docs/vikramarka/art/'+fn})
    FILES.update({'vikramarka/art/manifest.json','vikramarka/translations.json','vikramarka/chapter-study.json','vikramarka/ILLUSTRATION_BRIEFS.md','vikramarka/chapter-summaries.json','vikramarka/extra-study.json'})
    b=ROOT/'build-site.py';g=ROOT/'publish-site.py'
    if not (ROOT/'meghadutam/library.html').is_file():raise ValueError('Install the existing Kavya library update first.')
    if '/private/' not in (ROOT/'.gitignore').read_text(encoding='utf-8-sig').splitlines():raise ValueError('private/ is not explicitly ignored.')
    bt=b.read_text(encoding='utf-8-sig');gt=g.read_text(encoding='utf-8-sig')
    anchor='        add_public(out)\n'
    patch='        from vikramarka.build import add_public as add_vikramarka\n        add_vikramarka(out)\n'
    if patch not in bt:
        if bt.count(anchor)!=1:raise ValueError('Run the previous setup-meghadutam.bat first; expected library build hook absent.')
        bt=bt.replace(anchor,anchor+patch,1)
    if 'VIKRAMARKA_FILES = ' not in gt:
        anchor2='def allowed(p):\n    return '
        if gt.count(anchor2)!=1:raise ValueError('Publish safety checker differs; cannot safely patch.')
        gt=gt.replace(anchor2,'VIKRAMARKA_FILES = '+repr(sorted(FILES))+'\n'+anchor2+'p in VIKRAMARKA_FILES or ',1)
    else:
        gt=re.sub(r'^VIKRAMARKA_FILES = .*$', 'VIKRAMARKA_FILES = '+repr(sorted(FILES)),gt,count=1,flags=re.M)
    for f,t in [(b,bt),(g,gt)]:compile(t,str(f),'exec')
    BACKUP.mkdir(parents=True,exist_ok=True)
    for f,t in [(b,bt),(g,gt)]:
        if f.read_text(encoding='utf-8-sig')!=t:
            if not (BACKUP/f.name).exists():shutil.copy2(f,BACKUP/f.name)
            f.write_text(t,encoding='utf8')
    agents=ROOT/'AGENTS.md'
    marker='## Vikramārka module handoff'
    if not agents.exists() or marker not in agents.read_text(encoding='utf-8-sig'):
        with agents.open('a',encoding='utf8') as f:
            f.write('\n\n'+marker+'\nRead vikramarka/AGENTS.md and vikramarka/PROJECT_STATUS.md before changing this module. Preserve both other readers and all private source files.\n')
    print('Vikramarka integration ready. Other readers unchanged; original build scripts backed up under private/.')
if __name__=='__main__':
    try:main()
    except Exception as e:print('SETUP STOPPED:',e);sys.exit(1)
