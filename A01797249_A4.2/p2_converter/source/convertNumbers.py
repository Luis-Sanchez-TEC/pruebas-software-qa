"""
Módulo para la conversión de bases (Binario y Hexadecimal).
"""

import sys
import time


def to_binary(n_value):
    """Convierte decimal a binario manualmente."""
    if n_value == 0:
        return "0"
    is_negative = n_value < 0
    val = int(abs(n_value))
    binary = ""
    while val > 0:
        binary = str(val % 2) + binary
        val //= 2
    return "-" + binary if is_negative else binary


def to_hexadecimal(n_value):
    """Convierte decimal a hexadecimal manualmente."""
    if n_value == 0:
        return "0"
    is_negative = n_value < 0
    hex_chars = "0123456789ABCDEF"
    hex_res = ""
    val = int(abs(n_value))
    while val > 0:
        hex_res = hex_chars[val % 16] + hex_res
        val //= 16
    return "-" + hex_res if is_negative else hex_res


def main():
    """Función principal para la conversión de números."""
    start_time = time.time()
    if len(sys.argv) < 2:
        print("Usage: python convertNumbers.py file.txt")
        return

    us_file = sys.argv[1]
    s_results = []
    total_count = 0

    try:
        with open(us_file, 'r', encoding='utf-8') as file:
            for line in file:
                total_count += 1
                try:
                    num = float(line.strip())
                    s_results.append((num, to_binary(num), to_hexadecimal(num)))
                except ValueError:
                    print(f"Error: Invalid data ignored -> {line.strip()}")
    except FileNotFoundError:
        print(f"Error: File {us_file} not fou   nd.")
        return

    elapsed = time.time() - start_time
    tc_name = us_file.split('/')[-1].split('.')[0]

    output = f"TC: {tc_name}\nCOUNT: {total_count}\n"
    output += "ITEM\tDECIMAL\tBINARY\tHEXADECIMAL\n"
    for i, res in enumerate(s_results, 1):
        output += f"{i}\t{res[0]}\t{res[1]}\t{res[2]}\n"
    output += f"EXECUTION TIME: {elapsed:.6f}s\n"

    print(output)
    with open("ConvertionResults.txt", "w", encoding='utf-8') as f_out:
        f_out.write(output)


if __name__ == "__main__":
    main()
