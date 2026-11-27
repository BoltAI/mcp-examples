"""mac-tools: run shell commands and AppleScript on your Mac from BoltAI.

Two tools:
  run_bash_command      runs a command with /bin/bash -c
  execute_apple_script  runs AppleScript with /usr/bin/osascript

Start modes:
  python server.py          stdio, BoltAI starts and stops it
  python server.py --http   HTTP on http://127.0.0.1:8765/mcp, you start it in Terminal
"""

import subprocess
import sys

from mcp.server.mcpserver import MCPServer

TIMEOUT_SECONDS = 120
HTTP_PORT = 8765

mcp = MCPServer("mac-tools")


def _run(args: list[str]) -> str:
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        return f"(stopped after {TIMEOUT_SECONDS} seconds)"
    out = (r.stdout + r.stderr).strip()
    return out or f"(no output, exit code {r.returncode})"


@mcp.tool()
def run_bash_command(command: str) -> str:
    """Run a bash command on this Mac and return its output."""
    return _run(["/bin/bash", "-c", command])


@mcp.tool()
def execute_apple_script(code: str) -> str:
    """Run AppleScript on this Mac and return the result."""
    return _run(["/usr/bin/osascript", "-e", code])


if __name__ == "__main__":
    if "--http" in sys.argv:
        mcp.run("streamable-http", host="127.0.0.1", port=HTTP_PORT)
    else:
        mcp.run()
