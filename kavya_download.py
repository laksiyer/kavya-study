"""Shared HTTPS downloader for Kavya Study. No third-party dependencies."""
import os
import pathlib
import shutil
import subprocess
import urllib.error
import urllib.parse
import urllib.request


def curl_path():
    if os.name == 'nt':
        system = pathlib.Path(os.environ.get('SystemRoot', r'C:\Windows'))
        for name in ('System32', 'Sysnative'):
            candidate = system / name / 'curl.exe'
            if candidate.is_file():
                return str(candidate)
    return shutil.which('curl.exe' if os.name == 'nt' else 'curl')


def download(url, headers=None, timeout=45, max_bytes=25*1024*1024):
    if urllib.parse.urlsplit(url).scheme.lower() != 'https':
        raise ValueError('Only HTTPS downloads are allowed')
    headers = headers or {}
    try:
        if not hasattr(urllib.request, 'HTTPSHandler'):
            raise urllib.error.URLError('unknown url type: https')
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if urllib.parse.urlsplit(response.geturl()).scheme.lower() != 'https':
                raise ValueError('Refusing a non-HTTPS redirect')
            data = response.read(max_bytes+1)
    except urllib.error.URLError as exc:
        if isinstance(exc, urllib.error.HTTPError) or 'unknown url type: https' not in str(exc).lower():
            raise
        curl = curl_path()
        if not curl:
            raise RuntimeError('Python has no HTTPS support and curl.exe was not found. Install a working Python 3 or Windows curl.') from exc
        print('Python HTTPS unavailable; using system curl.', flush=True)
        cmd = [curl, '-q', '--fail', '--silent', '--show-error', '--location', '--max-redirs', '5', '--proto', '=https', '--proto-redir', '=https', '--connect-timeout', '15', '--max-time', str(timeout), '--max-filesize', str(max_bytes)]
        for key, value in headers.items():
            cmd.extend(['--header', f'{key}: {value}'])
        cmd.extend(['--url', url])
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout+10, check=False)
        if result.returncode:
            raise RuntimeError('curl HTTPS download failed: '+result.stderr.decode('utf-8', errors='replace').strip())
        data = result.stdout
    if len(data) > max_bytes:
        raise ValueError('Download exceeded size limit')
    if not data:
        raise ValueError('Empty download')
    return data
