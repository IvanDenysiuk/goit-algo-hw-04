import timeit
import random
import numpy as np
import matplotlib.pyplot as plt
import copy

# Реалізація алгоритму сортування вставками
def insertion_sort(arr):
    """
    Сортування вставками - O(n²) в гіршому випадку, O(n) в кращому
    """
    arr = arr.copy()  # Не змінюємо оригінальний масив
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Реалізація алгоритму сортування злиттям
def merge_sort(arr):
    """
    Сортування злиттям - O(n log n) у всіх випадках
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    """Допоміжна функція для злиття двох відсортованих масивів"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Функція для вимірювання часу виконання
def measure_time(sort_func, data, number=1):
    """Вимірює час виконання функції сортування"""
    return timeit.timeit(lambda: sort_func(data), number=number)

# Генератори різних типів даних
def generate_datasets(size):
    """Генерує різні типи наборів даних для тестування"""
    datasets = {}
    
    # Випадковий масив
    datasets['random'] = [random.randint(1, size) for _ in range(size)]
    
    # Відсортований масив (кращий випадок для insertion sort)
    datasets['sorted'] = list(range(size))
    
    # Зворотно відсортований масив (гірший випадок для insertion sort)
    datasets['reverse'] = list(range(size, 0, -1))
    
    # Частково відсортований масив
    partially_sorted = list(range(size))
    for _ in range(size // 10):  # Переставляємо 10% елементів
        i, j = random.randint(0, size-1), random.randint(0, size-1)
        partially_sorted[i], partially_sorted[j] = partially_sorted[j], partially_sorted[i]
    datasets['partially_sorted'] = partially_sorted
    
    # Масив з багатьма повторюваними елементами
    datasets['many_duplicates'] = [random.randint(1, size//10) for _ in range(size)]
    
    return datasets

# Функція для проведення тестування
def run_performance_test():
    """Проводить тестування продуктивності алгоритмів"""
    sizes = [100, 500, 1000, 2000, 5000]  # Різні розміри масивів
    algorithms = {
        'Insertion Sort': insertion_sort,
        'Merge Sort': merge_sort,
        'Timsort (sorted)': lambda arr: sorted(arr)
    }
    
    results = {name: {dataset_type: [] for dataset_type in ['random', 'sorted', 'reverse', 'partially_sorted', 'many_duplicates']} 
               for name in algorithms.keys()}
    
    print("Початок тестування алгоритмів сортування...")
    print("=" * 60)
    
    for size in sizes:
        print(f"\nТестування для розміру масиву: {size}")
        datasets = generate_datasets(size)
        
        for dataset_name, dataset in datasets.items():
            print(f"\n  Тип даних: {dataset_name}")
            
            for alg_name, alg_func in algorithms.items():
                # Для великих масивів пропускаємо insertion sort через його повільність
                if size > 2000 and alg_name == 'Insertion Sort' and dataset_name in ['random', 'reverse']:
                    results[alg_name][dataset_name].append(float('inf'))
                    print(f"    {alg_name}: Пропущено (занадто повільно)")
                    continue
                
                try:
                    # Використовуємо менше повторів для великих масивів
                    repeats = 10 if size <= 1000 else 3
                    time_taken = measure_time(alg_func, dataset, repeats) / repeats
                    results[alg_name][dataset_name].append(time_taken)
                    print(f"    {alg_name}: {time_taken:.6f} сек")
                except Exception as e:
                    results[alg_name][dataset_name].append(float('inf'))
                    print(f"    {alg_name}: Помилка - {e}")
    
    return results, sizes

# Функція для створення графіків
def create_visualizations(results, sizes):
    """Створює графіки для візуалізації результатів"""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()
    
    dataset_types = ['random', 'sorted', 'reverse', 'partially_sorted', 'many_duplicates']
    colors = {'Insertion Sort': 'red', 'Merge Sort': 'blue', 'Timsort (sorted)': 'green'}
    
    for idx, dataset_type in enumerate(dataset_types):
        ax = axes[idx]
        
        for alg_name in results.keys():
            times = results[alg_name][dataset_type]
            # Фільтруємо безкінечні значення для візуалізації
            filtered_sizes = []
            filtered_times = []
            for i, time in enumerate(times):
                if time != float('inf'):
                    filtered_sizes.append(sizes[i])
                    filtered_times.append(time)
            
            if filtered_times:
                ax.plot(filtered_sizes, filtered_times, 
                       marker='o', label=alg_name, color=colors[alg_name])
        
        ax.set_title(f'Тип даних: {dataset_type}')
        ax.set_xlabel('Розмір масиву')
        ax.set_ylabel('Час виконання (сек)')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_yscale('log')  # Логарифмічна шкала для кращої візуалізації
    
    # Приховуємо останній підграфік
    axes[5].set_visible(False)
    
    plt.tight_layout()
    plt.suptitle('Порівняння алгоритмів сортування', fontsize=16, y=1.02)
    plt.show()

# Функція для аналізу теоретичної складності
def theoretical_complexity_analysis():
    """Аналізує теоретичну складність алгоритмів"""
    print("\n" + "="*60)
    print("ТЕОРЕТИЧНИЙ АНАЛІЗ СКЛАДНОСТІ АЛГОРИТМІВ")
    print("="*60)
    
    print("\n1. СОРТУВАННЯ ВСТАВКАМИ (Insertion Sort):")
    print("   • Кращий випадок: O(n) - коли масив вже відсортований")
    print("   • Середній випадок: O(n²)")
    print("   • Гірший випадок: O(n²) - коли масив відсортований у зворотному порядку")
    print("   • Просторова складність: O(1) - сортування на місці")
    print("   • Стабільний алгоритм")
    
    print("\n2. СОРТУВАННЯ ЗЛИТТЯМ (Merge Sort):")
    print("   • Кращий випадок: O(n log n)")
    print("   • Середній випадок: O(n log n)")
    print("   • Гірший випадок: O(n log n)")
    print("   • Просторова складність: O(n) - потребує додаткової пам'яті")
    print("   • Стабільний алгоритм")
    
    print("\n3. TIMSORT (Гібридний алгоритм Python):")
    print("   • Кращий випадок: O(n) - для частково відсортованих даних")
    print("   • Середній випадок: O(n log n)")
    print("   • Гірший випадок: O(n log n)")
    print("   • Просторова складність: O(n)")
    print("   • Стабільний алгоритм")
    print("   • Адаптивний - використовує особливості даних")

# Функція для детального аналізу результатів
def analyze_results(results, sizes):
    """Проводить детальний аналіз результатів"""
    print("\n" + "="*60)
    print("ДЕТАЛЬНИЙ АНАЛІЗ РЕЗУЛЬТАТІВ")
    print("="*60)
    
    dataset_types = ['random', 'sorted', 'reverse', 'partially_sorted', 'many_duplicates']
    
    for dataset_type in dataset_types:
        print(f"\n--- Тип даних: {dataset_type.upper()} ---")
        
        # Знаходимо найкращий алгоритм для кожного розміру
        for i, size in enumerate(sizes):
            print(f"\nРозмір {size}:")
            times = {}
            for alg_name in results.keys():
                if i < len(results[alg_name][dataset_type]) and results[alg_name][dataset_type][i] != float('inf'):
                    times[alg_name] = results[alg_name][dataset_type][i]
            
            if times:
                best_alg = min(times, key=times.get)
                print(f"  Найшвидший: {best_alg} ({times[best_alg]:.6f} сек)")
                
                # Порівняння з іншими алгоритмами
                for alg_name, time in times.items():
                    if alg_name != best_alg:
                        speedup = time / times[best_alg]
                        print(f"  {alg_name}: {speedup:.2f}x повільніше")

# Основна функція для демонстрації переваг Timsort
def demonstrate_timsort_advantages():
    """Демонструє переваги Timsort"""
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦІЯ ПЕРЕВАГ TIMSORT")
    print("="*60)
    
    test_cases = {
        "Вже відсортований": list(range(10000)),
        "Зворотно відсортований": list(range(10000, 0, -1)),
        "Частково відсортований": list(range(5000)) + list(range(5000, 10000)),
        "Випадковий": [random.randint(1, 10000) for _ in range(10000)]
    }
    
    algorithms = {
        'Merge Sort': merge_sort,
        'Timsort': lambda arr: sorted(arr)
    }
    
    print("\nПорівняння Merge Sort та Timsort на різних типах даних:")
    print("-" * 60)
    
    for case_name, data in test_cases.items():
        print(f"\n{case_name} (10,000 елементів):")
        
        for alg_name, alg_func in algorithms.items():
            time_taken = measure_time(alg_func, data, 3) / 3
            print(f"  {alg_name}: {time_taken:.6f} сек")
        
        # Розрахунок прискорення
        merge_time = measure_time(merge_sort, data, 3) / 3
        timsort_time = measure_time(lambda arr: sorted(arr), data, 3) / 3
        speedup = merge_time / timsort_time
        print(f"  Timsort швидше в {speedup:.2f} разів")

# Основна функція програми
def main():
    """Головна функція програми"""
    print("ПОРІВНЯЛЬНИЙ АНАЛІЗ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 60)
    print("Аналіз включає:")
    print("• Insertion Sort - O(n²)")
    print("• Merge Sort - O(n log n)")
    print("• Timsort (вбудований в Python) - гібридний алгоритм")
    
    # Теоретичний аналіз
    theoretical_complexity_analysis()
    
    # Запуск тестування продуктивності
    results, sizes = run_performance_test()
    
    # Аналіз результатів
    analyze_results(results, sizes)
    
    # Створення візуалізації
    create_visualizations(results, sizes)
    
    # Демонстрація переваг Timsort
    demonstrate_timsort_advantages()
    
    # Висновки
    print("\n" + "="*60)
    print("ВИСНОВКИ")
    print("="*60)
    print("""
1. ЕМПІРИЧНЕ ПІДТВЕРДЖЕННЯ ТЕОРЕТИЧНОЇ СКЛАДНОСТІ:
   • Insertion Sort демонструє квадратичну складність O(n²)
   • Merge Sort показує стабільну логарифмічну складність O(n log n)
   • Timsort демонструє адаптивну поведінку з оптимальною продуктивністю

2. ПЕРЕВАГИ TIMSORT:
   • Адаптивність: використовує особливості вхідних даних
   • Для відсортованих даних: близько до O(n)
   • Для випадкових даних: O(n log n) з низькими константами
   • Стабільність: зберігає відносний порядок рівних елементів
   • Оптимізації: використання run detection, galloping mode

3. ПРАКТИЧНІ РЕКОМЕНДАЦІЇ:
   • Для невеликих масивів (< 50): Insertion Sort може бути швидшим
   • Для середніх та великих масивів: Timsort значно ефективніший
   • Python's sorted() та list.sort() використовують Timsort - 
     це пояснює їх винятковую продуктивність

4. ЧОМУ ПРОГРАМІСТИ ВИКОРИСТОВУЮТЬ ВБУДОВАНІ АЛГОРИТМИ:
   • Timsort оптимізований для реальних даних
   • Менше помилок у реалізації
   • Краща продуктивність завдяки низькорівневим оптимізаціям
   • Підтримка та розвиток командою Python
   • Адаптивність до різних типів даних
    """)

if __name__ == "__main__":
    main()