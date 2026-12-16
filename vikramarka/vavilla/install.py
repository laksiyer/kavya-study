"""Install additive hooks; stop rather than guess when the existing build differs."""
from pathlib import Path
import re,sys,shutil
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
ALLOWED={'vikramarka/vavilla/'+n for n in ('build.py','install.py','template.html','reader.css','AGENTS.md','README.md')}|{'setup-vavilla.bat','docs/vikramarka/vavilla.html'}
def main():
    b=ROOT/'build-site.py';p=ROOT/'publish-site.py'
    if '/private/' not in (ROOT/'.gitignore').read_text(encoding='utf-8-sig').splitlines():raise ValueError('private/ is not explicitly ignored')
    bt=b.read_text(encoding='utf-8-sig');pt=p.read_text(encoding='utf-8-sig')
    if 'add_vavilla(out)' not in bt:
        matches=list(re.finditer(r'^([ \t]+)add_vikramarka\(out\)[ \t]*$',bt,re.M))
        if len(matches)!=1:raise ValueError('Expected existing Vikramarka public build hook not found uniquely; no edits made.')
        m=matches[0];i=m.group(1);bt=bt[:m.end()]+'\n'+i+'from vikramarka.vavilla.build import add_public as add_vavilla\n'+i+'add_vavilla(out)'+bt[m.end():]
    if 'VAVILLA_FILES = ' not in pt:
        anchor='def allowed(p):\n'
        if pt.count(anchor)!=1:raise ValueError('Publish checker differs; no edits made.')
        pt=pt.replace(anchor,'VAVILLA_FILES = '+repr(sorted(ALLOWED))+'\n'+anchor+'    if p in VAVILLA_FILES: return True\n',1)
    for f,t in [(b,bt),(p,pt)]:compile(t,str(f),'exec')
    backup=ROOT/'private/vikramarka/vavilla/integration-backup';backup.mkdir(parents=True,exist_ok=True)
    for f,t in [(b,bt),(p,pt)]:
        if f.read_text(encoding='utf-8-sig')!=t:
            if not (backup/f.name).exists():shutil.copy2(f,backup/f.name)
            f.write_text(t,encoding='utf8')
    print('Vavilla companion hook installed. Main Vikramarka reader and other works retained.')
if __name__=='__main__':
    try:main()
    except Exception as e:print('SETUP STOPPED:',e);sys.exit(1)
