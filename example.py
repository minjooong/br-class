import turtle
import math


t = turtle.Turtle()
t.shape("turtle")
t.speed(10)
t.pensize(2)


def goto(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


# ── 잔디 ──────────────────────────────────────────────
def draw_grass():
    goto(-400, -150)
    t.fillcolor("#4CAF50")
    t.color("#4CAF50")
    t.begin_fill()
    t.goto(400, -150)
    t.goto(400, -300)
    t.goto(-400, -300)
    t.goto(-400, -150)
    t.end_fill()


# ── 해 ────────────────────────────────────────────────
def draw_sun(cx, cy, r):
    # 광선
    t.color("#FFD700")
    t.pensize(2)
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x1 = cx + (r + 5) * math.cos(rad)
        y1 = cy + (r + 5) * math.sin(rad)
        x2 = cx + (r + 22) * math.cos(rad)
        y2 = cy + (r + 22) * math.sin(rad)
        goto(x1, y1)
        t.goto(x2, y2)

    # 원
    goto(cx, cy - r)
    t.fillcolor("#FFD700")
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.pensize(2)


# ── 집 본체 ───────────────────────────────────────────
def draw_house(x, y, w, h):
    # 벽
    t.color("#8B4513", "#F5DEB3")
    t.pensize(2)
    goto(x, y)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.end_fill()

    # 지붕
    roof_h = w * 0.55
    t.color("#C0392B", "#C0392B")
    t.begin_fill()
    goto(x - 15, y + h)
    goto(x + w / 2, y + h + roof_h)
    goto(x + w + 15, y + h)
    goto(x - 15, y + h)
    t.end_fill()

    # 굴뚝
    t.color("#8B4513", "#A0522D")
    chimney_x = x + w * 0.72
    chimney_y = y + h + roof_h * 0.45
    t.begin_fill()
    goto(chimney_x, chimney_y)
    goto(chimney_x + 28, chimney_y)
    goto(chimney_x + 28, chimney_y + 55)
    goto(chimney_x, chimney_y + 55)
    goto(chimney_x, chimney_y)
    t.end_fill()

    # 문
    door_x = x + w / 2 - 20
    door_y = y
    t.color("#5D4037", "#795548")
    t.begin_fill()
    goto(door_x, door_y)
    goto(door_x + 40, door_y)
    goto(door_x + 40, door_y + 65)
    goto(door_x, door_y + 65)
    goto(door_x, door_y)
    t.end_fill()
    # 문 손잡이
    t.color("#FFD700")
    goto(door_x + 32, door_y + 32)
    t.dot(6)

    # 창문 (좌)
    draw_window(x + 20, y + h * 0.4)
    # 창문 (우)
    draw_window(x + w - 75, y + h * 0.4)


def draw_window(wx, wy):
    ww, wh = 55, 50
    t.color("#5D4037", "#AED6F1")
    t.begin_fill()
    goto(wx, wy)
    for _ in range(2):
        goto(wx + ww, wy)
        goto(wx + ww, wy + wh)
        goto(wx, wy + wh)
        goto(wx, wy)
    t.end_fill()
    # 창틀 십자
    t.color("#5D4037")
    t.pensize(2)
    goto(wx + ww / 2, wy)
    goto(wx + ww / 2, wy + wh)
    goto(wx, wy + wh / 2)
    goto(wx + ww, wy + wh / 2)
    t.pensize(2)


# ── 꽃 ────────────────────────────────────────────────
def draw_flower(fx, fy, color):
    # 줄기
    t.color("#2E7D32")
    t.pensize(2)
    goto(fx, fy)
    t.goto(fx, fy + 25)

    # 꽃잎
    t.pensize(1)
    goto(fx + 5, fy)
    for angle in range(0, 360, 60):
        rad = math.radians(angle)
        px = fx + 10 * math.cos(rad)
        py = (fy + 25) + 10 * math.sin(rad)
        goto(px, py)
        t.fillcolor(color)
        t.begin_fill()
        t.circle(8)
        t.end_fill()

    # 꽃 중심
    goto(fx, fy + 25)
    t.fillcolor("#FFD700")
    t.begin_fill()
    t.circle(7)
    t.end_fill()
    t.setheading(0)
    t.pensize(2)


# ── 나무 ──────────────────────────────────────────────
def draw_tree(tx, ty):
    # 기둥
    t.color("#5D4037", "#795548")
    t.begin_fill()
    goto(tx - 10, ty)
    goto(tx + 10, ty)
    goto(tx + 10, ty + 70)
    goto(tx - 10, ty + 70)
    goto(tx - 10, ty)
    t.end_fill()

    # 잎 (삼각형 3단)
    for i, (yoff, size) in enumerate([(60, 55), (95, 48), (125, 38)]):
        t.color("#2E7D32", "#388E3C")
        t.begin_fill()
        goto(tx, ty + yoff + size)
        goto(tx - size, ty + yoff)
        goto(tx + size, ty + yoff)
        goto(tx, ty + yoff + size)
        t.end_fill()


# ── 구름 ──────────────────────────────────────────────
def draw_cloud(cx, cy):
    t.color("skyblue", "skyblue")
    for dx, dy, r in [(-30, 0, 22), (0, 8, 28), (30, 0, 22), (10, -10, 18)]:
        goto(cx + dx, cy + dy)
        t.begin_fill()
        t.circle(r)
        t.end_fill()


# ── 그리기 순서 ───────────────────────────────────────
draw_sun(200, 190, 40)
draw_cloud(-100, 200)
draw_cloud(100, 220)
draw_grass()
draw_house(-200, -150, 260, 160)
draw_tree(200, -150)

flowers = [
    (120, -150, "#FF9800"),
    (150, -150, "#F44336"),
]
for fx, fy, fc in flowers:
    draw_flower(fx, fy, fc)
    
goto(1000, 1000)
