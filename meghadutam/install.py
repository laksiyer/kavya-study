"""Integrate with the existing Kavya Study v0.7 build, without changing its reader or data."""
from pathlib import Path
import shutil, sys
ROOT=Path(__file__).resolve().parent.parent
BACKUP=ROOT/'private'/'meghadutam'/'integration-backup'

def main():
    b=ROOT/'build-site.py'; g=ROOT/'publish-site.py'
    if not b.is_file() or not g.is_file():raise ValueError('Existing Kavya Study build-site.py and publish-site.py are required. Extract into the permanent project folder.')
    if not (ROOT/'private'/'meghadutam'/'notes').is_dir():raise ValueError('Missing Meghadutam notes.')
    if not (ROOT/'.gitignore').is_file() or '/private/' not in (ROOT/'.gitignore').read_text(encoding='utf-8-sig').splitlines():raise ValueError('private/ is not explicitly ignored. Stop and review.')
    btext=b.read_text(encoding='utf-8-sig');gtext=g.read_text(encoding='utf-8-sig')
    if 'from meghadutam.build import add_public' not in btext:
        anchor="        (out/'.nojekyll').touch()"
        if btext.count(anchor)!=1:raise ValueError('Build script differs from expected v0.7 layout. Nothing patched.')
        btext=btext.replace(anchor,"        from meghadutam.build import add_public\n        add_public(out)\n"+anchor,1)
    old_marker="MEGHADUTAM_FILES = {'meghadutam/build.py','meghadutam/install.py','meghadutam/reader.html','meghadutam/README.md','meghadutam/PROJECT_STATUS.md','setup-meghadutam.bat','open-meghadutam.bat','docs/meghadutam/index.html'}"
    marker=old_marker[:-1]+",'meghadutam/library.html','docs/kumarasambhava.html'}"
    if marker not in gtext:
        if old_marker in gtext:gtext=gtext.replace(old_marker,marker,1)
        else:
            anchor='def allowed(p):\n    return p in ROOT_FILES or '
            if gtext.count(anchor)!=1:raise ValueError('Safety checker differs from expected layout. Nothing patched.')
            gtext=gtext.replace(anchor,marker+'\n'+anchor+'p in MEGHADUTAM_FILES or ',1)
    # Validate the resulting code before modifying either file.
    compile(btext,str(b),'exec');compile(gtext,str(g),'exec')
    BACKUP.mkdir(parents=True,exist_ok=True)
    for f,text in [(b,btext),(g,gtext)]:
        if f.read_text(encoding='utf-8-sig')!=text:
            if not (BACKUP/f.name).exists():shutil.copy2(f,BACKUP/f.name)
            f.write_text(text,encoding='utf8')
    # Keep the existing main instructions; append a brief module pointer only.
    a=ROOT/'AGENTS.md'
    if a.is_file():
        t=a.read_text(encoding='utf-8-sig'); tag='## Meghadūtam module'
        if tag not in t:a.write_text(t.rstrip()+'\n\n'+tag+'\nSee meghadutam/README.md and meghadutam/PROJECT_STATUS.md. Text-only reader; editable private Markdown; preserve raw sources, uncertain attributions, and all English in closed dropdowns. Do not publish unapproved new notes.\n',encoding='utf8')
    print('Meghadutam integration ready. Previous scripts backed up privately; no existing Kumārasambhava content changed.')
if __name__=='__main__':
    try:main()
    except Exception as e:print('SETUP STOPPED:',e);sys.exit(1)
