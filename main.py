def input_size():
    while True:
        try:
            rows = int(input("Введите количество строк: "))
            cols = int(input("Введите количество столбцов: "))
            if rows <= 0 or cols <= 0:
                print("Размеры должны быть больше нуля")
                continue
            return rows, cols
        except ValueError:
            print("Введите целые числа")


def create_matrix(rows, cols):
    import random

    while True:
        print("1. Ручное заполнение")
        print("2. Автоматическое заполнение")
        print("3. Назад")
        choice = input("Выберите пункт: ")

        if choice == "1":
            matrix = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    while True:
                        try:
                            value = int(input(f"Элемент [{i}][{j}]: "))
                            row.append(value)
                            break
                        except ValueError:
                            print("Введите целое число")
                matrix.append(row)
            return matrix

        elif choice == "2":
            return [[random.randint(0, 100) for j in range(cols)] for i in range(rows)]

        elif choice == "3":
            return None

        else:
            print("Неверный пункт меню")


def print_matrix(matrix):
    if matrix is None:
        print("Массив еще не создан")
        return

    print("Текущий массив:")
    for row in matrix:
        for value in row:
            print(f"{value:5}", end="")
        print()


def functions_menu(matrix):
    while True:
        print("a. Сумма элементов с четными индексами")
        print("b. Суммы диагоналей")
        print("c. Суммы строк и столбцов")
        print("d. Обмен строк")
        print("e. Количество отрицательных элементов")
        print("f. Назад")

        choice = input("Выберите пункт: ")

        if choice == "a":
            print(sum(sum(row[::2]) for row in matrix[::2]))

        elif choice == "b":
            n = len(matrix)
            if n == len(matrix[0]):
                print(sum(matrix[i][i] for i in range(n)))
                print(sum(matrix[i][n-1-i] for i in range(n)))
            else:
                print("Массив не квадратный")

        elif choice == "c":
            print("Строки:", [sum(row) for row in matrix])
            print("Столбцы:", [sum(col) for col in zip(*matrix)])

        elif choice == "d":
            a = int(input("Первая строка: "))
            b = int(input("Вторая строка: "))
            if 0 <= a < len(matrix) and 0 <= b < len(matrix):
                matrix[a], matrix[b] = matrix[b], matrix[a]
                print_matrix(matrix)
            else:
                print("Неверный индекс")

        elif choice == "e":
            print(sum(x < 0 for row in matrix for x in row))

        elif choice == "f":
            break


def main():
    rows = 0
    cols = 0
    matrix = None

    while True:
        print("\nГлавное меню")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            rows, cols = input_size()
            matrix = None

        elif choice == "2":
            if rows > 0 and cols > 0:
                result = create_matrix(rows, cols)
                if result is not None:
                    matrix = result
            else:
                print("Сначала задайте размеры")

        elif choice == "3":
            print_matrix(matrix)

        elif choice == "4":
            if matrix is not None:
                functions_menu(matrix)
            else:
                print("Сначала создайте массив")

        elif choice == "5":
            break

        else:
            print("Неверный пункт меню")


if __name__ == "__main__":
    main()
