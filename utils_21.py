# utils_21.py

def translate(text_key, lang):
    """Функція для перекладу інтерфейсу"""
    translations = {
        "uk": {
            "lang_name": "Українська",
            "time_prompt": "Введіть час (ч м): ",
            "period_prompt": "Введіть половину доби (a/p): ",
            "lang_prompt": "Введіть мову інтерфейсу: ",
            "saved": "Дані збережено в файл MyData.json",
            "lang_label": "Мова",
            "time_label": "Час (ч м)",
            "period_label": "Половина доби",
            "result_prefix": "До опівночі залишилося",
            "hours_unit": "годин",
            "mins_unit": "хвилин",
            "error": "Некоректний ввід!"
        },
        "en": {
            "lang_name": "English",
            "time_prompt": "Enter time (h m): ",
            "period_prompt": "Enter period (a/p): ",
            "lang_prompt": "Enter interface language: ",
            "saved": "Data saved to MyData.json",
            "lang_label": "Language",
            "time_label": "Time (h m)",
            "period_label": "Period",
            "result_prefix": "Remaining until midnight",
            "hours_unit": "hours",
            "mins_unit": "minutes",
            "error": "Incorrect input!"
        }
    }
    selected_lang = lang if lang in translations else "uk"
    return translations[selected_lang].get(text_key, text_key)

def calculate_remaining_time(h, m, p):
    """Розрахунок часу до опівночі"""
    # Перевірка коректності
    if not (1 <= h <= 12 and 0 <= m <= 59 and p in ['a', 'p']):
        return None

    # Перетворення у 24-годинний формат
    # a (AM): 12 AM = 00:00, інші години без змін (1-11)
    # p (PM): 12 PM = 12:00, інші години + 12 (1-11 -> 13-23)
    if p == 'a':
        h_24 = 0 if h == 12 else h
    else:
        h_24 = 12 if h == 12 else h + 12

    # Поточний час у хвилинах від початку доби
    current_total_mins = h_24 * 60 + m
    # Всього хвилин у добі (24 * 60 = 1440)
    total_day_mins = 1440
    
    remaining = total_day_mins - current_total_mins
    
    rem_h = remaining // 60
    rem_m = remaining % 60
    
    return rem_h, rem_m