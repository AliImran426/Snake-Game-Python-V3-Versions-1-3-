import random
import curses  # For console UI

# Initialize screen
screen = curses.initscr()
curses.curs_set(0)
sh, sw = screen.getmaxyx()
w = curses.newwin(sh, sw, 0, 0)
w.keypad(1)
w.timeout(100)

# Snake and food
snk_x = sw//4
snk_y = sh//2
snake = [[snk_y, snk_x],
         [snk_y, snk_x-1],
         [snk_y, snk_x-2]]
food = [sh//2, sw//2]
w.addch(food[0], food[1], curses.ACS_PI)

key = curses.KEY_RIGHT
score = 0

while True:
    next_key = w.getch()
    key = key if next_key == -1 else next_key

    # Calculate new head
    head = [snake[0][0], snake[0][1]]
    if key == curses.KEY_DOWN:
        head[0] += 1
    if key == curses.KEY_UP:
        head[0] -= 1
    if key == curses.KEY_LEFT:
        head[1] -= 1
    if key == curses.KEY_RIGHT:
        head[1] += 1

    # Insert new head
    snake.insert(0, head)

    # Check if snake ate food
    if snake[0] == food:
        score += 1
        food = None
        while food is None:
            nf = [random.randint(1, sh-2), random.randint(1, sw-2)]
            food = nf if nf not in snake else None
        w.addch(food[0], food[1], curses.ACS_PI)
    else:
        tail = snake.pop()
        w.addch(tail[0], tail[1], ' ')

    # Game over conditions
    if (snake[0][0] in [0, sh] or
        snake[0][1] in [0, sw] or
        snake[0] in snake[1:]):
        curses.endwin()
        print(f"Game Over! Your score: {score}")
        break

    w.addch(snake[0][0], snake[0][1], curses.ACS_CKBOARD)