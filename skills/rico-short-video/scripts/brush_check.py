"""Check scene plans and delivery evidence for spoken brush titles."""
import argparse
import json
from pathlib import Path
from material_gate import png_alpha, text_value
from motion_gate import digest, integer


def check(plan, delivery):
    doc = json.loads(plan.read_text(encoding='utf-8'))
    errors = []
    seen = set()

    def file(row, key, label):
        if text_value(row.get(key)):
            p = plan.parent / row[key]
            if p.is_file() and p.stat().st_size:
                return p
        errors.append(f'{label}: missing {key}')

    file(doc, 'source', 'plan')
    file(doc, 'captions', 'plan')
    shots = doc.get('shots')
    if not isinstance(shots, list):
        raise ValueError('shots must be a list')
    if not shots and not text_value(doc.get('skip_reason')):
        errors.append('explain the absence of emphasis shots')
    previous = -1
    for i, row in enumerate(shots, 1):
        if not isinstance(row, dict):
            raise ValueError(f'{i}: invalid shot')
        for key in ('text', 'scene', 'layout', 'motion'):
            if not text_value(row.get(key)):
                errors.append(f'{i}: missing {key}')
        cue, start, end = times = [row.get(k) for k in ('cue', 'start', 'end')]
        if not all(map(integer, times)) or not (0 <= cue <= start < end and start >= previous):
            errors.append(f'{i}: invalid order, early title or empty frame range')
        else:
            previous = start
        if delivery:
            if row.get('passed') is not True or not text_value(row.get('review')):
                errors.append(f'{i}: review the encoded scene')
            p = file(row, 'png', i)
            if p and p not in seen:
                seen.add(p)
                alpha = png_alpha(p)
                if not 0 < alpha['transparentFraction'] < 1:
                    errors.append(f'{i}: require transparent background and visible ink')
    if delivery:
        output = file(doc, 'output', 'delivery')
        if output and digest(output) != doc.get('output_sha256'):
            errors.append('output hash mismatch')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=['plan', 'delivery'])
    parser.add_argument('plan', type=Path)
    args = parser.parse_args()
    problems = check(args.plan, args.phase == 'delivery')
    print(json.dumps({'ok': not problems, 'errors': problems}, ensure_ascii=False))
    raise SystemExit(1 if problems else 0)
