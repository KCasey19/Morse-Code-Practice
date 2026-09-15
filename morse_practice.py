#!/usr/bin/env python3
"""
Morse Code Practice - A terminal-based morse code learning tool
"""

import random
import time
import sys
from typing import Dict, List, Tuple

# Morse code dictionary
MORSE_CODE: Dict[str, str] = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.', '!': '-.-.--',
    '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...', ':': '---...',
    ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-', '_': '..--.-',
    '"': '.-..-.', '$': '...-..-', '@': '.--.-.'
}

# Reverse dictionary for decoding
TEXT_CODE: Dict[str, str] = {v: k for k, v in MORSE_CODE.items()}

# Practice word lists by difficulty
EASY_WORDS = ['SOS', 'HELLO', 'CAT', 'DOG', 'YES', 'NO', 'THE', 'AND', 'YOU', 'ARE',
              'BUT', 'CAN', 'GET', 'HAD', 'HAS', 'HER', 'HIM', 'HIS', 'HOW', 'ITS']
MEDIUM_WORDS = ['MORSE', 'CODE', 'PRACTICE', 'LEARN', 'SIGNAL', 'RADIO', 'PHONE', 'QUICK',
                'MESSAGE', 'LETTER', 'SOUND', 'DEVICE', 'SYSTEM', 'SENDER', 'BEACON', 'TOWER']
HARD_WORDS = ['INTERNATIONAL', 'COMMUNICATION', 'TELEGRAPH', 'EMERGENCY', 'FREQUENCY',
              'TRANSMISSION', 'OPERATIONS', 'NAVIGATION', 'AMPLITUDE', 'WAVELENGTH',
              'COORDINATION', 'TECHNOLOGY', 'PROPAGATION', 'DISTRESS', 'EQUIPMENT']


