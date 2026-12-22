import argparse
import json
from pathlib import Path
from .analysis import analyze_project
from .git_helpers import git_status

def main():
    parser = argparse.ArgumentParser(prog="devtools")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Summarize project files")
    analyze.add_argument("directory", nargs="?", type=Path, default=Path("."))
    analyze.add_argument("--json", action="store_true")
    status = sub.add_parser("git-status", help="Show concise Git status")
    status.add_argument("directory", nargs="?", type=Path, default=Path("."))
    args = parser.parse_args()
    try:
        if args.command == "analyze":
            data = analyze_project(args.directory)
            if args.json:
                print(json.dumps(data, indent=2))
            else:
                print(f"Project: {data['root']}\nFiles: {data['file_count']}\nSize: {data['total_bytes']} bytes")
                for ext, count in data["extensions"].items():
                    print(f"  {ext:16} {count}")
        else:
            print(git_status(args.directory))
    except (OSError, RuntimeError) as exc:
        parser.error(str(exc))
if __name__ == "__main__":
    main()
