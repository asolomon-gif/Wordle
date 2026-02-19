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

def user_guess(word_bank):
    guess = input("Enter a five letter word: ").strip().lower()
    if len(guess) != 5:
        print("incorrect length error: must be five letters long")
    elif guess not in word_bank:
        print("spelling error: The wire is not spelled correctly")
    else:
        return guess


def main():
    print("wordle test project")
    # using the word file to call on a random element in the file
    words = load_word_bank(word_file)
    sample  = random.choice(words)
    guess = user_guess(words)
    print(f"you're a guess was {guess}, the word was {sample}")

# Change 3: Need to run main function, so that is written below
if __name__ == "__main__":
	main()