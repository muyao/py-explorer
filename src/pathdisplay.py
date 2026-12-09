import curses
import os
from pathlib import Path


class PathWin:
    def __init__(self) -> None:
        self.__win = curses.newwin(1, curses.COLS, 0, 1)
        self.__path = Path(os.curdir).resolve()

    def refresh(self) -> None:
        self.__win.clear()
        self.__path = Path(os.curdir).resolve()
        self.__win.addnstr(0, 0, str(self.__path), curses.COLS - 2)
        self.__win.noutrefresh()
