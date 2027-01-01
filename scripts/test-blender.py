# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=1.2,<2"]
# ///
"""Smoke-test the packaged stdio server against a disposable, headless Blender."""

import argparse
import asyncio
import json
import os
from pathlib import Path
import runpy
import socket
import subprocess
import tempfile
import time

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def probe(plugin, config, env):
    params = StdioServerParameters(command=config["command"], args=config["args"],
                                  cwd=plugin / config["cwd"], env=env)
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tools = {t.name for t in (await session.list_tools()).tools}
        print(f"{len(tools)} tools")
        required = {"get_objects_summary", "execute_blender_code", "get_python_api_docs",
                    "get_screenshot_of_area_as_image", "execute_blender_code_for_cli"}
        if not required <= tools:
            raise RuntimeError(f"Missing tools: {required - tools}")

        async def call(name, **args):
            reply = await session.call_tool(name, args)
            if reply.isError:
                raise RuntimeError(str(reply.content))
            return reply.structuredContent or json.loads(reply.content[0].text)

        docs = await call("get_python_api_docs", identifier="bpy.types.Object")
        assert docs["found"], docs
        summary = await call("get_objects_summary")
        assert "Cube" in json.dumps(summary), summary
        script = plugin / "skills/blender-mcp-workflow/scripts/scene_audit.py"
        code = (f"import runpy\nresult = runpy.run_path({str(script)!r}, "
                "init_globals={'ARGS': {'tri_budget': 10}})['result']")
        response = await call("execute_blender_code", code=code)
        assert response["status"] == "ok", response
        audit = response["result"]
        assert audit["object_count"] == 3 and audit["total_tris"] == 12 and audit["over_budget"], audit
        print("API docs, default scene and community audit OK (3 objects, 12 triangles)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plugin", type=Path,
                        default=Path(__file__).resolve().parents[1] / "plugins/codex/blender")
    plugin = parser.parse_args().plugin.resolve()
    config = json.loads((plugin / ".mcp.json").read_bytes())["mcpServers"]["blender"]
    blender = runpy.run_path(str(plugin / "server.py"))["blender_path"]()
    if not blender or not blender.is_file():
        raise SystemExit("Set BLENDER_PATH to a Blender 5.2+ executable")
    with tempfile.TemporaryDirectory() as folder:
        home = Path(folder)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = str(sock.getsockname()[1])
        env = dict(os.environ, BLENDER_MCP_PORT=port, BLENDER_USER_RESOURCES=folder,
                   BLENDER_USER_CONFIG=str(home / "config"), BLENDER_USER_EXTENSIONS=str(home / "extensions"),
                   BLENDER_USER_SCRIPTS=str(home / "scripts"))
        subprocess.run([config["command"], *config["args"], "--install-addon"],
                       cwd=plugin / config["cwd"], env=env, check=True)
        assert (home / "config/userpref.blend").exists()
        process = subprocess.Popen([blender, "--background", "--online-mode", "--command",
                                    "blender_mcp", "--host", "127.0.0.1", "--port", port], env=env)
        try:
            deadline = time.monotonic() + 30
            while True:
                if process.poll() is not None or time.monotonic() > deadline:
                    raise RuntimeError("Temporary Blender add-on did not start")
                try:
                    with socket.create_connection(("127.0.0.1", int(port)), timeout=0.5):
                        break
                except OSError:
                    time.sleep(0.2)
            asyncio.run(asyncio.wait_for(probe(plugin, config, env), timeout=90))
        finally:
            process.terminate()
            process.wait(timeout=15)


if __name__ == "__main__":
    main()
