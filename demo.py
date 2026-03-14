import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_welcome():
    clear_screen()
    print("=" * 60)
    print("""
              🎮 HANGMAN GAME 🎮
    """)
    print("=" * 60)
    print("   🎮 Welcome to My Hangman Game! 🎮")
    print("=" * 60)

def get_username():
    print("\n")
    username = input("👤 Please enter your name: ").strip()
    while not username:
        username = input("👤 Oops! Please enter a valid name: ").strip()
    return username

def display_menu(username):
    clear_screen()
    print("=" * 60)
    print(f"   ✨ Welcome, {username}! ✨")
    print("=" * 60)
    print("\n📋 MENU:\n")
    print("  1. 🎮 Play Game")
    print("  2. 📖 Instructions")
    print("  3. 👋 Quit")
    print("\n" + "=" * 60)

def display_instructions():
    clear_screen()
    print("=" * 60)
    print("   📖 HOW TO PLAY")
    print("=" * 60)
    print("""
    🎯 OBJECTIVE:
       Guess the hidden word one letter at a time!

    🎮 GAMEPLAY:
       - You have 6 chances to guess wrong
       - Each wrong guess adds a part to the hangman
       - Guess all letters correctly to WIN! 🏆
       - Run out of chances and you LOSE! 😢

    💡 TIPS:
       - Start with common vowels (A, E, I, O, U)
       - Think about common letter patterns
       - Have fun! 🌟
    """)
    print("=" * 60)
    input("\nPress Enter to return to menu...")

def get_hangman_stage(wrong_guesses):
    stages = [
        """
           _____
          |     |
          |
          |
          |
          |
        __|__
        """,
        """
           _____
          |     |
          |     O
          |
          |
          |
        __|__
        """,
        """
           _____
          |     |
          |     O
          |     |
          |
          |
        __|__
        """,
        """
           _____
          |     |
          |     O
          |    /|
          |
          |
        __|__
        """,
        """
           _____
          |     |
          |     O
          |    /|\\
          |
          |
        __|__
        """,
        """
           _____
          |     |
          |     O
          |    /|\\
          |    /
          |
        __|__
        """,
        """
           _____
          |     |
          |     O
          |    /|\\
          |    / \\
          |
        __|__
        """
    ]
    return stages[wrong_guesses]

def get_word_list():
    return [
        'python', 'computer', 'rainbow', 'sunshine', 'butterfly',
        'happiness', 'chocolate', 'unicorn', 'sparkle', 'dream',
        'adventure', 'guitar', 'mountain', 'ocean', 'treasure',
        'wizard', 'dragon', 'castle', 'forest', 'starlight',
        'melody', 'harmony', 'journey', 'mystery', 'wonder'
    ]

def display_word_progress(word, guessed_letters):
    display = ''
    for letter in word:
        if letter in guessed_letters:
            display += letter + ' '
        else:
            display += '_ '
    return display.strip()

def play_game(username):
    word_list = get_word_list()
    word = random.choice(word_list).lower()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    while wrong_guesses < max_wrong:
        clear_screen()
        print("=" * 60)
        print(f"   🎮 {username}'s Game")
        print("=" * 60)

        print(get_hangman_stage(wrong_guesses))

        print("\n" + "=" * 60)
        print(f"Word: {display_word_progress(word, guessed_letters)}")
        print(f"\n💔 Wrong guesses left: {max_wrong - wrong_guesses}")

        if guessed_letters:
            print(f"🔤 Letters guessed: {' '.join(sorted(guessed_letters))}")

        if set(word) <= guessed_letters:
            print("\n" + "=" * 60)
            print(f"   🎉 CONGRATULATIONS {username.upper()}! 🎉")
            print(f"   You guessed the word: {word.upper()}")
            print("=" * 60)
            input("\nPress Enter to return to menu...")
            return

        print("=" * 60)
        guess = input("\n💭 Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            input("⚠️  Please enter a single letter! Press Enter...")
            continue

        if guess in guessed_letters:
            input("⚠️  You already guessed that letter! Press Enter...")
            continue

        guessed_letters.add(guess)

        if guess not in word:
            wrong_guesses += 1

    clear_screen()
    print("=" * 60)
    print(f"   💔 GAME OVER {username}! 💔")
    print("=" * 60)
    print(get_hangman_stage(wrong_guesses))
    print("\n" + "=" * 60)
    print(f"   The word was: {word.upper()}")
    print("   Better luck next time! 🌟")
    print("=" * 60)
    input("\nPress Enter to return to menu...")

def main():
    display_welcome()
    username = get_username()

    while True:
        display_menu(username)
        choice = input("\n🎯 Enter your choice (1-3): ").strip()

        if choice == '1':
            play_game(username)
        elif choice == '2':
            display_instructions()
        elif choice == '3':
            clear_screen()
            print("\n" + "=" * 60)
            print(f"   👋 Goodbye {username}! Thanks for playing! 🌟")
            print("=" * 60 + "\n")
            break
        else:
            input("\n⚠️  Invalid choice! Please enter 1, 2, or 3. Press Enter...")

if __name__ == "__main__":
    main()
