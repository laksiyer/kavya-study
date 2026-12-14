from pathlib import Path
import re,shutil,sys,json
ROOT=Path(__file__).resolve().parent.parent;BASE=ROOT/'kalividambanam'
def main():
 if '/private/' not in (ROOT/'.gitignore').read_text(encoding='utf-8-sig').splitlines():raise ValueError('private/ must be ignored first')
 b=ROOT/'build-site.py';g=ROOT/'publish-site.py';bt=b.read_text(encoding='utf-8-sig');gt=g.read_text(encoding='utf-8-sig');anchor='        add_vikramarka(out)\n';patch='        from kalividambanam.build import add_public as add_kalividambanam\n        add_kalividambanam(out)\n'
 if patch not in bt:
  if bt.count(anchor)!=1:raise ValueError('Install Vikramarka v0.5 first; expected build hook absent')
  bt=bt.replace(anchor,anchor+patch,1)
 paths=['setup-kalividambanam.bat','open-kalividambanam.bat','docs/kalividambanam/index.html']+['kalividambanam/'+x for x in ['AGENTS.md','PROJECT_STATUS.md','README.md','build.py','install.py','reader.html','data.json','art/manifest.json']]
 for items in json.loads((BASE/'art/manifest.json').read_text(encoding='utf8')).values():
  for fn in items:paths+=['kalividambanam/art/'+fn,'docs/kalividambanam/art/'+fn]
 marker='KALIVIDAMBANAM_FILES = '
 if marker not in gt:
  anchor2='def allowed(p):\n    return '
  if gt.count(anchor2)!=1:raise ValueError('Unknown publisher; inspect before patching')
  gt=gt.replace(anchor2,marker+repr(sorted(paths))+'\n'+anchor2+'p in KALIVIDAMBANAM_FILES or ',1)
 else:gt=re.sub(r'^KALIVIDAMBANAM_FILES = .*$',marker+repr(sorted(paths)),gt,count=1,flags=re.M)
 backup=ROOT/'private/kalividambanam/integration-backup';backup.mkdir(parents=True,exist_ok=True)
 for f,s in [(b,bt),(g,gt)]:compile(s,str(f),'exec')
 for f,s in [(b,bt),(g,gt)]:
  if f.read_text(encoding='utf-8-sig')!=s:
   if not (backup/f.name).exists():shutil.copy2(f,backup/f.name)
   f.write_text(s,encoding='utf8')
 a=ROOT/'AGENTS.md';mark='## Kaliviḍambanam module handoff'
 if mark not in a.read_text(encoding='utf-8-sig'):
  with a.open('a',encoding='utf8') as f:f.write('\n\n'+mark+'\nRead kalividambanam/AGENTS.md and PROJECT_STATUS.md. Keep the other three works and private originals intact.\n')
 print('Kalividambanam integration ready; no upload performed.')
if __name__=='__main__':
 try:main()
 except Exception as e:print('SETUP STOPPED:',e);sys.exit(1)
