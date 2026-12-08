import curses
import os


class DirWin:
    def __init__(
        self,
        starty: int,
        startx: int,
        endy: int,
        endx: int,
    ) -> None:
        """
        :param int starty: Starting y of the window. (inclusive)
        :param int startx: Starting x of the window. (inclusive)
        :param int endy: End y of the window. (inclusive)
        :param int endx: End x of the window. (inclusive)
        """
        self.__win = curses.newwin(
            endy - starty + 1,
            endx - startx + 1,
            starty,
            startx,
        )
        self.__entries = []

    def refresh(self) -> None:
        self.__entries = os.listdir()

        self.__win.clear()
        self.__win.border()

        y = 1
        for entry in self.__entries:
            self.__win.addstr(y, 1, entry)
            y += 1

        self.__win.noutrefresh()


class DirWinActive(DirWin):
    def __init__(self, starty: int, startx: int, endy: int, endx: int) -> None:
        super().__init__(starty, startx, endy, endx)
