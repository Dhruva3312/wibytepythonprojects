import turtle

# 1. Setup screen and turtle
screen = turtle.Screen()
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

def draw_sq(x, y, clr):
  t.goto(x, y)
  t.setheading(0)
  t.fillcolor(clr)
  t.begin_fill()
  for _ in range(4):
    t.forward(20)
    t.left(90)
  t.end_fill()

# 2. Draw bit labels ONCE before the animation starts
for bit in range(8):
  t.goto(100 - 40 * bit, 40)
  t.write(f"b{bit}")

# 3. Configuration
style = 3
initial_patterns = {
    0: 0b00000011,
    1: 0b11000000,
    2: 0b11000011,
    3: 0b00000000,  # Fixed: starts empty so bit 0 lights up on cnt=0
    5: 0b01111111,
}
pattern = initial_patterns.get(style, 0)
cnt = 0

# 4. Main animation loop (non-blocking)
def update_frame():
  global pattern, cnt

  if style == 0:
    pattern = (pattern << 2) & 0xFF  # '& 0xFF' keeps it within 8 bits
    if pattern == 0:
      pattern = 0b00000011
  elif style == 1:
    pattern >>= 2
    if pattern == 0:
      pattern = 0b11000000
  elif style == 2:
    pattern ^= 0xFF  # 0xFF is shorter for 0b11111111
  elif style == 3:
    if pattern == 0xFF:
      pattern = 0
    else:
      pattern |= 1 << (cnt % 8)
    cnt += 1

  # Draw the 8 LEDs
  for bit in range(8):
    is_on = (pattern >> bit) & 1  # Cleaner way to check a single bit
    color = "red" if is_on else "white"
    draw_sq(100 - 40 * bit, 0, color)

  screen.update()
  screen.ontimer(update_frame, 500)  # Schedule next frame in 500ms

update_frame()
screen.mainloop()
