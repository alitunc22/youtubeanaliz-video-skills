"""Kurulum kontrolü: python scripts/doctor.py

Gerekenler: Python 3.10+, numpy, FFmpeg, Node.js 18+ (npx).
Seslendirme için en az biri: Piper (yerel, ücretsiz) ya da OPENROUTER_API_KEY (ücretli).
İsteğe bağlı: faster-whisper (daha doğru kelime zamanlaması).
"""
import os
import shutil
import subprocess
import sys


def surum(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return (r.stdout or r.stderr).strip().splitlines()[0]
    except Exception:
        return None


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    tamam = True
    sat = []

    def kontrol(ad, ok, bilgi, zorunlu=True):
        nonlocal tamam
        isaret = 'TAMAM' if ok else ('EKSİK' if zorunlu else 'yok  ')
        sat.append(f'[{isaret}] {ad}: {bilgi}')
        if zorunlu and not ok:
            tamam = False

    kontrol('Python', sys.version_info >= (3, 10), sys.version.split()[0])
    try:
        import numpy
        kontrol('numpy', True, numpy.__version__)
    except ImportError:
        kontrol('numpy', False, 'kur: python -m pip install numpy')
    ff = surum(['ffmpeg', '-version'])
    kontrol('FFmpeg', bool(ff), ff or 'kur: winget install Gyan.FFmpeg  (Mac: brew install ffmpeg)')
    node = surum(['node', '--version'])
    kontrol('Node.js', bool(node), node or 'kur: https://nodejs.org (LTS)')
    npx = shutil.which('npx') or shutil.which('npx.cmd')
    kontrol('npx', bool(npx), npx or 'Node.js ile gelir')
    piper = os.environ.get('PIPER_EXE') or shutil.which('piper')
    model = os.environ.get('PIPER_MODEL')
    kontrol('Piper (yerel ses)', bool(piper and model and os.path.exists(model)),
            f'{piper or "PIPER_EXE yok"} | {model or "PIPER_MODEL yok"}', zorunlu=False)
    kontrol('OpenRouter anahtarı', bool(os.environ.get('OPENROUTER_API_KEY')),
            'ortam değişkeni tanımlı' if os.environ.get('OPENROUTER_API_KEY') else 'tanımlı değil (isteğe bağlı, ücretli)',
            zorunlu=False)
    try:
        import faster_whisper  # noqa: F401
        kontrol('faster-whisper', True, 'kelime zamanları gerçek konuşmadan alınır', zorunlu=False)
    except ImportError:
        kontrol('faster-whisper', False, 'yok: kelime zamanları tahmini (pip install faster-whisper)', zorunlu=False)
    print('\n'.join(sat))
    ses_var = (piper and model) or os.environ.get('OPENROUTER_API_KEY')
    if not ses_var:
        print('\nNot: Ses motoru yok. Sessiz deneme için --ses yok kullanabilirsin.')
    print('\nSonuç:', 'HAZIR' if tamam else 'EKSİKLER VAR (yukarıdaki EKSİK satırları kur)')
    return 0 if tamam else 1


if __name__ == '__main__':
    sys.exit(main())
