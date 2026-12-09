import curses
import os
import pyperclip
from pathlib import Path

import entry
import input
import listing
import pathdisplay


class App:
    def __init__(self) -> None:
        self.__running = True
        self.__first_frame = True

    def run(self, stdscr: curses.window) -> None:
        curses.curs_set(0)

        # Single line window at the bottom
        self.__input_win = input.InputWin()

        # Window at the top for path
        self.__path_win = pathdisplay.PathWin()

        # Directory windows
        window_width = curses.COLS // 3
        window_extra = curses.COLS - 3 * window_width
        self.__par_win = listing.DirWin(
            1,
            0,
            curses.LINES - 2,
            window_width,
            entry.par_entries,
        )
        self.__act_win = listing.DirWinActive(
            1,
            window_width + 1,
            curses.LINES - 2,
            2 * window_width + window_extra,
            entry.act_entries,
        )
        self.__cld_win = listing.DirWin(
            1,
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
                    if self.__act_win.selected - self.__act_win.scroll < 0:
                        self.__act_win.scroll = 0
                        self.__act_win.selected = 0

            # Change to child
            elif self.__input_win.lr == 1:
                if (
                    not self.__act_win.is_dir_selected()
                    or self.__act_win.is_dir_empty()
                ):
                    curses.beep()
                else:
                    os.chdir(self.__act_win.get_child_path())
                    self.__act_win.selected = 0
                    self.__act_win.scroll = 0

            # Refresh the windows
            self.__par_win.refresh()
            self.__act_win.refresh()
            self.__cld_win.refresh()

            self.__path_win.refresh()

            curses.doupdate()
            self.__first_frame = False

        # Copy final path to clipboard
        pyperclip.copy(
            f'cd "{str(Path(os.curdir).resolve()).replace('"', '\\"')}"'
        )


if __name__ == "__main__":
    app = App()
    curses.wrapper(app.run)
