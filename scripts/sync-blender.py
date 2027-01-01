"""Update either upstream by explicit Git ref, or verify the local snapshot offline."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib
from zipfile import ZipFile


PLUGIN = Path(__file__).resolve().parents[1] / "plugins/codex/blender"
LOCK = PLUGIN / "upstreams.json"
LOCAL_SKILL = "blender-setup"
URLS = {
    "skills": "https://github.com/proyecto26/blender-ai-plugin.git",
    "mcp": "https://projects.blender.org/lab/blender_mcp.git",
}
MCP_FILES = {"blender-mcp.zip": "mcp", "blender-addon.zip": "addon/blender_mcp_addon"}
MIT = "LICENSE.skills.txt"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def skills_digest(root):
    files = [root / MIT]
    for path in (root / "skills").rglob("*"):
        if path.is_symlink():
            raise SystemExit(f"Unexpected symlink: {path}")
        if path.is_file() and path.relative_to(root / "skills").parts[0] != LOCAL_SKILL:
            files.append(path)
    hashes = {p.relative_to(root).as_posix(): digest(p) for p in files}
    return hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()


def verify(root, lock):
    if skills_digest(root) != lock["skills"]["sha256"]:
        raise SystemExit("Local community skills differ from upstreams.json. Preserve changes before syncing.")
    for file in MCP_FILES:
        if digest(root / file) != lock["mcp"]["sha256"][file]:
            raise SystemExit(f"Modified snapshot: {file}")
    uv = tomllib.loads((root / "server.py.lock").read_text("utf-8"))
    server = next(p for p in uv["package"] if p["name"] == "blender-mcp")
    if server["sdist"]["hash"] != "sha256:" + digest(root / "blender-mcp.zip"):
        raise SystemExit("server.py.lock does not match the packaged server")


def report(lock):
    print(f"{lock['skills']['count']} skills {lock['skills']['version']} @ {lock['skills']['commit'][:12]}, "
          f"Blender MCP {lock['mcp']['version']} @ {lock['mcp']['commit'][:12]}")


def fetch(repo, source, ref):
    subprocess.run(["git", "init", "-q", "--bare", repo], check=True)
    subprocess.run(["git", "-C", repo, "fetch", "--depth=1", "--no-tags", "--",
                    URLS[source], ref], check=True)
    commit = subprocess.check_output(
        ["git", "-C", repo, "rev-parse", "FETCH_HEAD^{commit}"], text=True
    ).strip()
    return {"url": URLS[source], "commit": commit}


def archive(repo, rev, path, output):
    # Archive an exact Git tree. No checkout filters, platform line endings or current time.
    subprocess.run(["git", "-c", "core.autocrlf=false", "-C", repo, "archive", "--format=zip",
                    "--mtime=2000-01-01T00:00:00Z", "-o", output, f"{rev}:{path}"],
                   check=True, env={**os.environ, "TZ": "UTC"})


def stage_skills(repo, stage, info):
    rev = info["commit"]
    archive(repo, rev, "skills", stage / "skills.zip")
    with ZipFile(stage / "skills.zip") as z:
        z.extractall(stage / "skills")
    if (stage / "skills" / LOCAL_SKILL).exists():
        raise SystemExit(f"Upstream now provides {LOCAL_SKILL}. Resolve the name collision first.")
    manifest = subprocess.check_output(["git", "-C", repo, "show", f"{rev}:.codex-plugin/plugin.json"])
    (stage / MIT).write_bytes(subprocess.check_output(["git", "-C", repo, "show", f"{rev}:LICENSE"]))
    skills = list((stage / "skills").glob("*/SKILL.md"))
    if not skills:
        raise SystemExit("No skills in upstream tree")
    info.update(version=json.loads(manifest)["version"], count=len(skills), sha256=skills_digest(stage))


def stage_mcp(repo, stage, info):
    for file, tree in MCP_FILES.items():
        archive(repo, info["commit"], tree, stage / file)
    with ZipFile(stage / "blender-mcp.zip") as z:
        project = tomllib.loads(z.read("pyproject.toml").decode())["project"]
    with ZipFile(stage / "blender-addon.zip") as z:
        addon = tomllib.loads(z.read("blender_manifest.toml").decode())
    if project["version"] != addon["version"] or addon["id"] != "mcp":
        raise SystemExit("Use a matching Blender Lab server and extension release")
    info.update(version=project["version"], sha256={f: digest(stage / f) for f in MCP_FILES})
    shutil.copyfile(PLUGIN / "server.py", stage / "server.py")
    shutil.copyfile(PLUGIN / "server.py.lock", stage / "server.py.lock")
    subprocess.run(["uv", "lock", "--script", "server.py", "--upgrade-package", "blender-mcp"],
                   cwd=stage, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills", metavar="REF", help="community tag, branch or commit")
    parser.add_argument("--mcp", metavar="REF", help="Blender Lab release tag or commit")
    args = parser.parse_args()
    before = LOCK.read_bytes()
    lock = json.loads(before)
    verify(PLUGIN, lock)
    if not (args.skills or args.mcp):
        report(lock)
        return

    # Keep downloads and dependency resolution away from the installed tree.
    with tempfile.TemporaryDirectory(dir=PLUGIN.parent) as tmp:
        stage = Path(tmp)
        targets = []
        if args.skills:
            repo = stage / "community.git"
            lock["skills"] = fetch(repo, "skills", args.skills)
            stage_skills(repo, stage, lock["skills"])
            targets.extend(["skills", MIT])
        if args.mcp:
            repo = stage / "blender.git"
            lock["mcp"] = fetch(repo, "mcp", args.mcp)
            stage_mcp(repo, stage, lock["mcp"])
            targets.extend([*MCP_FILES, "server.py.lock"])
        (stage / LOCK.name).write_bytes((json.dumps(lock, indent=2) + "\n").encode())
        if LOCK.read_bytes() != before:
            raise SystemExit("Another sync updated the snapshot. Retry.")
        verify(PLUGIN, json.loads(before))
        if args.skills:
            shutil.copytree(PLUGIN / "skills" / LOCAL_SKILL, stage / "skills" / LOCAL_SKILL)
        replaced = []
        try:
            for name in [*targets, LOCK.name]:
                (PLUGIN / name).rename(stage / ("old-" + name))
                replaced.append(name)
                (stage / name).rename(PLUGIN / name)
            verify(PLUGIN, lock)
        except BaseException:
            for name in reversed(replaced):
                if (PLUGIN / name).exists():
                    (PLUGIN / name).rename(stage / name)
                (stage / ("old-" + name)).rename(PLUGIN / name)
            raise
    report(lock)


if __name__ == "__main__":
    main()
