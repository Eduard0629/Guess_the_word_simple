import random
import nltk
from nltk.corpus import words
nltk.download('words')

word_bank = words.words()
word = random.choice(word_bank)
guessed_word = ["_"]*len(word)
#print(word)
#print(guessed_word)
attempts = 10
while attempts > 0:
    print('\n Current Word: ' + ' '.join(guessed_word))
    guess = input("Guess a letter: ").lower()
    if guess in word:
        for i in range(len(word)):
            if guess == word[i]:
                guessed_word[i] = guess
        print("Great guess!")
    else:
        attempts -= 1
        print(f'Wrong guess! Attempts left: {attempts}')

    if '_' not in guessed_word:
        print('Congrats! You guessed the word: ' + word)
        break

if attempts == 0 and '_' in guessed_word:
    print('\n You\'ve run out of guesses!' + 'The word was:' + word)
    



