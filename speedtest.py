import json
import random
import time

def run_speedtext(custom_words):
    items = list(custom_words.items())
    random.shuffle(items)
    score = 0
    start_time = time.time()
    
    print("\n" + "="*30)
    print("🚀 ПОЕХАЛИ! (Пиши перевод на русском)")
    
    for eng, rus in items:
        print(f"\n🇬🇧 Word: {eng}")
        user_input = input("🇷🇺 Перевод: ")
        
        if user_input.strip().lower() == rus:
            print("✅ Верно!")
            score += 1
        else:
            print(f"❌ Ошибка! Правильно: {rus}")
            
    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    
    print("\n" + "="*30)
    print(f"🏁 Результат: {score} из {len(items)}")
    print(f"⏱️ Время: {total_time} сек")
    print("="*30)

# --- MAIN LOOP ---

try:
    with open('words.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        print("✅ Файл words.json успешно загружен.")
except FileNotFoundError:
    print("⚠️ Файл не найден! Загружаю аварийный словарь.")
    # СОЗДАЕМ data ВРУЧНУЮ, чтобы программа не упала дальше
    data = {
        "easy": {"cat": "кот", "dog": "собака", "car": "машина"},
        "hard": {"python": "питон", "error": "ошибка", "loop": "цикл"},
        "standard": {"hello": "привет", "world": "мир"}
    }

# Теперь data существует в любом случае (либо из файла, либо аварийная)
easy_words = data['easy']
hard_words = data['hard']
my_words = data['standard']

while True:
    print("\nМеню:")
    print("1. Легкий")
    print("2. Сложный")
    print("3. Стандартный")
    
    choice = input("Выберите уровень (1-3): ")
    
    if choice == '1':
        run_speedtext(easy_words)
    elif choice == '2':
        run_speedtext(hard_words)
    else:
        run_speedtext(my_words)
    
    replay = input("\nСыграем еще раз? (напиши 'нет' для выхода): ").lower()
    if replay == 'нет' or replay == 'no':
        print("Спасибо за игру! 👋")
        break