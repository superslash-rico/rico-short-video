#!/usr/bin/env python3
"""Resolve Rico's approved outro and calculate half-open ChatCut frame ranges."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import shutil

from paths import SKILL_ROOT, digest, locations

PRESET = 'rico-six-comic-v3'
APPROVED = '771d17c4616ae385b8d6a455dde7251cba87171c692b6b6fb60d0bf4a1c90768'
BUNDLE = SKILL_ROOT / 'references' / 'outros' / PRESET


def resolve(bundle=BUNDLE):
    manifest = bundle / 'manifest.json'
    info = json.loads(manifest.read_text(encoding='utf-8'))
    master, entry, sound = info['master'], info['entry'], info['whoosh']
    if (info['preset_id'] != PRESET or info['approved'] is not True
            or master['sha256'] != APPROVED or not master['speech_included']
            or not master['mixed_sfx_included'] or master['gain_db'] != 0
            or (master['width'], master['height'], master['fps'], master['duration_frames']) != (1080, 1920, 30, 92)
            or (entry['lead_frames'], sound['lead_frames'], sound['gain_db']) != (9, 16, -7)
            or sound['library_id'] != 'library:sound:deep-short-whoosh'):
        raise ValueError('V3 approval or timing mismatch')
    for asset, filename in [(master, 'outro.mp4'), (entry['source'], 'entry.jsx'),
                            (entry['properties'], 'properties.json')]:
        path = bundle / filename
        if (asset['file'] != filename or path.is_symlink() or not path.is_file()
                or path.stat().st_size != asset['bytes'] or digest(path) != asset['sha256']):
            raise ValueError('Missing or changed V3 resource: ' + filename)
    return info


def timing(info, cut, fps):
    if fps <= 0 or fps > 240:
        raise ValueError('Invalid project fps')
    def frames(n):
        return int(Fraction(n, info['master']['fps']) * fps + Fraction(1, 2))
    lead, audio = frames(info['entry']['lead_frames']), frames(info['whoosh']['lead_frames'])
    if not lead or cut < max(lead, audio):
        raise ValueError('Insufficient lead-in before cut')
    end = cut + frames(info['master']['duration_frames'])
    return dict(entry=[cut-lead, cut], whoosh=[cut-audio, cut],
                master=[cut, end], total_frames=end, exceeds_120s=end > 120 * fps)


def copy_bundle(src, dst, info):
    dst.mkdir(parents=True, exist_ok=True)
    files = ['outro.mp4', 'entry.jsx', 'properties.json', 'manifest.json']
    for name in files:
        target = dst / name
        if target.is_symlink() or (target.exists() and digest(target) != digest(src/name)):
            raise ValueError('Refusing to overwrite ' + str(target))
    for name in files:
        if not (dst/name).exists():
            with (src/name).open('rb') as original, (dst/name).open('xb') as out:
                shutil.copyfileobj(original, out)
    if resolve(dst) != info:
        raise ValueError('Copied V3 manifest changed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cut-frame', type=int, help='First frame after the body')
    parser.add_argument('--fps', type=Fraction, default=Fraction(30))
    parser.add_argument('--copy-to', type=Path, help='Job-local directory, existing files protected')
    args = parser.parse_args()
    info = resolve()
    profile = locations()['profile']
    override = json.loads(profile.read_text(encoding='utf-8')).get('outro') if profile.exists() else None
    status = 'bundled'
    if override:
        if override.get('preset_id') == 'rico-chat-bubble-v1':
            status = 'legacy_default_superseded'
        elif (override.get('preset_id') != PRESET or override.get('approved') is not True
              or override.get('approved_sha256') != APPROVED):
            raise ValueError('Conflicting local outro selection. Check the current user request.')
        else:
            status = 'matched'
    plan = timing(info, args.cut_frame, args.fps) if args.cut_frame is not None else None
    folder = BUNDLE
    if args.copy_to:
        folder = args.copy_to.expanduser().resolve()
        copy_bundle(BUNDLE, folder, info)
    print(json.dumps(dict(profile=status, manifest=str(folder/'manifest.json'),
                          master_path=str(folder/'outro.mp4'), fps=float(args.fps),
                          ranges=plan, **info), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        raise SystemExit('V3: ' + str(exc))
