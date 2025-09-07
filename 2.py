import turtle
import math

def koch_line(t, order, size):
    """
    Рекурсивна функція для малювання лінії Коха
    
    Args:
        t: об'єкт turtle
        order: рівень рекурсії (глибина фракталу)
        size: довжина базової лінії
    """
    if order == 0:
        # Базовий випадок - пряма лінія
        t.forward(size)
    else:
        # Рекурсивний випадок - ділимо лінію на 4 частини
        size /= 3.0
        koch_line(t, order-1, size)    # Перша третина
        t.left(60)                     # Поворот на 60° вліво
        koch_line(t, order-1, size)    # Друга третина (піднімається)
        t.right(120)                   # Поворот на 120° вправо
        koch_line(t, order-1, size)    # Третя третина (опускається)
        t.left(60)                     # Поворот на 60° вліво
        koch_line(t, order-1, size)    # Четверта третина

def koch_snowflake(order, size=300):
    """
    Малює сніжинку Коха (три лінії Коха, з'єднані в трикутник)
    
    Args:
        order: рівень рекурсії
        size: розмір сніжинки
    """
    # Налаштування turtle
    screen = turtle.Screen()
    screen.setup(800, 800)
    screen.bgcolor("black")
    screen.title(f"Сніжинка Коха - Рівень {order}")
    
    # Створення turtle
    t = turtle.Turtle()
    t.speed(0)  # Найшвидша швидкість
    t.color("cyan")
    t.pensize(1)
    
    # Позиціонування в центрі
    t.penup()
    t.goto(-size/2, size/(2*math.sqrt(3)))
    t.pendown()
    
    # Малювання трьох сторін сніжинки
    for i in range(3):
        koch_line(t, order, size)
        t.right(120)  # Поворот для наступної сторони трикутника
    
    t.hideturtle()
    
    # Інформація на екрані
    t.penup()
    t.goto(-390, 350)
    t.color("white")
    t.write(f"Сніжинка Коха - Рівень рекурсії: {order}", 
            font=("Arial", 14, "bold"))
    t.goto(-390, 320)
    t.write(f"Кількість сегментів: {4**order}", 
            font=("Arial", 12, "normal"))
    
    # Очікування кліку для закриття
    screen.exitonclick()

def main():
    """
    Головна функція програми
    """
    print("=" * 50)
    print("ГЕНЕРАТОР ФРАКТАЛУ 'СНІЖИНКА КОХА'")
    print("=" * 50)
    print("\nОпис фракталу:")
    print("Сніжинка Коха - це фрактал, що складається з трьох ліній Коха,")
    print("з'єднаних у форму рівностороннього трикутника.")
    print("\nЗ кожним рівнем рекурсії:")
    print("- Кожен сегмент ділиться на 4 частини")
    print("- Кількість сегментів зростає в 4 рази")
    print("- Деталізація фракталу збільшується")
    
    while True:
        try:
            print("\n" + "-" * 30)
            level = int(input("Введіть рівень рекурсії (0-6, рекомендовано 0-4): "))
            
            if level < 0:
                print("Рівень рекурсії не може бути від'ємним!")
                continue
            elif level > 6:
                print("Увага! Високі рівні (>6) можуть працювати повільно.")
                confirm = input("Продовжити? (y/n): ").lower()
                if confirm != 'y':
                    continue
            
            print(f"\nМалюємо сніжинку Коха з рівнем рекурсії {level}...")
            print("Клікніть на вікно, щоб закрити його після перегляду.")
            
            # Створення та відображення фракталу
            koch_snowflake(level)
            
            # Запит на продовження
            again = input("\nБажаєте створити іншу сніжинку? (y/n): ").lower()
            if again != 'y':
                print("Дякуємо за використання програми!")
                break
                
        except ValueError:
            print("Помилка! Введіть ціле число.")
        except KeyboardInterrupt:
            print("\nПрограма перервана користувачем.")
            break
        except Exception as e:
            print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    main()