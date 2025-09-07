import os
import sys
import shutil
import argparse
from pathlib import Path


def parse_arguments():
    """
    Парсинг аргументів командного рядка
    
    Returns:
        argparse.Namespace: Об'єкт з параметрами командного рядка
    """
    parser = argparse.ArgumentParser(
        description='Рекурсивне копіювання файлів з сортуванням за розширеннями'
    )
    
    parser.add_argument(
        'source',
        help='Шлях до вихідної директорії'
    )
    
    parser.add_argument(
        'destination',
        nargs='?',
        default='dist',
        help='Шлях до директорії призначення (за замовчуванням: dist)'
    )
    
    return parser.parse_args()


def ensure_directory_exists(path):
    """
    Переконується, що директорія існує, створює її якщо потрібно
    
    Args:
        path (Path): Шлях до директорії
    """
    try:
        path.mkdir(parents=True, exist_ok=True)
        print(f"Директорію створено/перевірено: {path}")
    except OSError as e:
        print(f"Помилка створення директорії {path}: {e}")
        raise


def get_file_extension(file_path):
    """
    Отримує розширення файлу (без крапки)
    
    Args:
        file_path (Path): Шлях до файлу
        
    Returns:
        str: Розширення файлу або 'no_extension' якщо розширення немає
    """
    extension = file_path.suffix.lower()
    if extension:
        return extension[1:]  # Видаляємо крапку на початку
    return 'no_extension'


def copy_file_to_destination(file_path, destination_dir):
    """
    Копіює файл до відповідної піддиректорії на основі розширення
    
    Args:
        file_path (Path): Шлях до файлу, який потрібно скопіювати
        destination_dir (Path): Базова директорія призначення
    """
    try:
        # Отримуємо розширення файлу
        extension = get_file_extension(file_path)
        
        # Створюємо піддиректорію для цього типу файлів
        target_subdir = destination_dir / extension
        ensure_directory_exists(target_subdir)
        
        # Формуємо повний шлях до файлу призначення
        destination_file = target_subdir / file_path.name
        
        # Якщо файл з таким іменем вже існує, додаємо номер
        counter = 1
        original_stem = file_path.stem
        original_suffix = file_path.suffix
        
        while destination_file.exists():
            new_name = f"{original_stem}_{counter}{original_suffix}"
            destination_file = target_subdir / new_name
            counter += 1
        
        # Копіюємо файл
        shutil.copy2(file_path, destination_file)
        print(f"Скопійовано: {file_path} → {destination_file}")
        
    except PermissionError as e:
        print(f"Помилка доступу при копіюванні {file_path}: {e}")
    except OSError as e:
        print(f"Помилка копіювання {file_path}: {e}")
    except Exception as e:
        print(f"Несподівана помилка при копіюванні {file_path}: {e}")


def process_directory_recursive(source_path, destination_dir):
    """
    Рекурсивно обробляє директорію та копіює всі файли
    
    Args:
        source_path (Path): Шлях до вихідної директорії
        destination_dir (Path): Директорія призначення
    """
    try:
        print(f"Обробляю директорію: {source_path}")
        
        # Перебираємо всі елементи у директорії
        for item in source_path.iterdir():
            try:
                if item.is_file():
                    # Якщо це файл - копіюємо його
                    copy_file_to_destination(item, destination_dir)
                    
                elif item.is_dir():
                    # Якщо це директорія - викликаємо функцію рекурсивно
                    process_directory_recursive(item, destination_dir)
                    
            except PermissionError as e:
                print(f"Немає доступу до {item}: {e}")
                continue
            except Exception as e:
                print(f"Помилка обробки {item}: {e}")
                continue
                
    except PermissionError as e:
        print(f"Немає доступу до директорії {source_path}: {e}")
    except OSError as e:
        print(f"Помилка читання директорії {source_path}: {e}")
    except Exception as e:
        print(f"Несподівана помилка при обробці {source_path}: {e}")


def print_summary(destination_dir):
    """
    Виводить підсумкову інформацію про скопійовані файли
    
    Args:
        destination_dir (Path): Директорія призначення
    """
    print("\n" + "="*60)
    print("ПІДСУМОК КОПІЮВАННЯ")
    print("="*60)
    
    if not destination_dir.exists():
        print("Директорія призначення не існує.")
        return
    
    total_files = 0
    
    try:
        for subdir in sorted(destination_dir.iterdir()):
            if subdir.is_dir():
                file_count = len([f for f in subdir.iterdir() if f.is_file()])
                total_files += file_count
                print(f"{subdir.name}: {file_count} файл(ів)")
                
        print(f"\n Загалом скопійовано: {total_files} файл(ів)")
        print(f"Розташування: {destination_dir.absolute()}")
        
    except Exception as e:
        print(f"Помилка створення підсумку: {e}")


def main():
    """
    Головна функція програми
    """
    print("ЗАПУСК ПРОГРАМИ КОПІЮВАННЯ ФАЙЛІВ")
    print("="*60)
    
    try:
        # Парсинг аргументів
        args = parse_arguments()
        
        # Перетворюємо шляхи на об'єкти Path
        source_path = Path(args.source)
        destination_path = Path(args.destination)
        
        print(f"Вихідна директорія: {source_path.absolute()}")
        print(f"Директорія призначення: {destination_path.absolute()}")
        
        # Перевіряємо чи існує вихідна директорія
        if not source_path.exists():
            print(f"Помилка: Вихідна директорія не існує: {source_path}")
            sys.exit(1)
            
        if not source_path.is_dir():
            print(f"Помилка: Шлях не є директорією: {source_path}")
            sys.exit(1)
        
        # Створюємо директорію призначення якщо вона не існує
        ensure_directory_exists(destination_path)
        
        print("\n ПОЧАТОК КОПІЮВАННЯ...")
        print("-"*60)
        
        # Запускаємо рекурсивне копіювання
        process_directory_recursive(source_path, destination_path)
        
        # Виводимо підсумок
        print_summary(destination_path)
        
        print("\n ПРОГРАМА ЗАВЕРШЕНА УСПІШНО!")
        
    except KeyboardInterrupt:
        print("\n\n Програма перервана користувачем")
        sys.exit(1)
    except Exception as e:
        print(f"\n Критична помилка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
