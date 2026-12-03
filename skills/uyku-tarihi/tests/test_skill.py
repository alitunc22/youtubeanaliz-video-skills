"""Skill doğrulama testleri: python -m unittest discover -s tests

Ağ ve ses gerektirmez; HyperFrames lint testi yalnızca npx varsa çalışır.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / 'scripts'))

import motor  # noqa: E402
import stil  # noqa: E402


class YapiTesti(unittest.TestCase):
    def test_frontmatter(self):
        metin = (KOK / 'SKILL.md').read_text(encoding='utf-8')
        m = re.match(r'^---\n(.*?)\n---\n', metin, re.S)
        self.assertIsNotNone(m, 'SKILL.md YAML frontmatter ile başlamalı')
        alanlar = dict(re.findall(r'^(\w+):\s*(.+)$', m.group(1), re.M))
        self.assertEqual(alanlar.get('name'), KOK.name, 'name alanı klasör adıyla aynı olmalı')
        self.assertTrue(re.fullmatch(r'[a-z0-9-]{1,64}', alanlar['name']))
        self.assertGreater(len(alanlar.get('description', '')), 40)

    def test_zorunlu_dosyalar(self):
        for yol in ['SKILL.md', 'README.md', 'LICENSE', 'references/STYLE.md', 'references/PRODUCTION.md',
                    'references/QUALITY.md', 'references/SOURCES.md', 'references/KURULUM_TR.md',
                    'scripts/uret.py', 'scripts/motor.py', 'scripts/stil.py', 'scripts/doctor.py',
                    'assets/fonts/OFL.txt']:
            self.assertTrue((KOK / yol).exists(), yol + ' eksik')
        for _, _, dosya in stil.FONTLAR:
            self.assertTrue((KOK / 'assets' / 'fonts' / dosya).exists(), dosya + ' eksik')

    def test_gizli_bilgi_yok(self):
        desen = re.compile(r'sk-or-v1-[0-9a-f]{20,}|sk-[A-Za-z0-9]{32,}|[A-Za-z]:\\Users\\[A-Za-z]+|/Users/[a-z]+/|@gmail\.com')
        for f in KOK.rglob('*'):
            if f.is_file() and f.suffix in {'.py', '.md', '.json', '.txt', '.html'}:
                self.assertIsNone(desen.search(f.read_text(encoding='utf-8', errors='ignore')), f'{f.name} gizli bilgi/kişisel yol içeriyor')


class UretimTesti(unittest.TestCase):
    def setUp(self):
        self.gecici = Path(tempfile.mkdtemp(prefix='skilltest-'))

    def tearDown(self):
        shutil.rmtree(self.gecici, ignore_errors=True)

    def _uret(self, ornek, format_=None):
        s = json.loads(ornek.read_text(encoding='utf-8'))
        if format_:
            s['format'] = format_
        yol = self.gecici / f'{ornek.stem}-{(format_ or "x").replace(":", "")}.json'
        yol.write_text(json.dumps(s, ensure_ascii=False), encoding='utf-8')
        proje = self.gecici / yol.stem
        motor.calistir(stil, KOK, [str(yol), '--ses', 'yok', '--cikti', str(proje)])
        return proje

    def test_ornekler_proje_uretir(self):
        ornekler = sorted((KOK / 'examples').glob('*.json'))
        self.assertTrue(ornekler, 'examples/ içinde en az bir senaryo olmalı')
        for ornek in ornekler:
            for f in ('16:9', '9:16'):
                proje = self._uret(ornek, f)
                index = (proje / 'index.html').read_text(encoding='utf-8')
                n = len(json.loads(ornek.read_text(encoding='utf-8'))['sahneler'])
                self.assertEqual(index.count('data-composition-src='), n)
                for i in range(1, n + 1):
                    html = (proje / 'compositions' / f'{i:02d}.html').read_text(encoding='utf-8')
                    self.assertIn(f'window.__timelines["s{i:02d}"]', html)
                    self.assertNotIn('Math.random', html)

    def test_tum_sahne_tipleri(self):
        tipler = re.findall(r"tip (?:==|in) \(?'([a-z_]+)'", (KOK / 'scripts' / 'stil.py').read_text(encoding='utf-8'))
        ctx = motor.Baglam(['bir', 'iki', 'üç', 'dört'], 1, '16:9', KOK)
        for t in set(tipler):
            self.assertIsInstance(stil.sahne(t, {}, {'metin': 'bir iki üç dört'}, ctx), str)
        with self.assertRaises(SystemExit):
            stil.sahne('olmayan-tip', {}, {}, ctx)

    @unittest.skipUnless(shutil.which('npx') or shutil.which('npx.cmd'), 'npx yok')
    def test_hyperframes_lint(self):
        ornek = sorted((KOK / 'examples').glob('*.json'))[0]
        proje = self._uret(ornek)
        r = subprocess.run([motor.npx(), '--yes', motor.HF, 'lint'], cwd=proje, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=600)
        self.assertRegex(r.stdout + r.stderr, r'\b0 errors?\b', (r.stdout + r.stderr)[-1500:])


class SessizlikTesti(unittest.TestCase):
    def test_bosluk_kirpma(self):
        import numpy as np
        sr = motor.SR
        ton = (0.3 * np.sin(np.linspace(0, 2 * np.pi * 220, sr))).astype('float32')
        y = np.concatenate([np.zeros(sr), ton, np.zeros(sr * 2), ton, np.zeros(sr)])
        k = motor.bosluk_kirp(y)
        self.assertLess(len(k) / sr, 2.3)  # 2 sn ses + en fazla 0,12 sn ara + kenarlar


if __name__ == '__main__':
    unittest.main()
