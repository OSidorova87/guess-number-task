"""Игра угадай число
Компьютер сам загадывает и сам угадывает число
"""

import numpy as np


def random_predict(number: int = 1) -> int:
    count = 0

    low = 1
    high = 100

    while True:
        count += 1
        predict_number = (low + high)//2  # take middle number
        if number == predict_number:
            break 
        elif predict_number < number :
            low = predict_number + 1
        else :
            high = predict_number -1 

    return count


def score_game(random_predict) -> int:
    count_ls = []
    np.random.seed(1)  
    random_array = np.random.randint(1, 101, size=(1000))  

    for number in random_array:
        count_ls.append(random_predict(number))

    score = int(np.mean(count_ls))
    print(f"Average attemts:{score}")
    return score


if __name__ == "__main__":
    score_game(random_predict)
