"""Работа с двумерными массивами: меню и функции 6, 16, 21, 23, 29."""
import random


def read_int(text, min_value=None):
    """Просит целое число, пока пользователь не введет его верно."""
    while True:
        value_text = input(text).strip()
        try:
            value = int(value_text)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f'Ошибка: число должно быть не меньше {min_value}.')
            continue
        return value


def print_array(arr):
    """Выводит массив построчно."""
    for row in arr:
        print(row)


def print_row_and_column_sums(arr):
    """Функция 6: суммы элементов каждой строки и столбца."""
    print("Суммы строк:")
    for i, row in enumerate(arr):
        print(f"Строка {i + 1}: {sum(row)}")

    print("Суммы столбцов:")
    cols = len(arr[0])
    for j in range(cols):
        col_sum = sum(arr[i][j] for i in range(len(arr)))
        print(f"Столбец {j + 1}: {col_sum}")


def print_rows_with_ten(arr):
    """Функция 16: номера строк, в которых есть элемент 10."""
    result = []
    for i, row in enumerate(arr):
        if 10 in row:
            result.append(i + 1)

    if result:
        print(f"Номера строк с элементом 10: {result}")
    else:
        print("Строк с элементом 10 нет.")


def print_max_column_sum(arr):
    """Функция 21: столбец (столбцы) с наибольшей суммой элементов."""
    cols = len(arr[0])
    sums = []

    # Считаем сумму каждого столбца
    for j in range(cols):
        col_sum = sum(arr[i][j] for i in range(len(arr)))
        sums.append(col_sum)

    max_sum = max(sums)
    # Находим индексы столбцов с максимальной суммой (прибавляем 1 для красоты)
    best_cols = [j + 1 for j, s in enumerate(sums) if s == max_sum]

    print("Суммы всех столбцов:", sums)
    print(f"Максимальная сумма: {max_sum}")
    print(f"Столбец(ы) с максимальной суммой (нумерация с 1): {best_cols}")


def print_main_diagonal(arr):
    """Функция 23: элементы главной диагонали и их сумма."""
    # Находим минимальный размер, если массив не квадратный
    n = min(len(arr), len(arr[0]))
    diagonal = [arr[i][i] for i in range(n)]

    print("Элементы главной диагонали:", diagonal)
    print("Сумма элементов главной диагонали:", sum(diagonal))


def replace_small_elements(arr):
    """Функция 29: замена элементов, меньших суммы первой строки."""
    # Считаем сумму элементов первой строки (индекс 0)
    first_row_sum = sum(arr[0])
    print(f"Сумма элементов первой строки: {first_row_sum}")

    # Строим новый массив, чтобы не испортить исходный
    new_arr = []
    for row in arr:
        new_row = []
        for x in row:
            if x < first_row_sum:
                new_row.append(first_row_sum)
            else:
                new_row.append(x)
        new_arr.append(new_row)

    print('Массив после замены:')
    print_array(new_arr)


def main():
    """Главное меню."""
    arr = None
    rows = None
    cols = None

    while True:
        print("\nГлавное меню:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            rows = read_int("Введите количество строк: ", 1)
            cols = read_int("Введите количество столбцов: ", 1)
            arr = None  # сбрасываем старый массив при смене размера
            print(f"Размер задан: {rows}x{cols}")

        elif choice == "2":
            if not rows or not cols:
                print("Сначала введите размер массива (пункт 1).")
                continue
            print("1. Вручную\n2. Автоматически")
            sub = input("Выберите способ: ")
            if sub == "1":
                arr = []
                for i in range(rows):
                    row = []
                    for j in range(cols):
                        row.append(read_int(f"[{i}][{j}]: "))
                    arr.append(row)
            elif sub == "2":
                arr = [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]
            else:
                print('Ошибка: выберите 1 или 2.')
                continue
            print("Массив создан.")

        elif choice == "3":
            if arr is None:
                print("Массив пуст.")
            else:
                print_array(arr)

        elif choice == "4":
            if arr is None:
                print("Сначала создайте массив (пункт 2).")
                continue

            while True:
                print(
                    "1. Суммы элементов каждой строки и столбца"
                    "\n2. Номера строк, в которых есть элемент 10"
                    "\n3. Столбец (столбцы) с наибольшей суммой элементов"
                    "\n4. Элементы главной диагонали и их сумма"
                    "\n5. Замена элементов, меньших суммы первой строки"
                    "\n6. Назад"
                )
                f = input("Выберите функцию: ")
                if f == "1":
                    print_row_and_column_sums(arr)
                elif f == "2":
                    print_rows_with_ten(arr)
                elif f == "3":
                    print_max_column_sum(arr)
                elif f == "4":
                    print_main_diagonal(arr)
                elif f == "5":
                    replace_small_elements(arr)
                elif f == "6":
                    break
                else:
                    print('Ошибка: выберите пункт от 1 до 6.')

        elif choice == "5":
            print("Выход...")
            break

        else:
            print('Ошибка: выберите пункт от 1 до 5.')


if __name__ == "__main__":
    main()
    