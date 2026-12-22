"""Guard every locked copy against the 2026 Dependabot advisories."""

import json
import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
# Highest patched version required by the open advisories for each package.
# These guards complement npm audit, which checks for newly published advisories.
PATCHED = {
    "astro": (7, 4, 7),
    "@astrojs/rss": (4, 0, 19),
    "css-what": (8, 1, 0),
    "devalue": (5, 9, 3),
    "esbuild": (0, 28, 1),
    "fast-xml-parser": (5, 12, 1),
    "js-yaml": (4, 3, 2),
    "nanoid": (3, 3, 18),
    "parse5": (8, 1, 1),
    "postcss": (8, 5, 23),
    "sharp": (0, 35, 5),
    "smol-toml": (1, 9, 0),
    "source-map-js": (1, 2, 2),
    "svgo": (4, 1, 0),
    "vite": (8, 2, 5),
    "zod": (4, 6, 6),
}
PACKAGES = json.loads((ROOT / "package-lock.json").read_text())["packages"]


@pytest.mark.parametrize("name,minimum", PATCHED.items())
def test_locked_dependencies_exclude_known_vulnerable_versions(name, minimum):
    # Match nested copies too; an updated top-level copy can hide an old one.
    for path, package in PACKAGES.items():
        if not path.endswith(f"node_modules/{name}"):
            continue
        version = package["version"]
        assert re.fullmatch(r"\d+\.\d+\.\d+", version), (path, version)
        assert tuple(map(int, version.split("."))) >= minimum, (
            f"{path}@{version} is below the patched baseline {minimum}"
        )


@pytest.mark.parametrize("name", ["astro", "@astrojs/rss"])
def test_direct_dependency_ranges_start_at_a_patched_version(name):
    manifest = json.loads((ROOT / "package.json").read_text())
    minimum = manifest["dependencies"][name].lstrip("^~")
    assert re.fullmatch(r"\d+\.\d+\.\d+", minimum)
    assert tuple(map(int, minimum.split("."))) >= PATCHED[name]
