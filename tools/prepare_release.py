"""Validate the stable tag and prepare release artifacts from this exact checkout."""
import json
import os
import re
from datetime import date

from build_package import build, PACKAGE, ROOT


def release_notes(version: str) -> str:
    changelog = (PACKAGE / "CHANGELOG.md").read_text(encoding="utf-8-sig")
    entries = re.findall(
        r"^## \[" + re.escape(version) + r"\] - (\d{4}-\d{2}-\d{2})\n"
        r"(.*?)(?=^## |^\[[^\]\n]+\]: |\Z)",
        changelog, re.MULTILINE | re.DOTALL)
    if len(entries) != 1 or not re.search(r"(?m)^(?!#)\S", entries[0][1]):
        raise ValueError("Changelog must contain one dated, nonempty entry for the exact version.")
    date.fromisoformat(entries[0][0])
    return entries[0][1].strip() + "\n"


def prepare():
    manifest = json.loads((PACKAGE / 'package.json').read_text(encoding='utf-8'))
    version = manifest['version']
    if os.environ['RELEASE_TAG'] != version:
        raise ValueError('Release tag must match the package version exactly.')
    repository = os.environ['RELEASE_REPOSITORY']
    revision = os.environ['RELEASE_REVISION']
    url = f'https://github.com/{repository}/releases/download/{version}/{manifest["name"]}-{version}.zip'
    output = ROOT / 'dist'
    notes = release_notes(version)
    result = build(output, url, repository=repository, revision=revision)
    (output / 'release-notes.md').write_text(notes, encoding='utf-8')
    return result


if __name__ == '__main__':
    print(json.dumps(prepare(), indent=4))
