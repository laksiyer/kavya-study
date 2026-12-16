"""Fail-closed guard for the intended GitHub Pages repository. No force pushes."""
import subprocess, sys, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ROOT_FILES={'.gitignore','AGENTS.md','PROJECT_STATUS.md','README.md','index.html','open-study.bat','import-mallinatha.bat','import-mallinatha.py','build-site.py','build-site.bat','publish.bat','publish-site.py','preview-public.bat','check-public.bat','public-release.example.json','PUBLICATION.md','himalaya-study.js','himalaya-17.js','himalaya-image-sources.json','import-himalaya-images.py','import-himalaya-images.bat','import-kale.py','prepare-release.bat'}
DOC_FILES={'index.html','data.js','scholarship.js','mallinatha-import.js','credits.html','.nojekyll','.kavya-generated'}
def git(*args,check=True):
    r=subprocess.run(['git',*args],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if check and r.returncode: raise RuntimeError(r.stderr.decode('utf8','replace').strip() or 'git '+args[0]+' failed')
    return r

def paths(r): return [p.decode('utf8','replace') for p in r.stdout.split(b'\0') if p.strip()]
MEGHADUTAM_FILES = {'meghadutam/build.py','meghadutam/install.py','meghadutam/reader.html','meghadutam/README.md','meghadutam/PROJECT_STATUS.md','setup-meghadutam.bat','open-meghadutam.bat','docs/meghadutam/index.html','meghadutam/library.html','docs/kumarasambhava.html'}
VIKRAMARKA_FILES = ['docs/vikramarka/art/epilogue.webp', 'docs/vikramarka/art/prologue.webp', 'docs/vikramarka/art/story-02.webp', 'docs/vikramarka/art/story-03.webp', 'docs/vikramarka/art/story-04.webp', 'docs/vikramarka/art/story-05.webp', 'docs/vikramarka/art/story-06.webp', 'docs/vikramarka/art/story-07.webp', 'docs/vikramarka/art/story-08.webp', 'docs/vikramarka/art/story-09.webp', 'docs/vikramarka/art/story-10.webp', 'docs/vikramarka/art/story-11.webp', 'docs/vikramarka/art/story-12.webp', 'docs/vikramarka/art/story-13.webp', 'docs/vikramarka/art/story-14.webp', 'docs/vikramarka/art/story-15.webp', 'docs/vikramarka/art/story-16.webp', 'docs/vikramarka/art/story-17.webp', 'docs/vikramarka/art/story-18.webp', 'docs/vikramarka/art/story-19.webp', 'docs/vikramarka/art/story-20.webp', 'docs/vikramarka/art/story-21.webp', 'docs/vikramarka/art/story-22.webp', 'docs/vikramarka/art/story-23.webp', 'docs/vikramarka/art/story-24.webp', 'docs/vikramarka/art/story-25.webp', 'docs/vikramarka/art/story-26.webp', 'docs/vikramarka/art/story-27.webp', 'docs/vikramarka/art/story-28.webp', 'docs/vikramarka/art/story-29.webp', 'docs/vikramarka/art/story-30.webp', 'docs/vikramarka/art/story-31.webp', 'docs/vikramarka/art/story-32.webp', 'docs/vikramarka/art/throne.svg', 'docs/vikramarka/index.html', 'open-vikramarka.bat', 'setup-vikramarka.bat', 'vikramarka/AGENTS.md', 'vikramarka/ILLUSTRATION_BRIEFS.md', 'vikramarka/PROJECT_STATUS.md', 'vikramarka/README.md', 'vikramarka/art/epilogue.webp', 'vikramarka/art/manifest.json', 'vikramarka/art/prologue.webp', 'vikramarka/art/story-02.webp', 'vikramarka/art/story-03.webp', 'vikramarka/art/story-04.webp', 'vikramarka/art/story-05.webp', 'vikramarka/art/story-06.webp', 'vikramarka/art/story-07.webp', 'vikramarka/art/story-08.webp', 'vikramarka/art/story-09.webp', 'vikramarka/art/story-10.webp', 'vikramarka/art/story-11.webp', 'vikramarka/art/story-12.webp', 'vikramarka/art/story-13.webp', 'vikramarka/art/story-14.webp', 'vikramarka/art/story-15.webp', 'vikramarka/art/story-16.webp', 'vikramarka/art/story-17.webp', 'vikramarka/art/story-18.webp', 'vikramarka/art/story-19.webp', 'vikramarka/art/story-20.webp', 'vikramarka/art/story-21.webp', 'vikramarka/art/story-22.webp', 'vikramarka/art/story-23.webp', 'vikramarka/art/story-24.webp', 'vikramarka/art/story-25.webp', 'vikramarka/art/story-26.webp', 'vikramarka/art/story-27.webp', 'vikramarka/art/story-28.webp', 'vikramarka/art/story-29.webp', 'vikramarka/art/story-30.webp', 'vikramarka/art/story-31.webp', 'vikramarka/art/story-32.webp', 'vikramarka/art/throne.svg', 'vikramarka/build.py', 'vikramarka/chapter-study.json', 'vikramarka/chapter-summaries.json', 'vikramarka/extra-study.json', 'vikramarka/install.py', 'vikramarka/reader.html', 'vikramarka/translations.json']
KALIVIDAMBANAM_FILES = ['docs/kalividambanam/art/v001-1.webp', 'docs/kalividambanam/art/v001-2.webp', 'docs/kalividambanam/art/v010-1.webp', 'docs/kalividambanam/art/v014-1.webp', 'docs/kalividambanam/art/v023-1.webp', 'docs/kalividambanam/art/v031-1.webp', 'docs/kalividambanam/art/v041-1.webp', 'docs/kalividambanam/art/v050-1.webp', 'docs/kalividambanam/art/v058-1.webp', 'docs/kalividambanam/art/v082-1.webp', 'docs/kalividambanam/art/v094-1.webp', 'docs/kalividambanam/index.html', 'kalividambanam/AGENTS.md', 'kalividambanam/PROJECT_STATUS.md', 'kalividambanam/README.md', 'kalividambanam/art/manifest.json', 'kalividambanam/art/v001-1.webp', 'kalividambanam/art/v001-2.webp', 'kalividambanam/art/v010-1.webp', 'kalividambanam/art/v014-1.webp', 'kalividambanam/art/v023-1.webp', 'kalividambanam/art/v031-1.webp', 'kalividambanam/art/v041-1.webp', 'kalividambanam/art/v050-1.webp', 'kalividambanam/art/v058-1.webp', 'kalividambanam/art/v082-1.webp', 'kalividambanam/art/v094-1.webp', 'kalividambanam/build.py', 'kalividambanam/data.json', 'kalividambanam/install.py', 'kalividambanam/reader.html', 'open-kalividambanam.bat', 'setup-kalividambanam.bat']
SHARED_AUDIO_FILES = ['meghadutam/install-v07.py', 'setup-meghadutam-v07.bat', 'shared-audio/reader.js', 'shared-audio/reader.css', 'shared-audio/panel.html', 'shared-audio/README.md', 'shared-audio/test.cjs', 'shared-audio/manifest.example.json']
VAVILLA_FILES = ['docs/vikramarka/vavilla.html', 'setup-vavilla.bat', 'vikramarka/vavilla/AGENTS.md', 'vikramarka/vavilla/README.md', 'vikramarka/vavilla/build.py', 'vikramarka/vavilla/install.py', 'vikramarka/vavilla/reader.css', 'vikramarka/vavilla/template.html']
def allowed(p):
    if p in VAVILLA_FILES: return True
    return p in SHARED_AUDIO_FILES or p in KALIVIDAMBANAM_FILES or p in VIKRAMARKA_FILES or p in ROOT_FILES or p in MEGHADUTAM_FILES or (p.startswith('docs/') and (p[5:] in DOC_FILES or re.fullmatch(r'images/[A-Za-z0-9._-]+\.(?:webp|jpg)',p[5:])))
def guard():
    root=Path(git('rev-parse','--show-toplevel').stdout.decode().strip()).resolve()
    if root!=ROOT: raise RuntimeError('Run in kavya-study repository root, not a parent repository.')
    if git('check-ignore','--no-index','private/test.txt',check=False).returncode: raise RuntimeError('private/ is not ignored.')
    tracked=paths(git('ls-files','-z'))
    untracked=paths(git('ls-files','--others','--exclude-standard','-z'))
    # Inspect reachable branch/tag history, including fetched origin refs. Ignoring a file is not enough.
    history=paths(git('log','--all','--format=','--name-only','-z'))
    bad=sorted({p.strip('\n') for p in tracked+history+untracked if p.strip('\n') and not allowed(p.strip('\n'))})
    if bad: raise RuntimeError('Unexpected tracked/untracked/history paths; do not publish until inspected:\n'+'\n'.join(bad[:25]))
    print('Git path safety check passed. Review content and GitHub Desktop Changes before publishing.')

def main():
    guard()
    if '--check' in sys.argv: return
    branch=git('branch','--show-current').stdout.decode().strip()
    if branch!='main': raise RuntimeError('Expected branch main; use GitHub Desktop to switch.')
    remote=git('remote','get-url','origin').stdout.decode().strip()
    if remote not in {'https://github.com/laksiyer/kavya-study.git','https://github.com/laksiyer/kavya-study','git@github.com:laksiyer/kavya-study.git','git@github.com:laksiyer/kavya-study'}: raise RuntimeError('Origin is not the intended laksiyer/kavya-study repository.')
    if git('diff','--cached','--quiet',check=False).returncode: raise RuntimeError('Existing staged changes. Review/commit them in GitHub Desktop first.')
    # Fetch to check remote reachable history and reject diverged commits.
    git('fetch','origin');guard()
    exists=git('show-ref','--verify','--quiet','refs/remotes/origin/main',check=False).returncode==0
    if exists and git('merge-base','--is-ancestor','origin/main','HEAD',check=False).returncode: raise RuntimeError('Remote main is not an ancestor of local main. Pull/reconcile in GitHub Desktop first.')
    if input('Publish only the generated docs/ to origin/main? Type PUBLISH: ').strip()!='PUBLISH': print('Cancelled. Nothing pushed.');return
    git('add','-A','--','docs');guard()
    if git('diff','--cached','--quiet',check=False).returncode: git('commit','-m','Update public Kavya Study website')
    # Any local unpushed commits are included in a normal push; user has been warned.
    git('push','-u','origin','main');print('Pushed main. GitHub Pages deploys if configured for main /docs.')
if __name__=='__main__':
    try: main()
    except Exception as e: print('PUBLISH STOPPED:',e);sys.exit(1)
