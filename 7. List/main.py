# List

my_friends = ["Sadia", "Ambreen", "Zehra", "Laraib Apii", "Sir Rafay"]
print(my_friends);

school_friend = my_friends[0] # to get access of one partcular element we use index
print(f"{school_friend} is my school friend. 💖")

best_friends = my_friends[2:5]
# multiple range elements from list, use : to write range from starting point to ending poing. If first number is missing it means first possible value and same phenomena is applied if end value is missing 
print(f"{best_friends} are my best friends 💐")

# we can also use negative indexing to access elements from list in reverse
Giraffe = my_friends[-1]
print(f"{Giraffe} is the tallest human I've ever seen, pure Giraffe vibes 🦒")