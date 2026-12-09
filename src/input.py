import curses


class InputWin:
    def __init__(self) -> None:
        self.__win = curses.newwin(1, curses.COLS, curses.LINES - 1, 0)
        self.__key_combo: list[int] = []
        self.quitted = False
        self.scroll = 0
        self.lr = 0

    def get_input(self) -> None:
        self.scroll = 0
        self.lr = 0

        key_code = self.__win.getch()
        if key_code == -1:
            return
        if key_code not in self.__key_combo:
            self.__key_combo.append(key_code)

        # Clear key combo if escape
        if self.__key_combo[-1] == 27:
            self.__key_combo = []

        match self.__key_combo:
            case [113]:  # q
                self.quitted = True
                self.__key_combo = []
            case [106]:  # j
                self.scroll = 1
                self.__key_combo = []
            case [107]:  # k
                self.scroll = -1
                self.__key_combo = []
            case [104]:  # h
                self.lr = -1
                self.__key_combo = []
            case [108]:  # l
                self.lr = 1
                self.__key_combo = []
            case [32]:
                self.__key_combo = []
            case _:
                curses.beep()
                self.__key_combo = []

        # Reset if 2 keys reached
        if len(self.__key_combo) >= 2:
            self.__key_combo = []

        self.__win.clear()
        for code in self.__key_combo:
            self.__win.addstr(f"{chr(code).strip()} ")

        self.__win.noutrefresh()
