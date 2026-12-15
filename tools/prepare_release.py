"""Validate the stable tag and prepare release artifacts from this exact checkout."""
import json
import os

from build_package import build, PACKAGE, ROOT


def prepare():
    manifest = json.loads((PACKAGE / 'package.json').read_text(encoding='utf-8'))
    version = manifest['version']
    if os.environ['RELEASE_TAG'] != version:
        raise ValueError('Release tag must match the package version exactly.')
    repository = os.environ['RELEASE_REPOSITORY']
    revision = os.environ['RELEASE_REVISION']
    url = f'https://github.com/{repository}/releases/download/{version}/{manifest["name"]}-{version}.zip'
    output = ROOT / 'dist'
    result = build(output, url, repository=repository, revision=revision)
    notes = f'''MCP for Unity Launcher {version}

This update adds package descriptions in Simplified and Traditional Chinese, Japanese and Korean, links to documentation and the license, and updates the package contact to vpm@vrclearn.com. Launcher behavior is unchanged.

Update through the [VPM repository](https://vrclearn.github.io/MCP-For-Unity-Launcher/) or follow the [installation instructions](https://github.com/VRCLearn/MCP-For-Unity-Launcher#installation).
'''
    (output / 'release-notes.md').write_text(notes, encoding='utf-8')
    return result


if __name__ == '__main__':
    print(json.dumps(prepare(), indent=4))
