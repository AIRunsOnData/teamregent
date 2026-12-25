"""Command line entry point. The command that opens the space comes later."""

from __future__ import annotations

import argparse

from teamregent import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="teamregent",
        description="One open space for all your Claude Code agents.",
    )
    parser.add_argument("--version", action="version", version=f"teamregent {__version__}")
    parser.parse_args(argv)
    print(f"teamregent {__version__}: early preview, not released yet.")
    print("Follow progress: https://github.com/AIRunsOnData/teamregent")
    return 0
