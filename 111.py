import random

secret = random.randint(0, 100)
guess_count = 1

guess = int(input('Guess the number btw 0 and 100: '))

while secret != guess:
    if guess > secret:
        print(f'{guess} is too high! Try again.')
    else:
        print(f'{guess} is too low! Try again.')

    guess = int(input('Guess the number btw 0 and 100: '))
    guess_count += 1

print(f'Good job! You guessed the number #{secret} in {guess_count} tries!')

