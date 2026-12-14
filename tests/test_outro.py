import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'skills/rico-short-video/scripts'
sys.path.insert(0, str(SCRIPTS))
from fixed_outro import BUNDLE, resolve, timing, copy_bundle
from tools import check_public


class FixedOutroTests(unittest.TestCase):
    def test_editor_cut_and_duration(self):
        info = resolve()
        plan = timing(info, 54, 30)
        self.assertEqual(plan['entry'], [45, 54])
        self.assertEqual(plan['whoosh'], [38, 54])
        self.assertEqual(plan['master'], [54, 146])
        self.assertEqual(timing(info, 108, 60)['master'], [108, 292])
        self.assertTrue(timing(info, 3510, 30)['exceeds_120s'])
        with self.assertRaises(ValueError):
            timing(info, 8, 30)

    def test_clean_install_and_legacy_profile(self):
        with tempfile.TemporaryDirectory() as state:
            profile = Path(state)/'profile.json'
            for old in (False, True):
                if old:
                    profile.write_text('{"outro":{"preset_id":"rico-chat-bubble-v1"}}')
                result = subprocess.check_output(
                    [sys.executable, str(SCRIPTS/'fixed_outro.py'), '--copy-to', str(Path(state)/'job')],
                    env=dict(os.environ, RICO_SHORT_VIDEO_DATA_HOME=state))
                self.assertEqual(json.loads(result)['preset_id'], 'rico-six-comic-v3')
                self.assertEqual(resolve(Path(state)/'job'), resolve())

    def test_corruption_and_conflicts(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/'copy'
            shutil.copytree(BUNDLE, dest)
            (dest/'entry.jsx').write_text('wrong')
            with self.assertRaises(ValueError):
                resolve(dest)
            with self.assertRaises(ValueError):
                copy_bundle(BUNDLE, dest, resolve())
            self.assertEqual((dest/'entry.jsx').read_text(), 'wrong')

    def test_public_binary_exception_is_exact(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / check_public.OUTRO_PATH
            target.parent.mkdir(parents=True)
            target.write_bytes(b'unknown video')
            shutil.copyfile(BUNDLE/'outro.mp4', target.with_name('copy.mp4'))
            issues = check_public.check(tmp)['issues']
            denied = {Path(x['path']).name for x in issues if x['kind']=='unapproved_binary'}
            self.assertEqual(denied, {'outro.mp4','copy.mp4'})
