import numpy as np
import pandas as pd

mood_scores = np.array([0])
keywords = {'happy':1, 'sad':-1, 'excited':2}
vowel = {'a':1, 'r':1, 'u':1}
history= pd.DataFrame(columns=['input','mood','vow'])

name = input("what's your name? ")
print(f"Hi {name}, I'm AI echo buddy(base version)! Ask me something.")

while True:
    user_input = input("> ")
    #print(f"Echo: {user_input.upper()}")
    if user_input.lower() == 'quit':
        print("Bye! Learned from you.")
        break
    print(f"Echo: {user_input.upper()}")

    words = user_input.lower().split()
    score_change = sum(keywords.get(word, 0) for word in words)
    vowel_split = user_input.lower().split()
    vowel_score = sum(vowel.get(vowe, 0) for vowe in vowel_split)
    mood_scores = np.append(mood_scores, score_change)
    avg_mood = np.mean(mood_scores)
    new_row = pd.DataFrame({'input':[user_input],'mood':[score_change],'vow':[vowel_score]})
    history = pd.concat([history,new_row],ignore_index=True)
    if len(history)>2:
        happiest_idx = history['mood'].idxmax()
        happiest = history.loc[happiest_idx,'input']
        print(f"Your happiest line:{happiest}")

    print(f"Your avg mood: {avg_mood:.1f}. I'm { 'cheerful' if avg_mood > 0 else 'thoughtful'}!")
    print(history.tail())


"""
#to calculate the number of vowels in each sentence
vowel = {'a':1, 'e':1, 'u':1, 'i':1, 'o':1}  the script will find and assign the value if they are there. 
history= pd.DataFrame(columns=['input','mood','vow']) #creates columns empty dataframe as a part of history dataframe object
    vowel_split = user_input.lower().split() #to split the sentence and find the vowels
    vowel_score = sum(vowel.get(vowe, 0) for vowe in vowel_split) #to add up all the value assigned to the vowels
    new_row = pd.DataFrame({'input':[user_input],'mood':[score_change],'vow':[vowel_score]}) #assigning dataframe columns with actual columns to display
"""
"""

import numpy as np

# Initialize mood tracker
mood_scores = np.array([0])  # Start neutral
keywords = {'happy': 1, 'sad': -1, 'excited': 2}

# Start chat
name = input("What's your name? ")
print(f"Hi {name}, I'm AI Echo Buddy (base version)! Ask me something.")

# Chat loop
while True:
    user_input = input("> ")

    # Exit on 'quit'
    if user_input.lower() == 'quit':
        print("Bye! Learned from you.")
        print(f"Final average mood: {np.mean(mood_scores):.1f}")
        break

    # Echo the user's message
    print(f"Echo: {user_input.upper()}")

    # Process mood
    words = user_input.lower().split()
    score_change = sum(keywords.get(word, 0) for word in words)
    mood_scores = np.append(mood_scores, score_change)  # Add new score
    avg_mood = np.mean(mood_scores)

    # Give feedback based on mood
    print(f"Your avg mood: {avg_mood:.1f}. I'm { 'cheerful' if avg_mood > 0 else 'thoughtful'}!")
"""

"""number = int(input("let's guess a number? "))
print(f"so you selected this number {number}")

for i in range():
    i==0, i=i+1
     if i == number:
         print(f"it is {i}")
         break
     else:
         print(f"it is not {i}")
         break """
