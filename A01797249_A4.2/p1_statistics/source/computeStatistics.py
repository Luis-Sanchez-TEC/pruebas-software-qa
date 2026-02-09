"""
Módulo para calcular estadísticas descriptivas.
"""

import sys
import time


def calculate_mean(numbers):
    """Calcula la media aritmética."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    """Calcula la mediana de la lista de datos."""
    if not numbers:
        return 0
    sorted_nums = sorted(numbers)
    n_val = len(sorted_nums)
    mid = n_val // 2
    if n_val % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def calculate_mode(numbers):
    """Calcula la moda. Retorna #N/A si ningún valor se repite (estilo Excel)."""
    if not numbers:
        return "#N/A"
    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1

    max_count = max(counts.values())

    # Si la frecuencia máxima es 1, no hay moda real en Excel
    if max_count == 1:
        return "#N/A"

    # Retornamos el primer valor que alcanzó la frecuencia máxima
    modes = [num for num, count in counts.items() if count == max_count]
    return modes[0]


def calculate_variance_sample(numbers, mean):
    """Calcula la Varianza Muestral (N-1) para coincidir con Errata."""
    if len(numbers) < 2:
        return 0
    sum_sq_diff = sum((x - mean) ** 2 for x in numbers)
    return sum_sq_diff / (len(numbers) - 1)


def main():
    """Función principal."""
    start_time = time.time()
    if len(sys.argv) < 2:
        print("Usage: python computeStatistics.py fileWithData.txt")
        return

    us_file_path = sys.argv[1]
    s_numbers = []

    try:
        with open(us_file_path, 'r', encoding='utf-8') as file:
            for line in file:
                try:
                    s_numbers.append(float(line.strip()))
                except ValueError:
                    # Req 3: Manejo de datos inválidos
                    print(f"Error: Invalid data ignored -> {line.strip()}")
    except FileNotFoundError:
        print(f"Error: File {us_file_path} not found.")
        return

    # Cálculos alineados con Errata
    val_count = len(s_numbers)
    val_mean = calculate_mean(s_numbers)
    val_median = calculate_median(s_numbers)
    val_mode = calculate_mode(s_numbers)
    val_var = calculate_variance_sample(s_numbers, val_mean)
    val_sd = (sum((x - val_mean) ** 2 for x in s_numbers) / val_count) ** 0.5

    elapsed_time = time.time() - start_time

    tc_name = us_file_path.split('/')[-1].split('.')[0]

    results = (
        f"TC: {tc_name}\n"
        f"COUNT: {val_count}\n"
        f"MEAN: {val_mean:.2f}\n"
        f"MEDIAN: {val_median:.2f}\n"
        f"MODE: {val_mode}\n"
        f"SD: {val_sd:.7f}\n"
        f"VARIANCE: {val_var:.5f}\n"
        f"EXECUTION TIME: {elapsed_time:.6f}s\n"
    )

    print(results)

    # Req 2: Guardar en StatisticsResults.txt
    with open("StatisticsResults.txt", "w", encoding='utf-8') as f_out:
        f_out.write(results)


if __name__ == "__main__":
    main()
