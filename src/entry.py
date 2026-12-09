import os
from pathlib import Path


def par_entries() -> list[str]:
    if Path(os.curdir).resolve() == Path(os.pardir).resolve():
        return [] # Root
    else:
        return sorted(os.listdir(os.pardir)) 

def act_entries() -> list[str]:
    return sorted(os.listdir())