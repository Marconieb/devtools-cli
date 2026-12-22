from pathlib import Path

IGNORED = {".git", ".venv", "venv", "__pycache__", "node_modules", ".pytest_cache"}

def analyze_project(directory: Path):
    root = directory.expanduser().resolve()
    if not root.is_dir():
        raise NotADirectoryError(root)
    files = [p for p in root.rglob("*") if p.is_file()
             and not any(part in IGNORED for part in p.parts)]
    extensions = {}
    for path in files:
        ext = path.suffix.lower() or "[no extension]"
        extensions[ext] = extensions.get(ext, 0) + 1
    return {"root": str(root), "file_count": len(files),
            "total_bytes": sum(p.stat().st_size for p in files),
            "extensions": dict(sorted(extensions.items()))}
