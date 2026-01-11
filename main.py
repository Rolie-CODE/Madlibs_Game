import random
from samples import campus,myslef

if __name__ == "__main__":
    modules = {
        "1": campus,
        "2": myslef
    }
    print("Welcome to the Madlibs Game!")
    game = random.choice(list(modules.values()))
    game()