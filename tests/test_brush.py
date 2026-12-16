import json
from pathlib import Path
import sys
import unittest
import tempfile
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
K = ROOT / 'skills/rico-short-video'
sys.path.insert(0, str(K/'scripts'))
from brush_check import check, digest


def tiny_png(alpha):
    def chunk(name, body):
        return struct.pack('>I', len(body)) + name + body + struct.pack('>I', zlib.crc32(name + body))
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 2,1,8,6,0,0,0))
            + chunk(b'IDAT', zlib.compress(b'\0' + bytes([255,255,255,alpha,1,2,3,255])))
            + chunk(b'IEND', b''))


class Brush(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'plan.json'
        self.doc = json.loads((K/'templates/brush.json').read_text())
        self.row = self.doc['shots'][0]
        self.row.update(text='创新', scene='举手', layout='随手势上扬', motion='挥笔', cue=10, start=10, end=40)
        self.doc.update(source='src',captions='subs')
        for key in ('src','subs','out'):
            (self.path.parent/key).write_text('test fixture')

    def run_check(self, delivery=False):
        self.path.write_text(json.dumps(self.doc))
        return check(self.path, delivery)

    def test_plan(self):
        self.assertFalse(self.run_check())
        self.row['start'] = 9
        self.assertTrue(self.run_check())
        self.doc['shots'] = []
        self.assertTrue(self.run_check())
        self.doc['skip_reason'] = '完整屏幕演示'
        self.assertFalse(self.run_check())
        self.doc['captions'] = ''
        self.assertTrue(self.run_check())

    def test_delivery(self):
        self.assertTrue(self.run_check(True))
        ink = self.path.parent/'ink.png'
        self.doc.update(output='out', output_sha256=digest(self.path.parent/'out'))
        self.row.update(png=ink.name, review='fixture', passed=True)
        ink.write_bytes(tiny_png(255))
        self.assertTrue(self.run_check(True))
        ink.write_bytes(tiny_png(0))
        self.assertFalse(self.run_check(True))
        self.doc['output_sha256'] = 'stale'
        self.assertTrue(self.run_check(True))

    def test_entry_and_covers(self):
        entry = (K/'SKILL.md').read_text()
        self.assertIn('references/brush.md', entry)
        self.assertIn('brush_check.py plan', entry)
        self.assertIn('brush_check.py delivery', entry)
        for size in [(1080,1440),(1440,1080),(1920,1080)]:
            self.assertIn(size, [struct.unpack('>II', p.read_bytes()[16:24])
                                 for p in (K/'assets/covers').glob('*.png')])
