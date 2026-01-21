# Из файла game_engine импортируем Класс SpeedGame
from game_engine import SpeedGame

# --- MAIN BLOCK ---
if __name__ == "__main__":
    print("🤖 Загрузка системы...")
    
    # Создаем объект (Python найдет его в соседнем файле)
    my_game = SpeedGame()

    while True:
        print("\n=== ГЛАВНОЕ МЕНЮ ===")
        print("1. Легкий")
        print("2. Сложный")
        print("3. Стандартный")
        
        user_choice = input("Твой выбор: ")
        
        # Запускаем
        my_game.play_round(user_choice)
        
        if input("\nСыграем еще? (да/нет): ").lower() != 'да':
            print("Good game! 👋")
            break