#!/usr/bin/env python3
"""Update Casks/radar.rb from the latest zrtnb6/Radar GitHub release.

Downloads the DMG asset, computes its SHA-256, and rewrites the version
and sha256 lines in the cask. Safe to run repeatedly.
"""
import hashlib
import json
import os
import re
import sys
import urllib.request

REPO = "zrtnb6/Radar"
CASK_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Casks", "radar.rb")


def main():
    request = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/releases/latest",
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "radar-cask-updater"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=60) as response:
        release = json.load(response)

    version = release["tag_name"].removeprefix("v")
    dmg_assets = [a for a in release.get("assets", []) if a["name"].lower().endswith(".dmg")]
    if not dmg_assets:
        print(f"No DMG asset in release {release['tag_name']}, nothing to do.")
        return 0
    asset = dmg_assets[0]

    digest = hashlib.sha256()
    request = urllib.request.Request(asset["browser_download_url"],
                                     headers={"User-Agent": "radar-cask-updater"})
    with urllib.request.urlopen(request, timeout=300) as response:
        while chunk := response.read(1024 * 256):
            digest.update(chunk)
    sha256 = digest.hexdigest()

    with open(CASK_PATH, encoding="utf-8") as handle:
        cask = handle.read()
    cask = re.sub(r'(\n  version ")[^"]+(")', rf"\g<1>{version}\g<2>", cask, count=1)
    cask = re.sub(r'(\n  sha256 ")[0-9a-f]{64}(")', rf"\g<1>{sha256}\g<2>", cask, count=1)
    with open(CASK_PATH, "w", encoding="utf-8") as handle:
        handle.write(cask)
    print(f"radar.rb now points at Radar {version} sha256 {sha256}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
