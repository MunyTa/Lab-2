def reverse_string():
    text = input("Введите строку: ")
    print(f"Перевернутая строка: {text[::-1]}")

def main():
    while True:
        reverse_string()
if __name__ == "__main__":
  main()