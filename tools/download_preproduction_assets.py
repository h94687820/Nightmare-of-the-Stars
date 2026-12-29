#!/usr/bin/env python3
"""Download a small, auditable CC0 Poly Haven glTF starter library."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path.cwd()
OUT = ROOT / "build" / "nightmare-preproduction-pack"
ASSET_DIR = OUT / "assets" / "polyhaven"
DOC_DIR = OUT / "documentation"
REPORT = OUT / "asset-download-report.json"
USER_AGENT = "NightmareOfTheStars-Preproduction/1.0 (GitHub Actions asset pack)"
ASSET_IDS = [
    "tree_stump_01",
    "tree_small_02",
    "pine_sapling_small",
    "dead_tree_trunk_02",
    "boulder_01",
    "ArmChair_01",
    "brass_candleholders",
    "brass_pot_01",
    "book_encyclopedia_set_01",
    "Barrel_01",
]
API = "https://api.polyhaven.com"

def get_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))

def fetch_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=180) as response:
        return response.read()

def safe_name(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._") or "asset"

def walk_nodes(node, path=()):
    if isinstance(node, dict):
        if isinstance(node.get("url"), str):
            yield path, node
        for key, value in node.items():
            if key != "url":
                yield from walk_nodes(value, path + (str(key),))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk_nodes(value, path + (str(index),))

def choose_gltf(files_data):
    candidates = []
    for path, node in walk_nodes(files_data):
        path_text = "/".join(path).lower()
        url = node.get("url", "")
        if "gltf" not in path_text and not url.lower().endswith((".glb", ".gltf", ".zip")):
            continue
        if not any(token in path_text for token in ("gltf", "glb")) and not url.lower().endswith((".glb", ".gltf")):
            continue
        resolution = next((x for x in path_text.split("/") if x in ("1k", "2k", "4k", "8k", "16k")), "")
        score = {"2k": 40, "1k": 35, "4k": 30, "8k": 15, "16k": 5, "": 10}.get(resolution, 0)
        if url.lower().endswith(".glb"):
            score += 8
        elif url.lower().endswith(".gltf"):
            score += 5
        elif url.lower().endswith(".zip"):
            score += 2
        candidates.append((score, path, node))
    if not candidates:
        return None
    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0]

def safe_extract(zip_path: Path, destination: Path):
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as archive:
        for member in archive.infolist():
            target = (destination / member.filename).resolve()
            if destination.resolve() not in target.parents and target != destination.resolve():
                raise ValueError(f"Unsafe archive path: {member.filename}")
        archive.extractall(destination)

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    DOC_DIR.mkdir(parents=True, exist_ok=True)

    # Include the exact current story/design document in the downloadable pack.
    story_url = "https://raw.githubusercontent.com/h94687820/Nightmare-of-the-Stars/game-dev/GAME_DESIGN.md"
    try:
        (DOC_DIR / "GAME_DESIGN.md").write_bytes(fetch_bytes(story_url))
    except Exception:
        # The canonical design doc already exists in the repository; fail clearly
        # rather than silently packaging an incomplete story bible.
        print("Could not retrieve GAME_DESIGN.md from the game-dev branch.", file=sys.stderr)
        raise

    for name in ("README.md", "OPENING_SEQUENCE.md", "ASSET_MANIFEST.md"):
        source = ROOT / "PREPRODUCTION" / name
        if source.exists():
            shutil.copy2(source, DOC_DIR / name)

    assets = get_json(f"{API}/assets?type=models")
    report = {
        "project": "Nightmare of the Stars",
        "source": "Poly Haven",
        "license": "CC0",
        "license_url": "https://polyhaven.com/en/license",
        "downloaded": [],
        "skipped": [],
        "notes": [
            "Downloaded files are source assets, not final approved scene art.",
            "Review scale, orientation, materials, LODs and Android cost before integration.",
            "The user's Leo character model and outfit assets are intentionally not included."
        ],
    }

    for asset_id in ASSET_IDS:
        metadata = assets.get(asset_id)
        if not metadata:
            report["skipped"].append({"id": asset_id, "reason": "Asset ID not present in current Poly Haven model index"})
            continue
        try:
            files_data = get_json(f"{API}/files/{asset_id}")
            selected = choose_gltf(files_data)
            if not selected:
                report["skipped"].append({"id": asset_id, "reason": "No glTF/GLB download found in API file tree"})
                continue

            _, file_path, file_node = selected
            folder = ASSET_DIR / safe_name(asset_id)
            folder.mkdir(parents=True, exist_ok=True)
            downloaded_files = []

            def safe_relative_path(value):
                candidate = Path(str(value).replace("\\\\", "/"))
                if candidate.is_absolute() or ".." in candidate.parts:
                    raise ValueError(f"Unsafe asset-relative path: {value}")
                return Path(*[safe_name(part) for part in candidate.parts])

            def save_node(node, suggested_name, preserve_relative=False):
                url = node.get("url")
                if not url:
                    return
                raw = fetch_bytes(url)
                parsed_name = Path(urlparse(url).path).name or str(suggested_name)
                rel = safe_relative_path(suggested_name) if preserve_relative else Path(safe_name(parsed_name))
                target = folder / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
                downloaded_files.append({
                    "file": str(target.relative_to(OUT)),
                    "bytes": len(raw),
                    "sha256": hashlib.sha256(raw).hexdigest(),
                    "url": url,
                })
                if target.suffix.lower() == ".zip":
                    safe_extract(target, folder / (target.stem + "_extracted"))

            save_node(file_node, asset_id)

            # The API's include dependencies live on the selected format/resolution
            # parent, not necessarily on the individual glTF leaf node.
            parent = files_data
            for key in file_path[:-1]:
                parent = parent[key]
            includes = file_node.get("include", {})
            if not includes and isinstance(parent, dict):
                includes = parent.get("include", {})
            for include_name, include_node in includes.items() if isinstance(includes, dict) else []:
                if isinstance(include_node, dict) and include_node.get("url"):
                    save_node(include_node, str(include_name), preserve_relative=True)

            if not downloaded_files:
                report["skipped"].append({"id": asset_id, "reason": "Selected glTF entry yielded no files"})
                continue

            report["downloaded"].append({
                "id": asset_id,
                "name": metadata.get("name", asset_id),
                "author": metadata.get("authors", {}),
                "page": f"https://polyhaven.com/a/{asset_id}",
                "license": "CC0",
                "category": metadata.get("category"),
                "polycount": metadata.get("polycount"),
                "selected_api_path": list(file_path),
                "files": downloaded_files,
            })
            print(f"Downloaded {asset_id}: {len(downloaded_files)} file(s)")
        except Exception as exc:
            report["skipped"].append({"id": asset_id, "reason": f"{type(exc).__name__}: {exc}"})
            print(f"Skipped {asset_id}: {exc}", file=sys.stderr)

    if not report["downloaded"]:
        raise RuntimeError("No glTF assets were downloaded. See API availability and selected IDs.")

    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    (OUT / "LICENSES.txt").write_text(
        "Poly Haven assets are licensed CC0.\n"
        "License: https://polyhaven.com/en/license\n"
        "Asset source/API: https://polyhaven.com/ and https://api.polyhaven.com\n"
        "See asset-download-report.json for per-asset authors, pages, files and SHA-256 hashes.\n",
        encoding="utf-8",
    )

    archive = ROOT / "build" / "NightmareOfTheStars_Preproduction_AssetPack.zip"
    archive.parent.mkdir(parents=True, exist_ok=True)
    if archive.exists():
        archive.unlink()
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for file in OUT.rglob("*"):
            if file.is_file():
                zf.write(file, file.relative_to(OUT.parent))
    print(f"PACK={archive}")
    print(f"DOWNLOADED={len(report['downloaded'])}")
    print(f"SKIPPED={len(report['skipped'])}")

if __name__ == "__main__":
    main()
