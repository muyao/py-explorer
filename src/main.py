import curses
import os
from pathlib import Path

import listing
import input


class App:
    def __init__(self) -> None:
        self.__running = True
        self.__first_frame = True

    def run(self, stdscr: curses.window) -> None:
        curses.curs_set(0)

        # Single line window at the bottom
        self.__input_win = input.InputWin()

        # Three directory lists
        window_width = curses.COLS // 3
        window_extra = curses.COLS - 3 * window_width
        self.__par_win = listing.DirWin(
            0,
            0,
            curses.LINES - 2,
            window_width,
            lambda: sorted(os.listdir(os.pardir)),
        )
        self.__act_win = listing.DirWinActive(
            0,
            window_width + 1,
            curses.LINES - 2,
            2 * window_width + window_extra,
            lambda: sorted(os.listdir()),
        )
        self.__cld_win = listing.DirWin(
            0,
            2 * window_width + window_extra + 1,
            curses.LINES - 2,
            curses.COLS - 1,
            self.__act_win.get_child_entries,
        )

        while self.__running:
            # No resizing window
            if stdscr.getmaxyx() != (curses.LINES, curses.COLS):
                raise RuntimeError("Window resized")

            # User input
            if not self.__first_frame:
                self.__input_win.get_input()
            if self.__input_win.quitted:
                self.__running = False

            self.__act_win.process_scroll(self.__input_win.scroll)

            # Change to parent
            if self.__input_win.lr == -1:
                # Only .. if not in root
                if Path(os.curdir).resolve() == Path(os.pardir).resolve():
                    curses.beep()
                else:
                    curr_name = Path(os.curdir).resolve().name
                    os.chdir(os.pardir)
                    self.__act_win.selected = self.__par_win.sel_name(curr_name)
                    self.__act_win.selected = min(
                        self.__act_win.selected, self.__act_win.max_y - 3
                    )

            # Change to child
            elif self.__input_win.lr == 1:
                if not self.__act_win.is_dir_selected():
                    curses.beep()
                else:
                    os.chdir(self.__act_win.get_child_path())
                    self.__act_win.selected = 0

            # Refresh the windows
            self.__par_win.refresh()
            self.__act_win.refresh()
            self.__cld_win.refresh()

            curses.doupdate()
            self.__first_frame = False


if __name__ == "__main__":
    app = App()
    curses.wrapper(app.run)
