# Copyright (c) 2026 ishesensei. Personal use only. See https://github.com/ishesensei/llr-bridge/blob/main/LICENSE
"""Generate the policy literal and the offline installer from canonical sources."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def replace_line(text, marker, value):
    lines = text.splitlines(keepends=True)
    index, = [i for i, line in enumerate(lines) if line.startswith(marker)]
    lines[index] = marker + json.dumps(value).replace("<", r"\u003c") + ";\n"
    return "".join(lines)




if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    sync(parser.parse_args().check)
