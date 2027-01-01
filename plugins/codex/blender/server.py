# /// script
# requires-python = ">=3.11"
# dependencies = ["blender-mcp"]
# [tool.uv.sources]
# blender-mcp = {path = "./blender-mcp.zip"}
# ///
"""Start the unmodified Blender Lab server with a local Blender executable."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def candidates():
    if path := shutil.which("blender"):
        yield Path(path)
    if sys.platform == "win32":
        import winreg

        try:
            key_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Steam App 365670"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                yield Path(winreg.QueryValueEx(key, "InstallLocation")[0]) / "blender.exe"
        except OSError:
            pass
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
                steam = Path(winreg.QueryValueEx(key, "SteamPath")[0])
            yield steam / "steamapps/common/Blender/blender.exe"
            libraries = (steam / "steamapps/libraryfolders.vdf").read_text(encoding="utf-8")
            for path in re.findall(r'"path"\s+"([^"]+)"', libraries):
                yield Path(path) / "steamapps/common/Blender/blender.exe"
        except OSError:
            pass
        root = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Blender Foundation"
        yield from sorted(root.glob("Blender */blender.exe"), reverse=True)
    elif sys.platform == "darwin":
        yield Path("/Applications/Blender.app/Contents/MacOS/Blender")
    else:
        yield Path.home() / ".local/share/Steam/steamapps/common/Blender/blender"
        yield Path("/snap/bin/blender")


def blender_path():
    if path := os.environ.get("BLENDER_PATH"):
        return Path(path)
    return next((p for p in candidates() if p.is_absolute() and p.is_file()), None)


if __name__ == "__main__":
    import blmcp

    os.environ["BLENDER_MCP_HOST"] = "localhost"
    if path := blender_path():
        os.environ["BLENDER_PATH"] = str(path)
    if sys.argv[1:] == ["--install-addon"]:
        if not path or not path.is_file():
            sys.exit("Set BLENDER_PATH to the Blender executable.")
        addon = Path(__file__).with_name("blender-addon.zip").resolve()
        sys.exit(subprocess.call([str(path), "--background", "--command", "extension",
                                  "install-file", str(addon), "--repo", "user_default", "--enable"]))
    if sys.argv[1:] == ["--doctor"]:
        from importlib.metadata import version

        print("Blender Lab MCP", version("blender-mcp"))
        print("Blender:", path or "not detected (set BLENDER_PATH for CLI tools)")
        print("Add-on:", Path(__file__).with_name("blender-addon.zip").resolve())
        print("Endpoint: localhost:" + os.environ.get("BLENDER_MCP_PORT", "9876"))
        sys.exit(0 if path and path.is_file() else 1)
    sys.exit(blmcp.main())
