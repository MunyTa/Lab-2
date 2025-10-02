import math


def get_integer_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: пожалуйста, введите целое число.")


def calculate():
    a = get_integer_input("Введите первое число: ")
    b = get_integer_input("Введите второе число: ")

    gcd_result = math.gcd(a, b)
    print(f"НОД чисел {a} и {b} равен: {gcd_result}")


def main():
    while True:
        calculate()


if __name__ == "__main__":
    main()