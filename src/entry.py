import os
import time
from pathlib import Path


def par_entries() -> list[str]:
    if Path(os.curdir).resolve() == Path(os.pardir).resolve():
        return []  # Root
    else:
        return sorted(os.listdir(os.pardir))


def act_entries() -> list[str]:
    return sorted(os.listdir())


def cld_entries(cld_path: Path) -> list[str]:
    return sorted(os.listdir(cld_path))


def file_entries(cld_path: Path) -> list[str]:
    fs_stats = os.stat(cld_path)

    output: list[str] = []
    output.append(cld_path.name)
    output.append("")
    output.append(f"Size: {fs_stats.st_size:,} bytes")
    output.append("Last modified:")
    output.append("  " + time.ctime(fs_stats.st_mtime))
    output.append(f"Permissions: {fs_stats.st_mode:o}")

    return output
