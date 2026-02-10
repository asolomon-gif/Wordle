from pathlib import Path
import random
word_file = Path("5-letter-words.txt")

def find_word_file():
    if word_file.exists():
        return word_file
    else:
        print("error file not found ):")

def load_word_bank (filename = "5-letter-words.txt"):
	with open(filename, "r") as file:
		return [line.strip().lower() for line in file if len(line.strip()) == 5]

word_bank = load_word_bank()

def main():
    print("wordle test project")
    # using the word file to call on a random element in the file
    word = random.choice(word_bank)
    print(f'{word}')