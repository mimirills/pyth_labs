# Лабораторная работа №7, задание 2
# Вариант 12
# Метод Монте-Карло: генерирую точки в квадрате и считаю площадь
# заштрихованной области (четверть круга во II четверти) из ЛР №2

import turtle
from random import uniform
from math import pi


def inside(x, y, R):
    # условие попадания из моего второго задания (zad2_2.py):
    # x <= 0, y >= 0 и точка внутри круга радиуса R
    return (x <= 0) and (y >= 0) and (x * x + y * y <= R * R)


def plot_axis(min_value, max_value, ax="X"):
    # та же функция рисования оси, что и в первом задании
    turtle.up()
    if ax == "X":
        begin = (min_value, 0)
        end = (max_value, 0)
    else:
        begin = (0, min_value)
        end = (0, max_value)
    turtle.goto(begin)
    turtle.down()
    turtle.goto(end)


def plot_mark(min_value, max_value, ax="X"):
    # деления и подписи
    turtle.up()
    for t in range(min_value, max_value):
        if ax == "X":
            point_begin = (t, 0)
            point_end = (t, 0.2)
            point_width = (t, -0.5)
        else:
            point_begin = (0, t)
            point_end = (0.2, t)
            point_width = (-0.5, t)
        turtle.goto(point_begin)
        turtle.down()
        turtle.goto(point_end)
        turtle.up()
        turtle.goto(point_width)
        turtle.write(str(t))


def plot_arrow(max_value, ax="X"):
    # стрелки на осях
    triangle = [(0.1, -0.1), (0, 0.3), (-0.1, -0.1)]
    turtle.up()
    turtle.goto(0, 0)
    turtle.begin_poly()
    for couple in triangle:
        turtle.goto(couple)
    turtle.end_poly()
    arrow = turtle.get_poly()
    turtle.register_shape("myArrow", arrow)
    turtle.resizemode("myArrow")
    turtle.shapesize(1, 2, 1)
    if ax == "X":
        turtle.tiltangle(0)
        turtle.goto(max_value + 0.2, 0)
        point_width = (int(max_value), -1.0)
    else:
        turtle.tiltangle(90)
        turtle.goto(0, max_value + 0.2)
        point_width = (0.2, int(max_value))
    turtle.stamp()
    turtle.goto(point_width)
    turtle.write(ax, font=("Arial", 14, "bold"))


if __name__ == "__main__":
    R = float(input("Введите R: "))

    # квадрат, в котором генерирую точки: [-R, 0] по X и [0, R] по Y
    # именно он описывает мою заштрихованную область
    aX = [-R, 0]
    aY = [0, R]

    # размер окна и мировая система координат
    Dx = 800
    Dy = int(Dx / ((aX[1] - aX[0]) / (aY[1] - aY[0])))
    turtle.setup(Dx, Dy, 200, 200)
    turtle.reset()
    Nmax = 10000                     # до 10000 испытаний, как в задании
    turtle.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])
    turtle.title("Lab 7 task 2 — variant 12")
    turtle.width(3)
    turtle.color("blue")
    turtle.tracer(0, 0)
    turtle.ht()

    # сначала рисую рамку квадрата
    turtle.up()
    turtle.goto(aX[0], aY[0]); turtle.down()
    turtle.goto(aX[1], aY[0]); turtle.goto(aX[1], aY[1])
    turtle.goto(aX[0], aY[1]); turtle.goto(aX[0], aY[0])
    turtle.up()

    # генерирую точки и сразу рисую: зелёные — попали, голубые — нет
    mfun = 0
    for n in range(Nmax):
        x = uniform(aX[0], aX[1])
        y = uniform(aY[0], aY[1])
        turtle.goto(x, y)
        if inside(x, y, R):
            turtle.dot(4, "green")
            mfun += 1
        else:
            turtle.dot(4, "cyan")

    # считаю площадь: доля попавших * площадь квадрата
    S_rect = (aX[1] - aX[0]) * (aY[1] - aY[0])   # = R^2
    S_mc = S_rect * mfun / Nmax
    # реальная площадь четверти круга
    S_real = pi * R * R / 4

    print(f"R = {R}")
    print(f"Точек внутри: {mfun} из {Nmax}")
    print(f"Оценка площади (Монте-Карло): {S_mc:.4f}")
    print(f"Реальная площадь (πR²/4):     {S_real:.4f}")
    print(f"Отклонение: {100.0 * abs(S_mc - S_real) / S_real:.2f}%")

    # оси
    plot_axis(aX[0], aX[1], "X")
    plot_mark(aX[0], aX[1], "X")
    plot_arrow(aX[1], "X")

    plot_axis(aY[0], aY[1], "Y")
    plot_mark(aY[0], aY[1], "Y")
    plot_arrow(aY[1], "Y")

    turtle.mainloop()