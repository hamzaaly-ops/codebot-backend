from pathlib import Path
from config.settings import CODE_EXTENSIONS, EXCLUDE_DIRS

def load_code_files(repo_path):
    files = []
    for path in Path(repo_path).rglob("*"):
        if any(excl in path.parts for excl in EXCLUDE_DIRS):
            continue
        if path.suffix in CODE_EXTENSIONS and path.is_file():
            files.append({
                "path": str(path),
                "language": path.suffix[1:],
                "content": path.read_text(encoding="utf-8", errors="ignore")
            })
    return files
