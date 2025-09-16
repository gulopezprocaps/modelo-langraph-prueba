from __future__ import annotations
import os
from typing import List


def list_supported_files(root: str) -> List[str]:
    exts = {".docx", ".xlsx", ".pdf"}
    paths: List[str] = []
    for r, _, files in os.walk(root):
        for f in files:
            if os.path.splitext(f)[1].lower() in exts:
                paths.append(os.path.join(r, f))
    return paths


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def safe_stem(path: str) -> str:
    return os.path.splitext(os.path.basename(path))[0]

