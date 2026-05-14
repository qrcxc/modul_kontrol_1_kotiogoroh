# main_21.py
import json
import os
import utils_21

FILE_NAME = "MyData.json"

def main():
    # 1. Пробуємо прочитати файл
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            h, m = data['h'], data['m']
            p = data['p']
            lang = data.get('lang', 'uk')

            # Виконання завдання (Приклад 2)
            result = utils_21.calculate_remaining_time(h, m, p)
            
            if result:
                rem_h, rem_m = result
                print(f"{utils_21.translate('lang_label', lang)}: {utils_21.translate('lang_name', lang)}")
                print(f"{utils_21.translate('time_label', lang)}: {h} {m}")
                print(f"{utils_21.translate('period_label', lang)}: {p}")
                
                print(f"\n{utils_21.translate('result_prefix', lang)} "
                      f"{rem_h} {utils_21.translate('hours_unit', lang)} "
                      f"{rem_m} {utils_21.translate('mins_unit', lang)}.")
            else:
                print(utils_21.translate('error', lang))
                handle_input_case()

        except Exception:
            handle_input_case()
    else:
        handle_input_case()

def handle_input_case():
    # Приклад 1: Запит даних та запис у файл
    try:
        time_input = input("Введіть час (ч м): ").split()
        h, m = int(time_input[0]), int(time_input[1])
        p = input("Введіть половину доби (a/p): ").strip().lower()
        lang = input("Введіть мову інтерфейсу (uk/en): ").strip().lower()
        
        # Валідація перед збереженням
        if 1 <= h <= 12 and 0 <= m <= 59 and p in ['a', 'p']:
            data = {"h": h, "m": m, "p": p, "lang": lang}
            with open(FILE_NAME, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            print(f"Дані збережено в файл {FILE_NAME}")
        else:
            print("Помилка: некоректні дані, файл не збережено.")
    except (ValueError, IndexError):
        print("Помилка вводу!")

if __name__ == "__main__":
    main()