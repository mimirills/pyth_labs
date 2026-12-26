from math import sqrt
import turtle as tr


def function(x):
    # моя функция из второго задания (ЛР2, вариант 12)
    # разбила на 4 участка, как было в условии
    if x < -3:
        return 2.0          # при x < -3 функция постоянна
    elif x < 0:             # -3 <= x < 0
        return -x / 3       # прямая, убывает от 1 до 0
    elif x < 3:             # 0 <= x < 3
        return -2.0         # снова константа
    else:                   # x >= 3
        return x - 4        # прямая, растёт


def plot_axis(min_value, max_value, ax="X"):
    # рисую ось: поднимаю перо, иду в начало, опускаю, веду в конец
    tr.up()
    if ax == "X":
        begin = (min_value, 0)
        end = (max_value, 0)
    else:
        begin = (0, min_value)
        end = (0, max_value)
    tr.goto(begin)
    tr.down()
    tr.goto(end)


def plot_mark(min_value, max_value, ax="X"):
    # деления на оси: короткий штрих + подпись числа под/рядом с осью
    tr.up()
    for t in range(min_value, max_value):
        if ax == "X":
            point_begin = (t, 0)
            point_end = (t, 0.2)
            point_width = (t, -0.5)
        else:
            point_begin = (0, t)
            point_end = (0.2, t)
            point_width = (-0.5, t)
        tr.goto(point_begin)
        tr.down()
        tr.goto(point_end)
        tr.up()
        tr.goto(point_width)
        tr.write(str(t))


def plot_arrow(max_value, ax="X"):
    # стрелку сделала через многоугольник (как в методичке),
    # потом зарегистрировала его как форму черепашки и поставила штамп
    triangle = [(0.1, -0.1), (0, 0.3), (-0.1, -0.1)]
    tr.up()
    tr.goto(0, 0)
    tr.begin_poly()
    for couple in triangle:
        tr.goto(couple)
    tr.end_poly()
    arrow = tr.get_poly()
    tr.register_shape("myArrow", arrow)
    tr.resizemode("myArrow")
    tr.shapesize(1, 2, 1)
    if ax == "X":
        tr.tiltangle(0)
        tr.goto(max_value + 0.2, 0)
        point_width = (int(max_value), -1.0)
    else:
        tr.tiltangle(90)
        tr.goto(0, max_value + 0.2)
        point_width = (0.2, int(max_value))
    tr.stamp()
    tr.goto(point_width)
    tr.write(ax, font=("Arial", 14, "bold"))


def plot_function(min_value, max_value, n_max=1000):
    # саму функцию рисую зелёным, потолще
    tr.color("green")
    tr.width(3)
    dx = (max_value - min_value) / n_max
    x = min_value
    y = function(x)
    tr.goto(x, y)
    tr.down()
    while x <= max_value:
        x = x + dx
        y = function(x)
        tr.goto(x, y)
        tr.down()


if __name__ == "__main__":
    # границы взяла с запасом, чтобы график не прилипал к краям
    aX = (-8, 8)
    aY = (-5, 5)

    # размер окна подбирала так, чтобы не было искажений:
    # Dy = Dx / (ширина/высота) — формула из методички
    Dx = 800
    Dy = int(Dx / ((aX[1] - aX[0]) / (aY[1] - aY[0])))
    tr.setup(Dx, Dy)
    tr.reset()

    # мировая система координат = мои границы графика
    tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])

    tr.title("lab_work_7_1_variant12")
    tr.width(2)
    tr.color("blue", "blue")
    tr.ht()               # черепашку прячу, чтобы не мешала
    tr.tracer(0, 0)       # отключаю анимацию, иначе рисует очень долго

    plot_axis(aX[0], aX[1], "X")
    plot_mark(aX[0], aX[1], "X")
    plot_arrow(aX[1], "X")

    plot_axis(aY[0], aY[1], "Y")
    plot_mark(aY[0], aY[1], "Y")
    plot_arrow(aY[1], "Y")

    plot_function(aX[0], aX[1], 1000)

    tr.mainloop()