"""
Módulo para contar la frecuencia de palabras en un archivo.
"""

import sys
import time


def count_words(words_list):
    """Crea un diccionario con la frecuencia de cada palabra."""
    word_counts = {}
    for word in words_list:
        if word:  # Ignoramos entradas vacías
            word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts


def main():
    """Función principal para el conteo de palabras y reporte."""
    start_time = time.time()

    if len(sys.argv) < 2:
        print("Usage: python wordCount.py file.txt")
        return

    us_file_path = sys.argv[1]  # 'us' (unsafe) dato de entrada
    s_words = []  # 's' (safe) datos limpios

    try:
        with open(us_file_path, 'r', encoding='utf-8') as file:
            for line in file:
                # Limpiamos y separamos por espacios
                line_content = line.strip().lower()
                # Eliminamos puntuación básica si es necesario,
                # pero split() resuelve la mayoría de los casos
                words = line_content.split()
                s_words.extend(words)
    except FileNotFoundError:
        print(f"Error: File {us_file_path} not found.")
        return

    # Realizamos el conteo manual
    frequencies = count_words(s_words)

    # Ordenamos los resultados alfabéticamente para el reporte
    sorted_words = sorted(frequencies.items())

    end_time = time.time()
    elapsed_time = end_time - start_time
    tc_name = us_file_path.split('/')[-1].split('.')[0]

    # Construcción del reporte (Req 7)
    output = f"TC: {tc_name}\n"
    output += f"TOTAL WORDS: {len(s_words)}\n"
    output += f"DISTINCT WORDS: {len(frequencies)}\n"
    output += "-" * 30 + "\n"
    output += "WORD\t\tCOUNT\n"
    output += "-" * 30 + "\n"

    for word, count in sorted_words:
        output += f"{word}\t\t{count}\n"

    output += "-" * 30 + "\n"
    output += f"EXECUTION TIME: {elapsed_time:.6f}s\n"

    # Mostrar en pantalla y guardar en archivo (Req 2)
    print(output)
    with open("WordCountResults.txt", "w", encoding='utf-8') as f_out:
        f_out.write(output)


if __name__ == "__main__":
    main()
