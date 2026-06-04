#!/usr/bin/env python3
"""
Простой калькулятор с поддержкой основных операций
"""

def add(a, b):
    """Сложение"""
    return a + b

def subtract(a, b):
    """Вычитание"""
    return a - b

def multiply(a, b):
    """Умножение"""
    return a * b

def divide(a, b):
    """Деление"""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

def power(a, b):
    """Возведение в степень"""
    return a ** b

def main():
    print("=" * 40)
    print("Калькулятор")
    print("=" * 40)
    print("\nДоступные операции:")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Возведение в степень (^)")
    print("6. Выход")
    
    while True:
        print("\n" + "-" * 40)
        choice = input("Выберите операцию (1-6): ").strip()
        
        if choice == '6':
            print("До свидания!")
            break
        
        if choice not in ['1', '2', '3', '4', '5']:
            print("Ошибка: неверный выбор")
            continue
        
        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
            
            if choice == '1':
                result = add(a, b)
                operation = "+"
            elif choice == '2':
                result = subtract(a, b)
                operation = "-"
            elif choice == '3':
                result = multiply(a, b)
                operation = "*"
            elif choice == '4':
                result = divide(a, b)
                operation = "/"
            elif choice == '5':
                result = power(a, b)
                operation = "^"
            
            print(f"\nРезультат: {a} {operation} {b} = {result}")
            
        except ValueError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    main()
