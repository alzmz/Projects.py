# TRIVIA GAME BY ZE GOAT ALEXIO

dashes = "/------------------------------------------/"
title = "TRIVIA! CAN U REVEAL THE ANSWERS?!"

print(dashes)
print(title)
print(dashes)

# Question 1
question_one = input("Who is the GOAT of football?: ").strip().lower()

if question_one in ["ronaldo", "cristiano ronaldo", "cr7"]:
    print("Response: You do know ball after all... SUUUUUUI 😲")
else:
    print("Response: You're breaking my heart!!! 😩")

print()

# Question 2
question_two = input("Whats your favorite anime?: ").strip().lower()

if question_two in ["solo leveling", "my hero academia", "attack on titan", "demon slayer, jujutsu kaisen", "blue lock"]:
    print("Response: You got good taste MA DUDE! 🤔")
elif question_two in ["kuroko's basketball", "kurokos basketball", "kuroko no basuke"]:
    print("Response: That's a very good anime!")
else:
    print("Response: UH... OK?")

print()

# Question 3
question_three = input("Do you feel safe where you're at?: ").strip().lower()

if question_three in ["no", "nah", "nope"]:
    print("Response: I knew it.... ")
elif question_three in ["yes", "yep", "yeah", "yea"]:
    print("Response: Oh wow, better remember to always watch your back!")
else:
    print("Response: That wasn't a yes or no... but I'll let it slide.")

print()

# Question 4
question_four = input("Are you enjoying this trivia?: ").strip().lower()

if question_four in ["yes", "yep", "yeah", "yea"]:
    print("Response: I knew it! It's goated fr")
elif question_four in ["no", "nah", "nope"]:
    print("Response: That's so mean... Why are you even playing then? 😢")
else:
    print("Response: I'll take that as a yes...")

print()

# Question 5
question_five = input("I'm at your door... do you open it? (yes/no): ").strip().lower()

if question_five == "yes":
    print("Open it up then... 😈 (just kidding)")
elif question_five == "no":
    print("Im hurt :(")
else:
    print("You gotta say yes or no my guy or gal 😏.")