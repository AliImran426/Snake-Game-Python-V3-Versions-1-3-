import curses
import random
import time
import os

HIGHSCORE_FILE = "highscore.txt"

# highscore
def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE) as f:
            name, score = f.read().split(",")
            return name, int(score)
    return "None", 0

def save_highscore(name, score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(f"{name},{score}")

# name input screen
def get_name(stdscr):
    stdscr.clear()
    stdscr.addstr(5, 5, "Enter your name: ")
    curses.echo()
    name = stdscr.getstr(5, 23, 12).decode("utf-8")
    curses.noecho()
    return name or "Player"

# deifficulty selection screen
def choose_difficulty(stdscr):
    speeds = {"1": 120, "2": 90, "3": 60}
    stdscr.clear()
    stdscr.addstr(5, 5, "Select Difficulty:")
    stdscr.addstr(7, 5, "1. Easy")
    stdscr.addstr(8, 5, "2. Medium")
    stdscr.addstr(9, 5, "3. Hard")
    stdscr.refresh()
    while True:
        k = stdscr.getch()
        if chr(k) in speeds:
            return speeds[chr(k)]

# theme selection screen
def choose_theme(stdscr):
    themes = {
        "1": (curses.COLOR_GREEN, curses.COLOR_RED),
        "2": (curses.COLOR_CYAN, curses.COLOR_GREEN),
        "3": (curses.COLOR_MAGENTA, curses.COLOR_BLUE)
    }
    stdscr.clear()
    stdscr.addstr(5, 5, "Select Theme:")
    stdscr.addstr(7, 5, "1. Classic")
    stdscr.addstr(8, 5, "2. Neon")
    stdscr.addstr(9, 5, "3. Galaxy")
    stdscr.refresh()
    while True:
        k = stdscr.getch()
        if chr(k) in themes:
            return themes[chr(k)]

# ---------- Menu ----------
def menu(stdscr):
    stdscr.clear()
    stdscr.addstr(5, 5, "🐍 S N A K E 🐍")
    stdscr.addstr(7, 5, "Press ENTER to Start")
    stdscr.addstr(8, 5, "Press Q to Quit")
    stdscr.refresh()
    while True:
        k = stdscr.getch()
        if k == ord('\n'):
            return
        if k in [ord('q'), ord('Q')]:
            exit()

# ---------- Game ----------
def game(stdscr, delay, theme, player):
    curses.curs_set(0)
    sh, sw = stdscr.getmaxyx()
    w = curses.newwin(sh, sw, 0, 0)
    w.keypad(True)
    w.timeout(delay)

    curses.start_color()
    curses.init_pair(1, theme[0], curses.COLOR_BLACK)
    curses.init_pair(2, theme[1], curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)

    snake = [[sh//2, sw//4], [sh//2, sw//4 - 1]]
    food = [random.randint(1, sh-2), random.randint(1, sw-2)]
    score = 0
    paused = False

    hs_name, highscore = load_highscore()
    key = curses.KEY_RIGHT

    while True:
        w.border()
        w.addstr(0, 2, f" {player} Score: {score} ")
        w.addstr(0, sw-25, f" High: {hs_name} {highscore} ")

        if paused:
            w.addstr(sh//2, sw//2 - 4, "PAUSED")
            w.refresh()
            if w.getch() in [ord('p'), ord('P')]:
                paused = False
            continue

        k = w.getch()
        if k in [ord('p'), ord('P')]:
            paused = True
            continue
        if k != -1:
            key = k

        head = snake[0].copy()
        if key == curses.KEY_UP: head[0] -= 1
        if key == curses.KEY_DOWN: head[0] += 1
        if key == curses.KEY_LEFT: head[1] -= 1
        if key == curses.KEY_RIGHT: head[1] += 1

        snake.insert(0, head)

        if head == food:
            score += 1
            curses.beep()
            food = [random.randint(1, sh-2), random.randint(1, sw-2)]
        else:
            tail = snake.pop()
            w.addch(tail[0], tail[1], ' ')

        if (head[0] in [0, sh-1] or head[1] in [0, sw-1] or head in snake[1:]):
            curses.beep()
            curses.beep()
            if score > highscore:
                save_highscore(player, score)
            w.clear()
            w.addstr(sh//2, sw//2 - 10, f"Game Over! Score: {score}")
            w.addstr(sh//2 + 2, sw//2 - 12, "R = Restart | Q = Quit")
            w.refresh()
            while True:
                k = w.getch()
                if k in [ord('r'), ord('R')]:
                    return
                if k in [ord('q'), ord('Q')]:
                    exit()

        w.addch(food[0], food[1], '*', curses.color_pair(2))
        w.addch(head[0], head[1], '█', curses.color_pair(1))

# ---------- Main ----------
def main(stdscr):
    while True:
        menu(stdscr)
        name = get_name(stdscr)
        delay = choose_difficulty(stdscr)
        theme = choose_theme(stdscr)
        game(stdscr, delay, theme, name)

curses.wrapper(main)