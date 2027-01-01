---
name: blender-setup
description: Set up or diagnose this Codex plugin's local Blender Lab MCP server and Blender extension. Use for onboarding, missing Blender tools or a refused connection.
---

Use the plugin root two levels above this file's directory as the working directory.
Use the installed copy, so the dependency cache matches the server Codex launches.

1. Check that `uv` is on PATH. Run `uv run --locked --script server.py --doctor`.
   The first run builds the bundled server and fetches dependencies. For a missing
   executable, set `BLENDER_PATH` to the absolute executable path in the environment
   that starts Codex. The skills target Blender 5.2 or later.
2. If the Blender tools are present, try `get_objects_summary` first. A connection
   failure can mean Blender is closed or the extension is stopped. Check the MCP
   add-on preferences, online access and localhost port (default 9876,
   override with `BLENDER_MCP_PORT`). Avoid a second copy of the extension.
3. If the extension is missing, explain that enabling it lets local clients run
   Python with the Blender user's permissions and defaults to Auto Start.
   Only with permission to install and enable it, and with Blender closed, run
   `uv run --locked --script server.py --install-addon`. Alternatively use Install
   from Disk with the bundled blender-addon.zip. Never close a user's scene,
   overwrite preferences with factory defaults or enable online access silently.
4. Reopen Blender, start MCP if needed, and verify with `get_objects_summary`.
   Report separately whether the server loaded and a live scene responded.
   For modeling work follow blender-mcp-workflow and blender-director. Resolve
   community script paths relative to the installed skill directories.
