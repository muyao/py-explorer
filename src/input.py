import curses


class InputWin:
    def __init__(self) -> None:
        self.__win = curses.newwin(1, curses.COLS, curses.LINES - 1, 0)
        self.__key_combo: list[int] = []
        self.quitted = False

    def get_input(self) -> None:
        key_code = self.__win.getch()
        if key_code not in self.__key_combo:
            self.__key_combo.append(key_code)

        # Clear key combo if escape
        if self.__key_combo[-1] == 27:
            self.__key_combo = []

        match self.__key_combo:
            case [113]: # q
                self.quitted = True

        # Reset if 2 keys reached
        if len(self.__key_combo) >= 2:
            self.__key_combo = []

        self.__win.clear()
        for code in self.__key_combo:
            self.__win.addstr(f"{chr(code).strip()} ")

        self.__win.noutrefresh()
