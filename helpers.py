from typing import List
from pathlib import Path
import inspect

def _resolve_caller_path(path: str | Path, stack_depth: int = 2) -> Path:
    target = Path(path)
    if not target.is_absolute():
        caller_file = inspect.stack()[stack_depth].filename
        caller_dir = Path(caller_file).resolve().parent
        target = caller_dir / target
    return target.resolve()

class File:
    def __init__(self, path: str | Path):
        self.path = _resolve_caller_path(path)

    def lines(self) -> List[str]:
        with open(self.path, "r") as f:
            return [line.strip() for line in f.readlines()]
    
    def first_line(self) -> str:
        return self.lines()[0]

    def create(self):
        self.path.touch()

    def overwrite(self, content: str):
        with open(self.path, "w") as f:
            f.write(content)

    def __repr__(self) -> str:
        return f"File({self.path})"



class Directory:
    def __init__(self, path: str | Path):
        self.path = _resolve_caller_path(path)

    def files(self, pattern: str = "*") -> List[File]:
        matcher = self.path.glob(pattern)
        return [File(p) for p in matcher if p.is_file()]

    def dirs(self, pattern: str = "*") -> List['Directory']:
        matcher = self.path.glob(pattern)
        return [Directory(p) for p in matcher if p.is_dir()]

    def create(self):
        self.path.mkdir(exist_ok=True)

    def __repr__(self):
        return f"Directory({self.path})"