class MorseCodePractice:
    """Main class for morse code practice application"""

    def __init__(self):
        self.score = 0
        self.total_attempts = 0
        self.streak = 0
        self.best_streak = 0

    def text_to_morse(self, text: str) -> str:
        """Convert text to morse code"""
        text = text.upper()
        morse = []
        for char in text:
            if char == ' ':
                morse.append('/')
            elif char in MORSE_CODE:
                morse.append(MORSE_CODE[char])
            else:
                morse.append('?')
        return ' '.join(morse)

    def morse_to_text(self, morse: str) -> str:
        """Convert morse code to text"""
        words = morse.split(' / ')
        decoded_words = []

        for word in words:
            chars = word.split()
            decoded_chars = []
            for char in chars:
                if char in TEXT_CODE:
                    decoded_chars.append(TEXT_CODE[char])
                else:
                    decoded_chars.append('?')
            decoded_words.append(''.join(decoded_chars))

        return ' '.join(decoded_words)

    def display_reference(self):
        """Display morse code reference chart"""
        print("\n" + "=" * 60)
        print("MORSE CODE REFERENCE CHART".center(60))
        print("=" * 60)

        # Letters
        print("\nLETTERS:")
        for i in range(0, 26, 6):
            row = []
            for j in range(6):
                if i + j < 26:
                    letter = chr(65 + i + j)
                    row.append(f"{letter}: {MORSE_CODE[letter]:8}")
            print("  ".join(row))

        # Numbers
        print("\nNUMBERS:")
        for i in range(0, 10, 5):
            row = []
            for j in range(5):
                num = str(i + j)
                row.append(f"{num}: {MORSE_CODE[num]:8}")
            print("  ".join(row))

        print("\nSPECIALS:")
        print(". (dot) = short signal   - (dash) = long signal")
        print("Space between letters    / = space between words")
        print("=" * 60 + "\n")

    def practice_encoding(self, difficulty: str = 'easy'):
        """Practice converting text to morse code - 10 words per level"""
        word_list = {
            'easy': EASY_WORDS,
            'medium': MEDIUM_WORDS,
            'hard': HARD_WORDS
        }

        words = word_list.get(difficulty, EASY_WORDS)
        practice_words = random.sample(words, min(10, len(words)))

        level_score = 0
        level_attempts = 0

        print(f"\n{difficulty.upper()} LEVEL - Text to Morse (Press Enter to exit)\n")

        for i, word in enumerate(practice_words, 1):
            correct_morse = self.text_to_morse(word)

            print(f"Q{i}. {word}")
            user_input = input().strip()

            # Check for give up (empty input)
            if user_input == "":
                print(f"{correct_morse}")
                print(f"✗ Gave up\n")
                self.streak = 0
                break

            self.total_attempts += 1
            level_attempts += 1

            if user_input.upper() == correct_morse:
                self.score += 1
                level_score += 1
                self.streak += 1
                if self.streak > self.best_streak:
                    self.best_streak = self.streak
                print(f"✓ CORRECT!")
                if self.streak >= 3:
                    print(f"🔥 {self.streak} in a row!")
                print()
            else:
                self.streak = 0
                print(f"✗ Incorrect. The correct answer is: ") 
                print(f"{correct_morse}\n") 

        # Level summary
        level_accuracy = (level_score / level_attempts * 100) if level_attempts > 0 else 0
        print(f"Level Complete: {level_score}/{level_attempts} ({level_accuracy:.1f}%)")
        self.display_stats()

    def practice_decoding(self, difficulty: str = 'easy'):
        """Practice converting morse code to text - 10 words per level"""
        word_list = {
            'easy': EASY_WORDS,
            'medium': MEDIUM_WORDS,
            'hard': HARD_WORDS
        }

        words = word_list.get(difficulty, EASY_WORDS)
        practice_words = random.sample(words, min(10, len(words)))

        level_score = 0
        level_attempts = 0

        print(f"\n{difficulty.upper()} LEVEL - Morse to Text (Press Enter to give up)\n")

        for i, word in enumerate(practice_words, 1):
            morse = self.text_to_morse(word)

            print(f"Q{i}. {morse}")
            user_input = input().strip().upper()

            # Check for give up (empty input)
            if user_input == "":
                print(f"{word}")
                print(f"✗ Gave up\n")
                self.streak = 0
                break

            self.total_attempts += 1
            level_attempts += 1

            if user_input == word:
                self.score += 1
                level_score += 1
                self.streak += 1
                if self.streak > self.best_streak:
                    self.best_streak = self.streak
                print(f"✓ CORRECT!")
                if self.streak >= 3:
                    print(f"🔥 {self.streak} in a row!")
                print()
            else:
                self.streak = 0
                print(f"{word}")
                print(f"✗ Incorrect\n")

        # Level summary
        level_accuracy = (level_score / level_attempts * 100) if level_attempts > 0 else 0
        print(f"Level Complete: {level_score}/{level_attempts} ({level_accuracy:.1f}%)")
        self.display_stats()

    def practice_single_char(self):
        """Practice converting single characters to morse code - continues until Enter with no input"""
        chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'

        level_score = 0
        level_attempts = 0
        question_num = 0

        print(f"\nSINGLE CHARACTER DRILL - Text to Morse (Press Enter to exit)\n")

        while True:
            char = random.choice(chars)
            correct_morse = self.text_to_morse(char)
            question_num += 1

            print(f"Q{question_num}. {char}")
            user_input = input().strip()

            # Check for give up (empty input)
            if user_input == "":
                print(f"{correct_morse}")
                print(f"✗ Gave up\n")
                self.streak = 0
                break

            self.total_attempts += 1
            level_attempts += 1

            if user_input.upper() == correct_morse:
                self.score += 1
                level_score += 1
                self.streak += 1
                if self.streak > self.best_streak:
                    self.best_streak = self.streak
                print(f"✓ CORRECT!")
                if self.streak >= 3:
                    print(f"🔥 {self.streak} in a row!")
                print()
            else:
                self.streak = 0
                print(f"✗ Incorrect. The correct answer is: ")
                print(f"{correct_morse}\n")

        # Session summary
        level_accuracy = (level_score / level_attempts * 100) if level_attempts > 0 else 0
        print(f"Drill Complete: {level_score}/{level_attempts} ({level_accuracy:.1f}%)")
        self.display_stats()

    def custom_mode(self):
        """Allow user to input custom text for conversion"""
        print(f"\n{'='*60}")
        print("CUSTOM CONVERSION MODE")
        print(f"{'='*60}")
        print("1. Text to Morse")
        print("2. Morse to Text")

        choice = input("\nSelect mode (1-2): ").strip()

        if choice == '1':
            text = input("\nEnter text to convert: ").strip()
            morse = self.text_to_morse(text)
            print(f"\nMorse code: {morse}")
        elif choice == '2':
            morse = input("\nEnter morse code (spaces between letters, / between words): ").strip()
            text = self.morse_to_text(morse)
            print(f"\nDecoded text: {text}")
        else:
            print("Invalid choice.")

    def display_stats(self):
        """Display current statistics"""
        accuracy = (self.score / self.total_attempts * 100) if self.total_attempts > 0 else 0
        print(f"\n{'─'*60}")
        print(f"Score: {self.score}/{self.total_attempts} | Accuracy: {accuracy:.1f}% | "
              f"Streak: {self.streak} | Best: {self.best_streak}")
        print(f"{'─'*60}")


