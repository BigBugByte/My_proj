#!/usr/bin/env python3
"""
Скрипт для обработки CSV файлов
Читает данные из CSV, выполняет базовую обработку и сохраняет результат
"""

import csv
import os
from pathlib import Path


def read_csv_file(file_path):
    """
    Безопасно читает CSV файл и возвращает данные
    
    Args:
        file_path: Путь к CSV файлу
        
    Returns:
        list: Список словарей с данными из CSV
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл {file_path} не найден")
    
    data = []
    try:
        with open(file_path, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data.append(row)
    except Exception as e:
        raise Exception(f"Ошибка при чтении файла: {e}")
    
    return data


def process_data(data):
    """
    Обрабатывает данные из CSV
    
    Args:
        data: Список словарей с данными
        
    Returns:
        list: Обработанные данные
    """
    processed = []
    for row in data:
        processed_row = {}
        for key, value in row.items():
            # Базовая очистка данных
            if value:
                processed_row[key.strip()] = value.strip()
            else:
                processed_row[key.strip()] = ""
        processed.append(processed_row)
    
    return processed


def write_csv_file(data, output_path):
    """
    Безопасно записывает данные в CSV файл
    
    Args:
        data: Список словарей с данными
        output_path: Путь для сохранения результата
    """
    if not data:
        print("Нет данных для записи")
        return
    
    # Получаем заголовки из первого элемента
    fieldnames = list(data[0].keys())
    
    try:
        with open(output_path, 'w', encoding='utf-8', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        print(f"Данные успешно сохранены в {output_path}")
    except Exception as e:
        raise Exception(f"Ошибка при записи файла: {e}")


def main():
    """Основная функция для обработки CSV файла"""
    input_file = "data.csv"
    output_file = "processed_data.csv"
    
    try:
        # Читаем данные
        print(f"Чтение файла {input_file}...")
        data = read_csv_file(input_file)
        print(f"Прочитано {len(data)} записей")
        
        # Обрабатываем данные
        print("Обработка данных...")
        processed_data = process_data(data)
        
        # Сохраняем результат
        print(f"Сохранение результата в {output_file}...")
        write_csv_file(processed_data, output_file)
        
        print("Обработка завершена успешно")
        
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()

