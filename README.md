# Guess Number Project

## Description
This progect implements an algorithm that guesses a number from 1 to 100

## Goal
Minimize number of attempts

## Result
THe algorithm finds the number in ~ 5 attempts

## How to run
```bash
python3 game_v2.py
```
## Analysis
The binary search algorithm works by repeatedly dividing the search interval in half, which significantly reduces the number of steps needed to find the target number. To evaluate its performance, the algorithm was tested on 1000 random numbers in the range from 1 to 100. The average number of attempts required to guess the number is low, which demonstrates the efficiency of the approach.

## Conclusion
The results confirm that binary search is an effective and fast method for solving the problem, as it minimizes the number of required iterations compared to simpler approaches such as linear search.