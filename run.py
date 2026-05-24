#!/usr/bin/env python3
"""
run.py — one-command launcher for the Spring on Kubernetes Learning Garden.

Usage:
    python3 run.py            # starts the server and opens your browser
    python3 run.py --no-open  # starts the server, don't open the browser

Requires: Node.js (any recent version). No npm install needed — the
server uses only Node's built-in `http` module.
"""

import argparse
import os
import shutil
import signal
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SERVER_JS = ROOT / "server.js"
DEFAULT_PORT = 3000
URL = f"http://localhost:{DEFAULT_PORT}"


def color(text, c):
    codes = {"green": "32", "yellow": "33", "red": "31", "cyan": "36", "dim": "2"}
    return f"\033[{codes.get(c, '0')}m{text}\033[0m"


def check_node():
    if shutil.which("node") is None:
        print(color("✗ Node.js is not installed.", "red"))
        print("  Install it from https://nodejs.org/  (any recent version works)")
        sys.exit(1)


def check_files():
    if not SERVER_JS.exists():
        print(color(f"✗ server.js not found at {SERVER_JS}", "red"))
        sys.exit(1)


def banner():
    print()
    print(color("  🌱  Spring on Kubernetes — Learning Garden", "green"))
    print(color("  ────────────────────────────────────────", "dim"))
    print(color(f"  Launching at  {URL}", "cyan"))
    print(color("  Press Ctrl+C to stop the server.", "dim"))
    print()


def main():
    parser = argparse.ArgumentParser(description="Launch the Learning Garden.")
    parser.add_argument("--no-open", action="store_true",
                        help="Do not open the browser automatically.")
    args = parser.parse_args()

    check_node()
    check_files()
    banner()

    proc = subprocess.Popen(
        ["node", str(SERVER_JS)],
        cwd=str(ROOT),
        stdout=sys.stdout,
        stderr=sys.stderr,
    )

    if not args.no_open:
        time.sleep(1.2)
        try:
            webbrowser.open(URL)
        except Exception:
            pass

    try:
        proc.wait()
    except KeyboardInterrupt:
        print(color("\n  Stopping…", "yellow"))
        try:
            proc.send_signal(signal.SIGINT)
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        print(color("  Server stopped. See you next time. 🌿", "green"))


if __name__ == "__main__":
    main()
