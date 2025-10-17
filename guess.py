import random
while True:
    try:
        level = int(input("Level: "))
        if level <= 0:
            continue
        level = random.randint(1, level)
        break
    except ValueError:
        pass

while True:
    try:
        guess = int(input("Guess: "))
        if guess <= 0:
            continue
        if guess > level:
            if guess - level >= 30:
                print("Too large!")
            elif 30 > (guess - level) >= 20:
                print("Large!")
            else:
                print("Near!")


        elif guess < level:
            if level - guess >= 30:
                print("Too small!")
            elif 30 > level - guess >= 20:
                print("Small!")
            else:
                print("Near!")

        elif guess == level:
            print("Just right!")
            break
    except ValueError:
        pass

