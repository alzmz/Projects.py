# TRIVIA GAME BY ZE GOAT ALEXIO

dashes = "/------------------------------------------/"
title = "TRIVIA! CAN U REVEAL THE ANSWERS?!"

print(dashes)
print(title)
print(dashes)

# Question 1
question_one = input("Who is the GOAT of football?: ").lower()

if question_one in ["ronaldo", " cristiano ronaldo", "cr7"]:
    print("Response: You do know ball after all... SUUUUUUI 😲")
else:
    print("Response: You're breaking my heart!!! 😩")

print()  # spacing

# Question 2
question_two = input("What anime do you love the most?: ").lower()

if question_two in ["solo leveling", "solo levelling", "attack on titan"]:
    print("Response: ARISE! You got good taste MA DUDE! 🤔")
else:
    print("Response: GO WATCH SOLO LEVELING, YOU CLOWN! 😭")

# Extra check for Kuroko's Basketball
if question_two in ["kuroko's basketball", "kurokus basketball", "kuroko no basuke"]:
    print("Response: That's a very good anime!")

print()

# Question 3
question_three = input("Do you feel safe where you're at?: ").lower()

if question_three in ["no", "nah", "nope"]:
    print("Response: I knew it.... 🤭")
else:
    print("Response: Liar... I'll make you pay for that... 😡")

print()

# Question 4
question_four = input("Are you enjoying this trivia?: ").lower()

if question_four in ["yes", "yep", "yeah", "yea"]:
    print("Response: I knew it! I'm so funny, right? 😆")
else:
    print("Response: That's so mean... Why are you even playing then? 😢")

print()

# Question 5
question_five = input("I'm at your door... do you open it? (yes/no): ").lower()

if question_five == "yes":
    print("Open it up then... 😈")
else:
    print("Relax, I'm not actually at your door 😅 (but imagine if I was...)")
