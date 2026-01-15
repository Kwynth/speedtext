import json
import random
import time

class SpeedGame:
    def __init__(self):
        print("🔧 Инициализация игры...")
        # Загружаем базу данных при создании объекта
        try:
            with open('words.json', 'r', encoding='utf-8') as f:
                self.data = json.load(f)
            print("✅ База слов загружена.")
        except FileNotFoundError:
            print("⚠️ Файл не найден! Использую резервную базу.")
            self.data = {
                "easy": {"cat": "кот", "dog": "собака"},
                "hard": {"python": "питон", "java": "джава"},
                "standard": {"code": "код", "bug": "баг"}
            }
        
    def play_round(self, mode):
        # 1. Выбираем словарь
        if mode == '1':
            words_dict = self.data['easy']
        elif mode == '2':
            words_dict = self.data['hard']
        else:
            words_dict = self.data['standard']
            
        # 2. Подготовка раунда
        items = list(words_dict.items())
        random.shuffle(items)
        
        self.score = 0
        start_time = time.time()
        
        print("\n" + "="*30)
        print("🚀 ПОЕХАЛИ! (Пиши перевод на русском)")

        # 3. Игровой цикл
        for eng, rus in items:
            print(f'\n🇬🇧 Word: {eng}')
            user_input = input("🇷🇺 Перевод: ")

            if user_input.strip().lower() == rus:
                print('✅ Верно')
                self.score += 1
            else:
                # Исправил f-строку тут
                print(f'❌ Неверно! Правильно: {rus}')          
        
        # 4. Итоги
        end = time.time()
        total_time = round(end - start_time, 2)

        print('\n' + "="*30)
        print(f'🏆 Результат: {self.score} / {len(items)}')
        print(f'⏱️ Время: {total_time} секунд')
        print("="*30)   

# --- MAIN BLOCK ---
if __name__ == "__main__":
    # Создаем объект ОДИН раз
    my_game = SpeedGame()

    while True:
        print("\n=== МЕНЮ ===")
        print("1. Легкий")
        print("2. Сложный")
        print("3. Стандартный")
        
        user_choice = input("Твой выбор: ")
        
        # Запускаем метод внутри объекта
        my_game.play_round(user_choice)
        
        if input("\nСыграем еще? (да/нет): ").lower() != 'да':
            print("Good game! 👋")
            break