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
        pass 

    def play_round(self, mode):
        if mode == '1':
            world_dict = self.data['easy']
        elif mode == '2':
            world_dict = self.data['hard']
        else:
            world_dict = self.data['standard']
        items = list(world_dict.items())
        random.shuffle(items)
        self.score = 0
        start_time = time.time()   
        print('\n' + '=' * 30)
        print('ПОЕХАЛИ!!!')

        for eng, rus in items:
            print(f'\n🇬🇧 Word: {eng}')
            user_input = input("🇷🇺 Перевод: ")
            if user_input.strip().lower() == rus:
                print('✅ Верно')
                self.score += 1
            else:
                # Исправил f-строку тут
                print(f'❌ Неверно! Правильно: {rus}')

        end = time.time()
        total_time = round(end - start_time, 2)

        print('\n' + "="*30)
        print(f'🏆 Результат: {self.score} / {len(items)}')
        print(f'⏱️ Время: {total_time} секунд')
        print("="*30)   