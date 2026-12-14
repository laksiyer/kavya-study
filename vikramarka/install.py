"""Add third reader to existing library build; do not replace either existing reader."""
from pathlib import Path
import sys,shutil,re,json
ROOT=Path(__file__).resolve().parent.parent
BACKUP=ROOT/'private/vikramarka/integration-backup'
FILES={'vikramarka/build.py','vikramarka/install.py','vikramarka/reader.html','vikramarka/README.md','vikramarka/PROJECT_STATUS.md','setup-vikramarka.bat','open-vikramarka.bat','docs/vikramarka/index.html'}
def main():
    base=ROOT/'private/vikramarka'
    for name in ('Vikramarka_Charitram.md','reading-aids.json'):
        if not (base/name).exists(): shutil.copy2(base/'release-seed'/name,base/name)
    for item in json.loads((ROOT/'vikramarka/art/manifest.json').read_text(encoding='utf8')).values():
        fn=item['file']; assert re.fullmatch(r'[a-z0-9-]+\.(svg|webp)',fn)
        FILES.update({'vikramarka/art/'+fn,'docs/vikramarka/art/'+fn})
    FILES.update({'vikramarka/art/manifest.json','vikramarka/translations.json'})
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
    print('Vikramarka integration ready. Other readers unchanged; original build scripts backed up under private/.')
if __name__=='__main__':
    try:main()
    except Exception as e:print('SETUP STOPPED:',e);sys.exit(1)
