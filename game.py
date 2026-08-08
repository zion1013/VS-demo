import random
import string

class WordsGame:
    words = [
            "python", "variable", "function", "iterator", "notebook",
            "pipeline", "dataset", "computer", "research", "analytics"
        ]
    def __init__(self, max_lives=6):
        self.secret=self.get_random_word()
        self.blanks=self.make_blanks(self.secret)
        self.lives=max_lives
        self.used_letters=set()

    def get_random_word(self):
        return random.choice(self.words)

    def make_blanks(self, word):
        return ["_" for _ in word]
    
    def prompt_for_letter(self, used_letters):

        while True:
            guess = input("Guess a letter: ").strip().lower()
            if len(guess) != 1 or guess not in string.ascii_lowercase:
                print(" → Please enter a single A-Z letter.")
                continue
            if guess in used_letters:
                print(" → You already tried that letter.")
                continue
            return guess

    def reveal_letters(self, word, blanks, letter):

        found_any = False
        for i, ch in enumerate(word):
            if ch == letter and blanks[i] == "_":
                blanks[i] = letter
                found_any = True
        return found_any

    def all_blanks_filled(self,blanks):
    
        return "_" not in blanks

    def play_game(self):
        print("\nWelcome to Word Guessing!")
        print(f"The word has {len(self.secret)} letters.")
        print(" ".join(self.blanks))

        while True:
            guess = self.prompt_for_letter(self.used_letters)
            self.used_letters.add(guess)

            if self.reveal_letters(self.secret,self.blanks,guess):
                print("\n Well done, Nice job! You found a letter.")
                print(" ".join(self.blanks))
                if self.all_blanks_filled(self.blanks):
                    print("\n Congratulation! You guessed the word!")
                    print(f"Word: {self.secret}")
                    print("GAME OVER")
                    break
            else:
                lives -= 1
                print(f"\nNope. You lose a life. Lives left: {lives}")
                print(" ".join(self.blanks))

                if lives <= 0:
                    print("\n Out of lives & Sad story!")
                    print(f"The word was: {self.secret}")
                    print("GAME OVER")
                    break


def main():
    p=WordsGame(max_lives=6)
    p.play_game()

if __name__ == "__main__":
    main()
