#Hey it is a program to Make a decision....
#I am writing this on 27 june 2025 
#Welcome, its me!!!



import random
import time

def potato_decision():
    print("Let me ask the wise potato...")
    time.sleep(2)
    answer = random.choice(["Yes, potato agrees!", "Nope, potato says no!", "Potato is confused. Try again."])
    print(f"Potato says: {answer}")

question = input("Ask your question to the potato (eg. Should I name myself on a random animal..) : ")
potato_decision()