import random
import turtle

# Game Setup
screen = turtle.Screen()
screen.setup(800, 700)
screen.setworldcoordinates(-500, -500, 500, 500)
screen.title("Connect 4")
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.up()

Nrows = 6
Ncols = 7
board = [[0 for _ in range(Ncols)] for _ in range(Nrows)]
gameOver = False
turn = 1


def draw_rectangle():
  t.goto(-350, -100)
  t.fillcolor("skyblue")
  t.pendown()
  t.begin_fill()
  t.goto(-350, 500)
  t.goto(350, 500)
  t.goto(350, -100)
  t.goto(-350, -100)
  t.end_fill()
  t.up()


def draw_circle(x, y, r, fillcolor, outline=None):
  t.goto(x, y)
  t.setheading(-90)
  if outline:
    t.pencolor(outline)
    t.pensize(6)
    t.pendown()
  else:
    t.pencolor("black")
    t.pensize(1)

  t.fillcolor(fillcolor)
  t.begin_fill()
  t.circle(r)
  t.end_fill()
  t.up()


def draw_board(winning_cells=None):
  t.clear()
  draw_rectangle()
  colors = {0: "white", 1: "red", 2: "blue"}

  for r in range(Nrows):
    for c in range(Ncols):
      outline = "gold" if (winning_cells and (r, c) in winning_cells) else None
      draw_circle(-340 + c * 100, 450 - r * 100, 40, colors[board[r][c]], outline)
  screen.update()


# BONUS 1 & 4: Unified direction search that returns winning coordinates
def checkwinner(value):
  # Directions: Horizontal (0,1), Vertical (1,0), Down-Right (1,1), Up-Right (-1,1)
  directions = [(0, 1), (1, 0), (1, 1), (-1, 1)]

  for r in range(Nrows):
    for c in range(Ncols):
      for dr, dc in directions:
        cells = []
        for step in range(4):
          nr, nc = r + dr * step, c + dc * step
          if 0 <= nr < Nrows and 0 <= nc < Ncols and board[nr][nc] == value:
            cells.append((nr, nc))
          else:
            break
        if len(cells) == 4:
          return cells  # Returns the 4 winning coordinates
  return None


# BONUS 3: Display ending message using turtle.write
def show_message(text, color="black"):
  t.goto(0, -250)
  t.pencolor(color)
  t.write(text, align="center", font=("Arial", 32, "bold"))
  screen.update()


def lowest_row(col):
  for r in range(Nrows - 1, -1, -1):
    if board[r][col] == 0:
      return r
  return -1


def find_open_cols():
  return [c for c in range(Ncols) if lowest_row(c) != -1]


# BONUS 2: Smarter Computer (Win if possible -> Block player -> Prefer center)
def get_smart_move(avail_cols):
  # Step 1: Check if computer (2) can win right now
  for col in avail_cols:
    r = lowest_row(col)
    board[r][col] = 2
    if checkwinner(2):
      board[r][col] = 0
      return col
    board[r][col] = 0

  # Step 2: Check if player (1) is about to win and block them
  for col in avail_cols:
    r = lowest_row(col)
    board[r][col] = 1
    if checkwinner(1):
      board[r][col] = 0
      return col
    board[r][col] = 0

  # Step 3: Prefer center column if open, otherwise pick random
  if 3 in avail_cols and random.random() < 0.6:
    return 3
  return random.choice(avail_cols)


def play(x, y):
  global turn, gameOver
  if gameOver or turn != 1:
    return

  col = int((x + 350) // 100)
  col = max(0, min(Ncols - 1, col))

  if col in find_open_cols():
    row = lowest_row(col)
    board[row][col] = 1

    win_cells = checkwinner(1)
    draw_board(win_cells)

    if win_cells:
      gameOver = True
      show_message("Player Wins!", "red")
    elif not find_open_cols():
      gameOver = True
      show_message("It's a Draw!", "black")
    else:
      turn = 2
      playc()


def playc():
  global turn, gameOver
  cols_avail = find_open_cols()

  if cols_avail:
    col = get_smart_move(cols_avail)
    row = lowest_row(col)
    board[row][col] = 2

    win_cells = checkwinner(2)
    draw_board(win_cells)

    if win_cells:
      gameOver = True
      show_message("Computer Wins!", "blue")
    elif not find_open_cols():
      gameOver = True
      show_message("It's a Draw!", "black")
    else:
      turn = 1


draw_board()
screen.onclick(play)
screen.mainloop()
