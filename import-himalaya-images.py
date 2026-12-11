"""Fetch only the explicitly identified Commons files, verify license, and cache JPEG thumbnails.
No original image is overwritten. Run on your own computer with internet access."""
import json, pathlib, urllib.request, urllib.parse, time, sys
ROOT=pathlib.Path(__file__).resolve().parent
API='https://commons.wikimedia.org/w/api.php'
HEADERS={'User-Agent':'KavyaStudy/0.6 (educational reader; https://github.com/laksiyer/kavya-study)'}
def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers=HEADERS),timeout=30) as r: return r.read(25*1024*1024)
def main():
    entries=json.loads((ROOT/'himalaya-image-sources.json').read_text(encoding='utf8'))
    dest=ROOT/'private'/'replacements'; dest.mkdir(parents=True,exist_ok=True)
    ok=0; failures=[]
    for entry in entries:
        path=dest/entry['replacement']
        if path.exists() and path.read_bytes().startswith(b'\xff\xd8\xff'):
            print('Already cached:',entry['replacement']);ok+=1;continue
        try:
            q={'action':'query','format':'json','formatversion':'2','titles':entry['file_title'],'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':'960'}
            page=json.loads(fetch(API+'?'+urllib.parse.urlencode(q)))['query']['pages'][0]
            info=page['imageinfo'][0]; meta=info['extmetadata']; license_name=meta.get('LicenseShortName',{}).get('value','')
            expected=entry['license']
            if expected=='Public domain':
                if license_name.lower() not in ('public domain','pd','public domain mark'): raise ValueError('Unexpected license: '+license_name)
            elif expected=='CC0':
                if not license_name.startswith('CC0'): raise ValueError('Unexpected license: '+license_name)
            elif license_name!=expected: raise ValueError('Unexpected license: '+license_name)
            url=info.get('thumburl') or info['url']; parsed=urllib.parse.urlsplit(url)
            if parsed.scheme!='https' or parsed.hostname not in ('upload.wikimedia.org','thumb.wikimedia.org'): raise ValueError('Unexpected image URL')
            image=fetch(url)
            if not image.startswith(b'\xff\xd8\xff'): raise ValueError('Downloaded file is not JPEG')
            tmp=path.with_suffix('.tmp');tmp.write_bytes(image);tmp.replace(path)
            print('Imported:',entry['replacement'],expected);ok+=1
        except Exception as e:
            failures.append(entry['replacement']);print('Skipped:',entry['replacement'],e)
        time.sleep(1)
    print(f'{ok}/{len(entries)} cached. No original images modified. Run build-site.bat.')
    if failures: print('Missing images remain excluded. Retry later:',', '.join(failures))
    return 1 if failures else 0
if __name__=='__main__':sys.exit(main())
