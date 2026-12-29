import random
import tkinter as tk

window = tk.Tk()
window.title("Minesweeper")

Nrows = 9
Ncols = 9
Nmines = 10

colors = [
    "white",
    "blue",
    "green",
    "red",
    "dark blue",
    "brown",
    "cyan",
    "black",
    "gray",
]

# Game state variables
field = []
buttons = []
locations = []
flagged = set()
game_over = False
timer_running = False
elapsed_time = 0

# BONUS 3 & 4: Top GUI Panel (Status Counters, Restart Button, Timer)
top_frame = tk.Frame(window, pady=8)
top_frame.pack()

status_label = tk.Label(
    top_frame, text="Flags: 0/10 | Revealed: 0/71", font=("Arial", 10, "bold")
)
status_label.grid(row=0, column=0, padx=10)

restart_btn = tk.Button(
    top_frame,
    text="Restart",
    font=("Arial", 10, "bold"),
    command=lambda: start_game(),
)
restart_btn.grid(row=0, column=1, padx=10)

timer_label = tk.Label(top_frame, text="Time: 0s", font=("Arial", 10, "bold"))
timer_label.grid(row=0, column=2, padx=10)

grid_frame = tk.Frame(window, padx=10, pady=10)
grid_frame.pack()


def update_timer():
  global elapsed_time
  if timer_running and not game_over:
    elapsed_time += 1
    timer_label.config(text=f"Time: {elapsed_time}s")
    window.after(1000, update_timer)


def update_status():
  revealed = sum(
      1
      for r in range(Nrows)
      for c in range(Ncols)
      if buttons[r][c]["state"] == "disabled"
  )
  safe_total = Nrows * Ncols - Nmines
  status_label.config(
      text=f"Flags: {len(flagged)}/{Nmines} | Revealed: {revealed}/{safe_total}"
  )


def find_neighbors(r0, c0):
  nn = []
  for r in range(max(0, r0 - 1), min(Nrows, r0 + 2)):
    for c in range(max(0, c0 - 1), min(Ncols, c0 + 2)):
      if (r, c) != (r0, c0):
        nn.append((r, c))
  return nn


# BONUS 2: Right-Click Flagging Feature
def toggle_flag(event, r, c):
  global timer_running
  if game_over or buttons[r][c]["state"] == "disabled":
    return

  if not timer_running:
    timer_running = True
    update_timer()

  if (r, c) in flagged:
    flagged.remove((r, c))
    buttons[r][c].config(text=" ", fg="black")
  else:
    flagged.add((r, c))
    buttons[r][c].config(text="🚩", fg="red")

  update_status()


def clickOn(r, c):
  global game_over, timer_running

  # Ignore clicks if game ended or cell is flagged
  if game_over or (r, c) in flagged or buttons[r][c]["state"] == "disabled":
    return

  if not timer_running:
    timer_running = True
    update_timer()

  if field[r][c] == 9:
    # Hit a mine -> Game Over
    game_over = True
    timer_running = False
    for kk in range(Nrows):
      for jj in range(Ncols):
        buttons[kk][jj]["state"] = "disabled"
        buttons[kk][jj].config(relief=tk.SUNKEN)
        if field[kk][jj] == 9:
          buttons[kk][jj]["text"] = "*"
          buttons[kk][jj].config(background="red", disabledforeground="black")
    status_label.config(text="BOOM! Game Over", fg="red")
    return

  elif field[r][c] != 0:
    buttons[r][c]["state"] = "disabled"
    buttons[r][c].config(relief=tk.SUNKEN)
    buttons[r][c]["text"] = str(field[r][c])
    buttons[r][c].config(disabledforeground=colors[field[r][c]])
  else:
    OpenUp(r, c)

  update_status()

  if checkWinner():
    game_over = True
    timer_running = False
    for location in locations:
      r_m, c_m = divmod(location, Ncols)
      buttons[r_m][c_m]["state"] = "disabled"
      buttons[r_m][c_m].config(
          relief=tk.SUNKEN,
          text="*",
          background="green",
          disabledforeground="black",
      )
    status_label.config(text="Player Won!", fg="green")


def checkWinner():
  count = sum(
      1
      for r in range(Nrows)
      for c in range(Ncols)
      if buttons[r][c]["state"] == "disabled"
  )
  return count == (Nrows * Ncols - Nmines)


def OpenUp(r, c):
  if buttons[r][c]["state"] == "disabled" or (r, c) in flagged:
    return

  buttons[r][c]["state"] = "disabled"
  buttons[r][c].config(relief=tk.SUNKEN)

  if field[r][c] == 0:
    for nr, nc in find_neighbors(r, c):
      OpenUp(nr, nc)
  else:
    buttons[r][c]["text"] = str(field[r][c])
    buttons[r][c].config(disabledforeground=colors[field[r][c]])


def start_game():
  global field, buttons, locations, flagged, game_over, timer_running, elapsed_time

  # Reset state
  game_over = False
  timer_running = False
  elapsed_time = 0
  flagged.clear()
  status_label.config(fg="black")
  timer_label.config(text="Time: 0s")

  # Clear existing buttons if restarting
  for widget in grid_frame.winfo_children():
    widget.destroy()

  buttons = []
  for kk in range(Nrows):
    buttons.append([])
    for jj in range(Ncols):
      b = tk.Button(
          grid_frame,
          width=2,
          font=("Arial", 14, "bold"),
          text=" ",
          command=lambda r=kk, c=jj: clickOn(r, c),
      )
      # Bind Right-Click (<Button-3> on Windows/Linux, <Button-2> on macOS)
      b.bind("<Button-3>", lambda e, r=kk, c=jj: toggle_flag(e, r, c))
      b.bind("<Button-2>", lambda e, r=kk, c=jj: toggle_flag(e, r, c))
      b.grid(row=kk, column=jj)
      buttons[kk].append(b)

  # Generate random mines (removed hardcoded override)
  locations_all = list(range(Nrows * Ncols))
  locations = random.sample(locations_all, Nmines)

  field = [[0 for _ in range(Ncols)] for _ in range(Nrows)]
  for location in locations:
    r_m, c_m = divmod(location, Ncols)
    field[r_m][c_m] = 9
    for nr, nc in find_neighbors(r_m, c_m):
      if field[nr][nc] != 9:
        field[nr][nc] += 1

  update_status()


start_game()
window.mainloop()
