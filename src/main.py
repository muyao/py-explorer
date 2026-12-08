import curses

import listing
import input


class App:
    def __init__(self) -> None:
        self.__running = True

    def run(self, stdscr: curses.window) -> None:
        # Hide cursor
        curses.curs_set(0)

        # Single line window at the bottom
        self.__input_win = input.InputWin()

        # Three directory lists
        tmp1 = curses.COLS // 3
        tmp2 = curses.COLS - 3 * tmp1
        self.__par_win = listing.DirWin(
            0,
            0,
            curses.LINES - 2,
            tmp1,
        )
        self.__wrk_win = listing.DirWin(
            0,
            tmp1 + 1,
            curses.LINES - 2,
            2 * tmp1 + tmp2,
        )
        self.__cld_win = listing.DirWin(
            0,
            2 * tmp1 + tmp2 + 1,
            curses.LINES - 2,
            curses.COLS - 1,
        )

        while self.__running:
            # No resizing windows
            if stdscr.getmaxyx() != (curses.LINES, curses.COLS):
                raise RuntimeError("Window resized")

            # Clear screen
            stdscr.clear()

            # Refresh the lists
            self.__par_win.refresh()
            self.__wrk_win.refresh()
            self.__cld_win.refresh()

            # User input
            self.__input_win.get_input()
            if self.__input_win.quitted:
                self.__running = False

            curses.doupdate()


if __name__ == "__main__":
    app = App()
    curses.wrapper(app.run)
