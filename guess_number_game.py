#!/usr/bin/env python3
"""
Мини консольная игра "Угадай число"
Компьютер загадывает число от 1 до 100, игрок должен угадать его за минимальное количество попыток.
"""

import random


def main():
    print("=" * 40)
    print("🎮 Добро пожаловать в игру 'Угадай число'!")
    print("=" * 40)
    print("\nЯ загадал число от 1 до 100.")
    print("Попробуй угадать его за минимальное количество попыток!\n")

    # Загадываем случайное число
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            # Получаем ввод от пользователя
            guess = int(input("Введите ваше число: "))
            attempts += 1

            # Проверяем предположение
            if guess < secret_number:
                print("📈 Больше! Попробуйте ещё раз.\n")
            elif guess > secret_number:
                print("📉 Меньше! Попробуйте ещё раз.\n")
            else:
                print("\n" + "=" * 40)
                print(f"🎉 Поздравляю! Вы угадали число {secret_number}!")
                print(f"Количество попыток: {attempts}")
                
                # Оценка результата
                if attempts <= 5:
                    print("⭐ Отличный результат! Вы настоящий мастер!")
                elif attempts <= 10:
                    print("⭐ Хороший результат!")
                else:
                    print("⭐ Неплохо, но можно лучше!")
                print("=" * 40)
                break

        except ValueError:
            print("❌ Пожалуйста, введите целое число!\n")
        except KeyboardInterrupt:
            print("\n\nИгра прервана. До свидания!")
            return

    # Предложение сыграть ещё раз
    play_again = input("\nХотите сыграть ещё раз? (да/нет): ").strip().lower()
    if play_again in ["да", "d", "y", "yes"]:
        print("\n" + "=" * 40 + "\n")
        main()
    else:
        print("\nСпасибо за игру! До новых встреч! 👋\n")


if __name__ == "__main__":
    main()
