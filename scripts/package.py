#!/usr/bin/env python3
"""Package standalone skills reproducibly. --check compares archives with source."""
import argparse
import io
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def archive_for(skills):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_DEFLATED) as target:
        for skill in skills:
            files = [(p.relative_to(skill).as_posix(), p.read_bytes()) for p in sorted(skill.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc']
            files.append(('LICENSE', (ROOT / 'LICENSE').read_bytes()))
            for name, content in sorted(files):
                info = zipfile.ZipInfo(skill.name + '/' + name, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                target.writestr(info, content)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    skills = sorted(p for p in (ROOT / 'skills').iterdir() if p.is_dir())
    packages = {p.name + '.zip': [p] for p in skills}
    packages['all-skills.zip'] = skills
    for name, selected in packages.items():
        path = ROOT / 'downloads' / name
        data = archive_for(selected)
        if args.check:
            if not path.exists() or path.read_bytes() != data:
                sys.exit(f'{name} is stale. Run python3 scripts/package.py.')
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
    print(f'{len(packages)} skill archives ' + ('match source.' if args.check else 'built.'))


if __name__ == '__main__':
    main()
