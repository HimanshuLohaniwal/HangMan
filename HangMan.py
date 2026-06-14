import random


words = ("apple", "banana", "cherry" , "orange" , "pineapple" , "coconut")

#dictionary for key():

hangman_art = {0: ("   ",
                   "   ",
                   "   "),
               1: (" 0 ",
                   "   ",
                   "   "),
               2: (" 0 ",
                   " | ",
                   "   "),
               3: (" 0 ",
                   "/| ",
                   "   "),
               4: (" 0 ",
                   "/|\\",
                   "   "),
               5: (" 0 ",
                   "/|\\",
                   "/  "),
               6: (" 0 ",
                   "/|\\",
                   "/ \\")
               }

def display_man(wrong):
    print("*************")
    for line in hangman_art[wrong]:
        print(line)
    print("*************")

def display_hint(hint):
    print(" ".join(hint))

def  display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"]*len(answer)

    wrong = 0

    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong)
        display_hint(hint)
        display_answer(answer)
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input!!!")
            continue

        if guess in guessed_letters:
            print(f"{guess} already guessed!")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if guess == answer[i]:
                    hint[i] = guess
        else:
            wrong += 1

        if "_" not in hint:
            display_man(wrong)
            display_answer(answer)
            print("YOU WIN!")
            is_running = False
        elif wrong >= 6:
            display_man(wrong)
            display_answer(answer)
            print("YOU LOSE!")
            is_running = False



if __name__ == "__main__":
    main()