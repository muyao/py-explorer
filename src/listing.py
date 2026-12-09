import curses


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
        self._max_y, self._max_x = self._win.getmaxyx()
        self._scroll = 0
        self._num_entries = 0

    def _show_entries(self) -> None:
        i = self._scroll
        for y in range(1, self._max_y - 1):
            if i >= len(self._entries):
                break

            entry = self._entries[i]

            self._win.addnstr(y, 2, entry, self._max_x - 4)
            i += 1

    def refresh(self) -> None:
        self._entries: list[str] = self.__get_entries()
        self._num_entries = len(self._entries)

        self._win.clear()
        self._win.border()

        self._show_entries()

        self._win.noutrefresh()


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
        self.__selected = 0
        self.__max_selected = 0

    def get_child_entries(self) -> list[str]:
        return ["TODO"]  # TODO

    def _show_entries(self) -> None:
        i = self._scroll
        for y in range(1, self._max_y - 1):
            if i >= len(self._entries):
                break

            entry = self._entries[i]

            if i == self.__selected:
                self._win.addnstr(
                    y, 2, entry, self._max_x - 4, curses.A_STANDOUT
                )
            else:
                self._win.addnstr(y, 2, entry, self._max_x - 4)
            i += 1

    def process_scroll(self, scroll_amount: int) -> None:
        self.__max_selected = self._num_entries - 1
        self.__selected += scroll_amount
        if self.__selected < 0 or self.__selected > self.__max_selected:
            self.__selected -= scroll_amount
        sel_scr_off = self.__selected - self._scroll
        if sel_scr_off < 3 and self._scroll > 0:
            self._scroll -= 1
        elif sel_scr_off > self._max_y - 6:
            self._scroll += 1