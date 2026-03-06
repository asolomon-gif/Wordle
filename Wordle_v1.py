import tkinter as tk
from tkinter import font as tkfont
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
        print("spelling error: not spelled correctly")
    else:
        return guess

def score_guess(guess: str, target: str):
    result = ["B"] * 5
    target_chars = list(target)
    
    for i in range(5):
        if guess[i] == target[i]:
            result[i] = "G"
            target_chars[i] = None

    for i in range(5):
        if result[i] == "B" and guess[i] in target_chars:
            result[i] = "Y"
            target_chars[target_chars.index(guess[i])] = None
            
    # Pass 3: orange — G or Y position where the target has MORE copies
    # of that letter than the player guessed (i.e. a duplicate is still hiding)
    for i in range(5):
        if result[i] in ("G", "Y"):
            if target.count(guess[i]) > guess.count(guess[i]):
                result[i] = "O"
        
    return result

BG = "#121213"

app = tk.Tk()
app.title("Wordle")
app.configure(bg=BG)
app.resizable(False, False)
app.geometry("400x600")

app.mainloop()

def emoji_feedback(score):
    emoji_map = {"G": "🟩", "Y": "🟨", "B": "⬛", "O": "🟧"}
    return "".join(emoji_map[s] for s in score)

def main():
    print("wordle test project")
    # using the word file to call on a random element in the file
    words = load_word_bank(word_file)
    target = random.choice(words)
    
    board = []
    
    for attempt in range(1, 7):
        guess = user_guess(words)
        score = score_guess(guess, target)
        
        board.append(emoji_feedback(score))
        
        print("\ncurrent board:")
        for row in board:
            print(row)
            
        if guess == target:
            print(f"\n you got it in {attempt} guess")
            
    print(f"\n out of guesses, the word was: {target}")

# Change 3: Need to run main function, so that is written below
if __name__ == "__main__":
	main()