def main():
    """Main application loop"""
    practice = MorseCodePractice()

    print("\n" + "=" * 60)
    print("MORSE CODE PRACTICE".center(60))
    print("=" * 60)
    print("\nWelcome to Morse Code Practice!")
    print("Learn and practice morse code encoding and decoding.")

    while True:
        print("\n" + "=" * 60)
        print("MAIN MENU")
        print("=" * 60)
        print("1. View Morse Code Reference")
        print("2. Practice Encoding (Text → Morse)")
        print("3. Practice Decoding (Morse → Text)")
        print("4. Custom Conversion")
        print("5. View Statistics")
        print("6. Reset Statistics")
        print("7. Exit")

        choice = input("\nSelect an option (1-7): ").strip()

        if choice == '1':
            practice.display_reference()

        elif choice == '2':
            print("\nSelect practice type:")
            print("1. Single Character")
            print("2. Word")
            mode_choice = input("\nPractice type (1-2): ").strip()

            if mode_choice == '1':
                practice.practice_single_char()
            else:
                print("\nSelect difficulty:")
                print("1. Easy")
                print("2. Medium")
                print("3. Hard")
                diff_choice = input("\nDifficulty (1-3): ").strip()
                difficulty = {'1': 'easy', '2': 'medium', '3': 'hard'}.get(diff_choice, 'easy')
                practice.practice_encoding(difficulty)

        elif choice == '3':
            print("\nSelect difficulty:")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")
            diff_choice = input("\nDifficulty (1-3): ").strip()
            difficulty = {'1': 'easy', '2': 'medium', '3': 'hard'}.get(diff_choice, 'easy')
            practice.practice_decoding(difficulty)

        elif choice == '4':
            practice.custom_mode()

        elif choice == '5':
            print("\n" + "=" * 60)
            print("STATISTICS".center(60))
            print("=" * 60)
            accuracy = (practice.score / practice.total_attempts * 100) if practice.total_attempts > 0 else 0
            print(f"Total Correct: {practice.score}")
            print(f"Total Attempts: {practice.total_attempts}")
            print(f"Accuracy: {accuracy:.1f}%")
            print(f"Current Streak: {practice.streak}")
            print(f"Best Streak: {practice.best_streak}")
            print("=" * 60)

        elif choice == '6':
            confirm = input("\nAre you sure you want to reset statistics? (y/n): ").strip().lower()
            if confirm == 'y':
                practice.score = 0
                practice.total_attempts = 0
                practice.streak = 0
                practice.best_streak = 0
                print("\n✓ Statistics reset!")

        elif choice == '7':
            print("\n" + "=" * 60)
            print("Thanks for practicing morse code!")
            accuracy = (practice.score / practice.total_attempts * 100) if practice.total_attempts > 0 else 0
            print(f"Final Score: {practice.score}/{practice.total_attempts} ({accuracy:.1f}%)")
            print("=" * 60 + "\n")
            sys.exit(0)

        else:
            print("\nInvalid option. Please select 1-7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting morse code practice. Goodbye!")
        sys.exit(0)
