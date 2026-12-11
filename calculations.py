# Birthday paradox
# Drafting out a program to calculate the percentage of at least two people sharing the same birthday in a group
import random
from datetime import date, timedelta


def generate_birthdays(N):
# N starts for Number of people
    birthdays = []
    start_date = date(2023,1,1)
#Generate n number of Birthdays
    for i in range(N):
        random_days = random.randrange(365)
        birthday = start_date + timedelta(random_days)
        birthdays.append( birthday.strftime("%d %b"))
    return birthdays    

trials = 10000
matches = 0

print("How many birthdays do you want me to generate?(max = 100)")
N = int(input())

   
for trial in range(trials):
    birthdays = generate_birthdays(N)
    if len(birthdays) != len(set(birthdays)):
        matches +=1


print(f"Out of {trials} trials, {matches} matches were found in a group of {N} people.")
proability = matches/trials * 100
print(proability)                                         


