import curses
import os
from pathlib import Path

import entry


class DirWin:
    def __init__(
        self,
        starty: int,
        startx: int,
        endy: int,
        endx: int,
        get_entries,
    ) -> None:
        """
        :param int starty: Starting y of the window. (inclusive)
        :param int startx: Starting x of the window. (inclusive)
        :param int endy: End y of the window. (inclusive)
        :param int endx: End x of the window. (inclusive)
        """
        self._win = curses.newwin(
            endy - starty + 1,
            endx - startx + 1,
            starty,
            startx,
        )
        self._entries: list[str] = []
        self.__get_entries = get_entries
        self.max_y, self.max_x = self._win.getmaxyx()
        self.scroll = 0
        self._num_entries = 0

    def _show_entries(self) -> None:
        i = self.scroll
        for y in range(1, self.max_y - 1):
            if i >= len(self._entries):
                break

            entry = self._entries[i]

            self._win.addnstr(y, 2, entry, self.max_x - 4)
            i += 1

    def __update_entries(self) -> None:
        self._entries: list[str] = self.__get_entries()
        self._num_entries = len(self._entries)
        self._max_selected = self._num_entries - 1

    def refresh(self) -> None:
        self.__update_entries()

        self._win.clear()
        self._win.border()

        self._show_entries()

        self._win.noutrefresh()

    def sel_name(self, name: str) -> int:
        return self._entries.index(name)


class DirWinActive(DirWin):
    def __init__(
        self,
        starty: int,
        startx: int,
        endy: int,
        endx: int,
        get_entries,
    ) -> None:
        super().__init__(starty, startx, endy, endx, get_entries)
        self.selected = 0
        self._max_selected = 0

    def is_dir_selected(self) -> bool:
        selected_path = self.get_child_path()
        return selected_path.is_dir()

    def is_dir_empty(self) -> bool:
        return len(os.listdir(self.get_child_path())) == 0

    def get_child_path(self) -> Path:
        return Path(os.curdir).resolve() / self._entries[self.selected]

    def get_child_entries(self) -> list[str]:
        if self.is_dir_selected():
            return entry.cld_entries(self.get_child_path())
        else:
            return entry.file_entries(self.get_child_path())

    def _show_entries(self) -> None:
        i = self.scroll
        for y in range(1, self.max_y - 1):
            if i >= len(self._entries):
                break

            entry = self._entries[i]

            if i == self.selected:
                self._win.addnstr(
                    y, 2, entry, self.max_x - 4, curses.A_STANDOUT
                )
            else:
                self._win.addnstr(y, 2, entry, self.max_x - 4)
            i += 1

    def process_scroll(self, scroll_amount: int) -> None:
        self.selected += scroll_amount
        self.limit_sel()

        sel_scr_off = self.selected - self.scroll
        if sel_scr_off < 3 and self.scroll > 0:
            self.scroll -= 1
        elif sel_scr_off > self.max_y - 6:
            self.scroll += 1

    def limit_sel(self):
        self.selected = max(self.selected, 0)
        self.selected = min(self.selected, self._max_selected)
