from tkinter import Tk, Canvas
from math import cos, sin, pi

# Именованная константа — количество секторов.
# По таблице поставщиков 5 (Compaq, IBM, Packard Bell NEC, Apple, HP).
# «Другие» не беру — в таблице для них доля не указана.
N_SECTORS = 5

# Цвета секторов (по кругу)
COLORS = ["#e6194b", "#3cb44b", "#ffe119", "#4363d8", "#f58231",
          "#911eb4", "#46f0f0", "#f032e6", "#bcf60c", "#fabebe"]

# Геометрия диаграммы: центр и радиус
CENTER_X = 400
CENTER_Y = 350
RADIUS = 200


def read_data(filename="data.txt"):
    """Читает заголовок и строки 'Поставщик;Доля' из файла."""
    with open(filename, encoding="utf-8") as f:
        # убираю пустые строки и пробелы по краям
        lines = [line.strip() for line in f if line.strip()]

    title = lines[0]                 # первая строка — заголовок
    names, percents = [], []

    for line in lines[1:]:
        name, value = line.split(";")            # делю по точке с запятой
        names.append(name.strip())
        # запятую в числе заменяю на точку, чтобы float() понял
        percents.append(float(value.strip().replace(",", ".")))

    return title, names, percents


def draw_pie(cv, cx, cy, radius, n, percents, names, title):
    """
    Процедура построения секторной диаграммы.

    Параметры:
        cv       — полотно Canvas, на котором рисуем
        cx, cy   — координаты центра диаграммы
        radius   — радиус диаграммы
        n        — количество секторов
        percents — массив процентов (доли)
        names    — массив наименований секторов
        title    — заголовок диаграммы
    """
    # Заголовок диаграммы сверху по центру
    cv.create_text(cx, 30, text=title, font=("Arial", 16, "bold"))

    # Сумма процентов. В таблице сумма 94.8 (без «Другие»),
    # поэтому нормирую на неё, чтобы круг получился полным.
    total = sum(percents[:n])
    start = 90.0        # начинаю с верхней точки (против часовой стрелки)

    for i in range(n):
        # сколько градусов займёт i-й сектор
        extent = 360.0 * percents[i] / total
        color = COLORS[i % len(COLORS)]

        # Рисую сектор: create_arc принимает координаты
        # описанного квадрата, start — начало дуги, extent — длину.
        cv.create_arc(cx - radius, cy - radius, cx + radius, cy + radius,
                      start=start, extent=extent,
                      fill=color, outline="black", width=2)

        # Подпись сектора — в середине дуги.
        # Угол в радианы, cos/sin, Y в экране направлен вниз — поэтому минус.
        mid_angle = (start + extent / 2.0) * pi / 180.0
        lx = cx + (radius * 0.65) * cos(mid_angle)
        ly = cy - (radius * 0.65) * sin(mid_angle)
        cv.create_text(lx, ly,
                       text=f"{names[i]}\n{percents[i]:.1f}%",
                       font=("Arial", 10, "bold"))

        start += extent     # следующий сектор — с конца предыдущего


def main():
    """Чтение данных, создание окна, вызов процедуры построения."""
    try:
        title, names, percents = read_data("data.txt")
    except FileNotFoundError:
        print("Файл data.txt не найден.")
        return
    except ValueError as e:
        print("Ошибка в данных:", e)
        return

    # если в файле секторов меньше, чем задано константой — предупреждаю
    if len(percents) < N_SECTORS:
        print(f"В файле {len(percents)} секторов, а нужно {N_SECTORS}.")
        return

    root = Tk()
    root.title("Секторная диаграмма — вариант 12")

    cv = Canvas(root, width=CENTER_X * 2, height=CENTER_Y * 2, bg="white")
    cv.pack()

    # Вызываю процедуру построения с параметрами, как требует задание
    draw_pie(cv, CENTER_X, CENTER_Y, RADIUS,
             N_SECTORS, percents, names, title)

    root.mainloop()


if __name__ == "__main__":
    main()
