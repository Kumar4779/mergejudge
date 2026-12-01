"""Redact the user's home directory from run artifacts before they are saved.

Agent traces and test output carry absolute paths, so every artifact that
lands in results/ goes through redact_home() first. Both the plain path and
the dash-encoded form Claude Code uses for project dirs
(~/.claude/projects/-Users-name-...) are replaced.
"""

from pathlib import Path

PLACEHOLDER = "/Users/<redacted>"


def redact_home(text, home=None):
    home = str(home or Path.home()).rstrip("/")
    if not home:
        return text
    text = text.replace(home, PLACEHOLDER)
    return text.replace(home.replace("/", "-") + "-",
                        PLACEHOLDER.replace("/", "-") + "-")
